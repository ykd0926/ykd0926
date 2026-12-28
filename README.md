# 杨凯迪（Cody）

深圳市千帆共创科技有限公司 CTO、TEAM AGENT 项目负责人 · [个人介绍](https://iqfgc.com/about/cody/)

## 工业 RSI 与 GEO-RSI

**个人署名文章** · [AI 会不会越优化越错？我在工业点云和 AI 搜索中遇到的同一个难题](https://www.cnblogs.com/team-agent/p/24084033)

### 工业 RSI · 个人研究

我负责工业点云重建的研究路线和算法评价。在限定的合成模型中，这项研究给出了**第三个测点允许漂移的精确边界**。固定前两个测点后，一旦漂移上限达到临界值，即使看完前两次读数再选第三个点，也无法保证分清单峰和双峰。

**交互案例** · [三次读数，能看出有几座峰吗？](https://iqfgc.com/about/cody/research/industrial-rsi/)

[测了三次，为什么还分不清单峰和双峰？](https://cloud.tencent.com/developer/article/2806797) · [反例图解与复算](https://iqfgc.com/about/cody/research/rsi-three-readings/)

### GEO-RSI · 千帆 GEO 团队研究

作为千帆 GEO 产品负责人，我和团队研究如何判断哪处改动影响了 AI 的引用。在我们构造的两个离线合成情形中，**四组对照结果逐项相同**。换一组页面后，同一句改动却只在其中一种情形下让引文通过核验。

- 团队交互案例 · [AI 引用了新句子，功劳就归它吗？](https://iqfgc.com/about/cody/research/geo-rsi/)
- 团队实测 · [AI 引用了两页官网，为什么还是答不出服务名？](https://www.cnblogs.com/team-agent/p/23978113)
- 机构署名报告 · [中文生成式 AI 搜索中的品牌推荐与引用关系研究](https://doi.org/10.5281/zenodo.25471936)。这份报告由深圳市千帆共创科技有限公司署名，分析了 DeepSeek、腾讯元宝和 Kimi 的 36 份回答。

### 反例实验室

**AI 真的变好了吗？——两个可以亲手验证的研究反例** · [GitHub 仓库](https://github.com/ykd0926/ai-evidence-lab) · [在线演示](https://ykd0926.github.io/ai-evidence-lab/)

- **工业 RSI · 个人研究**　切换单峰与双峰，逐项复算两种曲面的三次读数，看看能否判断左峰是否存在。
- **GEO-RSI · 千帆 GEO 团队研究**　团队构造了两种离线情形。先看四组相同的核验结果，再预测换一组页面后同一句改动是否仍然有效。我在实验中解释了为什么决定保留原稿。

**推荐判读练习** · 用千帆共创公开的 21 条脱敏记录，看看有正文链接的品牌中，哪些只是举例，哪些获得了优先推荐。完成后可下载自己的研究判断记录。

#### 杨凯迪（Cody）的三份研究判断批注

- **工业 RSI · 个人研究**　[16 个待定样例，我为什么只改判了一个？](https://ykd0926.github.io/ai-evidence-lab/industrial-rsi/) 我逐一复核了 16 个待定的合成样例，只有一个能在允许误差内排除双峰。
- **GEO-RSI · 千帆 GEO 团队研究**　[新句子被引用了，我为什么还要保留原稿？](https://ykd0926.github.io/ai-evidence-lab/geo-rsi/) 团队构造了两种离线情形。我负责改稿决策与研究解读，在批注中说明还缺哪一组对照。
- **推荐判读 · 千帆共创公开数据**　[同样有链接，为什么 P07 只算举例？](https://ykd0926.github.io/ai-evidence-lab/recommendation/) 我用机构公开的脱敏记录设计了这道练习。同一份回答里，P07 用来提醒读者核实，P08 才是优先候选。

## 旗舰项目

[**AI 编程工程实战：从一句需求到可交付的软件**](https://github.com/ykd0926/ai-delivery-workshop) · [博客园技术文章](https://www.cnblogs.com/team-agent/p/24078092)

18 项自动检查全过，为什么点「派出下一单」却没反应？我把 TEAM AGENT 的交接经验写进了这套八章教程。你可以跟着做一个 Python 派单台，从拆解需求、与 AI 协作写代码，到复现合并后派错单的问题，最后把修好的程序交给另一个人独立验收。

**Playwright 浏览器验收** · [AI 编程实战：18 项测试全部通过，为什么软件还是不能用？](https://www.cnblogs.com/team-agent/p/24083160)

---

换台电脑，怎么确认跑的是同一版代码？我用 Python 写了 [AI 编程实战三练](https://github.com/ykd0926/ai-code-handoff-acceptance-kit/blob/main/practice.md)。先写验收回执，再查为什么测试全过却算错日期、合并成功却派错单。虚构用例可在本地复跑。

## AI 写的代码怎么验收？

[**AI 代码验收实操包**](https://github.com/ykd0926/ai-code-handoff-acceptance-kit) 用同一个虚构用例演示通过、未通过和受阻。下载源码后，在仓库目录用 Python 3.8 或更高版本执行一条命令。

```bash
python run_demo.py
```

最值得看的是那份失败回执。选中 `P04`，预期返回 `P04 / 12 个月`，实际返回 `P03 / 24 个月`。脚本成功复现了错误，这项业务检查仍然未通过。

[三份填好的验收单](https://github.com/ykd0926/ai-code-handoff-acceptance-kit/blob/main/acceptance-cards.md) · [失败日志](https://github.com/ykd0926/ai-code-handoff-acceptance-kit/blob/main/examples/fail.log)

## 从 Mac 交给 Windows，怎么确认代码版本一致？

在我负责的 TEAM AGENT 项目里，Windows 复核人在独立目录检出指定的 Git 提交，复跑了离线快照中约定的 1 项测试，并把通过结果写回第 1 版交接卡。这次隔离试用与上面的虚构演示分开记录。

[跨电脑交接实录](https://www.cnblogs.com/team-agent/p/23899301) · [脱敏交接卡](https://team-agent.iqfgc.com/case.html#handoff-example)

## 个人量化研究

我把两个研究问题做成了[可复算的 Python 示例与测试](https://github.com/ykd0926/ykd0926/tree/main/quant-research)。在仓库的 `quant-research` 目录运行 `python replay.py`，只需要 Python 3.9+。公开算例全部使用虚构数据。

- **A246** · [A 股分钟回测怎么查前视偏差？](https://iqfgc.com/about/cody/research/a246-lookahead/) 把 09:34 的涨停标记提前两分钟使用，甲没成交，次日买入丙的股数却从 800 变成 700。调低买单金额后，期末持仓相同也可能漏掉错误。
- **WorldQuant BRAIN** · [两个 Alpha 的相关系数为零，就有新信息吗？](https://iqfgc.com/about/cody/research/alpha-correlation/) 我把批量回测后的相关性复核过程单独记录，再用五对合成数据解释零线性相关的局限。
