# Byte Converter

Python字节单位转换工具，支持十进制和二进制前缀单位。

## 安装

```bash
pip install -e .
```

## 使用示例

### 字节转换

```python
from byte_converter import to_bytes, recognize_bytes

# 将字符串转换为字节数
bytes_value = to_bytes("1.5 MB")  # 返回1572864
bytes_value = to_bytes("1 KiB")  # 返回1024

# 自动识别合适的单位显示
formatted = recognize_bytes(1572864)  # 返回"1.50 MB"

# 转换为指定单位
formatted = recognize_bytes(1572864, "KiB")  # 返回"1536.00 KiB"
```

## 命令行接口

```bash
# 字节转换
bytes 1.5 MB

# 转换为指定单位
bytes 1.5 MB --to KiB
```

## 贡献

欢迎提交问题和拉取请求！

## 许可证

MIT License