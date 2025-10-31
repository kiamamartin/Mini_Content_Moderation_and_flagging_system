from django.shortcuts import render, redirect
from .models import Post , Flag
from .utils import moderate_content, cache_flag

def create_post(request):
    if request.method == "POST":
        user = request.POST.get("user")
        content = request.POST.get("content")
        
        post = Post.objects.create(user=user, content=content)  
        reasons = moderate_content(content)
        
        if reasons:
            post.is_flagged = True
            post.save()
            Flag.objects.create(post=post, reason=" | ".join(reasons))
            cache_flag(post.id, post.content, reasons)
            
        return redirect("flagged_posts")
    return render(request, "posts/post_form.html")


def flagged_posts(request):
    flagged = Post.objects.filter(is_flagged=True)
    return render(request, "posts/flagged_posts.html", {"flagged_posts": flagged})    
