from setuptools import setup, find_packages
import os

# 读取README文件内容作为长描述
with open(os.path.join(os.path.dirname(__file__), 'README.md'), 'r', encoding='utf-8') as f:
    long_description = f.read()

setup(
    name='file-compression',
    version='0.1.0',  # 使用语义化版本号
    packages=find_packages(),
    description='Python文件压缩工具，支持文件分片压缩和合并解压',
    long_description=long_description,
    long_description_content_type='text/markdown',
    author='Your Name',
    author_email='your.email@example.com',
    url='https://github.com/yourusername/file-compression',  # 添加项目URL
    license='MIT',  # 添加许可证
    python_requires='>=3.6',
    install_requires=[
        'byte-converter>=0.1.0',  # 依赖byte_converter包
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
            'compress=compression.cli:compress',
            'decompress=compression.cli:decompress',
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
        'Topic :: System :: Archiving :: Compression',
        'Topic :: Utilities',
    ],
)