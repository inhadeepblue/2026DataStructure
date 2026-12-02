class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None
        self._size = 0

    def enqueue(self, item):
        self._size = self._size + 1
        node = Node(item)
        if self.rear is None:
            self.rear = node
            self.front = node
        else:
            self.rear.next = node
            self.rear = node

    def dequeue(self):
        if self.front is None:
            print("큐가 비어있음")
            return
        self._size = self._size - 1
        backup = self.front
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        return backup.data

    def size(self):
        return self._size

kiosk = Queue()
kiosk.enqueue("김예은")
kiosk.enqueue("고수민")
kiosk.enqueue("정근영")

for i in range(kiosk.size()):
    print(i+1, kiosk.dequeue())

for _ in range(1):  # 강제로 예외 발생, kiosk.size() 사용 시 위 반복문에서 dequeue로 이미 큐가 비워진 상태
    print(kiosk.dequeue())
