%{
#include <stdio.h>
#include <string.h>

int lineNumber = 1;
%}

%%

"int"|"float"|"char"|"if"|"else"|"for"|"while"|"return"|"void"     { printf("Keyword: %s\n", yytext); }

"=="|"!="|"<="|">="|"<"|">"                                         { printf("Relational Operator: %s\n", yytext); }

"+"|"-"|"*"|"/"|"="                                                 { printf("Operator: %s\n", yytext); }

"(" | ")" | "{" | "}" | ";" | ","                                   { printf("Delimiter: %s\n", yytext); }

[0-9]+"."[0-9]+                                                     { printf("Float Constant: %s\n", yytext); }

[0-9]+                                                              { printf("Integer Constant: %s\n", yytext); }

\'[a-zA-Z0-9]\'                                                     { printf("Character Constant: %s\n", yytext); }

\"[^\"]*\"                                                          { printf("String Constant: %s\n", yytext); }

[a-zA-Z_][a-zA-Z0-9_]*                                              { printf("Identifier: %s\n", yytext); }

"//".*                                                              { /* Single line comment - ignore */ }

"/*"([^*]|\*+[^*/])*\*+"/"                                          { /* Multi-line comment - ignore */ }

\n                                                                  { lineNumber++; }

[ \t\r]+                                                            { /* ignore spaces */ }

.                                                                   { printf("Unknown Symbol: %s\n", yytext); }

%%

int main(int argc, char *argv[]) {
    if (argc > 1) {
        FILE *file = fopen(argv[1], "r");
        if (!file) {
            printf("Error opening file %s\n", argv[1]);
            return 1;
        }
        yyin = file;
    }
    yylex();
    printf("\nTotal Lines: %d\n", lineNumber);
    return 0;
}

int yywrap() { return 1; }   /* Needed for macOS (no libfl) */
