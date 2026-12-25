---
title: "Ghi chú"
source: content/T5-local-fields/10-positive-characteristic/notes.md
source_hash: "61adf899"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1857, Dedekind viết về các đồng dư giữa các đa thức modulo một số nguyên tố $p$. Trong bài báo này, ông phát biểu luật thuận nghịch cho đa thức [@dedekind1857]. Trong luận án của mình, Artin nghiên cứu các mở rộng bậc hai của $\mathbb{F}_p(t)$ theo hình mẫu của $\mathbb{Q}(\sqrt m)$ [@artin1924]. Ông định nghĩa các hàm zeta của chúng và thấy rằng đó là các phân thức theo $p^{-s}$. Ông cũng kiểm tra phát biểu tương tự giả thuyết Riemann trong nhiều trường hợp. Weil chứng minh phát biểu này cho mọi đường cong, và cuốn sách của ông xuất bản năm 1948 [@weil1948b].

Carlitz tìm ra tác động của mình năm 1935 [@carlitz1935], và năm 1938 ông mô tả các đa thức thay cho các đa thức chia đường tròn [@carlitz1938]. Trong một thời gian dài, ít người biết đến các bài báo này. Năm 1974, Hayes dùng chúng để mô tả mọi mở rộng abel của $\mathbb{F}_q(t)$ [@hayes1974]. Cũng trong năm đó, Drinfeld công bố một cách xây dựng tổng quát hơn, và môđun Carlitz là ví dụ đầu tiên về môđun Drinfeld.

Định lý về các dạng trên các trường hữu hạn trả lời một câu hỏi của Artin. Năm 1935, Chevalley chứng minh rằng $0$ không thể là nghiệm duy nhất [@chevalley1935]. Warning tìm ra tính chia hết cho $p$, và bài báo của ông nằm ngay sau bài của Chevalley [@warning1935]. Tsen định nghĩa các tính chất $C_r$ năm 1936 [@tsen1936]. Lang gặp lại chúng trong luận án của mình, và ông chứng minh @thm:lpos-lang [@lang1952]. Giả thuyết về $\mathbb{Q}_p$ đứng vững khoảng ba mươi năm. Lewis chứng minh nó cho các dạng bậc ba [@lewis1952], còn Ax và Kochen chứng minh nó cho hầu hết $p$ [@axkochen1965]. Năm 1966, một ghi chú dài một trang của Terjanian đã bác bỏ giả thuyết này [@terjanian1966].

## Đi tiếp từ đây

Chương 11 trình bày các dạng toàn phương trên các trường địa phương, và ở đó năm biến là đủ với mỗi $\mathbb{Q}_p$. Trong T4, hàm zeta của một đường cong trên một trường hữu hạn trở lại, cùng với giả thuyết Riemann cho các đường cong elliptic. T6 trình bày chung các mở rộng abel của mọi trường địa phương và toàn cục. Các trường sinh bởi căn của đơn vị và các trường Carlitz là hai ví dụ tường minh của tập đó. Định lý Fontaine-Wintenberger là điểm xuất phát của T14, trong đó phép nghiêng so sánh cả các không gian.

Mathlib có định lý Chevalley-Warning cho một đa thức (`char_dvd_card_solutions`) và cho một họ đa thức (`char_dvd_card_solutions_of_sum_lt`). Mathlib cũng có định nghĩa `FunctionField` cho các mở rộng hữu hạn của $\mathbb{F}_q(t)$ [@mathlib2026]. Định lý Lang cho chuỗi Laurent là một việc còn để ngỏ cho phần Lean của bộ sách này.

## Sách khác

Cuốn [@rosen2002, Các chương 1 đến 4] trình bày các đa thức trên một trường hữu hạn, luật thuận nghịch và các hàm L của chúng. Chương 12 của cuốn này trình bày các trường Carlitz. Cuốn [@serre1979, Chương IV] có các điểm nhảy của các phương trình $y^p - y = a$ trong phần bài tập. Cuốn [@serre1973, Chương I] có chứng minh của định lý Chevalley-Warning mà ta đã trình bày theo. Cuốn sách nhỏ [@greenberg1969] viết về các dạng có nhiều biến. Nó có định lý Ax-Kochen và ví dụ của Terjanian.
