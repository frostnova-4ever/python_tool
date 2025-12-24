from setuptools import setup, find_packages
import os

# 读取README文件内容作为长描述
with open(os.path.join(os.path.dirname(__file__), 'README.md'), 'r', encoding='utf-8') as f:
    long_description = f.read()

setup(
    name='byte-converter',
    version='0.1.0',  # 使用语义化版本号
    packages=find_packages(),
    description='Python字节单位转换工具，支持十进制和二进制前缀单位',
    long_description=long_description,
    long_description_content_type='text/markdown',
    author='Your Name',
    author_email='your.email@example.com',
    url='https://github.com/yourusername/byte-converter',  # 添加项目URL
    license='MIT',  # 添加许可证
    python_requires='>=3.6',
    install_requires=[
        # 目前没有外部依赖
    ],
    extras_require={
        'dev': [  # 开发依赖
            'pytest>=6.0',
            'flake8>=3.8',
            'black>=21.0',
        ],
    },
    entry_points={
        'console_scripts': [  # 添加命令行接口
            'bytes=byte_converter.cli:convert',
        ],
    },
    classifiers=[  # 添加分类信息
        'Development Status :: 3 - Alpha',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.6',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Topic :: Software Development :: Libraries :: Python Modules',
        'Topic :: Utilities',
    ],
)