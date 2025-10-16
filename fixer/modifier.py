from antlr4 import *
from antlr4.tree.Trees import Trees
from .JavaLexer import JavaLexer
from .JavaParser import JavaParser
from .JavaParserListener import JavaParserListener
from .catch_modifier import JavaCatchModifierListener
from .serializer_modifier import JavaSerializerModifierListener

import os

class TokenStreamRewriter:
    """
    Reescribe el stream de tokens para generar código modificado
    """
    
    def __init__(self, token_stream):
        self.token_stream = token_stream
        self.insertions = {}
        self.replacements = {}
        self.deletions = []
        
        self.add_import = True
        self.import_pos = -1
    
    def insertAfter(self, token_index, text):
        """Inserta texto después del token especificado"""
        if isinstance(token_index, Token):
            token_index = token_index.tokenIndex
        
        if token_index not in self.insertions:
            self.insertions[token_index] = []
        self.insertions[token_index].append(text)
    
    def replace(self, start_index, stop_index, text):
        """Reemplaza rango de tokens con texto"""
        if isinstance(start_index, Token):
            start_index = start_index.tokenIndex
        if isinstance(stop_index, Token):
            stop_index = stop_index.tokenIndex
            
        self.replacements[(start_index, stop_index)] = text
    
    def getText(self):
        """Genera el texto final con todas las modificaciones"""
        result = []
        tokens = self.token_stream.tokens
        i = 0

        if self.add_import and self.import_pos == -1:
            result.append("import lombok.extern.slf4j.Slf4j;")
            self.add_import = False

        while i < len(tokens):
            token = tokens[i]

            if self.add_import and self.import_pos == i:
                result.append("import lombok.extern.slf4j.Slf4j;")
                self.add_import = False

            # ignore end of file
            if token.type == Token.EOF:
                i += 1
                continue

            # Verificar si hay reemplazos que comienzan en este token
            replacement_found = False
            for (start, stop), replacement_text in self.replacements.items():
                if start == i:
                    result.append(replacement_text)
                    i = stop + 1
                    replacement_found = True
                    break
            
            if replacement_found:
                continue

            # Si el token no está marcado para eliminación, agregarlo
            if not any([True for r in self.deletions if i in r]):
                result.append(token.text)

            # Verificar si hay inserciones después de este token
            if i in self.insertions:
                for insertion in self.insertions[i]:
                    result.append(insertion)
            
            i += 1
        
        return ''.join(result)
    
def modify_java_with_antlr(java_code, current_file=None):
    input_stream = InputStream(java_code)
    lexer = JavaLexer(input_stream)
    token_stream = CommonTokenStream(lexer)
    parser = JavaParser(token_stream)
    tree = parser.compilationUnit()
    
    # 6. Crear y usar listener modificador
    walker = ParseTreeWalker()
    
    listener = JavaCatchModifierListener(TokenStreamRewriter(token_stream), current_file=current_file)
    modified_code = java_code

    walker.walk(listener, tree)
    
    if listener.modified:
        modified_code = listener.rewriter.getText()

        input_stream = InputStream(modified_code)
        lexer = JavaLexer(input_stream)
        token_stream = CommonTokenStream(lexer)
        parser = JavaParser(token_stream)
        tree = parser.compilationUnit()

    parent_dir = os.path.basename(os.path.dirname(current_file))
    
    if parent_dir == "security":
        listener = JavaSerializerModifierListener(TokenStreamRewriter(token_stream), current_file=current_file)
        walker.walk(listener, tree)

        if listener.modified:
            modified_code = listener.rewriter.getText()

    return modified_code, listener.modified
