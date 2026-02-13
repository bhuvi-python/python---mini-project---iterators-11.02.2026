#Mini Project 3: Infinite Fibonacci Generator
# def fibonacci_generator():
#     a, b = 0, 1
#     while True:
#         yield a
#         a, b = b, a + b   # Move to next Fibonacci number


# # Using the generator
# fib_gen = fibonacci_generator()

# # Generate the first 10 Fibonacci numbers
# for _ in range(10):
#     print(next(fib_gen))

#Mini Project 4: Log File Reader
# def log_reader(filename, keyword):
#     with open(filename, "r") as file:
#         for line in file:
#             if keyword in line:
#                 yield line.strip()


# # Create a sample log file (for testing)
# with open("server_logs.txt", "w") as file:
#     file.write("""INFO: Server started successfully
# ERROR: Database connection failed
# WARNING: High memory usage detected
# ERROR: User authentication failed
# INFO: Request processed successfully
# """)


# # Using the generator
# log_gen = log_reader("server_logs.txt", "ERROR")

# # Print all error messages
# for error_line in log_gen:
#     print(error_line)

#Mini Project 5: Timing Function Decorator
# import time

# # Decorator function
# def timer_decorator(func):
#     def wrapper(*args, **kwargs):
#         start_time = time.time()          # Start time
#         result = func(*args, **kwargs)    # Call actual function
#         end_time = time.time()            # End time

#         print(f"{func.__name__} executed in {end_time - start_time:.4f} seconds")
#         return result
#     return wrapper


# # Example function to demonstrate decorator
# @timer_decorator
# def long_running_function():
#     time.sleep(2)   # Simulate time-consuming task
#     return "Task Completed"


# # Call the decorated function
# print(long_running_function())

#Mini Project 6: Access Control Decorator
#Decorator for access control based on role
# def role_required(role):
#     def decorator(func):
#         def wrapper(user_role, *args, **kwargs):
#             if user_role != role:
#                 raise PermissionError(f"Access Denied: {role} role required")
 
#             return func(user_role, *args, **kwargs)
#         return wrapper
#     return decorator


# # Example function
# @role_required("admin")
# def delete_user(user_role, username):
#     return f"User {username} has been deleted."


# # Test with different roles
# try:
#     print(delete_user("admin", "john_doe"))   # Allowed
#     print(delete_user("guest", "john_doe"))   # Denied
# except PermissionError as e:
#     print(e)

#Mini Project Task 7: Custom Playlist Iterator
# class PlaylistIterator:
#     def __init__(self, songs):
#         self.songs = songs
#         self.index = 0

#     def __iter__(self):
#         return self

#     def __next__(self):
#         song = self.songs[self.index]
#         self.index = (self.index + 1) % len(self.songs)
#         return song

#     def prev(self):
#         self.index = (self.index - 1) % len(self.songs)
#         return self.songs[self.index]


# # ===== EXECUTION PART (IMPORTANT) =====
# playlist = ["Song A", "Song B", "Song C"]
# player = PlaylistIterator(playlist)

# print(next(player))
# print(next(player))
# print(player.prev())


# Mini Project Task 8: Batch Data Processor
# class BatchDataIterator:
#     def __init__(self, data, batch_size):
#         self.data = data
#         self.batch_size = batch_size
#         self.index = 0

#     def __iter__(self):
#         return self

#     def __next__(self):
#         if self.index >= len(self.data):
#             raise StopIteration

#         start = self.index
#         end = min(self.index + self.batch_size, len(self.data))
#         self.index = end

#         return self.data[start:end]


# # ===== EXECUTION PART =====
# students = [
#     "Asha", "Rahul", "Kiran", "Meena",
#     "Vikram", "Anita", "Ravi", "Sneha"
# ]

# processor = BatchDataIterator(students, 3)

# for batch in processor:
#     print("Processing batch:", batch)


# Mini Project 9: CSV File Data Streamer
# import csv

# # ==============================
# # Step 1: Create sample CSV file
# # ==============================
# with open("employees.csv", "w", newline="") as file:
#     file.write("""Name,Salary,Department
# Alice,60000,IT
# Bob,45000,HR
# Charlie,75000,Finance
# David,40000,Marketing
# Emma,90000,IT
# """)


# # ==========================================
# # Step 2: Generator to read CSV line by line
# # ==========================================
# def csv_reader(filename, min_salary=None):
#     with open(filename, "r", newline="") as file:
#         reader = csv.DictReader(file)

#         for row in reader:
#             if min_salary is None or int(row["Salary"]) > min_salary:
#                 yield row


# # ==================================
# # Step 3: Use generator and print data
# # ==================================
# print("Employees with Salary > 50000:\n")

# for employee in csv_reader("employees.csv", min_salary=50000):
#     print(employee)

# Mini Project 10: Paginated API Data Fetcher
# Simulated paginated API response
# def api_data_fetcher():
#     pages = [
#         [
#             {"id": 1, "name": "Alice"},
#             {"id": 2, "name": "Bob"}
#         ],
#         [
#             {"id": 3, "name": "Charlie"},
#             {"id": 4, "name": "David"}
#         ],
#         [
#             {"id": 5, "name": "Emma"}
#         ],
#         []   # No more data
#     ]

#     for page in pages:
#         if not page:
#             print("No more pages available.")
#             break
#         yield page


# # ===== EXECUTION =====
# print("Fetching API data page by page:\n")

# for page_data in api_data_fetcher():
#     print("New Page:")
#     for item in page_data:
#         print(item)
#     print("-" * 40)



# # Mini Project 11: Lazy Loading Image Viewer
# import os
# from PIL import Image

# # Get folder path relative to this script
# BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# IMAGE_FOLDER = os.path.join(BASE_DIR, "images")

# def lazy_load_images(folder_path):
#     for filename in os.listdir(folder_path):
#         if filename.lower().endswith((".png", ".jpg", ".jpeg")):
#             path = os.path.join(folder_path, filename)
#             yield Image.open(path)


# print("Loading images...\n")

# for img in lazy_load_images(IMAGE_FOLDER):
#     img.show()
#     input("Press Enter for next image...")



# Mini Project 12: Log File Parser
# Create sample log file
with open("server_logs.txt", "w") as file:
    file.write("""INFO: Server started
ERROR: Database failed
WARNING: Memory high
INFO: Request processed
ERROR: Login failed
""")


# Generator to filter log entries
def filter_log_entries(filename, *keywords):
    with open(filename, "r") as file:
        for line in file:
            if any(keyword in line for keyword in keywords):
                yield line.strip()


# ===== EXECUTION =====
print("Filtered log entries:\n")

for log in filter_log_entries("server_logs.txt", "ERROR", "WARNING"):
    print(log)
