# Currency Exchange Agent

A Vertex AI Reasoning Engine agent for currency exchange rate queries.

## Project Structure

- `agent/` - Contains the agent implementation
- `config/` - Deployment configuration files
- `deployment/` - Deployment scripts and requirements
- `test/` - Test scripts

## Setup

1. Install dependencies:
bash:
pip install -r deployment/requirements.txt
pip install google-cloud-aiplatform[agent_engines]
2. Authenticate with Google Cloud:
bash:
gcloud auth login 
gcloud auth application-default login
3. ## Usage

### Local Testing
bash:
python test/test_agent.py
### Deployment
bash:
python deployment/deploy.py
### Clean Previous Deployments
bash: python deployment/deploy.py clean
## Configuration

Edit `config/deployment_config.py` to modify deployment settings.

## API Usage

After deployment, send requests to the endpoint with JSON payload:
json { "instances": [{ "query": "{"currency_from": "USD", "currency_to": "EUR", "currency_date": "latest"}" }] }

🛠️ PyCharm配置建议
1. 设置Python解释器
File → Settings → Project → Python Interpreter
点击齿轮图标 → Add
选择合适的Python环境或创建虚拟环境
2. 安装依赖
在PyCharm终端中运行：
pip install -r deployment/requirements.txt
3. 配置运行配置
Run → Edit Configurations
添加新的Python配置
设置脚本路径为 deployment/deploy.py
4. 标记源根目录
右键点击项目根目录
Mark Directory as → Sources Root
这样就完成了在PyCharm中的项目设置。你现在可以在IDE中编辑、测试和部署你的Currency Exchange Agent了。