class MyQueue(object):

    def __init__(self):
        self.stack1=[]
        self.stack2=[]
        

    def push(self, x):
        self.stack1.append(x)
        """
        :type x: int
        :rtype: None
        """
        

    def pop(self):
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())
        return self.stack2.pop()
        
        """
        :rtype: int
        """
        

    def peek(self):
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())
        return self.stack2[-1]
        """
        :rtype: int
        """
        

    def empty(self):
        return not self.stack1 and not self.stack2
        """
        :rtype: bool
        """
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()