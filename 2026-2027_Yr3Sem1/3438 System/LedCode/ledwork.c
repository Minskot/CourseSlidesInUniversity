/*
 * ledwork.c -- S5PV210 板载 4 个 LED 的字符设备驱动
 *
 * 依据课件 LEDcode.pdf（3 页板书代码）整理并修正。
 * 功能：/dev/led 设备，用户态向它 write 一个字节
 *         写 '0'  -> 4 个 LED 全灭
 *         写其它 -> 4 个 LED 全亮
 *       从它 read   -> 读回字符串 "Hello! from the led driver!."
 */

#include <linux/module.h>
#include <linux/init.h>
#include <linux/fs.h>
#include <linux/cdev.h>
#include <linux/types.h>
#include <linux/kernel.h>       /* printk()：老内核没有 linux/printk.h */
#include <linux/string.h>       /* strlen() */
#include <asm/uaccess.h>        /* copy_from_user() / copy_to_user() */
#include <linux/gpio.h>
#include <mach/gpio.h>          /* S5PV210_GPJ2() */

#define S_N 0                   /* 起始次设备号 */
#define N_D 1                   /* 申请的设备号个数 */
#define DEVICE_NAME "led device"

/*
 * 4 个 LED 接在 GPJ2 组的 0~3 脚上，必须一灯一脚，
 * 原来 4 个宏全写成 S5PV210_GPJ2(0) 的话，点哪个都只有 1 号灯动。
 */
#define LED1 S5PV210_GPJ2(0)
#define LED2 S5PV210_GPJ2(1)
#define LED3 S5PV210_GPJ2(2)
#define LED4 S5PV210_GPJ2(3)

#define LED_ON  0               /* 开发板 LED 低电平点亮 */
#define LED_OFF 1

static dev_t dev;
static int major;
static int minor;
static char msg[] = "Hello! from the led driver!.";

static struct cdev my_cdev;

static int my_open(struct inode *indp, struct file *fp)
{
    printk("Device " DEVICE_NAME " open.\n");
    return 0;
}

static int my_release(struct inode *indp, struct file *fp)
{
    printk("Device " DEVICE_NAME " close.\n");
    return 0;
}

static ssize_t my_write(struct file *fp, const char __user *buf,
                        size_t intended_count, loff_t *offset)
{
    char kbuf = 0;

    if (intended_count < 1)
        return 0;

    if (copy_from_user(&kbuf, buf, 1)) {
        printk("Fail to copy data from the user space to the kernel space!\n");
        return -EFAULT;         /* 内核里不要 return -1，要返回 -errno */
    }

    printk("Write: led=0x%x.\n", kbuf);   /* 参数要放在格式串外面 */

    if (kbuf == '0') {
        gpio_set_value(LED1, LED_OFF);
        gpio_set_value(LED2, LED_OFF);
        gpio_set_value(LED3, LED_OFF);
        gpio_set_value(LED4, LED_OFF);
    } else {
        gpio_set_value(LED1, LED_ON);
        gpio_set_value(LED2, LED_ON);
        gpio_set_value(LED3, LED_ON);
        gpio_set_value(LED4, LED_ON);
    }

    return 1;                   /* 实际写进去 1 个字节，返回 0 会被当成没写 */
}

static ssize_t my_read(struct file *fp, char __user *buf,
                       size_t intended_count, loff_t *offset)
{
    int num;

    if (intended_count < strlen(msg))
        num = intended_count;
    else
        num = strlen(msg);

    if (copy_to_user(buf, msg, num)) {
        printk("Fail to copy data from the kernel space to the user space!\n");
        return -EFAULT;
    }

    return num;
}

static struct file_operations fop = {
    .owner   = THIS_MODULE,
    .open    = my_open,
    .read    = my_read,
    .write   = my_write,
    .release = my_release,
};

static int __init my_init(void)
{
    int ret;

    ret = alloc_chrdev_region(&dev, S_N, N_D, DEVICE_NAME);
    if (ret < 0) {
        printk("Device " DEVICE_NAME " cannot get the major number.\n");
        return ret;
    }

    major = MAJOR(dev);
    minor = MINOR(dev);
    printk("Device " DEVICE_NAME " got major number : %d, minor number: %d.\n",
           major, minor);

    cdev_init(&my_cdev, &fop);
    my_cdev.owner = THIS_MODULE;

    /*
     * my_cdev.dev / my_cdev.count 不用自己赋值：
     * cdev_add() 内部会按下面传进去的 dev 和 N_D 填好。
     */
    ret = cdev_add(&my_cdev, dev, N_D);
    if (ret) {
        printk("Device " DEVICE_NAME " register fail.\n");
        unregister_chrdev_region(dev, N_D);   /* 失败要回滚，否则设备号泄漏 */
        return ret;
    }

    return 0;
}

static void __exit my_exit(void)
{
    cdev_del(&my_cdev);
    unregister_chrdev_region(dev, N_D);
    printk("Device " DEVICE_NAME " unloaded.\n");
}

module_init(my_init);
module_exit(my_exit);

MODULE_LICENSE("GPL");
MODULE_AUTHOR("Qixin Wang");
MODULE_DESCRIPTION("LED module");
