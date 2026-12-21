# Fibonacci Heap

A Java min-heap built as a Fibonacci heap. Each item has an `int` key and a `String` info field. Insertion and melding are lazy (they just splice into the root list). The work is postponed to `deleteMin`, which consolidates trees of equal rank. `decreaseKey` uses cascading cuts. The heap also counts its trees, links and cuts, which is useful for measuring how it behaves.

## Design

- **Root list.** The roots form a circular doubly linked list, and the heap keeps a pointer to the minimum root.
- **Children.** Each node points to one child, and siblings form a circular doubly linked list. A node's **rank** is its number of children.
- **Marks.** A non-root node is marked when it loses a child. If a marked node loses a second child, it is cut too (cascading cut).
- **Consolidation.** After the minimum is removed, its children move to the root list, and roots of equal rank are linked: the root with the larger key becomes a child of the other.

## API

| Method | Description |
|--------|-------------|
| `insert(int key, String info)` | Adds an item and returns its `HeapNode` (precondition: `key > 0`) |
| `findMin()` | Returns the node with the smallest key |
| `deleteMin()` | Removes the minimum and consolidates the root list |
| `decreaseKey(HeapNode x, int diff)` | Decreases `x`'s key by `diff` (precondition: `0 < diff < x.key`) |
| `delete(HeapNode x)` | Removes `x` from the heap |
| `meld(FibonacciHeap heap2)` | Moves all items of `heap2` into this heap |
| `size()` | Number of items |
| `empty()` | `true` if the heap has no items |
| `numTrees()` | Number of trees in the root list |
| `totalLinks()` | Total number of link operations since the heap was created |
| `totalCuts()` | Total number of cuts since the heap was created |

`HeapNode` is a public static nested class with fields `key`, `info`, `child`, `parent`, `next`, `prev`, `rank` and `mark`, and getters and setters for each.

## Complexity

The standard bounds for a Fibonacci heap:

| Operation | Time |
|-----------|------|
| `insert` | O(1) |
| `findMin` | O(1) |
| `meld` | O(1) |
| `decreaseKey` | O(1) amortized |
| `deleteMin` | O(log n) amortized |

`delete` is implemented differently from the textbook version (which is `decreaseKey` to −∞ followed by `deleteMin`). Here it swaps the node's key down with its children until the node is a leaf, removes it, and then does cascading cuts.

## Usage

The class is in the package `Fibonacciheap`. To use it from your own code:

```java
import Fibonacciheap.FibonacciHeap;
import Fibonacciheap.FibonacciHeap.HeapNode;

public class Main {
    public static void main(String[] args) {
        FibonacciHeap heap = new FibonacciHeap();
        HeapNode a = heap.insert(10, "ten");
        heap.insert(5, "five");
        heap.insert(20, "twenty");

        System.out.println(heap.findMin().getInfo());  // five

        heap.decreaseKey(a, 8);                         // 10 -> 2
        System.out.println(heap.findMin().getInfo());  // ten

        heap.deleteMin();
        System.out.println(heap.findMin().getKey());   // 5
        System.out.println(heap.size());              // 2
    }
}
```

Compile and run (Java 8+):

```bash
javac -d out FibonacciHeap.java Main.java
java -cp out Main
```

## Known issues

These turned up in randomized tests against `java.util.PriorityQueue`:

- **A cut node keeps its old parent pointer.** `cut` moves the child to the root list but never sets its `parent` to `null`. Later operations still treat it as a child, ranks go negative, and random mixes of `insert`, `deleteMin` and `decreaseKey` can return the wrong minimum or crash (`ArrayIndexOutOfBoundsException`, `NullPointerException`).
- **Consolidation is incomplete.** `deleteMin` links each pair of equal-rank roots once but doesn't check the new, higher-rank tree against the others. After one `deleteMin` on 1,024 items, 512 trees remain instead of at most about 10, so the amortized O(log n) bound doesn't hold.
- **`meld` crashes when either heap is empty** (`NullPointerException`).
