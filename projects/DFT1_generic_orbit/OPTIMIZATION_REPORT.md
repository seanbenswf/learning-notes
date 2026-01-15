## DFT1 / DFTN 优化与替换改动报告

日期：2026-01-12

本报告总结本次为提升性能与替换 Python 步骤所做的代码/脚本改动与验证结论。

### 1) Pipeline：DFTN 步骤由 Python 切换为 C++ 可执行文件

文件：`DFTN_new.sh`

改动：
- 新增 `SRC_DIR="$SCRIPT_DIR/src"`，并在脚本开始阶段检查 `src/DFTN_seq` 是否存在且可执行。
- 若不存在则自动执行 `(cd "$SRC_DIR" && make DFTN_seq)` 编译生成。
- 并行分块处理时，将原先的
  - `python3 tools/DFTN_seq.py ...`
  替换为
  - `src/DFTN_seq ...`
- 参数保持一致：`--comlps-file/--data-dir/--input-file/--output-file/--psd-cutoff/--psd-transform`。

验证结论（在 `path1_11` 示例上）：
- Python 与 C++ 版本输出条数一致；若对每个类的索引列表内部排序后比较，结果集合完全一致。
- 由于 C++ 遍历顺序不同，输出文件的行顺序/索引排列顺序不保证与 Python 逐行一致（但集合一致）。

### 2) DFT1：FFTW 计划与缓冲复用（稳定提速）

文件：`src/DFT1.cpp`

改动：
- 新增按长度 `n` 缓存的 FFTW 资源 `FFTWCache`，复用 `fftw_complex in/out` 和 `fftw_plan`。
- 将 PSD 计算改为 `compute_psd_inplace()`：
  - 直接写入 `out_psd`，并在同一遍循环返回 `max_psd`，避免额外 `max_element` 扫描。
- 结果不变，仅减少高频路径中的 malloc/plan/destroy/free 与多次扫描。

### 3) DFT1：减少叶子节点与递归中的临时对象与分支

文件：`src/DFT1.cpp`

改动：
- 预计算 `comseq` 的访问模式 `ComseqIndexPattern`：
  - 将 comseq 映射为位置序列 `(cls_idx, offset)`，避免叶子节点反复 `if/else` 分类与计数器更新。
- 复用 `dft1_values_buf` 与 `psd_buf`：
  - 避免每个组合都重新分配 `vector<complex<double>>` / `vector<double>`。
- 复用 `current_perms`：
  - 避免每读一行都重新构造 `vector<vector<int>>(6)`。

### 4) DFT1：DFT 映射结构由字符串查表改为按类下标直访（稳定提速）

文件：`src/DFT1.cpp`

改动：
- `dft_map` 由 `map<string, vector<complex<double>>>` 改为 `array<vector<complex<double>>, 6>`。
- 叶子节点直接访问 `dft_map[cls_idx][idx]`，去掉字符串 key + 红黑树查找开销。

### 5) DFT1：输入行索引解析加速（稳定提速）

文件：`src/DFT1.cpp`

改动：
- `read_indices()` 从 `find/substr/stringstream/stoi` 改为指针扫描解析：
  - 降低临时字符串与 iostream 解析开销。

### 6) DFT1：unique permutations 改为流式生成（降低内存与常数开销）

文件：`src/DFT1.cpp`

改动：
- 移除“先生成全量 unique permutations 再做 6 层笛卡尔积”的实现。
- 改为为每个类构建多重集数据 `PermData`（unique values + counts），在递归中流式 DFS 生成排列：
  - 不再构建 `all_perms` 的巨大 `vector<vector<vector<int>>>`。
  - 显著减少内存峰值与分配次数；理论枚举空间不变，但常数显著下降，性能更稳定。

### 备注

- 以上优化均为“结果不变”的实现层面提速（不涉及改算法为直接 DFT 等分支策略）。
- 若未来长度扩大到 23 或更大，当前 FFTW 复用策略通常更有利；如需进一步优化，可再考虑输出拼接优化（避免 `stringstream`）等。

