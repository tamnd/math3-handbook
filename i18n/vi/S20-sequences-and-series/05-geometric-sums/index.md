---
title: "Tổng của cấp số nhân: tiết kiệm và vay"
source: content/S20-sequences-and-series/05-geometric-sums/index.md
source_hash: "f5c7e869"
translator: agent
reviewed_by: ""
---

Sara gửi 100 vào một kế hoạch tiết kiệm ở cuối mỗi tháng trong 10 năm. Kế hoạch trả lãi 0,4 % một tháng, và cộng tiền lãi vào ở cuối mỗi tháng. Tổng cộng cô gửi vào $120 \cdot 100 = 12\,000$. Ngay sau lần gửi cuối cùng, kế hoạch có bao nhiêu tiền? Đó là 12 000 cộng một ít tiền lãi, hay nhiều hơn thế?

::: figure fig:gsm-opening {fig=s20-gsm-opening width=0.9}
Kế hoạch của Sara trong 120 tháng. Đường thẳng là số tiền cô đã gửi vào, 100 mỗi tháng. Đường cong là số tiền có trong kế hoạch. Khoảng cách giữa chúng là tiền lãi, và nó tăng nhanh hơn sau mỗi năm.
:::

@fig:gsm-opening cho thấy câu trả lời: sau 10 năm, kế hoạch có khoảng 15 363, nên 3363 trong số đó là tiền lãi. Lần gửi thứ nhất sinh lãi trong 119 tháng, lần gửi thứ hai trong 118 tháng, và lần gửi cuối cùng không sinh lãi chút nào. Vậy số tiền là tổng của 120 số hạng của một cấp số nhân. Trong chương này ta cộng các cấp số nhân với độ dài bất kỳ và công bội bất kỳ. Sau đó ta dùng các tổng này để tiết kiệm cho một mục tiêu, để định giá một khoản vay, để lập một bảng trả nợ và để so sánh các lời mời.

::: note {for=teachers}
S18 Chương 5 đã chứng minh tổng $1 + m + \dots + m^{n-1}$ và dùng nó cho một kế hoạch tiết kiệm hằng năm và một khoản vay hằng năm (@prop:cmpd-sum, @prop:cmpd-savings, @prop:cmpd-loan). Chương này xây dựng tiếp trên các kết quả đó và không lặp lại chúng. @sec:gsm-formula tính tổng của một cấp số nhân với số hạng đầu bất kỳ và công bội bất kỳ, bắt đầu từ một ví dụ cổ trong cuộn giấy cói Rhind. @sec:gsm-factor biến tổng thành quy tắc phân tích $x^n - 1 = (x - 1)(x^{n-1} + \dots + 1)$ và dùng các công bội âm. @sec:gsm-savings định nghĩa niên kim và tìm giá trị của nó, kể cả với các khoản gửi tăng dần. @sec:gsm-loans định nghĩa giá trị hiện tại, tìm khoản trả của một khoản vay và lập một bảng trả nợ. @sec:gsm-how-long tìm số lần trả bằng lôgarit và so sánh các lời mời. Có hai lỗi thường gặp: đếm sai số số hạng, và dùng lãi suất năm cho một tháng. Hãy yêu cầu học sinh viết số hạng đầu, số hạng cuối và lãi suất của một kỳ trước khi dùng một công thức.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. tìm tổng $n$ số hạng đầu của một cấp số nhân, với công bội bất kỳ;
2. phân tích $x^n - 1$ và $x^n - y^n$ thành nhân tử, và dùng các nhân tử để chứng tỏ một số số không phải là số nguyên tố;
3. tìm giá trị của một niên kim, với các khoản gửi ở cuối hoặc ở đầu mỗi kỳ, và với các khoản gửi tăng dần;
4. tìm giá trị hiện tại của một khoản tiền và của một niên kim, khoản trả của một khoản vay, và các hàng của một bảng trả nợ;
5. tìm số lần gửi để đạt một mục tiêu hoặc số lần trả để hết một khoản nợ, và so sánh các lời mời bằng giá trị hiện tại của chúng.

## Kiến thức cần có

Từ Chương 3, bạn cần [[sum-of-first-terms|tổng n số hạng đầu]] $S_n$ của một [[number-sequence|dãy số]], và [[arithmetic-series|tổng của cấp số cộng]]. Từ Chương 4, bạn cần [[geometric-sequence|cấp số nhân]], với số hạng đầu $a$ và [[common-ratio|công bội]] $r$ của nó, và công thức $a_n = ar^{n-1}$ cho các số hạng. Từ S18, bạn cần [[compound-interest]] với một [[compounding-period]] và một [[growth-factor]] (S18 Chương 5), và [[logarithm]] để giải một [[exponential-equation]] (S18 Chương 7 và 9).
