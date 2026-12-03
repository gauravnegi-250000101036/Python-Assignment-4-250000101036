# User-defined module for Question 49
def calculate_result(marks):
    total = sum(marks)
    average = total / len(marks) if marks else 0
    # Assumes each subject is marked out of 100.
    percentage = (total / (len(marks) * 100)) * 100 if marks else 0
    return total, average, percentage
