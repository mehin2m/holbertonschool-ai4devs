#include <stdio.h>

int sum_array(int *arr, int size)
{
    int total = 0
    int i;

    for (i = 0; i < size; i++)
    {
        total += arr[i];
    }
    return (total);
}

int main(void)
{
    int nums[] = {1, 2, 3, 4};

    printf("%d\n", sum_array(nums, 4));
    return (0);
}
