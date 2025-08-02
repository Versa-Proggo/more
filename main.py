# class IOString:
#     def __init__(self):
#         self.str1 = ""
#     def get_str(self):
#         self.str1 = input("ENTER A STRING: ")    
#     def print_str(self):
#         print(f"{self.str1} in upper case is {self.str1.upper()} ")
# str1 = IOString()
# str1.get_str()
# str1.print_str()
class Employee:
    def __init__(self):
        print("Employee created(plz dont tell the FBI plz this is illegal)")
    def __del__(self):
        print("Thanos called with the Infinity Gauntlet")
def Create_obj():
    print("Lab growing Emloyee in progress")
    obj = Employee()
    print("GROWING COMPLETE")
    return obj
print("Preparing for lab growing Employee")
obj = Create_obj()
print("Process finished")
del obj