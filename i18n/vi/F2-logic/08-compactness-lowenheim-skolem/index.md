---
title: Tính compact và các định lý Löwenheim-Skolem
source: content/F2-logic/08-compactness-lowenheim-skolem/index.md
source_hash: "2d986451"
translator: agent
reviewed_by: ""
---

Chương 7 đã chứng minh rằng mỗi lý thuyết phi mâu thuẫn có một mô hình. Chương này hỏi các mô hình của một lý thuyết trông như thế nào, và các câu trả lời cho thấy logic bậc nhất nói được gì và không nói được gì. Hai công cụ cho phần lớn các câu trả lời. Định lý compact nói rằng một tập câu có mô hình ngay khi mỗi phần hữu hạn của nó có mô hình. Các định lý của Löwenheim và Skolem nói rằng một lý thuyết có một mô hình vô hạn thì có mô hình ở nhiều cỡ vô hạn khác nhau.

Ví dụ đầu tiên cho thấy phương pháp. Lấy mọi câu đúng trong các số tự nhiên, thêm một hằng mới $c$, và thêm các câu $c > 0$, $c > 1$, $c > 2$, v.v. Mỗi phần hữu hạn của tập này có một mô hình: các số tự nhiên, với $c$ là một số lớn hơn hữu hạn số mà phần đó nhắc tới. Theo tính compact, cả tập có một mô hình. Trong mô hình đó $c$ lớn hơn mỗi số $0, 1, 2, \dots$, nên mô hình đó không phải là các số tự nhiên. Nhưng nó thỏa mỗi câu mà các số tự nhiên thỏa. @fig:lsk-opening cho thấy bức tranh này.

::: figure fig:lsk-opening {fig=f2-lsk-opening width=0.95}
Một mô hình của mọi câu đúng trong $\mathbb{N}$, có thêm một phần tử. Giá trị của các chữ số hình thức $\bar{0}, \bar{1}, \bar{2}, \dots$ tạo thành một bản sao của $\mathbb{N}$ ở bên trái. Phần tử $c$ nằm trên tất cả chúng. Mỗi phần hữu hạn của lý thuyết, như $\{\bar{0} < c, \bar{1} < c, \bar{2} < c\}$, có một mô hình trong $\mathbb{N}$ với $c = 3$, và tính compact cho một mô hình của mọi phần cùng một lúc.
:::

@sec:lsk-compactness chứng minh tính compact từ định lý đầy đủ, và @sec:lsk-uses áp dụng nó. @sec:lsk-ultraproducts cho một chứng minh thứ hai, không dùng phép suy dẫn: nó dựng một mô hình của cả tập từ các mô hình của các phần hữu hạn, với một siêu lọc của Chương 2 để quyết định câu nào đúng. @sec:lsk-elementary so sánh hai cấu trúc qua các công thức mà chúng thỏa. @sec:lsk-downward và @sec:lsk-upward chứng minh hai định lý của Löwenheim và Skolem, và @sec:lsk-limits liệt kê những gì logic bậc nhất không nói được.

## Mục tiêu

Học xong chương này, bạn có thể:

- phát biểu định lý compact và chứng minh nó từ định lý đầy đủ;
- dùng tính compact để dựng mô hình vô hạn, mô hình đặc số $0$ từ các mô hình có đặc số lớn, và mô hình của số học có một phần tử vô hạn;
- định nghĩa siêu tích, chứng minh định lý Łoś, và dùng nó để chứng minh tính compact lần thứ hai;
- định nghĩa tương đương sơ cấp, cấu trúc con sơ cấp và phép nhúng sơ cấp, và áp dụng tiêu chuẩn Tarski-Vaught;
- chứng minh định lý Löwenheim-Skolem đi xuống bằng hàm Skolem, và giải thích nghịch lý Skolem;
- chứng minh định lý Löwenheim-Skolem đi lên bằng các hằng mới và tính compact;
- chỉ ra rằng tính hữu hạn, thứ tự tốt và cấu trúc của các số tự nhiên không nói được bằng câu bậc nhất.

## Kiến thức cần có

Bạn cần Chương 7: định lý tồn tại mô hình và định lý đầy đủ (@thm:henk-model-existence, @thm:henk-completeness, @cor:henk-countable-model), và với ngôn ngữ có cỡ bất kỳ, @prop:henk-any-language. Từ Chương 6 bạn cần @cor:fnd-consistent-if-model. Từ Chương 5 bạn cần cấu trúc, sự thỏa mãn và mô hình (@def:fol-structure, @def:fol-satisfaction, @thm:fol-coincidence, @def:fol-model, @prop:fol-at-least-n), cấu trúc con và đẳng cấu (@def:fol-substructure, @prop:fol-substructure-qf, @def:fol-isomorphism, @thm:fol-isomorphism-invariance). Từ Chương 2 bạn cần lọc và siêu lọc (@def:bool-filter, @def:bool-ultrafilter, @prop:bool-ultrafilter-char) và bổ đề siêu lọc (@thm:bool-ultrafilter-lemma). Từ F1 bạn cần [[countable-set|tập đếm được]] và hợp của chúng (@prop:card-product-countable, @prop:card-countable-union) và phép so sánh cỡ (@def:card-at-most).
