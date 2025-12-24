import argparse
import sys
from .byte_converter import to_bytes, recognize_bytes


def convert():
    """
    字节单位转换命令行接口
    """
    parser = argparse.ArgumentParser(description='字节单位转换工具')
    # 使用nargs='+'收集所有剩余参数并合并为一个字符串，以支持带空格的输入如"1.5 MB"
    parser.add_argument('value', nargs='+', help='要转换的值，如10MB, 500KB, 1024等')
    parser.add_argument('-t', '--to', help='转换目标单位，如B, KB, MB, KiB, MiB等')
    
    args = parser.parse_args()
    
    try:
        # 将列表参数合并为字符串
        value_str = ' '.join(args.value)
        # 首先尝试将输入值转换为字节数
        bytes_value = to_bytes(value_str)
        
        if args.to:
            # 转换为指定单位
            result = recognize_bytes(bytes_value, args.to)
            print(f"{value_str} = {result}")
        else:
            # 输出多种单位表示
            print(f"{value_str} = {bytes_value} B")
            print(f"{value_str} = {recognize_bytes(bytes_value, 'KB')}")
            print(f"{value_str} = {recognize_bytes(bytes_value, 'MB')}")
            print(f"{value_str} = {recognize_bytes(bytes_value, 'GB')}")
            print(f"{value_str} = {recognize_bytes(bytes_value, 'KiB')}")
            print(f"{value_str} = {recognize_bytes(bytes_value, 'MiB')}")
            print(f"{value_str} = {recognize_bytes(bytes_value, 'GiB')}")
            
    except ValueError as e:
        print(f"转换失败: {str(e)}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"发生错误: {str(e)}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    convert()
