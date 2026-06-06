from tools.explain_clause import explain_clause

clause = """
Zero Depreciation Cover means no deduction
for depreciation on replaced parts.
"""

print(
    explain_clause(clause)
)