def pass_marks(marks):
    result = []

    for i in range(0, len(marks), 1):
        if marks[i] >= 40:
            result.append(marks[i])

    return result

marks = [25, 65, 80, 35, 90, 40]
output = pass_marks(marks)
print(output)
