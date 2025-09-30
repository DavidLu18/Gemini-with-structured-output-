import fitz  
import pytesseract
from PIL import Image
import io
import google.generativeai as genai
import json
import os
import sys
from financial_statement_models import (
    FinancialStatementsReport,
    BalanceSheet,
    IncomeStatement,
    CashFlowStatement
)

if sys.platform == "win32":
    import subprocess
    subprocess.run(['chcp', '65001'], shell=True, capture_output=True)
    sys.stdout.reconfigure(encoding='utf-8')

GEMINI_API_KEY = "..."
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

try:
    genai.configure(api_key=GEMINI_API_KEY)
    print("✅ Cấu hình Gemini API Key thành công.")
except Exception as e:
    print(f"❌ LỖI CẤU HÌNH API KEY: {e}")
    exit()


def extract_text_from_pdf_with_ocr(pdf_path: str) -> str:
    print(f"Bắt đầu trích xuất văn bản từ '{pdf_path}' bằng phương pháp OCR...")
    if not os.path.exists(pdf_path):
        print(f"❌ Lỗi: Không tìm thấy file tại đường dẫn: {pdf_path}")
        return ""

    full_text = ""
    try:
        doc = fitz.open(pdf_path)
        for page_num, page in enumerate(doc):
            print(f"Đang xử lý trang {page_num + 1}/{len(doc)}...")
            pix = page.get_pixmap(dpi=300)
            img_data = pix.tobytes("png")
            image = Image.open(io.BytesIO(img_data))

            text = pytesseract.image_to_string(image, lang='eng')
            full_text += f"\n--- PAGE {page_num + 1} ---\n{text}"

        print(f"✅ OCR hoàn tất! Trích xuất được tổng cộng {len(full_text.strip())} ký tự.")
        with open("raw_extracted_text_ocr.txt", "w", encoding="utf-8") as f:
            f.write(full_text)
        print("📝 Đã lưu text thô từ OCR vào file 'raw_extracted_text_ocr.txt'.")
        return full_text
    except Exception as e:
        print(f"❌ Lỗi trong quá trình OCR: {e}")
        print("Gợi ý: Bạn đã cài Tesseract và cấu hình đúng đường dẫn `tesseract_cmd` chưa?")
        return ""

def flatten_schema(schema: dict) -> dict:
    defs = schema.pop('$defs', {})

    UNSUPPORTED_FIELDS = {
        'title', 'additionalProperties', 'default', '$schema',
        'allOf', 'oneOf', 'examples', 'example', 'const', 'discriminator'
    }

    def resolve_refs(obj):
        if isinstance(obj, dict):
            if '$ref' in obj:
                ref_path = obj['$ref'].split('/')[-1]
                resolved = defs.get(ref_path, obj)
                return resolve_refs(resolved)

            if 'anyOf' in obj:
                any_of_items = obj['anyOf']
                non_null_types = [item for item in any_of_items if item.get('type') != 'null']
                if non_null_types:
                    result = non_null_types[0].copy()
                    for k, v in obj.items():
                        if k != 'anyOf' and k not in result:
                            result[k] = v
                    return resolve_refs(result)

            cleaned = {}
            for k, v in obj.items():
                if k not in UNSUPPORTED_FIELDS:
                    cleaned[k] = resolve_refs(v)
            return cleaned
        elif isinstance(obj, list):
            return [resolve_refs(item) for item in obj]
        return obj

    flattened = resolve_refs(schema)
    return flattened


def extract_balance_sheet(text: str) -> BalanceSheet | None:
    print("📊 Đang trích xuất Bảng cân đối kế toán...")

    simplified_schema = {
        "type": "object",
        "properties": {
            "total_assets": {"type": ["number", "null"]},
            "total_short_term_assets": {"type": ["number", "null"]},
            "total_long_term_assets": {"type": ["number", "null"]},
            "total_liabilities": {"type": ["number", "null"]},
            "total_short_term_liabilities": {"type": ["number", "null"]},
            "total_long_term_liabilities": {"type": ["number", "null"]},
            "total_equity": {"type": ["number", "null"]},

            "cash_and_equivalents_total": {"type": ["number", "null"]},
            "short_term_investments_total": {"type": ["number", "null"]},
            "short_term_receivables_total": {"type": ["number", "null"]},
            "inventory_total": {"type": ["number", "null"]},

            "fixed_assets_total": {"type": ["number", "null"]},
            "long_term_investments_total": {"type": ["number", "null"]},

            "short_term_borrowings": {"type": ["number", "null"]},
            "long_term_borrowings": {"type": ["number", "null"]},

            "contributed_capital": {"type": ["number", "null"]},
            "retained_earnings": {"type": ["number", "null"]},
        }
    }
    
    model = genai.GenerativeModel(
        model_name='models/gemini-2.0-flash-exp',
        generation_config={"response_mime_type": "application/json"}
    )
    
    prompt = f"""
    Bạn là một chuyên gia kế toán. Hãy trích xuất các số liệu TỔNG HỢP từ BẢNG CÂN ĐỐI KẾ TOÁN trong văn bản báo cáo tài chính dưới đây.
    
    Trích xuất các chỉ số sau (nếu có):
    - Tổng tài sản (total_assets)
    - Tổng tài sản ngắn hạn (total_short_term_assets)
    - Tổng tài sản dài hạn (total_long_term_assets)
    - Tổng nợ phải trả (total_liabilities)
    - Nợ ngắn hạn (total_short_term_liabilities)
    - Nợ dài hạn (total_long_term_liabilities)
    - Tổng vốn chủ sở hữu (total_equity)
    - Tiền và tương đương tiền (cash_and_equivalents_total)
    - Đầu tư tài chính ngắn hạn (short_term_investments_total)
    - Phải thu ngắn hạn (short_term_receivables_total)
    - Hàng tồn kho (inventory_total)
    - Tài sản cố định (fixed_assets_total)
    - Đầu tư tài chính dài hạn (long_term_investments_total)
    - Vay ngắn hạn (short_term_borrowings)
    - Vay dài hạn (long_term_borrowings)
    - Vốn góp của chủ sở hữu (contributed_capital)
    - Lợi nhuận chưa phân phối (retained_earnings)
    
    Các số tiền phải là dạng số (number), không phải chuỗi (string).
    Nếu không tìm thấy thông tin, để giá trị là null.
    Chỉ trả về JSON object, không giải thích gì thêm.
    
    Văn bản báo cáo tài chính:
    ---
    {text[:15000]}
    ---
    """
    
    try:
        print("   ✓ Sử dụng schema đơn giản hóa cho Bảng cân đối kế toán")
        response = model.generate_content(
            prompt,
            generation_config=genai.types.GenerationConfig(
                response_schema=simplified_schema
            )
        )
        print("   ✓ Gemini đã xử lý xong Bảng cân đối kế toán")
        
        parsed_data = json.loads(response.text)

        from financial_statement_models import (
            ShortTermAssets, LongTermAssets, Liabilities, Equity,
            CashAndEquivalents, ShortTermFinancialInvestments, ShortTermReceivables,
            Inventory, OtherShortTermAssets, LongTermReceivables, FixedAssets,
            LongTermAssetsInProgress, LongTermInvestments, OtherLongTermAssets,
            ShortTermLiabilities, LongTermLiabilities, OwnersEquity, OtherFunds
        )
        
        balance_sheet = BalanceSheet(
            short_term_assets=ShortTermAssets(
                cash_and_equivalents=CashAndEquivalents(
                    total=parsed_data.get('cash_and_equivalents_total')
                ),
                short_term_financial_investments=ShortTermFinancialInvestments(
                    total=parsed_data.get('short_term_investments_total')
                ),
                short_term_receivables=ShortTermReceivables(
                    total=parsed_data.get('short_term_receivables_total')
                ),
                inventory=Inventory(
                    total=parsed_data.get('inventory_total')
                ),
                other_short_term_assets=OtherShortTermAssets(),
                total=parsed_data.get('total_short_term_assets')
            ),
            long_term_assets=LongTermAssets(
                long_term_receivables=LongTermReceivables(),
                fixed_assets=FixedAssets(
                    total=parsed_data.get('fixed_assets_total')
                ),
                long_term_assets_in_progress=LongTermAssetsInProgress(),
                long_term_investments=LongTermInvestments(
                    total=parsed_data.get('long_term_investments_total')
                ),
                other_long_term_assets=OtherLongTermAssets(),
                total=parsed_data.get('total_long_term_assets')
            ),
            total_assets=parsed_data.get('total_assets'),
            liabilities=Liabilities(
                short_term_liabilities=ShortTermLiabilities(
                    short_term_borrowings_and_leases=parsed_data.get('short_term_borrowings'),
                    total=parsed_data.get('total_short_term_liabilities')
                ),
                long_term_liabilities=LongTermLiabilities(
                    long_term_borrowings_and_leases=parsed_data.get('long_term_borrowings'),
                    total=parsed_data.get('total_long_term_liabilities')
                ),
                total=parsed_data.get('total_liabilities')
            ),
            equity=Equity(
                owners_equity=OwnersEquity(
                    contributed_capital=parsed_data.get('contributed_capital'),
                    retained_earnings=parsed_data.get('retained_earnings')
                ),
                other_funds_and_sources=OtherFunds(),
                total=parsed_data.get('total_equity')
            ),
            total_liabilities_and_equity=parsed_data.get('total_assets')  # Should equal total assets
        )
        
        return balance_sheet
    except json.JSONDecodeError as e:
        print(f"   ✗ Lỗi khi parse JSON: {e}")
        return None
    except Exception as e:
        print(f"   ✗ Lỗi khi gọi Gemini API: {e}")
        import traceback
        traceback.print_exc()
        return None


def extract_income_statement(text: str) -> IncomeStatement | None:
    print("📊 Đang trích xuất Báo cáo kết quả hoạt động kinh doanh...")

    try:
        original_schema = IncomeStatement.model_json_schema()
        flattened_schema = flatten_schema(original_schema)
        print("   ✓ Schema Báo cáo KQKD đã được làm phẳng")
    except Exception as e:
        print(f"   ✗ Lỗi khi làm phẳng schema: {e}")
        return None
    
    model = genai.GenerativeModel(
        model_name='models/gemini-2.0-flash-exp',
        generation_config={"response_mime_type": "application/json"}
    )
    
    prompt = f"""
    Bạn là một chuyên gia kế toán. Hãy trích xuất thông tin BÁO CÁO KẾT QUẢ HOẠT ĐỘNG KINH DOANH từ văn bản báo cáo tài chính dưới đây.
    
    Tập trung vào:
    - Doanh thu bán hàng và cung cấp dịch vụ
    - Giá vốn hàng bán
    - Lợi nhuận gộp
    - Chi phí tài chính, chi phí bán hàng, chi phí quản lý
    - Lợi nhuận thuần từ hoạt động kinh doanh
    - Lợi nhuận trước và sau thuế
    - EPS (Lãi trên cổ phiếu)
    
    Các số tiền phải là dạng số (number), không phải chuỗi (string).
    Nếu không tìm thấy thông tin cho một trường nào đó, hãy để giá trị là null.
    Chỉ trả về đối tượng JSON theo schema, không giải thích gì thêm.
    
    Văn bản báo cáo tài chính:
    ---
    {text[:15000]}
    ---
    """
    
    try:
        response = model.generate_content(
            prompt,
            generation_config=genai.types.GenerationConfig(
                response_schema=flattened_schema
            )
        )
        print("   ✓ Gemini đã xử lý xong Báo cáo KQKD")
        
        parsed_data = json.loads(response.text)
        income_statement = IncomeStatement(**parsed_data)
        return income_statement
    except json.JSONDecodeError as e:
        print(f"   ✗ Lỗi khi parse JSON: {e}")
        return None
    except Exception as e:
        print(f"   ✗ Lỗi khi gọi Gemini API: {e}")
        import traceback
        traceback.print_exc()
        return None


def extract_cash_flow_statement(text: str) -> CashFlowStatement | None:
    print("📊 Đang trích xuất Báo cáo lưu chuyển tiền tệ...")

    try:
        original_schema = CashFlowStatement.model_json_schema()
        flattened_schema = flatten_schema(original_schema)
        print("   ✓ Schema Báo cáo lưu chuyển tiền tệ đã được làm phẳng")
    except Exception as e:
        print(f"   ✗ Lỗi khi làm phẳng schema: {e}")
        return None
    
    model = genai.GenerativeModel(
        model_name='models/gemini-2.5-flash',
        generation_config={"response_mime_type": "application/json"}
    )
    
    prompt = f"""
    Bạn là một chuyên gia kế toán. Hãy trích xuất thông tin BÁO CÁO LƯU CHUYỂN TIỀN TỆ từ văn bản báo cáo tài chính dưới đây.
    
    Tập trung vào:
    - Lưu chuyển tiền từ hoạt động kinh doanh (phương pháp trực tiếp hoặc gián tiếp)
    - Lưu chuyển tiền từ hoạt động đầu tư
    - Lưu chuyển tiền từ hoạt động tài chính
    - Lưu chuyển tiền thuần trong kỳ
    - Tiền và tương đương tiền đầu kỳ/cuối kỳ
    
    Các số tiền phải là dạng số (number), không phải chuỗi (string).
    Nếu không tìm thấy thông tin cho một trường nào đó, hãy để giá trị là null.
    Chỉ trả về đối tượng JSON theo schema, không giải thích gì thêm.
    
    Văn bản báo cáo tài chính:
    ---
    {text[:15000]}
    ---
    """
    
    try:
        response = model.generate_content(
            prompt,
            generation_config=genai.types.GenerationConfig(
                response_schema=flattened_schema
            )
        )
        print("   ✓ Gemini đã xử lý xong Báo cáo lưu chuyển tiền tệ")
        
        parsed_data = json.loads(response.text)

        if parsed_data.get('operating_activities') is None:
            from financial_statement_models import CashFlowOperatingIndirect
            parsed_data['operating_activities'] = {
                'method': 'indirect',
                'profit_before_tax': None,
                'net_cash_flow': None
            }
        
        cash_flow_statement = CashFlowStatement(**parsed_data)
        return cash_flow_statement
    except json.JSONDecodeError as e:
        print(f"   ✗ Lỗi khi parse JSON: {e}")
        return None
    except Exception as e:
        print(f"   ✗ Lỗi khi gọi Gemini API: {e}")
        import traceback
        traceback.print_exc()
        return None

def main():
    pdf_path = "FPT_Baocaotaichinh_2024_Kiemtoan_Hopnhat.pdf"

    report_text = extract_text_from_pdf_with_ocr(pdf_path)

    if not report_text:
        return

    if len(report_text.strip()) < 500:
        print("❌ Dữ liệu văn bản quá ngắn, không gửi yêu cầu tới Gemini.")
        return

    print("\n" + "="*70)
    print("🚀 Bắt đầu gửi yêu cầu tới Gemini (3 giai đoạn)...")
    print("="*70 + "\n")

    print("📊 [1/3] Đang trích xuất Bảng cân đối kế toán...")
    balance_sheet = extract_balance_sheet(report_text)
    if balance_sheet:
        print("✅ [1/3] Hoàn thành trích xuất Bảng cân đối kế toán\n")
    else:
        print("⚠️  [1/3] Không thể trích xuất Bảng cân đối kế toán\n")

    print("📊 [2/3] Đang trích xuất Báo cáo kết quả hoạt động kinh doanh...")
    income_statement = extract_income_statement(report_text)
    if income_statement:
        print("✅ [2/3] Hoàn thành trích xuất Báo cáo kết quả hoạt động kinh doanh\n")
    else:
        print("⚠️  [2/3] Không thể trích xuất Báo cáo kết quả hoạt động kinh doanh\n")

    print("📊 [3/3] Đang trích xuất Báo cáo lưu chuyển tiền tệ...")
    cash_flow_statement = extract_cash_flow_statement(report_text)
    if cash_flow_statement:
        print("✅ [3/3] Hoàn thành trích xuất Báo cáo lưu chuyển tiền tệ\n")
    else:
        print("⚠️  [3/3] Không thể trích xuất Báo cáo lưu chuyển tiền tệ\n")

    if not any([balance_sheet, income_statement, cash_flow_statement]):
        print("\n❌ Không thể trích xuất bất kỳ báo cáo nào. Script dừng lại.")
        return
    
    print("="*70)
    print("🔄 Đang hợp nhất kết quả từ 3 giai đoạn...")
    print("="*70 + "\n")

    try:
        from financial_statement_models import (
            ShortTermAssets, LongTermAssets, Liabilities, Equity,
            CashAndEquivalents, ShortTermFinancialInvestments, ShortTermReceivables,
            Inventory, OtherShortTermAssets, LongTermReceivables, FixedAssets,
            LongTermAssetsInProgress, LongTermInvestments, OtherLongTermAssets,
            ShortTermLiabilities, LongTermLiabilities, OwnersEquity, OtherFunds,
            CashFlowOperatingIndirect, CashFlowInvesting, CashFlowFinancing
        )

        if not balance_sheet:
            balance_sheet = BalanceSheet(
                short_term_assets=ShortTermAssets(
                    cash_and_equivalents=CashAndEquivalents(),
                    short_term_financial_investments=ShortTermFinancialInvestments(),
                    short_term_receivables=ShortTermReceivables(),
                    inventory=Inventory(),
                    other_short_term_assets=OtherShortTermAssets()
                ),
                long_term_assets=LongTermAssets(
                    long_term_receivables=LongTermReceivables(),
                    fixed_assets=FixedAssets(),
                    long_term_assets_in_progress=LongTermAssetsInProgress(),
                    long_term_investments=LongTermInvestments(),
                    other_long_term_assets=OtherLongTermAssets()
                ),
                liabilities=Liabilities(
                    short_term_liabilities=ShortTermLiabilities(),
                    long_term_liabilities=LongTermLiabilities()
                ),
                equity=Equity(
                    owners_equity=OwnersEquity(),
                    other_funds_and_sources=OtherFunds()
                )
            )

        if not cash_flow_statement:
            cash_flow_statement = CashFlowStatement(
                operating_activities=CashFlowOperatingIndirect(method='indirect'),
                investing_activities=CashFlowInvesting(),
                financing_activities=CashFlowFinancing()
            )

        if not income_statement:
            income_statement = IncomeStatement()

        final_report = FinancialStatementsReport(
            company_name="Extracted from PDF",
            year=2024,
            quarter=4,
            balance_sheet=balance_sheet,
            income_statement=income_statement,
            cash_flow_statement=cash_flow_statement
        )
        
        print("\n--- ✅ QUÁ TRÌNH HOÀN TẤT! DỮ LIỆU ĐẦU RA (OUTPUT) ---")
        output_json = final_report.model_dump_json(indent=2)
        print(output_json)

        with open("extracted_financial_data.json", "w", encoding="utf-8") as f:
            f.write(output_json)
        print("\n💾 Đã lưu dữ liệu vào file 'extracted_financial_data.json'")

    except Exception as e:
        print("\n--- ❌ LỖI KHI TẠO BÁO CÁO CUỐI CÙNG ---")
        print(e)
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()