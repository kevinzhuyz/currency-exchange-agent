"""
Currency Exchange Agent for Vertex AI Reasoning Engine
"""
import requests
import json
from typing import Dict, Any
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

class CurrencyExchangeAgent:
    """货币兑换智能体 - 符合 Vertex AI 要求的格式"""

    def __init__(self):
        """初始化智能体"""
        pass

    def get_exchange_rate(
        self,
        currency_from: str = "USD",
        currency_to: str = "EUR",
        currency_date: str = "latest"
    ) -> Dict[str, Any]:
        """获取汇率数据"""
        try:
            # 创建一个带有重试策略的会话
            session = requests.Session()

            # 配置重试策略
            retry_strategy = Retry(
                total=3,
                backoff_factor=1,
                status_forcelist=[429, 500, 502, 503, 504],
            )

            adapter = HTTPAdapter(max_retries=retry_strategy)
            session.mount("http://", adapter)
            session.mount("https://", adapter)

            # 设置请求头
            headers = {
                'User-Agent': 'CurrencyExchangeAgent/1.0',
                'Accept': 'application/json',
            }

            # 发送请求
            response = session.get(
                f"https://api.frankfurter.app/{currency_date}",
                params={"from": currency_from, "to": currency_to},
                timeout=30,
                headers=headers
            )
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            return {"error": f"Failed to fetch exchange rate: {str(e)}"}

    def query(self, input_data: str) -> Dict[str, Any]:
        """
        Vertex AI Reasoning Engine 要求的主要方法
        必须接受字符串类型的输入参数
        """
        try:
            # 解析输入数据
            try:
                if isinstance(input_data, str):
                    input_dict = json.loads(input_data)
                else:
                    input_dict = input_data
            except (json.JSONDecodeError, TypeError):
                return {
                    "input": input_data,
                    "error": "Invalid JSON input",
                    "status": "error"
                }

            currency_from = input_dict.get("currency_from", "USD")
            currency_to = input_dict.get("currency_to", "EUR")
            currency_date = input_dict.get("currency_date", "latest")

            # 获取汇率
            rate_result = self.get_exchange_rate(currency_from, currency_to, currency_date)

            # 返回结果
            return {
                "input": input_data,
                "exchange_rate_result": rate_result,
                "status": "success"
            }

        except Exception as e:
            return {
                "input": input_data,
                "error": f"Failed to process query: {str(e)}",
                "status": "error"
            }
