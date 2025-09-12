"""
Deployment script for Currency Exchange Agent
"""
import sys
import os
import json
from pathlib import Path

# Add agent module to path
sys.path.append(str(Path(__file__).parent.parent / "agent"))

import vertexai
from google.cloud import aiplatform
from vertexai.preview.reasoning_engines import ReasoningEngine

# Import configuration
try:
    from config.deployment_config import (
        PROJECT_ID,
        LOCATION,
        STAGING_BUCKET,
        AGENT_DISPLAY_NAME,
        AGENT_DESCRIPTION,
        ENDPOINT_DISPLAY_NAME,
        MACHINE_TYPE,
        MIN_REPLICA_COUNT,
        MAX_REPLICA_COUNT,
        REQUIREMENTS
    )
except ImportError:
    # Fallback configuration if import fails
    PROJECT_ID = "ai-gov-project-471313"
    LOCATION = "us-central1"
    STAGING_BUCKET = "gs://1031865284301_us_import_content_with_faq_csv"
    AGENT_DISPLAY_NAME = "currency_exchange_agent"
    AGENT_DESCRIPTION = "A currency exchange rate assistant"
    ENDPOINT_DISPLAY_NAME = "currency-exchange-agent-endpoint"
    MACHINE_TYPE = "e2-standard-4"
    MIN_REPLICA_COUNT = 1
    MAX_REPLICA_COUNT = 3
    REQUIREMENTS = ["requests>=2.25.0"]

# Import agent
try:
    from agent.currency_agent import CurrencyExchangeAgent
except ImportError:
    from currency_agent import CurrencyExchangeAgent


def create_and_deploy_agent():
    """
    创建并部署 currency exchange agent
    """
    try:
        print("=== Currency Exchange Agent Deployment ===")
        print(f"Project ID: {PROJECT_ID}")
        print(f"Location: {LOCATION}")
        print(f"Staging Bucket: {STAGING_BUCKET}")

        # Environment check
        print(f"Vertex AI version: {vertexai.__version__}")

        # 初始化 Vertex AI
        vertexai.init(
            project=PROJECT_ID,
            location=LOCATION,
        )

        aiplatform.init(
            project=PROJECT_ID,
            location=LOCATION,
            staging_bucket=STAGING_BUCKET,
        )

        print("=== Creating Reasoning Engine ===")

        # 创建智能体实例
        agent = CurrencyExchangeAgent()

        # 创建 Reasoning Engine (已移除不支持的 container_args 参数)
        engine = ReasoningEngine.create(
            agent,
            display_name=AGENT_DISPLAY_NAME,
            description=AGENT_DESCRIPTION,
            requirements=REQUIREMENTS
        )

        print(f"✓ Reasoning Engine created: {engine.resource_name}")

        # 部署到Endpoint
        print("=== Deploying Reasoning Engine ===")
        endpoint = engine.deploy(
            display_name=ENDPOINT_DISPLAY_NAME,
            machine_type=MACHINE_TYPE,
            min_replica_count=MIN_REPLICA_COUNT,
            max_replica_count=MAX_REPLICA_COUNT,
        )

        print(f"✓ Engine deployed to endpoint: {endpoint.display_name}")
        print(f"Endpoint resource name: {endpoint.resource_name}")

        # 保存部署信息
        deployment_info = {
            "engine_resource_name": engine.resource_name,
            "endpoint_resource_name": endpoint.resource_name,
            "endpoint_display_name": endpoint.display_name,
            "deployment_timestamp": str(engine.create_time),
            "project_id": PROJECT_ID,
            "location": LOCATION
        }

        with open("deployment_info.json", "w") as f:
            json.dump(deployment_info, f, indent=2)

        print("✓ Deployment info saved to deployment_info.json")

        return engine, endpoint

    except Exception as e:
        print(f"✗ Error during agent creation or deployment: {e}")
        import traceback
        traceback.print_exc()
        return None, None


def cleanup_previous_deployments():
    """
    清理之前的部署
    """
    try:
        print("=== Cleaning up previous deployments ===")

        # 初始化
        vertexai.init(project=PROJECT_ID, location=LOCATION)
        aiplatform.init(
            project=PROJECT_ID,
            location=LOCATION,
            staging_bucket=STAGING_BUCKET,
        )

        # 清理存储桶中的文件
        from google.cloud import storage
        storage_client = storage.Client()
        bucket_name = STAGING_BUCKET.replace("gs://", "")
        bucket = storage_client.bucket(bucket_name)

        # 删除reasoning_engine文件夹
        blobs = bucket.list_blobs(prefix="reasoning_engine/")
        for blob in blobs:
            print(f"Deleting {blob.name}")
            blob.delete()

        print("✓ Previous deployment files cleaned up")

    except Exception as e:
        print(f"Warning: Cleanup failed - {e}")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "clean":
        cleanup_previous_deployments()
    else:
        print("Starting currency exchange agent deployment...")
        engine, endpoint = create_and_deploy_agent()

        if engine and endpoint:
            print("\n🎉 Agent successfully deployed!")
            print(f"\nEngine: {engine.resource_name}")
            print(f"Endpoint: {endpoint.resource_name}")
            print("\nDeployment completed successfully!")
        else:
            print("\n❌ Agent deployment failed!")
