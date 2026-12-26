---
title: "Những gì còn phải làm"
source: content/F9-forcing/12-forcing-proof-assistant/09-fpax-open.md
source_hash: "0bc15c33"
translator: agent
reviewed_by: ""
---

Máy đã kiểm tra những định lý nào của cuốn này? @fig:fpax-status trả lời cho chín định lý, theo những gì chúng tôi tìm thấy vào ngày 25 tháng 12 năm 2026.

::: figure fig:fpax-status {fig=f9-fpax-status width=0.95}
Chín định lý và ba hệ thống. Một chấm tô đặc là một chứng minh có bài công bố. Một vòng tròn rỗng là lời công bố của tác giả một kho mã công khai, và chúng tôi chưa kiểm tra lời công bố đó. Một gạch ngang nói rằng chúng tôi không tìm thấy chứng minh nào.
:::

::: example ex:fpax-count (Đếm các chương)
Năm trong chín dòng có một chấm tô đặc. Chúng thuộc bốn chương. Trong Chương 3, đó là con đường đến tiên đề chọn qua $\mathbf{L}$, trong Isabelle/ZF [@paulson2003], gồm hai phần của Mục 12.7 mà chương trình không nối lại. Trong Chương 5 và Chương 6, đó là định lý forcing hoặc dạng Boole của nó, một mô hình không có CH, và tính độc lập của CH [@han2020; @gunther2024]. Trong Chương 11, đó là tính xác định Borel, trong Lean 4 [@manthe2026]. Với bốn dòng còn lại, chúng tôi không tìm thấy gì đã được công bố: GCH trong $\mathbf{L}$, định lý Easton, một mô hình của tiên đề Martin, và định lý Scott về các bản số đo được. Chúng tôi đã tìm trên web và trong danh sách của Archive of Formal Proofs. Một lần tìm kiếm có thể bỏ sót điều gì đó.
:::

## Các lời công bố cho Lean 4

Lean 3 không còn được phát triển, và phiên bản kế tiếp, Lean 4, có cú pháp khác. Vì vậy chứng minh của Han và van Doorn phải được chuyển sang. Một số kho mã công khai nói rằng họ đã làm việc này. Chúng tôi nêu tên một kho mã [@klatzco2026]. Theo lời công bố của tác giả, việc chuyển mất khoảng một tuần với sự trợ giúp của một chương trình AI. Một kho mã lớn hơn [@xiang2026] công bố nhiều hơn: lớp $\mathbf{L}$ ở trong một mô hình đếm được với CH, định lý forcing, sự bảo toàn các bản số, và các forcing của Prikry và Lévy. Kho mã này nêu GCH trong $\mathbf{L}$ và các phép lặp giá hữu hạn là công việc cho tương lai. Chúng tôi đã đọc các phát biểu của các kho mã này vào ngày 25 tháng 12 năm 2026, và chúng tôi chưa biên dịch chúng. Bản thân Mathlib vào ngày này không có forcing, không có lớp $\mathbf{L}$ và không có bổ đề hệ Δ.

Để kiểm tra một lời công bố như vậy, bạn không đọc các chứng minh. Bạn đặt bốn câu hỏi. Tệp có biên dịch được không? Định lý cuối cùng dùng những tiên đề nào? Các định nghĩa của ZFC và CH có nói đúng những gì chúng phải nói không? Trong dòng cuối cùng có một giả thiết nào chính là định lý đó không?

## Việc này có ích gì?

Ta đã được gì?

- *Các danh sách chính xác.* Danh sách 22 thể hiện của Mục 12.7 đến từ một chương trình không chấp nhận “và cứ thế tiếp tục”.
- *Các phát biểu tốt hơn.* Một định nghĩa sai với tập rỗng bị phát hiện ngay trong ngày.
- *Nhìn lại các phương pháp.* Ngày nay các bài báo dùng giá trị Boole ít hơn mô hình đếm được. Với một chương trình kiểm tra kiểu, giá trị Boole là con đường ngắn hơn.
- *Sự tin cậy vào các chứng minh dài.* Các lập luận với forcing lặp có thể dài một trăm trang. Một thư viện đã được kiểm tra sẽ có ích nhất ở đó, và chính ở đó chúng tôi tìm thấy ít nhất.

Một chương trình kiểm tra kiểu không cho biết định lý nào thú vị, và nó không giải thích một chứng minh.

Nếu bạn muốn làm việc trong lĩnh vực này, trước hết hãy chọn một phần nhỏ, ví dụ tích của hai poset (Mục 7.5) hoặc ccc của một phép lặp giá hữu hạn (Chương 9). Cả hai cần ít logic và cần rất cẩn thận với các tên.

## Các giá trị dẫn đến đâu

Một $\mathbb{B}$-tên là một tập biến đổi trên $\mathbb{B}$. Với $\mathbb{B} = \operatorname{RO}(X)$, tập này biến đổi trên không gian $X$: trên mỗi tập mở, ta biết một số phần tử của nó. Một tập biến đổi trên các tập mở của một không gian là một *bó*. Cuốn F10 lấy các bó làm đối tượng và làm logic với chúng. Trong cuốn đó, các giá trị không nhất thiết tạo thành một đại số Boole.

::: check chk:fpax-open
1. Một kho mã chứa một định lý `cohen (h : ¬ Prf ZFC CH) : ¬ Prf ZFC CH`, và nó biên dịch được. Định lý này đã chứng minh điều gì?
2. Trong các định lý của cuốn này có gạch ngang ở cả ba cột, bạn sẽ thử định lý nào trước? Nêu hai thứ phải được viết ra trước định lý đó.
:::
