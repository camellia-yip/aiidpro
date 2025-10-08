// 直接在浏览器中检测index.html中的JavaScript语法错误
// 使用方法：在浏览器中打开index.html，然后在控制台运行此脚本

console.log('开始检测JavaScript语法错误...');

// 1. 获取所有script标签
const scriptTags = document.querySelectorAll('script');
console.log(`找到 ${scriptTags.length} 个script标签`);

// 2. 尝试解析每个script标签的内容
scriptTags.forEach((script, index) => {
    console.log(`\n检查第${index+1}个script标签:`);
    console.log(`标签内容类型: ${script.type || 'application/javascript'}`);
    
    const scriptContent = script.textContent;
    
    if (script.src) {
        console.log(`外部脚本: ${script.src}`);
        return; // 跳过外部脚本
    }
    
    // 只检查包含内容的内联脚本
    if (scriptContent.trim()) {
        try {
            // 尝试创建一个函数来解析代码，这是一种简单的语法检查方法
            new Function(scriptContent);
            console.log('✅ 语法检查通过');
            
            // 额外检查try-catch-finally配对
            const tryCount = (scriptContent.match(/try\s*{/g) || []).length;
            const catchCount = (scriptContent.match(/catch\s*\(/g) || []).length;
            const finallyCount = (scriptContent.match(/finally\s*{/g) || []).length;
            
            console.log(`  try语句: ${tryCount}, catch语句: ${catchCount}, finally语句: ${finallyCount}`);
            
            if (tryCount === catchCount + finallyCount) {
                console.log('  ✅ try-catch-finally配对正常');
            } else {
                console.log(`  ❌ 配对异常: try(${tryCount}) != catch+finally(${catchCount + finallyCount})`);
                
                // 尝试定位问题位置
                findPotentialIssues(scriptContent);
            }
        } catch (error) {
            console.error('❌ 语法错误:', error.message);
            
            // 尝试找到错误位置
            const lineNumber = getErrorLineNumber(error);
            if (lineNumber) {
                console.log(`  可能的错误行: ${lineNumber}`);
                showContextLines(scriptContent, lineNumber);
            }
        }
    } else {
        console.log('空脚本，跳过检查');
    }
});

// 辅助函数：获取错误行号
function getErrorLineNumber(error) {
    const match = error.stack?.match(/:([0-9]+):[0-9]+/);
    return match ? parseInt(match[1]) : null;
}

// 辅助函数：显示错误行附近的上下文
function showContextLines(content, lineNumber, contextLines = 3) {
    const lines = content.split('\n');
    const start = Math.max(0, lineNumber - contextLines - 1);
    const end = Math.min(lines.length, lineNumber + contextLines);
    
    console.log('错误行上下文:');
    for (let i = start; i < end; i++) {
        const lineNum = i + 1;
        const marker = lineNum === lineNumber ? '👉' : '  ';
        console.log(`${marker} ${lineNum}: ${lines[i].trim()}`);
    }
}

// 辅助函数：尝试找出潜在问题
function findPotentialIssues(content) {
    // 尝试找出没有正确配对的try-catch-finally
    const lines = content.split('\n');
    let tryStack = [];
    
    lines.forEach((line, index) => {
        if (line.trim().startsWith('try {')) {
            tryStack.push(index + 1); // 行号从1开始
        } else if (line.trim().startsWith('catch (')) {
            if (tryStack.length > 0) {
                tryStack.pop();
            } else {
                console.log(`  ⚠️ 警告：在第${index + 1}行发现未配对的catch语句`);
            }
        } else if (line.trim().startsWith('finally {')) {
            if (tryStack.length > 0) {
                tryStack.pop();
            } else {
                console.log(`  ⚠️ 警告：在第${index + 1}行发现未配对的finally语句`);
            }
        }
    });
    
    if (tryStack.length > 0) {
        tryStack.forEach(lineNum => {
            console.log(`  ⚠️ 警告：在第${lineNum}行开始的try语句可能没有正确的catch或finally配对`);
        });
    }
}

console.log('\n语法检查完成！');

// 额外功能：导出所有JavaScript代码到控制台，以便进一步分析
function exportAllJavaScript() {
    console.log('\n=== 导出所有JavaScript代码 ===');
    let allJS = '';
    
    document.querySelectorAll('script:not([src])').forEach((script, index) => {
        if (script.textContent.trim()) {
            console.log(`\n--- Script ${index + 1} ---`);
            console.log(script.textContent);
            allJS += script.textContent + '\n\n';
        }
    });
    
    return allJS;
}

// 运行检测
function runFullDetection() {
    console.log('\n=== 开始全面检测 ===');
    
    // 1. 检查DOM元素是否存在
    checkDomElements();
    
    // 2. 检查关键函数是否存在
    checkKeyFunctions();
    
    console.log('\n=== 检测完成 ===');
}

// 检查DOM元素
function checkDomElements() {
    const requiredElements = [
        'welcome-screen', 'profile-input-screen', 'conversation-screen', 'end-screen',
        'start-button', 'profile-form', 'conversation-form', 'messages-container',
        'message-input', 'send-message', 'voice-input', 'end-conversation'
    ];
    
    console.log('\n检查必需的DOM元素:');
    requiredElements.forEach(id => {
        const element = document.getElementById(id);
        if (element) {
            console.log(`✅ 找到元素: #${id}`);
        } else {
            console.log(`❌ 未找到元素: #${id}`);
        }
    });
}

// 检查关键函数
function checkKeyFunctions() {
    const keyFunctions = [
        'init', 'checkSystemStatus', 'sendUserMessage', 
        'generateResponseSuggestions', 'startVoiceRecording'
    ];
    
    console.log('\n检查关键函数:');
    keyFunctions.forEach(funcName => {
        if (typeof window[funcName] === 'function') {
            console.log(`✅ 函数存在: ${funcName}()`);
        } else {
            console.log(`❌ 函数不存在: ${funcName}()`);
        }
    });
}

// 导出工具函数，方便在控制台手动调用
export { runFullDetection, exportAllJavaScript };
console.log('\n提示: 在控制台可以调用以下函数进行更详细的检测:');
console.log('  - runFullDetection(): 运行全面检测');
console.log('  - exportAllJavaScript(): 导出所有JavaScript代码');