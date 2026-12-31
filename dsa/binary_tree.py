class BinarySearchTreeNode:
    def __init__(self, data):
        self.right = None
        self.left = None
        self.data = data

    def add_child(self, data):
        if self.data == data:
            return
        # This will work on strings too
        if self.data > data:
            if self.left:
                self.left.add_child(data)
            else:
                self.left = BinarySearchTreeNode(data)
        else:
            if self.right:
                self.right.add_child(data)
            else:
                self.right = BinarySearchTreeNode(data)

    def in_order_traversal(self):
        elements = []
        if self.left:
            # print('left', self.left.data)
            elements +=self.left.in_order_traversal()
        # print(elements,self.data)
        elements.append(self.data)
        if self.right:
            # print('left', self.right.data)
            elements += self.right.in_order_traversal()
        return elements

    def post_order_traversal(self):
        elements = []
        if self.left:
            # print('left', self.left.data)
            elements += self.left.in_order_traversal()
        # print(elements,self.data)
        if self.right:
            # print('left', self.right.data)
            elements += self.right.in_order_traversal()
        elements.append(self.data)
        return elements

    def pre_order_traversal(self):
        elements = []
        elements.append(self.data)
        if self.left:
            # print('left', self.left.data)
            elements += self.left.in_order_traversal()
        # print(elements,self.data)
        if self.right:
            # print('left', self.right.data)
            elements += self.right.in_order_traversal()

        return elements

    def search(self, data):
        # print('search1', self.data, data)
        # This will work on strings too
        if self.data == data:
            return True
        if self.data > data:
            # print('search', self.data)
            if self.left:
                return self.left.search(data)
            else:
                return False
        else:
            if self.right:
                return self.right.search(data)
            else:
                return False

    def find_max(self):
        if self.right is None:
            return self.data
        return self.right.find_max()

    def find_min(self):
        if self.left is None:
            return self.data
        return self.left.find_min()
    def sum(self):
        return sum(self.in_order_traversal())

    def delete(self, data):
        print(data)
        if self.data > data:
            if self.left:
                print('left', data, self.left.data)
                self.left = self.left.delete(data)
                print(self.data, self.left.data if self.left else None)
        elif self.data < data:
            if self.right:
                self.right = self.right.delete(data)
        else:
            if self.right is None and self.left is None:
                print('final', data)
                return None
            if self.left is None:
                return self.right
            if self.right is None:
                return self.left

            min_value = self.right.find_min()
            self.data = min_value
            self.right = self.right.delete(min_value)
        return self


def build_tree(elements):

    root = BinarySearchTreeNode(elements[0])
    for element in elements[1:len(elements)]:
        # print(element)
        root.add_child(element)
    # print(root.data)
    return root



arr = [ 14, 12, 15, 5, 25, 2, 1, 8, 99, 85, 15, 14]
# arr = [ 14, 12, 15]
tree = build_tree(arr)

print(tree.pre_order_traversal())
print(tree.post_order_traversal())
print(tree.in_order_traversal())

# print(tree.search(5))
print(tree.find_min())
print(tree.find_max())
print(tree.sum())
tree.delete(12)
print(tree.in_order_traversal())








#     def get_level(self):
#         level = 0
#         parent = self.parent
#         while parent:
#             level += 1
#             parent = parent.parent
#         return level
#
#     def print_tree(self, level = 0):
#         current_level =  self.get_level()
#         spaces = ' ' * current_level * 3
#
#         if level is not None and current_level >= level:
#             print(spaces +('|__' if self.parent else '') + self.data)
#             if self.children:
#                 for child in self.children:
#                     child.print_tree(level)
#
#
# def build_product_tree():
#     root = TreeNode("Electronics")
#
#     laptop = TreeNode("Laptop")
#     laptop.add_child(TreeNode("Mac"))
#     laptop.add_child(TreeNode("Surface"))
#     laptop.add_child(TreeNode("Thinkpad"))
#
#     cellphone = TreeNode("Cell Phone")
#     cellphone.add_child(TreeNode("iPhone"))
#     cellphone.add_child(TreeNode("Google Pixel"))
#     cellphone.add_child(TreeNode("Vivo"))
#
#     tv = TreeNode("TV")
#     tv.add_child(TreeNode("Samsung"))
#     tv.add_child(TreeNode("LG"))
#
#     root.add_child(laptop)
#     root.add_child(cellphone)
#     root.add_child(tv)
#
#     root.print_tree()
#
#
# build_product_tree()

