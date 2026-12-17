### COMP3438 Quiz 1

#### Q1 中断

Which of the following activities (in common sense) in Unix does not involve interrupt?

- **A.** A call of `printf("hello world.\n");` in a C program.
- **B.** A call of `fsync(fd);` in a C program to flush the data cache of an opened file (represented by the file descriptor fd).
- **C.** Process scheduling.
- **D.** A call of `strlen(s);` in a C program to count the number of bytes of a null terminated string pointed to by s.

**正确答案：D**

**解析**：判断标准是「这个操作要完成，是否必须由中断机制介入」。

- **A `printf`**：写终端要走 `write()` 系统调用（陷入内核，本质是 `int 0x80` / `syscall` 这类软中断），终端驱动把字符送出去后进程休眠等 I/O 完成，靠 I/O 完成中断唤醒。涉及中断。
- **B `fsync`**：要把脏页刷到磁盘，提交块设备 I/O 请求后必须等磁盘控制器回中断才能确认落盘。涉及中断。
- **C 进程调度**：抢占式调度的驱动力就是**时钟中断**——时间片一到，硬件发 timer interrupt，CPU 才被迫进内核调 `schedule()`。没有中断就没有抢占式调度。涉及中断。
- **D `strlen`**：纯用户态逐字节比较，直到遇到 `'\0'` 为止。不发起系统调用、不做 I/O、不等待任何事件，CPU 一口气算完。**不涉及中断。**

一个容易钻牛角尖的地方：`strlen` 执行期间当然也可能被时钟中断打断，但那是"被中断打断"，不是"这个功能依赖中断实现"。题目问的是后者——常识层面「这个操作要不要靠中断才能完成」。

#### Q2 fork / execvp / PATH

`program2.c` 的意图是创建子进程执行 `ls -l`，`ls` 的可执行文件位于 `/usr/bin`。哪条评论正确？

```c
 1 #include <stdio.h>
 2 #include <sys/types.h>
 3 #include <unistd.h>
 4 #include <sys/wait.h>
 5 #include <errno.h>
 6 #include <stdlib.h>
 7
 8 void main() {
 9     int status;
10     pid_t childpid;
11     char * args[3];
12     args[0] = "ls";
13     args[1] = "-l";
14     args[2] = NULL;
15
16     if ((childpid = fork()) == -1) {
17         perror("Fork failure");
18         exit(EXIT_FAILURE);
19     } else if (childpid == 0) {
20         execvp("ls", args);
21         printf("Success!\n");
22     } else {
23         if (wait(&status) != childpid) {
24             perror("Wait failure");
25             exit(EXIT_FAILURE);
26         }
27     }
28     exit(EXIT_SUCCESS);
29 }
```

- **A.** To save memory space, we can make the following changes: change Line 11 to `char * args[2];` and delete Line 14.
- **B.** Assume the current working directory is `/home/comp3438`, if the shell environment variable `PATH=.:/usr`, and we input the following shell command (suppose `program2.c` is successfully compiled/linked to generate the executable file `program2` in the current working directory): `./program2` — then the aforementioned intention of `program2.c` (to create a child process to execute `ls -l`) cannot be achieved.
- **C.** After the child process terminates successfully, Line 21 will be executed.
- **D.** Line 20 will create a new process.

**正确答案：B**

**解析**：`execvp` 结尾的 `p` = PATH。它不会去猜 `ls` 装在哪，而是把 `PATH` 按 `:` 切开，逐项拼成 `<目录>/ls` 依次尝试。

`PATH=.:/usr` 只有两项：`.`（即当前目录 `/home/comp3438`）和 `/usr`。

- 试 `./ls` → `/home/comp3438/ls`，不存在
- 试 `/usr/ls`，不存在 —— `ls` 的真身是 `/usr/bin/ls`，而 **`/usr/bin` 根本不在 PATH 里**

两次都落空，`execvp` 返回 -1（`errno = ENOENT`），进程映像没被替换，子进程继续往下走。所以"创建子进程执行 `ls -l`"的意图确实没实现，**B 正确**。

题面特意补一句"`ls` 位于 `/usr/bin`"就是设陷阱：路径确实存在，但 PATH 里写的是 `/usr` 不是 `/usr/bin`，差一级目录就全盘皆输。

其余三项：

- **A 错**：exec 家族靠 **argv 数组末尾的 NULL** 判断参数到哪结束。删掉 `args[2] = NULL` 后数组没有终止符，`execvp` 会一路往栈上读垃圾指针，行为未定义，通常直接段错误。省 8 字节换崩溃，不叫省内存。
- **C 错**：方向反了。exec **成功**的标志就是"函数不返回"——进程映像整个被换掉，第 21 行那条 `printf` 在新进程里根本不存在。第 21 行只在 exec **失败**时才执行。
- **D 错**：创建新进程的是第 16 行的 `fork()`；`execvp` 只替换当前进程的正文/数据/栈，**PID 不变**，进程数不变。

顺带一个隐藏 bug（可作加分点）：exec 失败后子进程没 `exit`，会落到第 28 行 `exit(EXIT_SUCCESS)`，父进程 `wait()` 拿到成功状态，外面看一切正常，实际 `ls` 一次都没跑，还多打印了一句骗人的 `Success!`。规范写法是在 `execvp` 后紧跟 `perror` + `exit(EXIT_FAILURE)`。

#### Q3 硬链接 / 软链接 / mv（填空）

当前目录 `/home/tmp/`：

```bash
/home/tmp$ echo "hello!" > log1.txt
/home/tmp$ ln log1.txt log2.txt
/home/tmp$ ln -s log1.txt log3.txt
/home/tmp$ mv log1.txt ..
/home/tmp$ echo "goodbye!" > ../log1.txt
```

- **A.** The file is not found.
- **B.** The shell outputs `hello!`.
- **C.** The shell outputs `goodbye!`.
- **D.** The shell outputs `hello!goodbye!`.

| 空 | 命令 | 正确答案 |
|---|---|---|
| (1) | `/home/tmp$ cat log1.txt` | **A** |
| (2) | `/home/tmp$ cat log2.txt` | **C** |
| (3) | `/home/tmp$ cat log3.txt` | **A** |
| (4) | `/home/tmp$ cat ../log1.txt` | **C** |

**解析**：这题只要盯住 **inode**，别看文件名。

1. `echo "hello!" > log1.txt`：新建 inode **I1**，内容 `hello!`，目录项 `log1.txt → I1`。
2. `ln log1.txt log2.txt`：硬链接——新建目录项 `log2.txt` 也指向 **I1**，I1 的链接计数变 2。
3. `ln -s log1.txt log3.txt`：软链接——新建 inode **I3**（类型 symlink），**内容是字符串 `log1.txt`**，`log3.txt → I3`。I3 不增加 I1 的计数。
4. `mv log1.txt ..`：同一文件系统内的 mv 就是 rename，**只改目录项**。`/home/tmp/log1.txt` 变成 `/home/log1.txt`，**I1 本身没动，内容还是 `hello!`**，计数仍是 2。此刻 `log2.txt` 和 `../log1.txt` 是同一个 inode 的两个名字。
5. `echo "goodbye!" > ../log1.txt`：`>` 是 `O_TRUNC` 打开再写——**截断 I1 并写入 `goodbye!`**。因为 `log2.txt` 指向同一个 I1，它也跟着变成 `goodbye!`。

于是四个空：

| 空 | 命令 | 结果 |
|---|---|---|
| (1) | `cat log1.txt` | `/home/tmp/` 下已经没有这个名字（被 mv 走了）→ **A** |
| (2) | `cat log2.txt` | → I1，内容已被覆盖 → **C** |
| (3) | `cat log3.txt` | 软链接内容是相对路径 `log1.txt`，**相对软链接所在目录** `/home/tmp/` 解析 → `/home/tmp/log1.txt` 不存在 → **A** |
| (4) | `cat ../log1.txt` | → I1 → **C** |

三个要点：① 硬链接是同一 inode 的另一个名字，软链接是存路径字符串的**新** inode；② 同文件系统的 mv 不动 inode 数据，所以硬链接"跟着走"；③ `>` 是截断写不是新建文件，inode 还被别人引用时所有人都看到新内容。第 (3) 空最容易错——软链接里的相对路径是相对**链接所在目录**，不是当前工作目录。

#### Q4 producer / consumer

先 `./myproducer log.txt &`，再 `./myconsumer log.txt`。哪条评论正确？

```c
/* myproducer.c */
 1 #include <stdio.h>
 2 #include <unistd.h>
 3 #define MAX_I 100
 4 #define NUM_COL 10
 5
 6 void main(int argc, char* argv[]) {
 7     int i = 0;
 8     while (1) {
 9         FILE* fp = fopen(argv[1], "a");
10         for (int j = 0; j < NUM_COL; j++)
11             fprintf(fp, "%d ", i*NUM_COL+j);
12         fprintf(fp, "\n");
13         i++;
14         if (i >= MAX_I) i = 0;
15         fflush(fp);
16         fclose(fp);
17         sleep(1);
18     }
19 }
```

```c
/* myconsumer.c */
 1 #include <sys/types.h>
 2 #include <sys/stat.h>
 3 #include <fcntl.h>
 4 #include <unistd.h>
 5 #include <stdio.h>
 6
 7 void main(int argc, char * argv[]) {
 8     int fd;
 9     fd = open(argv[1], O_RDONLY);
10     char buf[1024];
11     int num;
12     while (1) {
13         num = read(fd, buf, sizeof(buf)-1);
14         if (num < 0) {
15             sleep(1);
16             continue;
17         }
18         buf[num] = 0;
19         printf("%s", buf);
20         fsync(STDOUT_FILENO);
21         sleep(1);
22     }
23     close(fd);
24 }
```

- **A.** Suppose all are normal, the shell may print the following, then stop printing, and then recover the input prompt. `0 1 2 3 4 5 6 7 8 9`
- **B.** Replacing `num` with `1023` in line 18 of `myconsumer.c` will not create a shell crashing bug.
- **C.** Replacing `sizeof(buf)-1` with `1022` in line 13 of `myconsumer.c` will create a shell crashing bug.
- **D.** The second command will not be accepted by the shell, because after the first command, the shell text input is occupied by `myproducer`, which runs an infinite loop.

**正确答案：B**

**解析**：这题的核心是 `read` 的返回值和 `buf` 的边界，不是并发。

先看关键三行：

```c
char buf[1024];                        // 合法下标 0..1023
num = read(fd, buf, sizeof(buf)-1);    // 最多读 1023 字节 → num ≤ 1023
buf[num] = 0;                          // 补 '\0'
```

- **B 正确**：把第 18 行的 `num` 换成 `1023`，就是 `buf[1023] = 0`。`buf` 有 1024 个元素，下标 1023 合法，**不越界，不会崩**。
- **C 错**：把 `sizeof(buf)-1` 换成 `1022`，`read` 最多读 1022 字节，`num ≤ 1022`，`buf[num]` 只会更安全。说它"会崩"正好反了。
- **A 错**：`myproducer` 用 `&` 后台跑，`myconsumer` 是前台**死循环**。`read` 读到文件末尾返回 **0**（不是 <0），`if (num < 0)` 不成立，`buf[0]=0` 后 `printf("%s")` 打印空串，再 `sleep(1)` 继续轮询——既不会"只打印一次就停"，也不会"恢复输入提示符"，因为 consumer 永不退出，shell 拿不回前台。
- **D 错**：`&` 正是把 producer 丢到后台，shell 立刻返回提示符。占住前台的其实是 **consumer**；而且"占住"的是前台进程组，不是"shell 文本输入"。

一个附带观察：`fsync(STDOUT_FILENO)` 对终端没意义（终端不是可 fsync 的文件），想让 `printf` 立刻出现应该用 `fflush(stdout)`，这行基本是摆设。

#### Q5 find + grep

哪条命令打印当前目录（含递归）下所有 C 程序中包含 `printf` 的行？

- **A.** ``find . -name '*.c' `grep 'printf'` ``
- **B.** `find . -name '*.c' < grep 'printf'`
- **C.** ``grep 'printf' `find . -name '*.c'` ``
- **D.** `grep 'printf' | find . -name '*.c'`
- **E.** `find . -name '*.c' > grep 'printf'`
- **F.** `grep 'printf' > find . -name '*.c'`
- **G.** `grep 'printf' < find . -name '*.c'`
- **H.** `find . -name '*.c' | grep 'printf'`

**正确答案：C**

**解析**：需求拆成两步——**先拿到所有 `.c` 的文件名，再让 grep 在这些文件里搜内容**。关键在"文件名要以**参数**形式交给 grep"，而不是以**数据**形式喂给 grep。

- **C 正确**：反引号 `` `...` `` 是**命令替换**。shell 先执行 `find . -name '*.c'` 得到文件名列表，把结果**替换到命令行上**，实际执行的是 `grep 'printf' a.c b.c c.c ...`。grep 拿到一串文件参数，逐个搜内容。✓
- **H 最像对，但错**：`find ... | grep 'printf'` 是**管道**，把 find 的输出（**文件名文本**）送进 grep 的 stdin。grep 没有文件参数，就只搜 stdin 的内容，结果变成"找出**文件名里含 printf** 的文件"，而不是"找出文件内容里含 printf 的行"。
- **A 错**：``find ... `grep 'printf'` `` 方向反了，grep 先执行且没有输入，会读终端卡住；它的结果被当成参数附给 find。
- **B / G 错**：`<` 是输入重定向，后面只能跟**一个文件名**。`< grep 'printf'` 里 `grep` 被当成文件名，`'printf'` 成了多余参数，语法就不成立。
- **D 错**：`grep ... | find ...`，find 不从 stdin 读数据，管道白接。
- **E / F 错**：`>` 是**输出**重定向，会把结果写进一个名叫 `grep` 的文件，后面的 `'printf'` 成了多余参数。

一句话记：**管道传数据，命令替换传参数**。要搜"文件内容"，得让文件名变成 grep 的参数，所以用反引号，不能用 `|`。

#### Q6 编译错误定位

哪一行会引起编译错误？

```c
 1 #include <stdio.h>
 2
 3 void main(int argc,  char * const * argv) {
 4     argv = NULL;
 5     argv[0] = NULL;
 6     argv[0][0] = 'c';
 7 }
```

- **A.** Line 3
- **B.** Line 4
- **C.** Line 5
- **D.** Line 7
- **E.** Line 1
- **F.** Line 2
- **G.** Line 6

**正确答案：C**

**解析**：读懂 `char * const * argv` 里那个 `const` 到底加在谁身上。

从里往外读：`argv` 是"指向 `char * const` 的指针"。

- `const` 在 `*` 的**右边** → 修饰的是**指针本身**（`char * const`：指针不可改，它指向的 char 可改）。
- 最外层那个 `*`（argv 自己）**没有** const → `argv` 这个变量可以重新赋值。

逐行看：

| 行 | 语句 | 是否合法 | 原因 |
|---|---|---|---|
| 3 | `void main(int argc, char * const * argv)` | 合法 | 类型声明本身没问题 |
| 4 | `argv = NULL;` | 合法 | `argv` 本身不是 const |
| 5 | `argv[0] = NULL;` | **编译错误** | `argv[0]` 的类型是 `char * const`，**const 指针不能赋值** |
| 6 | `argv[0][0] = 'c';` | 合法 | `argv[0][0]` 是普通 `char`，可写 |

所以答案是第 5 行（选项 C）。

两个提醒：① 很多人误以为 `argv` 是 const，其实被锁住的是 `argv[0]` 这一层，`argv` 本身自由；② 第 4 行把 `argv` 置 NULL 后，第 5 行就算能编过也是空指针解引用，但题目问的是**编译**错误，卡住编译的是第 5 行的 const 违反。

#### Q7 实时操作系统

哪个应用迫使操作系统从分时 OS 演进为实时 OS？

- **A.** Serial port communications.
- **B.** Power point presentation in a conference.
- **C.** Training of neural networks with training set data.
- **D.** SSH to remote computers.
- **E.** Piloting airplanes.
- **F.** Word processing.
- **G.** Browsing Internet.

**正确答案：E**

**解析**：分时 OS 和实时 OS 的目标不同——分时追求**公平**和**吞吐**，多个人轮流用 CPU，响应慢几百毫秒无所谓；实时 OS 追求**可预测的截止时间（deadline）**，必须在确定的上界内响应，而且这个上界要能被证明。

判断标准就一条：这个应用是否"错过截止时间 = 灾难"。

- **E 驾驶飞机正确**：电传飞控的控制面每秒要更新几十上百次，从传感器采样到舵面动作的延迟一旦超过阈值就是机毁人亡。这要求 worst-case 响应时间有界，而分时 OS 的调度延迟本身不可预测，做不到 → 直接催生了实时 OS。
- A 串口通信：有缓冲，延迟容忍度高，分时 OS 完全够用。
- B PPT / F 文字处理 / G 浏览网页：人对延迟不敏感。
- C 训练神经网络：**吞吐**导向，跑几小时都行，属于批处理场景，跟实时正相反。
- D SSH：交互式，几百毫秒延迟无感。

一句话：**实时 ≠ 快，实时 = 可预测**。看到"必须在 X 毫秒内完成"这种硬约束，才往实时 OS 上想。

### COMP3438 Quiz 2

**题型**：字符设备驱动代码填空（hello world 模块）· **对应图片**：`images/2.1.jpg` · **填空位置**：第 47、49、50、51、84、85 行，答案已直接填入代码。

#### 完整代码

```c
 1 #include <linux/init.h>
 2 #include <linux/types.h>
 3 #include <linux/fs.h>
 4 #include <linux/kdev_t.h>
 5 #include <linux/cdev.h>
 6 #include <linux/module.h>
 7 #include <linux/string.h>
 8 #include <asm/uaccess.h>
 9
10 #define S_N 1 //the start minor number
11 #define N_D 1 //number of devices
12 #define DEVICE_NAME "comp3438_hello_world"
13
14 static dev_t devno;
15 static int major = -1;
16 static struct cdev dev_hello_world;
17
18 static char msg[] = "Hello World!!";
19
20 static int apple(struct inode *inode, struct file * fp){
21     printk("Device " DEVICE_NAME " open.\n");
22     return 0;
23 }
24
25 static ssize_t orange(struct file *fp, char *buf, size_t count, loff_t *position){
26     int num;
27     int ret;
28
29     if (count < strlen(msg))
30         num = count;
31     }else{
32         num = strlen(msg);
33     }
34
35     ret = copy_to_user(buf, msg, num);
36     if (ret){
37         printk("Fail to copy data from the kernel space to the user space.\n");
38     }
39     return num;
40 }
41
42 static int banana(struct inode *inode, struct file *fp){
43     printk("Device " DEVICE_NAME " release.\n");
44     return 0;
45 }
46
47 static struct file_operations peach = {
48     owner: THIS_MODULE,
49     open: apple,
50     read: orange,
51     release: banana,
52 };
53 }
54 static int __init pineapple(void){
55     int ret;
56
57     /*register a major number*/
58     ret = alloc_chrdev_region(&devno, S_N, N_D, DEVICE_NAME);
59     if (ret < 0){
60         printk("Device " DEVICE_NAME " cannot get major number.\n");
61         return ret;
62     }
63
64     major = MAJOR(devno);
65     printk("Device " DEVICE_NAME " initialized (major number -- %d).\n", major);
66
67     /*register a char device*/
68     cdev_init(&dev_hello_world, &peach);
69     dev_hello_world.owner = THIS_MODULE;
70     dev_hello_world.ops = &peach;
71     ret = cdev_add(&dev_hello_world, devno, N_D);
72     if (ret){
73         printk("Device " DEVICE_NAME " register fail.\n");
74         return ret;
75     }
76     return 0;
77 }
78
79 static void __exit cherry(void){
80     cdev_del(&dev_hello_world);
81     unregister_chrdev_region(devno, N_D);
82     printk("Device " DEVICE_NAME " unloaded.\n");
83 }
84 module_init(pineapple);
85 module_exit(cherry);
86
87 MODULE_LICENSE("GPL");
88 MODULE_AUTHOR("Dr. John Doe");
89 MODULE_DESCRIPTION("Char device development: hello world. Course: HK PolyU Comp3438");
```

#### 答案汇总

| 行号 | 填空处 | 答案 |
|---|---|---|
| 47 | `static struct file_operations ___` | `peach` |
| 49 | `open: ___` | `apple` |
| 50 | `read: ___` | `orange` |
| 51 | `release: ___` | `banana` |
| 84 | `module_init(___);` | `pineapple` |
| 85 | `module_exit(___);` | `cherry` |

> 第 29/31 行缺一个 `{`、第 53 行多一个 `}`，均按原卷保留，不影响填空。

##### Gemini 解析

这张图展示了一个典型的 Linux 内核**字符设备驱动程序**源码，使用的是现代 Linux 内核 API（如 `alloc_chrdev_region` 和 `struct cdev`）。当用户态程序打开并读取这个设备时，它会向用户空间返回 `"Hello World!!!\n"`。以下是代码各个核心部分的详细解析：

##### 1. 宏定义与全局变量（第 1–18 行）

- **`S_N` 与 `N_D`**：分别定义了起始次设备号（Start Minor Number = 1）和设备数量（Number of Devices = 1）。
- **`DEVICE_NAME`**：定义驱动名称为 `"comp3438_hello_world"`。
- **`devno` 与 `major`**：用于保存内核分配的设备号（包含主设备号和次设备号）和主设备号（Major Number）。
- **`dev_hello_world`**：字符设备核心结构体 `struct cdev` 的实例。
- **`msg`**：驱动向外输出的内容 `"Hello World!!!\n"`。

##### 2. 文件操作函数实现（第 19–45 行）

驱动程序通过实现一组标准接口来响应用户空间的系统调用：

- **`apple`（对应 `open`）**：当用户调用 `open()` 打开设备时触发，打印一条打开成功的内核日志并返回 `0`（成功）。
- **`orange`（对应 `read`）**：当用户调用 `read()` 读取设备时触发。它计算要复制的字节数，并使用 **`copy_to_user()`** 安全地将内核空间的 `msg` 字符串复制到用户空间缓冲区 `buf` 中。这是内核空间与用户空间安全交互的关键函数。
- **`banana`（对应 `release`/`close`）**：当用户关闭设备文件时触发，打印关闭日志。

##### 3. 文件操作函数表（第 46–52 行）

- **`struct file_operations ________ = { ... }`**：这里定义了驱动的函数指针表，将系统调用与具体的驱动函数关联起来：
    - `open: apple`
    - `read: orange`
    - `release: banana`
    - _注：横线处（结构体名字）在下文第 68 行的 `cdev_init(&dev_hello_world, &peach)` 中可以看出应填 **`peach`**。_

##### 4. 驱动初始化与加载入口（第 54–76 行）

- **`pineapple` 函数**：作为模块的加载入口（`module_init`）：
    1. 调用 **`alloc_chrdev_region`** 动态向系统申请一段未被占用的设备号（`devno`）。
    2. 使用 **`MAJOR(devno)`** 提取出主设备号并打印。
    3. 调用 **`cdev_init`** 初始化 `dev_hello_world` 并绑定文件操作表 `peach`。
    4. 调用 **`cdev_add`** 将字符设备正式注册并添加进内核。

##### 5. 驱动卸载与退出出口（第 78–82 行）

- **`cherry` 函数**：作为模块的卸载出口（`module_exit`）：
    1. 调用 **`cdev_del`** 从内核中摘除字符设备。
    2. 调用 **`unregister_chrdev_region`** 归还之前申请的设备号。

##### 6. 宏注册与模块元数据（第 84–89 行）

- **`module_init( );`** 和 **`module_exit( );`**：指定驱动加载与卸载的入口/出口函数名。结合上下文可知，此处应分别填入 **`pineapple`** 和 **`cherry`**。
- **`MODULE_LICENSE("GPL")`** 等：声明模块采用 GPL 开源协议、作者及描述信息，这是 Linux 内核模块的标准规范。

### COMP3438 Quiz 3

**主题**：Hello World 字符设备驱动的配置、安装与运行（Week 9 课堂演示）· **题型**：全部为选择题填空，共 3 道大题、19 个空 · **成绩**：Q2 60/60，Q3 70/70（满分）· **对应图片**：`images/3.1.jpg` ~ `images/3.8.jpg`

#### 题目总览

| 题号 | 主题 | 空数 | 得分 |
|---|---|--:|--:|
| Question 1 | 配置驱动使其能被编译 | 6 | — |
| Question 2 | 安装驱动到嵌入式机 | 6 | 60 / 60 |
| Question 3 | 编写应用并运行、卸载 | 7 | 70 / 70 |

三道题串起来正好是字符设备驱动的完整生命周期：

```text
写源码 → 放进内核树 → 改 Makefile → 改 Kconfig → menuconfig 选 M
      → make 出 .ko → NFS 挂载 → insmod → mknod → 应用 open/read
      → rm 设备文件 → rmmod
```

### Question 1：配置驱动使其能被编译

> 假设驱动源码为 `comp3438_hello_world.c`，内核源码树根目录为 `/home/comp3438/arm-board/linux-3.0.8/`。

#### Step 1. 驱动源码放在哪个目录

`comp3438_hello_world.c` 应该放在：

- A. `/home/comp3438/arm-board/linux-3.0.8/`
- B. `/home/comp3438/arm-board/linux-3.0.8/drivers/`
- C. `/home/comp3438/arm-board/linux-3.0.8/drivers/char/`
- D. `/home/comp3438/arm-board/linux-3.0.8/drivers/block/`
- E. `/home/comp3438/arm-board/linux-3.0.8/drivers/net/`

**答案：<mark>C</mark>**

这是一个字符设备驱动，必须放进 `drivers/char/`。kbuild 只会递归进入 `drivers/` 下已经在 Kconfig/Makefile 中挂接过的子目录，随便放一个自建目录是编不到的。

#### Step 2. 改本地 Makefile

在该目录的 `Makefile` 末尾加上：

```make
obj-$(CONFIG_COMP3438_HELLO_WORLD) += __________
```

- A. `comp3438_hello_world`
- B. `comp3438_hello_world.c`
- C. `comp3438_hello_world.o`
- D. `comp3438_hello_world.ko`

**答案：<mark>C</mark>**

`obj-` 后面跟的是**目标文件名**，kbuild 由同名的 `.c` 自动推导出 `.o`。写 `.c` 是语法错误，写 `.ko` 也不对——`.ko` 是链接后的最终产物，不是 `obj-` 的输入。

#### Step 3. 改 Kconfig

在该目录的 `Kconfig` 里、`endmenu` 之前插入：

```text
config _____________________
    tristate "_____________________"
    depends on CPU_S5PV210
```

两个空填同样的内容，应该填：

- A. `HELLO_WORLD`
- B. `COMP3438_HELLO_WORLD`
- C. `CONFIG_COMP3438_HELLO_WORLD`
- D. `MY_DRIVER`
- E. 任何只含字母的 ASCII 字符串都行

**答案：<mark>B</mark>**

`config` 后面写的是**配置符号名**，不带 `CONFIG_` 前缀——`CONFIG_` 是 make 阶段自动加的。第二步 Makefile 里写的是 `CONFIG_COMP3438_HELLO_WORLD`，所以 Kconfig 这里必须是 `COMP3438_HELLO_WORLD`，两边才能对上。`tristate` 引号里是菜单里显示的名字，题目要求两者相同。

#### Step 4. menuconfig 里按什么键

在 `Device Drivers ---> Character devices ---> COMP3438_HELLO_WORLD` 处按 `_____`，使其编译为需要手动加载的独立模块：

- A. `*`
- B. 什么都不按
- C. `M`

**答案：<mark>C</mark>**

`tristate` 的三态：`*` 编进内核镜像（vmlinux，开机即加载）、`M` 编成独立 `.ko` 模块（手动 insmod）、空表示不编译。题目明确要 "independent module that needs to be loaded manually"，所以是 `M`。

#### Step 5. make 之后产物在哪

在内核根目录运行 `make`，模块会生成在：

- A. `/home/comp3438/arm-board/linux-3.0.8/`
- B. `/home/comp3438/arm-board/linux-3.0.8/drivers/`
- C. `/home/comp3438/arm-board/linux-3.0.8/drivers/char/`
- D. `/home/comp3438/arm-board/linux-3.0.8/drivers/block/`
- E. `/home/comp3438/arm-board/linux-3.0.8/drivers/net/`

**答案：<mark>C</mark>**

产物和源码在同一目录。模块文件是：

- A. `comp3438_hello_world`
- B. `comp3438_hello_world.c`
- C. `comp3438_hello_world.o`
- D. `comp3438_hello_world.ko`

**答案：<mark>D</mark>**

`.ko` = kernel object，可加载内核模块。`.o` 只是中间目标文件，没有模块元数据（`__this_module` 段），insmod 加载不了。

### Question 2：安装驱动（60/60）

#### Step 1. 用 NFS 连接开发机与嵌入式机

开发机 IP 为 `192.168.1.1`，在嵌入式机的终端上执行：

```bash
mount -t nfs 192.168.1.1:/home/comp3438/arm-board /mnt/nfs -o nolock
```

这让我们可以把 `______` 的 `/home/comp3438/arm-board/` 目录，当作 `______` 的 `/mnt/nfs` 目录来用。

前一个空：

- A. Development Computer
- B. Embedded Computer
- C. Terminal (PC)

**答案：<mark>A</mark>**

后一个空：

- A. Development Computer
- B. Embedded Computer
- C. Terminal (PC)

**答案：<mark>B</mark>**

`mount -t nfs <服务器>:<共享目录> <本地挂载点>`：冒号左边是**提供**目录的一方（开发机），冒号右边是**挂载点**（嵌入式机）。命令是在嵌入式机上敲的，把远端目录"接"到自己身上。

#### Step 2. 加载模块

```bash
cd /mnt/nfs/linux-3.0.8/drivers/char
____________
```

- A. `insmod comp3438_hello_world`
- B. `insmod comp3438_hello_world.o`
- C. `insmod comp3438_hello_world.ko`
- D. `lsmod comp3438_hello_world`
- E. `lsmod comp3438_hello_world.o`
- F. `lsmod comp3438_hello_world.ko`
- G. `rmmod comp3438_hello_world`
- H. `rmmod comp3438_hello_world.o`
- I. `rmmod comp3438_hello_world.ko`

**答案：<mark>C</mark>**

`insmod` 要的是**文件路径**，必须带 `.ko` 后缀。对比记忆：`lsmod` 不接参数（只列已加载模块），`rmmod` 接**模块名**（不带 `.ko`）。

用 `cat /proc/devices` 查看，若输出：

```text
255 comp3438_hello_world
```

说明驱动被分配到的 `______` 是 255：

- A. file name
- B. major number
- C. minor number
- D. interrupt request number

**答案：<mark>B</mark>**

`/proc/devices` 第一列就是**主设备号**（major number）。次设备号在这里看不到。主设备号标识"用哪个驱动"，次设备号标识"同一个驱动下的第几个设备"。

#### Step 3. 创建设备文件

```bash
mknod /dev/hello_world c ____________
```

- A. `250 0`
- B. `255 0`
- C. `250 1`
- D. `255 1`

**答案：<mark>D</mark>**

主设备号取 Step 2 得到的 **255**；次设备号取源码里的 `#define S_N 1`（起始次设备号是 1），不是 0。

命令里的 `c` 表示 `/dev/hello_world` 是一个：

- A. regular file
- B. regular directory file
- C. character device file
- D. block device file
- E. network socket file

**答案：<mark>C</mark>**

`mknod` 的类型字母：`c` = character、`b` = block、`p` = FIFO（命名管道）。字符设备按字节流顺序访问，块设备按块随机访问。

### Question 3：编写应用并运行（70/70）

#### Step 1. 应用里 open 什么

设备文件为 `/dev/hello_world`，主设备号 255、次设备号 1。应用源码第 14 行：

```c
fd = open("__________", O_RDONLY);
```

- A. `250`
- B. `255`
- C. `1`
- D. `/dev/hello_world`
- E. `comp3438_hello_world`
- F. `comp3438_hello_world.ko`

**答案：<mark>D</mark>**

用户态程序只能通过**设备文件路径**访问驱动，不能直接写设备名或设备号。`open` 拿到 fd 后，内核靠 `/dev/hello_world` 的 inode 里记录的主/次设备号找到对应驱动，再调 `zili_demo_char1_open`。

#### Step 2. 交叉编译与运行

```bash
arm-linux-gcc -o comp3438_hello_world_app comp3438_hello_world_app.c
```

可执行文件生成在 `______` 计算机的 `/home/comp3438/arm-board/` 目录；因为用的是 `arm-linux-gcc` 而不是 `gcc`，其机器码只兼容 `______` 计算机。

前一个空：

- A. Development
- B. Embedded
- C. Terminal

**答案：<mark>A</mark>**

后一个空：

- A. Development
- B. Embedded
- C. Terminal

**答案：<mark>B</mark>**

命令是在开发机上执行的，所以产物落在开发机的目录里；但 `arm-linux-gcc` 是**交叉编译器**，产出的 ARM 机器码只能在嵌入式机上跑。这就是"在 A 上生成、在 B 上运行"。

由于 NFS 映射，这个可执行文件在嵌入式机上还可以通过以下路径访问：

- A. `/dev/hello_world`
- B. `/home/comp3438/arm-board/comp3438_hello_world`
- C. `/home/comp3438/arm-board/comp3438_hello_world_app`
- D. `/mnt/nfs/comp3438_hello_world`
- E. `/mnt/nfs/comp3438_hello_world_app`

**答案：<mark>E</mark>**

开发机的 `/home/comp3438/arm-board/` 就是嵌入式机的 `/mnt/nfs/`，同一个目录两套路径。

要运行它，在嵌入式机上进入目录 `______`，输入 `______`：

前一个空：

- A. `/dev/`
- B. `/home/comp3438/arm-board/`
- C. `/mnt/nfs/`

**答案：<mark>C</mark>**

后一个空：

- A. `./hello_world`
- B. `./comp3438_hello_world`
- C. `./comp3438_hello_world_app`

**答案：<mark>C</mark>**

注意可执行文件名和驱动名不同：驱动是 `comp3438_hello_world`，应用是 `comp3438_hello_world_app`。

#### Step 3. 卸载驱动

先删除设备文件：

```bash
rm /dev/hello_world
```

再从内核卸载模块：

- A. `insmod hello_world`
- B. `insmod comp3438_hello_world`
- C. `lsmod hello_world`
- D. `lsmod comp3438_hello_world`
- E. `rmmod hello_world`
- F. `rmmod comp3438_hello_world`

**答案：<mark>F</mark>**

`rmmod` 用**模块名**，不带 `.ko` 后缀——这正好和 Step 2 的 `insmod` 相反，是最容易丢分的一对。

顺序也不能反：必须**先 `rm /dev/hello_world`，再 `rmmod`**。如果设备文件还在、驱动就被卸掉，用户态再访问这个路径会拿到一个没有驱动接管的 inode，行为和错误码都不可预期。

### 答案汇总

#### Question 1（配置）

| 空 | 内容 | 答案 |
|---|---|---|
| 1 | 源码所在目录 | **C** · `drivers/char/` |
| 2 | `obj-$(...) +=` | **C** · `comp3438_hello_world.o` |
| 3 | Kconfig 符号与菜单名 | **B** · `COMP3438_HELLO_WORLD` |
| 4 | menuconfig 按键 | **C** · `M` |
| 5 | 模块生成目录 | **C** · `drivers/char/` |
| 6 | 模块文件名 | **D** · `comp3438_hello_world.ko` |

#### Question 2（安装）60/60

| 空 | 内容 | 答案 |
|---|---|---|
| 1 | NFS 共享目录的提供方 | **A** · Development Computer |
| 2 | 挂载点所在方 | **B** · Embedded Computer |
| 3 | 加载模块的命令 | **C** · `insmod comp3438_hello_world.ko` |
| 4 | `/proc/devices` 第一列含义 | **B** · major number |
| 5 | `mknod` 的主次设备号 | **D** · `255 1` |
| 6 | `c` 的文件类型 | **C** · character device file |

#### Question 3（运行）70/70

| 空 | 内容 | 答案 |
|---|---|---|
| 1 | `open()` 的路径 | **D** · `/dev/hello_world` |
| 2 | 产物生成在哪台机器 | **A** · Development |
| 3 | 机器码兼容哪台机器 | **B** · Embedded |
| 4 | 嵌入式机上的路径 | **E** · `/mnt/nfs/comp3438_hello_world_app` |
| 5 | 运行前进入的目录 | **C** · `/mnt/nfs/` |
| 6 | 运行的命令 | **C** · `./comp3438_hello_world_app` |
| 7 | 卸载模块的命令 | **F** · `rmmod comp3438_hello_world` |

### 三条链路梳理

#### 1. 编译链：Kconfig 与 Makefile 是怎么咬合的

```text
Kconfig   config COMP3438_HELLO_WORLD        ← 定义符号，不带 CONFIG_
              ↓ make menuconfig 生成 .config
.config   CONFIG_COMP3438_HELLO_WORLD=M      ← 自动加 CONFIG_ 前缀
              ↓ make 读取
Makefile  obj-$(CONFIG_COMP3438_HELLO_WORLD) += comp3438_hello_world.o
              ↓ 展开
          obj-M += comp3438_hello_world.o    ← M 表示编成模块
              ↓ kbuild 由 .o 反推 .c
          comp3438_hello_world.c → .o → .ko
```

关键点：**Kconfig 里不带 `CONFIG_`，Makefile 里必须带 `CONFIG_`**。这是同一条符号在两套语法里的两种写法，题目第 2、3 空考的就是这个。

#### 2. 加载链：从 .ko 到设备文件

```text
insmod comp3438_hello_world.ko   → 调 module_init 即 zili_demo_char_init()
                                 → alloc_chrdev_region 申请设备号
                                 → cdev_init + cdev_add 注册进内核
cat /proc/devices                → 看到 "255 comp3438_hello_world"
mknod /dev/hello_world c 255 1   → 在用户态建立入口
```

`alloc_chrdev_region` 是**动态**申请主设备号，255 只是这次内核碰巧给的；换一次机器可能是别的值。所以 `mknod` 的号必须以 `/proc/devices` 的实际输出为准，不能写死。源码里的 `S_N 1` 决定了次设备号从 1 开始，所以是 `255 1` 而不是 `255 0`。

#### 3. 访问链：一次 read 到底发生了什么

```text
应用 read(fd, buf, 99)
  → 内核根据 fd 找到 /dev/hello_world 的 inode
  → inode 里记录 major=255, minor=1
  → 查 cdev 表找到 zili_demo_char1_read
  → count=99 > strlen(msg)=14，故 num=14
  → copy_to_user(buf, msg, 14) 把 "Hello World!!!" 拷到用户空间
  → 返回 14
```

所以应用会打印 `14 bytes are read from the kernel space: "Hello World!!!"`。

`copy_to_user` 返回**未能拷贝的字节数**，返回 0 才是全部成功。源码里 `if (ret)` 判断失败，这个语义和 `read` 返回值的语义是两回事，容易混。

### 易错点

| 易错处 | 正确做法 | 原因 |
|---|---|---|
| `insmod` 要不要 `.ko` | **要** | insmod 接文件路径 |
| `rmmod` 要不要 `.ko` | **不要** | rmmod 接模块名 |
| `obj-` 后面写 `.c` | 写 `.o` | kbuild 由 `.c` 推 `.o` |
| Kconfig 写 `CONFIG_XXX` | 写 `XXX` | `CONFIG_` 由 make 自动加 |
| menuconfig 按 `*` | 按 `M` | `*` 是编进内核，不是独立模块 |
| `mknod` 次设备号写 0 | 写 1 | 源码 `S_N 1` |
| 先 `rmmod` 再 `rm` | 先 `rm` 再 `rmmod` | 设备文件要先撤掉 |
| 应用里 `open("comp3438_hello_world")` | `open("/dev/hello_world")` | 必须走设备文件路径 |
| NFS 挂载方向搞反 | 开发机提供、嵌入式机挂载 | 冒号左边是服务端 |

### 附录 A：驱动源码 `comp3438_hello_world.c`

对应图片 `images/3.5.jpg`、`images/3.8.jpg`。

```c
 1  #include <linux/init.h>
 2  #include <linux/types.h>
 3  #include <linux/fs.h>
 4  #include <linux/kdev_t.h>
 5  #include <linux/cdev.h>
 6  #include <linux/module.h>
 7  #include <linux/string.h>
 8  #include <asm/uaccess.h>
 9
10  #define S_N 1 //the start minor number
11  #define N_D 1 //number of devices
12  #define DEVICE_NAME "comp3438_hello_world"
13
14  static dev_t devno;
15  static int major = -1;
16  static struct cdev dev_hello_world;
17
18  static char msg[] = "Hello World!!!";
19
20  static int zili_demo_char1_open(struct inode *inode, struct file * fp){
21      printk("Device " DEVICE_NAME " open.\n");
22      return 0;
23  }
24
25  static ssize_t zili_demo_char1_read(struct file *fp, char *buf, size_t count, loff_t *position){
26      int num;
27      int ret;
28
29      if (count < strlen(msg)){
30          num = count;
31      }else{
32          num = strlen(msg);
33      }
34
35      ret = copy_to_user(buf, msg, num);
36      if (ret){
37          printk("Fail to copy data from the kernel space to the user space.\n");
38      }
39      return num;
40  }
41
42  static int zili_demo_char1_release(struct inode *inode, struct file *fp){
43      printk("Device " DEVICE_NAME " release.\n");
44      return 0;
45  }
46
47  static struct file_operations zili_demo_fops = {
48      owner: THIS_MODULE,
49      open: zili_demo_char1_open,
50      read: zili_demo_char1_read,
51      release: zili_demo_char1_release,
52  };
53
54  static int __init zili_demo_char_init(void){
55      int ret;
56
57      /*register a major number*/
58      ret = alloc_chrdev_region(&devno, S_N, N_D, DEVICE_NAME);
59      if (ret < 0){
60          printk("Device " DEVICE_NAME " cannot get major number.\n");
61          return ret;
62      }
63
64      major = MAJOR(devno);
65      printk("Device " DEVICE_NAME " initialized (major number -- %d).\n", major);
66
67      /*register a char device*/
68      cdev_init(&dev_hello_world, &zili_demo_fops);
69      dev_hello_world.owner = THIS_MODULE;
70      dev_hello_world.ops = &zili_demo_fops;
71      ret = cdev_add(&dev_hello_world, devno, N_D);
72      if (ret){
73          printk("Device " DEVICE_NAME " register fail.\n");
74          return ret;
75      }
76      return 0;
77  }
78
79  static void __exit zili_demo_char1_exit(void){
80      cdev_del(&dev_hello_world);
81      unregister_chrdev_region(devno, N_D);
82      printk("Device " DEVICE_NAME " unloaded.\n");
83  }
84  module_init(zili_demo_char_init);
85  module_exit(zili_demo_char1_exit);
86
87  MODULE_LICENSE("GPL");
88  MODULE_AUTHOR("Dr. Zili Shao");
89  MODULE_DESCRIPTION("Char device development: hello world. Course: HK PolyU Comp3438");
```

> 原码中 `zili_demo_char_init`（第 54 行）没有 `1`，而 `zili_demo_char1_open/read/release/exit` 都有 `1`。这是原卷的真实写法，不是转录错误，不影响填空。

### 附录 B：应用源码 `comp3438_hello_world_app.c`

对应图片 `images/3.6.jpg`。第 14 行是题目填空处，已填入答案。

```c
 1  #include <stdio.h>
 2  #include <stdlib.h>
 3  #include <unistd.h>
 4  #include <sys/types.h>
 5  #include <sys/ioctl.h>
 6  #include <sys/stat.h>
 7  #include <fcntl.h>
 8
 9  int main(){
10      int fd;
11      int count;
12      char buf[100];
13
14      fd = open("/dev/hello_world", O_RDONLY);   /* 原空 */
15      if (fd == -1){
16          printf("Fail to open device hello_world.\n");
17          return -1;
18      }
19
20      count = read(fd, buf, 99);
21      buf[count] = '\0';
22      printf("%d bytes are read from the kernel space: \"%s\"\n", count, buf);
23
24      close(fd);
25      return 0;
26  }
```

运行后输出：

```text
14 bytes are read from the kernel space: "Hello World!!!"
```

`read(fd, buf, 99)` 请求 99 字节，但驱动里 `count(99) > strlen(msg)(14)`，取小的那个，所以只返回 14 字节。`buf[count] = '\0'` 是手动补字符串结束符——`read` 不会自动补。

### 附录 C：图片对照

| 图片 | 内容 |
|---|---|
| `3.1.jpg` | Q1 Step 1–3（源码位置、Makefile、Kconfig） |
| `3.2.jpg` | Q1 Step 4–5（menuconfig、make 产物） |
| `3.3.jpg` | Q2 Step 1–2（NFS 挂载、insmod） |
| `3.4.jpg` | Q2 Step 2–3（/proc/devices、mknod） |
| `3.5.jpg` | 附录 A 驱动源码完整版（第 1–89 行，双栏） |
| `3.6.jpg` | Q3 Step 1–2（应用源码、交叉编译） |
| `3.7.jpg` | Q3 Step 2–3（NFS 路径、rmmod） |
| `3.8.jpg` | 附录 A 驱动源码第一页（第 1–52 行，清晰版） |
