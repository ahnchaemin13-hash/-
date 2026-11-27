import time
import psutil

DURATION = 30       # 유지 시간(초)
RAM_PERCENT = 50    # 현재 '사용 가능한' 메모리의 몇 %를 쓸지
CHUNK_MB = 100
TOUCH = False       # True면 점유 후 계속 읽고 써서 메모리 대역폭에도 부하

if __name__ == "__main__":
    avail = psutil.virtual_memory().available
    target = int(avail * RAM_PERCENT / 100)
    chunk = CHUNK_MB * 1024 * 1024

    print(f"목표: {target / 1024**3:.2f} GB (사용 가능 {avail / 1024**3:.2f} GB 중 {RAM_PERCENT}%)")

    chunks = []
    allocated = 0
    try:
        # 0이 아닌 값으로 채워서 실제 물리 메모리를 점유
        while allocated + chunk <= target:
            chunks.append(bytearray(b"\xff") * chunk)
            allocated += chunk
            print(f"\r점유 중: {allocated / 1024**3:.2f} GB", end="", flush=True)
        print(f"\n{DURATION}초간 유지합니다")

        end = time.monotonic() + DURATION
        while time.monotonic() < end:
            if TOUCH:
                for c in chunks:
                    c[::4096] = b"\x00" * len(c[::4096])  # 페이지마다 쓰기
            else:
                time.sleep(0.5)
    except KeyboardInterrupt:
        pass
    finally:
        chunks.clear()
        print("해제 완료, 종료")
