#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <ctype.h>

struct Quadruple {
    char op[5];
    char arg1[10];
    char arg2[10];
    char result[10];
} q[20];

int main() {
    int n, i;
    printf("Enter number of quadruples: ");
    scanf("%d", &n);

    printf("\nEnter quadruples in the form (op arg1 arg2 result):\n");
    for (i = 0; i < n; i++) {
        printf("Quadruple %d: ", i + 1);
        scanf("%s %s %s %s", q[i].op, q[i].arg1, q[i].arg2, q[i].result);
    }

    printf("\nBefore Constant Folding:\n");
    printf("---------------------------------\n");
    printf("op\targ1\targ2\tresult\n");
    printf("---------------------------------\n");
    for (i = 0; i < n; i++)
        printf("%s\t%s\t%s\t%s\n", q[i].op, q[i].arg1, q[i].arg2, q[i].result);

    // Perform Constant Folding
    for (i = 0; i < n; i++) {
        if (isdigit(q[i].arg1[0]) && isdigit(q[i].arg2[0])) {
            int a = atoi(q[i].arg1);
            int b = atoi(q[i].arg2);
            int res;

            if (strcmp(q[i].op, "+") == 0)
                res = a + b;
            else if (strcmp(q[i].op, "-") == 0)
                res = a - b;
            else if (strcmp(q[i].op, "*") == 0)
                res = a * b;
            else if (strcmp(q[i].op, "/") == 0)
                res = b != 0 ? a / b : 0;
            else
                continue;

            // Replace with folded result
            sprintf(q[i].arg1, "%d", res);
            strcpy(q[i].arg2, "-");
            strcpy(q[i].op, "=");
        }
    }

    printf("\nAfter Constant Folding:\n");
    printf("---------------------------------\n");
    printf("op\targ1\targ2\tresult\n");
    printf("---------------------------------\n");
    for (i = 0; i < n; i++)
        printf("%s\t%s\t%s\t%s\n", q[i].op, q[i].arg1, q[i].arg2, q[i].result);

    return 0;
}
