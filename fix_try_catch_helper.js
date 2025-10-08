// 简单的帮助脚本，用于在浏览器中自动检测try-catch-finally配对错误
// 使用方法：在index.html的末尾、</body>标签前添加这行代码：
// <script src="fix_try_catch_helper.js"></script>

function detectTryCatchErrors() {
    console.log('开始检测try-catch-finally配对错误...');
    
    // 创建结果显示区域
    const resultDiv = document.createElement('div');
    resultDiv.className = 'fixed top-4 right-4 bg-white border border-gray-300 rounded-lg shadow-lg p-4 z-50 max-w-md';
    resultDiv.innerHTML = '<h3 class="font-bold text-lg mb-2 text-blue-600">语法错误检测</h3><div id="detection-results"></div>';
    document.body.appendChild(resultDiv);
    
    const resultsContainer = resultDiv.querySelector('#detection-results');
    
    // 1. 获取所有JavaScript代码
    const scriptTags = document.querySelectorAll('script');
    let allJS = '';
    
    scriptTags.forEach((script, index) => {
        if (!script.src && script.textContent.trim()) {
            allJS += script.textContent + '\n\n';
        }
    });
    
    // 2. 移除注释，避免干扰
    // 移除多行注释
    allJS = allJS.replace(/\/\*[\s\S]*?\*\//g, '');
    // 移除单行注释
    allJS = allJS.replace(/\/\/.*?$/gm, '');
    
    // 3. 计算try、catch和finally的数量
    const tryCount = (allJS.match(/try\s*{/g) || []).length;
    const catchCount = (allJS.match(/catch\s*\(/g) || []).length;
    const finallyCount = (allJS.match(/finally\s*{/g) || []).length;
    
    // 4. 显示统计结果
    let resultHTML = `
        <div class="mb-3">
            <p class="font-medium">统计结果:</p>
            <p>try语句数量: <strong>${tryCount}</strong></p>
            <p>catch语句数量: <strong>${catchCount}</strong></p>
            <p>finally语句数量: <strong>${finallyCount}</strong></p>
        </div>
    `;
    
    // 5. 检查配对情况
    if (tryCount === catchCount + finallyCount) {
        resultHTML += '<div class="p-2 bg-green-100 text-green-800 rounded">✅ 所有try语句都有正确的catch或finally配对</div>';
    } else {
        const diff = tryCount - (catchCount + finallyCount);
        resultHTML += `
            <div class="p-2 bg-red-100 text-red-800 rounded mb-3">
                ❌ 错误: try语句数量(${tryCount})与catch+finally数量(${catchCount + finallyCount})不匹配!
                ${diff > 0 ? `缺少 ${diff} 个catch或finally块` : `多出 ${Math.abs(diff)} 个catch或finally块`}
            </div>
        `;
        
        // 尝试找出问题函数
        const problematicFunctions = findProblematicFunctions(allJS);
        if (problematicFunctions.length > 0) {
            resultHTML += '<div class="mb-2"><p class="font-medium">可能存在问题的函数:</p><ul class="list-disc pl-5">';
            problematicFunctions.forEach(func => {
                resultHTML += `<li>${func.name}: try=${func.try}, catch=${func.catch}, finally=${func.finally}</li>`;
            });
            resultHTML += '</ul></div>';
        }
        
        // 提供修复建议
        resultHTML += `
            <div class="mt-3">
                <p class="font-medium text-blue-600">修复建议:</p>
                <ul class="list-disc pl-5 text-sm">
                    <li>检查所有try语句，确保每个都有对应的catch或finally</li>
                    <li>检查是否有多余的catch或finally语句</li>
                    <li>特别注意函数嵌套中的try-catch结构</li>
                    <li>使用浏览器控制台(F12)查看详细的JavaScript错误信息</li>
                </ul>
            </div>
        `;
    }
    
    resultsContainer.innerHTML = resultHTML;
    
    console.log('检测完成');
}

// 尝试找出可能有问题的函数
function findProblematicFunctions(jsCode) {
    const problematicFunctions = [];
    
    // 查找所有函数定义
    const functionRegex = /function\s+([a-zA-Z0-9_$]+)\s*\([^)]*\)\s*{([\s\S]*?)(?=function\s+|$|\}\})/g;
    let match;
    
    while ((match = functionRegex.exec(jsCode)) !== null) {
        const funcName = match[1];
        const funcBody = match[2];
        
        const tryCount = (funcBody.match(/try\s*{/g) || []).length;
        const catchCount = (funcBody.match(/catch\s*\(/g) || []).length;
        const finallyCount = (funcBody.match(/finally\s*{/g) || []).length;
        
        if (tryCount !== catchCount + finallyCount) {
            problematicFunctions.push({
                name: funcName,
                try: tryCount,
                catch: catchCount,
                finally: finallyCount
            });
        }
    }
    
    return problematicFunctions;
}

// 页面加载完成后自动运行检测
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', detectTryCatchErrors);
} else {
    detectTryCatchErrors();
}