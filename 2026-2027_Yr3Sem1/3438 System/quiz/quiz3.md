# COMP3438 Quiz 3

**主题**：Hello World 字符设备驱动的配置、安装与运行（Week 9 课堂演示）
**题型**：全部为选择题填空，共 3 道大题、19 个空
**成绩**：Q2 60/60，Q3 70/70（满分）
**对应图片**：`images/3.1.jpg` ~ `images/3.8.jpg`

---

## 题目总览

| 题号 | 主题 | 空数 | 得分 |
|---|---|---:|---|
| Question 1 | 配置驱动使其能被编译 | 6 | — |
| Question 2 | 安装驱动到嵌入式机 | 6 | 60 / 60 |
| Question 3 | 编写应用并运行、卸载 | 7 | 70 / 70 |

三道题串起来正好是字符设备驱动的完整生命周期：

```
写源码 → 放进内核树 → 改 Makefile → 改 Kconfig → menuconfig 选 M
      → make 出 .ko → NFS 挂载 → insmod → mknod → 应用 open/read
      → rm 设备文件 → rmmod
```

---

# Question 1：配置驱动使其能被编译

> 假设驱动源码为 `comp3438_hello_world.c`，内核源码树根目录为 `/home/comp3438/arm-board/linux-3.0.8/`。

## Step 1. 驱动源码放在哪个目录

`comp3438_hello_world.c` 应该放在：

- A. `/home/comp3438/arm-board/linux-3.0.8/`
- B. `/home/comp3438/arm-board/linux-3.0.8/drivers/`
- C. `/home/comp3438/arm-board/linux-3.0.8/drivers/char/`
- D. `/home/comp3438/arm-board/linux-3.0.8/drivers/block/`
- E. `/home/comp3438/arm-board/linux-3.0.8/drivers/net/`

**答案：<mark>C</mark>**

这是一个字符设备驱动，必须放进 `drivers/char/`。kbuild 只会递归进入 `drivers/` 下已经在 Kconfig/Makefile 中挂接过的子目录，随便放一个自建目录是编不到的。

## Step 2. 改本地 Makefile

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

## Step 3. 改 Kconfig

在该目录的 `Kconfig` 里、`endmenu` 之前插入：

```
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

## Step 4. menuconfig 里按什么键

在 `Device Drivers ---> Character devices ---> COMP3438_HELLO_WORLD` 处按 `_____`，使其编译为需要手动加载的独立模块：

- A. `*`
- B. 什么都不按
- C. `M`

**答案：<mark>C</mark>**

`tristate` 的三态：`*` 编进内核镜像（vmlinux，开机即加载）、`M` 编成独立 `.ko` 模块（手动 insmod）、空表示不编译。题目明确要"independent module that needs to be loaded manually"，所以是 `M`。

## Step 5. make 之后产物在哪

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

---

# Question 2：安装驱动（60/60）

## Step 1. 用 NFS 连接开发机与嵌入式机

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

## Step 2. 加载模块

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

```
255 comp3438_hello_world
```

说明驱动被分配到的 `______` 是 255：

- A. file name
- B. major number
- C. minor number
- D. interrupt request number

**答案：<mark>B</mark>**

`/proc/devices` 第一列就是**主设备号**（major number）。次设备号在这里看不到。主设备号标识"用哪个驱动"，次设备号标识"同一个驱动下的第几个设备"。

## Step 3. 创建设备文件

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

---

# Question 3：编写应用并运行（70/70）

## Step 1. 应用里 open 什么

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

## Step 2. 交叉编译与运行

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

## Step 3. 卸载驱动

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

---

# 答案汇总

## Question 1（配置）

| 空 | 内容 | 答案 |
|---|---|---|
| 1 | 源码所在目录 | **C** · `drivers/char/` |
| 2 | `obj-$(...) +=` | **C** · `comp3438_hello_world.o` |
| 3 | Kconfig 符号与菜单名 | **B** · `COMP3438_HELLO_WORLD` |
| 4 | menuconfig 按键 | **C** · `M` |
| 5 | 模块生成目录 | **C** · `drivers/char/` |
| 6 | 模块文件名 | **D** · `comp3438_hello_world.ko` |

## Question 2（安装）60/60

| 空 | 内容 | 答案 |
|---|---|---|
| 1 | NFS 共享目录的提供方 | **A** · Development Computer |
| 2 | 挂载点所在方 | **B** · Embedded Computer |
| 3 | 加载模块的命令 | **C** · `insmod comp3438_hello_world.ko` |
| 4 | `/proc/devices` 第一列含义 | **B** · major number |
| 5 | `mknod` 的主次设备号 | **D** · `255 1` |
| 6 | `c` 的文件类型 | **C** · character device file |

## Question 3（运行）70/70

| 空 | 内容 | 答案 |
|---|---|---|
| 1 | `open()` 的路径 | **D** · `/dev/hello_world` |
| 2 | 产物生成在哪台机器 | **A** · Development |
| 3 | 机器码兼容哪台机器 | **B** · Embedded |
| 4 | 嵌入式机上的路径 | **E** · `/mnt/nfs/comp3438_hello_world_app` |
| 5 | 运行前进入的目录 | **C** · `/mnt/nfs/` |
| 6 | 运行的命令 | **C** · `./comp3438_hello_world_app` |
| 7 | 卸载模块的命令 | **F** · `rmmod comp3438_hello_world` |

---

# 三条链路梳理

## 1. 编译链：Kconfig 与 Makefile 是怎么咬合的

```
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

## 2. 加载链：从 .ko 到设备文件

```
insmod comp3438_hello_world.ko   → 调 module_init 即 zili_demo_char_init()
                                 → alloc_chrdev_region 申请设备号
                                 → cdev_init + cdev_add 注册进内核
cat /proc/devices                → 看到 "255 comp3438_hello_world"
mknod /dev/hello_world c 255 1   → 在用户态建立入口
```

`alloc_chrdev_region` 是**动态**申请主设备号，255 只是这次内核碰巧给的；换一次机器可能是别的值。所以 `mknod` 的号必须以 `/proc/devices` 的实际输出为准，不能写死。源码里的 `S_N 1` 决定了次设备号从 1 开始，所以是 `255 1` 而不是 `255 0`。

## 3. 访问链：一次 read 到底发生了什么

```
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

---

# 易错点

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

---

# 附录 A：驱动源码 `comp3438_hello_world.c`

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

---

# 附录 B：应用源码 `comp3438_hello_world_app.c`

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

```
14 bytes are read from the kernel space: "Hello World!!!"
```

`read(fd, buf, 99)` 请求 99 字节，但驱动里 `count(99) > strlen(msg)(14)`，取小的那个，所以只返回 14 字节。`buf[count] = '\0'` 是手动补字符串结束符——`read` 不会自动补。

---

# 附录 C：图片对照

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
