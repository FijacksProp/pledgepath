from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .forms import LoginForm, PledgeForm, SignUpForm
from .models import Pledge


class PledgeLoginView(LoginView):
    template_name = 'registration/login.html'
    authentication_form = LoginForm


class PledgeLogoutView(LogoutView):
    pass


def signup(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = SignUpForm()
    return render(request, 'pledgepath/signup.html', {'form': form})


@login_required
def home(request):
    return render(
        request,
        'pledgepath/home.html',
        _list_context(request.user),
    )


@login_required
@require_POST
def create_pledge(request):
    form = PledgeForm(request.POST)
    if form.is_valid():
        pledge = form.save(commit=False)
        pledge.user = request.user
        pledge.save()
        if request.headers.get('HX-Request') == 'true':
            return render(
                request,
                'pledgepath/partials/htmx_response.html',
                _list_context(request.user),
            )
        return redirect('home')

    if request.headers.get('HX-Request') == 'true':
        context = _list_context(request.user)
        context['form'] = form
        return render(request, 'pledgepath/partials/htmx_response.html', context)

    context = _list_context(request.user)
    context['form'] = form
    return render(request, 'pledgepath/home.html', context)


@login_required
@require_POST
def delete_pledge(request, pledge_id):
    pledge = get_object_or_404(Pledge, id=pledge_id, user=request.user)
    pledge.delete()
    if request.headers.get('HX-Request') == 'true':
        return render(
            request,
            'pledgepath/partials/htmx_list_response.html',
            _list_context(request.user),
        )
    return redirect('home')


def _list_context(user):
    pledges = Pledge.objects.filter(user=user)
    today = timezone.localdate()
    locked = pledges.filter(target_date__gt=today)
    unlocked = pledges.filter(target_date__lte=today)
    return {
        'form': PledgeForm(),
        'pledges': pledges,
        'locked_count': locked.count(),
        'unlocked_count': unlocked.count(),
    }

