# 欧氏等球堆积多点上界和 Lasserre 上界的指数型下限

**janahesse580 · v1.0.0 · 2026-12-27 · 研究预印本 · 未经同行评议**

[English](README.md) · [版本归档](https://github.com/janahesse580-star/sphere-packing-moment-bounds/releases/tag/v1.0.0)

版本 DOI [10.5281/zenodo.25690919](https://doi.org/10.5281/zenodo.25690919)

[论文 PDF](paper/moments.pdf)（14 页） · [LaTeX 源文件](paper/moments.tex) · [英文文献对照](docs/moments-comparison.md)

## 两种上界方法能达到的精度

按最小球心距一归一化，记 $V_n$ 为单位球体积，中心强度 $\rho$ 对应密度 $\rho V_n/2^n$。以下 $\log$ 均为自然对数。两项结果给出的是**上界程序最优值的下限**。它们约束指定方法单独能给出的结论，无法据此判断真实堆积可达到的密度。

**定理 1.1** 对 Cohn、de Laat 和 Salmon 的欧氏多点上界给出

$$
\mathcal P_{n,k}\ge 2^{-n}\frac{\exp((1-\log 2)n/2)}{24e^2 k\sqrt n}
\qquad(n,k\ge 2).
$$

二点方法中已有相同的指数常数。本文用同一套子集权重同时检验所有锚点，对点数 $k$ 的损失只有线性因子。因此只要 $\limsup_n(\log k_n)/n<(1-\log 2)/2$，即使点数按一定的正指数增长，仅靠这个程序也无法给出 $2^{-n+o(n)}$ 的密度上界。

**定理 1.2** 针对 Cohn 和 Salmon 的正测度 Lasserre 上界。对任意 $n,t\ge 2$，完整第 $t$ 层满足

$$
\mathcal L_{n,t}\ge 2^{-n}\frac{\exp(\beta_t n)}{(t+1)^{80}},
\qquad
\beta_t=\min_{2\le d\le t}\frac{\log(2d/(d+1))}{2(d+1)}.
$$

这里要同时检验所有大小不超过 $t$ 的两组子集，包含次数不同的块。通过三角换基，把重合点与单边分量合并，再用分离球心的多球交集估计其余贡献。每个固定层数都有严格的指数障碍。因为 $t\beta_t\to(\log 2)/2$，当 $t\log(t+1)=o(n)$ 时下限比 $2^{-n}$ 多一个超多项式因子，但随层数增长，这个因子的指数率可以趋零。

**附录命题 B.1** 说明同一份模型数据还可满足一族跨维双窗比较，同时归一化对数强度发生振荡。模型常数由模型自身定义。没有把这些常数等同于真实点列的最优算子范数，也未断言能用真实点过程实现这些截断矩。

两份标准库程序用精确算术复算 324,780 个锚点条目、91,893 个中心化矩阵条目、140,448 个带权二部子图和 124,469 个带权时钟顺序，并核查双窗估计中的标量不等式。有限复算用于排错，连续算子正性由正文证明。

## 复算与研究说明

在干净的 Python 3.12 虚拟环境中运行下列命令。重新排版需有 Tectonic，默认只检验发布文件和复算日志。

```sh
python -m pip install -r requirements.txt
python verify.py
python verify.py --skip-examples --pdf
```

janahesse580 设定目标、指导研究并授权公开。OpenAI Codex 深度参与数学推导、证明复核、文献检索、编程、复算和成稿。以上均为内部核验，尚未经过外部同行评议。文献对照仅涉及实际核查的来源，不作首创保证。一般欧氏等球最密堆积指数 $-\log_2(\Delta_n)/n$ 的极限问题仍未解决。

论文、源稿、文档和结果日志采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，原创程序采用 [Apache 2.0](LICENSE)。范围见 [NOTICE](NOTICE)。
