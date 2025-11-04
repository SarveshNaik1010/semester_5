%{
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

extern int yylex(void);
extern int yylineno;
extern FILE *yyin;
void yyerror(const char *s);

typedef struct Ingredient {
    char *name;
    double qty;
    char *unit;
    struct Ingredient *next;
} Ingredient;

typedef struct Step {
    char *desc;
    struct Step *next;
} Step;

typedef struct Recipe {
    char *name;
    Ingredient *ingredients;
    Step *steps;
} Recipe;

Recipe *g_recipe = NULL;

static Ingredient *make_ingredient(char *name, double qty, char *unit) {
    Ingredient *ig = malloc(sizeof(Ingredient));
    ig->name = name;
    ig->qty = qty;
    ig->unit = unit;
    ig->next = NULL;
    return ig;
}

static void ingredient_append(Ingredient **head, Ingredient *node) {
    if (!*head) { *head = node; return; }
    Ingredient *p = *head;
    while (p->next) p = p->next;
    p->next = node;
}

static Step *make_step(char *desc) {
    Step *s = malloc(sizeof(Step));
    s->desc = desc;
    s->next = NULL;
    return s;
}

static void step_append(Step **head, Step *node) {
    if (!*head) { *head = node; return; }
    Step *p = *head;
    while (p->next) p = p->next;
    p->next = node;
}

static void print_recipe_json(Recipe *r) {
    printf("{\n");
    printf("  \"name\": \"%s\",\n", r->name ? r->name : "");
    
    printf("  \"ingredients\": [\n");
    Ingredient *ig = r->ingredients;
    while (ig) {
        printf("    {\n");
        printf("      \"name\": \"%s\",\n", ig->name ? ig->name : "");
        printf("      \"quantity\": %.2f,\n", ig->qty);
        printf("      \"unit\": \"%s\"\n", ig->unit ? ig->unit : "");
        printf("    }%s\n", ig->next ? "," : "");
        ig = ig->next;
    }
    printf("  ],\n");

    printf("  \"steps\": [\n");
    Step *st = r->steps;
    while (st) {
        printf("    \"%s\"%s\n", st->desc ? st->desc : "", st->next ? "," : "");
        st = st->next;
    }
    printf("  ]\n");

    printf("}\n");
}
%}

%union {
    char *sval;
    double dval;
}

%token RECIPE INGREDIENTS STEPS
%token <sval> STRING UNIT
%token <dval> NUMBER

%type <sval> string
%type <dval> number

%%

program:
    recipe
    ;

recipe:
    RECIPE string ingredients steps
    {
        if (!g_recipe) g_recipe = malloc(sizeof(Recipe));
        g_recipe->name = $2;
        print_recipe_json(g_recipe);
    }
    ;

ingredients:
    INGREDIENTS ingredient_list
    ;

ingredient_list:
    ingredient
    | ingredient_list ingredient
    ;

ingredient:
    string ':' number UNIT
    {
        if (!g_recipe) g_recipe = malloc(sizeof(Recipe));
        Ingredient *ig = make_ingredient($1, $3, $4);
        ingredient_append(&g_recipe->ingredients, ig);
    }
    ;

steps:
    STEPS step_list
    ;

step_list:
    step
    | step_list step
    ;

step:
    string
    {
        if (!g_recipe) g_recipe = malloc(sizeof(Recipe));
        Step *s = make_step($1);
        step_append(&g_recipe->steps, s);
    }
    ;

string:
    STRING { $$ = $1; }
    ;

number:
    NUMBER { $$ = $1; }
    ;

%%

void yyerror(const char *s) {
    fprintf(stderr, "Parse error at line %d: %s\n", yylineno, s);
}

int main(int argc, char **argv) {
    g_recipe = malloc(sizeof(Recipe));
    g_recipe->name = NULL;
    g_recipe->ingredients = NULL;
    g_recipe->steps = NULL;

    if (argc > 1) {
        FILE *f = fopen(argv[1], "r");
        if (!f) { perror("fopen"); return 1; }
        yyin = f;
    }

    return yyparse();
}
