import ast
import re
from typing import Dict, List, Tuple
from dataclasses import dataclass

@dataclass
class CodeIssue:
    line: int
    severity: str
    category: str
    message: str
    suggestion: str

class CodeAnalyzer:
    def __init__(self):
        self.issues = []
        self.metrics = {}
        
    def analyze_code(self, code: str, filename: str = "code.py") -> Dict:
        self.issues = []
        self.metrics = {
            'total_lines': 0,
            'code_lines': 0,
            'nested_loops': 0,
            'recursive_calls': 0,
            'list_comprehensions': 0,
            'inefficient_loops': 0,
            'string_concatenations': 0,
            'global_variables': 0,
            'complexity_score': 0
        }
        
        try:
            tree = ast.parse(code)
            self._analyze_ast(tree)
            self._calculate_metrics(code)
            self._analyze_patterns(code)
        except SyntaxError as e:
            self.issues.append(CodeIssue(
                line=e.lineno or 0,
                severity="error",
                category="Syntax",
                message=f"Syntax error: {e.msg}",
                suggestion="Fix syntax errors before analysis"
            ))
        
        return {
            'metrics': self.metrics,
            'issues': self.issues,
            'carbon_score': self._calculate_carbon_score()
        }
    
    def _analyze_ast(self, tree):
        for node in ast.walk(tree):
            if isinstance(node, ast.For):
                self._check_nested_loops(node)
            elif isinstance(node, ast.While):
                self._check_while_loop(node)
            elif isinstance(node, ast.FunctionDef):
                self._check_function(node)
            elif isinstance(node, ast.ListComp):
                self.metrics['list_comprehensions'] += 1
            elif isinstance(node, ast.Global):
                self.metrics['global_variables'] += 1
                self.issues.append(CodeIssue(
                    line=node.lineno,
                    severity="medium",
                    category="Memory",
                    message="Global variable usage detected",
                    suggestion="Use function parameters or class attributes instead"
                ))
    
    def _check_nested_loops(self, node, depth=0):
        depth += 1
        if depth > 1:
            self.metrics['nested_loops'] += 1
            if depth >= 3:
                self.issues.append(CodeIssue(
                    line=node.lineno,
                    severity="high",
                    category="Performance",
                    message=f"Deeply nested loop detected (depth: {depth})",
                    suggestion="Consider vectorization, memoization, or algorithmic optimization"
                ))
        
        for child in ast.walk(node):
            if isinstance(child, (ast.For, ast.While)) and child != node:
                self._check_nested_loops(child, depth)
    
    def _check_while_loop(self, node):
        self.issues.append(CodeIssue(
            line=node.lineno,
            severity="low",
            category="Performance",
            message="While loop detected - ensure proper exit conditions",
            suggestion="Verify loop termination to avoid infinite loops"
        ))
    
    def _check_function(self, node):
        if self._is_recursive(node):
            self.metrics['recursive_calls'] += 1
            self.issues.append(CodeIssue(
                line=node.lineno,
                severity="medium",
                category="Performance",
                message=f"Recursive function '{node.name}' detected",
                suggestion="Consider iterative approach or memoization for efficiency"
            ))
        
        complexity = self._calculate_function_complexity(node)
        if complexity > 10:
            self.issues.append(CodeIssue(
                line=node.lineno,
                severity="high",
                category="Complexity",
                message=f"High cyclomatic complexity ({complexity}) in function '{node.name}'",
                suggestion="Refactor into smaller functions to reduce energy consumption"
            ))
    
    def _is_recursive(self, func_node):
        func_name = func_node.name
        for node in ast.walk(func_node):
            if isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name) and node.func.id == func_name:
                    return True
        return False
    
    def _calculate_function_complexity(self, node):
        complexity = 1
        for child in ast.walk(node):
            if isinstance(child, (ast.If, ast.While, ast.For, ast.ExceptHandler)):
                complexity += 1
            elif isinstance(child, ast.BoolOp):
                complexity += len(child.values) - 1
        return complexity
    
    def _calculate_metrics(self, code):
        lines = code.split('\n')
        self.metrics['total_lines'] = len(lines)
        self.metrics['code_lines'] = sum(1 for line in lines if line.strip() and not line.strip().startswith('#'))
    
    def _analyze_patterns(self, code):
        lines = code.split('\n')
        
        for i, line in enumerate(lines, 1):
            if re.search(r'\+\s*=.*[\'"]\s*\+', line) or re.search(r'[\'"].*\+.*[\'"]', line):
                self.metrics['string_concatenations'] += 1
                if i not in [issue.line for issue in self.issues]:
                    self.issues.append(CodeIssue(
                        line=i,
                        severity="medium",
                        category="Memory",
                        message="String concatenation in loop or repeated operation",
                        suggestion="Use join() or f-strings for better performance"
                    ))
            
            if '.append(' in line and ('for ' in code or 'while ' in code):
                if any('append' in code[max(0, code.find(line)-200):code.find(line)+200]):
                    self.metrics['inefficient_loops'] += 1
    
    def _calculate_carbon_score(self) -> float:
        base_score = 100
        
        penalties = {
            'nested_loops': self.metrics['nested_loops'] * 5,
            'recursive_calls': self.metrics['recursive_calls'] * 3,
            'string_concatenations': self.metrics['string_concatenations'] * 2,
            'global_variables': self.metrics['global_variables'] * 1.5,
            'inefficient_loops': self.metrics['inefficient_loops'] * 4
        }
        
        high_severity = sum(1 for issue in self.issues if issue.severity == "high")
        medium_severity = sum(1 for issue in self.issues if issue.severity == "medium")
        
        penalties['high_issues'] = high_severity * 8
        penalties['medium_issues'] = medium_severity * 4
        
        total_penalty = sum(penalties.values())
        
        score = max(0, base_score - total_penalty)
        
        self.metrics['complexity_score'] = total_penalty
        
        return round(score, 2)
    
    def get_efficiency_rating(self, carbon_score: float) -> Tuple[str, str]:
        if carbon_score >= 90:
            return "A", "Excellent - Highly efficient code"
        elif carbon_score >= 75:
            return "B", "Good - Minor optimizations possible"
        elif carbon_score >= 60:
            return "C", "Average - Several improvements recommended"
        elif carbon_score >= 40:
            return "D", "Below Average - Significant optimizations needed"
        else:
            return "F", "Poor - Major refactoring required"
