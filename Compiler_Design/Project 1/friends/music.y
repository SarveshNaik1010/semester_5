%{
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

extern int yylex();
extern int yyparse();
extern FILE *yyin;

void yyerror(const char *s) {
    fprintf(stderr, "Parse error: %s\n", s);
}

%}

%union {
    char *str;
}

%token <str> NOTE REST CHORD TIME_SIG KEY_SIG DYNAMICS ARTICULATION
%token <str> PITCH DURATION

%type <str> note rest chord element sequence note_list

%%

score: sequence
     {
         printf("\n=== Parsing completed successfully ===\n");
     }
     ;

sequence: element
        | sequence element
        ;

element: note
       | rest
       | chord
       | TIME_SIG DURATION
       {
           printf("Time Signature: %s\n", $2);
           free($2);
       }
       | KEY_SIG PITCH
       {
           printf("Key Signature: %s\n", $2);
           free($2);
       }
       | DYNAMICS PITCH
       {
           printf("Dynamics: %s\n", $2);
           free($2);
       }
       | ARTICULATION PITCH
       {
           printf("Articulation: %s\n", $2);
           free($2);
       }
       ;

note: NOTE PITCH DURATION
    {
        printf("Note: Pitch=%s, Duration=%s\n", $2, $3);
        free($2);
        free($3);
    }
    ;

rest: REST DURATION
    {
        printf("Rest: Duration=%s\n", $2);
        free($2);
    }
    ;

chord: CHORD '[' note_list ']'
     {
        printf("Chord: End\n");
     }
     ;

note_list: note
         {
             printf("Chord: Begin\n");
         }
         | note_list note
         ;

%%

int main(int argc, char **argv) {
    if (argc > 1) {
        FILE *file = fopen(argv[1], "r");
        if (!file) { 
            perror("File open failed"); 
            return 1; 
        }
        yyin = file;
    }
    
    printf("=== Music Score Language Parser ===\n\n");
    yyparse();
    
    return 0;
}