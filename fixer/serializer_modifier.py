from antlr4 import *
from antlr4.tree.Trees import Trees
from .JavaLexer import JavaLexer
from .JavaParser import JavaParser
from .JavaParserListener import JavaParserListener
from .utils import xdir

import os

class JavaSerializerModifierListener(JavaParserListener):
    """
    Listener que modifica catch blocks agregando prints con contexto
    """
    
    def __init__(self, rewriter, current_file=None):
        self.rewriter = rewriter
        self.modified = False
        self.current_file = os.path.abspath(current_file) if current_file else None

        self.rewriter.add_import = False

    def enterClassDeclaration(self, ctx: JavaParser.ClassDeclarationContext):
        if isinstance(ctx.parentCtx, JavaParser.TypeDeclarationContext) and ctx.typeList():
            type_list = ctx.typeList()[0].typeType()
            commas_list = ctx.typeList()[0].COMMA()
            serializable = None

            for i, t in enumerate(type_list):
                if "Serializable" in t.getText():
                    serializable = (i, t)
                    break

            if serializable:
                self.modified = True
                self.rewriter.deletions.append(range(serializable[1].start.tokenIndex, serializable[1].stop.tokenIndex + 1))

                if serializable[0] == 0:
                    if len(commas_list) > 0:
                        self.rewriter.deletions.append(range(commas_list[0].symbol.tokenIndex, commas_list[0].symbol.tokenIndex + 1))
                    
                else:
                    self.rewriter.deletions.append([commas_list[serializable[0] - 1].getSymbol().tokenIndex])

                if len(type_list) == 1:
                    self.rewriter.deletions.append([ctx.IMPLEMENTS().symbol.tokenIndex])

    def enterClassBodyDeclaration(self, ctx: JavaParser.ClassBodyDeclarationContext):
        if "longserialVersionUID" in ctx.getText():
            self.rewriter.deletions.append(range(ctx.start.tokenIndex, ctx.stop.tokenIndex + 1))