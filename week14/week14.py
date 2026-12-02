import queue

kiosk = queue.Queue()
while True:
    menu = input("1) 삽입  2) 삭제  3) 개수 확인  4) 종료 : ")
    if menu == "1":
        name = input("큐에 삽입할 이름 입력 : ")
        kiosk.put(name)
    elif menu == "2":
        print(f"삭제된 노드는 {kiosk.get()} 입니다")
    elif menu == "3":
        print(f"현재 큐의 상태 : {kiosk.qsize()}개")
    else:
        break
print("프로그램 종료")