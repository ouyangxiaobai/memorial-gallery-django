# 纪念馆线上平台

[99源码网 · 项目介绍与原系统资料](https://ym.maptoface.com/archives/56114)

访客在线浏览纪念馆、人物故事和藏品，管理人员维护展览、资讯及互动内容。

## 原系统运行截图

图片来自原项目的运行记录。公开仓库只提供空表结构，初始化后不会自动出现图中的业务数据。

**图 1　纪念馆首页**

![纪念馆首页](docs/1.jpg)

**图 2　展览内容与栏目介绍**

![展览内容与栏目介绍](docs/2.jpg)

**图 3　前台展览浏览**

![前台展览浏览](docs/3.jpg)

**图 4　后台展品管理**

![后台展品管理](docs/4.jpg)

## 架构与源码导航

monument/urls.py 定义首页和详情入口，index 目录包含模型和视图，templates 与 static 分别存放网页模板及静态资源。

### 关键数据关系

从 index/models.py 查看 Classify、Treasure 和 Display，再对照 index/views.py 中的列表与详情查询。分类、展品和展览分别维护，列表为空时应检查关联数据。

## 在本地运行

Python 3.10、Django 4.0.3、PyMySQL、Pillow 和 MySQL 8。使用隔离虚拟环境。

### 1. 准备数据库

在 MySQL 客户端中使用独立的测试库，先将 SOURCE 后的路径替换为 [schema.sql](schema.sql) 的绝对路径。脚本共定义 19 张表。

~~~sql
CREATE DATABASE monument CHARACTER SET utf8mb4;
USE monument;
SOURCE D:/demo/memorial-gallery-django/schema.sql;
SHOW TABLES;
~~~

### 2. 配置与启动

执行 python -m pip install -r requirements.txt。为进程设置独立的 DJANGO_SECRET_KEY、DB_USERNAME、DB_PASSWORD。检查 monument/settings.py 内的主机和库名。使用所附结构脚本时请勿在同一库重复执行初始迁移。

### 3. 验证入口与排错

运行 python manage.py check 后执行 python manage.py runserver 127.0.0.1:8000。打开 http://127.0.0.1:8000/ 。若提示缺少表，核对数据库名称的大小写和导入目标。空表不包含 Django 权限与迁移历史，如改用迁移，请另建空库并确认项目迁移完整。

### 4. 业务验证建议

先核对首页和 /list/ 的路由。用虚构分类与藏品验证详情页。图片字段仅保存路径，原用户媒体未随库发布。

## 适用范围

已核对源码入口、数据库表名和配图路径。以上为本地复现步骤，Python 文件已通过语法检查，未运行数据库导入与页面联调。旧依赖及原有权限逻辑需要进一步审查，仅建议在隔离环境学习。请使用虚构数据，不要开放公网访问。

## 许可

自有代码使用 [MIT](LICENSE)。保留原作者注释，第三方库、界面组件与素材按各自许可使用。
