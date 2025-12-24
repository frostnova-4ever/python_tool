import os
import gzip
import re

def decompress_file(input_file, output_file=None):
    """
    解压缩单个.gz文件
    
    参数:
        input_file: 输入.gz文件路径
        output_file: 输出文件路径，默认去掉.gz扩展名
    
    返回:
        dict: 包含解压缩结果的字典
            - success: 布尔值，表示解压缩是否成功
            - message: 结果消息
            - original_size: 压缩文件大小（字节）
            - decompressed_size: 解压缩后文件大小（字节）
    """
    try:
        # 检查输入文件是否存在
        if not os.path.exists(input_file):
            return {
                "success": False,
                "message": f"输入文件不存在: {input_file}",
                "original_size": 0,
                "decompressed_size": 0
            }
        
        # 设置默认输出文件名
        if not output_file:
            if input_file.endswith('.gz'):
                output_file = input_file[:-3]
            else:
                output_file = f"{input_file}.uncompressed"
        
        # 获取压缩文件大小
        original_size = os.path.getsize(input_file)
        
        # 执行解压缩
        with gzip.open(input_file, 'rb') as f_in:
            with open(output_file, 'wb') as f_out:
                f_out.writelines(f_in)
        
        # 获取解压缩后文件大小
        decompressed_size = os.path.getsize(output_file)
        
        return {
            "success": True,
            "message": f"文件解压缩成功: {input_file} -> {output_file}",
            "original_size": original_size,
            "decompressed_size": decompressed_size
        }
        
    except Exception as e:
        return {
            "success": False,
            "message": f"解压缩失败: {str(e)}",
            "original_size": 0,
            "decompressed_size": 0
        }

def decompress_parts(input_path, output_file):
    """
    解压缩分片压缩文件
    
    参数:
        input_path: 分片文件的目录路径或文件模式（如 "file.part*.gz"）
        output_file: 输出合并后的文件路径
    
    返回:
        dict: 包含解压缩结果的字典
            - success: 布尔值，表示解压缩是否成功
            - message: 结果消息
            - parts_count: 解压缩的分片数量
            - total_size: 解压缩后文件总大小（字节）
    """
    try:
        # 获取所有匹配的分片文件
        base_dir = "."
        pattern = "*.part*.gz"
        
        # 判断输入是目录还是文件模式
        if os.path.isdir(input_path):
            base_dir = input_path
        else:
            base_dir = os.path.dirname(input_path)
            if not base_dir:
                base_dir = "."
            pattern = os.path.basename(input_path)
        
        # 使用正则表达式匹配分片文件
        # 匹配形如 "file.part001.gz" 的文件（支持三位数编号）
        part_pattern = re.compile(r"^(.+)\.part(\d+)\.(gz)$")
        
        # 遍历目录，获取所有匹配的分片文件
        part_files = []
        for file in os.listdir(base_dir):
            match = part_pattern.match(file)
            if match:
                # 提取文件名、分片号和扩展名
                name, part_num, ext = match.groups()
                part_files.append((int(part_num), os.path.join(base_dir, file)))
        
        # 按分片号排序
        part_files.sort()
        
        if not part_files:
            return {
                "success": False,
                "message": f"未找到匹配的分片文件: {input_file_pattern}",
                "parts_count": 0,
                "total_size": 0
            }
        
        # 解压缩所有分片并合并
        total_size = 0
        with open(output_file, 'wb') as f_out:
            for part_num, part_file in part_files:
                with gzip.open(part_file, 'rb') as f_in:
                    data = f_in.read()
                    f_out.write(data)
                    total_size += len(data)
        
        return {
            "success": True,
            "message": f"分片文件解压缩成功: {len(part_files)} 个分片 -> {output_file}",
            "parts_count": len(part_files),
            "total_size": total_size
        }
        
    except Exception as e:
        return {
            "success": False,
            "message": f"分片解压缩失败: {str(e)}",
            "parts_count": 0,
            "total_size": 0
        }

# 测试函数
def test_decompression():
    print("=== 文件解压缩功能测试 ===")
    
    # 创建一个测试文件
    test_file = "test_decompress.txt"
    with open(test_file, 'w') as f:
        f.write("这是一个测试文件，用于测试文件解压缩功能。" * 100)
    
    print(f"\n创建测试文件: {test_file}")
    print(f"测试文件大小: {os.path.getsize(test_file)} 字节")
    
    # 压缩测试文件
    compressed_file = f"{test_file}.gz"
    with gzip.open(compressed_file, 'wb') as f_out:
        with open(test_file, 'rb') as f_in:
            f_out.writelines(f_in)
    
    print(f"已创建压缩文件: {compressed_file}")
    print(f"压缩文件大小: {os.path.getsize(compressed_file)} 字节")
    
    # 测试1: 基本解压缩
    print("\n1. 测试基本解压缩:")
    result = decompress_file(compressed_file)
    print(f"   结果: {result['message']}")
    print(f"   压缩文件大小: {result['original_size']} 字节")
    print(f"   解压缩后大小: {result['decompressed_size']} 字节")
    
    # 清理测试文件
    for file in [test_file, compressed_file, f"{test_file}.uncompressed"]:
        if os.path.exists(file):
            os.remove(file)
    
    print("\n测试完成，已清理所有测试文件")

if __name__ == "__main__":
    test_decompression()