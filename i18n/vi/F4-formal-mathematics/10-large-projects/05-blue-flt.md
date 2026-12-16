---
title: "Dự án FLT"
source: content/F4-formal-mathematics/10-large-projects/05-blue-flt.md
source_hash: "aa7c4a31"
translator: agent
reviewed_by: ""
---

Định lý lớn Fermat nói rằng $a^n + b^n = c^n$ không có nghiệm nguyên dương khi $n \ge 3$. Andrew Wiles chứng minh nó năm 1995, với một bước mà ông và Richard Taylor cùng hoàn thành [@wiles1995; @taylorwiles1995]. Chứng minh dùng phần lớn lý thuyết số của thế kỷ hai mươi. Chứng minh hình thức của nó là dự án lớn nhất của chương này.

## Kế hoạch

Kevin Buzzard công bố dự án vào tháng 4 năm 2024 [@buzzard2024]. Hội đồng nghiên cứu EPSRC của Vương quốc Anh tài trợ cho nó trong năm năm, từ tháng 10 năm 2024 tới tháng 9 năm 2029 [@flt2024]. Mục tiêu đầu tiên của nó không phải là một chứng minh đầy đủ. Mục tiêu đó là quy định lý về các kết quả đã được biết vào cuối những năm 1980. Bản thiết kế phát biểu các kết quả này và coi chúng là đã cho, và dự án chứng minh mọi thứ có về sau [@buzzard2026]. Con đường này không phải con đường của Wiles. Đó là một con đường mới hơn, của Khare và được Taylor sửa đổi.

@fig:blue-flt-plan cho thấy phần trên cùng của kế hoạch. Fermat đã chứng minh trường hợp $n = 4$ và Euler trường hợp $n = 3$, nên một phản ví dụ cho ra một phản ví dụ có số mũ nguyên tố $p \ge 5$. Một phản ví dụ loại này cho một gói Frey, và từ đó cho đường cong Frey $Y^2 = X(X - a^p)(X + b^p)$. Các điểm cấp $p$ trên đường cong này cho một biểu diễn $\rho$ của nhóm Galois của các số đại số. Định lý của Mazur chứng tỏ rằng $\rho$ bất khả quy. Phần còn lại của chứng minh chứng tỏ rằng $\rho$ khả quy. Mâu thuẫn này chứng minh định lý.

::: figure fig:blue-flt-plan {fig=f4-blue-flt-plan width=1.0}
Các tầng trên cùng của bản thiết kế của dự án FLT, lấy từ Chương 2 và Chương 3 của nó. Một cung đi từ mỗi nút tới nút dùng nó. Các nút xám là những kết quả đã được biết trước năm 1990. Các nút xanh lam cần toán học của những năm 1990 trở về sau, và chúng chứa công việc chính của dự án. Các nút trắng là định nghĩa và các bước ngắn. Các số là số của bản thiết kế, và “h. r.” nghĩa là hardly ramified (ít phân nhánh).
:::

Nửa thứ hai là nơi có toán học mới. Một biểu diễn như $\rho$ là *ít phân nhánh*: nó không phân nhánh tại mọi số nguyên tố khác 2 và $p$, và nó hành xử theo một cách đặc biệt tại hai số nguyên tố này. Định lý 3.4 của bản thiết kế nói rằng mọi biểu diễn ít phân nhánh modulo một số nguyên tố $\ell \ge 3$ đều khả quy. Chứng minh của nó dùng các Định lý 3.6, 3.7 và 3.9, các nút xanh lam ở dưới cùng của hình. Các Định lý 3.6 và 3.7 cần những dạng hiện đại của phương pháp của Wiles và của Taylor và Wiles, và các chương sau của bản thiết kế chuẩn bị cho chúng. Phần lớn công việc của dự án nằm ở đây.

## Tình hình vào tháng 12 năm 2026

Dự án đã xây dựng phần lớn lý thuyết mà kế hoạch của nó cần: adele, đại số quaternion, toán tử Hecke, và nhiều thứ khác. Nhiều phần đã vào Mathlib. Trong bản thiết kế, chúng hiện ra như những dự án nhỏ riêng.

Tháng 9 năm 2026 một chứng minh hình thức khác xuất hiện. Một mô hình AI của công ty Anthropic đã tạo ra một chứng minh đầy đủ của Định lý lớn Fermat trong Lean trong mười một ngày [@buzzard2026b]. Nó đi theo con đường cũ hơn của Wiles và của Taylor và Wiles, như Darmon, Diamond và Taylor đã giải thích năm 1995. Nó có hơn 13 triệu dòng, và thời gian biên dịch nó lâu gần gấp hai mươi lần Mathlib. Buzzard đã biên dịch và kiểm tra nó.

Chứng minh này không kết thúc dự án FLT. Dự án vẫn có hai mục đích mà một chứng minh không đạt tới. Một là đưa các đối tượng chính của lý thuyết số hiện đại vào Mathlib, ở một dạng mà người khác dùng được. Hai là một tài liệu trong đó người ta có thể khám phá chứng minh hiện đại, từng nút một. Một chứng minh dài 13 triệu dòng mà không ai đọc thì đã được kiểm tra, nhưng nó không giải thích. Bản thiết kế của dự án được viết cho con người.

::: check chk:blue-flt
1. Vì sao kế hoạch chỉ cần các số mũ nguyên tố $p \ge 5$?
2. Quy một định lý về các kết quả của những năm 1980 nghĩa là gì? Những nút nào của @fig:blue-flt-plan là đã cho?
3. Hãy nêu một mục tiêu của dự án FLT mà một chứng minh hình thức đầy đủ không đạt tới.
:::
