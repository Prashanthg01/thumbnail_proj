import os
from multiprocessing import Process, Queue
import time
from PIL import Image


def start_producer(input, queue):
    print("start_producer called")
    for file in os.listdir(input):
        path = os.path.join(input, file)
        if not os.path.isfile(path):
            continue
        
        try:
            img = Image.open(path)
            img.thumbnail((150, 150))
            queue.put((img, file))
            print(f"start_producer added {file} {img} to queue")
        except Exception as e:
            print(f"Error {e}")

    queue.put(None)
    print("Done")

def start_consumer(output, queue):
    print("-----start_consumer called")
    total_count = 0

    for i in iter(queue.get, None):
        img, file = i
        try:
            base_name, _ = os.path.splitext(file)
            newfile = f"{base_name}-thumbnail.jpg"
            save_path = os.path.join(output, newfile)
            img.save(save_path, "JPEG")
            print(f"{newfile} Saved")
            total_count += 1
        except Exception as e:
            print(f"Error {e}")

    print(f"-----total_count: {total_count}")
    return total_count

def main():
    queue = Queue()
    print("start main")
    producer = Process(target=start_producer, args=("producer", queue))
    consumer = Process(target=start_consumer, args=("consumer", queue))
    start_time = time.time()

    producer.start()
    consumer.start()

    producer.join()
    consumer.join()

    end_time = time.time()
    print(f"completed in {end_time - start_time:.2f}")




if __name__ == "__main__":
    main()
