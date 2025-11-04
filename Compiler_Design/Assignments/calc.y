%{
#include <stdio.h>
#include <stdlib.h>

int yylex(void);
void yyerror(const char *s);
%}

%token NUMBER

%left '+' '-'
%left '*' '/'
%left UMINUS

%%
input:
      /* empty */
    | input line
    ;

line:
      expr '\n'      { printf("Result = %d\n", $1); }
    | '\n'           /* skip empty lines */
    ;

expr:
      NUMBER
    | expr '+' expr   { $$ = $1 + $3; }
    | expr '-' expr   { $$ = $1 - $3; }
    | expr '*' expr   { $$ = $1 * $3; }
    | expr '/' expr   {
                        if ($3 == 0)
                            yyerror("Division by zero");
                        else
                            $$ = $1 / $3;
                      }
    | '(' expr ')'    { $$ = $2; }
    | '-' expr %prec UMINUS { $$ = -$2; }
    ;
%%

void yyerror(const char *s) {
    fprintf(stderr, "Error: %s\n", s);
}

int main() {
    printf("Simple Arithmetic Calculator\n");
    printf("Enter expressions (Ctrl+D to exit):\n");
    yyparse();
    return 0;
}
