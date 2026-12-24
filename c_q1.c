#include<stdio.h>
#include<unistd.h>
#include<sys/types.h>
int main()
{
printf("i am child process\n");
printf("process id  : %d\n",getpid());
printf("parent process id : %d\n",getppid());
return 0;
}
