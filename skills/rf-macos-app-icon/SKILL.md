---
name: rf-macos-app-icon
description: 按 Apple 规范制作、调整和验收 macOS 应用图标。用于 Mac App 的 Dock 图标过大或过小、透明留边、AppIcon.icns、Xcode AppIcon、Icon Composer、打包资源映射及实际 Dock 尺寸对比。
---

# macOS 应用图标规范与验收

- Apple 的 macOS 应用图标设计画布为 **1024 × 1024 px**。分层图标使用 Apple 模板网格，居中放置主体，为系统遮罩预留空间。Dock 的显示像素随设置、屏幕缩放与放大状态而变。参考 [Apple 应用图标规范](https://developer.apple.com/design/human-interface-guidelines/app-icons) 和 [Apple 设计资源](https://developer.apple.com/design/resources/)。
- 对已有圆角底板的传统 ICNS，实测可从 **830 × 830 px** 的可见区域起步，在 1024 × 1024 画布上居中，四边各留 **97 px** 透明边。这是校准 Dock 视觉尺寸的经验值。根据图标形状、阴影和系统参照调整，避免把该值套用到分层图标。

## 制作

1. 检查原始素材及构建配置，确认实际使用的图标格式，以及素材是否被 Windows、网站或应用内界面共用，同时检查代码是否在运行时覆盖 Dock 图标。优先沿用项目的构建方式，为 macOS 单独配置专用资源。
2. 找到可见主体的边界。圆角底板应连同内部标志一起缩放。原图已有透明边时，从主体边界计算缩放，保留长宽比并居中。带阴影或有低透明度杂边时，用统一阈值测主体，再检查阴影是否保留完整。
3. 传统 ICNS 按 16、32、128、256、512 pt 输出 1× 和 2×，并通过项目构建链或 `iconutil` 打包。Xcode 项目沿用既有 AppIcon 资产目录或 Icon Composer 流程；分层图标按 Apple 模板提供未预先裁切的图层，由系统应用遮罩。见 [ICNS 生成、接入与验收示例](references/icns.md)。

## 验收

1. 重新构建本机 macOS 应用，确认最终 `.app` 的 `Info.plist` 和实际资源一致。对打包图标复测画布和主体边界，并检查小尺寸的辨识度。
2. 在同一 Dock 截图中对比 Finder 或同形状的系统应用。使用相同 Dock 尺寸和缩放状态，比较底板的宽高及上下对齐。若仍显示旧图标，先确认运行的是新构建，并排除旧实例、旧安装路径和 Dock 缓存。
3. 缺少截图能力时，可用系统图标资源在相同画布和透明度阈值下比较，交付时说明实际 Dock 显示待核对。如需交付 DMG，验证磁盘映像校验和，挂载后检查其中应用的图标、签名和目标架构。
