from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Idea

def dashboard(request):
    # Retrieve query parameters for filtering and searching
    search_query = request.GET.get('q', '').strip()
    category_filter = request.GET.get('category', '').strip()
    status_filter = request.GET.get('status', '').strip()

    # Base queryset
    ideas_qs = Idea.objects.all()

    # Apply search filter
    if search_query:
        ideas_qs = ideas_qs.filter(
            Q(title__icontains=search_query) | 
            Q(description__icontains=search_query)
        )

    # Apply category filter
    if category_filter:
        ideas_qs = ideas_qs.filter(category=category_filter)

    # Apply status filter
    if status_filter:
        ideas_qs = ideas_qs.filter(status=status_filter)

    # Calculate statistics (uncapped by filter for a true dashboard summary)
    total_ideas = Idea.objects.count()
    drafts_count = Idea.objects.filter(status='draft').count()
    in_progress_count = Idea.objects.filter(status='in_progress').count()
    completed_count = Idea.objects.filter(status='completed').count()

    context = {
        'ideas': ideas_qs,
        'search_query': search_query,
        'category_filter': category_filter,
        'status_filter': status_filter,
        'total_ideas': total_ideas,
        'drafts_count': drafts_count,
        'in_progress_count': in_progress_count,
        'completed_count': completed_count,
        'categories': Idea.CATEGORY_CHOICES,
        'statuses': Idea.STATUS_CHOICES,
    }
    return render(request, 'ideas/dashboard.html', context)

def create_idea(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        category = request.POST.get('category', 'tech').strip()
        status = request.POST.get('status', 'draft').strip()

        if title:
            Idea.objects.create(
                title=title,
                description=description,
                category=category,
                status=status
            )
    return redirect('dashboard')

def update_idea(request, idea_id):
    idea = get_object_or_404(Idea, id=idea_id)
    if request.method == 'POST':
        idea.title = request.POST.get('title', idea.title).strip()
        idea.description = request.POST.get('description', idea.description).strip()
        idea.category = request.POST.get('category', idea.category).strip()
        idea.status = request.POST.get('status', idea.status).strip()
        idea.save()
    return redirect('dashboard')

def delete_idea(request, idea_id):
    idea = get_object_or_404(Idea, id=idea_id)
    if request.method == 'POST':
        idea.delete()
    return redirect('dashboard')

