
#include <stdio.h>
#include <string.h>

int main()
{
    int battery = 100;
    int position = 0;
    char command[30];

    while (1)
    {
        if (scanf("%29s", command) != 1)
            break;

        if (strcmp(command, "FORWARD") == 0)
        {
            if (battery >= 10)
            {
                position++;
                battery -= 10;
                printf("MOVED|%d|%d\n", position, battery);
            }
            else
                printf("LOW_BATTERY|%d|%d\n", position, battery);
        }

        else if (strcmp(command, "BACKWARD") == 0)
        {
            if (battery >= 10)
            {
                position--;
                battery -= 10;
                printf("MOVED|%d|%d\n", position, battery);
            }
            else
                printf("LOW_BATTERY|%d|%d\n", position, battery);
        }

        else if (strcmp(command, "STATUS") == 0)
        {
            printf("STATUS|%d|%d\n", position, battery);
        }

        else if (strcmp(command, "CHARGE") == 0)
        {
            battery = 100;
            printf("CHARGED|%d|%d\n", position, battery);
        }

        else if (strcmp(command, "EXIT") == 0)
        {
            printf("SHUTDOWN\n");
            break;
        }

        else
        {
            printf("INVALID_COMMAND\n");
        }

        fflush(stdout);
    }

    return 0;
}
