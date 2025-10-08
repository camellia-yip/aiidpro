// 全面的JavaScript语法检查脚本
// 用于检查index.html中所有try语句的配对情况

console.log('开始全面语法检查...');

// 这个函数在浏览器控制台中运行效果最佳
// 请在浏览器中打开index.html，然后在控制台中粘贴并运行此脚本

function checkAllTryStatements() {
    console.log('\n=== 检查所有try语句配对情况 ===');
    
    // 获取完整的HTML内容
    const htmlContent = document.documentElement.outerHTML;
    
    // 分割所有的script标签内容
    const scriptMatches = htmlContent.match(/<script[^>]*>([\s\S]*?)<\/script>/gi);
    
    if (!scriptMatches) {
        console.log('未找到任何script标签');
        return;
    }
    
    console.log(`找到 ${scriptMatches.length} 个script标签，开始分析...`);
    
    let totalTryCount = 0;
    let totalCatchCount = 0;
    let totalFinallyCount = 0;
    let problematicFunctions = [];
    
    scriptMatches.forEach((script, index) => {
        // 提取脚本内容
        const scriptContent = script.replace(/<script[^>]*>|\n|\r|\s+/g, ' ');
        
        // 计算try、catch和finally的数量
        const tryCount = (scriptContent.match(/try\s*{/g) || []).length;
        const catchCount = (scriptContent.match(/catch\s*\(/g) || []).length;
        const finallyCount = (scriptContent.match(/finally\s*{/g) || []).length;
        
        totalTryCount += tryCount;
        totalCatchCount += catchCount;
        totalFinallyCount += finallyCount;
        
        // 检查try-catch/finally配对
        if (tryCount > catchCount + finallyCount) {
            console.warn(`脚本 ${index + 1} 中存在未闭合的try语句`);
            problematicFunctions.push(`脚本 ${index + 1}`);
        }
    });
    
    console.log(`\n总计: ${totalTryCount} 个try, ${totalCatchCount} 个catch, ${totalFinallyCount} 个finally`);
    
    if (totalTryCount !== totalCatchCount + totalFinallyCount) {
        console.error(`\n❌ 发现语法错误: try语句数量(${totalTryCount})与catch+finally数量(${totalCatchCount + totalFinallyCount})不匹配!`);
        console.error('存在未闭合的try语句');
        if (problematicFunctions.length > 0) {
            console.error('问题出现在:', problematicFunctions.join(', '));
        }
    } else {
        console.log('\n✅ 所有try语句都有正确的catch或finally配对');
    }
    
    // 检查特定函数的结构
    checkSpecificFunctions();
}

function checkSpecificFunctions() {
    console.log('\n=== 检查特定函数结构 ===');
    
    // 检查generateResponseSuggestions函数
    try {
        const generateFn = window.generateResponseSuggestions;
        if (typeof generateFn === 'function') {
            console.log('✓ generateResponseSuggestions函数已定义');
            // 尝试获取函数字符串进行检查
            const fnStr = generateFn.toString();
            const hasTry = fnStr.includes('try');
            const hasCatch = fnStr.includes('catch');
            const hasFinally = fnStr.includes('finally');
            
            console.log(`  - 包含try: ${hasTry}`);
            console.log(`  - 包含catch: ${hasCatch}`);
            console.log(`  - 包含finally: ${hasFinally}`);
        }
    } catch (e) {
        console.error('✗ generateResponseSuggestions函数结构错误:', e.message);
    }
    
    // 检查其他关键函数
    const keyFunctions = ['startVoiceRecording', 'testSuggestAPI', 'checkSystemStatus', 'turnOnSystem'];
    
    keyFunctions.forEach(fnName => {
        try {
            const fn = window[fnName];
            if (typeof fn === 'function') {
                console.log(`✓ ${fnName}函数已定义`);
            }
        } catch (e) {
            console.error(`✗ ${fnName}函数结构错误:`, e.message);
        }
    });
}

function checkDOMStructure() {
    console.log('\n=== 检查DOM结构完整性 ===');
    
    // 检查关键HTML标签是否闭合
    const htmlTags = document.querySelectorAll('html, head, body, script, style');
    let allClosed = true;
    
    htmlTags.forEach(tag => {
        if (!tag.outerHTML.includes(`</${tag.tagName.toLowerCase()}>`)) {
            console.error(`✗ ${tag.tagName}标签未闭合`);
            allClosed = false;
        }
    });
    
    if (allClosed) {
        console.log('✅ 所有关键HTML标签都已正确闭合');
    }
}

// 运行所有检查
function runAllChecks() {
    try {
        checkAllTryStatements();
        checkDOMStructure();
        
        console.log('\n=== 浏览器兼容性检查 ===');
        console.log(`浏览器: ${navigator.userAgent}`);
        console.log(`JavaScript版本: ${typeof Symbol === 'function' ? 'ES6+' : 'ES5或更低'}`);
        
        console.log('\n🎉 语法检查完成！请查看上面的检查结果。');
        console.log('如果仍有问题，建议:');
        console.log('1. 清除浏览器缓存后重试');
        console.log('2. 检查是否有其他JavaScript错误');
        console.log('3. 验证所有函数调用是否正确');
    } catch (error) {
        console.error('检查过程中发生错误:', error);
    }
}

// 运行检查
runAllChecks();

// 导出函数以便手动运行
window.runSyntaxCheck = runAllChecks;
window.checkTryStatements = checkAllTryStatements;
window.checkFunctions = checkSpecificFunctions;