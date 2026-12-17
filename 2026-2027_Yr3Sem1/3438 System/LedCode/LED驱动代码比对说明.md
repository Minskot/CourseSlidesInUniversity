# 代码比对说明：老师发的源码 vs 你抄的 LED 代码

> 比对对象
> - 老师发的：`2026FallBlockDevDriverSourceCode/comp3438_block_device_driver.c` + `.h`
> - 你抄的：`ledwork.c`
> - 参考课件：`SysProg_ReviewFiles/LEDcode.pdf`（3 页扫描件，已还原文字）

---

## 一、先说最要紧的一句

**这三样东西不是同一份代码，不能直接对抄。**

| 文件 | 是什么 | 属于哪节课 |
|---|---|---|
| `comp3438_block_device_driver.c` | **块设备驱动**，一块用内存模拟出来的硬盘（sbull） | 块设备驱动那一讲 |
| `LEDcode.pdf` | **字符设备驱动**，S5PV210 开发板 4 个 LED | 字符设备 / LED 那一讲 |
| `ledwork.c` | 你抄的，内容 = PDF 那份 | 字符设备 / LED 那一讲 |

也就是说：**你抄的对象是 PDF，不是 zip 里的 .c。** 如果你这次作业要交的是"块设备驱动"，那 `ledwork.c` 交上去是零分，因为它是字符设备驱动，跟块设备、gendisk、request_queue 一点关系都没有。如果作业要交的是 LED 驱动，那 zip 里那份你就用不上。

所以下面分两条线比：
- 第二节：zip 里那份是什么（帮你认清楚，别交错了）
- 第三、四节：PDF ↔ 你的代码，这条才是真正对得上的，也是你要修的地方

---

## 二、zip 里那份是什么

`comp3438_block_device_driver.c`（约 460 行），是《Linux 设备驱动程序》(LDD3) 第 16 章 `sbull` 示例移植到 **内核 2.6.31** 的版本，文件头注释写着 "Ported to kernel v2.6.31 by casualfish. 2010.7.20"。

它干的事：**在内存里虚拟出一块硬盘**，你 `insmod` 之后系统里会多出 `/dev/sbulla`、`/dev/sbullb`…… 可以直接 `mkfs`、`mount`、`dd`，数据全在 RAM 里，掉电就没。

代码结构（按出现顺序）：

| 部分 | 作用 |
|---|---|
| `sbull_major / hardsect_size / nsectors / ndevices` | 4 个模块参数，可 `insmod xxx.ko nsectors=20480` |
| `enum { RM_SIMPLE, RM_FULL, RM_NOQUEUE }` | 三种请求处理模式 |
| `struct sbull_dev` | 每块"盘"的私有数据：容量、数据指针、用户数、自旋锁、请求队列、gendisk、定时器 |
| `sbull_transfer()` | 真正的读写：按 `sector*512` 算出偏移，`memcpy` 到 `dev->data` 或从里面拷出来 |
| `sbull_request()` | 最简请求函数，一次处理一段 |
| `sbull_xfer_bio() / sbull_xfer_request()` | 遍历 bio 的每个段，逐段搬数据 |
| `sbull_full_request()` | "带聚簇"的完整版请求函数 |
| `sbull_make_request()` | 绕过请求队列，bio 直接下来 |
| `sbull_open / release / media_changed / revalidate / ioctl` | 块设备操作集，ioctl 只实现了 `HDIO_GETGEO`（返回一个编造的 CHS 几何） |
| `sbull_invalidate()` | 定时器回调，模拟"盘被拔了" |
| `setup_device()` | 给每块盘 vmalloc 内存、建队列、alloc_disk、add_disk |
| `sbull_init / sbull_exit` | 注册主设备号、循环初始化 4 块盘；卸载时倒着拆 |

另外那个 `comp3438_block_device_driver.h` 是 **2.4 时代的老 sbull.h**，里面还有 `request_queue_t`、`SBULL_MULTIQUEUE` 这类 2.4 才有的东西，而 `.c` **根本没有 include 它**。所以这两个文件其实不配套，`.h` 基本是摆设，别指望靠它补声明。

---

## 三、PDF 那份是什么（你抄的对象）

一个完整的字符设备驱动教学例子，大约 90 行，功能三句话：

1. 加载时动态申请一个主设备号（`alloc_chrdev_region` + `cdev_add`），注册成 `"led device"`；
2. 用户态 `write` 一个字节：写 `'0'` → 4 个 LED 全灭，写别的 → 全亮（通过 `gpio_set_value` 操作 GPJ2_0~GPJ2_3）；
3. 用户态 `read` → 返回字符串 `"Hello! from the led driver!."`。

结构：`#include` 一堆头 → `#define` 设备号/设备名/4 个 LED 引脚/亮灭电平 → 全局变量（`dev`、`major`、`minor`、`msg`、`my_cdev`）→ `my_open / my_write / my_read / my_release` → `file_operations` → `my_init / my_exit` → `module_init/module_exit` → `MODULE_LICENSE`。

**注意：这份板书本身是有错的**（老师手敲时打错了一批），你如果"一字不差照抄"，是编译不过的。你抄的时候已经顺手改对了几个，这是好事。

---

## 四、逐处对照：课件原文 → 现在的 `ledwork.c`

### 4.1 真正的错误（不改就编译不过 / 跑不对）

| # | 位置 | 课件原文 | 现在的写法 | 为什么必须改 |
|---|---|---|---|---|
| 1 | 头文件 | `#include <asm-generic/unaccess.h>` | `#include <asm/uaccess.h>` | `unaccess` 是拼写错误，正确的是 `uaccess`（2023、2024 考卷上都写作 `asm-generic/uaccess.h`）。`copy_from_user` 的声明就在这个头里，拼错必编译失败 |
| 2 | 头文件 | `#include <linux/printk.h>` | `#include <linux/kernel.h>` | 严格说这**不算错**（3.5+ 内核确有 `linux/printk.h`，2024 考卷也用它）。改成 `kernel.h` 只是为了兼容老内核（2.6.x/3.0），两个都能编过 |
| 3 | 宏定义 | `LED2/LED3/LED4` 全写成 `S5PV210_GPJ2(0)` | 分别 `(1)` `(2)` `(3)` | 四个灯写成同一个脚，结果点哪个都只有 1 号灯亮，另外三个永远是死的 |
| 4 | `my_write` 签名 | `size_t intendedcount. loff_t * offset` | `size_t intended_count, loff_t * offset` | 逗号写成了**句点**，语法错误 |
| 5 | `my_write` 里 | `printk("Write: led=0x%x.\n, kbuf[0]");` | `printk("Write: led=0x%x.\n", kbuf);` | 参数被写进格式串里面了。`%x` 会去取栈上的垃圾值，编译还会告警 `too many arguments for format` |
| 6 | `my_write` 返回 | `return 0;` | `return 1;` | 写成功却返回 0，等于告诉用户态"一个字节都没写进去"。`echo 0 > /dev/led` 会报错 |
| 7 | 错误返回 | `return -1;` | `return -EFAULT;` | 内核里错误码必须是 `-errno`。`-1` 是 `-EPERM`（权限不足），语义完全不对；`copy_*_user` 失败标准返回 `-EFAULT` |
| 8 | `file_operations` | `open:my_open;` `read:my_read;` …（**分号**） | `.open = my_open,`（逗号） | 结构体初始化各项之间必须用**逗号**。板书这里是分号，直接语法错误 —— 这一处你原来抄成逗号，抄对了 |
| 9 | `my_init` 定义 | `static int __inti, myinit(void)` | `static int __init my_init(void)` | 两个错叠在一起：`__inti` 拼错（丢了 `__init` 段属性），中间那个**逗号**让 `myinit` 变成另一个 int 变量而不是函数名 |
| 10 | 同上 | `module_init(my_init);` 但函数叫 `myinit` | 函数名统一成 `my_init` | 名字对不上 → 链接期报 `undefined reference to my_init` |
| 11 | 申请设备号 | `alloc_chrov_region(&dev, S_N., N_D, DEVICE_NAME)` | `alloc_chrdev_region(&dev, S_N, N_D, DEVICE_NAME)` | `chrov` 拼错；`S_N.` 后面多了个句点 |
| 12 | 末尾 | `MODULE_LISENCE("GPL")` | `MODULE_LICENSE("GPL")` | `LISENCE` 拼错，宏不存在 → 编译错，或者被当成函数调用报隐式声明 |

### 4.2 不算错、但建议这么写（我顺手收的尾巴）

| # | 位置 | 课件原文 | 现在的写法 | 说明 |
|---|---|---|---|---|
| 13 | `my_init` | 先 `my_cdev.dev = dev; my_cdev.count = N_D;` 再 `cdev_add` | 删掉这两行 | `cdev_add()` 内部会用你传的 `dev` 和 `N_D` 覆盖这两个字段，自己赋是白做。留着不报错，只是多余 |
| 14 | `cdev_add` 失败 | `return -1;`（没回滚） | `unregister_chrdev_region(dev, N_D); return ret;` | 设备号已经申请到了，注册失败却不还回去 → 设备号泄漏，下次加载可能失败 |
| 15 | `my_write` 缓冲 | `char kbuf[10]; copy_from_user(kbuf, buf, 1);` | `char kbuf = 0; copy_from_user(&kbuf, buf, 1);` | 只读 1 个字节，开 10 字节数组没必要。另外加了 `intended_count < 1` 的判断，防用户态写 0 字节 |
| 16 | 全局变量 | `dev_t dev;`（非 static） | `static dev_t dev;` | 内核是单一全局符号空间，不加 static 容易和别的模块撞名 |
| 17 | `file_operations` | `open:my_open,`（GCC 老式标签） | `.open = my_open,`（C99 指定初始化） | 老式写法在新版 GCC 上会刷一屏 `obsolete` 警告，两种都能编过 |
| 18 | `my_cdev.owner` | 有 | 保留 | 必须留，否则模块卸载时引用计数不对 |

### 4.3 你抄对了、但课件是错的地方（列出来给你个底）

- `fop` 里的**分号 → 逗号**（第 8 条）
- `return 1`（第 6 条，你原来就是 1）

---

## 五、还有两个"能编译但可能跑不起来"的点

1. **GPIO 方向**：`gpio_set_value()` 只改电平，不配方向。如果 GPJ2_0~3 没被配置成**输出**，写进去也不亮。课件里没有 `s3c_gpio_cfgpin()` 或 `gpio_direction_output()`，说明方向是在别处配的（板级文件 / 之前的实验 / Uboot）。上板不亮先查这里，别怀疑驱动逻辑。

2. **`/dev` 节点要自己建**：驱动只申请了设备号，没自动创建节点。加载后 `cat /proc/devices` 看 `led device` 的主设备号，然后
   ```sh
   mknod /dev/led c <主设备号> 0
   chmod 666 /dev/led
   ```
   之后 `echo 0 > /dev/led` 灭灯、`echo 1 > /dev/led` 亮灯、`cat /dev/led` 读字符串。

---

## 六、顺带说：块设备那份代码里也有问题

如果你哪天真要跑 zip 里那份，先注意这几个：

| 位置 | 问题 |
|---|---|
| 第 53 行 | `#define DEVNUM(kdevnum) (MINOR(kdev_t_to_nr(kdevnum)) >> MINOR_SHIFT` —— **少一个右括号**。目前这个宏没被用到所以不报错，一旦用就编译失败 |
| 第 188~190 行 | `sbull_full_request()` 里 `if (!__blk_end_request_cur(req, 0)) { blk_fetch_request(q); }` —— 取出来的新请求**没有赋给 `req`**，`while (req != NULL)` 会拿着已经结束的旧 req 死循环，内核直接卡住。应为 `req = blk_fetch_request(q);` |
| 第 434 行 | `unregister_blkdev(sbull_major, "sbd")` —— 注册时用的名字是 `"sbull"`，这里写成 `"sbd"`，不一致（这个参数只用于日志，不致命，但不严谨） |
| 整体 | 用的是 2.6.31 的 API（`blk_fetch_request`、`__blk_end_request_cur`、`bio->bi_sector`、`__bio_kmap_atomic`）。换到 3.x 以后的内核**一律编不过**，只能配 2.6.31 的内核树 |

---

## 七、改好的文件

- **`ledwork.c`** —— 已按上表全部修正，可以直接拿去编。改动前的原样备份在 `ledwork_before_fix.c`。
- 建议编译方式（内核树路径按你板子的实际内核改）：
  ```sh
  # 单独编一个模块
  make -C /path/to/linux-2.6.35 M=$PWD modules
  ```

---

## 八、需要你确认一件事

这次要交的作业，到底是**块设备驱动**还是 **LED 字符设备驱动**？

- 如果是**块设备**：`ledwork.c` 用不上，得基于 zip 里那份改（并且要先修掉第六节那两处 bug）。
- 如果是**LED**：`ledwork.c` 现在就是对的，直接用。

告诉我一声，我按对应的那份继续往下做。
