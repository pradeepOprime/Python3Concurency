import time
import threading

def calculate_sum_squares(n):
    sum = 0
    for i in range(1, n+1):
        sum += i**2
    print(sum) 


def sleep_a_little(seconds):
    time.sleep(seconds)

def main():
    cal_start_time = time.time()

    current_threads = []
    for i in range(5):
        max_val = (i+1)* 1000000
        t = threading.Thread(target=calculate_sum_squares, args=(max_val,))
        t.start()
        current_threads.append(t)
        #calculate_sum_squares(max_val)
    
    for i in range(len(current_threads)):
        current_threads[i].join()

    print("Calculation took {} seconds".format(time.time() - cal_start_time))

    sleep_start_time = time.time()
    current_sleep_threads = []

    for i in range(1, 6):
        ts = threading.Thread(target=sleep_a_little, args=(i,))
        ts.start()
        current_sleep_threads.append(ts)
        #sleep_a_little(i)
    
    for i in range(len(current_sleep_threads)):
        current_sleep_threads[i].join()

    print("Sleeping took {} seconds".format(time.time() - sleep_start_time)) 


if __name__ == "__main__":
    main()