#include <linux/module.h>
#include <linux/init.h>
#include <linux/fs.h>
#include <linux/cdev.h>
#include <linux/types.h>
#include <linux/printk.h>
#include <linux/string.h>
#include <asm/uaccess.h>          /* 原抄成 <asm-generic/unaccess.h>，unaccess 是错的 */
#include <linux/gpio.h>
#include <mach/gpio.h>

#define S_N 0                     /* first minor */
#define N_D 1                     /* 申请几个设备号 */
#define DEVICE_NAME "led device"

#define LED1 S5PV210_GPJ2(0)
#define LED2 S5PV210_GPJ2(1)      /* 原抄成 (0)，四个灯会变成同一个脚 */
#define LED3 S5PV210_GPJ2(2)
#define LED4 S5PV210_GPJ2(3)
#define LED_ON  0                 /* 低电平点亮（active-low） */
#define LED_OFF 1

static dev_t dev;
static int major;
static int minor;
static char msg[] = "Hello! from the led driver!.";

static struct cdev my_cdev;

static int my_open(struct inode *indp, struct file *fp)
{
    printk("Device " DEVICE_NAME " open. \n");
    return 0;
}

static ssize_t my_write(struct file *fp, const char __user *buf,
                        size_t intended_count, loff_t *offset)
{
    char kbuf[10];
    int ret = copy_from_user(kbuf, buf, 1);
    if (ret) {
        printk("Fail to copy data from the user space to the kernel space!\n");
        return -1;
    }
    printk("Write: led=0x%x.\n", kbuf[0]);
    if (kbuf[0] == '0') {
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
    return 1;                     /* 原为 return 0，用户态会以为一个字节都没写进去 */
}

static ssize_t my_read(struct file *fp, char __user *buf,
                       size_t intended_count, loff_t *offset)
{
    int num;
    int ret;
    if (intended_count < strlen(msg))
        num = intended_count;
    else
        num = strlen(msg);

    ret = copy_to_user(buf, msg, num);
    if (ret) {
        printk("Fail to copy data from the kernel space to the user space! \n");
        return -1;
    }
    return num;
}

static int my_release(struct inode *indp, struct file *fp)
{
    printk("Device " DEVICE_NAME " close.\n");
    return 0;
}

static struct file_operations fop = {
    open:    my_open,
    read:    my_read,
    write:   my_write,
    release: my_release,
    owner:   THIS_MODULE,
};

static int __init my_init(void)          /* 原 __inti, myinit —— __init 拼错，还多一个逗号 */
{
    int ret;
    ret = alloc_chrdev_region(&dev, S_N, N_D, DEVICE_NAME);  /* 原 alloc_chrov_region、S_N. */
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
    my_cdev.dev   = dev;          /* 可留可删：cdev_add 会自动填 */
    my_cdev.count = N_D;          /* 同上 */
    ret = cdev_add(&my_cdev, dev, N_D);
    if (ret) {
        printk("Device " DEVICE_NAME " register fail.\n");
        return -1;
    }
    return 0;
}

static void __exit my_exit(void)
{
    cdev_del(&my_cdev);
    unregister_chrdev_region(dev, N_D);
    printk("Device " DEVICE_NAME " unloaded.\n");
}

module_init(my_init);             /* 原名 myinit，与这里不一致 */
module_exit(my_exit);

MODULE_LICENSE("GPL");            /* 原 MODULE_LISENCE */
MODULE_AUTHOR("Qixin Wang");
MODULE_DESCRIPTION("LED module");