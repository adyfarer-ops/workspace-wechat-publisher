#!/bin/bash
# 发布前完整检查脚本（含文案检查）

LOG_FILE="/var/log/wechat-publish.log"
CHECK_LOG="/var/log/wechat-check.log"

echo "=== 发布前检查 $(date) ===" | tee -a "$CHECK_LOG"

# 获取最新发布信息
TITLE=$(tail -200 "$LOG_FILE" | grep "标题:" | tail -1 | sed 's/.*标题://' | tr -d '"' | tr -d ' ')

echo "标题: $TITLE" | tee -a "$CHECK_LOG"

ERRORS=0

# 检查1: 标题是否带不合理的日期
# 允许节日日期（3.8女神节、2.14情人节等），不允许普通日子带日期
TODAY=$(date +"%m月%d日")
TODAY_MONTH=$(date +%m)
TODAY_DAY=$(date +%d)

# 检查是否是重大节日
IS_HOLIDAY=0
if [ "$TODAY_MONTH" = "03" ] && [ "$TODAY_DAY" = "08" ]; then
    IS_HOLIDAY=1  # 女神节
elif [ "$TODAY_MONTH" = "02" ] && [ "$TODAY_DAY" = "14" ]; then
    IS_HOLIDAY=1  # 情人节
elif [ "$TODAY_MONTH" = "01" ] || [ "$TODAY_MONTH" = "02" ]; then
    # 春节期间（农历正月初一前后）
    if echo "$TITLE" | grep -qE '春节|大年初|除夕'; then
        IS_HOLIDAY=1
    fi
fi

# 如果不是节日，但标题带日期，则报错
if [ $IS_HOLIDAY -eq 0 ]; then
    # 检查是否包含日期格式（但允许数字吸引型如"8条"）
    if echo "$TITLE" | grep -qE '^[⁰¹²³⁴⁵⁶⁷⁸⁹₀₁₂₃₄₅₆₇₈₉]+[月日号]|[⁰¹²³⁴⁵⁶⁷⁸⁹₀₁₂₃₄₅₆₇₈₉]+[月日号].*这样发'; then
        echo "❌ 错误: 普通日子标题不应该带日期!" | tee -a "$CHECK_LOG"
        ERRORS=$((ERRORS+1))
    fi
    # 检查是否包含"⁹日"这种简写（会误解为9月9日）
    if echo "$TITLE" | grep -qE '^[⁰¹²³⁴⁵⁶⁷⁸⁹]+日'; then
        echo "❌ 错误: 标题包含易误解的日期简写!" | tee -a "$CHECK_LOG"
        ERRORS=$((ERRORS+1))
    fi
fi

# 检查2: 标题是否带字数统计
if echo "$TITLE" | grep -qE '[（(][0-9]+字[)）]'; then
    echo "❌ 错误: 标题包含字数统计!" | tee -a "$CHECK_LOG"
    ERRORS=$((ERRORS+1))
fi

# 检查3: 标题长度
TITLE_LEN=${#TITLE}
if [ "$TITLE_LEN" -gt 25 ]; then
    echo "❌ 错误: 标题过长($TITLE_LEN字)!" | tee -a "$CHECK_LOG"
    ERRORS=$((ERRORS+1))
fi

if [ "$TITLE_LEN" -lt 10 ]; then
    echo "❌ 错误: 标题过短($TITLE_LEN字)!" | tee -a "$CHECK_LOG"
    ERRORS=$((ERRORS+1))
fi

# 检查4: 是否包含橘子诗
if echo "$TITLE" | grep -q "橘子诗"; then
    echo "❌ 错误: 标题包含橘子诗!" | tee -a "$CHECK_LOG"
    ERRORS=$((ERRORS+1))
fi

# 检查5: 是否包含9月9日/重阳节相关内容
if echo "$TITLE" | grep -qE '9.?9|重阳|九月九'; then
    echo "❌ 错误: 标题包含重阳节相关内容!" | tee -a "$CHECK_LOG"
    ERRORS=$((ERRORS+1))
fi

# 检查6: 检查文案条数
MOMENTS_COUNT=$(tail -100 "$LOG_FILE" | grep -o "共.*条" | tail -1 | grep -o '[0-9]\+')
if [ -n "$MOMENTS_COUNT" ]; then
    if [ "$MOMENTS_COUNT" -lt 6 ] || [ "$MOMENTS_COUNT" -gt 10 ]; then
        echo "❌ 错误: 文案条数不符合要求($MOMENTS_COUNT条，应为6-10条)!" | tee -a "$CHECK_LOG"
        ERRORS=$((ERRORS+1))
    fi
fi

# 检查结果
if [ $ERRORS -gt 0 ]; then
    echo "❌ 检查失败，发现 $ERRORS 个错误，需要重新生成" | tee -a "$CHECK_LOG"
    exit 1
else
    echo "✅ 所有检查通过，可以发布" | tee -a "$CHECK_LOG"
    exit 0
fi
