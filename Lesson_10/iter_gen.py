# A = [2, 6, 0, 4, 1]
# it = A.__iter__()
# try:
#     while True:
#         print(next(it))
# except StopIteration:
#     pass

# class Node:
#     def __init__(self, value, prev_node=None, next_node=None):
#         self.value = value
#         self.prev_node = prev_node
#         self.next_node = next_node
#
# class LinkedListIterator:
#     def __init__(self, head):
#         self.cur_node = head
#
#     def __next__(self):
#         if self.cur_node is not None:
#             res = self.cur_node.value
#             self.cur_node = self.cur_node.next_node
#             return res
#         raise StopIteration
#
#
# class LinkedList:
#     def __init__(self):
#         self.head = None
#         self.tail = None
#         self._len = 0
#
#     def __len__(self):
#         return self._len
#
#     def append(self, value):
#         node = Node(value)
#         if self.head is None:
#             self.head = node
#             self.tail = node
#         else:
#             node.prev_node = self.tail
#             self.tail.next_node = node
#             self.tail = node
#         self._len += 1
#
#     def __iter__(self):
#         return LinkedListIterator(self.head)
#
#     def __getitem__(self, index):
#         cur = self.head
#         if index > self._len - 1:
#             raise IndexError(f'Index {index} '
#                              f'out of range in LinkedList '
#                              f'of length {self._len}')
#         for _ in range(index):
#             cur = cur.next_node
#         return cur.value
#
# A = LinkedList()
# A.append(1)
# A.append(4)
#
# for element in A:
#     print(element)


# def squares(limit):
#     cur = 0
#     while True:
#         yield cur ** 2
#         cur += 1
#         if cur ** 2 > limit:
#             return
#
# for x in squares(1000):
#     print(x)

def pairs(array):
    for i in range(len(array) - 1):
        for j in range(i + 1, len(array)):
            yield array[i], array[j]


for x, y in pairs([2, 8, 9, 0, -3, 4]):
    if x + y > 11:
        print(x, y)
        break








