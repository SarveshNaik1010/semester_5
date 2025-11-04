%{
#include "music.tab.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

extern YYSTYPE yylval;

%}

%%

[ \t\r\n]+               ;

"Note"                   { return NOTE; }
"Rest"                   { return REST; }
"Chord"                  { return CHORD; }
"TimeSig"                { return TIME_SIG; }
"KeySig"                 { return KEY_SIG; }
"Dynamics"               { return DYNAMICS; }
"Articulation"           { return ARTICULATION; }

[A-Ga-g][#b]?            { yylval.str = strdup(yytext); return PITCH; }

[0-9]+"/"[0-9]+          { yylval.str = strdup(yytext); return DURATION; }
[0-9]+                   { yylval.str = strdup(yytext); return DURATION; }

"["                      { return '['; }
"]"                      { return ']'; }

.                        { printf("Unknown character: %s\n", yytext); }

%%

int yywrap() {
    return 1;
}