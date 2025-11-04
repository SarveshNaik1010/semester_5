%{
#include <stdio.h>
#include <stdlib.h>

int yylex(void);
void yyerror(const char *s);
%}

%token WHILE ID NUM RELOP

%%
stmt:
      WHILE '(' cond ')' stmt
    | WHILE '(' cond ')' '{' stmtlist '}'
    | ID '=' expr ';'
    | ';'
    ;

stmtlist:
      stmt
    | stmtlist stmt
    ;

cond:
      ID RELOP ID
    | ID RELOP NUM
    | NUM RELOP ID
    ;

expr:
      ID
    | NUM
    | expr '+' expr
    | expr '-' expr
    | expr '*' expr
    | expr '/' expr
    ;

%%
void yyerror(const char *s) {
    printf("Invalid while statement.\n");
}

int main() {
    printf("Enter a while statement:\n");
    yyparse();
    printf("Valid while statement syntax.\n");
    return 0;
}
