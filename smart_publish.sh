#!/bin/bash
# 智能发布脚本：检查 → 重生成 → 发布

MAX_RETRIES=3
RETRY_COUNT=0

while [ $RETRY_COUNT -lt $MAX_RETRIES ]; do
    echo "=== 第 $((RETRY_COUNT+1)) 次尝试 ==="
    
    # 1. 执行发布
    cd /root/.openclaw/workspace-wechat-publisher/src
    python3 publish-v74.py >> /var/log/wechat-publish.log 2>&1
    
    # 2. 检查发布结果
    cd /root/.openclaw/workspace-wechat-publisher
    if /bin/bash pre_publish_check.sh; then
        echo "✅ 检查通过，发布成功"
        exit 0
    else
        echo "⚠️ 检查失败，需要重新生成"
        RETRY_COUNT=$((RETRY_COUNT+1))
        
        if [ $RETRY_COUNT -lt $MAX_RETRIES ]; then
            echo "等待5秒后重试..."
            sleep 5
        fi
    fi
done

echo "❌ 重试 $MAX_RETRIES 次后仍失败，请人工检查"
exit 1
