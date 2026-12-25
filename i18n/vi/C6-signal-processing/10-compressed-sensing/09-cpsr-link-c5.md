---
title: "Các phép chiếu và các bảng có chỗ trống"
source: content/C6-signal-processing/10-compressed-sensing/09-cpsr-link-c5.md
source_hash: "ede94fc5"
translator: agent
reviewed_by: ""
---

Hai phương pháp của khoa học dữ liệu trong C5 dùng cùng những ý tưởng này.

## Phép chiếu ngẫu nhiên và hoàn thiện ma trận {#sec:cpsr-c5-link link=C5}

*Phép chiếu ngẫu nhiên.* Bổ đề Johnson-Lindenstrauss (@thm:jll-lemma) đưa $n$ điểm của $\mathbb{R}^d$ vào một không gian có số chiều nhỏ bằng một ma trận ngẫu nhiên và giữ mọi khoảng cách, sai khác một thừa số $1 \pm \varepsilon$. Chứng minh của nó dùng cận đuôi của @lem:cpsr-concentration, ở đó được viết cho một biến khi bình phương (@thm:jll-chi-squared), rồi dùng cận hợp trên các cặp điểm. Ở đó các vectơ là hiệu của các điểm, và chỉ có hữu hạn hiệu. Ở đây chúng là mọi vectơ thưa, có vô số vectơ như vậy, nên ta cần thêm công cụ thứ ba là lưới. C5 có cùng lập luận với lưới cho một không gian con trong @thm:jll-subspace, với số hàng $\frac{24}{\varepsilon^2} (d \log 9 + \log \frac2\delta)$. @thm:cpsr-gaussian là cận này cho $\binom Ns$ không gian con cùng một lúc. Lôgarit của số các không gian con là số hạng mới $s \log \frac{eN}{s}$. Dấu ngẫu nhiên dùng được ở cả hai nơi (@prop:jll-signs).

*Hoàn thiện ma trận.* Một bảng điểm đánh giá có nhiều chỗ trống, và ta muốn điền vào chúng. Nếu bảng đầy đủ là một ma trận $M$ có hạng nhỏ, nó có ít bậc tự do, cũng như một vectơ thưa. Các giá trị kỳ dị của $M$ tạo thành một vectơ thưa, và số các giá trị khác không là hạng. Tổng các giá trị kỳ dị, tức [[nuclear-norm|chuẩn hạt nhân]] (@def:mcp-nuclear), thay chỗ cho chuẩn 1. Bài toán khôi phục là tìm ma trận có chuẩn hạt nhân nhỏ nhất trùng với các phần tử đã biết.

| | Vectơ thưa | Ma trận có hạng nhỏ |
| --- | --- | --- |
| cái gì nhỏ | $\lVert x \rVert_0$ | $\operatorname{rank} M$ |
| bài toán lồi | $\lVert z \rVert_1$ nhỏ nhất | $\lVert Z \rVert_*$ nhỏ nhất |
| dữ liệu | $m$ tích ngẫu nhiên | $m$ phần tử ngẫu nhiên |
| điều có thể hỏng | các vectơ thưa trong không gian null | các ma trận có một phần tử lớn |
| số dữ liệu | $C k \log \frac Nk$ | $C r (n_1 + n_2) \log^2 n_2$ |

Có một khác biệt quan trọng. Các phần tử của một ma trận không phải là những hỗn hợp ngẫu nhiên. Ma trận chỉ có một số $1$ thì có hạng $1$, và ta không biết gì về nó cho đến khi ta thấy phần tử ấy (@prop:mcp-unrecoverable). Vậy các phép đo không có tính chất đẳng cự hạn chế đối với mọi ma trận có hạng nhỏ. Định lý của C5 (@thm:mcp-recovery) cần thêm một điều kiện về $M$, là tính phi kết hợp (@def:mcp-incoherence). Với vectơ cũng vậy: nếu ta đo từng thành phần riêng lẻ của $x$, ta chỉ tìm được một vectơ thưa $x$ nhờ may mắn. Vì thế máy chụp có được thuận lợi. Nó đo các hệ số Fourier, và mỗi hệ số là một hỗn hợp của mọi điểm của bức ảnh.

::: check chk:cpsr-link-c5
1. Với $n$ điểm, bổ đề Johnson-Lindenstrauss kiểm soát bao nhiêu hiệu?
2. Một ma trận $n \times n$ có hạng $r$ có $r(2n - r)$ bậc tự do. So sánh số này, với $n = 1000$ và $r = 5$, với số các phần tử.
3. Vectơ nào đóng vai trò của ma trận chỉ có một số $1$ khi ta đo các hệ số Fourier?
:::
