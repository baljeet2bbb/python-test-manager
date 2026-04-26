test_cases = [
    {"id": "TC001", "name": "Login Task", "status": "Pass", "priority": "high"},
    {"id": "TC002", "name": "Logout Task", "status": "Fail", "priority": "Medium"},
    {"id": "TC003", "name": "Search Task", "status": "Pass", "priority": "low"},
    {"id": "TC004", "name": "Payment Task", "status": "Pass", "priority": "high"}
]

print("===== ALL TEST CASES =====")
for test in test_cases:
    print(test["id"], "|", test["name"], "|", test["status"], "|", test["priority"])

tc_id = input("Enter test case id to update: ")
for test in test_cases:
    if test["id"] == tc_id:
        new_status = input("Enter new status: ")
        test["status"] = new_status
        print("New Status Updated Successfully!!")

pass_count = 0
fail_count = 0

for test in test_cases:
    if test["status"] == "Pass":
        pass_count += 1
    else:
        fail_count += 1

print("===== FINAL REPORT =====")
print("Pass Count:", pass_count)
print("Fail Count:", fail_count)
