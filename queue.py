class Queue:
    def __init__(self):
        self.queue =[]

    def enqueue(self,element):
        self.queue.append(element)
    
    def dequeue(self):
        if self.isEmpty():
            return "Queue is empty"
        self.queue.pop(0)

    def peek(self):
        if self.isEmpty():
            return "Queue is Empty"
        return self.queue[0]
    
    def isEmpty(self):
        return len(self.queue) == 0
    
    def size(self):
        return len(self.queue)
    
myqueue = Queue()

myqueue.enqueue("A")
myqueue.enqueue("B")
myqueue.enqueue("C")
myqueue.enqueue("D")
myqueue.enqueue("E")

print("Queue: ", myqueue.queue)
print("Peek: ", myqueue.peek())
print("Dequeue: ", myqueue.dequeue())
print("Queue after Dequeue: ", myqueue.queue)
print("Size: ", myqueue.size())
