---
title: Tóm tắt
source: content/F2-logic/01-propositional-formulas/summary.md
source_hash: "1e60156c"
translator: agent
reviewed_by: ""
---

- Các ký hiệu là các biến mệnh đề $p_0, p_1, \dots$, hằng $\bot$, các phép nối $\neg, \wedge, \vee, \to, \leftrightarrow$ và hai dấu ngoặc (@def:plf-propositional-variable). Một công thức là xâu cuối cùng của một dãy cấu tạo (@def:plf-formula). Mỗi công thức là nguyên tử, hoặc $\neg \psi$, hoặc $(\psi \circ \chi)$ với các công thức ngắn hơn $\psi$ và $\chi$ (@lem:plf-forms).
- Các công thức là các xâu của ngôn ngữ đối tượng. Các phát biểu về chúng, với $\Rightarrow$, $\Leftrightarrow$ và $\models$, thuộc siêu ngôn ngữ.
- Trong mỗi công thức, số dấu ngoặc trái trừ số dấu ngoặc phải bằng 0, và số này dương trên mỗi đoạn đầu thực sự khác rỗng không phải là một xâu gồm toàn $\neg$ (@lem:plf-parenthesis-count). Vậy không đoạn đầu thực sự nào của một công thức là một công thức (@cor:plf-no-prefix).
- Tính đọc duy nhất: một công thức có đúng một dạng, và các phần của nó là duy nhất (@thm:plf-unique-readability), nên mỗi công thức có đúng một cây cấu tạo. Chứng minh chính là bộ đọc đệ quy đi xuống @alg:plf-parse. Ký pháp Ba Lan có tính đọc duy nhất mà không cần dấu ngoặc.
- Quy nạp theo công thức chứng minh một tính chất cho mọi công thức từ trường hợp nguyên tử và một bước cho mỗi phép nối (@thm:plf-induction-formulas). Đệ quy theo công thức định nghĩa một hàm bằng giá trị của nó trên các công thức nguyên tử và một quy tắc cho mỗi phép nối (@thm:plf-recursion-formulas); tính đọc duy nhất làm cho hàm đó được xác định tốt. Công thức con, độ sâu và các biến được định nghĩa theo cách này (@def:plf-subformula).
- Một phép gán chân trị $v$ mở rộng thành đúng một hàm $\overline{v}$ trên mọi công thức tuân theo các bảng chân trị (@thm:plf-valuation-extension). Giá trị của $\varphi$ chỉ phụ thuộc vào $v$ trên $\operatorname{var}(\varphi)$ (@prop:plf-coincidence). @alg:plf-eval và @alg:plf-truth-table tính các giá trị và các bảng.
- $\Gamma$ là thỏa được khi có một $v$ thỏa mỗi công thức của nó (@def:plf-satisfiable). $\Gamma \models \varphi$ khi mỗi $v$ thỏa $\Gamma$ đều thỏa $\varphi$ (@def:plf-consequence); $\models \varphi$ nói rằng $\varphi$ là một hằng đúng. $\Gamma \models \varphi$ khi và chỉ khi $\Gamma \cup \{\neg \varphi\}$ không thỏa được (@prop:plf-consequence-unsat), và $\Gamma \cup \{\varphi\} \models \psi$ khi và chỉ khi $\Gamma \models \varphi \to \psi$ (@prop:plf-semantic-deduction). Một lập luận hợp lệ của F1 là một hệ quả với hữu hạn tiền đề.
- Phép thế giữ hệ quả và hằng đúng (@prop:plf-substitution), nên một luật viết bằng chữ cái đúng cho mọi công thức. Thay một công thức con bằng một công thức tương đương cho một công thức tương đương (@prop:plf-replacement).
- Có $2^{2^n}$ hàm chân trị của $n$ biến (@prop:plf-truth-function-count). Các công thức theo $p$ và $\wedge$ với $n$ phép nối được đếm bởi các số Catalan (@prop:plf-catalan). Một bảng chân trị tốn thời gian cỡ $2^n \ell$, quá nhiều đối với các công thức có nhiều biến.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\bot$ | falsum, công thức hằng có giá trị 0 | @sec:plf-formulas |
| $\varphi \to \psi$ | phép nối kéo theo bên trong một công thức | @sec:plf-formulas |
| $\varphi \leftrightarrow \psi$ | phép nối tương đương bên trong một công thức | @sec:plf-formulas |
| $\operatorname{Sub}(\varphi)$ | tập các công thức con của một công thức | @sec:plf-induction |
| $\operatorname{var}(\varphi)$ | tập các biến xuất hiện trong một công thức | @sec:plf-induction |
| $\overline{v}$ | mở rộng của một phép gán chân trị $v$ lên mọi công thức | @sec:plf-valuations |
| $\Gamma \models \varphi$ | $\varphi$ là một hệ quả ngữ nghĩa của $\Gamma$ | @sec:plf-consequence |
| $\models \varphi$ | $\varphi$ là một hằng đúng | @sec:plf-consequence |
| $\theta[\psi/p]$ | công thức $\theta$ với mỗi lần xuất hiện của $p$ được thay bằng $\psi$ | @sec:plf-substitution |
