# Windows 本地预览

环境：Ruby 3.3 + MSYS2 Devkit、Bundler 2.7.2。Jekyll 和其他依赖使用 `Gemfile.lock` 锁定的版本。

## 启动

双击项目根目录的 `run_server.cmd`，或在 PowerShell 中运行：

```powershell
cd C:\Users\shihao\Documents\Code\website\shihao1895.github.io
.\run_server.cmd
```

浏览器打开 <http://127.0.0.1:4000>。保持终端运行；按 `Ctrl+C` 停止。
修改 Markdown、样式或模板后，Jekyll 会自动重新构建，刷新浏览器即可看到更改。修改 `_config.yml` 后需要重启服务。

如 4000 端口已被占用，使用 `.\run_server.cmd -Port 4001`，然后打开 <http://127.0.0.1:4001>。

## 新电脑安装

```powershell
winget install --id RubyInstallerTeam.RubyWithDevKit.3.3 --exact --scope user
# 安装完成后重新打开终端，并进入项目目录。
gem install bundler -v 2.7.2 --no-document
bundle config set --local path vendor/bundle
bundle install
.\run_server.cmd
```

## 常用文件

- `_pages/about.md`：主页内容。
- `_config.yml`：姓名、头像、个人链接等站点设置。
- `images/`：图片。
- `_sass/`、`assets/css/`：样式。
- `_site/`：自动生成的网页，无需直接编辑。

本地预览不会发布到 GitHub Pages。学术引用统计和部分外部资源仍需联网。
