from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Position, Candidate, Vote

def home_view(request):
    return render(request, 'vote/home.html')


@login_required
def vote_view(request):
    positions = Position.objects.all()

    if Vote.objects.filter(user=request.user).exists():
        messages.warning(request, "You already voted!")
        return redirect('results')

    if request.method == "POST":
        for position in positions:
            candidate_id = request.POST.get(str(position.id))

            if candidate_id and timezone.now() < position.deadline:
                Vote.objects.create(
                    user=request.user,
                    position=position,
                    candidate_id=candidate_id
                )

        messages.success(request, "Vote submitted!")
        return redirect('results')

    return render(request, 'vote/vote.html', {'positions': positions})


def results_view(request):
    positions = Position.objects.all()

    for position in positions:
        if timezone.now() < position.deadline:
            return render(request, 'vote/locked.html')

    return render(request, 'vote/results.html', {'positions': positions})
