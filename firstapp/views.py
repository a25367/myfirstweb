from django.shortcuts import render, redirect
from datetime import datetime
from firstapp.models import Post


def homepage(request):
    posts = Post.objects.all()
    now = datetime.now()
    return render(
        request, "index.html", locals()
    )  # local()把所有記憶體內的區域變數以字典型態打包起來


def showpost(
    request, slug
):  # 使用例外處理以防止輸入錯誤網址，例外時以redirect("/")返回首頁，需引入redirect
    try:
        post = Post.objects.get(slug=slug)
        if post != None:
            return render(request, "post.html", locals())
    except:
        return redirect("/")


# Create your views here.
