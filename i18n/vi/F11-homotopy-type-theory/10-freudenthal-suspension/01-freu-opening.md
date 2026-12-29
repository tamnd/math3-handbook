---
title: "Một quy luật trong một bảng"
source: content/F11-homotopy-type-theory/10-freudenthal-suspension/01-freu-opening.md
source_hash: "a750667f"
translator: agent
reviewed_by: ""
---

@fig:freu-table ghi các nhóm $\pi_k(S^n)$ với $k \le 8$ và $n \le 6$. Một vài nhóm trong số đó đến từ Chương 8, Chương 9 và từ chương này. Phần lớn là các kết quả cổ điển về các không gian. Ta trích dẫn chúng từ Toda [@toda1962] và đối chiếu với một nguồn thứ hai [@hottbook2013, Table 8.1]. Cuốn sách này không chứng minh ô nào trong các ô được trích dẫn đó.

Hãy đọc bảng dọc theo các dải, từ trên bên trái xuống dưới bên phải. Một bước xuống dưới và một bước sang phải đổi $(n, k)$ thành $(n + 1, k + 1)$, nên giữ nguyên hiệu $s := k - n$, gọi là thân. Đường chéo $s = 0$ chứa $\mathbb{Z}$ tại mỗi ô. Dải $s = 1$ chứa $0$, $\mathbb{Z}$, rồi $\mathbb{Z}/2$ tại mỗi ô về sau. Dải $s = 3$ chứa $0$, $\mathbb{Z}/2$, $\mathbb{Z}/12$, $\mathbb{Z} \times \mathbb{Z}/12$, rồi $\mathbb{Z}/24$. Mỗi dải thay đổi một lúc rồi giữ nguyên, trong phạm vi của bảng.

Một dải ổn định từ đâu? Hãy đánh dấu lần thay đổi cuối cùng trên mỗi dải. Trên dải $s = 1$, lần thay đổi cuối cùng là từ $n = 2$ sang $n = 3$, còn trên dải $s = 3$ là từ $n = 4$ sang $n = 5$. Trong cả hai trường hợp, các nhóm trùng nhau từ $n = s + 2$ trở đi, tức là với $k \le 2n - 2$. Chương trình Go của @exr:freu-stable-table tìm các chỗ thay đổi trong dữ liệu, và không dải nào của bảng vi phạm quy luật này.

Chương này chứng minh quy luật đó cho các kiểu. Công cụ là ánh xạ $\sigma : X \to \Omega \Sigma X$ của @thm:hits-suspension-loops, đưa một điểm tới một vòng đi qua hai cực của phép treo. Định lý Freudenthal nói rằng $\sigma$ là $2n$-liên thông khi $X$ là $n$-liên thông. Cùng với dãy khớp dài của Chương 9, điều này cho các đẳng cấu $\pi_k(S^n) \cong \pi_{k+1}(S^{n+1})$ với $k \le 2n - 2$, và do đó $\pi_n(S^n) \cong \mathbb{Z}$ với mọi $n \ge 1$.

Chứng minh gồm ba phần. @sec:freu-wedge mở rộng hai ánh xạ trên hai trục của một tích ra toàn bộ tích đó. @sec:freu-codes dựng một họ mã trên các đường xuất phát từ cực bắc, giống như Chương 8 đã làm cho đường tròn. @sec:freu-proof chỉ ra rằng mỗi kiểu mã đều co rút được.

::: check chk:freu-opening

1. Trên dải $s = 0$ của @fig:freu-table có những nhóm nào?
2. Trong bảng, dải $s = 2$ giữ nguyên từ $n$ nào trở đi?
3. $\pi_7(S^4)$ có nằm trong phần được tô màu không?
:::
