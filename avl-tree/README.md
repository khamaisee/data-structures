# AVL Tree

A Python dictionary built on an AVL tree, a self-balancing binary search tree. Keys are integers and values are strings. Besides the usual search, insert and delete, the tree supports **finger search** and **finger insertion** that start from the maximum node, plus **join** and **split**.

## Design

- **Virtual leaves.** Every real node's missing children are "virtual" nodes: `AVLNode(None, None)` with height `-1`. The helper `is_real_node(node)` tells real and virtual nodes apart, so the code never has to check for `None` children.
- **Parent pointers.** Each node stores its parent. Rebalancing walks up from the changed node, and finger operations climb up from the maximum.
- **Stored heights.** Each node keeps its height, and the balance factor is `height(left) − height(right)`. When it reaches ±2, the node is fixed with a single rotation (LL / RR) or a double rotation (LR / RL).
- **Max pointer.** The tree keeps a pointer to its maximum node, so finger operations can start there.

## API

### `AVLTree`

| Method | Returns | Description |
|--------|---------|-------------|
| `search(key)` | `(node, e)` | Searches from the root. `node` is `None` if the key isn't found; `e` is the number of edges on the search path + 1 |
| `finger_search(key)` | `(node, e)` | Same as `search`, but starts from the maximum node and climbs up before going down |
| `insert(key, val)` | `(node, e, h)` | Inserts from the root. `e` is the length of the search path, `h` is the number of promotions during rebalancing |
| `finger_insert(key, val)` | `(node, e, h)` | Same as `insert`, but starts from the maximum node |
| `delete(node)` | `None` | Removes the given node and rebalances |
| `join(tree2, key, val)` | `None` | Merges `tree2` and a new `(key, val)` into this tree. All keys of one tree must be smaller than `key` and all keys of the other larger |
| `split(node)` | `(left, right)` | Splits around `node` into two AVL trees: keys smaller than `node.key` and keys larger |
| `avl_to_array()` | `list` | Sorted list of `(key, value)` pairs (in-order traversal) |
| `max_node()` / `min_node()` | `AVLNode` | Node with the largest / smallest key |
| `size()` | `int` | Number of items |
| `get_root()` | `AVLNode` | The root node |

### `AVLNode`

Getters and setters for `key`, `value`, `left`, `right`, `parent` and `height`, plus `get_bf()` (balance factor), `successor()` and `is_real_node()`.

## Complexity

*n* is the number of items. *d* is how many keys lie between the target key and the maximum, which is the distance a finger operation has to cover.

| Operation | Time |
|-----------|------|
| `search` | O(log n) |
| `finger_search` | O(log d) |
| `insert` | O(log n) |
| `finger_insert` | O(log d) to find the spot, plus rebalancing (O(log n) worst case) |
| `delete` | O(log n) |
| `join` | O(\|h₁ − h₂\| + 1), where h₁ and h₂ are the heights of the two trees |
| `split` | O(log² n): the joins take O(log n) in total, and finding the max of each subtree adds a log factor |
| `avl_to_array` | O(n) |
| `max_node` / `size` | O(1) |
| `min_node` | O(log n) |

## Usage

```python
from AVLTree import AVLTree

tree = AVLTree()
for key in [50, 30, 70, 20, 40]:
    tree.finger_insert(key, f"value {key}")

node, cost = tree.search(40)
print(node.get_key(), node.get_value())   # 40 value 40

node, cost = tree.finger_search(70)
print(node.get_value())                    # value 70

print(tree.max_node().get_key())           # 70
print(tree.min_node().get_key())           # 20

tree.delete(tree.search(20)[0])
print(tree.avl_to_array())
# [(30, 'value 30'), (40, 'value 40'), (50, 'value 50'), (70, 'value 70')]

# join: all keys of one tree < 5 < all keys of the other
a, b = AVLTree(), AVLTree()
for k in [1, 2, 3]:
    a.finger_insert(k, str(k))
for k in [10, 11, 12, 13, 14]:
    b.finger_insert(k, str(k))
a.join(b, 5, "5")
print([k for k, _ in a.avl_to_array()])    # [1, 2, 3, 5, 10, 11, 12, 13, 14]
```

No external packages are needed; any Python 3 version works.

## Known issues

These turned up in randomized tests against a sorted-list reference:

- **`insert` doesn't always update the max pointer.** The update sits inside the rebalancing loop, so it's skipped when the loop stops on its first step. After that, `max_node()` can return a stale node and `finger_search` can miss keys. `finger_insert` updates the max correctly.
- **`delete` problems.** When a node with two children is deleted, its key is swapped with its successor's key but the values are not swapped, so some values end up under the wrong keys. Deleting the root of a 2-node tree empties the whole tree. The max pointer is recomputed before the root pointer is updated, so it can be wrong after a rotation at the root.
- **`split` can crash** with `AttributeError`. `get_left_tree` / `get_right_tree` set the new subtree root's parent to `None` instead of a virtual node, and a rotation at that root then calls `set_left` on `None`.
