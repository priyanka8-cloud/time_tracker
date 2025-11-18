import time
import traceback

performance_report = {}   

def time_tracker(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        method_name = func.__name__

        try:
            result = func(*args, **kwargs)
            return result

        except Exception as e:
            with open("errors.txt", "a") as f:
                f.write(f"\nError in method: {method_name}\n")
                f.write(traceback.format_exc())
            print(f"[ERROR] Exception occurred in '{method_name}' — Logged to errors.txt")

        finally:
            end = time.time()
            total = end - start
            performance_report[method_name] = round(total, 4) #1.0953887sec

    return wrapper


class DataProcessor:

    @time_tracker
    def load_data(self):
        print("Loading data...")
        time.sleep(1)

    @time_tracker
    def clean_data(self):
        print("Cleaning data...")
        time.sleep(2)

    @time_tracker
    def transform_data(self):
        print("Transforming data...")
        time.sleep(1.5)
        raise ValueError("Transform error occurred!")

    @time_tracker
    def save_results(self):
        print("Saving results...")
        time.sleep(0.8)

processor = DataProcessor()

processor.load_data()
processor.clean_data()
processor.transform_data()
processor.save_results()

with open("performance_report.txt", "w", encoding="utf-8") as f:
    f.write("📊 PERFORMANCE REPORT\n")
    f.write("--------------------------\n")
    for method, time_taken in performance_report.items():
        f.write(f"{method}: {time_taken} seconds\n")


print("\n📊 PERFORMANCE REPORT")
print("--------------------------")
for method, time_taken in performance_report.items():
    print(f"{method}: {time_taken} seconds")

print("\n✔ performance_report.txt generated successfully!")
