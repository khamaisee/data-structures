# username: khamaisee

"""A class represnting a node in an AVL tree"""


class AVLNode(object):
    """Constructor, you are allowed to add more fields.

    @type key: int
    @param key: key of your node
    @type value: string
    @param value: data of your node
    @type left = AVLNode
    @type right = AVLNode
    @type parent = AVLNode
    @type height = int
    @type bf = int
    """

    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None
        self.parent = None
        self.height = -1

    """returns the key 

       @rtype: int
       @returns: the key of the node
       """

    def get_key(self):
        return self.key

    """Sets the key of the current node to the given value.

        @pre: The node exists (is a real node).
        @param key: The new key to be assigned to the node.
        @rtype: None
        @returns: None
    """

    def set_key(self, key):
        self.key = key

    """returns the value 

        @rtype: int
        @returns: the value of the node
        """

    def get_value(self):
        return self.value

    """Sets the value of the current node to the given value.

        @pre: The node exists (is a real node).
        @param value: The new value to be assigned to the node.
        @rtype: None
        @returns: None
    """

    def set_value(self, value):
        self.value = value

    """returns the left child 

        @rtype: AVLNode
        @returns: the left child of the node
        """

    def get_left(self):
        return self.left

    """changes the left child of the node  

    @type left: AVLNode
    @param left: the node that left child will be replaced with
    """

    def set_left(self, left):
        self.left = left

    """returns the right child 

        @rtype: AVLNode
        @returns: the right child of the node
        """

    def get_right(self):
        return self.right

    """changes the right child of the node  

        @type right: AVLNode
        @param right: the node that right child will be replaced with
        """

    def set_right(self, right):
        self.right = right

    """returns the parent 

        @rtype: AVLNode
        @returns: the parent of the node
        """

    def get_parent(self):
        return self.parent

    """changes the parent of the node  

        @type parent: AVLNode
        @param parent: the node that parent will be replaced with
        """

    def set_parent(self, parent):
        self.parent = parent

    """returns the height 

        @rtype: int
        @returns: the height of the node
        """

    def get_height(self):
        return self.height

    """changes the  node's height 
    
        @type self: AVLNode
        @param new_height: the new height of the node that height will be replaced with
    """

    def set_height(self, new_height):
        self.height = new_height

    """updates the  node's height 
    """

    def update_height(self):
        self.height = max(self.get_right().get_height(), self.get_left().get_height()) + 1

    """adds 1 to the height  
        """

    def inc_height(self):
        self.height += 1

    """subtracts 1 from the height  
        """

    def dec_height(self):
        self.height -= 1

    """returns the balance factor 

        @rtype: int
        @returns: the balance factor of the node
        """

    def get_bf(self):
        return self.get_left().get_height() - self.get_right().get_height()

    """returns whether self is the left child or the right child 

        @pre: self parent is a real node
        @rtype: string
        @returns: left if self is the left child, right if self is the right child.
        """

    def place(self):
        if is_real_node(self.get_parent()):
            if self is self.get_parent().get_right(): return "right"
            if self is self.get_parent().get_left(): return "left"

    """Returns whether self is a real node.

        @pre: self is a valid node object.
        @rtype: bool
        @returns: True if self is a real node, False otherwise.
    """

    def is_real_node(self):
        if self is None or self.get_height() == -1: return False
        return True

    """finds the successor of the node

          @type node: AVLNode
        """

    def successor(self):
        # successor is the minimum of the right subtree
        if is_real_node(self.get_right()):
            s = self.get_right()
            while is_real_node(s.get_left()):
                s = s.get_left()
            return s
        # successor is the first right turn upwards
        else:
            y = self.get_parent()
            s = self
            while is_real_node(y) and s.place() == "right":
                s = y
                y = s.get_parent()
        return y


"""
A class implementing an AVL tree.
"""


class AVLTree(object):
    """
    Constructor, you are allowed to add more fields.
    @type root = AVLNode
    @type tree_size = int
    @type max = AVLNode
    """

    def __init__(self):
        self.max = AVLNode(None, None)
        self.tree_size = 0
        self.root = AVLNode(None, None)

    """searches for a node in the dictionary corresponding to the key (starting at the root)

    @type key: int
    @param key: a key to be searched
    @rtype: (AVLNode,int)
    @returns: a tuple (x,e) where x is the node corresponding to key (or None if not found),
    and e is the number of edges on the path between the starting node and ending node+1.
    """

    def search(self, key):
        node = self.get_root()
        travel_length = -1
        while is_real_node(node):
            travel_length += 1
            # we are in the right place
            if node.get_key() == key:
                return node, travel_length + 1
            # the key in our hand is smaller than the key we are looking for
            elif node.get_key() < key:
                node = node.get_right()
            # the key in our hand is bigger than the key we are looking for
            else:
                node = node.get_left()
        return None, travel_length + 1

    """searches for a node in the dictionary corresponding to the key, starting at the max

    @type key: int
    @param key: a key to be searched
    @rtype: (AVLNode,int)
    @returns: a tuple (x,e) where x is the node corresponding to key (or None if not found),
    and e is the number of edges on the path between the starting node and ending node+1.
    """

    def finger_search(self, key):
        node = self.max_node()
        travel_length = 0
        # going upwards until the key we are looking for is in the right subtree
        while is_real_node(node.get_parent()) and not node.get_parent().get_key() < key:
            node = node.get_parent()
            travel_length += 1

        while is_real_node(node):
            # we are in the right place
            if node.get_key() == key:
                return node, travel_length + 1
            # the key in our hand is smaller than the key we are looking for
            elif node.get_key() < key:
                node = node.get_right()
            # the key in our hand is bigger than the key we are looking for
            else:
                node = node.get_left()
            travel_length += 1

        return None, travel_length + 1

    """inserts a new node into the dictionary with corresponding key and value (starting at the root)

        @type key: int
        @pre: key currently does not appear in the dictionary
        @param key: key of item that is to be inserted to self
        @type val: string
        @param val: the value of the item
        @rtype: (AVLNode,int,int)
        @returns: a 3-tuple (x,e,h) where x is the new node,
        e is the number of edges on the path between the starting node and new node before rebalancing,
        and h is the number of PROMOTE cases during the AVL rebalancing
        """

    def insert(self, key, val):
        # creating the new node
        new_node = AVLNode(key, val)
        new_node.set_right(AVLNode(None, None))
        new_node.set_left(AVLNode(None, None))
        new_node.set_parent(AVLNode(None, None))
        new_node.get_right().set_parent(new_node)
        new_node.get_left().set_parent(new_node)
        new_node.inc_height()
        root = self.get_root()
        node = self.get_root()
        e = 0
        pro = 0
        # case the tree is not empty
        if is_real_node(node):
            # finding the right place to insert the new node
            while is_real_node(node):
                e += 1
                if node.get_key() < key:
                    node = node.get_right()
                else:
                    node = node.get_left()
            # inserting the new node
            new_node.set_parent(node.get_parent())
            if node.place() == "right":
                node.get_parent().set_right(new_node)
            else:
                node.get_parent().set_left(new_node)

            # balancing tree after insert
            curr = new_node.get_parent()
            while is_real_node(curr):
                prev_height = curr.get_height()
                new_height = max(curr.get_right().get_height(), curr.get_left().get_height()) + 1
                if new_height != prev_height:
                    curr.update_height()
                if -2 < curr.get_bf() < 2:
                    if new_height == prev_height:
                        break  # check if right to use
                    else:
                        pro += 1
                        curr = curr.get_parent()
                else:
                    if curr.get_bf() == 2:
                        if curr.get_left().get_bf() == 1:
                            self.right_rotate(curr, curr.get_left())
                            curr.update_height()
                            curr.get_parent().update_height()

                        else:
                            self.left_right_rotate(curr, curr.get_left())
                            curr.update_height()
                            curr.get_parent().get_left().update_height()
                            curr.get_parent().update_height()
                    else:
                        if curr.get_right().get_bf() == -1:
                            self.left_rotate(curr, curr.get_right())
                            curr.update_height()
                            curr.get_parent().update_height()

                        else:
                            self.right_left_rotate(curr, curr.get_right())
                            curr.update_height()
                            curr.get_parent().get_right().update_height()
                            curr.get_parent().update_height()
                    curr = curr.get_parent()
                # updating the max
                if new_node.get_key() > self.max_node().get_key():
                    self.set_max_node(new_node)
            # updating the root
            if is_real_node(root.get_parent()):
                self.set_root(root.get_parent())
        # case the tree is empty
        else:
            self.set_root(new_node)
            self.set_max_node(new_node)

        self.inc_size()
        return new_node, e, pro

    """Performs a right rotation on the subtree rooted at 'node' using 'lnode'.

        @pre: 'node' is a real node and 'lnode' is the left child of 'node'.
        @rtype: None
    """

    def right_rotate(self, node, lnode):

        #changing the place of lnode
        if node.place() == "right":
            node.get_parent().set_right(lnode)
        else:
            node.get_parent().set_left(lnode)
        lnode.set_parent(node.get_parent())

        #changing the place of the right child of lnode
        node.set_left(lnode.get_right())
        lnode.get_right().set_parent(node)

        #changing the place of the node
        lnode.set_right(node)
        node.set_parent(lnode)

    """Performs a left rotation on the subtree rooted at 'node' using 'rnode'.

        @pre: 'node' is a real node and 'rnode' is the right child of 'node'.
        @rtype: None
    """

    def left_rotate(self, node, rnode):

        #changing the place rnode
        if node.place() == "right":
            node.get_parent().set_right(rnode)
        else:
            node.get_parent().set_left(rnode)
        rnode.set_parent(node.get_parent())

        #changing the place of the left child of rnode
        node.set_right(rnode.get_left())
        rnode.get_left().set_parent(node)

        #changing the place of the node
        rnode.set_left(node)
        node.set_parent(rnode)

    """Performs a left-right double rotation on the subtree rooted at 'node'.

        @pre: 'node' is a real node and 'lnode' is the left child of 'node'.
        @rtype: None
    """

    def left_right_rotate(self, node, lnode):
        self.left_rotate(lnode, lnode.get_right())
        self.right_rotate(node, node.get_left())

    """Performs a right-left double rotation on the subtree rooted at 'node'.

        @pre: 'node' is a real node and 'rnode' is the right child of 'node'.
        @rtype: None
    """

    def right_left_rotate(self, node, rnode):
        self.right_rotate(rnode, rnode.get_left())
        self.left_rotate(node, node.get_right())

    """inserts a new node into the dictionary with corresponding key and value, starting at the max

        @type key: int
        @pre: key currently does not appear in the dictionary
        @param key: key of item that is to be inserted to self
        @type val: string
        @param val: the value of the item
        @rtype: (AVLNode,int,int)
        @returns: a 3-tuple (x,e,h) where x is the new node,
        e is the number of edges on the path between the starting node and new node before rebalancing,
        and h is the number of PROMOTE cases during the AVL rebalancing
        """

    def finger_insert(self, key, val):

        # creating the new node
        new_node = AVLNode(key, val)
        new_node.set_right(AVLNode(None, None))
        new_node.set_left(AVLNode(None, None))
        new_node.set_parent(AVLNode(None, None))
        new_node.get_right().set_parent(new_node)
        new_node.get_left().set_parent(new_node)
        new_node.inc_height()
        root = self.get_root()
        node = self.max_node()
        e = 0
        pro = 0

        # case the tree is not empty
        if is_real_node(root):

            # going upwards until the key we are looking for is in the right subtree
            while is_real_node(node.get_parent()) and not node.get_key() < key:
                node = node.get_parent()
                e += 1

            # finding the right place to insert the new node
            while is_real_node(node):
                if node.get_key() < key:
                    node = node.get_right()
                else:
                    node = node.get_left()
                e += 1

            # inserting the new node
            new_node.set_parent(node.get_parent())
            if node.place() == "right":
                node.get_parent().set_right(new_node)
            else:
                node.get_parent().set_left(new_node)

            # balancing tree after insert
            curr = new_node.get_parent()
            while is_real_node(curr):
                prev_height = curr.get_height()
                new_height = max(curr.get_right().get_height(), curr.get_left().get_height()) + 1
                if new_height != prev_height:
                    curr.update_height()
                if -2 < curr.get_bf() < 2:
                    if new_height == prev_height:
                        break
                    else:
                        pro += 1
                        curr = curr.get_parent()
                else:
                    if curr.get_bf() == 2:
                        if curr.get_left().get_bf() == 1:
                            self.right_rotate(curr, curr.get_left())
                            curr.update_height()
                            curr.get_parent().update_height()

                        else:
                            self.left_right_rotate(curr, curr.get_left())
                            curr.update_height()
                            curr.get_parent().get_left().update_height()
                            curr.get_parent().update_height()

                    else:
                        if curr.get_right().get_bf() == -1:
                            self.left_rotate(curr, curr.get_right())
                            curr.update_height()
                            curr.get_parent().update_height()


                        else:
                            self.right_left_rotate(curr, curr.get_right())
                            curr.update_height()
                            curr.get_parent().get_right().update_height()
                            curr.get_parent().update_height()

                    curr = curr.get_parent()
            if new_node.get_key() > self.max_node().get_key():
                self.set_max_node(new_node)
            if is_real_node(root.get_parent()):
                self.set_root(root.get_parent())
        else:
            self.set_root(new_node)
            self.set_max_node(new_node)
        self.inc_size()

        return new_node, e, pro

    """deletes node from the dictionary

        @type node: AVLNode
        @pre: node is a real pointer to a node in self
        """

    def delete(self, node):
        root = self.get_root()
        # case deleting the last element
        if self.size() == 1:
            self.set_root(None)
            self.set_max_node(None)
            self.dec_size()
            return

        # case deleting root that has one child
        if node == self.get_root() and self.size() == 2:
            if is_real_node(node.get_left()):
                self.set_root(node.get_left())
            elif is_real_node(node.get_right()):
                self.set_root(node.get_right())
            self.get_root().dec_height()
            self.get_root().set_parent(AVLNode(None, None))
            self.dec_size()
            return

        # case the node has two child
        if is_real_node(node.get_left()) and is_real_node(node.get_right()):
            successor = node.successor()
            key = node.get_key()
            node.set_key(successor.get_key())
            successor.set_key(key)
            node = successor
        curr = node.get_parent()
        # case the node has one child
        if is_real_node(node.get_left()):
            new_child = node.get_left()
        elif is_real_node(node.get_right()):
            new_child = node.get_right()
        # case the node is leaf
        else:
            new_child = AVLNode(None, None)

        #deleting the node
        new_child.set_parent(curr)
        if node.place() == "left":
            curr.set_left(new_child)
        else:
            curr.set_right(new_child)

        # balancing after deletion
        while is_real_node(curr):
            prev_height = curr.get_height()
            new_height = max(curr.get_right().get_height(), curr.get_left().get_height()) + 1
            if new_height != prev_height:
                curr.update_height()
            if -2 < curr.get_bf() < 2:
                if new_height == prev_height:
                    break  # end
                else:
                    curr = curr.get_parent()
            else:
                if curr.get_bf() == 2:
                    if curr.get_left().get_bf() == 1 or curr.get_left().get_bf() == 0:
                        self.right_rotate(curr, curr.get_left())
                        curr.update_height()
                        curr.get_parent().update_height()
                        curr = curr.get_parent()

                    else:
                        self.left_right_rotate(curr, curr.get_left())
                        curr.update_height()
                        curr.get_parent().get_left().update_height()
                        curr.get_parent().update_height()
                        curr = curr.get_parent()

                else:
                    if curr.get_right().get_bf() == -1 or curr.get_right().get_bf() == 0:
                        self.left_rotate(curr, curr.get_right())
                        curr.update_height()
                        curr.get_parent().update_height()
                        curr = curr.get_parent()

                    else:
                        self.right_left_rotate(curr, curr.get_right())
                        curr.update_height()
                        curr.get_parent().get_right().update_height()
                        curr.get_parent().update_height()
                        curr = curr.get_parent()

                curr = curr.get_parent()
        self.dec_size()
        self.set_max_node(self.update_max_node())
        if is_real_node(root.get_parent()):
            self.set_root(root.get_parent())

        return

    """joins self with item and another AVLTree

        @type tree2: AVLTree 
        @param tree2: a dictionary to be joined with self
        @type key: int 
        @param key: the key separting self and tree2
        @type val: string
        @param val: the value corresponding to key
        @pre: all keys in self are smaller than key and all keys in tree2 are larger than key,
        or the opposite way
        """

    def join(self, tree2, key, val):
        #case : tree2 is empty
        if not is_real_node(tree2.get_root()):
            self.insert(key, val)
            return
        #case: self is empty
        if not is_real_node(self.get_root()):
            self.set_root(tree2.get_root())
            self.set_size(tree2.size())
            self.set_max_node(tree2.max_node())
            self.insert(key, val)
            return
        new_size = tree2.size() + self.size() + 1

        if self.max_node().get_key() < tree2.max_node().get_key():
            self.set_max_node(tree2.max_node())

        height_diff = self.get_root().get_height() - tree2.get_root().get_height()
        new_root = AVLNode(key, val)

        node = AVLNode(None, None)
        #case: differance between the tress heights is greater than 1
        if height_diff > 1:
            node = self.get_root()
            #case: self's root key is greater than the given key
            if self.get_root().get_key() > key:
                while node.get_height() > tree2.get_root().get_height():
                    node = node.get_left()
                node.get_parent().set_left(new_root)
                new_root.set_parent(node.get_parent())
                node.set_parent(new_root)
                new_root.set_right(node)
                new_root.set_left(tree2.get_root())
                tree2.get_root().set_parent(new_root)
            # case: self's root key is smaller than the given key
            else:
                while node.get_height() > tree2.get_root().get_height():
                    node = node.get_right()
                node.get_parent().set_right(new_root)
                new_root.set_parent(node.get_parent())
                node.set_parent(new_root)
                new_root.set_left(node)
                new_root.set_right(tree2.get_root())
                tree2.get_root().set_parent(new_root)
            root = self.get_root()
        # case: differance between the tress heights is smaller than -1
        elif height_diff < -1:
            node = tree2.get_root()
            # case: tree2's root key is smaller than the given key
            if tree2.get_root().get_key() < key:
                while node.get_height() > self.get_root().get_height():
                    node = node.get_right()
                node.get_parent().set_right(new_root)
                new_root.set_parent(node.get_parent())
                node.set_parent(new_root)
                new_root.set_left(node)
                new_root.set_right(self.get_root())
                self.get_root().set_parent(new_root)
            # case: tree2's root key is larger than the given key
            else:
                while node.get_height() > self.root.get_height():
                    node = node.get_left()
                node.get_parent().set_left(new_root)
                new_root.set_parent(node.get_parent())
                node.set_parent(new_root)
                new_root.set_right(node)
                new_root.set_left(self.get_root())
                self.get_root().set_parent(new_root)
            root = tree2.get_root()
            self.set_root(root)
        # case: differance between the tress heights is between -1 and 1
        else:
            # case: tree2's root key is smaller than the given key
            if tree2.get_root().get_key() < key:
                new_root.set_left(tree2.get_root())
                tree2.get_root().set_parent(new_root)
                new_root.set_right(self.get_root())
                self.get_root().set_parent(new_root)
            else:
                # case: tree2's root key is larger than the given key
                new_root.set_right(tree2.get_root())
                tree2.get_root().set_parent(new_root)
                new_root.set_left(self.get_root())
                self.get_root().set_parent(new_root)
                self.set_max_node(tree2.max_node())
            new_root.set_height(max(self.get_root().get_height(), tree2.get_root().get_height()) + 1)
            self.set_root(new_root)
            self.set_size(self.size() + tree2.size() + 1)
            return

        new_root.set_height(0)
        curr = new_root
        # balancing trees after joining
        while is_real_node(curr):
            prev_height = curr.get_height()
            new_height = max(curr.get_right().get_height(), curr.get_left().get_height()) + 1
            if new_height != prev_height:
                curr.update_height()
            if -2 < curr.get_bf() < 2:
                if new_height == prev_height:
                    break  # end
                else:
                    curr = curr.get_parent()
            else:
                if curr.get_bf() == 2:
                    if curr.get_left().get_bf() == 1 or curr.get_left().get_bf() == 0:
                        self.right_rotate(curr, curr.get_left())
                        curr.update_height()
                        curr.get_parent().update_height()
                        curr = curr.get_parent()
                    else:
                        self.left_right_rotate(curr, curr.get_left())
                        curr.update_height()
                        curr.get_parent().get_left().update_height()
                        curr.get_parent().update_height()
                        curr = curr.get_parent()
                else:
                    if curr.get_right().get_bf() == -1 or curr.get_right().get_bf() == 0:
                        self.left_rotate(curr, curr.get_right())
                        curr.update_height()
                        curr.get_parent().update_height()
                        curr = curr.get_parent()
                    else:
                        self.right_left_rotate(curr, curr.get_right())
                        curr.update_height()
                        curr.get_parent().get_right().update_height()
                        curr.get_parent().update_height()
                        curr = curr.get_parent()
                curr = curr.get_parent()

        if is_real_node(root.get_parent()):
            self.set_root(root.get_parent())
        self.set_size(new_size)
        return

    """splits the dictionary at a given node

        @type node: AVLNode
        @pre: node is in self
        @param node: the node in the dictionary to be used for the split
        @rtype: (AVLTree, AVLTree)
        @returns: a tuple (left, right), where left is an AVLTree representing the keys in the 
        dictionary smaller than node.key, and right is an AVLTree representing the keys in the 
        dictionary larger than node.key.
        """

    def split(self, node):
        #case: the node used to split the tree is maxnode
        if node is self.max_node():
            self.delete(self.max_node())
            return self, AVLTree()
        # case: the node used to split the tree is minnode
        if node is self.min_node():
            self.delete(self.min_node())
            return AVLTree(), self
        #case: node used to split tree is neither maxnode nor minnode
        left_tree = self.get_left_tree(node)
        right_tree = self.get_right_tree(node)
        while is_real_node(node.get_parent()):
            parent = node.get_parent()
            if parent.get_right() is node:
                left_tree.join(self.get_left_tree(parent), parent.get_key(), parent.get_value())
            else:
                right_tree.join(self.get_right_tree(parent), parent.get_key(), parent.get_value())
            node = parent
        ret_val = [left_tree, right_tree]

        return ret_val

    """Creates and returns a new AVLTree containing the left subtree of a given node.

        @type node: AVLNode
        @pre: node is in self
        @param node: The node whose left subtree will be used to create the new tree.
        @rtype: AVLTree
        @returns: An AVLTree representing the left subtree of the given node. 
                  If the left child of the node is not a real node, returns an empty AVLTree.
    """

    def get_left_tree(self, node):
        tree = AVLTree()
        if is_real_node(node.get_left()):
            tree.root = node.get_left()
            tree.root.set_parent(None)
            tree.set_max_node(tree.update_max_node())
        return tree

    """Creates and returns a new AVLTree containing the right subtree of a given node.

        @type node: AVLNode
        @pre: node is in self
        @param node: The node whose right subtree will be used to create the new tree.
        @rtype: AVLTree
        @returns: An AVLTree representing the right subtree of the given node. 
                  If the right child of the node is not a real node, returns an empty AVLTree.
    """

    def get_right_tree(self, node):
        tree = AVLTree()
        if is_real_node(node.get_right()):
            tree.root = node.get_right()
            tree.root.set_parent(None)
            tree.set_max_node(tree.update_max_node())
        return tree

    """returns an array representing dictionary 

        @rtype: list
        @returns: a sorted list according to key of touples (key, value) representing the data structure
        """
    def order_walk(self, node, arr):
        # rec func used as helper for avl_to_array func
        if not is_real_node(node):
            return None
        else:
            self.order_walk(node.get_left(), arr)
            arr.append((node.get_key(), node.get_value()))
            self.order_walk(node.get_right(), arr)

    def avl_to_array(self):
        curr = []
        result = []
        self.order_walk(self.root, curr)
        for i in range(len(curr)):
            if curr[i] != (None, None):
                result.append(curr[i])
        return result

    """returns the node with the maximal key in the dictionary

        @rtype: AVLNode
        @returns: the maximal node, None if the dictionary is empty
        """

    def max_node(self):
        return self.max

    """set the max node of the tree

        @type node: AVLNode
        @pre: 
        @param node: the node is the new max node of the tree
        @rtype: 
        @returns:
        """

    def set_max_node(self, node):
        self.max = node

    """return the new max node of the tree

            @type node: AVLNode
            @pre: 
            @param :
            @rtype: 
            @returns:node: the node is the new max node of the tree if None(tree is empty) returns None
    """

    def update_max_node(self):
        node = self.get_root()
        if is_real_node(node):
            while is_real_node(node.get_right()):
                node = node.get_right()
            return node
        return None

    """returns the node with the minimal key in the dictionary

            @rtype: AVLNode
            @returns: the minimal node, None if the dictionary is empty
    """

    def min_node(self):
        node = self.get_root()
        if is_real_node(node):
            while is_real_node(node.get_left()):
                node = node.get_left()
            return node
        return None

    """returns the number of items in dictionary 

        @rtype: int
        @returns: the number of items in dictionary 
        """

    def size(self):
        return self.tree_size

    """set the size of a tree (number of items in dictionary)

            @type tree: AVLTree
            @pre: 
            @param node: the size is the new size of the tree
            @rtype: 
            @returns:
    """

    def set_size(self, new_size):
        self.tree_size = new_size

    """adds 1 to the size of the tree  
            """

    def inc_size(self):
        self.tree_size += 1

    """subtracts 1 to the size of the tree  
            """

    def dec_size(self):
        self.tree_size -= 1

    """returns the root of the tree representing the dictionary

        @rtype: AVLNode
        @returns: the root, None if the dictionary is empty
        """

    def get_root(self):
        return self.root

    """set the root of the tree

        @type node: AVLNode
        @pre: 
        @param node: the node is the new root of the tree
        @rtype: 
        @returns:
        """

    def set_root(self, node):
        self.root = node

"""Returns whether self is a real node.

    @pre: self is a valid node object.
    @rtype: bool
    @returns: True if self is a real node, False otherwise.
"""

def is_real_node(node):
    if type(node) is AVLNode:
        if node.get_height() == -1: return False
        return True
    return False

