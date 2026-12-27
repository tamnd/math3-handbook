---
title: "Các hàm siêu bội"
source: content/N23-special-functions-asymptotics-approximation/07-hypergeometric-functions/index.md
source_hash: "9302572b"
translator: agent
reviewed_by: ""
---

Hãy lấy chuỗi của $\ln(1 + x)$, của $\arcsin x$, của $(1 - x)^{-a}$ và của chu kỳ một con lắc. Trong mỗi chuỗi này, tỉ số của hai số hạng liên tiếp là một hàm hữu tỉ của $n$. Với ba hàm đầu tiên, ta biết các dạng đóng, còn với con lắc thì không có dạng đóng nào. Một chuỗi có ba tham số chứa cả bốn chuỗi đó. Đây là hàm siêu bội $F(a, b; c; z)$, đối tượng của chương này, và @fig:hygf-members cho thấy sáu trường hợp.

::: figure fig:hygf-members {fig=n23-hygf-members width=1}
Sáu hàm $F(a, b; c; x)$ với $-1 < x < 1$. Bên trái: các tham số $(1, b; b)$, $(1, 1; 2)$ và $(\frac12, \frac12; 1)$. Các hàm này tiến tới vô cùng tại 1, hàm thứ nhất như một lũy thừa và hai hàm kia như một lôgarit. Bên phải: $(\frac12, \frac12; \frac32)$, $(-\frac12, b; b)$ và đa thức $(-2, 3; 1)$. Các hàm này có giới hạn tại 1.
:::

Ta được lợi gì từ hàm tổng quát? Chuỗi của hàm này chỉ hội tụ với $|z| < 1$, và các hệ số của chuỗi là sơ cấp. Mọi điều khác về hàm này đều cần một cách mô tả thứ hai. Ta dùng ba cách: một tích phân trên $[0, 1]$, một phương trình vi phân với các điểm kỳ dị $0$, $1$ và $\infty$, và một tích phân của các hàm gamma dọc theo một đường thẳng đứng. Cách thứ nhất cho hàm trên toàn mặt phẳng bỏ đi vết cắt $[1, \infty)$, và cho giá trị tại 1. Cách thứ hai nối dáng điệu tại 0 với dáng điệu tại 1 và tại vô cùng. Cách thứ ba cho thấy khai triển tại 0 và khai triển tại vô cùng là hai mặt của cùng một tích phân.

Kết quả là những công thức dùng được để tính toán. Tổng bình phương của các hệ số nhị thức chỉ cần một dòng. Chu kỳ của một con lắc lên đến gần vị trí cao nhất được tính từ một lôgarit. Phép biến đổi Landen làm tăng gấp đôi số chữ số đúng sau mỗi bước. Nếu một tham số tiến tới vô cùng, ta được các hàm hợp lưu. Trong số đó có hàm sai số, hàm gamma không đầy đủ và các hàm Bessel. Mục cuối cùng nói rõ cần dùng công thức nào cho $z$ nào.

## Mục tiêu

Sau chương này bạn có thể:

- tìm các tham số của một chuỗi siêu bội từ tỉ số của hai số hạng;
- thác triển $F$ từ đĩa đơn vị lên mặt phẳng bỏ đi $[1, \infty)$, và cho giá trị của hàm tại 1;
- tính các tổng của hệ số nhị thức bằng các tổng Vandermonde, Pfaff và Saalschütz;
- biến đổi $F$ sang một đối số khác, và nối các dáng điệu của hàm tại $0$, $1$ và $\infty$ với nhau;
- nói được khi nào một lôgarit xuất hiện, và tìm hệ số của lôgarit đó;
- tính $K(k)$ bằng trung bình cộng-nhân, và viết $K(k)$ bằng các hàm theta;
- nêu các khai triển tiệm cận của $M(a, c, z)$ và $U(a, c, z)$, cùng với các hình quạt mà trong đó các khai triển này đúng;
- viết $F$ dưới dạng một tích phân Mellin-Barnes, và dời đường lấy tích phân để được một chuỗi;
- chọn một công thức tốt để tính $F(a, b; c; z)$, và thấy các chữ số bị mất ở đâu.

## Kiến thức cần có

Từ N1 bạn cần tiêu chuẩn Weierstrass về hội tụ đều (@thm:weierstrass-m-test). Từ N4 bạn cần phương pháp Frobenius (@sec:frob-method) và hàm Bessel $J_\nu$ (@def:frob-bessel). Các bài tập dùng các đa thức Legendre (@def:frob-legendre-poly) và các đa thức Hermite (@eq:frob-hermite).

Từ N5 bạn cần chuỗi nhị thức (@prop:cps-binomial), định lý Cauchy (@thm:cint-simply-connected), [[identity-theorem|định lý đồng nhất]] (@thm:cif-identity), định lý Weierstrass về giới hạn (@thm:cif-weierstrass) và [[residue-theorem|định lý thặng dư]] (@thm:res-residue-theorem). Bạn cũng cần công thức phản xạ và tích phân Beta (@thm:gz-reflection, @prop:gz-beta-gamma), con lắc (@eq:ell-pendulum) và [[arithmetic-geometric-mean|trung bình cộng-nhân]] (@def:ell-agm). Từ N6 bạn cần định lý Fubini (@thm:fub-fubini). Một nhận xét về các hàm theta dùng quy luật biến đổi của chúng trong N8 (@thm:psum-theta).

Từ Chương 1 của cuốn này bạn cần ký hiệu Pochhammer (@eq:gmfn-pochhammer), các tích phân chỉnh hình trên nửa đường thẳng (@lem:gmfn-parameter), một công thức về tích (@thm:gmfn-rational-product) và [[digamma-function|hàm digamma]]. Từ Chương 2 bạn cần độ lớn của hàm gamma (@cor:eums-ratio, @cor:eums-vertical). Từ Chương 5 bạn cần khái niệm [[asymptotic-expansion|khai triển tiệm cận]]. Không chứng minh nào dùng Chương 3, 4 hay 6.

Với $x > 0$, ta ký hiệu lôgarit tự nhiên là $\ln x$. Với $z \ne 0$ phức, $\operatorname{Log} z = \ln |z| + i \operatorname{Arg} z$ là lôgarit chính với $-\pi < \operatorname{Arg} z \le \pi$, và $z^s = e^{s \operatorname{Log} z}$. Ta viết $\arg z$ nếu acgumen có thể ra ngoài khoảng này, và khi đó ta nói rõ ta lấy giá trị nào. Ở đây, *mặt phẳng có vết cắt* là $\mathbb{C} \setminus (-\infty, 0]$. Chữ $K$ chỉ tích phân eliptic đầy đủ với đối số là môđun $k$, và $k' = \sqrt{1 - k^2}$.
