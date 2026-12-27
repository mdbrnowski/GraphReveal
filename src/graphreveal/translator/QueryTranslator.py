# ruff: noqa: N999
from graphreveal.translator import QueryParser, QueryParserVisitor

BOOL_PROPERTY_MAP = {
    QueryParser.ACYCLIC: "acyclic = TRUE",
    QueryParser.BIPARTITE: "bipartite = TRUE",
    QueryParser.COMPLETE: "vertices * (vertices - 1) / 2 = edges",
    QueryParser.CONNECTED: "components = 1",
    QueryParser.CUBIC: "degree_min = 3 AND degree_max = 3",
    QueryParser.EULERIAN: "eulerian = TRUE",
    QueryParser.HAMILTONIAN: "hamiltonian = TRUE",
    QueryParser.NO_ISOLATED_V: "degree_min > 0",
    QueryParser.PLANAR: "genus = 0",
    QueryParser.REGULAR: "degree_max = degree_min",
    QueryParser.TREE: "acyclic = TRUE AND components = 1",
}

NUM_ENTITY_PROPERTY_MAP = {
    QueryParser.VERTEX: "vertices",
    QueryParser.EDGE: "edges",
    QueryParser.BLOCK: "blocks",
    QueryParser.COMPONENT: "components",
}

PARAMETER_MAP = {
    QueryParser.CLIQUE_NUMBER: "clique_number",
    QueryParser.GENUS: "genus",
    QueryParser.INDEPENDENCE_NUMBER: "independence_number",
    QueryParser.MAX_DEGREE: "degree_max",
    QueryParser.MIN_DEGREE: "degree_min",
}


class QueryTranslator(QueryParserVisitor):
    def visitQuery(self, ctx: QueryParser.QueryContext) -> str:
        return self.visit(ctx.orExpr())

    def visitOrExpr(self, ctx: QueryParser.OrExprContext) -> str:
        parts = [self.visit(and_expr_ctx) for and_expr_ctx in ctx.andExpr()]
        return " OR ".join(parts)

    def visitAndExpr(self, ctx: QueryParser.AndExprContext) -> str:
        parts = [self.visit(expr_ctx) for expr_ctx in ctx.expr()]
        return " AND ".join(parts)

    def visitSimpleExpr(self, ctx: QueryParser.SimpleExprContext):
        return self.visitChildren(ctx)

    def visitNotExpr(self, ctx: QueryParser.NotExprContext):
        return "NOT (" + self.visit(ctx.expr()) + ")"

    def visitParenExpr(self, ctx: QueryParser.ParenExprContext):
        return "(" + self.visit(ctx.orExpr()) + ")"

    def visitNumEntityProperty(self, ctx: QueryParser.NumEntityPropertyContext):
        num = ctx.INTEGER().getText()
        entity = self.visit(ctx.entity())
        return NUM_ENTITY_PROPERTY_MAP[entity] + " = " + num

    def visitHalfOpenRange(self, ctx: QueryParser.HalfOpenRangeContext):
        num = ctx.INTEGER().getText()
        entity = self.visit(ctx.entity())
        operator = {
            QueryParser.LESS: "<",
            QueryParser.GREATER: ">",
            QueryParser.LESS_OR_EQUAL: "<=",
            QueryParser.GREATER_OR_EQUAL: ">=",
        }[ctx.op.type]
        return NUM_ENTITY_PROPERTY_MAP[entity] + f" {operator} {num}"

    def visitClosedRange(self, ctx: QueryParser.ClosedRangeContext):
        num_1 = ctx.INTEGER(0).getText()
        num_2 = ctx.INTEGER(1).getText()
        entity = self.visit(ctx.entity())
        return NUM_ENTITY_PROPERTY_MAP[entity] + " BETWEEN " + num_1 + " AND " + num_2

    def visitEntity(self, ctx: QueryParser.EntityContext):
        return ctx.getChild(0).symbol.type

    def visitParameterComparison(self, ctx: QueryParser.ParameterComparisonContext):
        return f"{self.visit(ctx.parameter())} {ctx.op.text} {ctx.INTEGER()}"

    def visitParameterRange(self, ctx: QueryParser.ParameterRangeContext):
        num_1, num_2 = ctx.INTEGER()
        return f"{self.visit(ctx.parameter())} BETWEEN {num_1} AND {num_2}"

    def visitParameter(self, ctx: QueryParser.ParameterContext):
        return PARAMETER_MAP[ctx.getChild(0).symbol.type]

    def visitBoolProperty(self, ctx: QueryParser.BoolPropertyContext):
        return BOOL_PROPERTY_MAP[ctx.getChild(0).symbol.type]
