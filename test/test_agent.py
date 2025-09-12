"""
Test script for Currency Exchange Agent
"""
import sys
import os
import json
from pathlib import Path

# Add agent module to path
sys.path.append(str(Path(__file__).parent.parent / "agent"))

from agent.currency_agent import CurrencyExchangeAgent


def test_agent_locally():
    """本地测试智能体"""
    print("=== Local Testing ===")
    agent = CurrencyExchangeAgent()

    # 测试正常输入
    test_input = '{"currency_from": "USD", "currency_to": "EUR", "currency_date": "latest"}'
    result = agent.query(test_input)
    print("Test 1 - Normal input:")
    print(json.dumps(result, indent=2, ensure_ascii=False))

    # 测试无效JSON输入
    test_input_invalid = 'invalid json'
    result = agent.query(test_input_invalid)
    print("\nTest 2 - Invalid JSON input:")
    print(json.dumps(result, indent=2, ensure_ascii=False))

    # 测试不同的货币对
    test_input_jpy = '{"currency_from": "USD", "currency_to": "JPY", "currency_date": "latest"}'
    result = agent.query(test_input_jpy)
    print("\nTest 3 - USD to JPY:")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    test_agent_locally()
