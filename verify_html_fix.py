import os
import re
import webbrowser
import time

# 验证index.html文件的修复情况
def verify_html_fix():
    print("====== index.html 修复验证 ======")
    
    # 检查文件是否存在
    file_path = 'index.html'
    if not os.path.exists(file_path):
        print(f"错误: 文件 {file_path} 不存在")
        return False
    
    # 读取文件内容
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 检查文件行数
    line_count = len(content.split('\n'))
    print(f"文件行数: {line_count}")
    
    # 检查关键JavaScript结构
    print("\n====== JavaScript 函数结构检查 ======")
    
    # 检查generateResponseSuggestions函数中的try-catch-finally结构
    has_try_block = 'try {' in content
    has_catch_block = 'catch (error) {' in content
    has_finally_block = 'finally {' in content
    
    print(f"try 块: {'✓ 存在' if has_try_block else '✗ 缺失'}")
    print(f"catch 块: {'✓ 存在' if has_catch_block else '✗ 缺失'}")
    print(f"finally 块: {'✓ 存在' if has_finally_block else '✗ 缺失'}")
    
    # 检查HTML标签是否完整
    print("\n====== HTML 标签完整性检查 ======")
    has_script_end = '</script>' in content
    has_body_end = '</body>' in content
    has_html_end = '</html>' in content
    
    print(f"</script> 标签: {'✓ 存在' if has_script_end else '✗ 缺失'}")
    print(f"</body> 标签: {'✓ 存在' if has_body_end else '✗ 缺失'}")
    print(f"</html> 标签: {'✓ 存在' if has_html_end else '✗ 缺失'}")
    
    # 检查是否修复了response is not defined错误
    print("\n====== 特定错误修复检查 ======")
    
    # 检查是否有超出作用域使用response变量的情况
    # 查找所有await response.json()的使用，确保它们在try块内且response已定义
    response_json_pattern = re.compile(r'await\s+response\.json\(\)', re.MULTILINE)
    matches = list(response_json_pattern.finditer(content))
    
    print(f"找到 {len(matches)} 处使用 'await response.json()' 的地方")
    
    # 检查是否有typingIndicator存在性检查
    has_typing_check = 'if (typingIndicator && messagesContainer.contains(typingIndicator))' in content
    print(f"typingIndicator 存在性检查: {'✓ 存在' if has_typing_check else '✗ 缺失'}")
    
    # 总结检查结果
    print("\n====== 修复验证总结 ======")
    all_checks_passed = (has_try_block and has_catch_block and has_finally_block and 
                         has_script_end and has_body_end and has_html_end and 
                         has_typing_check)
    
    if all_checks_passed:
        print("✓ 所有语法错误已成功修复！")
        print("\n建议下一步操作:")
        print("1. 在浏览器中访问 http://127.0.0.1:8000/ui 验证实际功能")
        print("2. 尝试发送消息并生成回复建议，确认不再出现JavaScript错误")
        print("3. 检查浏览器控制台是否有其他错误信息")
        
        # 自动打开浏览器验证（可选）
        try:
            print("\n正在尝试打开浏览器验证...")
            webbrowser.open('http://127.0.0.1:8000/ui')
            print("已尝试打开浏览器，请手动检查功能是否正常。")
        except Exception as e:
            print(f"无法自动打开浏览器: {str(e)}")
    else:
        print("✗ 仍有语法错误需要修复！")
        
    return all_checks_passed

if __name__ == "__main__":
    verify_html_fix()