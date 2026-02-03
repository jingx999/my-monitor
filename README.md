# 数据看板

基于 Vue 3 + Flask 展示中国行政区域划分数据/展示电影数据。

## 功能
- 首页展示中国行政区域划分数据
- 支持按照【省】【市】【区/县】【街道/乡镇】【社区/村】五级筛选
- 响应式顶部导航布局
- 次页面展示 imdb/tmdb 等电影平台的数据
- 支持分页展示电影信息
- 支持搜索

## 技术栈
- Vue 3 (Composition API + `<script setup>`)
- Vue Router
- CSS Flex 布局
- Flask
- pymysql
- mysql
- docker
- nginx

## 启动项目
```bash
# 前端
npm install
npm run dev
# 后端
python3 app.py