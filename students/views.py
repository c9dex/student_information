from django.shortcuts import render

def student_form(request):
    if request.method == 'POST':
        student_name = request.POST.get('student_name', '').strip()
        student_id = request.POST.get('student_id', '').strip()

        if not student_name or not student_id:
            return render(request, 'students/form.html', {
                'error': 'Student Name and Student ID are required.'
            })

        context = {
            'student_name': student_name,
            'student_id': student_id,
            'major': request.POST.get('major'),
            'standing': request.POST.get('standing'),
            'languages': request.POST.getlist('languages'),
            'graduation_year': request.POST.get('graduation_year'),
            'comments': request.POST.get('comments'),
        }

        return render(request, 'students/results.html', context)

    return render(request, 'students/form.html')