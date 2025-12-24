import argparse
import os
import sys
from .compression_module import compress_file
from .decompression_module import decompress_file, decompress_parts


def parse_size(size_str):
    """
    将字符串大小转换为字节数
    """
    from byte_converter.byte_converter import to_bytes
    try:
        return to_bytes(size_str)
    except ValueError:
        raise argparse.ArgumentTypeError(f"无效的大小格式: {size_str}")


def compress():
    """
    文件压缩命令行接口
    """
    parser = argparse.ArgumentParser(description='压缩文件，支持分片压缩')
    parser.add_argument('input_file', help='要压缩的文件路径')
    parser.add_argument('-o', '--output', help='输出文件路径，默认为输入文件加.gz后缀')
    parser.add_argument('-s', '--size', type=parse_size, help='分片大小，如10MB, 500KB等')
    
    args = parser.parse_args()
    
    try:
        if args.output:
            output_file = args.output
        else:
            output_file = args.input_file + '.gz'
        
        result = compress_file(args.input_file, output_file, max_size=args.size)
        if result['success']:
            if args.size:
                print(f"文件已成功压缩并分片为 {len(result['files'])} 个文件")
                for chunk in result['files']:
                    print(f"- {chunk}")
            else:
                print(f"文件已成功压缩: {result['message']}")
                print(f"  原始大小: {result['original_size']} 字节")
                print(f"  压缩大小: {result['compressed_size']} 字节")
                print(f"  压缩率: {result['compression_ratio']}%")
                print(f"  输出文件: {result['files'][0]}")
            
    except Exception as e:
        print(f"压缩失败: {str(e)}", file=sys.stderr)
        sys.exit(1)


def decompress():
    """
    文件解压命令行接口
    """
    parser = argparse.ArgumentParser(description='解压文件，支持分片解压')
    parser.add_argument('input_file', help='要解压的文件路径')
    parser.add_argument('-o', '--output', help='输出文件路径')
    
    args = parser.parse_args()
    
    try:
        if os.path.isdir(args.input_file):
            # 如果输入是目录，尝试解压目录中的分片文件
            if not args.output:
                # 从目录名推断输出文件名
                base_name = os.path.basename(args.input_file)
                if base_name.endswith('-(zip())'):
                    output_file = base_name[:-8]
                else:
                    output_file = base_name + '.unpacked'
            else:
                output_file = args.output
            
            result = decompress_parts(args.input_file, output_file)
            print(f"分片文件已成功解压: {result}")
        else:
            # 单个文件解压
            if not args.output:
                # 从输入文件名推断输出文件名
                if args.input_file.endswith('.gz'):
                    output_file = args.input_file[:-3]
                else:
                    output_file = args.input_file + '.unpacked'
            else:
                output_file = args.output
            
            result = decompress_file(args.input_file, output_file)
            print(f"文件已成功解压: {result}")
            
    except Exception as e:
        print(f"解压失败: {str(e)}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='压缩/解压工具')
    subparsers = parser.add_subparsers(dest='command')
    
    # 压缩命令
    compress_parser = subparsers.add_parser('compress', help='压缩文件')
    compress_parser.add_argument('input_file', help='要压缩的文件路径')
    compress_parser.add_argument('-o', '--output', help='输出文件路径')
    compress_parser.add_argument('-s', '--size', type=parse_size, help='分片大小')
    
    # 解压命令
    decompress_parser = subparsers.add_parser('decompress', help='解压文件')
    decompress_parser.add_argument('input_file', help='要解压的文件路径')
    decompress_parser.add_argument('-o', '--output', help='输出文件路径')
    
    args = parser.parse_args()
    
    if args.command == 'compress':
        compress()
    elif args.command == 'decompress':
        decompress()
    else:
        parser.print_help()
