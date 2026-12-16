---
title: Ghi chú
source: content/N5-complex-analysis/01-holomorphic/notes.md
source_hash: "41ca7cb4"
translator: agent
reviewed_by: ""
---

## Lịch sử

Caspar Wessel, một nhà trắc địa người Na Uy, đã đọc trước Viện Hàn lâm Hoàng gia Đan Mạch năm 1797 một bài báo vẽ các số phức như các đoạn thẳng có hướng của mặt phẳng. Ông nhân hai đoạn bằng cách nhân độ dài và cộng góc của chúng, như trong @prop:hol-polar-product [@wessel1799]. Bài báo vẫn không được biết đến bên ngoài Đan Mạch suốt một thế kỷ. Jean-Robert Argand công bố cùng ý tưởng đó trong một cuốn sách nhỏ năm 1806 không ghi tên tác giả [@argand1806]. Gauss dùng các điểm của mặt phẳng cho số phức trong công trình của ông về các thặng dư trùng phương. Trong bản công bố năm 1831, ông giải thích các số $a + bi$ như các điểm của một dàn và đặt cho chúng tên số phức [@gauss1831].

Các phương trình của @thm:hol-cauchy-riemann xuất hiện trong công trình của d'Alembert và Euler về chất lưu và về tích phân, và Cauchy dùng chúng trong nghiên cứu của ông về các tích phân có cận phức. Riemann lấy các phương trình này làm định nghĩa của một hàm biến phức trong luận án năm 1851 của ông. Ông chứng tỏ rằng một hàm như vậy giữ nguyên góc, và ông nghiên cứu nó qua phần thực và phần ảo, hai phần này thỏa phương trình Laplace [@riemann1851]. Điều kiện của @thm:hol-cr-sufficient, với các đạo hàm riêng liên tục, là điều kiện có trong phần lớn các sách. Năm 1923 Looman hỏi điều gì còn lại khi chỉ biết các đạo hàm riêng tồn tại, và đưa ra ví dụ của @exr:hol-looman [@looman1923]. Năm 1898 Hurwitz chứng minh rằng một phép nhân với $|xy| = |x||y|$ chỉ tồn tại trên $\mathbb{R}^n$ khi $n = 1, 2, 4, 8$ [@hurwitz1898]. Các quaternion và các octonion cho các phép nhân như vậy khi $n = 4$ và $n = 8$, và @exr:hol-no-three chứng minh trường hợp $n = 3$.

## Đi tiếp từ đây

Chương 2 định nghĩa hàm mũ, hàm sin và hàm côsin của một số phức bằng chuỗi lũy thừa và chứng minh rằng $e^{i\theta} = \cos\theta + i\sin\theta$. Chương đó tìm lôgarit trên mặt phẳng bị cắt dọc nửa trục thực âm, nơi @prop:hol-arg-continuous cho phần ảo của nó. Chương 3 tích phân các hàm chỉnh hình dọc các đường cong. Chương 4 chứng minh rằng các hàm chỉnh hình có đạo hàm mọi cấp, nên các đạo hàm cấp hai trong @cor:hol-harmonic-parts luôn tồn tại. Chương 8 bắt đầu từ hệ quả đó và giải bài toán Dirichlet trong đĩa. Chương 9 dùng mặt cầu Riemann cho các phép biến đổi Möbius, mà @exr:hol-inversion-sphere giới thiệu qua $1/z$. N15 nghiên cứu các hàm nhiều biến phức, nơi các phương trình Cauchy-Riemann đúng theo từng biến.

## Sách khác

[@ahlfors1979, Chapter 1] trình bày số phức, mặt cầu và hình học của mặt phẳng, và [@ahlfors1979, Chapter 2] trình bày các hàm giải tích và các phương trình Cauchy-Riemann. [@steinshakarchi2003, Chapter 1] bao quát cùng nội dung trong ít trang hơn và đi tiếp tới chuỗi lũy thừa. [@needham2023] vẽ đạo hàm phức như một phép quay và kéo giãn nhỏ, như trong @fig:hol-small-square, và dùng các hình như vậy suốt cuốn sách. Trong Mathlib, số phức là `Complex`, với `Complex.normSq`, `Complex.mul_conj` và `Complex.conj_conj`. Môđun là chuẩn, với `norm_mul` và `norm_add_le`. Acgumen chính là `Complex.arg`, với `Complex.neg_pi_lt_arg`, `Complex.arg_le_pi` và `Complex.norm_mul_exp_arg_mul_I`. Mặt phẳng mở rộng là `OnePoint ℂ`, và `onePointEquivSphereOfFinrankEq` và `stereographic'` cho mặt cầu và phép chiếu. Đạo hàm phức là `HasDerivAt` và `DifferentiableAt`, và `HasDerivAt.real_of_complex` và `HasDerivAt.complexToReal_fderiv` cho đạo hàm thực của @thm:hol-cauchy-riemann. Hàm chỉnh hình và hàm nguyên là `DifferentiableOn` và `Differentiable`, và `conformalAt_iff_differentiableAt_or_differentiableAt_comp_conj` phát biểu rằng một ánh xạ giữ nguyên góc thì chỉnh hình hoặc phản chỉnh hình. Mathlib không có dạng nào của @thm:hol-cr-sufficient hay của @thm:hol-stereographic-circles [@mathlib2026].
