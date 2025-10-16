from antlr4 import *
from antlr4.tree.Trees import Trees
from .JavaLexer import JavaLexer
from .JavaParser import JavaParser
from .JavaParserListener import JavaParserListener

import os

class JavaCatchModifierListener(JavaParserListener):
    """
    Listener que modifica catch blocks agregando prints con contexto
    """
    
    def __init__(self, rewriter, current_file=None):
        self.rewriter = rewriter
        self.current_class = None
        self.current_method = None
        self.catch_count = 0
        self.modified = False
        self.class_stack = []
        self.is_first_import = True
        self.current_file = current_file

    def push_class(self, class_name):
        self.class_stack.append(class_name)

    def pop_class(self):
        self.class_stack.pop()

    def current_class_name(self):
        return self.class_stack[-1] if self.class_stack else "UnknownClass"

    def enterPackageDeclaration(self, ctx):
        self.rewriter.import_pos = ctx.stop.tokenIndex + 1
        return super().enterPackageDeclaration(ctx)

    def enterImportDeclaration(self, ctx):
        if ctx.qualifiedName().getText() == "lombok.extern.slf4j.Slf4j":
            self.rewriter.add_import = False
        
        if self.is_first_import:
            self.rewriter.import_pos = ctx.start.tokenIndex

        self.is_first_import = False
        return super().enterImportDeclaration(ctx)

    def _add_notation(self, ctx):
        if isinstance(ctx.parentCtx, JavaParser.TypeDeclarationContext):
            mod_list = ctx.parentCtx.classOrInterfaceModifier()

            if mod_list:
                class_start = min(map(lambda x: x.start.tokenIndex, mod_list)) - 1
            elif isinstance(ctx, JavaParser.ClassDeclarationContext):
                class_start = ctx.CLASS().symbol.tokenIndex - 1
            elif isinstance(ctx, JavaParser.EnumDeclarationContext):
                class_start = ctx.ENUM().symbol.tokenIndex - 1
            else:
                raise Exception("Unexpected context type for adding notation")

            if "@Slf4j" not in map(lambda x: x.getText(), mod_list):
                self.rewriter.insertAfter(class_start, f"@Slf4j\n")

    def enterClassDeclaration(self, ctx: JavaParser.ClassDeclarationContext):
        self._add_notation(ctx)
        self.push_class(ctx.identifier().getText())
    
    def exitClassDeclaration(self, ctx: JavaParser.ClassDeclarationContext):
        self.pop_class()

    def enterEnumDeclaration(self, ctx: JavaParser.EnumDeclarationContext):
        self._add_notation(ctx)
        self.push_class(ctx.identifier().getText())

    def exitEnumDeclaration(self, ctx: JavaParser.EnumDeclarationContext):
        self.pop_class()
        return super().exitEnumDeclaration(ctx)
    
    def enterMethodDeclaration(self, ctx: JavaParser.MethodDeclarationContext):
        self.current_method = ctx.identifier().getText()
    
    def exitMethodDeclaration(self, ctx: JavaParser.MethodDeclarationContext):
        self.current_method = None

    def enterCatchClause(self, ctx: JavaParser.CatchClauseContext):
        self.catch_count += 1
        
        # Obtener información del contexto
        class_name = self.current_class_name()
        method_name = self.current_method or "static"
        
        err_var = ctx.identifier().getText()
        log = f'log.error("Catch in {class_name}.{method_name}", {err_var});'

        block = ctx.block()
        if block:
            self.modified = True
            
            # Insertar log al inicio del bloque
            self.rewriter.insertAfter(block.start.tokenIndex, log)

            # Remove all prints inside of catch
            for stmt in block.blockStatement():
                stmt_str = stmt.getText()
                
                if "println" in stmt_str or "printStackTrace" in stmt_str or ".error(" in stmt_str:
                    if stmt.statement().statementExpression is not None:
                        for i in stmt.children:
                            self.rewriter.deletions.append(range(i.start.tokenIndex, i.stop.tokenIndex + 1))
                    else:
                        print(f"Complex print statement detected: {self.current_file} in {class_name}.{method_name}")