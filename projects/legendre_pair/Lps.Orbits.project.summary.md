# Lps.Orbit.Search

目标：把 LPS 搜索的前两步（Step0/Step1）做成**配置驱动、可复用、可调试**的组件。

## 术语

- `ell`：全长 `N`
- `rows * cols = ell`：把 `ell` 视作一个矩形形状（常见情形 `gcd(rows, cols)=1`）
- `compress`：压缩块大小（Step1 取值域为 `{-compress, -compress+2, ..., compress}`)
- `comp_out = ell / compress`：压缩后序列长度（短 `comseq` 的长度）
- `classes`：短 `comseq` 的坐标等价类（同一类内坐标必须相等）

## 快速开始（ell=55 示例）

1) 一键运行（推荐）

```bash
python3 Lps.Orbit.Search/scripts/orbit-search run \
  --spec Lps.Orbit.Search/spec/ell55.json \
  --out-dir Lps.Orbit.Search/out/ell55 \
  --keep-intermediate
```

2) 分步运行（调试用）

Step0：结构分析（计算 `compress/comp_out/classes`）

```bash
python3 Lps.Orbit.Search/scripts/orbit-search analyze \
  --ell 55 --rows 5 --cols 11 \
  --subgroup 1,12,23,34 \
  --mode auto \
  --out Lps.Orbit.Search/out/analysis.ell55.json
```

Step1：枚举 + PSD 上界过滤 + pair check + charm 去重（输出单列可行 `comseq`）

```bash
python3 Lps.Orbit.Search/scripts/orbit-search step1 \
  --analysis Lps.Orbit.Search/out/analysis.ell55.json \
  --out-dir Lps.Orbit.Search/out/ell55 \
  --keep-intermediate
```

输出：

- `out/ell55/feasible_comseq.txt`：单列短序列（逗号分隔）
- `out/ell55/output.res`：中间结果（`seq sig2 sig3`）
- `out/ell55/filtered.res`：pair check 后的行

## 完备化（comseq 后处理）

当 Step2 在较浅层（`dedup_groups=K`）做等价类去重时，需要对 Step1 的 `comseq` 代表集合做“完备化扩张”，避免漏掉等价类。

规则：按 `analysis.json` 中的 `classes` 分组，固定前 `K` 组，对剩余组的取值做置换并筛选出仍与原序列处于同一 charm-bracelet 等价类的那些 `comseq`。

```bash
python3 Lps.Orbit.Search/scripts/orbit-search complete-comseq \
  --analysis Lps.Orbit.Search/out/ell55/analysis.json \
  --input Lps.Orbit.Search/out/ell55/feasible_comseq.txt \
  --out Lps.Orbit.Search/out/ell55/feasible_comseq.complete.txt
```

`K` 默认取 `analysis.json` 里的 `dedup_groups_default`（来自 `spec.step2.dedup_groups`），也可显式指定 `--k K`。

## Step2（解压缩 / orbit 枚举）- codegen 版（初版）

Step2 目前提供一个 C++ kernel 的生成器：把 `analysis.json` 转成一个可编译的 `step2_kernel.cpp`（包含 orbit/group 常量与逐频率 PSD early-exit 检查）。
去重层 `dedup_groups` 建议写在 `spec` 里（`spec.step2.dedup_groups`），会被写入 `analysis.json`，并作为生成的 kernel 默认值（仍可用 `--dedup-groups` 运行参数覆盖）。

```bash
python3 Lps.Orbit.Search/scripts/orbit-search step2-codegen \
  --analysis Lps.Orbit.Search/out/ell55/analysis.json \
  --out-dir Lps.Orbit.Search/out/ell55/step2_cpp

make -C Lps.Orbit.Search/out/ell55/step2_cpp

# 将 Step1 输出的 comseq 列表喂给 kernel，输出 full-length 序列（逗号分隔的 ±1）
./Lps.Orbit.Search/out/ell55/step2_cpp/build/step2_kernel < Lps.Orbit.Search/out/ell55/feasible_comseq.txt > Lps.Orbit.Search/out/ell55/step2_sequences.txt
```

## Step2 并行运行（按 comseq 分片）

对大规模输入，最简单的提速方式是按 `comseq` 拆分并行跑多个 kernel 进程（round-robin 分片，负载更均匀）。

```bash
python3 Lps.Orbit.Search/scripts/orbit-search step2-run \
  --kernel Lps.Orbit.Search/out/ell55/step2_cpp/build/step2_kernel \
  --input Lps.Orbit.Search/out/ell55/feasible_comseq.complete.txt \
  --out-dir Lps.Orbit.Search/out/ell55/step2_shards \
  --jobs 8
```

输出：
- `out/.../step2_shards/comseq.shard.00.txt` ...：输入分片
- `out/.../step2_shards/step2.shard.00.out` ...：对应输出（不自动合并；后续再做后处理）

## 关于“增量 DFT”

- DFT（复数值）由于线性，确实可以在 DFS 中增量维护：`Z' = Z + ΔZ`。
- 但 PSD（`|Z|^2`）不是简单的可加增量：`|Z+Δ|^2 = |Z|^2 + |Δ|^2 + 2·Re(Z·conj(Δ))`。
  因此提速的正确方向是：增量维护 `Z`（re/im），再随时计算 `re^2+im^2` 进行 early-exit，而不是试图对 `|Z|^2` 做常数增量。

## Step2 代码层提速（已做的稳定优化）

- DFT 内层循环不再用 `p=(k*j)%ELL`（乘法+取模），改成 `p+=k; if(p>=ELL) p-=ELL` 的递推相位索引。
- PSD 缓冲区复用：不在每个叶子节点分配/清零整段 `psd` 数组，而是在 `main` 里复用一个 `psd_buf`。
- `rp_half` 预计算：签名生成不再每次构造 `rp_half`，而是在 `main` 里预先生成并传入。
- Step2 兼容“0 点特例”：当某个 block 的 orbit 交大小 `t` 不一致且满足“恰好一个 orbit 的 t=1，其余为同一 t_common”时，自动拆成两组并在 `plus` 计算里处理（对应旧代码的 0 点特殊处理模式）。
- 签名生成的相位递推：`emit_sig_lines` 内部的 `(i*arg)%ELL` 改为递推相位索引，减少乘法+取模。
- I/O 解绑：`std::ios::sync_with_stdio(false); std::cin.tie(nullptr);`。

## Step2 后处理（未完成）

- 当前 `step2-run` 只负责分片并行跑 kernel，不做输出合并/去重/配对等后处理；这些会在后续补齐。

## Step2 还可做的提速点（待讨论/实现）

- 输出缓冲：把 `std::cout << seq[i]` 的逐字符输出改成构造 `std::string`/缓冲区一次性写出（尤其输出量大时很关键）。
- 序列字符串增量维护：DFS 时维护一个可变的“full-seq 字符串”，`apply_orbit/rollback` 只更新被翻的下标，叶子直接输出，减少格式化成本。

## 说明

- Step0 的 `classes` 只依赖 `subgroup mod comp_out`（坐标上的乘法作用轨道分解）。
- `mode=auto` 规则：若 `subgroup ≡ 1 (mod rows)` 则视为“同行不同列”选列压缩（`compress=rows`）；若 `subgroup ≡ 1 (mod cols)` 则视为“同列不同行”选行压缩（`compress=cols`）；否则选 Step1 枚举压力更小的一侧，并在 `analysis.json` 中记录 `selected_mode`。
- Step1 的过滤逻辑与 `comlps_generator/generators/generate_comlps.py` 保持一致（PSD 上界 + `sig2/sig3` 签名 + 交集过滤）。
- charm bracelet 去重只用于判重键，输出保留原始 `seq`（不输出代表元），以保留你需要的轨道对称信息。
