// username: khamaisee

package Fibonacciheap;

public class FibonacciHeap{
	public HeapNode min;
	public int size;
	public int root_num;
	public int links;
	public int cuts;
	
	// constructor of the FibonacciHeap
	public FibonacciHeap()
	{
		size = 0;
	}
	
	// Getter and Setter for minimum
	public HeapNode findMin() {
	    return min;
	}

	public void setMin(HeapNode min) {
	    this.min = min;
	}

	// Getter and Setter for size
	public int size() {
	    return size;
	}

	public void setSize(int size) {
	    this.size = size;
	}

	// Getter and Setter for root_num
	public int numTrees()
	{
		return this.root_num;
	}

	public void setRootNum(int root_num) {
	    this.root_num = root_num;
	}

	// Getter and Setter for links
	public int totalLinks()
	{
		return this.links; // should be replaced by student code
	}

	public void setLinks(int links) {
	    this.links = links;
	}

	// Getter and Setter for cuts
	public int totalCuts()
	{
		return this.cuts; // should be replaced by student code
	}
	/*
	 * sets the cut to the new value 
	 */

	public void setCuts(int cuts) {
	    this.cuts = cuts;
	}
	
	/*
	 * adds the node to the roots of the heap
	 */
	public void AddToRoots(HeapNode x)
	{
		HeapNode tmp = this.min.getNext();
		min.setNext(x);
		tmp.setPrev(x);
		x.setNext(tmp);
		x.setPrev(min);
		root_num += 1;
		
	}
	/*
	 * remove the node from the roots of the heap
	 */
	
	public void RemoFroRoots(HeapNode node) {
	    if (node == null) return;

	    if (node.getNext() == node) { 
	        this.min = null;
	        this.root_num = 0;
	    } else {
	        node.getPrev().setNext(node.getNext());
	        node.getNext().setPrev(node.getPrev());

	        if (node == this.min) {
	            this.min = node.getNext();
	        }

	        this.root_num -= 1;
	    }
	    node.setNext(node);
	    node.setPrev(node);
	}

	/**
	 * 
	 * pre: key > 0
	 *
	 * Insert (key,info) into the heap and return the newly generated HeapNode.
	 *
	 */
	public HeapNode insert(int key, String info) 
	{    
		HeapNode new_node = new HeapNode(key,info);
		
		if (this.size() == 0) {
			this.setMin(new_node);
			root_num += 1;
		}
		else{
			this.AddToRoots(new_node);
		}
		size += 1;
		
		if (this.findMin().getKey() > key) {
			this.setMin(new_node);
		}
		return new_node; 
	}
	/*
	 * deletes the node with the smallest key in the heap
	 */
	
	public void deleteMin()
	{
		if (this.min == null) {return;}
		
		if (this.size() == 1) {
			this.setMin(null);
			this.setSize(0);
			this.setRootNum(0);
			return;
		}
		this.cuts+= min.getRank() ; 
		while(min.getRank() != 0) {
			HeapNode node = min.getChild();
			min.remofrochild(node);
			this.AddToRoots(node);
		}
		
		HeapNode newmin = this.UpdateMin();
		this.setSize(this.size()-1);
		this.RemoFroRoots(min);		
		this.setMin(newmin);
		
		HeapNode [] arr = new HeapNode[this.maxrank() + 2];
		HeapNode curr = this.min;
		HeapNode tmp;
		HeapNode linknode;
		
        do {
        	if (arr[curr.getRank()] == null){
				arr[curr.getRank()] = curr;
    			tmp = curr.next;
			}
        	else {
        		linknode = arr[curr.getRank()];
        		arr[curr.getRank()] = null;
        		this.links += 1;
        		if(linknode.getKey() > curr.getKey() ) {
        			this.RemoFroRoots(linknode);
					curr.addtochild(linknode);
	    			tmp = curr.next;
				}
				else {
	    			tmp = curr.next;
					this.RemoFroRoots(curr);
					linknode.addtochild(curr);
					}
        	}
        	curr = tmp;
        } while (curr != this.min) ;
	}
	/*
	 * returns true if the heap is empty, else returns false
	 */
	public boolean empty() { 
		return this.numTrees()==0 ; 
	}
	
	/*
	 * perform a cut between father and son 
	 * returns true if we must continue cutting upwards
	 * 
	 * pre: son is a child of father
	 */
	public boolean cut(HeapNode father, HeapNode son) {
		
		boolean m = father.isMark();
		if (!m) {
			father.setMark(true);
		}
		
		father.remofrochild(son);
		this.AddToRoots(son);
		son.setMark(false);
		
		if (father.getParent() == null) {
			father.setMark(false);
			return false;
		}
		return m;	
	}

	/**
	 * 
	 * pre: 0<diff<x.key	
	 * 
	 * Decrease the key of x by diff and fix the heap. 
	 * 
	 */
	public void decreaseKey(HeapNode x, int diff) 
	{    
		if(x == null) {return;}
		x.setKey(x.getKey() - diff);
		
		if (x.getParent() == null) {
			if (x.getKey() < min.getKey()) {
				this.setMin(x);
			}
			return;
		}
		else {
			if (x.getParent().getKey() < x.getKey()) {
				return;
			}
		}
		HeapNode curr = x;
		
		boolean cont;	
		HeapNode nxt;
		do{
			nxt = x.getParent();
			this.cuts += 1;
			cont = this.cut(x.getParent(),x);
			x = nxt;
		}while(cont);
		if ( curr.getKey()<min.getKey()) {this.setMin(curr);}
	}

	/**
	 * 
	 * Delete the x from the heap.
	 *
	 */
	 
	public void delete(HeapNode x) 
	{    
		if(x == null) {return;}
		this.cuts += x.rank;
		if (x == this.findMin()) {
			this.deleteMin();
			return;
		}
		else if (x.parent == null && x.rank == 0) {
			this.RemoFroRoots(x);
		}
		else {
			while(x.rank > 0) {
				HeapNode m = x.child;
				HeapNode s = m;
				for (int i = 0; i < x.rank; i++) {
					if (m.rank > m.next.rank) {
						s = m.next;
					}
					m = m.next;
				}
				int a = x.key;
				String b = x.info;
				x.key = s.key;
				x.info = s.info;
				s.key = a;
				s.info = b;
				x = s;
			}
			if (x.parent.rank == 1) {
		
				x.parent.setChild(null);
				x.parent.rank = 0;
			}
			else {
				x.parent.remofrochild(x);
			}
			HeapNode curr = x.parent;
			x.setParent(null);
			this.cuts += 1;

			if(curr.parent != null) {
				
				boolean cont = curr.mark;

				HeapNode nxt;
				while(cont){
					nxt = curr.getParent();
					this.cuts += 1;
					cont = this.cut(curr.getParent(),curr);
					curr = nxt;
				}
			}
		}
			
			this.size -= 1;
		 }
	/*
	 * melds between two fibonacci heaps
	 */

	public void meld(FibonacciHeap heap2)
	{
		if (heap2 == null) {return;}
		HeapNode min1 = this.findMin();
		HeapNode min2 = heap2.findMin();
		HeapNode nxt = min1.getNext();
		HeapNode prv = min2.getPrev();
		min1.setNext(min2);
		min2.setPrev(min1);
		nxt.setPrev(prv);
		prv.setNext(nxt);
		
		if (min2.getKey() < min1.getKey()) {
			this.setMin(min2);
		}
		
		this.size = this.size() + heap2.size();
		this.root_num = this.root_num + heap2.root_num;
	}
	/*
	 * returns the max rank of a root in the heap
	 */
	
	public int maxrank() {
	    if (this.findMin() == null) {
	        return 0; // Empty heap case
	    }

	    int maxRank = 0;
	    HeapNode current = this.findMin();
	    
	    do {
	        if (current.getRank() > maxRank) {
	            maxRank = current.getRank();
	        }
	        current = current.getNext();
	    } while (current != this.findMin()); // Loop through the circular root list
	    
	    return maxRank;
	}
	/*
	 * return the minimum of the heap if we removed the current minimum
	 */
	
	public HeapNode UpdateMin() {
		if(this.findMin().getNext() == this.findMin()) {
			return null;
		}
		HeapNode current = this.findMin().getNext();
	    HeapNode new_min = current;
	    do {
	        if (current.getKey() < new_min.getKey()) {
	            new_min = current;
	        }
	        current = current.getNext();
	    } while (current != this.findMin());
	    return new_min;
	}
	
	

	public static class HeapNode{
		public int key;
		public String info;
		public HeapNode child;
		public HeapNode next;
		public HeapNode prev;
		public HeapNode parent;
		public int rank ;	
		public boolean mark;
		
		/*
		 * constructor of the HeapNode 
		*/
		public HeapNode(int key, String info)
		{
			this.key = key;
			this.info = info;
			this.rank = 0 ;
			this.mark = false;
			this.next = this;
			this.prev = this;
		}
		// Getter and Setter for key
	    public int getKey() {
	        return key;
	    }

	    public void setKey(int key) {
	        this.key = key;
	    }

	    // Getter and Setter for info
	    public String getInfo() {
	        return info;
	    }

	    public void setInfo(String info) {
	        this.info = info;
	    }

	    // Getter and Setter for child
	    public HeapNode getChild() {
	        return child;
	    }

	    public void setChild(HeapNode child) {
	        this.child = child;
	    }

	    // Getter and Setter for parent
	    public HeapNode getParent() {
	        return parent;
	    }

	    public void setParent(HeapNode parent) {
	        this.parent = parent;
	    }

	    // Getter and Setter for next
	    public HeapNode getNext() {
	        return next;
	    }

	    public void setNext(HeapNode next) {
	        this.next = next;
	    }

	    // Getter and Setter for prev
	    public HeapNode getPrev() {
	        return prev;
	    }

	    public void setPrev(HeapNode prev) {
	        this.prev = prev;
	    }

	    // Getter and Setter for rank
	    public int getRank() {
	        return rank;
	    }

	    public void setRank(int rank) {
	        this.rank = rank;
	    }

	    // Getter and Setter for mark
	    public boolean isMark() {
	        return mark;
	    }

	    public void setMark(boolean mark) {
	        this.mark = mark;
	    }
	    /*
	     * adds x to the children of the node
	     */
	    
	    public void addtochild(HeapNode x) {
	    	x.setParent(this);
	    	if (this.child == null) {
	    		this.setChild(x); 
	    		x.setNext(x);
	    		x.setPrev(x);
	    	}
	    	else {
	    		HeapNode tmp = this.child.getNext();
	    		this.child.setNext(x);
	    		tmp.setPrev(x);
	    		x.setNext(tmp);
	    		x.setPrev(this.child);
	    	}
    		this.rank += 1;
    	
	    }
	    /*
	     * pre: x is a child of the node
	     * 
	     * removes x from the children of the node
	     */
	    
	    public void remofrochild(HeapNode x){
	    	if (this.child == x) {
	    		if (x.getPrev() == x) {
	    			this.setChild(null);
	    			this.setRank(0);
	    			return;
	    		}
	    		this.setChild(x.getPrev());
	    	}
	    	HeapNode tmp = x.getNext();
			x.setNext(x);
			tmp.setPrev(x.getPrev());
			tmp.getPrev().setNext(tmp);
			x.setPrev(x);
	    	this.rank -= 1;

	    }
	}
}