from django.core.paginator import Paginator
from django.shortcuts import render, redirect
from django.urls import reverse
from django.views import View
from .models import *


# Create your views here.


def home(request):
    lists = Information.objects.filter(status=True).order_by('?')[0:6]
    displays = Display.objects.filter(status=True).order_by('?')[0:3]

    memo = Memorial.objects.get(id=1)

    storys = Story.objects.filter(status=True).order_by('?')[0:3]
    return render(request, 'home.html', locals())


''' 新闻资讯 '''


def list(request):
    list = Information.objects.filter(status=True)

    paginator = Paginator(list, 8)
    cur_page = request.GET.get('page', 1)
    list = paginator.page(cur_page)

    memo = Memorial.objects.get(id=1)
    recommend_list = Information.objects.filter(status=True).order_by('?')[0:4]
    recommend_treasure = Treasure.objects.filter(status=True).order_by('?')[0:6]

    return render(request, 'list.html', locals())


def cont(request, id):
    detail = Information.objects.get(id=id)

    # 浏览量变化
    detail.browse += 5
    detail.save()

    # 评论
    comment_list = Comment.objects.filter(article_id_id=id)
    # 随机获取上一个和下一个
    type = "资讯动态"
    lists = Information.objects.filter(status=True).exclude(id__exact=id).order_by('?')
    print(lists, '===================')
    first = lists.first()
    last = lists.last()
    print(first, last, '-------------')

    memo = Memorial.objects.get(id=1)
    recommend_list = Information.objects.filter(status=True).order_by('?')[0:4]
    recommend_treasure = Treasure.objects.filter(status=True).order_by('?')[0:6]
    return render(request, 'cont.html', locals())


def cont_story(request, id):
    detail = Story.objects.get(id=id)

    # 浏览量变化
    detail.browse += 5
    detail.save()

    # 评论
    comment_list = Comment.objects.filter(story_id=id)
    # 随机获取上一个和下一个
    type = "红色故事"
    lists = Story.objects.filter(status=True).exclude(id__exact=id).order_by('?')
    print(lists, '===================')
    first = lists.first()
    last = lists.last()
    print(first, last, '-------------')

    memo = Memorial.objects.get(id=1)
    recommend_list = Information.objects.filter(status=True).order_by('?')[0:4]
    recommend_treasure = Treasure.objects.filter(status=True).order_by('?')[0:6]
    return render(request, 'cont.html', locals())


def cont_treashre(request, id):
    detail = Treasure.objects.get(id=id)

    # 浏览量变化
    detail.browse += 5
    detail.save()

    # 评论
    comment_list = Comment.objects.filter(treasure_id=id)
    # 随机获取上一个和下一个
    type = "展览藏品"
    lists = Treasure.objects.filter(status=True).exclude(id__exact=id).order_by('?')
    print(lists, '===================')
    first = lists.first()
    last = lists.last()
    print(first, last, '-------------')

    memo = Memorial.objects.get(id=1)
    recommend_list = Information.objects.filter(status=True).order_by('?')[0:4]
    recommend_treasure = Treasure.objects.filter(status=True).order_by('?')[0:6]
    return render(request, 'cont.html', locals())


# comment
def comment(request, id):
    try:
        Comment.objects.create(article_id_id=id, name=request.POST['name'], content=request.POST['content'])
    except Exception as e:
        print('新增评论错误', e)
    return redirect(f'/cont/{id}')


def comment_story(request, id):
    try:
        Comment.objects.create(story_id_id=id, name=request.POST['name'], content=request.POST['content'])
    except Exception as e:
        print('新增评论错误', e)
    return redirect(reverse('cont_story', kwargs={'id': int(id)}))


def comment_treasure(request, id):
    try:
        Comment.objects.create(treasure_id_id=id, name=request.POST['name'], content=request.POST['content'])
    except Exception as e:
        print('新增评论错误', e)
    return redirect(reverse('cont_treashre', kwargs={'id': int(id)}))


def display(request, id):
    types = Classify.objects.filter(xiangqing=1)

    lists = Display.objects.filter(status=True, classify_id=id)

    paginator = Paginator(lists, 8)
    cur_page = request.GET.get('page', 1)
    list = paginator.page(cur_page)

    memo = Memorial.objects.get(id=1)
    recommend_list = Information.objects.filter(status=True).order_by('?')[0:4]
    recommend_treasure = Treasure.objects.filter(status=True).order_by('?')[0:6]
    return render(request, 'display.html', locals())


# 手迹
def script(request, id):
    types = Classify.objects.filter(xiangqing=0)
    detail = Classify.objects.get(id=id)

    lists = Treasure.objects.filter(status=True, classify_id=id)

    paginator = Paginator(lists, 8)
    cur_page = request.GET.get('page', 1)
    list = paginator.page(cur_page)

    memo = Memorial.objects.get(id=1)
    recommend_list = Information.objects.filter(status=True).order_by('?')[0:4]
    recommend_treasure = Treasure.objects.filter(status=True).order_by('?')[0:6]
    return render(request, 'script.html', locals())


# 开放时间
def dispark(request):
    memo = Memorial.objects.get(id=1)
    return render(request, 'open.html', locals())


def know(request):
    memo = Memorial.objects.get(id=1)
    return render(request, 'know.html', locals())


def introduce(request):
    memo = Memorial.objects.get(id=1)
    return render(request, 'introduce.html', locals())


# 红色故事
def story(request):
    list = Story.objects.filter(status=True)

    paginator = Paginator(list, 8)
    cur_page = request.GET.get('page', 1)
    list = paginator.page(cur_page)

    memo = Memorial.objects.get(id=1)
    recommend_list = Information.objects.filter(status=True).order_by('?')[0:4]
    recommend_treasure = Treasure.objects.filter(status=True).order_by('?')[0:6]
    return render(request, 'story.html', locals())


# 留言
def message(request):
    if request.method == 'POST':
        try:
            Message.objects.create(name=request.POST['name'], email=request.POST['email'], phone=request.POST['phone'],
                                   content=request.POST['content'])
        except Exception as e:
            print("插入错误", e)
        return redirect(reverse('message'))
    return render(request, 'message.html', locals())


# 交通
def traffic(request):
    memo = Memorial.objects.get(id=1)
    return render(request, 'traffic.html', locals())


''' 后台 '''


# 登录


class Login(View):
    def get(self, request):
        if request.session.get('phone', None):
            return redirect('setting')
        return render(request, 'abc/login.html', locals())

    def post(self, request):
        phone = request.POST['phone']
        password = request.POST['password']
        try:
            user = User.objects.get(phone=phone)
        except Exception as e:
            return render(request, 'abc/login.html', {"error": "账号或密码错误"})
        if password != user.password:
            return render(request, 'abc/login.html', {"error": "账号或密码错误"})
        # 存储
        request.session['phone'] = phone
        request.session['username'] = user.username
        return redirect('setting')


# 个人信息


class Profile(View):
    def get(self, request):
        phone = request.session.get('phone', None)
        user = User.objects.get(phone=phone)
        return render(request, 'abc/profile.html', locals())

    def post(self, request):
        phone = request.session.get('phone', None)
        user = User.objects.get(phone=phone)

        picture_obj = request.FILES.get('image', None)
        print(picture_obj, '----------------')
        if picture_obj == None:
            # 上传
            user.phone = request.POST['phone']
            user.email = request.POST['email']
            user.username = request.POST['username']
            user.save()
        else:
            new_picture = 'picture/' + picture_obj.name
            # 上传
            path = 'static/' + new_picture
            with open(path, 'wb') as f:
                for content in picture_obj.chunks():
                    f.write(content)
            # 上传
            user.phone = request.POST['phone']
            user.email = request.POST['email']
            user.username = request.POST['username']
            user.image = new_picture
            user.save()
        request.session['phone'] = request.POST['phone']
        request.session['username'] = request.POST['username']
        print("更新成功", request.session['phone'])
        return redirect(reverse('profile'))


class Edit_Pwd(View):
    def get(self, request):
        return render(request, 'abc/edit_pwd.html', locals())

    def post(self, request):
        phone = request.session.get('phone', None)
        user = User.objects.get(phone=phone)
        if request.POST['newpwd'] != request.POST['confirmpwd']:
            return render(request, 'abc/edit_pwd.html', {'error': '两次密码输入不一致'})
        if user.password != request.POST['oldpwd']:
            return render(request, 'abc/edit_pwd.html', {'error': '密码输入错误'})
        # 修改
        try:
            user.password = request.POST['newpwd']
            user.save()
        except Exception as e:
            print('修改错误', e)
        return redirect('edit_pwd')


# 退出登录
def quit(request):
    del request.session['phone']
    del request.session['username']
    return redirect('login')


def list_back(request):
    keyword = request.GET.get('keyword', None)
    if keyword:
        list = Information.objects.filter(title__icontains=keyword)
    else:
        list = Information.objects.all()

    paginator = Paginator(list, 8)
    cur_page = request.GET.get('page', 1)
    list = paginator.page(cur_page)
    return render(request, 'abc/list_bage.html', locals())


class List_ADD(View):
    def get(self, request):
        return render(request, 'abc/list_add.html', locals())

    def post(self, request):
        print("内容:     ", request.POST['mytextarea'])
        try:
            Information.objects.create(title=request.POST['title'], content=request.POST['mytextarea'],
                                       source=request.POST['source'], browse=request.POST['browse'],
                                       status=request.POST['status'])
        except Exception as e:
            print("插入错误", e)
        return redirect(reverse('list_add'))


''' 编辑 '''


class List_Edit(View):
    def get(self, request, id):
        details = Information.objects.get(id=id)
        return render(request, 'abc/list_edit.html', locals())

    def post(self, request, id):
        details = Information.objects.get(id=id)
        details.title = request.POST['title']
        details.status = request.POST['status']
        details.browse = request.POST['browse']
        details.content = request.POST['mytextarea']
        details.source = request.POST['source']
        details.save()
        print("更新成功")
        return redirect(reverse('list_back'))


''' 查看 '''


def list_show(request, id):
    details = Information.objects.get(id=id)
    return render(request, 'abc/list_show.html', locals())


''' 资讯评论管理 '''


def list_comment(request):
    comment_list = Comment.objects.filter(article_id__isnull=False)

    tit = "资讯动态评论管理"
    paginator = Paginator(comment_list, 10)
    cur_page = request.GET.get('page', 1)
    list = paginator.page(cur_page)
    return render(request, 'abc/comment_bage.html', locals())


def story_comment(request):
    comment_list = Comment.objects.filter(story_id__isnull=False)
    tit = "红色故事评论管理"
    paginator = Paginator(comment_list, 10)
    cur_page = request.GET.get('page', 1)
    list = paginator.page(cur_page)
    return render(request, 'abc/comment_bage.html', locals())


def treasure_comment(request):
    comment_list = Comment.objects.filter(treasure_id__isnull=False)
    tit = "展览藏品评论管理"

    paginator = Paginator(comment_list, 10)
    cur_page = request.GET.get('page', 1)
    list = paginator.page(cur_page)
    return render(request, 'abc/comment_bage.html', locals())


def comment_del(request, id):
    try:
        comment = Comment.objects.get(id=id)
        comment.delete()
    except:
        print("删除失败")
    return redirect(reverse('comment_back'))


def comment_story_del(request, id):
    try:
        comment = Comment.objects.get(id=id)
        comment.delete()
    except:
        print("删除失败")
    return redirect(reverse('story_comment'))


def comment_treasure_del(request, id):
    try:
        comment = Comment.objects.get(id=id)
        comment.delete()
    except:
        print("删除失败")
    return redirect(reverse('treasure_comment'))


def story_back(request):
    keyword = request.GET.get('keyword', None)
    if keyword:
        list = Story.objects.filter(title__icontains=keyword)
    else:
        list = Story.objects.all()

    paginator = Paginator(list, 8)
    cur_page = request.GET.get('page', 1)
    list = paginator.page(cur_page)
    return render(request, 'abc/story_bage.html', locals())


class Story_ADD(View):
    def get(self, request):
        return render(request, 'abc/story_add.html', locals())

    def post(self, request):
        print("内容:     ", request.POST['mytextarea'])
        image_obj = request.FILES.get('image')
        print('封面：    ', image_obj.name)
        try:
            Story.objects.create(title=request.POST['title'], content=request.POST['mytextarea'],
                                 source=request.POST['source'], browse=request.POST['browse'],
                                 image='picture/' + image_obj.name,
                                 status=request.POST['status'])
        except Exception as e:
            print("插入错误", e)
        # 插入成功上传图片
        path = 'static/picture/' + image_obj.name
        with open(path, 'wb') as f:
            for content in image_obj.chunks():
                f.write(content)

        return redirect(reverse('story_back'))


# 显示
def stroy_show(request, id):
    details = Story.objects.get(id=id)
    return render(request, 'abc/story_show.html', locals())


# 编辑
class Story_Edit(View):
    def get(self, request, id):
        details = Story.objects.get(id=id)
        return render(request, 'abc/story_edit.html', locals())

    def post(self, request, id):
        details = Story.objects.get(id=id)
        picture_obj = request.FILES.get('image', None)
        print(picture_obj, '----------------')
        if picture_obj == None:
            # 上传
            details.title = request.POST['title']
            details.status = request.POST['status']
            details.browse = request.POST['browse']
            details.content = request.POST['mytextarea']
            details.source = request.POST['source']
            details.save()
        else:
            new_picture = 'picture/' + picture_obj.name
            # 上传
            path = 'static/' + new_picture
            with open(path, 'wb') as f:
                for content in picture_obj.chunks():
                    f.write(content)
            # 上传
            details.title = request.POST['title']
            details.image = new_picture
            details.status = request.POST['status']
            details.browse = request.POST['browse']
            details.content = request.POST['mytextarea']
            details.source = request.POST['source']
            details.save()

        print("更新成功")
        return redirect(reverse('story_back'))


# 删除
def del_story(request, id):
    Story.objects.get(id=id).delete()
    print("删除成功")
    return redirect(reverse('story_back'))


def del_list(request, id):
    Information.objects.get(id=id).delete()
    print("删除成功")
    return redirect(reverse('list_back'))


def del_treasure(request, id):
    Treasure.objects.get(id=id).delete()
    print("删除成功")
    return redirect(reverse('treasure_bage'))


def display_bage(request):
    list1 = Display.objects.filter(classify_id=5)
    list2 = Display.objects.filter(classify_id=6)
    list3 = Display.objects.filter(classify_id=7)

    return render(request, 'abc/display_bage.html', locals())


''' 展品 '''


def treasure_bage(request):
    keyword = request.GET.get('keyword', None)
    if keyword:
        list = Treasure.objects.filter(title__icontains=keyword)
    else:
        list = Treasure.objects.all()

    paginator = Paginator(list, 8)
    cur_page = request.GET.get('page', 1)
    list = paginator.page(cur_page)
    return render(request, 'abc/treasure_bage.html', locals())


class Treasure_ADD(View):
    def get(self, request):
        types = Classify.objects.filter(xiangqing=0)
        return render(request, 'abc/treasure_add.html', locals())

    def post(self, request):
        print("内容:     ", request.POST['mytextarea'])
        image_obj = request.FILES.get('image')
        print('封面：    ', image_obj.name)
        try:
            Treasure.objects.create(title=request.POST['title'], content=request.POST['mytextarea'],
                                    source=request.POST['source'], browse=request.POST['browse'],
                                    image='picture/' + image_obj.name, classify_id=request.POST['type'],
                                    status=request.POST['status'])
        except Exception as e:
            print("插入错误", e)
        # 插入成功上传图片
        path = 'static/picture/' + image_obj.name
        with open(path, 'wb') as f:
            for content in image_obj.chunks():
                f.write(content)

        return redirect(reverse('treasure_bage'))


def treasure_show(request, id):
    types = Classify.objects.filter(xiangqing=0)
    details = Treasure.objects.get(id=id)
    return render(request, 'abc/treashre_show.html', locals())


class Treasure_Edit(View):
    def get(self, request, id):
        types = Classify.objects.filter(xiangqing=0)

        details = Treasure.objects.get(id=id)
        return render(request, 'abc/treasure_edit.html', locals())

    def post(self, request, id):
        details = Treasure.objects.get(id=id)

        picture_obj = request.FILES.get('image', None)
        print(picture_obj, '----------------')
        if picture_obj == None:
            # 上传
            details.classify_id = request.POST['type']
            details.title = request.POST['title']
            details.status = request.POST['status']
            details.browse = request.POST['browse']
            details.content = request.POST['mytextarea']
            details.source = request.POST['source']
            details.save()
        else:
            new_picture = 'picture/' + picture_obj.name
            # 上传
            path = 'static/' + new_picture
            with open(path, 'wb') as f:
                for content in picture_obj.chunks():
                    f.write(content)
            # 上传
            details.classify_id = request.POST['type']
            details.title = request.POST['title']
            details.image = new_picture
            details.status = request.POST['status']
            details.browse = request.POST['browse']
            details.content = request.POST['mytextarea']
            details.source = request.POST['source']
            details.save()

        print("更新成功")
        return redirect(reverse('treasure_bage'))


class Display_ADD(View):
    def get(self, request):
        types = Classify.objects.filter(xiangqing=1)
        return render(request, 'abc/display_add.html', locals())

    def post(self, request):
        image_obj = request.FILES.get('image')
        try:
            Display.objects.create(title=request.POST['title'],
                                   image='picture/' + image_obj.name, classify_id=request.POST['type'],
                                   status=request.POST['status'])
        except Exception as e:
            print("插入错误", e)
        # 插入成功上传图片
        path = 'static/picture/' + image_obj.name
        with open(path, 'wb') as f:
            for content in image_obj.chunks():
                f.write(content)
        return redirect(reverse('display_bage'))


'''  留言管理 '''


def message_bage(request):
    list = Message.objects.all()

    paginator = Paginator(list, 8)
    cur_page = request.GET.get('page', 1)
    list = paginator.page(cur_page)
    return render(request, 'abc/message_bage.html', locals())


''' 前台系统设置 '''


class Setting(View):
    def get(self, request):
        if request.session.get('phone', None):
            details = Memorial.objects.get(id=1)
            return render(request, 'abc/setting.html', locals())
        return redirect('login')

    def post(self, request):
        detail = Memorial.objects.get(id=1)
        detail.enter = request.POST['enter']
        detail.close = request.POST['close']
        detail.hint = request.POST['hint']
        detail.inform = request.POST['inform']
        detail.stop = request.POST['stop']
        detail.summarize = request.POST['summarize']
        detail.traffic = request.POST['traffic']
        detail.phone = request.POST['phone']
        detail.save()
        return redirect(reverse('setting'))
