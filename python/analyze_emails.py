#!/usr/bin/env python3
"""
邮件分析工具 - 生成todo清单
"""

import os
from pathlib import Path
import re


def parse_email_file(filepath):
    """解析单个邮件文件"""
    with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
        content = f.read()
    
    # 提取邮件头
    subject = "未知主题"
    from_addr = "未知发件人"
    to_addr = "未知收件人"
    date = "未知日期"
    
    lines = content.split('\n')
    for line in lines:
        if line.startswith('Subject:'):
            subject = line[8:].strip()
        elif line.startswith('From:'):
            from_addr = line[5:].strip()
        elif line.startswith('To:'):
            to_addr = line[3:].strip()
        elif line.startswith('Date:'):
            date = line[5:].strip()
        elif line.startswith('==='):
            break
    
    # 提取正文（分隔线之后）
    separator_index = content.find('=' * 80)
    if separator_index != -1:
        body = content[separator_index + 80:].strip()
    else:
        body = ""
    
    return {
        'filename': Path(filepath).name,
        'subject': subject,
        'from': from_addr,
        'to': to_addr,
        'date': date,
        'body': body
    }


def categorize_email(email_data, attachments_dir):
    """对邮件进行分类和提取待办事项"""
    body = email_data['body'].lower()
    subject = email_data['subject'].lower()
    
    # 检查是否有附件
    attachments_dir_path = Path(attachments_dir)
    email_prefix = email_data['filename'].replace('.txt', '')
    attachments = list(attachments_dir_path.glob(f"{email_prefix}_*"))
    
    has_attachments = len(attachments) > 0
    attachment_types = [a.suffix.lower() for a in attachments] if attachments else []
    
    # 提取可能的待办事项
    todos = []
    
    # 查找动作关键词
    action_keywords = [
        r'(?:please |need to |should |have to |must |will |going to )',
        r'(?:review|reply|respond|check|confirm|complete|prepare|submit|send|schedule)'
    ]
    
    # 查找时间相关
    time_patterns = [
        r'(?:by |before |on |at )\w+\s+\d+(?:st|nd|rd|th)?',
        r'\d{1,2}:\d{2}\s*(?:am|pm|est|utc)',
        r'(?:tomorrow|today|next week|next month)'
    ]
    
    # 查找文档/文件
    doc_patterns = [
        r'(?:paper|document|report|thesis|proposal|manuscript|slides|presentation)',
        r'(?:pdf|doc|docx|tex)'
    ]
    
    # 分析邮件内容
    if 'please' in body:
        # 提取请求
        requests = re.findall(r'please (.*?)(?:\.|!|\n)', body, re.IGNORECASE)
        for req in requests:
            todos.append({
                'type': 'request',
                'description': req.strip(),
                'priority': 'medium'
            })
    
    if 'attached' in body or 'attachment' in body or has_attachments:
        todos.append({
            'type': 'attachment',
            'description': '查看附件内容',
            'files': [a.name for a in attachments] if attachments else []
        })
    
    if 'reply' in body or 'respond' in body or 'response' in body:
        todos.append({
            'type': 'response',
            'description': '需要回复邮件',
            'priority': 'high'
        })
    
    if 'review' in body or 'check' in body:
        todos.append({
            'type': 'review',
            'description': '需要审查/检查',
            'priority': 'medium'
        })
    
    if 'confirm' in body or 'confirmation' in body:
        todos.append({
            'type': 'confirmation',
            'description': '需要确认',
            'priority': 'high'
        })
    
    # 会议/日程相关
    if 'meeting' in body or 'zoom' in body or 'conference' in body or 'schedule' in body:
        todos.append({
            'type': 'meeting',
            'description': '会议/日程安排',
            'priority': 'high'
        })
    
    # 提取日期信息
    dates = re.findall(r'(?:by|before|on|at)\s+([a-zA-Z]+\s+\d{1,2}(?:st|nd|rd|th)?(?:,\s+\d{4})?)', body, re.IGNORECASE)
    if dates:
        todos.append({
            'type': 'deadline',
            'description': f'截止日期: {", ".join(dates)}',
            'priority': 'high'
        })
    
    return {
        'has_attachments': has_attachments,
        'attachment_count': len(attachments),
        'attachment_types': attachment_types,
        'todos': todos
    }


def analyze_directory(bodies_dir, attachments_dir):
    """分析目录中的所有邮件"""
    bodies_path = Path(bodies_dir)
    
    if not bodies_path.exists():
        return []
    
    results = []
    
    for txt_file in sorted(bodies_path.glob('*.txt')):
        email_data = parse_email_file(txt_file)
        analysis = categorize_email(email_data, attachments_dir)
        
        results.append({
            **email_data,
            **analysis
        })
    
    return results


def generate_report(results, output_file):
    """生成报告"""
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("=" * 100 + "\n")
        f.write("邮件分析与待办事项报告\n")
        f.write("=" * 100 + "\n\n")
        
        # 统计摘要
        total_emails = len(results)
        total_attachments = sum(r['attachment_count'] for r in results)
        emails_with_attachments = sum(1 for r in results if r['has_attachments'])
        
        f.write("## 统计摘要\n\n")
        f.write(f"- 总邮件数: {total_emails}\n")
        f.write(f"- 有附件的邮件: {emails_with_attachments}\n")
        f.write(f"- 总附件数: {total_attachments}\n")
        f.write("\n")
        
        # 按优先级分类待办事项
        f.write("=" * 100 + "\n")
        f.write("## 高优先级待办事项\n")
        f.write("=" * 100 + "\n\n")
        
        high_priority_count = 0
        for i, email in enumerate(results, 1):
            for todo in email['todos']:
                if todo.get('priority') == 'high':
                    high_priority_count += 1
                    f.write(f"{high_priority_count}. [{email['filename']}]\n")
                    f.write(f"   主题: {email['subject']}\n")
                    f.write(f"   发件人: {email['from']}\n")
                    f.write(f"   待办: {todo['description']}\n")
                    if todo.get('type') == 'attachment' and todo.get('files'):
                        f.write(f"   附件: {', '.join(todo['files'])}\n")
                    f.write(f"   日期: {email['date']}\n")
                    f.write("\n")
        
        if high_priority_count == 0:
            f.write("暂无高优先级待办事项\n\n")
        
        # 中优先级待办事项
        f.write("=" * 100 + "\n")
        f.write("## 中优先级待办事项\n")
        f.write("=" * 100 + "\n\n")
        
        medium_priority_count = 0
        for i, email in enumerate(results, 1):
            for todo in email['todos']:
                if todo.get('priority') == 'medium':
                    medium_priority_count += 1
                    f.write(f"{medium_priority_count}. [{email['filename']}]\n")
                    f.write(f"   主题: {email['subject']}\n")
                    f.write(f"   发件人: {email['from']}\n")
                    f.write(f"   待办: {todo['description']}\n")
                    if todo.get('type') == 'attachment' and todo.get('files'):
                        f.write(f"   附件: {', '.join(todo['files'])}\n")
                    f.write(f"   日期: {email['date']}\n")
                    f.write("\n")
        
        if medium_priority_count == 0:
            f.write("暂无中优先级待办事项\n\n")
        
        # 无优先级待办事项
        f.write("=" * 100 + "\n")
        f.write("## 其他待办事项\n")
        f.write("=" * 100 + "\n\n")
        
        other_count = 0
        for i, email in enumerate(results, 1):
            for todo in email['todos']:
                if not todo.get('priority'):
                    other_count += 1
                    f.write(f"{other_count}. [{email['filename']}]\n")
                    f.write(f"   主题: {email['subject']}\n")
                    f.write(f"   发件人: {email['from']}\n")
                    f.write(f"   待办: {todo['description']}\n")
                    if todo.get('type') == 'attachment' and todo.get('files'):
                        f.write(f"   附件: {', '.join(todo['files'])}\n")
                    f.write(f"   日期: {email['date']}\n")
                    f.write("\n")
        
        if other_count == 0:
            f.write("暂无其他待办事项\n\n")
        
        # 只提供附件的邮件
        f.write("=" * 100 + "\n")
        f.write("## 只提供附件的邮件（无明确待办事项）\n")
        f.write("=" * 100 + "\n\n")
        
        attachments_only = 0
        for i, email in enumerate(results, 1):
            if email['has_attachments'] and len(email['todos']) == 0:
                attachments_only += 1
                f.write(f"{attachments_only}. [{email['filename']}]\n")
                f.write(f"   主题: {email['subject']}\n")
                f.write(f"   发件人: {email['from']}\n")
                f.write(f"   日期: {email['date']}\n")
                # 列出附件
                attachments_dir = Path('messages/messages_package/extracted/attachments') if 'messages_package' in email['filename'] else Path('messages/messages_package-2/extracted/attachments')
                email_prefix = email['filename'].replace('.txt', '')
                attachments = list(attachments_dir.glob(f"{email_prefix}_*"))
                if attachments:
                    f.write(f"   附件:\n")
                    for att in attachments:
                        f.write(f"     - {att.name}\n")
                f.write("\n")
        
        if attachments_only == 0:
            f.write("没有只提供附件的邮件\n\n")
        
        # 详细邮件列表
        f.write("=" * 100 + "\n")
        f.write("## 所有邮件详细列表\n")
        f.write("=" * 100 + "\n\n")
        
        for i, email in enumerate(results, 1):
            f.write(f"{i}. {email['filename']}\n")
            f.write(f"   主题: {email['subject']}\n")
            f.write(f"   发件人: {email['from']}\n")
            f.write(f"   收件人: {email['to']}\n")
            f.write(f"   日期: {email['date']}\n")
            f.write(f"   附件数: {email['attachment_count']}\n")
            
            if email['todos']:
                f.write(f"   待办事项:\n")
                for todo in email['todos']:
                    priority_mark = todo.get('priority', '').upper() if todo.get('priority') else ''
                    f.write(f"     - [{priority_mark}] {todo['description']}")
                    if todo.get('files'):
                        f.write(f" ({', '.join(todo['files'])})")
                    f.write("\n")
            else:
                f.write(f"   待办事项: 无\n")
            
            f.write("\n")


def main():
    """主函数"""
    print("=" * 80)
    print("邮件分析工具 - 生成待办事项报告")
    print("=" * 80)
    
    # 分析 messages_package
    print("\n分析 messages_package...")
    results1 = analyze_directory(
        '/Users/weifengshang/learning-notes/messages/messages_package/extracted/bodies',
        '/Users/weifengshang/learning-notes/messages/messages_package/extracted/attachments'
    )
    print(f"  找到 {len(results1)} 封邮件")
    
    # 分析 messages_package-2
    print("\n分析 messages_package-2...")
    results2 = analyze_directory(
        '/Users/weifengshang/learning-notes/messages/messages_package-2/extracted/bodies',
        '/Users/weifengshang/learning-notes/messages/messages_package-2/extracted/attachments'
    )
    print(f"  找到 {len(results2)} 封邮件")
    
    # 合并结果
    all_results = results1 + results2
    
    # 生成报告
    print("\n生成报告...")
    output_file = '/Users/weifengshang/learning-notes/messages/TODO_REPORT.md'
    generate_report(all_results, output_file)
    print(f"  报告已保存到: {output_file}")
    
    print("\n" + "=" * 80)
    print("分析完成！")
    print("=" * 80)


if __name__ == '__main__':
    main()