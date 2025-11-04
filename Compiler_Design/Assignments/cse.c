#include <stdio.h>
#include <string.h>

struct expr {
    char op1[10];
    char op2[10];
    char opr[5];
    char res[10];
} st[20];

int main() {
    int n, i, j, k;
    printf("Enter number of expressions: ");
    scanf("%d", &n);

    for (i = 0; i < n; i++) {
        printf("Enter expression %d (format: result=operand1 operator operand2): ", i + 1);
        scanf("%s", st[i].res);
        getchar(); // remove '='
        scanf("%s %s %s", st[i].op1, st[i].opr, st[i].op2);
    }

    printf("\n--- Intermediate Code Before Optimization ---\n");
    for (i = 0; i < n; i++)
        printf("%s = %s %s %s\n", st[i].res, st[i].op1, st[i].opr, st[i].op2);

    // Perform Common Subexpression Elimination
    for (i = 0; i < n; i++) {
        for (j = i + 1; j < n; j++) {
            if (strcmp(st[i].op1, st[j].op1) == 0 &&
                strcmp(st[i].op2, st[j].op2) == 0 &&
                strcmp(st[i].opr, st[j].opr) == 0) {
                printf("\nEliminating common subexpression in: %s\n", st[j].res);
                strcpy(st[j].op1, st[i].res); // use previous result
                strcpy(st[j].opr, "=");
                strcpy(st[j].op2, "");
            }
        }
    }

    printf("\n--- Optimized Code After CSE ---\n");
    for (i = 0; i < n; i++) {
        if (strcmp(st[i].opr, "=") == 0)
            printf("%s = %s\n", st[i].res, st[i].op1);
        else
            printf("%s = %s %s %s\n", st[i].res, st[i].op1, st[i].opr, st[i].op2);
    }

    return 0;
}
