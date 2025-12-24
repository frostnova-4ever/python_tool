import os
import gzip
from byte_converter import to_bytes, UNITS

def compress_file(input_file, output_file=None, max_size=None, compress_level=9):
    """
    压缩文件，支持字节参数处理和分片压缩
    
    参数:
        input_file: 输入文件路径
        output_file: 输出文件路径，默认在输入文件后添加.gz扩展名
        max_size: 最大压缩后大小限制，可以是数字或数字+单位的字符串
                  例如: 1024, "1 KB", "2 MB"。超过限制将进行分片压缩
        compress_level: 压缩级别，1-9，9为最高压缩率
    
    返回:
        dict: 包含压缩结果的字典
            - success: 布尔值，表示压缩是否成功
            - original_size: 原始文件大小（字节）
            - compressed_size: 压缩后文件总大小（字节）
            - compression_ratio: 压缩率
            - message: 结果消息
            - files: 压缩后的文件列表（如果是分片压缩）
    """
    try:
        # 检查输入文件是否存在
        if not os.path.exists(input_file):
            return {
                "success": False,
                "original_size": 0,
                "compressed_size": 0,
                "compression_ratio": 0,
                "message": f"输入文件不存在: {input_file}"
            }
        
        # 获取原始文件大小
        original_size = os.path.getsize(input_file)
        
        # 设置默认输出文件名
        if not output_file:
            output_file = f"{input_file}.gz"
        
        # 执行压缩
        with open(input_file, 'rb') as f_in:
            with gzip.open(output_file, 'wb', compresslevel=compress_level) as f_out:
                f_out.writelines(f_in)
        
        # 获取压缩后文件大小
        compressed_size = os.path.getsize(output_file)
        
        # 计算压缩率
        compression_ratio = 100 - (compressed_size / original_size * 100) if original_size > 0 else 0
        
        # 检查是否需要分片压缩
        if max_size:
            max_bytes = to_bytes(max_size)
            if max_bytes and compressed_size > max_bytes:
                # 超过限制，需要分片压缩
                os.remove(output_file)  # 删除整个压缩文件
                
                # 计算分片数量和每个分片的大致大小
                # 使用保守的方法，确保每个分片压缩后大小小于限制值
                estimated_compression_ratio = compressed_size / original_size
                
                # 使用非常保守的安全系数（如5.0），确保压缩后大小小于限制值
                # 或者直接使用固定的小分片大小
                raw_chunk_size = min(int(max_bytes * 5.0 / estimated_compression_ratio), 1024 * 100)  # 最大100KB
                # 确保分片大小至少为1024字节
                raw_chunk_size = max(raw_chunk_size, 1024)
                
                chunk_files = []
                total_compressed_size = 0
                
                # 创建存放分片的文件夹
                output_dir = f"{output_file}-(zip())"
                if not os.path.exists(output_dir):
                    os.makedirs(output_dir)
                
                # 打开原始文件进行分片处理
                with open(input_file, 'rb') as f_in:
                    chunk_num = 1
                    while True:
                        # 读取分片数据
                        chunk_data = f_in.read(raw_chunk_size)
                        if not chunk_data:
                            break
                        
                        # 生成分片文件名和路径（使用三位数编号确保正确排序）
                        chunk_file_name = f"{os.path.basename(os.path.splitext(output_file)[0])}.part{chunk_num:03d}{os.path.splitext(output_file)[1]}"
                        chunk_output_file = os.path.join(output_dir, chunk_file_name)
                        
                        # 压缩分片
                        with gzip.open(chunk_output_file, 'wb', compresslevel=compress_level) as f_out:
                            f_out.write(chunk_data)
                        
                        # 获取分片压缩后大小
                        chunk_compressed_size = os.path.getsize(chunk_output_file)
                        total_compressed_size += chunk_compressed_size
                        
                        # 检查分片是否超过限制
                        if chunk_compressed_size > max_bytes:
                            # 删除该分片并返回失败
                            for file in chunk_files + [chunk_output_file]:
                                if os.path.exists(file):
                                    os.remove(file)
                            # 删除创建的文件夹
                            if os.path.exists(output_dir):
                                os.rmdir(output_dir)
                            return {
                                "success": False,
                                "original_size": original_size,
                                "compressed_size": 0,
                                "compression_ratio": 0,
                                "message": f"无法将单个分片压缩到限制大小以下，当前分片大小: {chunk_compressed_size} 字节，限制: {max_bytes} 字节"
                            }
                        
                        chunk_files.append(chunk_output_file)
                        chunk_num += 1
                
                # 计算总压缩率
                total_compression_ratio = 100 - (total_compressed_size / original_size * 100) if original_size > 0 else 0
                
                return {
                    "success": True,
                    "original_size": original_size,
                    "compressed_size": total_compressed_size,
                    "compression_ratio": round(total_compression_ratio, 2),
                    "message": f"文件已分片压缩成功，共 {len(chunk_files)} 个分片",
                    "files": chunk_files
                }
        
        return {
            "success": True,
            "original_size": original_size,
            "compressed_size": compressed_size,
            "compression_ratio": round(compression_ratio, 2),
            "message": f"文件压缩成功: {input_file} -> {output_file}",
            "files": [output_file]
        }
        
    except Exception as e:
        return {
            "success": False,
            "original_size": 0,
            "compressed_size": 0,
            "compression_ratio": 0,
            "message": f"压缩失败: {str(e)}"
        }



# 测试函数
def test_compression():
    print("=== 文件压缩功能测试 ===")
    
    # 创建一个测试文件
    test_file = "test.txt"
    with open(test_file, 'w') as f:
        f.write("这是一个测试文件，用于测试文件压缩功能。" * 10000)  # 创建一个更大的文件，约400KB
    
    print(f"\n创建测试文件: {test_file}")
    
    # 测试1: 基本压缩
    print("\n1. 测试基本压缩:")
    result = compress_file(test_file)
    print(f"   结果: {result['message']}")
    print(f"   原始大小: {result['original_size']} 字节")
    print(f"   压缩后大小: {result['compressed_size']} 字节")
    print(f"   压缩率: {result['compression_ratio']}%")
    
    # 测试2: 带大小限制的压缩
    print("\n2. 测试带大小限制的压缩:")
    result = compress_file(test_file, max_size="500")  # 500字节的限制
    print(f"   结果: {result['message']}")
    if result['success']:
        print(f"   原始大小: {result['original_size']} 字节")
        print(f"   压缩后大小: {result['compressed_size']} 字节")
        print(f"   压缩率: {result['compression_ratio']}%")
    
    # 清理测试文件
    for file in [test_file, f"{test_file}.gz", f"{test_file}.uncompressed"]:
        if os.path.exists(file):
            os.remove(file)
    
    # 清理可能的分片文件夹
    if os.path.exists(f"{test_file}.gz-(zip())"):
        import shutil
        shutil.rmtree(f"{test_file}.gz-(zip())")
    
    print("\n测试完成，已清理所有测试文件")

if __name__ == "__main__":
    test_compression()