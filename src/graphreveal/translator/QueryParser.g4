// $antlr-format alignTrailingComments true, columnLimit 120, minEmptyLines 1, maxEmptyLinesToKeep 1
// $antlr-format reflowComments false, useTab false, allowShortRulesOnASingleLine false
// $antlr-format allowShortBlocksOnASingleLine true, alignSemicolons hanging, alignColons hanging

parser grammar QueryParser;

options {
    tokenVocab = QueryLexer;
}

query
    : orExpr EOF
    ;

orExpr
    : andExpr (OR andExpr)*
    ;

andExpr
    : expr (AND expr)*
    ;

expr
    : entityProperty       # simpleExpr
    | parameterProperty    # simpleExpr
    | boolProperty         # simpleExpr
    | NOT expr             # notExpr
    | LPAREN orExpr RPAREN # parenExpr
    ;

entityProperty
    : INTEGER entity                        # numEntityProperty
    | op = LESS INTEGER entity              # halfOpenRange
    | op = GREATER INTEGER entity           # halfOpenRange
    | op = LESS_OR_EQUAL INTEGER entity     # halfOpenRange
    | op = GREATER_OR_EQUAL INTEGER entity  # halfOpenRange
    | INTEGER RANGE_OPERATOR INTEGER entity # closedRange
    ;

entity
    : VERTEX
    | EDGE
    | BLOCK
    | COMPONENT
    ;

parameterProperty
    : parameter op = (EQUAL | NOT_EQUAL | LESS | GREATER | LESS_OR_EQUAL | GREATER_OR_EQUAL) INTEGER # parameterComparison
    | parameter EQUAL INTEGER RANGE_OPERATOR INTEGER                                                 # parameterRange
    ;

parameter
    : CLIQUE_NUMBER
    | GENUS
    | INDEPENDENCE_NUMBER
    | MAX_DEGREE
    | MIN_DEGREE
    ;

boolProperty
    : ACYCLIC
    | BIPARTITE
    | COMPLETE
    | CONNECTED
    | CUBIC
    | EULERIAN
    | HAMILTONIAN
    | NO_ISOLATED_V
    | PLANAR
    | REGULAR
    | TREE
    ;