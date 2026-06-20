# AI API 扩展提示语

## 任务
为 FastAPI Generic Backend 项目添加新的 API 接口。

## 步骤
1. 在 `app/schemas/` 定义请求/响应模型
2. 在 `app/services/` 实现业务逻辑
3. 在 `app/api/v1/` 创建路由
4. 在 `app/api/router.py` 注册路由
5. 编写测试

## 规则
1. 所有 API 返回统一响应结构
2. 使用 Pydantic v2 做请求校验
3. 接口使用 RESTful 风格
4. 添加 Swagger 文档注释 (summary, tags, description)
5. 使用 ORJSONResponse 提高性能
