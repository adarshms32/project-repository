from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Project
from .forms import ProjectForm
from django.contrib.auth.decorators import login_required
from django.http import Http404

# ==========================================================
# == THIS VIEW HAS BEEN MODIFIED
# ==========================================================
def project_list(request):
    q = request.GET.get('q', '').strip()
    status = request.GET.get('status', '').strip() or 'all'
    visibility = request.GET.get('visibility', '').strip() or 'all'

    if request.user.is_authenticated:
        projects = Project.objects.filter(Q(visibility='public') | Q(student=request.user) | Q(professor=request.user)).distinct()
    else:
        projects = Project.objects.filter(visibility='public')

    # --- UPDATED SEARCH LOGIC ---
    if q:
        # This new query searches the title, the student's username, AND the professor's username.
        # The '__icontains' part makes the search case-insensitive.
        projects = projects.filter(
            Q(title__icontains=q) |
            Q(student__username__icontains=q) |
            Q(professor__username__icontains=q)
        ).distinct() # Use distinct() to avoid duplicate results
    # ----------------------------

    if status and status.lower() != 'all':
        projects = projects.filter(status__iexact=status)

    if visibility and visibility.lower() != 'all':
        projects = projects.filter(visibility__iexact=visibility)

    return render(request, 'projects/project_list.html', {'projects': projects, 'q': q, 'status': status, 'visibility': visibility})


# ==========================================================
# == NO CHANGES TO THE VIEWS BELOW
# ==========================================================
@login_required
def project_create(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            proj = form.save(commit=False)
            if request.user.role == 'student':
                proj.student = request.user
            elif request.user.role == 'professor':
                # This logic seems incomplete, you might want to assign the professor here
                pass
            try:
                proj.save()
                form.save_m2m()
                return redirect('project_list')
            except Exception as e:
                form.add_error(None, f"Error saving project: {str(e)}")
    else:
        initial = {}
        if request.user.role == 'student':
            initial['student'] = request.user
        form = ProjectForm(initial=initial)
    return render(request, 'projects/project_form.html', {'form': form})

@login_required
def project_update(request, id):
    project = get_object_or_404(Project, id=id)
    is_owner = (request.user == project.student or request.user == project.professor)
    if not is_owner and not request.user.is_superuser:
        raise Http404
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES, instance=project)
        if form.is_valid():
            form.save()
            return redirect('project_detail', id=project.id)
    else:
        form = ProjectForm(instance=project)
    return render(request, 'projects/project_form.html', {'form': form})

@login_required
def project_delete(request, id):
    project = get_object_or_404(Project, id=id)
    # --- TYPO CORRECTED HERE ---
    is_owner = (request.user == project.student or request.user == project.professor)
    if not is_owner and not request.user.is_superuser:
        raise Http404
    if request.method == 'POST':
        project.delete()
        return redirect('project_list')
    return render(request, 'projects/project_delete.html', {'project': project})

def project_detail(request, id):
    project = get_object_or_404(Project, id=id)
    is_owner = False
    if request.user.is_authenticated:
        is_owner = (request.user == project.student or request.user == project.professor)
    if project.visibility != 'public' and not is_owner and not request.user.is_superuser:
        raise Http404
    return render(request, 'projects/project_detail.html', {'project': project})

@login_required
def my_contributions(request):
    projects = Project.objects.filter(
        Q(student=request.user) | Q(professor=request.user)
    ).distinct().order_by('-start_date')
    context = {'projects': projects}
    return render(request, 'projects/my_contributions.html', context)

@login_required
def toggle_star(request, id):
    project = get_object_or_404(Project, id=id)
    user = request.user
    if user in project.starred_by.all():
        project.starred_by.remove(user)
    else:
        project.starred_by.add(user)
    return redirect(request.META.get('HTTP_REFERER', 'project_list'))

@login_required
def starred_projects(request):
    projects = request.user.starred_projects.all().order_by('-start_date')
    context = {'projects': projects}
    return render(request, 'projects/starred_projects.html', context)

