#!/usr/bin/env python3
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# 直接分析HTML文件中JavaScript语法的脚本
# 不需要浏览器，直接检查try-catch-finally配对

import re

def check_try_catch_finally_in_html(html_file_path):
    print("开始直接分析HTML文件中的JavaScript语法...")
    print(f"分析文件: {html_file_path}")
    
    try:
        # 读取HTML文件内容
        with open(html_file_path, 'r', encoding='utf-8') as file:
            content = file.read()
            
        # 提取所有JavaScript代码块
        script_pattern = r'<script[^>]*>([\s\S]*?)<\/script>'
        scripts = re.findall(script_pattern, content, re.IGNORECASE)
        
        print(f"找到 {len(scripts)} 个JavaScript代码块")
        
        total_try = 0
        total_catch = 0
        total_finally = 0
        
        # 遍历所有脚本块
        for i, script_content in enumerate(scripts):
            # 清理脚本内容，移除注释和空白
            clean_script = remove_comments(script_content)
            
            # 计算try、catch和finally的数量
            try_count = len(re.findall(r'try\s*\{', clean_script))
            catch_count = len(re.findall(r'catch\s*\(', clean_script))
            finally_count = len(re.findall(r'finally\s*\{', clean_script))
            
            total_try += try_count
            total_catch += catch_count
            total_finally += finally_count
            
            # 检查try-catch/finally配对 - 修复逻辑错误，检查双向不匹配
            if try_count != catch_count + finally_count:
                print(f"⚠️ 警告: 脚本块 {i+1} 中存在try-catch-finally不匹配")
                print(f"  - try语句数: {try_count}, catch语句数: {catch_count}, finally语句数: {finally_count}")
                if try_count > catch_count + finally_count:
                    print("  - 问题: 存在未闭合的try语句")
                else:
                    print("  - 问题: 存在多余的catch或finally块")
                
                # 尝试找出问题函数
                problematic_functions = find_problematic_functions(clean_script)
                if problematic_functions:
                    print(f"  - 可能有问题的函数: {', '.join(problematic_functions)}")
        
        print(f"\n总计统计:")
        print(f"  - try语句总数: {total_try}")
        print(f"  - catch语句总数: {total_catch}")
        print(f"  - finally语句总数: {total_finally}")
        
        if total_try == total_catch + total_finally:
            print("\n✅ 所有try语句都有正确的catch或finally配对")
        else:
            diff = total_try - (total_catch + total_finally)
            print(f"\n❌ 错误: try语句数量({total_try})与catch+finally数量({total_catch + total_finally})不匹配!")
            if diff > 0:
                print(f"  - 缺少 {diff} 个catch或finally块")
            else:
                print(f"  - 多出 {abs(diff)} 个catch或finally块")
            
        # 检查特定关键函数
        print("\n=== 检查关键函数 ===")
        check_key_functions(content)
        
        # 检查HTML标签闭合情况
        print("\n=== 检查HTML标签闭合 ===")
        check_html_tags(content)
        
        print("\n分析完成！请根据检查结果修复问题。")
            
    except Exception as e:
        print(f"分析过程中出错: {e}")

# 移除JavaScript注释
def remove_comments(js_code):
    # 移除多行注释 /* ... */ - 修复反斜杠转义
    js_code = re.sub(r'/\*[\s\S]*?\*/', '', js_code)
    # 移除单行注释 // ...
    js_code = re.sub(r'//.*?$', '', js_code, flags=re.MULTILINE)
    return js_code

# 查找可能有问题的函数
def find_problematic_functions(js_code):
    problematic = []
    # 查找包含try但可能缺少catch/finally的函数 - 修复反斜杠转义
    function_pattern = r'function\s+([a-zA-Z0-9_$]+)\s*\('  # 简单函数定义模式
    functions = re.findall(function_pattern, js_code)
    
    for func_name in functions:
        # 尝试提取函数体 - 修复反斜杠转义
        func_pattern = r'function\s+' + func_name + r'\s*\([^)]*\)\s*\{([\s\S]*?)(?=function\s+|$)\}'
        match = re.search(func_pattern, js_code, re.DOTALL)
        
        if match:
            func_body = match.group(1)
            try_count = len(re.findall(r'try\s*\{', func_body))
            catch_count = len(re.findall(r'catch\s*\(', func_body))
            finally_count = len(re.findall(r'finally\s*\{', func_body))
            
            # 修复逻辑错误，检查双向不匹配
            if try_count != catch_count + finally_count:
                problematic.append(func_name)
    
    return problematic

# 检查关键函数
def check_key_functions(html_content):
    key_functions = [
        'generateResponseSuggestions',
        'startVoiceRecording',
        'testSuggestAPI',
        'checkSystemStatus',
        'turnOnSystem'
    ]
    
    for func_name in key_functions:
        # 查找函数定义 - 修复反斜杠转义
        func_pattern = r'function\s+' + func_name + r'\s*\('
        match = re.search(func_pattern, html_content)
        
        if match:
            print(f"✅ {func_name}函数已定义")
            # 尝试检查函数内的try-catch结构
            func_start = match.start()
            # 简单查找函数结束位置（这是个近似方法）
            bracket_count = 0
            in_string = False
            in_comment = False
            i = func_start
            
            while i < len(html_content):
                if html_content[i] == '/' and i+1 < len(html_content) and html_content[i+1] == '*':
                    in_comment = True
                elif html_content[i] == '*' and i+1 < len(html_content) and html_content[i+1] == '/':
                    in_comment = False
                    i += 1
                elif not in_comment and html_content[i] == '"':
                    in_string = not in_string
                elif not in_comment and not in_string:
                    if html_content[i] == '{':
                        bracket_count += 1
                    elif html_content[i] == '}':
                        bracket_count -= 1
                        if bracket_count == 0:
                            func_body = html_content[func_start:i+1]
                            # 检查try-catch配对 - 修复正则表达式转义
                            try_count = len(re.findall(r'try\s*\{', func_body))
                            catch_count = len(re.findall(r'catch\s*\(', func_body))
                            finally_count = len(re.findall(r'finally\s*\{', func_body))
                            
                            # 修复逻辑错误，检查双向不匹配
                            if try_count != catch_count + finally_count:
                                if try_count > catch_count + finally_count:
                                    print(f"⚠️ {func_name}函数中存在未闭合的try语句")
                                else:
                                    print(f"⚠️ {func_name}函数中存在多余的catch或finally块")
                            break
                i += 1
        else:
            print(f"❌ {func_name}函数未找到")

# 检查HTML标签闭合
def check_html_tags(html_content):
    key_tags = ['html', 'head', 'body', 'script']
    
    for tag in key_tags:
        # 修复字符串拼接，使用正确的正则表达式
        open_pattern = r'<{}[^>]*>'.format(tag)
        close_pattern = r'<\/{}>'.format(tag)
        open_tags = len(re.findall(open_pattern, html_content, re.IGNORECASE))
        close_tags = len(re.findall(close_pattern, html_content, re.IGNORECASE))
        
        if open_tags == close_tags:
            print(f"✅ {tag}标签闭合正确 (打开: {open_tags}, 关闭: {close_tags})")
        else:
            print(f"❌ {tag}标签闭合错误 (打开: {open_tags}, 关闭: {close_tags})")

if __name__ == "__main__":
    # 运行检查
    check_try_catch_finally_in_html('/Users/coconutyip/Documents/trae_projects/glass/index.html')