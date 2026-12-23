---
title: "Tổng mũ"
source: content/T3-analytic-number-theory/09-exponential-sums/index.md
source_hash: "511dbf1c"
translator: agent
reviewed_by: ""
---

Hãy đi trong mặt phẳng với các bước dài 1. Bước thứ $n$ đi theo hướng của góc $2\pi x_n$, với một dãy số thực $x_1, x_2, \dots$ Sau $N$ bước, bạn đứng tại điểm $\sum_{n \le N} e(x_n)$, trong đó $e(x) = e^{2\pi i x}$. @fig:anex-opening cho thấy ba chuyến đi như vậy với 1000 bước. Cả ba đều dùng cùng một số $\alpha = \frac{\sqrt 5 - 1}{2}$.

::: figure fig:anex-opening {fig=t3-anex-opening width=0.98}
Các tổng riêng của $e(n\alpha)$, $e(n^2\alpha)$ và $e(p\alpha)$ với 1000 số nguyên dương $n$ đầu tiên và 1000 số nguyên tố $p$ đầu tiên. Chấm đen là điểm xuất phát, và chấm rỗng là điểm cuối. Tỉ lệ của ba hình không giống nhau: đoạn thẳng làm thước có độ dài 1 ở hình bên trái và độ dài 10 ở hai hình kia.
:::

Chuyến đi thứ nhất không bao giờ ra khỏi một đường tròn có bán kính nhỏ hơn 1. Hai chuyến kia trông như những chuyến đi với các bước ngẫu nhiên: sau 1000 bước, chuyến thứ hai cách điểm xuất phát 32.8, và $\sqrt{1000} = 31.6$. Nhưng ở đây không có gì là ngẫu nhiên, và ta muốn chứng minh rằng chuyến đi ở lại gần điểm xuất phát.

Nhiều sai số trong lý thuyết số là các tổng loại này: sai số trong bài toán ước số Dirichlet, độ lớn của $\zeta(\frac12 + it)$, và cách các số $p\alpha$ trải ra modulo 1. Cận tầm thường cho $N$ số hạng là $N$, và mỗi lần cải tiến cận này lại cho một định lý.

## Mục tiêu

Sau chương này bạn có thể:

- chặn các tổng bằng phép lấy hiệu Weyl và bằng các tiêu chuẩn đạo hàm của van der Corput;
- chứng minh $\zeta(\frac12 + it) = O(t^{1/6} \log t)$, miền không chứa không điểm của Littlewood, và số mũ $\frac13$ trong bài toán ước số và bài toán đường tròn;
- chặn các tổng theo số nguyên tố bằng đồng nhất thức Vaughan, và chứng minh rằng $p\alpha$ phân bố đều modulo 1 với mọi $\alpha$ vô tỉ;
- chặn một tổng Kloosterman và một tổng không đầy đủ;
- tính các tổng như vậy với một triệu số hạng.

## Kiến thức cần có

Từ các Chương 1, 2 và 6, ta dùng phép lấy tổng từng phần (@thm:ands-partial-summation), một tổng hữu hạn cho $\zeta(s)$ (@lem:anzf-approximation) và @thm:anzr-general-region. Mục 9.7 dùng định lý Siegel-Walfisz của Chương 8. Từ T1, ta dùng tích chập của các hàm số học (@def:arf-convolution), các cận của Chebyshev (@thm:cheb-bounds) và phân số hội tụ (@thm:cfr-error).

Ta viết $\lVert x \rVert$ cho khoảng cách từ số thực $x$ tới số nguyên gần nhất. Vậy $0 \le \lVert x \rVert \le \frac12$, $\lVert -x \rVert = \lVert x \rVert$ và $\lVert x + y \rVert \le \lVert x \rVert + \lVert y \rVert$.
