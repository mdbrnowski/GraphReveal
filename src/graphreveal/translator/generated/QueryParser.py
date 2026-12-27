# Generated from QueryParser.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,34,87,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,1,0,1,0,1,0,1,1,1,1,1,1,5,1,25,8,1,10,1,12,1,28,
        9,1,1,2,1,2,1,2,5,2,33,8,2,10,2,12,2,36,9,2,1,3,1,3,1,3,1,3,1,3,
        1,3,1,3,1,3,1,3,3,3,47,8,3,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,
        4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,3,4,67,8,4,1,5,1,5,1,6,1,6,1,6,
        1,6,1,6,1,6,1,6,1,6,1,6,1,6,3,6,81,8,6,1,7,1,7,1,8,1,8,1,8,0,0,9,
        0,2,4,6,8,10,12,14,16,0,4,1,0,15,18,1,0,8,13,3,0,21,21,26,26,28,
        30,4,0,19,20,22,25,27,27,31,34,89,0,18,1,0,0,0,2,21,1,0,0,0,4,29,
        1,0,0,0,6,46,1,0,0,0,8,66,1,0,0,0,10,68,1,0,0,0,12,80,1,0,0,0,14,
        82,1,0,0,0,16,84,1,0,0,0,18,19,3,2,1,0,19,20,5,0,0,1,20,1,1,0,0,
        0,21,26,3,4,2,0,22,23,5,4,0,0,23,25,3,4,2,0,24,22,1,0,0,0,25,28,
        1,0,0,0,26,24,1,0,0,0,26,27,1,0,0,0,27,3,1,0,0,0,28,26,1,0,0,0,29,
        34,3,6,3,0,30,31,5,3,0,0,31,33,3,6,3,0,32,30,1,0,0,0,33,36,1,0,0,
        0,34,32,1,0,0,0,34,35,1,0,0,0,35,5,1,0,0,0,36,34,1,0,0,0,37,47,3,
        8,4,0,38,47,3,12,6,0,39,47,3,16,8,0,40,41,5,7,0,0,41,47,3,6,3,0,
        42,43,5,5,0,0,43,44,3,2,1,0,44,45,5,6,0,0,45,47,1,0,0,0,46,37,1,
        0,0,0,46,38,1,0,0,0,46,39,1,0,0,0,46,40,1,0,0,0,46,42,1,0,0,0,47,
        7,1,0,0,0,48,49,5,2,0,0,49,67,3,10,5,0,50,51,5,10,0,0,51,52,5,2,
        0,0,52,67,3,10,5,0,53,54,5,11,0,0,54,55,5,2,0,0,55,67,3,10,5,0,56,
        57,5,12,0,0,57,58,5,2,0,0,58,67,3,10,5,0,59,60,5,13,0,0,60,61,5,
        2,0,0,61,67,3,10,5,0,62,63,5,2,0,0,63,64,5,14,0,0,64,65,5,2,0,0,
        65,67,3,10,5,0,66,48,1,0,0,0,66,50,1,0,0,0,66,53,1,0,0,0,66,56,1,
        0,0,0,66,59,1,0,0,0,66,62,1,0,0,0,67,9,1,0,0,0,68,69,7,0,0,0,69,
        11,1,0,0,0,70,71,3,14,7,0,71,72,7,1,0,0,72,73,5,2,0,0,73,81,1,0,
        0,0,74,75,3,14,7,0,75,76,5,8,0,0,76,77,5,2,0,0,77,78,5,14,0,0,78,
        79,5,2,0,0,79,81,1,0,0,0,80,70,1,0,0,0,80,74,1,0,0,0,81,13,1,0,0,
        0,82,83,7,2,0,0,83,15,1,0,0,0,84,85,7,3,0,0,85,17,1,0,0,0,5,26,34,
        46,66,80
    ]

class QueryParser ( Parser ):

    grammarFileName = "QueryParser.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "'|'", "'('", "')'", "<INVALID>", "'='", "'!='", "'<'", 
                     "'>'", "'<='", "'>='", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "'bipartite'", 
                     "'clique number'", "'complete'", "'connected'", "<INVALID>", 
                     "<INVALID>", "'genus'", "<INVALID>", "'independence number'", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "'planar'", 
                     "'regular'", "'tree'" ]

    symbolicNames = [ "<INVALID>", "WHITESPACE", "INTEGER", "AND", "OR", 
                      "LPAREN", "RPAREN", "NOT", "EQUAL", "NOT_EQUAL", "LESS", 
                      "GREATER", "LESS_OR_EQUAL", "GREATER_OR_EQUAL", "RANGE_OPERATOR", 
                      "VERTEX", "EDGE", "BLOCK", "COMPONENT", "ACYCLIC", 
                      "BIPARTITE", "CLIQUE_NUMBER", "COMPLETE", "CONNECTED", 
                      "CUBIC", "EULERIAN", "GENUS", "HAMILTONIAN", "INDEPENDENCE_NUMBER", 
                      "MAX_DEGREE", "MIN_DEGREE", "NO_ISOLATED_V", "PLANAR", 
                      "REGULAR", "TREE" ]

    RULE_query = 0
    RULE_orExpr = 1
    RULE_andExpr = 2
    RULE_expr = 3
    RULE_entityProperty = 4
    RULE_entity = 5
    RULE_parameterProperty = 6
    RULE_parameter = 7
    RULE_boolProperty = 8

    ruleNames =  [ "query", "orExpr", "andExpr", "expr", "entityProperty", 
                   "entity", "parameterProperty", "parameter", "boolProperty" ]

    EOF = Token.EOF
    WHITESPACE=1
    INTEGER=2
    AND=3
    OR=4
    LPAREN=5
    RPAREN=6
    NOT=7
    EQUAL=8
    NOT_EQUAL=9
    LESS=10
    GREATER=11
    LESS_OR_EQUAL=12
    GREATER_OR_EQUAL=13
    RANGE_OPERATOR=14
    VERTEX=15
    EDGE=16
    BLOCK=17
    COMPONENT=18
    ACYCLIC=19
    BIPARTITE=20
    CLIQUE_NUMBER=21
    COMPLETE=22
    CONNECTED=23
    CUBIC=24
    EULERIAN=25
    GENUS=26
    HAMILTONIAN=27
    INDEPENDENCE_NUMBER=28
    MAX_DEGREE=29
    MIN_DEGREE=30
    NO_ISOLATED_V=31
    PLANAR=32
    REGULAR=33
    TREE=34

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class QueryContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def orExpr(self):
            return self.getTypedRuleContext(QueryParser.OrExprContext,0)


        def EOF(self):
            return self.getToken(QueryParser.EOF, 0)

        def getRuleIndex(self):
            return QueryParser.RULE_query

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitQuery" ):
                return visitor.visitQuery(self)
            else:
                return visitor.visitChildren(self)




    def query(self):

        localctx = QueryParser.QueryContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_query)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 18
            self.orExpr()
            self.state = 19
            self.match(QueryParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class OrExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def andExpr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QueryParser.AndExprContext)
            else:
                return self.getTypedRuleContext(QueryParser.AndExprContext,i)


        def OR(self, i:int=None):
            if i is None:
                return self.getTokens(QueryParser.OR)
            else:
                return self.getToken(QueryParser.OR, i)

        def getRuleIndex(self):
            return QueryParser.RULE_orExpr

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOrExpr" ):
                return visitor.visitOrExpr(self)
            else:
                return visitor.visitChildren(self)




    def orExpr(self):

        localctx = QueryParser.OrExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_orExpr)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 21
            self.andExpr()
            self.state = 26
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==4:
                self.state = 22
                self.match(QueryParser.OR)
                self.state = 23
                self.andExpr()
                self.state = 28
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AndExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QueryParser.ExprContext)
            else:
                return self.getTypedRuleContext(QueryParser.ExprContext,i)


        def AND(self, i:int=None):
            if i is None:
                return self.getTokens(QueryParser.AND)
            else:
                return self.getToken(QueryParser.AND, i)

        def getRuleIndex(self):
            return QueryParser.RULE_andExpr

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAndExpr" ):
                return visitor.visitAndExpr(self)
            else:
                return visitor.visitChildren(self)




    def andExpr(self):

        localctx = QueryParser.AndExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_andExpr)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 29
            self.expr()
            self.state = 34
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==3:
                self.state = 30
                self.match(QueryParser.AND)
                self.state = 31
                self.expr()
                self.state = 36
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return QueryParser.RULE_expr

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class SimpleExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a QueryParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def entityProperty(self):
            return self.getTypedRuleContext(QueryParser.EntityPropertyContext,0)

        def parameterProperty(self):
            return self.getTypedRuleContext(QueryParser.ParameterPropertyContext,0)

        def boolProperty(self):
            return self.getTypedRuleContext(QueryParser.BoolPropertyContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSimpleExpr" ):
                return visitor.visitSimpleExpr(self)
            else:
                return visitor.visitChildren(self)


    class NotExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a QueryParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def NOT(self):
            return self.getToken(QueryParser.NOT, 0)
        def expr(self):
            return self.getTypedRuleContext(QueryParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNotExpr" ):
                return visitor.visitNotExpr(self)
            else:
                return visitor.visitChildren(self)


    class ParenExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a QueryParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def LPAREN(self):
            return self.getToken(QueryParser.LPAREN, 0)
        def orExpr(self):
            return self.getTypedRuleContext(QueryParser.OrExprContext,0)

        def RPAREN(self):
            return self.getToken(QueryParser.RPAREN, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParenExpr" ):
                return visitor.visitParenExpr(self)
            else:
                return visitor.visitChildren(self)



    def expr(self):

        localctx = QueryParser.ExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_expr)
        try:
            self.state = 46
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [2, 10, 11, 12, 13]:
                localctx = QueryParser.SimpleExprContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 37
                self.entityProperty()
                pass
            elif token in [21, 26, 28, 29, 30]:
                localctx = QueryParser.SimpleExprContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 38
                self.parameterProperty()
                pass
            elif token in [19, 20, 22, 23, 24, 25, 27, 31, 32, 33, 34]:
                localctx = QueryParser.SimpleExprContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 39
                self.boolProperty()
                pass
            elif token in [7]:
                localctx = QueryParser.NotExprContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 40
                self.match(QueryParser.NOT)
                self.state = 41
                self.expr()
                pass
            elif token in [5]:
                localctx = QueryParser.ParenExprContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 42
                self.match(QueryParser.LPAREN)
                self.state = 43
                self.orExpr()
                self.state = 44
                self.match(QueryParser.RPAREN)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class EntityPropertyContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return QueryParser.RULE_entityProperty

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class NumEntityPropertyContext(EntityPropertyContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a QueryParser.EntityPropertyContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def INTEGER(self):
            return self.getToken(QueryParser.INTEGER, 0)
        def entity(self):
            return self.getTypedRuleContext(QueryParser.EntityContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNumEntityProperty" ):
                return visitor.visitNumEntityProperty(self)
            else:
                return visitor.visitChildren(self)


    class HalfOpenRangeContext(EntityPropertyContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a QueryParser.EntityPropertyContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def INTEGER(self):
            return self.getToken(QueryParser.INTEGER, 0)
        def entity(self):
            return self.getTypedRuleContext(QueryParser.EntityContext,0)

        def LESS(self):
            return self.getToken(QueryParser.LESS, 0)
        def GREATER(self):
            return self.getToken(QueryParser.GREATER, 0)
        def LESS_OR_EQUAL(self):
            return self.getToken(QueryParser.LESS_OR_EQUAL, 0)
        def GREATER_OR_EQUAL(self):
            return self.getToken(QueryParser.GREATER_OR_EQUAL, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitHalfOpenRange" ):
                return visitor.visitHalfOpenRange(self)
            else:
                return visitor.visitChildren(self)


    class ClosedRangeContext(EntityPropertyContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a QueryParser.EntityPropertyContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def INTEGER(self, i:int=None):
            if i is None:
                return self.getTokens(QueryParser.INTEGER)
            else:
                return self.getToken(QueryParser.INTEGER, i)
        def RANGE_OPERATOR(self):
            return self.getToken(QueryParser.RANGE_OPERATOR, 0)
        def entity(self):
            return self.getTypedRuleContext(QueryParser.EntityContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitClosedRange" ):
                return visitor.visitClosedRange(self)
            else:
                return visitor.visitChildren(self)



    def entityProperty(self):

        localctx = QueryParser.EntityPropertyContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_entityProperty)
        try:
            self.state = 66
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,3,self._ctx)
            if la_ == 1:
                localctx = QueryParser.NumEntityPropertyContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 48
                self.match(QueryParser.INTEGER)
                self.state = 49
                self.entity()
                pass

            elif la_ == 2:
                localctx = QueryParser.HalfOpenRangeContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 50
                localctx.op = self.match(QueryParser.LESS)
                self.state = 51
                self.match(QueryParser.INTEGER)
                self.state = 52
                self.entity()
                pass

            elif la_ == 3:
                localctx = QueryParser.HalfOpenRangeContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 53
                localctx.op = self.match(QueryParser.GREATER)
                self.state = 54
                self.match(QueryParser.INTEGER)
                self.state = 55
                self.entity()
                pass

            elif la_ == 4:
                localctx = QueryParser.HalfOpenRangeContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 56
                localctx.op = self.match(QueryParser.LESS_OR_EQUAL)
                self.state = 57
                self.match(QueryParser.INTEGER)
                self.state = 58
                self.entity()
                pass

            elif la_ == 5:
                localctx = QueryParser.HalfOpenRangeContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 59
                localctx.op = self.match(QueryParser.GREATER_OR_EQUAL)
                self.state = 60
                self.match(QueryParser.INTEGER)
                self.state = 61
                self.entity()
                pass

            elif la_ == 6:
                localctx = QueryParser.ClosedRangeContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 62
                self.match(QueryParser.INTEGER)
                self.state = 63
                self.match(QueryParser.RANGE_OPERATOR)
                self.state = 64
                self.match(QueryParser.INTEGER)
                self.state = 65
                self.entity()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class EntityContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def VERTEX(self):
            return self.getToken(QueryParser.VERTEX, 0)

        def EDGE(self):
            return self.getToken(QueryParser.EDGE, 0)

        def BLOCK(self):
            return self.getToken(QueryParser.BLOCK, 0)

        def COMPONENT(self):
            return self.getToken(QueryParser.COMPONENT, 0)

        def getRuleIndex(self):
            return QueryParser.RULE_entity

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEntity" ):
                return visitor.visitEntity(self)
            else:
                return visitor.visitChildren(self)




    def entity(self):

        localctx = QueryParser.EntityContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_entity)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 68
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 491520) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ParameterPropertyContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return QueryParser.RULE_parameterProperty

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class ParameterComparisonContext(ParameterPropertyContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a QueryParser.ParameterPropertyContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def parameter(self):
            return self.getTypedRuleContext(QueryParser.ParameterContext,0)

        def INTEGER(self):
            return self.getToken(QueryParser.INTEGER, 0)
        def EQUAL(self):
            return self.getToken(QueryParser.EQUAL, 0)
        def NOT_EQUAL(self):
            return self.getToken(QueryParser.NOT_EQUAL, 0)
        def LESS(self):
            return self.getToken(QueryParser.LESS, 0)
        def GREATER(self):
            return self.getToken(QueryParser.GREATER, 0)
        def LESS_OR_EQUAL(self):
            return self.getToken(QueryParser.LESS_OR_EQUAL, 0)
        def GREATER_OR_EQUAL(self):
            return self.getToken(QueryParser.GREATER_OR_EQUAL, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParameterComparison" ):
                return visitor.visitParameterComparison(self)
            else:
                return visitor.visitChildren(self)


    class ParameterRangeContext(ParameterPropertyContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a QueryParser.ParameterPropertyContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def parameter(self):
            return self.getTypedRuleContext(QueryParser.ParameterContext,0)

        def EQUAL(self):
            return self.getToken(QueryParser.EQUAL, 0)
        def INTEGER(self, i:int=None):
            if i is None:
                return self.getTokens(QueryParser.INTEGER)
            else:
                return self.getToken(QueryParser.INTEGER, i)
        def RANGE_OPERATOR(self):
            return self.getToken(QueryParser.RANGE_OPERATOR, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParameterRange" ):
                return visitor.visitParameterRange(self)
            else:
                return visitor.visitChildren(self)



    def parameterProperty(self):

        localctx = QueryParser.ParameterPropertyContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_parameterProperty)
        self._la = 0 # Token type
        try:
            self.state = 80
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,4,self._ctx)
            if la_ == 1:
                localctx = QueryParser.ParameterComparisonContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 70
                self.parameter()
                self.state = 71
                localctx.op = self._input.LT(1)
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 16128) != 0)):
                    localctx.op = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 72
                self.match(QueryParser.INTEGER)
                pass

            elif la_ == 2:
                localctx = QueryParser.ParameterRangeContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 74
                self.parameter()
                self.state = 75
                self.match(QueryParser.EQUAL)
                self.state = 76
                self.match(QueryParser.INTEGER)
                self.state = 77
                self.match(QueryParser.RANGE_OPERATOR)
                self.state = 78
                self.match(QueryParser.INTEGER)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ParameterContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CLIQUE_NUMBER(self):
            return self.getToken(QueryParser.CLIQUE_NUMBER, 0)

        def GENUS(self):
            return self.getToken(QueryParser.GENUS, 0)

        def INDEPENDENCE_NUMBER(self):
            return self.getToken(QueryParser.INDEPENDENCE_NUMBER, 0)

        def MAX_DEGREE(self):
            return self.getToken(QueryParser.MAX_DEGREE, 0)

        def MIN_DEGREE(self):
            return self.getToken(QueryParser.MIN_DEGREE, 0)

        def getRuleIndex(self):
            return QueryParser.RULE_parameter

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParameter" ):
                return visitor.visitParameter(self)
            else:
                return visitor.visitChildren(self)




    def parameter(self):

        localctx = QueryParser.ParameterContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_parameter)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 82
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 1948254208) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BoolPropertyContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ACYCLIC(self):
            return self.getToken(QueryParser.ACYCLIC, 0)

        def BIPARTITE(self):
            return self.getToken(QueryParser.BIPARTITE, 0)

        def COMPLETE(self):
            return self.getToken(QueryParser.COMPLETE, 0)

        def CONNECTED(self):
            return self.getToken(QueryParser.CONNECTED, 0)

        def CUBIC(self):
            return self.getToken(QueryParser.CUBIC, 0)

        def EULERIAN(self):
            return self.getToken(QueryParser.EULERIAN, 0)

        def HAMILTONIAN(self):
            return self.getToken(QueryParser.HAMILTONIAN, 0)

        def NO_ISOLATED_V(self):
            return self.getToken(QueryParser.NO_ISOLATED_V, 0)

        def PLANAR(self):
            return self.getToken(QueryParser.PLANAR, 0)

        def REGULAR(self):
            return self.getToken(QueryParser.REGULAR, 0)

        def TREE(self):
            return self.getToken(QueryParser.TREE, 0)

        def getRuleIndex(self):
            return QueryParser.RULE_boolProperty

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBoolProperty" ):
                return visitor.visitBoolProperty(self)
            else:
                return visitor.visitChildren(self)




    def boolProperty(self):

        localctx = QueryParser.BoolPropertyContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_boolProperty)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 84
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 32410959872) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





