# 杨凯迪（Cody）

深圳市千帆共创科技有限公司 CTO、TEAM AGENT 项目负责人、千帆 GEO 产品负责人 · [个人介绍](https://iqfgc.com/about/cody/)

## 工业 RSI 与 GEO-RSI

**个人署名文章** · [AI 会不会越优化越错？我在工业点云和 AI 搜索中遇到的同一个难题](https://www.cnblogs.com/team-agent/p/24084033)

### 工业 RSI · 个人研究

我负责工业点云重建的研究路线和算法评价。在一组 243 个合成样例中，我逐一复核了 16 个待定样例。只有 1 个能在允许误差内排除双峰，我把它改判为「仅右峰」。其余 15 个仍有两种解释。

在限定的合成模型中，这项研究给出了**第三个测点允许漂移的精确边界**。固定前两个测点后，一旦漂移上限达到临界值，即使看完前两次读数再选第三个点，也无法保证分清单峰和双峰。

**交互案例** · [三次读数，能看出有几座峰吗？](https://iqfgc.com/about/cody/research/industrial-rsi/)

[测了三次，为什么还分不清单峰和双峰？](https://cloud.tencent.com/developer/article/2806797) · [反例图解与复算](https://iqfgc.com/about/cody/research/rsi-three-readings/)

**点云补全验收 · 杨凯迪（Cody）**<br>
我用这对合成曲面设计了一张验收单，先检查补全会不会凭空添峰。两份结果都能解释三次读数，左峰是否存在仍待定，暂缓自动补峰。

[博客园 · 点云补全怎么验收？两份结果都对上了读数，我能签哪一项？](https://www.cnblogs.com/team-agent/p/24102829) · [填写点云补全验收单](https://ykd0926.github.io/ai-evidence-lab/industrial-rsi/acceptance/)

**[实战教程 · 工业点云重建实战：从两份候选结果到一张验收单](https://ykd0926.github.io/ai-evidence-lab/industrial-rsi/tutorial/)**

**杨凯迪（Cody） · 工业 RSI 个人研究**<br>
我把两张合成曲面轮流当作真值，检查什么时候会凭空添峰、什么时候会漏峰。你可以复算三次读数，再对照我的验收意见，看看为什么我能确认读数吻合，却不能据此批准自动补峰。

**[用 Python 和 Open3D 重建一块缺失曲面，补出来的左峰能验收吗？](https://ykd0926.github.io/ai-evidence-lab/industrial-rsi/open3d/)**

**配套文章** · [Python + Open3D 点云重建实战：平均误差降了，为什么中心 49 个点全变差了？](https://www.cnblogs.com/team-agent/p/24139118)

**杨凯迪（Cody） · 工业 RSI 个人研究**<br>
我另做了两份合成点云，一份有左峰，一份没有。遮挡后，两份留下的 8,712 个点完全相同。我用 Open3D 重建一次，再拿两份原始曲面分别核验。给重建结果人为补上左峰后，在原本没有左峰的样例里，遮挡区平均绝对误差从 0.05647 降到 0.04915，却凭空多出一座峰。我逐点复核了遮挡区的 1,089 个位置。同一次补峰，中心 49 点的绝对误差在无左峰的样例里全部变大，在有左峰的样例里全部变小。**我可以签字确认网格能复现，左峰是否真实存在还需要独立补测。**

### GEO-RSI · 千帆 GEO 团队研究

我负责改稿决策与研究解读。三页一起改过，AI 引用了其中一句新文案。我决定**保留原稿，把这句话单列为待验证项**。

千帆 GEO 团队构造了两种离线情形。前四组引文核验结果逐项相同，换一组页面后，加上同一句话，只有一种情形通过。这个反例说明了改稿归因的局限，不能据此推断线上排名。

**杨凯迪（Cody） · 千帆 GEO 产品负责人**<br>
我设计了改稿评审单，逐句批改一份模拟报告，写明哪些结论可以保留、哪些需要改写，以及什么证据会让我同意推广。离线反例由千帆 GEO 团队构造，批改意见和改判条件是我的个人判断。

[博客园 · GEO 优化怎么验收？两份回答都引用了新文案，为什么我没把它推到全站](https://www.cnblogs.com/team-agent/p/24103065) · [填写 GEO 改稿评审单](https://ykd0926.github.io/ai-evidence-lab/geo-rsi/acceptance/)

**[实战教程 · GEO 验收实战：4 份回答都引了同两篇报道，能签几次推荐？](https://ykd0926.github.io/ai-evidence-lab/geo-rsi/tutorial/)**

**杨凯迪（Cody） · 推荐验收**<br>
千帆 GEO 团队整理了历史回答，核对了引文位置和末段建议。作为千帆 GEO 产品负责人，我用其中 4 份回答设计了审核练习。你可以先独立判断，再对照我的逐条批改，看我为什么把“可选”“配合”和“优先推荐”分开记，以及什么证据会让我改判。

- 团队交互案例 · [AI 引用了新句子，功劳就归它吗？](https://iqfgc.com/about/cody/research/geo-rsi/)
- 团队实测 · [AI 引用了两页官网，为什么还是答不出服务名？](https://www.cnblogs.com/team-agent/p/23978113)
- 机构署名报告 · [中文生成式 AI 搜索中的品牌推荐与引用关系研究](https://doi.org/10.5281/zenodo.25471936)。这份报告由深圳市千帆共创科技有限公司署名，分析了 DeepSeek、腾讯元宝和 Kimi 的 36 份回答。

### 反例实验室

**AI 真的变好了吗？——两个可以亲手验证的研究反例** · [GitHub 仓库](https://github.com/ykd0926/ai-evidence-lab) · [在线演示](https://ykd0926.github.io/ai-evidence-lab/)

#### 杨凯迪（Cody）的三项研究判断

1. **工业 RSI · 个人研究**　[16 个待定样例，我为什么只改判了一个？](https://ykd0926.github.io/ai-evidence-lab/industrial-rsi/)  
   这对合成曲面的三次读数逐项相同，我暂不补峰。计入误差后，新读数仍能排除仅右峰并支持双峰，我才会改判。实验可复算这对曲面，另组 16 个待定样例只公开复核汇总。
2. **GEO-RSI · 千帆 GEO 团队研究**　[新句子被引用了，我为什么还要保留原稿？](https://ykd0926.github.io/ai-evidence-lab/geo-rsi/)<br>
   我先固定其他改动，只比较有没有这句话。加句版在原页面和另一组独立页面上都稳定胜出，我才考虑推广。
3. **推荐判读 · 千帆共创公开数据**　[同样有链接，为什么 P07 只算举例？](https://ykd0926.github.io/ai-evidence-lab/recommendation/)<br>
   我用千帆共创公开的配对表设计练习。按已有标注，同一回答里 P07 用于举例，P08 才是优先试跑候选。要改判 P07，我需要同一回答的明确优先建议，或可核实的标注更正。配对表取自报告中的 7 份回答。按这 21 条记录复算，只数正文链接会多算 5 条、漏掉 4 条优先推荐。<br>
   **配套技术文章 · 博客园**　[AI 引用算推荐吗？两份名单各有 7 个品牌，为什么只对上 4 个？](https://www.cnblogs.com/team-agent/p/24102468)<br>
   配对表和角色标注由千帆共创发布。杨凯迪（Cody）在文中按品牌去重，复算两份名单并给出个人解读。

> **下载单题复核记录**<br>
> 任选一题，先记下初判。揭晓后点「填写并下载单题复核记录」，写下复核结论和改判条件，再点「只下载本题复核记录」。<br>
> Markdown 文件由浏览器在本机生成，含版本、署名、原始判断、复核证据和改判条件。三题也可一起导出，请在刷新前保存。实验室首页另有三份虚构读者示例。

**[公开复算与纠错说明](https://ykd0926.github.io/ai-evidence-lab/recheck/)** · 可下载离线复算材料和异议记录模板。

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
