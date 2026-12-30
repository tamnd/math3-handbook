---
title: "Mở rộng ánh xạ"
source: content/G27-dimension-and-continua/09-absolute-retracts/01-anrs-opening.md
source_hash: "ce641766"
translator: agent
reviewed_by: ""
---

Các ánh xạ từ một tập đóng vào một khoảng mở rộng được lên cả không gian. Các ánh xạ vào một đường tròn thì không nhất thiết mở rộng được. Mục này chỉ ra cả hai sự kiện đó và đặt câu hỏi: những không gian đích nào hành xử giống như khoảng?

Trong chương này, $X$ là một không gian khả mêtric và $A \subseteq X$ là một tập đóng. Theo định lý Stone (@thm:metz-stone), một không gian khả mêtric là paracompact và Hausdorff, nên nó chuẩn tắc (@thm:metz-paracompact-normal). Với một ánh xạ $f \colon A \to Y$, một ánh xạ $F \colon X \to Y$ với $F = f$ trên $A$ là một mở rộng của $f$.

## Khoảng và khối lập phương

Theo định lý Tietze (@thm:ury-tietze), mỗi ánh xạ $f \colon A \to [-1, 1]$ có một mở rộng $F \colon X \to [-1, 1]$. Một phép đổi biến afin cho cùng kết quả với mỗi đoạn đóng $[a, b]$, và @thm:ury-tietze-unbounded cho kết quả đó với các ánh xạ vào $\mathbb{R}$.

Một ánh xạ $f = (f_1, \dots, f_n)$ từ $A$ vào $\mathbb{R}^n$ liên tục khi và chỉ khi mỗi tọa độ $f_i$ liên tục. Vậy ta mở rộng mỗi $f_i$ thành $F_i$, và $F = (F_1, \dots, F_n)$ mở rộng $f$. Nếu mỗi $f_i$ nhận giá trị trong $[0, 1]$ thì ta chọn mỗi $F_i$ nhận giá trị trong $[0, 1]$. Vậy mỗi ánh xạ vào khối lập phương $I^n = [0, 1]^n$ mở rộng được lên $X$. @sec:anrs-examples làm điều tương tự cho khối lập phương Hilbert.

## Đường tròn

Cho $X = D^2$, $A = S^1$ và cho $f$ là ánh xạ đồng nhất của $S^1$. Một mở rộng $F \colon D^2 \to S^1$ sẽ là một phép co rút của $D^2$ lên $S^1$, mà phép co rút như vậy không tồn tại (@cor:fgrp-no-retraction). Nhưng $f$ mở rộng được lên tập mở $U = D^2 \setminus \{ 0 \}$, bởi $F(x) = x / |x|$ (@fig:anrs-opening).

Đây là bức tranh chung cho đường tròn. Mỗi ánh xạ từ một tập đóng vào $S^1$ mở rộng được lên một tập mở nào đó chứa tập đóng ấy (@sec:anrs-examples). Nó không nhất thiết mở rộng được lên cả không gian.

## Câu hỏi

Các ví dụ này gợi ra hai câu hỏi về một không gian khả mêtric $Y$.

1. Có phải mỗi ánh xạ $f \colon A \to Y$, từ mỗi tập đóng $A$ của mỗi không gian khả mêtric $X$, đều mở rộng được lên $X$?
2. Có phải mỗi ánh xạ như vậy đều mở rộng được lên một tập mở $U \supseteq A$ nào đó của $X$?

@sec:anrs-ar-ae chỉ ra rằng câu trả lời cho câu hỏi 1 là có khi và chỉ khi $Y$ là một co rút tuyệt đối theo nghĩa của @sec:anrs-definitions, và câu trả lời cho câu hỏi 2 là có khi và chỉ khi $Y$ là một co rút lân cận tuyệt đối. Các khoảng và các khối lập phương thỏa 1, đường tròn thỏa 2 mà không thỏa 1, còn bông tai Hawaii của @sec:anrs-earring không thỏa câu nào.

::: check chk:anrs-opening
1. Cho $A = \{ -1, 1 \} \subseteq [-1, 1]$ và cho $f \colon A \to \{ -1, 1 \}$ là ánh xạ đồng nhất. Ánh xạ $f$ có mở rộng được thành một ánh xạ $[-1, 1] \to \{ -1, 1 \}$ không? Nó có mở rộng được lên một tập mở chứa $A$ không?
2. Cho $f \colon A \to S^1$ là $f(a) = (\cos 2 \pi g(a), \sin 2 \pi g(a))$ với một ánh xạ $g \colon A \to \mathbb{R}$. Vì sao $f$ mở rộng được lên $X$?
3. Vì sao chứng minh cho các khối lập phương không cần ý tưởng mới nào cho hộp $[0, 1] \times [-1, 2]$?
:::
