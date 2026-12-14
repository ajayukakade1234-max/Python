def admission_result(percentage , exam_score):

    if percentage >= 90 and exam_score >= 90:
        return "Admission in Elite Program"

    elif percentage >= 80 and exam_score >= 70:
        return "Admission in Standard Program"

    elif percentage >= 60 and exam_score >= 50:
        return "Admission in Basic Program"

    else:

        return "Not Eligible"

print(admission_result(82, 73))
