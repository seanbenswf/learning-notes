# ⚡ 快速参考表

常用命令和技巧的快速索引。

## Shell 相关

### git 常用命令
```bash
# 查看提交历史（简洁格式）
git log --oneline -10

# 查看修改
git diff HEAD                # 工作区 vs 暂存区
git diff --cached            # 暂存区 vs 最后一次提交
git diff HEAD~1 HEAD         # 比较上两次提交

# 撤销操作
git reset HEAD~1             # 撤销最后一次提交（保留修改）
git checkout -- <file>       # 丢弃工作区修改
git revert HEAD              # 创建新提交来撤销（安全）
git stash                    # 临时保存修改

# 分支管理
git branch -a                # 列出所有分支
git checkout -b <new-branch> # 新建分支
git merge <branch>           # 合并分支

# 查找
git log -S "关键词"          # 在提交中搜索关键词
git blame <file>             # 查看每行的提交历史
git log --all --grep="pattern"  # 搜索提交信息
```

### zsh/bash 快速技巧
```bash
# 历史命令搜索
# Ctrl+R 搜索历史
# 输入命令前缀 + 上箭头快速搜索

# 快速目录跳转
cd -                         # 回到上一个目录
pushd <dir>                  # 保存当前目录并进入新目录
popd                         # 返回上一个保存的目录
dirs                         # 查看目录栈

# 文本处理管道
cat file | grep "pattern" | awk '{print $1}' | sort | uniq -c
grep "pattern" file | cut -d: -f1 | sort | uniq

# 文件分割 #split #file-ops
cat * | split -l 100 -d -a 3 - split/prefix_
# -l 100: 每个文件100行
# -d: 使用数字后缀 (00, 01, 02...)
# -a 3: 后缀长度为3位
# -: 从标准输入读取
# split/prefix_: 输出目录和文件前缀

# Heredoc (多行文本输入) #heredoc #cat-eof
# 基本语法：cat << 'EOF' ... EOF
# 用于创建多行文本、配置文件、脚本等

# 写入文件（最常用）
cat > output.txt << 'EOF'
第一行内容
第二行内容
变量 $VAR 不会被展开（因为用了引号）
EOF

# 追加到文件
cat >> output.txt << 'EOF'
追加的内容
EOF

# 不使用引号（变量会被展开）
NAME="Alice"
cat > greeting.txt << EOF
Hello, $NAME!
当前目录: $(pwd)
EOF

# 传递给命令
ssh user@host << 'EOF'
cd /path/to/dir
./script.sh
EOF

# 常见错误和注意事项
# ❌ 错误：EOF 前有空格或制表符
cat > file.txt << 'EOF'
  content
  EOF    # 这个 EOF 不会被识别（前面有空格）

# ✅ 正确：EOF 必须顶格写
cat > file.txt << 'EOF'
  content
EOF

# 使用 <<- 可以忽略前导制表符（tab）
cat > file.txt <<- 'EOF'
	content with tabs
	EOF    # 这样可以，因为用了 <<-

# 批量操作
for f in *.txt; do echo "Processing $f"; done
find . -name "*.log" -type f -exec rm {} \;

# 并行处理 #parallel #performance
# 安装: brew install parallel (macOS)
parallel echo ::: A B C                          # 并行执行简单命令
parallel gzip ::: *.txt                          # 并行压缩多个文件
parallel -j 4 ./process.sh ::: *.dat             # 限制并行数为4
ls *.jpg | parallel convert {} {.}.png          # {}: 完整文件名, {.}: 去扩展名
parallel --jobs 50% command ::: file1 file2      # 使用50%的CPU核心
cat urls.txt | parallel -j 8 wget {}             # 并行下载
parallel -a input.txt ./script.sh                # 从文件读取参数
parallel echo {1} {2} ::: A B ::: 1 2            # 笛卡尔积 (A 1, A 2, B 1, B 2)

# 文本处理 - sed #sed #text-processing
# 行内替换（不修改原文件）
sed 's/old/new/g' file.txt
# 原地批量替换（-i 选项，macOS 需加空字符串）
sed -i '' 's/foo/bar/g' *.txt
# 删除包含关键字的行
grep -v 'pattern' file.txt | sed '/pattern/d'
# 删除第2-4行
sed '2,4d' file.txt
# 在第3行后插入内容
sed '3a\\
new line' file.txt
# 只打印匹配行（等价于grep）
sed -n '/pattern/p' file.txt
# 多重替换（分号分隔）
sed 's/foo/bar/g; s/abc/xyz/g' file.txt
# 提取第1-5行
sed -n '1,5p' file.txt
# 批量处理所有txt文件
find . -name "*.txt" -exec sed -i '' 's/old/new/g' {} +

# 查找占用端口的进程
lsof -i :8080                # macOS/Linux
```

### macOS 特定命令
```bash
# 系统信息
sysctl -n hw.ncpu            # CPU 核数
sysctl -n hw.memsize         # 内存大小（字节）
system_profiler SPHardwareDataType  # 详细硬件信息

# 进程和性能
ps aux | grep <process>      # 查找进程
top -l 1                     # 单次输出（不进入交互）
lsof -i :8080                # 查看占用端口的进程

# 文件管理
du -sh *                     # 显示目录大小
tree -L 2                    # 树形显示目录（需要 brew install tree）
```

## C++ 编程技巧

### 快速输入输出
```cpp
ios::sync_with_stdio(false);
cin.tie(nullptr);
```

### 容器初始化
```cpp
vector<int> v(10, 0);                           // 10 个 0
vector<vector<int>> grid(m, vector<int>(n, 0)); // 二维向量
unordered_map<string, int> mp;                  // 哈希表
unordered_set<int> s;                           // 哈希集合
```

### STL 常用算法
```cpp
sort(v.begin(), v.end());               // 排序
binary_search(v.begin(), v.end(), x);   // 二分查找
unique(v.begin(), v.end());             // 去重（需先排序）
auto it = find(v.begin(), v.end(), x);  // 查找元素
```

### 性能优化
```cpp
// 预留空间
vector<int> v;
v.reserve(1000000);

// 使用引用避免拷贝
for (const auto& elem : container) { }

// 快速 IO
cout << flush;  // 避免频繁 flush
```

### 自定义哈希函数
```cpp
struct VecHash {
    size_t operator()(const vector<int>& v) const noexcept {
        size_t h = 0;
        for (int x : v) {
            h ^= hash<int>{}(x) + 0x9e3779b9 + (h << 6) + (h >> 2);
        }
        return h;
    }
};

unordered_set<vector<int>, VecHash> s;
```

## Python 编程技巧

### 列表和字典推导式
```python
squares = [x**2 for x in range(10)]
evens = [x for x in range(10) if x % 2 == 0]
d = {k: v for k, v in pairs}
```

### 拆包和多重赋值
```python
a, b = b, a              # 交换
*head, tail = lst        # 拆包
a, *b, c = [1, 2, 3, 4] # 混合拆包
```

### 文件操作
```python
with open('file.txt') as f:
    for line in f:
        process(line)  # 自动关闭
```

### NumPy 常用操作
```python
arr[arr > 5] = 0                    # 条件赋值
np.dot(a, b)                       # 矩阵乘法
np.where(cond, x, y)               # 条件选择
np.abs(np.fft.fft(seq)) ** 2       # FFT 计算 PSD
```

## 调试技巧

### C++ 调试
```bash
# 编译时启用调试
g++ -g -O0 prog.cpp -o prog

# 使用 gdb
gdb ./prog
(gdb) break main           # 设置断点
(gdb) run                  # 运行
(gdb) step                 # 单步执行
(gdb) print var            # 打印变量
(gdb) backtrace            # 查看调用栈
(gdb) info locals          # 打印局部变量
```

### Python 调试
```python
# 设置断点（Python 3.7+）
breakpoint()

# 或使用 pdb
import pdb
pdb.set_trace()

# 性能分析
import cProfile
cProfile.run('function()')

# 内存分析
import tracemalloc
tracemalloc.start()
# ... code ...
current, peak = tracemalloc.get_traced_memory()
print(f"{current / 1024 / 1024:.1f} MB")
```

## 性能分析

### 测量执行时间
```bash
time command
time ./program

# 详细时间分析（需要 brew install gnu-time）
gtime -v ./program
```

### 内存监控
```bash
# 查看进程内存占用
ps aux | grep <process>
top -l 1 -p <PID>

# 实时内存监控
watch -n 1 'ps aux | grep <process>'
```

## 文件处理

### 查看大文件
```bash
head -n 100 large_file.txt        # 前 100 行
tail -n 100 large_file.txt        # 后 100 行
wc -l large_file.txt              # 统计行数
tail -f log.txt                   # 实时查看日志
```

### grep 快速用法 #grep #search
```bash
# 基础搜索
grep "pattern" file.txt              # 在文件中搜索
grep -i "pattern" file.txt           # 忽略大小写
grep -v "pattern" file.txt           # 反向匹配（排除包含pattern的行）
grep -w "word" file.txt              # 精确匹配单词
grep -n "pattern" file.txt           # 显示行号
grep -c "pattern" file.txt           # 只显示匹配行数

# 递归搜索
grep -r "pattern" .                  # 递归搜索当前目录
grep -r "pattern" . --include="*.cpp"  # 只搜索 .cpp 文件
grep -r "pattern" . --exclude="*.log"  # 排除 .log 文件
grep -r "pattern" . --exclude-dir=build # 排除目录
grep -rn "pattern" src/              # 递归+行号

# 上下文显示
grep -A 3 "pattern" file.txt         # 显示匹配行及后3行
grep -B 3 "pattern" file.txt         # 显示匹配行及前3行
grep -C 3 "pattern" file.txt         # 显示匹配行及前后各3行

# 正则表达式
grep -E "pattern1|pattern2" file.txt # 扩展正则（或关系）
grep -E "^pattern" file.txt          # 行首匹配
grep -E "pattern$" file.txt          # 行尾匹配
grep -E "[0-9]+" file.txt            # 匹配数字
grep -P "\\d+" file.txt               # Perl正则（更强大）

# 多文件搜索
grep "pattern" file1 file2 file3    # 搜索多个文件
grep "pattern" *.txt                # 通配符搜索
cat files.txt | xargs grep "pattern" # 从文件列表搜索

# 性能优化
grep -F "literal_string" file.txt   # 固定字符串搜索（更快）
grep --color=auto "pattern" file.txt # 高亮显示匹配

# 实用组合
grep -r "TODO\|FIXME" . --include="*.cpp" --color # 查找所有TODO
grep -rn "#include" . --include="*.h" | wc -l     # 统计include数量
grep -r "error" log/ | cut -d: -f1 | sort | uniq  # 找出有错误的文件

# 替代工具（更快）
rg "pattern"                         # ripgrep - 推荐！
ag "pattern"                         # the_silver_searcher
ack "pattern"                        # ack（Perl实现）
```

### 快速搜索
```bash
find . -name "*.txt" -type f           # 查找文件
find . -name "*.log" -mtime +7         # 查找 7 天前的日志
find . -type f -size +100M             # 查找大于100MB的文件
```

## 常见问题速查

| 问题 | 解决方案 |
|------|--------|
| 忘记提交前的改动 | `git diff HEAD` 查看；`git stash` 暂存 |
| 提交了不该提交的文件 | `git reset HEAD~1` + 修改 + 重新提交 |
| 修改被远程覆盖 | `git pull --rebase` |
| 端口被占用 | `lsof -i :8080` 找 PID；`kill -9 <PID>` |
| 内存溢出/段错误 | 用 valgrind 或 gdb 调试 |
| 编译错误 "文件未找到" | 检查 include 路径；确认文件存在 |
| 链接错误 "undefined reference" | 检查库是否被链接；检查符号定义 |

## AI 开发工具

### Claude Code + MCP 配置
```bash
# 查看MCP服务器状态
claude mcp list

# 添加/移除MCP服务器
claude mcp add <name> <command> [args...]
claude mcp remove <name>
```

### 已配置的AI工具

**Codex** - OpenAI代码生成模型
- 工具: `mcp__codex__codex`
- 用途: 代码生成、代码审查

**Gemini** - Google大语言模型
- 工具: `mcp__gemini__gemini_query`
- 模型: `gemini-2.5-flash` (默认), `gemini-3-flash-preview`, `gemini-2.5-flash-lite`
- 用途: 通用问答、代码解释、文档生成

详细配置见: [ai_tools/](./ai_tools/)

## 快速链接

- [C++ Reference](https://en.cppreference.com/)
- [Python Docs](https://docs.python.org/3/)
- [Git Documentation](https://git-scm.com/doc)
- [macOS man pages](https://developer.apple.com/library/archive/documentation/OpenSource/Conceptual/ShellScripting/Introduction/Introduction.html)
- [AI Tools](./ai_tools/) - AI工具配置与使用

---

**更新频率**: 每周更新一次
**最后更新**: 2026-01-12
