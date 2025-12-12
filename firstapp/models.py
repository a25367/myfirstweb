from django.db import models


class Post(models.Model):  # 一個資料表叫Post
    title = models.CharField(
        max_length=200
    )  # 欄位title紀錄標題，屬性是字元，設定最大長度為200字元
    slug = models.CharField(
        max_length=200
    )  # 欄位slug是用來連結本文章的網址，屬性是字元，設定最大長度為200字元
    body = models.TextField()  # body為文章內容
    author = models.CharField(
        max_length=200
    )  # 欄位author紀錄作者，屬性是字元，設定最大長度為200字元
    pub_date = models.DateTimeField(
        auto_now_add=True
    )  # 本文發表時間，auto_now_add=True代表使用紀錄建立時的系統時間

    class Meta:  # 此紀錄相關設定
        ordering = (
            "-pub_date",
        )  # 設定當記錄被取得時的回傳順序，以pub_date為依據，'-'表示遞減方式排序

    def __str__(self):
        return self.title  # 設定以title為顯示的代表


# Create your models here.
