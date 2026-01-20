• 已新增并完成的内容都在新目录 lps_pipeline/ 下：

  - 建立新项目骨架与“文件契约”文档：lps_pipeline/FILE_CONTRACT.md:1
  - 完成第 1 步 decomp_pairs（按 PAIR_TARGET=2*m*(n-1)+2 分层生成 A/B decomposition，空层丢弃；中间层只落盘一次 .mid.txt）：lps_pipeline/scripts/decomp_pairs.py:1
  - 完成第 2 步通用 C++ 可执行 enumerate_row（按行枚举压缩序列；Phase A 选计数最多锚值并做 charm/bracelet 去重；Phase B 填充+FFTW PSD check；输出包含 rint 拼接的 PSD 签名；中间层支
    持 --middle-both 一次输出 sigA sigB）：lps_pipeline/cpp/enumerate_row.cpp:1
  - 增加构建文件：lps_pipeline/Makefile:1
  - 把所有产物统一收纳到 lps_pipeline/data/{decomp,out,logs}：见 lps_pipeline/README.md:1 与 lps_pipeline/FILE_CONTRACT.md:1
  - 增加一键跑全套脚本（生成全部非空 t 层并用 GNU parallel 跑完所有行；中间层自动单跑）：lps_pipeline/scripts/run_all_t.py:1
  - 实测跑通：
      - ell=55,m=5 全 t 层
      - ell=55,m=11 全 t 层（index：lps_pipeline/data/decomp/ell55.m11.pair90.index，输出示例：lps_pipeline/data/out/ell55.m11/t45/MID/row1.txt:1)