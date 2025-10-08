import requests
import json
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

class LLMSuggestionService:
    """话术生成引擎服务"""
    
    def __init__(self):
        # Mock阶段：默认使用Mock模式
        self.mock_enabled = True
        # 初始化API配置
        self.api_provider = "deepseek"  # 默认使用DeepSeek API
        
        # 从环境变量加载API配置
        self.deepseek_api_key = os.getenv("DEEPSEEK_API_KEY", "")
        self.deepseek_api_url = os.getenv("DEEPSEEK_API_URL", "https://api.deepseek.com/v1/chat/completions")
    
    def generate_suggestion(self, scene, profile, conversation_history=None):
        """
        基于场景、人物信息和对话历史生成合适的提示语
        
        Args:
            scene: 当前场景
            profile: 人物档案信息（包含name, tags, last_meeting等）
            conversation_history: 对话历史列表，包含之前的用户消息和系统回复
        
        Returns:
            str: 生成的提示语
        """
        # 确保对话历史是列表格式
        conversation_history = conversation_history or []
        
        # Mock模式
        if self.mock_enabled:
            contact_name = profile.get("name", "")
            
            # 特殊处理"乌萨奇老师"场景
            if '老师' in contact_name or '乌萨奇' in contact_name:
                # 详细的多轮对话模拟
                if len(conversation_history) > 0:
                    # 检查历史消息中是否包含特定关键词
                    last_user_message = ''
                    # 从后往前找最后一条用户消息
                    for msg in reversed(conversation_history):
                        if msg.get('role') == 'user':
                            last_user_message = msg.get('content', '')
                            break
                    
                    # 统计对话轮次
                    user_message_count = sum(1 for msg in conversation_history if msg.get('role') == 'user')
                    
                    # 检查是否有连续的"问题"消息
                    has_repeated_question = False
                    if len(conversation_history) > 2:
                        last_two_user_messages = []
                        for msg in reversed(conversation_history):
                            if msg.get('role') == 'user':
                                last_two_user_messages.append(msg.get('content', ''))
                                if len(last_two_user_messages) == 2:
                                    break
                        if len(last_two_user_messages) >= 2:
                            has_repeated_question = ('问题' in last_two_user_messages[0] and '问题' in last_two_user_messages[1]) or \
                                                  ('问' in last_two_user_messages[0] and '问' in last_two_user_messages[1])
                    
                    # 根据关键词生成不同的回复
                    if has_repeated_question:
                        return f"{contact_name}，我很乐意帮助您解答课程相关问题。请问是关于课程内容、作业安排还是考试方面的疑问呢？"
                    elif '问题' in last_user_message or '问' in last_user_message:
                        if user_message_count > 1:
                            return f"{contact_name}，关于课程方面的问题，我可以为您详细解答。您具体想了解课程内容、考核方式还是学习方法呢？"
                        else:
                            return f"{contact_name}，您好！请问您有什么课程问题想要请教我吗？我会尽力为您解答。"
                    elif '好久不见' in last_user_message:
                        return f"{contact_name}，好久不见！最近学习怎么样？有什么课程内容需要我帮助讲解的吗？"
                    elif '挺好的' in last_user_message or '不错' in last_user_message or '好' in last_user_message:
                        return f"{contact_name}，看到你学习进展顺利，我很高兴！如果在课程学习过程中有任何疑问，随时都可以来问我。"
                    elif '课程' in last_user_message:
                        return f"{contact_name}，关于课程方面，我可以为您介绍教学大纲、重点内容或者学习方法，您更想了解哪方面？"
                    elif len(conversation_history) > 1:
                        # 根据对话轮次调整回复
                        if user_message_count == 2:
                            return f"{contact_name}，您刚才提到的问题，我认为可以从以下几个方面考虑..."
                        elif user_message_count == 3:
                            return f"{contact_name}，针对您的后续问题，我建议您可以这样理解..."
                        else:
                            return f"{contact_name}，我们继续讨论刚才的话题。您还有什么其他想法或疑问吗？"
                return f"{contact_name}，您好！很高兴见到您，有什么课程学习上的问题需要我帮助吗？"
            
            # 其他场景的处理
            # 简单的多轮对话模拟
            if len(conversation_history) > 0:
                # 检查历史消息中是否包含特定关键词
                last_user_message = ''
                # 从后往前找最后一条用户消息
                for msg in reversed(conversation_history):
                    if msg.get('role') == 'user':
                        last_user_message = msg.get('content', '')
                        break
                
                # 根据关键词生成不同的回复
                if '战狼' in last_user_message:
                    return f"{contact_name}先生，《战狼》系列确实给观众留下了深刻印象。听说拍摄时坦克没有后视镜，语言沟通也有障碍，这些问题您是如何克服的呢？"
                elif '困难' in last_user_message:
                    return f"{contact_name}先生，拍摄过程中最大的困难确实是在陌生环境下协调各方资源。我们不仅要克服语言障碍，还要应对复杂的拍摄条件，不过这些挑战也让电影更加真实动人。"
                elif '计划' in last_user_message or '未来' in last_user_message:
                    return f"{contact_name}先生，未来我计划继续拍摄更多展现中国军人风采的电影，同时也在筹备一些新的题材，希望能够给观众带来更多惊喜。"
                elif '想法' in last_user_message or '问题' in last_user_message or '问' in last_user_message:
                    return f"{contact_name}先生，很高兴接受您的采访。作为一名演员，我觉得最重要的是用心去诠释每一个角色，用真诚打动观众。您有什么具体想了解的吗？"
                elif len(conversation_history) > 1:
                    # 如果是多轮对话但没有特定关键词，返回更符合上下文的通用回复
                    return f"{contact_name}先生，{scene}的氛围真不错。我们继续刚才的话题，您觉得..."
            return f"{contact_name}先生您好，很高兴再次采访您这位实力派演员。期待今天的交流。"
        
        # 根据配置的API提供商调用对应的API
        if self.api_provider == "deepseek" and self.deepseek_api_key:
            return self.call_deepseek_api(scene, profile, conversation_history)
        elif self.api_provider == "dify":
            return self.call_dify_api(scene, profile)
        
        # 如果没有配置有效的API，则返回默认话术
        contact_name = profile.get("name", "")
        return f"Hi {contact_name}! Nice to see you in {scene}."
    
    def call_dify_api(self, scene, profile):
        """
        调用Dify API生成话术
        （预留方法，当前未实现）
        """
        # 这里是Dify API的实现代码框架
        return ""  # 当前未实现
    
    def call_deepseek_api(self, scene, profile, conversation_history=None):
        """
        调用DeepSeek API生成话术
        
        Args:
            scene: 当前场景
            profile: 人物档案信息（包含name, tags, last_meeting等）
            conversation_history: 对话历史列表
        
        Returns:
            str: 生成的提示语
        """
        try:
            # 确保对话历史是列表格式
            conversation_history = conversation_history or []
            
            # 准备请求头
            headers = {
                "Authorization": f"Bearer {self.deepseek_api_key}",
                "Content-Type": "application/json"
            }
            
            # 准备提示词
            contact_name = profile.get("name", "")
            tags = profile.get("tags", [])
            last_meeting = profile.get("last_meeting", "")
            
            # 构建基础提示
            base_prompt = f"""
            你是一个智能眼镜社交辅助系统的话术生成器。
            请根据以下信息生成一句适合当前场景的回应：
            - 联系人姓名：{contact_name}
            - 联系人标签：{', '.join(tags) if tags else '无'}
            - 上次见面时间：{last_meeting if last_meeting else '未知'}
            - 当前场景：{scene}
            
            要求：
            1. 语言自然、友好
            2. 符合社交礼仪
            3. 结合场景特点和对话历史上下文
            4. 如果有标签信息，请适当提及
            5. 保持简洁（不超过50个汉字）
            """
            
            # 构建消息列表，包含系统消息、基础提示和对话历史
            messages = [
                {"role": "system", "content": "你是一个智能眼镜社交辅助系统的话术生成器。"}
            ]
            
            # 添加基础提示作为第一条用户消息
            messages.append({"role": "user", "content": base_prompt})
            
            # 添加对话历史到消息列表
            for msg in conversation_history:
                if isinstance(msg, dict) and 'role' in msg and 'content' in msg:
                    messages.append({
                        "role": "user" if msg['role'] == 'user' else "assistant",
                        "content": msg['content']
                    })
            
            # 准备请求体
            payload = {
                "model": "deepseek-chat",
                "messages": messages,
                "temperature": 0.7,
                "max_tokens": 150
            }
            
            # 发送请求
            response = requests.post(self.deepseek_api_url, headers=headers, json=payload)
            response.raise_for_status()  # 抛出HTTP错误
            
            # 解析响应
            response_data = response.json()
            suggestion = response_data["choices"][0]["message"]["content"].strip()
            
            return suggestion
            
        except Exception as e:
            print(f"DeepSeek API调用错误: {str(e)}")
            # 出错时返回默认话术
            contact_name = profile.get("name", "")
            return f"Hi {contact_name}! Nice to see you in {scene}."
    
    def enable_api(self, provider="deepseek"):
        """启用API模式"""
        self.mock_enabled = False
        self.api_provider = provider
        return True
    
    def disable_api(self):
        """禁用API模式，使用Mock模式"""
        self.mock_enabled = True
        return True
    
    def set_api_provider(self, provider):
        """设置API提供商"""
        if provider in ["deepseek", "dify"]:
            self.api_provider = provider
            return True
        return False

# 单例模式
llm_service = LLMSuggestionService()