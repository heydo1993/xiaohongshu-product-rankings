# GitHub Pages 部署

将压缩包内文件放入 GitHub 仓库根目录。在仓库 Settings → Pages 中，选择 GitHub Actions。发布后使用 Pages 面板提供的网址访问。

## 榜单口径

内置快照取自第三方教育资料榜和求职资料榜的公开页面，按标题筛选 K12 教辅与职场求职，展示各分类最多 10 项有正动销的条目。原标题按来源展示。昨日动销来自公开已售计数差值，约值保留标记。页面日期为上游标注的快照更新时间，网页每分钟检查 rankings.json。可更新 rankings.json；离线预览使用页面内嵌快照。

数据文件记录 title、category、price、sales 和可选的 salesDisplay。sales 用于排序，salesDisplay 用于保留上游展示口径。更新数据时同步更新 updatedAt。

## 自动更新

GitHub Actions 每天香港时间 07:30 同步上游榜单，并部署到原 GitHub Pages 地址。可在 Actions 手动运行同一个流程。任一来源无法读取、解析失败、两个来源快照时间不一致或数据回退时，本次部署停止，线上保留上一次成功发布的榜单。
