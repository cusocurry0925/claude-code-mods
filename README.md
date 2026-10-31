# claude-code-mods

Anthropic 官方示例 Mods（来自 [anthropics/claude-code-playground](https://github.com/anthropics/claude-code-playground/tree/main/claude-code/mods)）的镜像，整理成可以直接按 GitHub 仓库添加的插件市场。Mod 代码未改动，按 Apache-2.0 分发，见 `LICENSE` 和 `NOTICE`。

| Mod | 作用 |
| --- | --- |
| `blast-radius` | 拦住 `rm -rf`、`git reset --hard`、强推、数据库迁移等高风险命令，先列出影响范围，点 Proceed / Cancel 再决定 |
| `replay-theater` | `/replay` 逐个回看上一轮 Claude 改过的文件 diff |
| `token-weather` | 在输入框上方用天气图标显示上下文窗口占用 |

需要 Claude Code 2.1.287 或更高版本。

## 安装

```bash
claude plugin marketplace add cusocurry0925/claude-code-mods
claude plugin install blast-radius@claude-code-mods
claude plugin install replay-theater@claude-code-mods
claude plugin install token-weather@claude-code-mods
```

市场加好以后，也可以在 Claude 桌面版 Code 标签页里点输入框旁的 **+** → **Add plugins**，在图形界面里装。会话已开着的话运行 `/reload-plugins`。

## 自动同步上游

`.github/workflows/sync-upstream.yml` 每天 01:00 UTC（北京时间 09:00）运行一次：拉取官方仓库，把各 mod 文件夹和 `marketplace.json` 的插件列表同步过来（上游新增的 mod 会自动加入，删除的会移除），有变化才提交。也可以在仓库的 **Actions → Sync from upstream → Run workflow** 手动触发。

本地拿到更新：

```bash
claude plugin marketplace update claude-code-mods
claude plugin update blast-radius@claude-code-mods   # 其他 mod 同理
```

也可以在 `/plugin` 的 **Marketplaces** 标签页里给这个市场打开 **Enable auto-update**，之后每次启动 Claude Code 会自动更新。
