class Node:
    def __init__(self, data=None, next=None ):
        self.data = data
        self.next = next
    def __str__(self):
        return str(self.data)


class LinkedList:
    def __init__(self):
        self.head = None

    def __str__(self):
        if self.head is None:
            return 'LinkedList is empty'
        itr = self.head
        nodes_data = ''
        while itr:
            nodes_data += str(itr.data) + ('--->'if itr.next else '' )
            itr = itr.next
        return nodes_data

    def __len__(self):
        itr = self.head
        count = 0
        while itr:
            itr = itr.next
            count += 1
        return count

    def insert_at_beginning(self, data):
        node = Node(data, self.head)
        self.head = node

    def insert_at_end(self, data):
        if self.head is None:
            self.head = Node(data, None)
            return
        itr = self.head
        while itr.next:
            itr = itr.next
        itr.next = Node(data, None)

    def insert_values(self, data_list):
        for data in data_list:
            self.insert_at_end(data)
    def remove_at(self, index):
        if index < 0 or index >= len(self):
            raise IndexError('index out of range')
        if index == 0:
            self.head = self.head.next
            return
        count = 0

        itr = self.head
        while itr:
            if count == index - 1:
                itr.next = itr.next.next
                return
            itr = itr.next
            count = count + 1
    def insert_at(self, data, index):
        if index < 0 or index >= len(self):
            raise IndexError('index out of range')
        if index == 0:
            self.insert_at_beginning(data)
            return
        count = 0
        itr = self.head
        while itr:
            if count == index - 1:
                itr.next = Node(data, itr.next)
                return
            itr = itr.next
            count = count + 1
    def insert_value_after(self, data_to_insert, data_after):
        itr = self.head
        while itr:
            print(itr.data)
            if itr.next is None:
                raise ValueError('Provided value does not exist in the LinkedList')
            if itr.data == data_after:
                itr.next = Node(data_to_insert, itr.next)
                return
            itr = itr.next

    def remove_value(self, data):
        itr = self.head
        if itr.data == data:
            self.head = itr.next
            return
        while itr:
            if itr.next is None:
                raise ValueError('Provided value does not exist in the LinkedList')
            if itr.next.data == data:
                itr.next = itr.next.next
                return
            itr = itr.next

ll= LinkedList()
# ll.insert_at_beginning('a')
# ll.insert_at_beginning('b')
# ll.insert_values(['aloo', 'kachalu', 'beta', 'kahan', 'gaye', 'the'])
# ll.insert_at_end('c')
# ll.remove_at(2)
# ll.insert_at('pikachu', 2)
# ll.insert_value_after('pikachu', 'beta')
# ll.remove_at(3)
# ll.remove_value('aloo')
print(len(ll))





