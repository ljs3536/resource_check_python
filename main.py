import psutil
import os
import time

def monitor_resources():
    # 현재 실행 중인 프로세스 객체 생성
    process = psutil.Process(os.getpid())

    try:
        while True:
            # 1. 현재 프로세스의 CPU 사용량 (interval을 주어 측정)
            cpu_percent = process.cpu_percent(interval=1)
            
            # 2. 현재 프로세스의 메모리 사용량 (Bytes 단위를 MB로 변환)
            memory_info = process.memory_info().rss / (1024 * 1024)
            
            # 3. 전체 시스템 CPU 및 메모리 사용량
            system_cpu = psutil.cpu_percent(interval=None)
            system_memory = psutil.virtual_memory().percent
            
            print(f"--- 리소스 모니터링 ---")
            print(f"현재 프로세스 CPU: {cpu_percent}%")
            print(f"현재 프로세스 메모리: {memory_info:.2f} MB")
            print(f"시스템 전체 CPU: {system_cpu}%")
            print(f"시스템 전체 메모리: {system_memory}%")
            print("-" * 25)
            
            time.sleep(1) # 1초 간격으로 반복
            
    except KeyboardInterrupt:
        print("모니터링을 종료합니다.")

if __name__ == "__main__":
    monitor_resources()