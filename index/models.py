from django.db import models


# 用户[管理员]
class User(models.Model):
    phone = models.CharField('账号', max_length=20, primary_key=True)
    username = models.CharField('用户名称', max_length=15)
    password = models.CharField('密码', max_length=20)
    image = models.ImageField(upload_to='picture/', verbose_name="头像")
    email = models.EmailField('邮箱')
    create_date = models.DateField('创建时间', auto_now_add=True)
    alter_date = models.DateField('更新时间', auto_now=True)

    class Meta:
        db_table = 'User'
        verbose_name = '用户'
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.phone


# 资讯
class Information(models.Model):
    title = models.CharField('标题', max_length=50)
    content = models.TextField('文章内容')
    source = models.CharField('发布人', max_length=20)
    browse = models.IntegerField('浏览量')
    release = models.DateField('发布时间', auto_now_add=True)
    status = models.BooleanField('状态', default=True)

    class Meta:
        db_table = 'Information'
        verbose_name = '资讯'
        verbose_name_plural = verbose_name

    def __int__(self):
        return self.id

    def aaa(self):
        return self.comment_set.count()


# 红色故事
class Story(models.Model):
    title = models.CharField('标题', max_length=50)
    image = models.ImageField('封面', upload_to='static/')
    content = models.TextField('文章内容')
    source = models.CharField('发布人', max_length=20)
    browse = models.IntegerField('浏览量')
    release = models.DateField('发布时间', auto_now_add=True)
    status = models.BooleanField('状态', default=True)

    class Meta:
        db_table = 'Story'
        verbose_name = '红色故事'
        verbose_name_plural = verbose_name

    def __int__(self):
        return self.id

    def aaa(self):
        return self.comment_set.count()


# 分类
class Classify(models.Model):
    name = models.CharField('分类名称', max_length=50)
    CLASS_CHOICE = (
        (0, '展览藏品'),
        (1, '陈列')
    )
    xiangqing = models.SmallIntegerField(choices=CLASS_CHOICE, verbose_name="详情")

    class Meta:
        db_table = 'Classify'
        verbose_name = '分类'
        verbose_name_plural = verbose_name

    def __int__(self):
        return self.id


# 展览藏品
class Treasure(models.Model):
    title = models.CharField('名称', max_length=30)
    image = models.ImageField('封面', upload_to='static/')
    content = models.TextField('详情')
    source = models.CharField('发布人', max_length=20)
    browse = models.IntegerField('浏览量')
    release = models.DateField('发布时间', auto_now_add=True)
    status = models.BooleanField('状态', default=True)
    classify = models.ForeignKey(Classify, on_delete=models.SET_NULL, null=True, verbose_name="所属分类")

    class Meta:
        db_table = 'Treasure'
        verbose_name = '藏品'
        verbose_name_plural = verbose_name

    def __int__(self):
        return self.id

    def aaa(self):
        return self.comment_set.count()


# 评论
class Comment(models.Model):
    article_id = models.ForeignKey(Information, on_delete=models.SET_NULL, null=True, verbose_name='评论文章')
    story_id = models.ForeignKey(Story, on_delete=models.SET_NULL, null=True, verbose_name='评论红色故事')
    treasure_id = models.ForeignKey(Treasure, on_delete=models.SET_NULL, null=True, verbose_name='评论展览藏品')
    name = models.CharField('用户名称', max_length=20)
    content = models.CharField('评论内容', max_length=200)
    create_time = models.DateField('评论时间', auto_now_add=True)

    class Meta:
        db_table = 'comment'
        verbose_name = '资讯评论'
        verbose_name_plural = verbose_name

    def __int__(self):
        return self.id


# 陈列
class Display(models.Model):
    title = models.CharField('名称', max_length=30)
    image = models.ImageField('陈列图片', upload_to='static/')
    classify = models.ForeignKey(Classify, on_delete=models.SET_NULL, null=True, verbose_name="所属分类")
    status = models.BooleanField('状态', default=True)
    release = models.DateField('发布时间', auto_now_add=True)

    class Meta:
        db_table = 'Display'
        verbose_name = '陈列'
        verbose_name_plural = verbose_name

    def __int__(self):
        return self.id


# 留言表
class Message(models.Model):
    name = models.CharField('姓名', max_length=20)
    email = models.EmailField('邮箱')
    phone = models.CharField('手机号', max_length=20)
    content = models.TextField('留言内容')

    class Meta:
        db_table = 'Message'
        verbose_name = '留言表'
        verbose_name_plural = verbose_name

    def __int__(self):
        return self.id


# 纪念馆 纪念馆概述 入馆须知 开关时间 闭关时间
class Memorial(models.Model):
    enter = models.CharField('入馆时间', max_length=15)
    close = models.CharField('关馆时间', max_length=15)
    stop = models.CharField('停止入馆时间', max_length=15)
    phone = models.CharField('服务电话', max_length=20)
    hint = models.CharField('温馨提示', max_length=20)
    traffic = models.CharField('交通', max_length=500)
    inform = models.TextField('参观须知')
    summarize = models.TextField('纪念馆介绍')

    class Meta:
        db_table = 'Memorial'
        verbose_name = '纪念馆'
        verbose_name_plural = verbose_name

    def __int__(self):
        return self.id
