from django.contrib import admin

from blog.models import Blog, Comment


class BlogAdmin(admin.ModelAdmin):
    pass


class CommentAdmin(admin.ModelAdmin):
    pass


admin.site.register(Blog, BlogAdmin)
admin.site.register(Comment, CommentAdmin)
