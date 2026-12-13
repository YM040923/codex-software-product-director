# Software Product Director for Codex

> **[项目演变与接手指南](docs/PROJECT_HISTORY.md)** · 面向 Codex 的产品开发技能。关注从界定需求、寻找合适参考到实现验证与交付，不是某个应用本身。


一个用于指挥 Codex 完成专业软件开发的个人 Skill。

它把产品范围、架构、UI/UX、安全、测试、容器部署、GitHub 仓库规范和发布门禁放在同一套强制流程中，重点减少：

- 没有参考成熟项目就直接让 AI 自由设计
- 功能堆积而缺少产品主线
- 巨型文件和职责混杂
- 缺少设计系统的“AI 味”UI
- 生成器、Demo、调试代码和无关依赖残留
- Docker、Electron、浏览器扩展和密钥存储风险
- README、许可证、版本、CI 和发布流程不一致

在新产品、陌生领域、容器工具或 UI 重设计开始前，它会先要求 Codex 根据需求搜索 GitHub，筛选产品流程、架构、UI、安全和部署参考项目，再记录可学习部分、应避免部分和独立实现边界。

## 安装

在另一台已经安装 Codex 的电脑中，让 Codex 执行：

> 请从 `YM040923/codex-software-product-director` 仓库的 `software-product-director` 路径安装 Skill。

也可以手动运行：

```powershell
python "$env:USERPROFILE\.codex\skills\.system\skill-installer\scripts\install-skill-from-github.py" `
  --repo YM040923/codex-software-product-director `
  --path software-product-director
```

安装后新建任务或重启 Codex。

## 使用

```text
$software-product-director 从零开发一个 Windows 应用，先完成产品范围、架构、安全模型和 UI 系统。
```

```text
$software-product-director 美化这个开源项目的 UI，保持上游行为，清理 AI 味并完成截图验证。
```

```text
$software-product-director 审查这个 Docker/NAS 项目，发布门禁通过前不要标记 READY。
```

## 自动质量门禁

Skill 包含静态质量检查器：

```powershell
python .\software-product-director\scripts\quality_gate.py <repo-path> --output quality-gate.md
```

输出等级：

- `BLOCKED`
- `INTERNAL`
- `BETA`
- `READY`

静态结果需要结合人工架构、安全和产品审查，不应单独作为发布依据。

还包含 GitHub 参考项目发现工具：

```powershell
python .\software-product-director\scripts\github_reference_scout.py `
  "desktop music player" `
  --language TypeScript `
  --output reference-candidates.md
```

GitHub 不只用于寻找完整同类应用。针对某个功能、组件、API/SDK 调用、错误、测试或集成，可以同时搜索仓库、代码和 Issue：

```powershell
python .\software-product-director\scripts\github_capability_scout.py `
  "BrowserWindow contextIsolation" `
  --kind all `
  --language TypeScript `
  --output capability-evidence.md
```

## License

MIT
