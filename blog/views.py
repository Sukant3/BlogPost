from django.shortcuts import render, get_object_or_404, redirect
from rest_framework import viewsets, filters
from rest_framework.pagination import PageNumberPagination
from django_filters.rest_framework import DjangoFilterBackend
from .models import BlogPost
from .serializers import BlogPostSerializer
from django.core.paginator import Paginator


# --- Custom Pagination Class ---
class BlogPagination(PageNumberPagination):
    page_size = 5  # Number of posts per page (API)
    page_size_query_param = 'page_size'
    max_page_size = 50


# --- API ViewSet with Filtering, Searching, Ordering, Pagination ---
class BlogPostViewSet(viewsets.ModelViewSet):
    queryset = BlogPost.objects.all().order_by('-created_at')
    serializer_class = BlogPostSerializer

    # Enable filtering, searching, and ordering
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]

    # Allow filtering on all fields
    filterset_fields = '__all__'

    # Allow searching by title, content, or author
    search_fields = ['title', 'content', 'author']

    # Allow ordering by any field
    ordering_fields = '__all__'

    # Add pagination
    pagination_class = BlogPagination


# --- HTML Views (for Template Rendering) ---
def home(request):
    search_query = request.GET.get('search', '')
    sort_option = request.GET.get('sort', '')

    posts = BlogPost.objects.all()

    # Filter by search (title or author)
    if search_query:
        posts = posts.filter(
            Q(title__icontains=search_query) | Q(author__icontains=search_query)
        )

    # Sort logic
    if sort_option == 'oldest':
        posts = posts.order_by('created_at')
    else:
        posts = posts.order_by('-created_at')

    # Pagination
    paginator = Paginator(posts, 5)  # 5 posts per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'blog/home.html', {'posts': page_obj})

def post_detail(request, pk):
    post = get_object_or_404(BlogPost, pk=pk)
    return render(request, 'blog/post_detail.html', {'post': post})


def create_post(request):
    if request.method == "POST":
        title = request.POST.get('title')
        content = request.POST.get('content')
        author = request.POST.get('author')
        if title and content and author:
            BlogPost.objects.create(title=title, content=content, author=author)
            return redirect('home')
    return render(request, 'blog/create_post.html')
