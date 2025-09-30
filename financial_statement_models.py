from typing import Optional, Union, Literal
from pydantic import BaseModel, Field

# ==============================================================================
# I. BÁO CÁO KẾT QUẢ HOẠT ĐỘNG KINH DOANH
# ==============================================================================
class IncomeStatement(BaseModel):
    """Mô hình chi tiết cho Báo cáo Kết quả Hoạt động Kinh doanh."""
    revenue: Optional[float] = Field(None, description="01. Doanh thu bán hàng và cung cấp dịch vụ")
    revenue_deductions: Optional[float] = Field(None, description="02. Các khoản giảm trừ doanh thu")
    net_revenue: Optional[float] = Field(None, description="10. Doanh thu thuần về bán hàng và cung cấp dịch vụ (10 = 01 - 02)")
    cost_of_sales: Optional[float] = Field(None, description="11. Giá vốn hàng bán")
    gross_profit: Optional[float] = Field(None, description="20. Lợi nhuận gộp về bán hàng và cung cấp dịch vụ (20 = 10 - 11)")
    
    financial_income: Optional[float] = Field(None, description="21. Doanh thu hoạt động tài chính")
    financial_expenses: Optional[float] = Field(None, description="22. Chi phí tài chính")
    interest_expenses: Optional[float] = Field(None, description="23. - Trong đó: Chi phí lãi vay")
    
    associates_joint_ventures_profit: Optional[float] = Field(None, description="24. Phần lãi/lỗ trong công ty liên doanh, liên kết")
    
    selling_expenses: Optional[float] = Field(None, description="25. Chi phí bán hàng")
    general_admin_expenses: Optional[float] = Field(None, description="26. Chi phí quản lý doanh nghiệp")
    
    operating_profit: Optional[float] = Field(None, description="30. Lợi nhuận thuần từ hoạt động kinh doanh")
    
    other_income: Optional[float] = Field(None, description="31. Thu nhập khác")
    other_expenses: Optional[float] = Field(None, description="32. Chi phí khác")
    other_profit: Optional[float] = Field(None, description="40. Lợi nhuận khác (40 = 31 - 32)")
    
    accounting_profit_before_tax: Optional[float] = Field(None, description="50. Tổng lợi nhuận kế toán trước thuế (50 = 30 + 40)")
    
    corporate_income_tax_expense_current: Optional[float] = Field(None, description="51. Chi phí thuế TNDN hiện hành")
    corporate_income_tax_expense_deferred: Optional[float] = Field(None, description="52. Chi phí thuế TNDN hoãn lại")
    
    net_profit_after_tax: Optional[float] = Field(None, description="60. Lợi nhuận sau thuế TNDN (60 = 50 - 51 - 52)")
    net_profit_of_parent: Optional[float] = Field(None, description="   - Lợi nhuận sau thuế của cổ đông công ty mẹ")
    net_profit_of_non_controlling_interest: Optional[float] = Field(None, description="   - Lợi nhuận sau thuế của cổ đông không kiểm soát")

    basic_eps: Optional[float] = Field(None, description="70. Lãi cơ bản trên cổ phiếu (EPS)")
    diluted_eps: Optional[float] = Field(None, description="71. Lãi suy giảm trên cổ phiếu")

# ==============================================================================
# II. BẢNG CÂN ĐỐI KẾ TOÁN 
# ==============================================================================

# ----------------- TÀI SẢN NGẮN HẠN (A) -----------------
class CashAndEquivalents(BaseModel):
    cash: Optional[float] = Field(None, description="111. Tiền")
    cash_equivalents: Optional[float] = Field(None, description="112. Các khoản tương đương tiền")
    total: Optional[float] = Field(None, description="110. Tiền và các khoản tương đương tiền")

class ShortTermFinancialInvestments(BaseModel):
    trading_securities: Optional[float] = Field(None, description="121. Chứng khoán kinh doanh")
    provision_for_trading_securities: Optional[float] = Field(None, description="122. Dự phòng giảm giá chứng khoán kinh doanh (*)")
    held_to_maturity_investments: Optional[float] = Field(None, description="123. Đầu tư nắm giữ đến ngày đáo hạn")
    total: Optional[float] = Field(None, description="120. Đầu tư tài chính ngắn hạn")

class ShortTermReceivables(BaseModel):
    trade_accounts_receivable: Optional[float] = Field(None, description="131. Phải thu ngắn hạn của khách hàng")
    prepayments_to_suppliers: Optional[float] = Field(None, description="132. Trả trước cho người bán ngắn hạn")
    inter_company_receivables: Optional[float] = Field(None, description="133. Phải thu nội bộ ngắn hạn")
    construction_contract_receivables: Optional[float] = Field(None, description="134. Phải thu theo tiến độ kế hoạch hợp đồng xây dựng")
    short_term_loans_receivable: Optional[float] = Field(None, description="135. Phải thu về cho vay ngắn hạn")
    other_short_term_receivables: Optional[float] = Field(None, description="136. Phải thu ngắn hạn khác")
    provision_for_doubtful_debts: Optional[float] = Field(None, description="137. Dự phòng phải thu ngắn hạn khó đòi (*)")
    assets_awaiting_resolution: Optional[float] = Field(None, description="139. Tài sản thiếu chờ xử lý")
    total: Optional[float] = Field(None, description="130. Các khoản phải thu ngắn hạn")

class Inventory(BaseModel):
    inventory: Optional[float] = Field(None, description="141. Hàng tồn kho")
    provision_for_decline_in_value: Optional[float] = Field(None, description="149. Dự phòng giảm giá hàng tồn kho (*)")
    total: Optional[float] = Field(None, description="140. Hàng tồn kho")

class OtherShortTermAssets(BaseModel):
    short_term_prepaid_expenses: Optional[float] = Field(None, description="151. Chi phí trả trước ngắn hạn")
    vat_deductible: Optional[float] = Field(None, description="152. Thuế GTGT được khấu trừ")
    taxes_and_other_receivables_from_state: Optional[float] = Field(None, description="153. Thuế và các khoản khác phải thu Nhà nước")
    repo_transactions: Optional[float] = Field(None, description="154. Giao dịch mua bán lại trái phiếu Chính phủ")
    other_assets: Optional[float] = Field(None, description="155. Tài sản ngắn hạn khác")
    total: Optional[float] = Field(None, description="150. Tài sản ngắn hạn khác")

class ShortTermAssets(BaseModel):
    """A. TÀI SẢN NGẮN HẠN"""
    cash_and_equivalents: CashAndEquivalents
    short_term_financial_investments: ShortTermFinancialInvestments
    short_term_receivables: ShortTermReceivables
    inventory: Inventory
    other_short_term_assets: OtherShortTermAssets
    total: Optional[float] = Field(None, description="100. TỔNG CỘNG TÀI SẢN NGẮN HẠN (100 = 110+120+130+140+150)")

# ----------------- TÀI SẢN DÀI HẠN (B) -----------------
class LongTermReceivables(BaseModel):
    trade_accounts_receivable: Optional[float] = Field(None, description="211. Phải thu dài hạn của khách hàng")
    prepayments_to_suppliers: Optional[float] = Field(None, description="212. Trả trước cho người bán dài hạn")
    capital_at_subsidiaries: Optional[float] = Field(None, description="213. Vốn kinh doanh ở đơn vị trực thuộc")
    inter_company_receivables: Optional[float] = Field(None, description="214. Phải thu nội bộ dài hạn")
    long_term_loans_receivable: Optional[float] = Field(None, description="215. Phải thu về cho vay dài hạn")
    other_long_term_receivables: Optional[float] = Field(None, description="216. Phải thu dài hạn khác")
    provision_for_doubtful_debts: Optional[float] = Field(None, description="219. Dự phòng phải thu dài hạn khó đòi (*)")
    total: Optional[float] = Field(None, description="210. Các khoản phải thu dài hạn")
    
class FixedAssets(BaseModel):
    tangible_fixed_assets: Optional[float] = Field(None, description="221. Tài sản cố định hữu hình")
    finance_lease_fixed_assets: Optional[float] = Field(None, description="224. Tài sản cố định thuê tài chính")
    intangible_fixed_assets: Optional[float] = Field(None, description="227. Tài sản cố định vô hình")
    total: Optional[float] = Field(None, description="220. Tài sản cố định")

class LongTermAssetsInProgress(BaseModel):
    long_term_production_costs: Optional[float] = Field(None, description="241. Chi phí sản xuất, kinh doanh dở dang dài hạn")
    construction_in_progress: Optional[float] = Field(None, description="242. Chi phí xây dựng cơ bản dở dang")
    total: Optional[float] = Field(None, description="240. Tài sản dở dang dài hạn")

class LongTermInvestments(BaseModel):
    investment_in_subsidiaries: Optional[float] = Field(None, description="251. Đầu tư vào công ty con")
    investment_in_associates_joint_ventures: Optional[float] = Field(None, description="252. Đầu tư vào công ty liên doanh, liên kết")
    equity_investments_in_other_entities: Optional[float] = Field(None, description="253. Đầu tư góp vốn vào đơn vị khác")
    provision_for_long_term_investments: Optional[float] = Field(None, description="254. Dự phòng đầu tư tài chính dài hạn (*)")
    held_to_maturity_investments: Optional[float] = Field(None, description="255. Đầu tư nắm giữ đến ngày đáo hạn")
    total: Optional[float] = Field(None, description="250. Đầu tư tài chính dài hạn")

class OtherLongTermAssets(BaseModel):
    long_term_prepaid_expenses: Optional[float] = Field(None, description="261. Chi phí trả trước dài hạn")
    deferred_tax_assets: Optional[float] = Field(None, description="262. Tài sản thuế thu nhập hoãn lại")
    long_term_equipment_supplies: Optional[float] = Field(None, description="263. Thiết bị, vật tư, phụ tùng thay thế dài hạn")
    other_assets: Optional[float] = Field(None, description="268. Tài sản dài hạn khác")
    total: Optional[float] = Field(None, description="260. Tài sản dài hạn khác")

class LongTermAssets(BaseModel):
    """B. TÀI SẢN DÀI HẠN"""
    long_term_receivables: LongTermReceivables
    fixed_assets: FixedAssets
    investment_properties: Optional[float] = Field(None, description="230. Bất động sản đầu tư")
    long_term_assets_in_progress: LongTermAssetsInProgress
    long_term_investments: LongTermInvestments
    other_long_term_assets: OtherLongTermAssets
    total: Optional[float] = Field(None, description="200. TỔNG CỘNG TÀI SẢN DÀI HẠN")

# ----------------- NỢ PHẢI TRẢ (C) -----------------
class ShortTermLiabilities(BaseModel):
    trade_accounts_payable: Optional[float] = Field(None, description="311. Phải trả người bán ngắn hạn")
    advances_from_customers: Optional[float] = Field(None, description="312. Người mua trả tiền trước ngắn hạn")
    taxes_and_other_payables_to_state: Optional[float] = Field(None, description="313. Thuế và các khoản phải nộp Nhà nước")
    payables_to_employees: Optional[float] = Field(None, description="314. Phải trả người lao động")
    short_term_accrued_expenses: Optional[float] = Field(None, description="315. Chi phí phải trả ngắn hạn")
    inter_company_payables: Optional[float] = Field(None, description="316. Phải trả nội bộ ngắn hạn")
    construction_contract_payables: Optional[float] = Field(None, description="317. Phải trả theo tiến độ kế hoạch hợp đồng xây dựng")
    short_term_unearned_revenue: Optional[float] = Field(None, description="318. Doanh thu chưa thực hiện ngắn hạn")
    other_short_term_payables: Optional[float] = Field(None, description="319. Phải trả ngắn hạn khác")
    short_term_borrowings_and_leases: Optional[float] = Field(None, description="320. Vay và nợ thuê tài chính ngắn hạn")
    short_term_provisions: Optional[float] = Field(None, description="321. Dự phòng phải trả ngắn hạn")
    bonus_and_welfare_fund: Optional[float] = Field(None, description="322. Quỹ khen thưởng, phúc lợi")
    price_stabilization_fund: Optional[float] = Field(None, description="323. Quỹ bình ổn giá")
    repo_transactions_gov_bonds: Optional[float] = Field(None, description="324. Giao dịch mua bán lại trái phiếu Chính phủ")
    total: Optional[float] = Field(None, description="310. Nợ ngắn hạn")

class LongTermLiabilities(BaseModel):
    trade_accounts_payable: Optional[float] = Field(None, description="331. Phải trả người bán dài hạn")
    advances_from_customers: Optional[float] = Field(None, description="332. Người mua trả tiền trước dài hạn")
    long_term_accrued_expenses: Optional[float] = Field(None, description="333. Chi phí phải trả dài hạn")
    inter_company_capital_payables: Optional[float] = Field(None, description="334. Phải trả nội bộ về vốn kinh doanh")
    inter_company_payables: Optional[float] = Field(None, description="335. Phải trả nội bộ dài hạn")
    long_term_unearned_revenue: Optional[float] = Field(None, description="336. Doanh thu chưa thực hiện dài hạn")
    other_long_term_payables: Optional[float] = Field(None, description="337. Phải trả dài hạn khác")
    long_term_borrowings_and_leases: Optional[float] = Field(None, description="338. Vay và nợ thuê tài chính dài hạn")
    convertible_bonds: Optional[float] = Field(None, description="339. Trái phiếu chuyển đổi")
    preference_shares: Optional[float] = Field(None, description="340. Cổ phiếu ưu đãi")
    deferred_tax_liabilities: Optional[float] = Field(None, description="341. Thuế thu nhập hoãn lại phải trả")
    long_term_provisions: Optional[float] = Field(None, description="342. Dự phòng phải trả dài hạn")
    science_and_tech_dev_fund: Optional[float] = Field(None, description="343. Quỹ phát triển khoa học và công nghệ")
    total: Optional[float] = Field(None, description="330. Nợ dài hạn")

class Liabilities(BaseModel):
    """C. NỢ PHẢI TRẢ"""
    short_term_liabilities: ShortTermLiabilities
    long_term_liabilities: LongTermLiabilities
    total: Optional[float] = Field(None, description="300. TỔNG NỢ PHẢI TRẢ")

# ----------------- VỐN CHỦ SỞ HỮU (D) -----------------
class OwnersEquity(BaseModel):
    contributed_capital: Optional[float] = Field(None, description="411. Vốn góp của chủ sở hữu")
    share_premium: Optional[float] = Field(None, description="412. Thặng dư vốn cổ phần")
    convertible_bond_option: Optional[float] = Field(None, description="413. Quyền chọn chuyển đổi trái phiếu")
    other_capital: Optional[float] = Field(None, description="414. Vốn khác của chủ sở hữu")
    treasury_shares: Optional[float] = Field(None, description="415. Cổ phiếu quỹ (*)")
    asset_revaluation_difference: Optional[float] = Field(None, description="416. Chênh lệch đánh giá lại tài sản")
    foreign_exchange_difference: Optional[float] = Field(None, description="417. Chênh lệch tỷ giá hối đoái")
    investment_and_development_fund: Optional[float] = Field(None, description="418. Quỹ đầu tư phát triển")
    enterprise_arrangement_support_fund: Optional[float] = Field(None, description="419. Quỹ hỗ trợ sắp xếp doanh nghiệp")
    other_equity_funds: Optional[float] = Field(None, description="420. Quỹ khác thuộc vốn chủ sở hữu")
    retained_earnings: Optional[float] = Field(None, description="421. Lợi nhuận sau thuế chưa phân phối")
    capital_construction_investment_fund: Optional[float] = Field(None, description="422. Nguồn vốn đầu tư XDCB")
    total: Optional[float] = Field(None, description="410. Vốn chủ sở hữu")

class OtherFunds(BaseModel):
    operating_funds: Optional[float] = Field(None, description="431. Nguồn kinh phí")
    funds_used_for_fixed_assets: Optional[float] = Field(None, description="432. Nguồn kinh phí đã hình thành TSCĐ")
    total: Optional[float] = Field(None, description="430. Nguồn kinh phí và quỹ khác")

class Equity(BaseModel):
    """D. VỐN CHỦ SỞ HỮU"""
    owners_equity: OwnersEquity
    other_funds_and_sources: OtherFunds
    total: Optional[float] = Field(None, description="400. TỔNG CỘNG VỐN CHỦ SỞ HỮU")

class BalanceSheet(BaseModel):
    """Mô hình chi tiết cho Bảng Cân đối Kế toán (Mẫu B01-DN)."""
    short_term_assets: ShortTermAssets
    long_term_assets: LongTermAssets
    total_assets: Optional[float] = Field(None, description="270. TỔNG CỘNG TÀI SẢN")
    
    liabilities: Liabilities
    equity: Equity
    total_liabilities_and_equity: Optional[float] = Field(None, description="440. TỔNG CỘNG NGUỒN VỐN")

# ==============================================================================
# III. BÁO CÁO LƯU CHUYỂN TIỀN TỆ 
# ==============================================================================
class CashFlowOperatingDirect(BaseModel):
    method: Literal['direct'] = Field("direct", description="Phương pháp trình bày")
    cash_receipts_from_sales: Optional[float] = Field(None, description="01. Tiền thu từ bán hàng, cung cấp dịch vụ và doanh thu khác")
    cash_payments_to_suppliers: Optional[float] = Field(None, description="02. Tiền chi trả cho người cung cấp hàng hóa và dịch vụ")
    cash_payments_to_employees: Optional[float] = Field(None, description="03. Tiền chi trả cho người lao động")
    interest_paid: Optional[float] = Field(None, description="04. Tiền lãi vay đã trả")
    income_tax_paid: Optional[float] = Field(None, description="05. Thuế thu nhập doanh nghiệp đã nộp")
    other_cash_receipts: Optional[float] = Field(None, description="06. Tiền thu khác từ hoạt động kinh doanh")
    other_cash_payments: Optional[float] = Field(None, description="07. Tiền chi khác cho hoạt động kinh doanh")
    net_cash_flow: Optional[float] = Field(None, description="20. Lưu chuyển tiền thuần từ hoạt động kinh doanh")

class CashFlowOperatingIndirect(BaseModel):
    method: Literal['indirect'] = Field("indirect", description="Phương pháp trình bày")
    profit_before_tax: Optional[float] = Field(None, description="01. Lợi nhuận trước thuế")
    adjustments_for_depreciation_amortization: Optional[float] = Field(None, description="02. Khấu hao TSCĐ và BĐSĐT")
    adjustments_for_provisions: Optional[float] = Field(None, description="03. Các khoản dự phòng")
    adjustments_for_forex_gains_losses: Optional[float] = Field(None, description="04. Lãi, lỗ chênh lệch tỷ giá hối đoái do đánh giá lại các khoản mục tiền tệ có gốc ngoại tệ")
    adjustments_for_investment_gains_losses: Optional[float] = Field(None, description="05. Lãi, lỗ từ hoạt động đầu tư")
    adjustments_for_interest_expense: Optional[float] = Field(None, description="06. Chi phí lãi vay")
    operating_profit_before_wc_changes: Optional[float] = Field(None, description="08. Lợi nhuận từ HĐKD trước thay đổi vốn lưu động")
    change_in_receivables: Optional[float] = Field(None, description="09. Tăng, giảm các khoản phải thu")
    change_in_inventories: Optional[float] = Field(None, description="10. Tăng, giảm hàng tồn kho")
    change_in_payables: Optional[float] = Field(None, description="11. Tăng, giảm các khoản phải trả")
    change_in_prepaid_expenses: Optional[float] = Field(None, description="12. Tăng, giảm chi phí trả trước")
    change_in_trading_securities: Optional[float] = Field(None, description="13. Tăng, giảm chứng khoán kinh doanh")
    interest_paid: Optional[float] = Field(None, description="14. Tiền lãi vay đã trả")
    income_tax_paid: Optional[float] = Field(None, description="15. Thuế thu nhập doanh nghiệp đã nộp")
    other_cash_receipts: Optional[float] = Field(None, description="16. Tiền thu khác từ hoạt động kinh doanh")
    other_cash_payments: Optional[float] = Field(None, description="17. Tiền chi khác cho hoạt động kinh doanh")
    net_cash_flow: Optional[float] = Field(None, description="20. Lưu chuyển tiền thuần từ hoạt động kinh doanh")

class CashFlowInvesting(BaseModel):
    purchase_fixed_assets: Optional[float] = Field(None, description="21. Tiền chi để mua sắm, xây dựng TSCĐ và các tài sản dài hạn khác")
    proceeds_from_sale_fixed_assets: Optional[float] = Field(None, description="22. Tiền thu từ thanh lý, nhượng bán TSCĐ và tài sản dài hạn khác")
    loans_to_other_entities: Optional[float] = Field(None, description="23. Tiền chi cho vay, mua các công cụ nợ của đơn vị khác")
    collection_of_loans: Optional[float] = Field(None, description="24. Tiền thu hồi cho vay, bán lại các công cụ nợ của đơn vị khác")
    investment_in_other_entities: Optional[float] = Field(None, description="25. Tiền chi đầu tư góp vốn vào đơn vị khác")
    proceeds_from_investment_divestment: Optional[float] = Field(None, description="26. Tiền thu hồi đầu tư góp vốn vào đơn vị khác")
    interest_and_dividends_received: Optional[float] = Field(None, description="27. Tiền thu lãi cho vay, cổ tức và lợi nhuận được chia")
    net_cash_flow: Optional[float] = Field(None, description="30. Lưu chuyển tiền thuần từ hoạt động đầu tư")

class CashFlowFinancing(BaseModel):
    proceeds_from_issuing_shares: Optional[float] = Field(None, description="31. Tiền thu từ phát hành cổ phiếu, nhận vốn góp của chủ sở hữu")
    repayment_of_contributed_capital: Optional[float] = Field(None, description="32. Tiền trả lại vốn góp cho các chủ sở hữu, mua lại cổ phiếu của doanh nghiệp đã phát hành")
    proceeds_from_borrowing: Optional[float] = Field(None, description="33. Tiền thu từ đi vay")
    repayment_of_principal: Optional[float] = Field(None, description="34. Tiền trả nợ gốc vay")
    repayment_of_finance_lease: Optional[float] = Field(None, description="35. Tiền trả nợ gốc thuê tài chính")
    dividends_paid: Optional[float] = Field(None, description="36. Cổ tức, lợi nhuận đã trả cho chủ sở hữu")
    net_cash_flow: Optional[float] = Field(None, description="40. Lưu chuyển tiền thuần từ hoạt động tài chính")

class CashFlowStatement(BaseModel):
    """Mô hình cho Báo cáo Lưu chuyển Tiền tệ."""
    operating_activities: Union[CashFlowOperatingDirect, CashFlowOperatingIndirect] = Field(discriminator='method')
    investing_activities: CashFlowInvesting
    financing_activities: CashFlowFinancing
    net_cash_flow_in_period: Optional[float] = Field(None, description="50. Lưu chuyển tiền thuần trong kỳ")
    cash_at_beginning: Optional[float] = Field(None, description="60. Tiền và tương đương tiền đầu kỳ")
    effect_of_exchange_rate: Optional[float] = Field(None, description="61. Ảnh hưởng của thay đổi tỷ giá hối đoái")
    cash_at_end: Optional[float] = Field(None, description="70. Tiền và tương đương tiền cuối kỳ")

# ==============================================================================
# IV. MÔ HÌNH TỔNG HỢP
# ==============================================================================
class FinancialStatementsReport(BaseModel):
    """Mô hình tổng hợp cho toàn bộ Báo cáo Tài chính của một công ty trong một kỳ."""
    company_name: str
    year: int
    quarter: int 
    balance_sheet: BalanceSheet
    income_statement: IncomeStatement
    cash_flow_statement: CashFlowStatement

