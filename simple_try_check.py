#!/usr/bin/env python3
# 简单的try-catch-finally配对检查脚本

# 直接检查index.html文件中的所有try语句是否都有正确的catch或finally配对

import re

def simple_check_try_catch():
    """
    简单直接的方法检查try-catch-finally配对
    """
    file_path = '/Users/coconutyip/Documents/trae_projects/glass/index.html'
    
    print("开始检查index.html中的try-catch-finally配对...")
    print(f"文件路径: {file_path}")
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 提取所有JavaScript代码
        script_blocks = re.findall(r'<script[^>]*>(.*?)</script>', content, re.DOTALL | re.IGNORECASE)
        
        print(f"找到 {len(script_blocks)} 个JavaScript代码块")
        
        # 合并所有JavaScript代码以便全局分析
        all_js = '\n'.join(script_blocks)
        
        # 移除注释，避免干扰
        # 移除多行注释
        all_js = re.sub(r'/\*.*?\*/', '', all_js, flags=re.DOTALL)
        # 移除单行注释
        all_js = re.sub(r'//.*?$', '', all_js, flags=re.MULTILINE)
        
        # 计算try、catch和finally的数量
        try_count = len(re.findall(r'try\s*{', all_js))
        catch_count = len(re.findall(r'catch\s*\(', all_js))
        finally_count = len(re.findall(r'finally\s*{', all_js))
        
        print(f"\n统计结果:")
        print(f"  - try语句数量: {try_count}")
        print(f"  - catch语句数量: {catch_count}")
        print(f"  - finally语句数量: {finally_count}")
        
        # 检查配对情况
        if try_count == catch_count + finally_count:
            print("\n✅ 所有try语句都有正确的catch或finally配对")
            print("语法错误可能来自其他地方")
        else:
            print(f"\n❌ 错误: try语句数量({try_count})与catch+finally数量({catch_count + finally_count})不匹配!")
            print(f"缺少 {try_count - (catch_count + finally_count)} 个catch或finally块")
            
            # 尝试定位问题函数
            print("\n尝试定位问题函数...")
            find_problematic_functions(all_js)
        
        # 检查关键函数是否存在
        check_key_functions(content)
        
    except Exception as e:
        print(f"检查过程中出错: {e}")

def find_problematic_functions(js_code):
    """
    尝试找出可能缺少catch或finally的函数
    """
    # 查找所有函数定义
    function_pattern = r'function\s+([a-zA-Z0-9_$]+)\s*\('  # 简单的函数定义模式
    functions = re.findall(function_pattern, js_code)
    
    # 对于每个函数，检查其try-catch-finally配对
    for func_name in functions:
        # 简单地查找函数体内的try-catch配对
        # 这是一个近似方法，可能不是100%准确
        func_match = re.search(r'function\s+' + func_name + r'\s*\([^)]*\)\s*{([\s\S]*?)(?=function\s+|$)}', js_code, re.DOTALL)
        
        if func_match:
            func_body = func_match.group(1)
            try_in_func = len(re.findall(r'try\s*{', func_body))
            catch_in_func = len(re.findall(r'catch\s*\(', func_body))
            finally_in_func = len(re.findall(r'finally\s*{', func_body))
            
            if try_in_func > catch_in_func + finally_in_func:
                print(f"⚠️ 警告: {func_name}函数中可能存在未闭合的try语句")
                print(f"  - 函数内try数量: {try_in_func}, catch数量: {catch_in_func}, finally数量: {finally_in_func}")

def check_key_functions(html_content):
    """
    检查关键函数是否存在
    """
    key_functions = [
        'generateResponseSuggestions',
        'startVoiceRecording',
        'testSuggestAPI',
        'checkSystemStatus',
        'turnOnSystem'
    ]
    
    print("\n=== 关键函数检查 ===")
    for func_name in key_functions:
        if func_name in html_content:
            print(f"✅ {func_name}函数存在")
        else:
            print(f"❌ {func_name}函数不存在")

if __name__ == "__main__":
    simple_check_try_catch()
    print("\n检查完成！")