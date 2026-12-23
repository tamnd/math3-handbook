---
title: "Ghi chú"
source: content/N8-fourier-analysis/04-series-at-work/notes.md
source_hash: "185a7e8d"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cuốn sách năm 1822 của Fourier giải phương trình truyền nhiệt bằng chuỗi lượng giác, và vòng tròn là một trong những ví dụ đầu tiên của nó [@fourier1822].

Năm 1902, Hurwitz đưa ra hai chứng minh bằng chuỗi Fourier: một cho các đường cong lồi bằng hàm tựa, và chứng minh của Mục 4.3 cho mọi đường cong đóng có độ dài hữu hạn [@hurwitz1902]. Bài báo của ông cũng chứa bất đẳng thức của Mục 4.2. Bất đẳng thức này mang tên Wirtinger, người có chứng minh được Blaschke công bố trong cuốn sách năm 1916 của ông về đường tròn và mặt cầu [@blaschke1916].

Bohl, Sierpiński và Weyl đã độc lập chứng minh vào các năm 1909 và 1910 rằng các bội của một số vô tỉ phân bố đều modulo $1$ [@bohl1909; @sierpinski1910; @weyl1910]. Bài báo năm 1916 của Weyl định nghĩa sự phân bố đều modulo $1$ trong trường hợp tổng quát, chứng minh tiêu chuẩn bằng các tổng mũ, và xử lý các đa thức bằng phép lấy hiệu của @exr:fwrk-weyl-differencing [@weyl1916]. Định lý hiệu năm 1931 của van der Corput biến bước chuyển từ đa thức bậc $d$ sang bậc $d + 1$ thành một nguyên lý tổng quát [@kuipers1974, Chapter 1].

Năm 1881, Newcomb nhận thấy những trang đầu của các bảng lôgarit bị mòn nhiều hơn những trang cuối, và phát biểu quy luật $\log_{10}(1 + \frac1d)$ [@newcomb1881]. Benford tìm lại nó vào năm 1938.

Weierstrass trình bày hàm của ông trước Viện Hàn lâm Berlin năm 1872, và du Bois-Reymond công bố nó năm 1875 [@duboisreymond1875]. Các trung bình trễ của Mục 4.7 mang tên de la Vallée Poussin, người đã dùng chúng trong lý thuyết xấp xỉ tốt nhất bằng đa thức lượng giác.

## Đi tiếp từ đây

Chương 7 chứng minh công thức tổng Poisson và từ đó suy ra đẳng thức $\sum_n e^{-n^2 t} e^{in\theta} = \sqrt{\pi/t} \sum_k e^{-(\theta - 2\pi k)^2/4t}$, cho thấy $H_t > 0$. Chương 12 giải phương trình truyền nhiệt trên $\mathbb{R}^n$, nơi nhân là hàm Gauss, và N9 xét nó trên các miền tổng quát.

Độ lệch của Mục 4.8 đo chất lượng của các tập điểm dùng cho tích phân số trong các phương pháp tựa Monte Carlo.

## Sách khác

[@steinshakarchi2003a, Chapter 4] trình bày cùng bốn ứng dụng này ở mức độ của chương này. [@korner1988, Part I] chứng minh định lý phân bố đều của Weyl trong một chương ngắn kèm lịch sử của nó. [@kuipers1974, Chapters 1 and 2] là tài liệu tham khảo về sự phân bố đều modulo $1$, với định lý van der Corput, độ lệch và bất đẳng thức Erdős-Turán.

Mathlib có hệ số của đạo hàm trên một khoảng dưới tên `fourierCoeffOn_of_hasDerivAt`, được dùng trong @exr:fwrk-lean, và đẳng thức Parseval trên `AddCircle T` dưới tên `tsum_sq_fourierCoeff` [@mathlib2026]. Phép quay đường tròn một góc $a$ là ergodic đúng khi $a$ có cấp vô hạn, `AddCircle.ergodic_add_left`. Nhân nhiệt trên đường tròn là hàm theta Jacobi `jacobiTheta₂` tại $z = \theta/2\pi$ và $\tau = it/\pi$. Trường hợp Gauss của công thức tổng Poisson là `Real.tsum_exp_neg_mul_int_sq`. Mathlib chưa có tiêu chuẩn Weyl, bất đẳng thức Wirtinger hay bất đẳng thức đẳng chu.
