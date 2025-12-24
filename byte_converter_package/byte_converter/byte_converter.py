import re

# 定义可以被导入的内容
__all__ = ['recognize_bytes', 'to_bytes', 'UNITS']

# 定义单位转换字典，包含英文简写、英文全称和中文单位
UNITS = {
    # 基础单位
    'B': 1,
    'bytes': 1,
    '字节': 1,
    # 千字节
    'KB': 1024,
    'kilobytes': 1024,
    '千字节': 1024,
    # 兆字节
    'MB': 1024 ** 2,
    'megabytes': 1024 ** 2,
    '兆字节': 1024 ** 2,
    # 吉字节
    'GB': 1024 ** 3,
    'gigabytes': 1024 ** 3,
    '吉字节': 1024 ** 3,
    # 太字节
    'TB': 1024 ** 4,
    'terabytes': 1024 ** 4,
    '太字节': 1024 ** 4,
    # 拍字节
    'PB': 1024 ** 5,
    'petabytes': 1024 ** 5,
    '拍字节': 1024 ** 5,
    # 二进制前缀单位（KiB、MiB等）
    'KiB': 1024,
    'kibibytes': 1024,
    'Ki': 1024,  # 额外支持短格式
    'MiB': 1024 ** 2,
    'mebibytes': 1024 ** 2,
    'Mi': 1024 ** 2,
    'GiB': 1024 ** 3,
    'gibibytes': 1024 ** 3,
    'Gi': 1024 ** 3,
    'TiB': 1024 ** 4,
    'tebibytes': 1024 ** 4,
    'Ti': 1024 ** 4,
    'PiB': 1024 ** 5,
    'pebibytes': 1024 ** 5,
    'Pi': 1024 ** 5
}

# 创建只包含简写单位的列表，并按从大到小排序
SHORT_UNITS = sorted([unit for unit in UNITS if len(unit) <= 2], 
                     key=lambda x: UNITS[x], reverse=True)

# 创建小写单位映射字典，用于快速查找单位
LOWER_UNIT_MAP = {unit.lower(): multiplier for unit, multiplier in UNITS.items()}

# 预编译正则表达式用于提取数字和单位
# 支持整数、小数，以及各种单位格式
PATTERN = re.compile(r'^\s*(\d+(?:\.\d+)?)\s*([a-zA-Z\u4e00-\u9fa5]*)\s*$')

def recognize_bytes(size_input, target_unit=None):
    """
    识别字节大小，支持自动识别单位和单位转换
    
    参数:
        size_input: 输入大小，可以是纯数字或数字+单位的字符串
        - 纯数字: 自动转换为合适的单位显示
        - 数字+单位: 转换为字节数
        target_unit: 可选参数，指定转换目标单位，如B, KB, MB, KiB, MiB等
    
    返回:
        如果输入是纯数字:
            - 提供target_unit: 返回指定单位的格式化字符串
            - 未提供target_unit: 返回自动识别的合适单位格式化字符串
        如果输入是数字+单位: 返回字节数 (整数)
        如果输入格式错误: 返回None
    """
    # 处理输入类型
    if isinstance(size_input, (int, float)):
        # 纯数字输入，自动识别合适的单位
        bytes_value = float(size_input)
        
        # 处理0的特殊情况
        if bytes_value == 0:
            if target_unit and target_unit in UNITS:
                return f"0 {target_unit}"
            return "0 B"
        
        # 如果指定了目标单位
        if target_unit:
            if target_unit in UNITS:
                multiplier = UNITS[target_unit]
                if multiplier == 1:
                    # 字节单位显示整数
                    return f"{int(bytes_value)} {target_unit}"
                # 其他单位显示两位小数
                return f"{bytes_value / multiplier:.2f} {target_unit}"
            # 目标单位无效
            return None
        
        # 未指定目标单位，自动选择合适的单位
        # 从大到小检查合适的单位
        for unit in SHORT_UNITS:
            multiplier = UNITS[unit]
            if bytes_value >= multiplier:
                if multiplier == 1:
                    # 字节单位显示整数
                    return f"{int(bytes_value)} {unit}"
                # 其他单位显示两位小数
                return f"{bytes_value / multiplier:.2f} {unit}"
        
        # 小于1字节的情况
        return f"{bytes_value} B"
    
    elif isinstance(size_input, str):
        # 字符串输入，提取数字和单位
        match = PATTERN.match(size_input)
        if not match:
            return None
        
        number_str, unit_str = match.groups()
        number = float(number_str)
        
        # 如果没有单位，返回原始数字
        if not unit_str:
            return number
        
        # 查找匹配的单位（不区分大小写）
        unit_str_lower = unit_str.lower()
        multiplier = LOWER_UNIT_MAP.get(unit_str_lower)
        if multiplier:
            return int(number * multiplier)
        
        # 单位不匹配的情况
        return None
    
    else:
        # 输入类型错误
        return None

def to_bytes(size_input):
    """
    将输入转换为字节数，无论输入是数字还是数字+单位
    
    参数:
        size_input: 输入大小，可以是纯数字或数字+单位的字符串
        - 纯数字: 直接返回整数形式的字节数
        - 数字+单位: 转换为字节数后返回
    
    返回:
        字节数 (整数)
        如果输入格式错误: 返回None
    """
    # 处理纯数字输入
    if isinstance(size_input, (int, float)):
        return int(size_input)
    
    # 处理字符串输入
    elif isinstance(size_input, str):
        # 提取数字和单位
        match = PATTERN.match(size_input)
        if not match:
            return None
        
        number_str, unit_str = match.groups()
        number = float(number_str)
        
        # 如果没有单位，直接返回数字
        if not unit_str:
            return int(number)
        
        # 查找匹配的单位（不区分大小写）
        unit_str_lower = unit_str.lower()
        multiplier = LOWER_UNIT_MAP.get(unit_str_lower)
        if multiplier:
            return int(number * multiplier)
    
    # 其他情况返回None
    return None

# 测试函数
def test_recognize_bytes():
    print("=== 字节识别函数测试 ===")
    print("\n1. 纯数字输入（自动识别单位）:")
    test_cases = [0, 1, 1024, 1536, 1048576, 2097152, 1073741824, 5368709120]
    for case in test_cases:
        result = recognize_bytes(case)
        print(f"   输入: {case} -> 输出: {result}")
    
    print("\n2. 数字+单位输入（转换为字节）:")
    test_cases = [
        "1024 B", "2 KB", "1.5 MB", "2.5 GB", "10 TB",
        "5 字节", "10 千字节", "2 兆字节", "0.5 吉字节",
        "1024 bytes", "5 kilobytes", "2 megabytes"
    ]
    for case in test_cases:
        result = recognize_bytes(case)
        print(f"   输入: '{case}' -> 输出: {result} 字节")
    
    print("\n3. 边界情况测试:")
    edge_cases = ["  1024  ", " 2.5  MB  ", 0.5, "0 B"]
    for case in edge_cases:
        result = recognize_bytes(case)
        print(f"   输入: {case!r} -> 输出: {result}")
    
    print("\n4. 错误输入测试:")
    error_cases = ["abc", "10X", "", "   ", None, "2.5.5 MB"]
    for case in error_cases:
        result = recognize_bytes(case)
        print(f"   输入: {case!r} -> 输出: {result}")

# 测试to_bytes函数
def test_to_bytes():
    print("\n\n=== to_bytes函数测试 ===")
    print("\n1. 纯数字输入:")
    test_cases = [0, 1, 1024, 1536, 1048576]
    for case in test_cases:
        result = to_bytes(case)
        print(f"   输入: {case} -> 输出: {result} 字节")
    
    print("\n2. 数字+单位输入:")
    test_cases = [
        "1024 B", "2 KB", "1.5 MB", "2.5 GB", "10 TB",
        "5 字节", "10 千字节", "2 兆字节", "0.5 吉字节",
        "1024 bytes", "5 kilobytes", "2 megabytes"
    ]
    for case in test_cases:
        result = to_bytes(case)
        print(f"   输入: '{case}' -> 输出: {result} 字节")
    
    print("\n3. 边界情况测试:")
    edge_cases = ["  1024  ", " 2.5  MB  ", 0.5, "0 B"]
    for case in edge_cases:
        result = to_bytes(case)
        print(f"   输入: {case!r} -> 输出: {result} 字节")
    
    print("\n4. 错误输入测试:")
    error_cases = ["abc", "10X", "", "   ", None, "2.5.5 MB"]
    for case in error_cases:
        result = to_bytes(case)
        print(f"   输入: {case!r} -> 输出: {result}")

if __name__ == "__main__":
    test_recognize_bytes()
    test_to_bytes()