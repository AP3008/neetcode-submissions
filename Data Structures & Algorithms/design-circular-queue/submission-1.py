class Node:

    def __init__ (self, val=-1):
        self.val = val
        self.next = None
        self.prev = None

class MyCircularQueue:
    # We can use a linked list where the tail (right) is connected to the head (left). We could use a doubly linked list to create the list, We create a leader node, that is connected to the front and rear. the front will be leader.next and rear leader.prev. 

    def __init__(self, k: int):
        self.leader = Node()
        self.leader.next = self.leader.prev = self.leader
        # We decrement and increment k, when it is 0, we cannot add, when it is 0 it is full, otherwise we can add elements and decrement, if we remove and element we increment. We do vice versa for length. 
        self.length = 0
        self.k = k 



    def enQueue(self, value: int) -> bool:
        if self.isFull(): return False 
        if self.isEmpty(): 
            # The leader is currently connected to nothing. 
            node = Node(value)
            node.prev = self.leader
            node.next = self.leader
            self.leader.prev = node
            self.leader.next = node
            self.k -= 1
            self.length += 1
            return True 
        else:
            # Since there are elements in the list 
            newNode = Node(value) 
            oldRear = self.leader.prev
            newNode.next = self.leader
            newNode.prev = oldRear
            self.leader.prev = newNode
            oldRear.next = newNode
            self.k -= 1
            self.length += 1
            return True 

    def deQueue(self) -> bool:
        # we remove the node from the front by connecting the leader to it's next value. 
        if self.isEmpty(): return False
        toRemove = self.leader.next 
        newHead = toRemove.next 
        toRemove.prev = None
        toRemove.next = None
        self.leader.next = newHead
        newHead.prev = self.leader 
        self.length-=1 
        self.k+=1 
        return True

    def Front(self) -> int:
        return self.leader.next.val if not self.isEmpty() else -1

    def Rear(self) -> int:
        return self.leader.prev.val if not self.isEmpty() else -1

    def isEmpty(self) -> bool:
        return self.length == 0
        

    def isFull(self) -> bool:
        return self.k == 0


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()