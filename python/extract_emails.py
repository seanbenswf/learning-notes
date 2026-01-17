#!/usr/bin/env python3
"""
邮件内容与附件分离工具

处理 .eml 文件，将邮件正文和附件分别提取到不同目录。
"""

import os
import sys
import email
from email.policy import default
from pathlib import Path


def sanitize_filename(filename):
    """清理文件名，移除不安全字符"""
    # 移除或替换不安全的文件名字符
    unsafe_chars = ['/', '\\', ':', '*', '?', '"', '<', '>', '|']
    for char in unsafe_chars:
        filename = filename.replace(char, '_')
    return filename


def extract_email(eml_path, output_dir):
    """
    从 .eml 文件提取正文和附件
    
    参数:
        eml_path: .eml 文件路径
        output_dir: 输出目录路径
    """
    # 创建输出目录
    bodies_dir = output_dir / 'bodies'
    attachments_dir = output_dir / 'attachments'
    bodies_dir.mkdir(parents=True, exist_ok=True)
    attachments_dir.mkdir(parents=True, exist_ok=True)
    
    # 读取并解析邮件
    with open(eml_path, 'rb') as f:
        msg = email.message_from_binary_file(f, policy=default)
    
    # 获取基础文件名（不含.eml扩展名）
    base_name = Path(eml_path).stem
    
    # 提取邮件头信息
    headers = []
    headers.append(f"Subject: {msg.get('subject', '(无主题)')}")
    headers.append(f"From: {msg.get('from', '(未知)')}")
    headers.append(f"To: {msg.get('to', '(未知)')}")
    headers.append(f"Date: {msg.get('date', '(未知)')}")
    headers.append("")
    headers.append("=" * 80)
    headers.append("")
    
    # 提取邮件正文
    body_parts = []
    
    # 获取纯文本正文
    text_part = msg.get_body(('plain',))
    if text_part:
        body_parts.append(text_part.get_content())
    else:
        # 如果没有纯文本部分，尝试获取其他内容
        for part in msg.walk():
            content_type = part.get_content_type()
            content_disposition = str(part.get("Content-Disposition", ""))
            
            # 跳过附件
            if "attachment" in content_disposition:
                continue
            
            # 提取文本内容
            if content_type == "text/plain" or content_type == "text/html":
                try:
                    content = part.get_content()
                    if isinstance(content, str):
                        body_parts.append(content)
                except Exception as e:
                    body_parts.append(f"[无法解析内容: {e}]")
    
    # 保存邮件正文
    body_filename = sanitize_filename(base_name) + '.txt'
    body_path = bodies_dir / body_filename
    
    with open(body_path, 'w', encoding='utf-8', errors='replace') as f:
        f.write('\n'.join(headers))
        f.write('\n'.join(body_parts))
    
    print(f"✓ 邮件正文: {body_path}")
    
    # 提取附件
    attachment_count = 0
    for part in msg.walk():
        content_disposition = str(part.get("Content-Disposition", ""))
        
        if "attachment" in content_disposition:
            filename = part.get_filename()
            if filename:
                # 清理文件名
                safe_filename = sanitize_filename(f"{base_name}_{filename}")
                attachment_path = attachments_dir / safe_filename
                
                # 保存附件
                with open(attachment_path, 'wb') as f:
                    f.write(part.get_payload(decode=True))
                
                attachment_count += 1
                print(f"  └─ 附件: {attachment_path}")
    
    if attachment_count == 0:
        print(f"  └─ 无附件")
    
    return {
        'body': body_path,
        'attachments_count': attachment_count
    }


def process_directory(source_dir, output_base_dir):
    """
    处理目录中的所有 .eml 文件
    
    参数:
        source_dir: 源目录路径
        output_base_dir: 输出基础目录路径
    """
    source_path = Path(source_dir)
    output_base_path = Path(output_base_dir)
    
    if not source_path.exists():
        print(f"错误: 源目录不存在: {source_dir}")
        return
    
    # 查找所有 .eml 文件
    eml_files = list(source_path.glob('*.eml'))
    
    if not eml_files:
        print(f"警告: 在 {source_dir} 中未找到 .eml 文件")
        return
    
    print(f"\n处理目录: {source_dir}")
    print(f"找到 {len(eml_files)} 个邮件文件")
    print("=" * 80)
    
    # 创建备份目录（原始文件）
    raw_dir = output_base_path / 'raw'
    raw_dir.mkdir(parents=True, exist_ok=True)
    
    # 创建提取目录
    extracted_dir = output_base_path / 'extracted'
    extracted_dir.mkdir(parents=True, exist_ok=True)
    
    # 统计信息
    total_emails = len(eml_files)
    total_attachments = 0
    
    # 处理每个邮件文件
    for eml_file in eml_files:
        print(f"\n处理: {eml_file.name}")
        
        # 复制原始文件到备份目录
        backup_path = raw_dir / eml_file.name
        import shutil
        shutil.copy2(eml_file, backup_path)
        print(f"✓ 备份: {backup_path}")
        
        # 提取邮件内容
        result = extract_email(eml_file, extracted_dir)
        total_attachments += result['attachments_count']
    
    # 输出摘要
    print("\n" + "=" * 80)
    print(f"处理完成！")
    print(f"  总邮件数: {total_emails}")
    print(f"  总附件数: {total_attachments}")
    print(f"  邮件正文: {extracted_dir / 'bodies'}")
    print(f"  附件目录: {extracted_dir / 'attachments'}")
    print(f"  原始备份: {raw_dir}")
    print("=" * 80)


def main():
    """主函数"""
    print("=" * 80)
    print("邮件内容与附件分离工具")
    print("=" * 80)
    
    # 处理 messages_package
    process_directory(
        '/Users/weifengshang/learning-notes/messages_package',
        '/Users/weifengshang/learning-notes/messages/messages_package'
    )
    
    print("\n\n")
    
    # 处理 messages_package-2
    process_directory(
        '/Users/weifengshang/learning-notes/messages_package-2',
        '/Users/weifengshang/learning-notes/messages/messages_package-2'
    )
    
    print("\n\n所有处理完成！")
    print("请检查输出目录，确认提取结果正确后，可以删除原始 .eml 文件。")


if __name__ == '__main__':
    main()