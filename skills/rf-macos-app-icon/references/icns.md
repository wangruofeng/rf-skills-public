# 传统 ICNS 的生成、接入与验收

先准备一个带 alpha 通道、已完成构图的 1024 × 1024 PNG。以下命令在 macOS 上执行，传入这张 PNG 和输出路径。Apple 规定的尺寸及文件命名见 [高分辨率图标指南](https://developer.apple.com/library/archive/documentation/GraphicsAnimation/Conceptual/HighResolutionOSX/Optimizing/Optimizing.html)。

```bash
make_icns() (
  set -e
  source_png="$1"
  output_icns="$2"
  icon_workdir="$(mktemp -d)"
  trap 'rm -rf "$icon_workdir"' EXIT
  iconset="$icon_workdir/AppIcon.iconset"
  mkdir "$iconset"
  for size in 16 32 128 256 512; do
    sips -z "$size" "$size" "$source_png" \
      --out "$iconset/icon_${size}x${size}.png" >/dev/null
    retina_size=$((size * 2))
    sips -z "$retina_size" "$retina_size" "$source_png" \
      --out "$iconset/icon_${size}x${size}@2x.png" >/dev/null
  done
  iconutil -c icns "$iconset" -o "$output_icns"
)
make_icns macos-icon-1024.png AppIcon.icns
```

MyGo 若支持 `macos.icon`，可指向 `resources/darwin/AppIcon.icns`。同时将 `darwin/AppIcon.icns` 追加到现有的 `resourcesExclude`，让打包器通过 `macos.icon` 安装该文件，避免通用资源复制与包内 `AppIcon.icns` 冲突。先检查项目锁定版本支持的配置字段。

验证实际产物时，检查 `CFBundleIconFile`，并对比 `Contents/Resources` 下的同名 ICNS。可用 Pillow 的 `getchannel("A").getbbox()` 检查完全透明的边界，也可用 `getchannel("A").point(lambda a: 255 if a >= 240 else 0).getbbox()` 检查主体。同一对比应使用同一阈值和尺寸。

实测样例中，Finder、备忘录、计算器和提醒事项的 256 × 256 图层在 alpha ≥ 240 时的主体为 206 × 206 px。该数值取自测量时的 macOS 版本和图标资源，可作为传统圆角底板的参考。

如交付签名应用和 DMG，对实际路径运行 `codesign --verify --deep --strict "$app"` 与 `hdiutil verify "$dmg"`。
