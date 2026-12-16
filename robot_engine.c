
#include <stdio.h>

int battery = 100;
int position = 0;
int obstacle = 0;

void showStatus()
{
    printf("\n===== ROBOT STATUS =====\n");
    printf("Battery: %d%%\n", battery);
    printf("Position: %d\n", position);
    
    if (battery <= 20)
        printf("Status: LOW BATTERY\n");
    else
        printf("Status: READY\n");
}

void moveForward()
{
    if (battery <= 0)
    {
        printf("Robot battery is empty!\n");
        return;
    }

    if (obstacle == 1)
    {
        printf("Obstacle detected! Movement stopped.\n");
        return;
    }

    position++;
    battery -= 10;

    printf("Robot moved forward!\n");
}

void moveBackward()
{
    if (battery <= 0)
    {
        printf("Robot battery is empty!\n");
        return;
    }

    position--;
    battery -= 10;

    printf("Robot moved backward!\n");
}

void detectObstacle()
{
    printf("Enter obstacle status (1 = Yes, 0 = No): ");
    scanf("%d", &obstacle);

    if (obstacle == 1)
        printf("Obstacle detected!\n");
    else
        printf("Path is clear!\n");
}

int main()
{
    int choice;

    while (1)
    {
        printf("\n===== C ROBOT CONTROL ENGINE =====\n");
        printf("1. Move Forward\n");
        printf("2. Move Backward\n");
        printf("3. Detect Obstacle\n");
        printf("4. Show Robot Status\n");
        printf("5. Exit\n");

        printf("Enter choice: ");
        if (scanf("%d", &choice) != 1)
        {
            printf("Invalid input!\n");
            break;
        }

        switch (choice)
        {
            case 1:
                moveForward();
                break;

            case 2:
                moveBackward();
                break;

            case 3:
                detectObstacle();
                break;

            case 4:
                showStatus();
                break;

            case 5:
                printf("Robot engine stopped.\n");
                return 0;

            default:
                printf("Invalid choice!\n");
        }
    }

    return 0;
}
