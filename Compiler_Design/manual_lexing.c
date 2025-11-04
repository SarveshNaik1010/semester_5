#include <stdio.h>
#include <string.h>
#include <stdlib.h>

const char KEYWORDS[10][20] = {
    "int", "float", "char", "if", "else",
    "while", "for", "return", "void", "double"
};

const char OPERATORS[20][20] = {
    "+", "-", "*", "/", "=", 
    "+=", "-=", "*=", "/=", "==", 
    "<", ">", "<=", ">="
};

const char DELIMITERS[6][20] = {
    ";", "{", "}", "(", ")", ","
};

int displayLexeme(char token[100]) {
    // 1. Check for KEYWORDS
    for (int i = 0; i < 10; i++) {
        if (strcmp(token, KEYWORDS[i]) == 0) {
            printf("KEYWORD = %s\n", token);
            return 0;
        }
    }

    // 2. Check for OPERATORS
    for (int i = 0; i < 20; i++) {
        if (strcmp(token, OPERATORS[i]) == 0) {
            printf("OPERATOR = %s\n", token);
            return 0;
        }
    }

    // 3. Check for DELIMITERS
    for (int i = 0; i < 6; i++) {  // only 6 delimiters
        if (strcmp(token, DELIMITERS[i]) == 0) {
            printf("DELIMITER = %s\n", token);
            return 0;
        }
    }

    // 4. Check for NUMBER
    if(atoi(token) != 0) {
        printf("NUMBER = %s\n", token);
        return 0;
    }

    // 5. If none of the above then IDENTIFIER
    printf("IDENTIFIER = %s\n", token);
    return 0;
}

int main() {
    char stmt[100];

    printf("Enter a C statement:\n");
    fgets(stmt, sizeof(stmt), stdin);

    // Tokenize the string using space
    char *token = strtok(stmt, " ");
    while (token != NULL) {
        // Remove trailing newline if present
        token[strcspn(token, "\n")] = 0;
        displayLexeme(token);
        token = strtok(NULL, " ");
    }

    return 0;
}
