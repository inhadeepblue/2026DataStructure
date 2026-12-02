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
while True:
    menu = input("1) 삽입  2) 삭제  3) 개수 확인  4) 종료 : ")
    if menu == "1":
        name = input("큐에 삽입할 이름 입력 : ")
        kiosk.enqueue(name)
    elif menu == "2":
        print(f"삭제된 노드는 {kiosk.dequeue()} 입니다")
    elif menu == "3":
        print(f"현재 큐의 상태 : {kiosk.size()}개")
    else:
        break
print("프로그램 종료")