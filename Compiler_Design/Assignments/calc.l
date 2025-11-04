%{
#include "y.tab.h"
%}

%option noyywrap

%%
[0-9]+          { yylval = atoi(yytext); return NUMBER; }
[ \t]+          ;      /* ignore spaces and tabs */
\n              { return '\n'; }   /* send newline to YACC */
[\+\-\*\/\(\)]  { return yytext[0]; }
.               { printf("Invalid character: %s\n", yytext); }
%%
