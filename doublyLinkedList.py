class Node:
        def __init__(self, data):
            self.data = data
            self.next = None
            self.prev = None
class linkedList:
    
    def __init__(self):
        self.head = None
        self.tail = None

    def addNode(self, data):
        newNode = Node(data)
        if(self.head == None):
            self.head = newNode
            return
        if(self.tail == None):
             self.tail = newNode
             self.head.next = self.tail
             self.tail.prev = self.head
             return

        newNode.prev = self.tail
        self.tail.next = newNode
        self.tail = newNode
    def print_list(self):
        current = self.head
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        print(elements)






def main():
    newList = linkedList()
    newList.addNode(1)
    newList.addNode(2)
    newList.addNode(3)
    newList.addNode(4)
    newList.addNode(5)
    newList.print_list()
    print("test")


main()


