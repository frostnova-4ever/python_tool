# Python Compression Tool

Python文件压缩工具，支持大文件分片压缩和解压功能。

## 安装

```bash
pip install -e .
```

## 使用示例

### 文件压缩

```python
from compression import compress_file, decompress_file

# 压缩文件
result = compress_file("large_file.txt", max_size="1 MB")

# 解压缩文件
decompress_file("large_file.txt.gz")
```

## 命令行接口

```bash
# 压缩文件
compress large_file.txt --max-size "1 MB"

# 解压缩文件
decompress large_file.txt.gz
```

## 功能特性

- ✅ 支持大文件分片压缩
- ✅ 将分片文件存储在`-(zip())`后缀文件夹中
- ✅ 使用三位数编号确保分片文件排序正确
- ✅ 支持单文件解压和分片合并解压
- ✅ 支持命令行接口操作

## 贡献

欢迎提交问题和拉取请求！

## 许可证

MIT License