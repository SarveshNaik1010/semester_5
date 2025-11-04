%{
#include "recipe.tab.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>


extern int yylineno;
void yyerror(const char *s);


static char *strip_quotes(const char *q) {
   size_t len = strlen(q);
   if (len >= 2 && q[0] == '"' && q[len-1] == '"') {
       char *out = malloc(len-1);
       size_t oi = 0;
       for (size_t i = 1; i < len-1; ++i) {
           if (q[i] == '\\' && i+1 < len-1) {
               ++i;
               if (q[i] == 'n') out[oi++] = '\n';
               else if (q[i] == 't') out[oi++] = '\t';
               else out[oi++] = q[i];
           } else {
               out[oi++] = q[i];
           }
       }
       out[oi] = '\0';
       return out;
   } else {
       return strdup(q);
   }
}
%}


%%


[ \t\r]+      ;

[\n]+         { ++yylineno; }


"Recipe"      { return RECIPE; }
"Ingredients" { return INGREDIENTS; }
"Steps"       { return STEPS; }


\"([^\"\\]|\\.)*\" {
   yylval.sval = strip_quotes(yytext);
   return STRING;
}


[0-9]+(\.[0-9]+)? {
   yylval.dval = atof(yytext);
   return NUMBER;
}


":"           { return ':'; }


[a-zA-Z]+     {
   yylval.sval = strdup(yytext);
   return UNIT;
}


"#".*         { ++yylineno; }


.             { }


%%


int yywrap(void) { return 1; }
