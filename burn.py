import multiprocessing as mp
import time
import psutil
import os

def burn(end_time, core_id):
    psutil.Process(os.getpid()).cpu_affinity([core_id])
    x = 1
    while time.monotonic() < end_time:
        x = pow(x * 31 + 7, 2, 1000003)

if __name__ == "__main__":
    DURATION = 30
    cores = psutil.Process().cpu_affinity()  # 실제로 사용 가능한 코어 목록
    end = time.monotonic() + DURATION
    procs = [mp.Process(target=burn, args=(end, c)) for c in cores]
    print(f"{len(cores)}개 코어 {cores}에 각각 고정해서 부하를 겁니다")
    try:
        for p in procs:
            p.start()
        for p in procs:
            p.join()
    except KeyboardInterrupt:
        for p in procs:
            p.terminate()
    print("종료")
