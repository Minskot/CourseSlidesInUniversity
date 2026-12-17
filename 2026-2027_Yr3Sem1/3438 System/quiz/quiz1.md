# COMP3438 Quiz 1

> 截图对应：`1.2.jpg` → Q2，`1.4.jpg` → Q4，`1.5.jpg` → Q5，`1.6.jpg` → Q6

---

## Q1 中断

Which of the following activities (in common sense) in Unix does not involve interrupt?

- **A.** A call of `printf("hello world.\n");` in a C program.
- **B.** A call of `fsync(fd);` in a C program to flush the data cache of an opened file (represented by the file descriptor fd).
- **C.** Process scheduling.
- **D.** A call of `strlen(s);` in a C program to count the number of bytes of a null terminated string pointed to by s.

**正确答案：D**

---

## Q2 fork / execvp / PATH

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

---

## Q3 硬链接 / 软链接 / mv（填空）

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

---

## Q4 producer / consumer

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

- **A.** Suppose all are normal, the shell may print the following, then stop printing, and then recover the input prompt.

  ```
  0 1 2 3 4 5 6 7 8 9
  ```

- **B.** Replacing `num` with `1023` in line 18 of `myconsumer.c` will not create a shell crashing bug.
- **C.** Replacing `sizeof(buf)-1` with `1022` in line 13 of `myconsumer.c` will create a shell crashing bug.
- **D.** The second command will not be accepted by the shell, because after the first command, the shell text input is occupied by `myproducer`, which runs an infinite loop.

**正确答案：B**

---

## Q5 find + grep

哪条命令打印当前目录（含递归）下所有 C 程序中包含 `printf` 的行？

```
A. find . -name '*.c' `grep 'printf'`
B. find . -name '*.c' < grep 'printf'
C. grep 'printf' `find . -name '*.c'`
D. grep 'printf' | find . -name '*.c'
E. find . -name '*.c' > grep 'printf'
F. grep 'printf' > find . -name '*.c'
G. grep 'printf' < find . -name '*.c'
H. find . -name '*.c' | grep 'printf'
```

**正确答案：C**

---

## Q6 编译错误定位

哪一行会引起编译错误？

```c
1  #include <stdio.h>
2
3  void main(int argc,  char * const * argv) {
4      argv = NULL;
5      argv[0] = NULL;
6      argv[0][0] = 'c';
7  }
```

- **A.** Line 3
- **B.** Line 4
- **C.** Line 5
- **D.** Line 7
- **E.** Line 1
- **F.** Line 2
- **G.** Line 6

**正确答案：C**

---

## Q7 实时操作系统

哪个应用迫使操作系统从分时 OS 演进为实时 OS？

- **A.** Serial port communications.
- **B.** Power point presentation in a conference.
- **C.** Training of neural networks with training set data.
- **D.** SSH to remote computers.
- **E.** Piloting airplanes.
- **F.** Word processing.
- **G.** Browsing Internet.

**正确答案：E**
