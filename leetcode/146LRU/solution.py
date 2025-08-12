class Node:
    def __init__(self, key: int, value: int):
        self.key = key
        self.value = value
        self._pre = None
        self._next = None


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}

        # pointers for double link list

        self.left = Node(0, 0)
        self.right = Node(0, 0)
        self.left._next = self.right  # check if it is need
        self.right._pre = self.left

    def insert(self, node: Node):

        prev = self.right._pre
        nxt = self.right
        prev._next = node
        nxt._pre = node
        node._next = nxt
        node._pre = prev
        # tmp = self.right._pre
        # nxt = self.right
        # tmp._next = node
        # # nxt._pre = node
        # print("going to insert:", tmp.key, tmp.value,  "current:", node.key)
        # self.right = node
        # self.right._pre = node
        # node.next = self.right

    def delete(self, node: Node):
        node._pre._next = node._next
        node._next._pre = node._pre

    def get(self, key: int) -> int:
        if key in self.cache:
            rtn = self.cache[key]

            self.delete(self.cache[key])
            self.insert(self.cache[key])

            return self.cache[key].value

        return -1

    def put(self, key: int, value: int) -> None:

        # check exists
        if key in self.cache:
            self.delete(self.cache[key])
            # case 14
            update_node = Node(key, value)
            self.cache[key] = update_node
            self.insert(update_node)

        else:
            if len(self.cache) >= self.capacity:
                del self.cache[self.left._next.key]
                self.cache[key] = Node(key, value)

                self.delete(self.left._next)
                self.insert(self.cache[key])

            else:
                self.cache[key] = Node(key, value)
                self.insert(self.cache[key])


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)

