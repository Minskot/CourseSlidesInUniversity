# COMP3438 Quiz 2

**题型**：字符设备驱动代码填空（hello world 模块）
**对应图片**：`images/2.1.jpg`
**填空位置**：第 47、49、50、51、84、85 行，答案已直接填入代码。

---

## 完整代码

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
18  static char msg[] = "Hello World!!";
19
20  static int apple(struct inode *inode, struct file * fp){
21      printk("Device " DEVICE_NAME " open.\n");
22      return 0;
23  }
24
25  static ssize_t orange(struct file *fp, char *buf, size_t count, loff_t *position){
26      int num;
27      int ret;
28
29      if (count < strlen(msg))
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
42  static int banana(struct inode *inode, struct file *fp){
43      printk("Device " DEVICE_NAME " release.\n");
44      return 0;
45  }
46
47  static struct file_operations peach = {
48      owner: THIS_MODULE,
49      open: apple,
50      read: orange,
51      release: banana,
52  };
53  }
54  static int __init pineapple(void){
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
68      cdev_init(&dev_hello_world, &peach);
69      dev_hello_world.owner = THIS_MODULE;
70      dev_hello_world.ops = &peach;
71      ret = cdev_add(&dev_hello_world, devno, N_D);
72      if (ret){
73          printk("Device " DEVICE_NAME " register fail.\n");
74          return ret;
75      }
76      return 0;
77  }
78
79  static void __exit cherry(void){
80      cdev_del(&dev_hello_world);
81      unregister_chrdev_region(devno, N_D);
82      printk("Device " DEVICE_NAME " unloaded.\n");
83  }
84  module_init(pineapple);
85  module_exit(cherry);
86
87  MODULE_LICENSE("GPL");
88  MODULE_AUTHOR("Dr. John Doe");
89  MODULE_DESCRIPTION("Char device development: hello world. Course: HK PolyU Comp3438");
```

---

## 答案汇总

| 行号 | 填空处 | 答案 |
|---|---|---|
| 47 | `static struct file_operations ___` | `peach` |
| 49 | `open: ___` | `apple` |
| 50 | `read: ___` | `orange` |
| 51 | `release: ___` | `banana` |
| 84 | `module_init(___);` | `pineapple` |
| 85 | `module_exit(___);` | `cherry` |

> 第 29/31 行缺一个 `{`、第 53 行多一个 `}`，均按原卷保留，不影响填空。



### Gemini解析

这张图展示了一个典型的 Linux 内核**字符设备驱动程序**源码，使用的是现代 Linux 内核 API（如 `alloc_chrdev_region` 和 `struct cdev`）。当用户态程序打开并读取这个设备时，它会向用户空间返回 `"Hello World!!!\n"`。以下是代码各个核心部分的详细解析：



### 1. 宏定义与全局变量（第 1–18 行）

- **`S_N` 与 `N_D`**：分别定义了起始次设备号（Start Minor Number = 1）和设备数量（Number of Devices = 1）。   
- **`DEVICE_NAME`**：定义驱动名称为 `"comp3438_hello_world"`。   
- **`devno` 与 `major`**：用于保存内核分配的设备号（包含主设备号和次设备号）和主设备号（Major Number）。   
- **`dev_hello_world`**：字符设备核心结构体 `struct cdev` 的实例。   
- **`msg`**：驱动向外输出的内容 `"Hello World!!!\n"`。   

### 2. 文件操作函数实现（第 19–45 行）

驱动程序通过实现一组标准接口来响应用户空间的系统调用：



- **`apple`（对应 `open`）**：当用户调用 `open()` 打开设备时触发，打印一条打开成功的内核日志并返回 `0`（成功）。   
- **`orange`（对应 `read`）**：当用户调用 `read()` 读取设备时触发。它计算要复制的字节数，并使用 **`copy_to_user()`** 安全地将内核空间的 `msg` 字符串复制到用户空间缓冲区 `buf` 中。这是内核空间与用户空间安全交互的关键函数。   
- **`banana`（对应 `release`/`close`）**：当用户关闭设备文件时触发，打印关闭日志。   

### 3. 文件操作函数表（第 46–52 行）

- **`struct file_operations ________ = { ... }`**：这里定义了驱动的函数指针表，将系统调用与具体的驱动函数关联起来：   
  - `open: apple`   
  - `read: orange`   
  - `release: banana`   
  - *注：横线处（结构体名字）在下文第 68 行的 `cdev_init(&dev_hello_world, &peach)` 中可以看出应填 **`peach`**。*

### 4. 驱动初始化与加载入口（第 54–76 行）

- **`pineapple` 函数**：作为模块的加载入口（`module_init`）：   
  1. 调用 **`alloc_chrdev_region`** 动态向系统申请一段未被占用的设备号（`devno`）。   
  2. 使用 **`MAJOR(devno)`** 提取出主设备号并打印。   
  3. 调用 **`cdev_init`** 初始化 `dev_hello_world` 并绑定文件操作表 `peach`。   
  4. 调用 **`cdev_add`** 将字符设备正式注册并添加进内核。   

### 5. 驱动卸载与退出出口（第 78–82 行）

- **`cherry` 函数**：作为模块的卸载出口（`module_exit`）：   
  1. 调用 **`cdev_del`** 从内核中摘除字符设备。   
  2. 调用 **`unregister_chrdev_region`** 归还之前申请的设备号。   

### 6. 宏注册与模块元数据（第 84–89 行）

- **`module_init(     );`** 和 **`module_exit(     );`**：指定驱动加载与卸载的入口/出口函数名。结合上下文可知，此处应分别填入 **`pineapple`** 和 **`cherry`**。   
- **`MODULE_LICENSE("GPL")`** 等：声明模块采用 GPL 开源协议、作者及描述信息，这是 Linux 内核模块的标准规范。   
