---
title: "Tóm tắt"
source: content/F13-proof-theory/02-cuts-and-herbrand/summary.md
source_hash: "93b23189"
translator: agent
reviewed_by: ""
---

- Một dãy suy diễn là một tập hữu hạn các công thức ở dạng chuẩn phủ định, và nó thay cho phép tuyển của các công thức đó. Phủ định là một phép toán trên các công thức. Phép tính có sáu quy tắc: tiên đề, và, hoặc, với mọi, tồn tại, và cắt (@def:focl-calculus). Một tiên đề là một dãy suy diễn có các literal cùng nhau hằng đúng, và bao đóng tương đẳng kiểm tra điều này (@lem:focl-axioms).
- Phép làm yếu, phép thế và phép nghịch đảo của các quy tắc cho $\wedge$, $\vee$ và $\forall$ không thay đổi cận của chiều cao và cũng không thay đổi cận của hạng cắt (@lem:focl-inversion). Phép tính suy dẫn được những gì mà suy diễn tự nhiên suy dẫn được, kể cả khi có đẳng thức (@prop:focl-equivalent), và nó đầy đủ (@cor:focl-complete).
- Hai phép suy dẫn với chiều cao $a$ và $b$ và với một công thức cắt có hạng $\rho$ cho một phép suy dẫn với chiều cao $a + b$ và với các phép cắt có hạng nhỏ hơn (@lem:focl-reduction). Vì vậy có thể khử mọi phép cắt, và chiều cao $d$ với hạng cắt $\rho$ trở thành nhiều nhất là $2_\rho(d)$ (@thm:focl-cut-elimination). Khi không có cắt, chỉ các công thức con của dãy suy diễn cuối xuất hiện (@cor:focl-subformula).
- Nếu $\exists \vec x \, A$ suy ra được từ các tiên đề phổ dụng thì hữu hạn trường hợp riêng đóng của $A$ và của các tiên đề là đủ, và các hạng thức đứng trong mỗi phép suy dẫn không có cắt (@thm:focl-herbrand). Một phép tìm kiếm tìm được chúng, nhưng không có hàm tính được nào chặn độ sâu của chúng (@prop:focl-no-bound).
- Với một câu dạng tiền tố, dạng chuẩn Herbrand đặt các ký hiệu hàm mới thay cho các lượng từ phổ dụng. Câu đó suy dẫn được khi và chỉ khi dạng chuẩn Herbrand của nó suy dẫn được (@thm:focl-herbrand-general). Khi không có đẳng thức, một chương trình biến các trường hợp riêng trở lại thành một phép suy dẫn (@prop:focl-herbrand-finite).
- Các hàm Skolem cùng với các tiên đề của chúng cho một mở rộng bảo toàn (@thm:focl-skolem-conservative). Chứng minh dùng các mô hình. Không được mở rộng các lược đồ tiên đề cho các ký hiệu mới.
- Một tập suy dẫn được gồm các công thức dạng tiền tố có một phép suy dẫn trong đó mọi bước cho lượng từ đứng ở dưới một dãy suy diễn không có lượng từ (@thm:focl-midsequent).
- Từ một phép suy dẫn không có cắt của $A \to B$, ta đọc được một công thức nội suy trong ngôn ngữ chung, nếu không có ký hiệu hàm và không có đẳng thức (@thm:focl-interpolation).
- Các dãy suy diễn $G_k$ có các phép suy dẫn với chiều cao nhiều nhất là $8k + 11$ và với một phép cắt, còn mỗi phép suy dẫn không có cắt cần ít nhất $2_k$ trường hợp riêng của một tiên đề (@thm:focl-lower-bound). Vì vậy không có số hàm mũ cố định nào chặn được cái giá của việc khử cắt (@cor:focl-no-fixed-tower).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\neg A$ | phủ định của $A$, là một phép toán trên các công thức ở dạng chuẩn phủ định | @sec:focl-calculus |
| $A[t/x]$ | công thức $A$ với hạng thức $t$ thay cho biến tự do $x$ | @sec:focl-calculus |
| $\operatorname{rk}(A)$ | hạng của $A$, độ sâu của các dấu $\wedge$, $\vee$, $\forall$, $\exists$ trong $A$ | @sec:focl-calculus |
| $\vdash^{a}_{\rho} \Gamma$ | tập $\Gamma$ có một phép suy dẫn với chiều cao nhiều nhất là $a$ và với các công thức cắt có hạng nhỏ hơn $\rho$ | @sec:focl-calculus |
| $2_k$ | tháp gồm $k$ số $2$; ký hiệu $2_k(d)$ là tháp có $d$ ở trên đỉnh, và $2_k = 2_k(1)$ | @sec:focl-elimination |
| $A^H$ | dạng chuẩn Herbrand của $A$; tập $\Gamma^H$ gồm các dạng này của mọi câu thuộc $\Gamma$ | @sec:focl-skolem |
| $T^S$ | lý thuyết thu được từ $T$ bằng phép Skolem hóa, với một ký hiệu $f_\varphi$ cho mỗi công thức $\exists y \, \varphi$ | @sec:focl-skolem |
