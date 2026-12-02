import queue

kiosk = queue.Queue()
print(kiosk.qsize())
kiosk.put("김예은")
kiosk.put("고수민")
kiosk.put("정근영")

for i in range(kiosk.qsize()):
    print(i+1, kiosk.get())

for _ in range(1):
    print(kiosk.get())  # 강제 종료 필요
