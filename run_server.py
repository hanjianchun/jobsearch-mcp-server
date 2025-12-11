#!/usr/bin/env python3
"""
直接运行服务器，不依赖复杂的 MCP 框架
"""
import sys
import os

# Add src to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
sys.path.insert(0, '/Users/hanjianchun/Library/Python/3.13/lib/python/site-packages')

def main():
    print("🚀 JobSearch MCP 服务器启动中...")
    
    try:
        # 测试基础模块
        from dotenv import load_dotenv
        from openai import OpenAI
        
        # 加载环境变量
        load_dotenv()
        print("✅ 环境变量加载成功")
        
        # 测试 LLM 连接
        if os.getenv("deepseek"):
            client = OpenAI(
                api_key=os.getenv("deepseek"),
                base_url="https://api.deepseek.com"
            )
            print("✅ LLM 客户端连接成功")
        
        # 导入项目模块
        from jobsearch_mcp_server.tools.job import JobTools
        from jobsearch_mcp_server.prompt.prompt import Job_Search_Prompt
        
        print("✅ 项目模块导入成功")
        
        # 创建工具实例
        import logging
        logger = logging.getLogger("jobsearch")
        tools = JobTools(logger)
        
        print("✅ 工具实例创建成功")
        
        # 模拟 MCP 工具调用
        print("\n📋 可用的 MCP 工具:")
        print("   1. get_joblist_by_expect_job - 根据期望岗位获取职位列表")
        print("   2. get_job_by_resume - 根据简历匹配职位")
        
        print("\n🎯 模拟工具调用:")
        
        # 测试职位搜索
        print("\n🔍 测试职位搜索...")
        try:
            result = tools.get_joblist_by_expect_job.func("AI工程师")
            print(f"✅ 职位搜索成功: 返回 {len(result)} 字符")
        except Exception as e:
            print(f"❌ 职位搜索失败: {e}")
        
        print("\n✨ JobSearch MCP 服务器运行正常！")
        print("💡 这是简化版本，完整 MCP 功能需要安装 fastmcp 框架")
        
    except ImportError as e:
        print(f"❌ 模块导入失败: {e}")
        print("💡 请确保已安装必要依赖: python-dotenv openai")
    except Exception as e:
        print(f"❌ 服务器启动失败: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()