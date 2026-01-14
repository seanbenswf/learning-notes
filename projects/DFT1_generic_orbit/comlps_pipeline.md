# COMLPS Pipeline

**最后更新**: 2026-01-13

---

## 概述

从 `comlps.mod*.py` 生成的 `output.res` 出发，复现并固化当前的筛选流程。

## 流程步骤

1. 取 `output.res` 第 2/3 列签名做交集
2. 过滤出签名命中的行（保留原始三列表）
3. 用 `find_charm_bracelet` 去掉等价类重复
4. 以 `ell` 为参数对序列做 decimation 规范化，生成最终 `comlps.txt`

默认所有中间产物统一写入 `comlps_pipeline/out/`，用 `ell` 和 `compress` 后缀区分。

---

## 使用方法

### 基本用法

```bash
bash comlps_pipeline/run.sh --ell 115 --compress 23 --generator ell115/comlps.mod23.py
```

### 保留中间文件（调试用）

默认会删除中间文件，仅保留最终的 `comlps.*.txt`。如需保留中间文件用于调试：

```bash
bash comlps_pipeline/run.sh --ell 115 --compress 23 --generator ell115/comlps.mod23.py --keep-intermediate
```

### 安装到配置目录

将生成的 `comlps.*.txt` 覆盖安装到 `DFT1_generic_orbit/config/comlps.txt`：

```bash
bash comlps_pipeline/run.sh --ell 115 --compress 23 --generator ell115/comlps.mod23.py --install
```

---

## 输出说明

- **中间文件位置**: `comlps_pipeline/out/`
- **最终输出**: `comlps.{ell}.{compress}.txt`
- **安装位置**: `DFT1_generic_orbit/config/comlps.txt`（使用 `--install` 选项时）

---

## 相关文件

- 生成器脚本: `ell115/comlps.mod*.py`
- 等价类去重: `find_charm_bracelet`
- 配置目录: `DFT1_generic_orbit/config/`

---

## 与 DFT 主项目关联

已将 comlps_generator 作为 DFT 项目的 submodule 集成。

## 一致性说明

生成的 `comlps.txt` 与历史文件逐行可能不同，但在 charm-bracelet 等价类集合上应保持一致（代表元选择不同属正常现象）。
