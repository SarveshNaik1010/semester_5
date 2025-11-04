%{
#include <stdio.h>
%}

%%
[ \t\n]+           ;                /* Ignore whitespace */
[a-zA-Z]+          { printf("Word: %s\n", yytext); }
.                  { printf("Other: %s\n", yytext); }
%%

int main() {
    yylex();
    return 0;
}

int yywrap() {
    return 1;
}
