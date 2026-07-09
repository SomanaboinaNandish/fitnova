from app.services.gemini_service import analyze_sales_call

transcript = """
Sales Agent:
Hello sir.

Customer:
I am interested in your AI product.

Sales Agent:
Can I explain its features?

Customer:
Yes.

Sales Agent:
We provide AI automation.
"""

result = analyze_sales_call(transcript)

print(result)