# quiz_app/views.py
from django.shortcuts import render, get_object_or_404
from .models import Quiz, Question, Choice, Result
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect
 
 

# In your views.py
def quiz_result(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    questions = quiz.question_set.all()
    total_questions = questions.count()
    correct_answers = 0
    question_results = []

    for question in questions:
        user_answer_id = request.POST.get(f'question_{question.id}')
        user_answer = get_object_or_404(Choice, id=user_answer_id) if user_answer_id else None
        correct_answer = question.choice_set.filter(is_correct=True).first()
        
        is_correct = user_answer and user_answer.is_correct
        if is_correct:
            correct_answers += 1
            
        question_results.append({
            'question': question,
            'user_answer': user_answer,
            'correct_answer': correct_answer,
            'is_correct': is_correct,
            'all_choices': question.choice_set.all()
        })

    score = (correct_answers / total_questions) * 100 if total_questions > 0 else 0
    wrong_answers = total_questions - correct_answers

    context = {
        'quiz': quiz,
        'score': round(score, 1),
        'correct_answers': correct_answers,
        'wrong_answers': wrong_answers,
        'total_questions': total_questions,
        'question_results': question_results,
    }
    
    return render(request, 'quiz_app/result.html', context)

def signup_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')  # redirect to login page after signup
    else:
        form = UserCreationForm()
    return render(request, "signup.html", {"form": form})


def home(request):
    quizzes = Quiz.objects.all()
    return render(request, "home.html", {"quizzes": quizzes})

@login_required
def take_quiz(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    questions = quiz.question_set.all()

    if request.method == "POST":
        correct = 0
        total = questions.count()

        # Calculate correct answers
        for question in questions:
            selected_choice_id = request.POST.get(f"question_{question.id}")
            if selected_choice_id:
                try:
                    selected_choice = Choice.objects.get(id=selected_choice_id)
                    if selected_choice.is_correct:
                        correct += 1
                except Choice.DoesNotExist:
                    pass

        wrong = total - correct
        score = round((correct / total) * 100, 2) if total > 0 else 0

        # Save result to database
        Result.objects.create(
            user=request.user,
            quiz=quiz,
            score=score
        )

        context = {
            "quiz": quiz,
            "correct": correct,
            "wrong": wrong,
            "total": total,
            "score": score,
        }

        return render(request, "result.html", context)

    return render(request, "take_quiz.html", {
        "quiz": quiz,
        "questions": questions
    })


# quiz_app/views.py
def submit_quiz(request, quiz_id):
    if request.method == 'POST':
        quiz = get_object_or_404(Quiz, id=quiz_id)
        questions = quiz.question_set.all()
        total_questions = questions.count()
        correct_answers = 0
        question_results = []

        for question in questions:
            user_answer_id = request.POST.get(f'question_{question.id}')
            user_answer = get_object_or_404(Choice, id=user_answer_id) if user_answer_id else None
            correct_answer = question.choice_set.filter(is_correct=True).first()
            
            is_correct = user_answer and user_answer.is_correct
            if is_correct:
                correct_answers += 1
                
            question_results.append({
                'question': question,
                'user_answer': user_answer,
                'correct_answer': correct_answer,
                'is_correct': is_correct,
                'all_choices': question.choice_set.all()
            })

        score = (correct_answers / total_questions) * 100 if total_questions > 0 else 0
        wrong_answers = total_questions - correct_answers

        context = {
            'quiz': quiz,
            'score': round(score, 1),
            'correct_answers': correct_answers,
            'wrong_answers': wrong_answers,
            'total_questions': total_questions,
            'question_results': question_results,  # Make sure this is included
        }
        
        return render(request, 'quiz_app/result.html', context)
    else:
        return redirect('take_quiz', quiz_id=quiz_id)

