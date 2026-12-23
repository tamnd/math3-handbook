---
title: Chuỗi Fourier và hệ Haar
source: content/N7-functional-analysis/02-hilbert-spaces/06-hilb-fourier.md
source_hash: "ea8d3407"
translator: agent
reviewed_by: ""
---

A2 đã suy ra từ bất đẳng thức Bessel rằng $\sum_k 1/k^2 \le \pi^2/6$, và đã giả định đẳng thức xảy ra (@ex:cip-sawtooth). Mục này chứng minh điều đó bằng đẳng thức Parseval, rồi xây dựng hệ Haar gồm các hàm bậc thang.

Lấy $f(x) = x$ trên $[-\pi, \pi]$ và tích trong $\langle f, g \rangle = \frac{1}{2\pi} \int_{-\pi}^{\pi} \overline{f} g$. Với $e_n(x) = e^{i n x}$, tích phân từng phần cho $\langle e_0, f \rangle = 0$ và
$$ c_n = \langle e_n, f \rangle = \frac{1}{2\pi} \int_{-\pi}^{\pi} x e^{-i n x} \, dx = \frac{(-1)^n i}{n} \qquad (n \ne 0) . $$
Các số hạng ứng với $n$ và $-n$ gộp lại thành một hàm sin, và tổng Fourier bậc $N$ là
$$ S_N(x) = \sum_{0 < |n| \le N} c_n e^{i n x} = 2 \sum_{n = 1}^{N} \frac{(-1)^{n+1}}{n} \sin n x . $$
Ô bên trái của @fig:hilb-fourier vẽ $S_1$, $S_3$ và $S_{10}$. Theo @thm:hilb-decomposition, bình phương sai số là $\lVert x - S_N \rVert^2 = \lVert x \rVert^2 - \sum_{0 < |n| \le N} |c_n|^2 = \frac{\pi^2}{3} - 2 \sum_{n \le N} \frac{1}{n^2}$. Nó bằng $1.290$ với $N = 1$, $0.568$ với $N = 3$ và $0.190$ với $N = 10$.

::: figure fig:hilb-fourier {fig=n7-hilb-fourier width=0.95}
Trái: hàm $x$ trên $[-\pi, \pi]$ (màu đen) và các tổng Fourier $S_1$, $S_3$ và $S_{10}$ của nó. Mỗi tổng bằng $0$ tại $\pm \pi$, và gần $\pm \pi$ các tổng vượt quá. Phải: hàm $x^2$ và các tổng Fourier bậc $1$ và $3$ của nó, các tổng này gần với hàm trên cả khoảng.
:::

## Hệ lượng giác là đầy đủ

::: theorem thm:hilb-trig-complete (Hệ lượng giác)
Các hàm $e_n(x) = e^{i n x}$, $n \in \mathbb{Z}$, tạo thành một hệ trực chuẩn đầy đủ của $L^2[-\pi, \pi]$ với tích trong $\langle f, g \rangle = \frac{1}{2\pi} \int_{-\pi}^{\pi} \overline{f} g$.
:::

::: proof
Tính trực chuẩn là một phép tính tích phân trực tiếp. Về tính đầy đủ, xấp xỉ $f$ trong $L^2$ bởi một hàm liên tục có giá compact, cắt nó lại để nó triệt tiêu tại $\pm \pi$, rồi xấp xỉ đều kết quả bởi một đa thức lượng giác (@cor:sw-trigonometric). @exr:hilb-trig-complete đưa ra các chi tiết.
:::

::: lean thm:hilb-trig-complete
:::

Theo @thm:hilb-parseval, mỗi $f \in L^2[-\pi, \pi]$ là tổng của chuỗi Fourier của nó theo chuẩn của $L^2$, và $\lVert f \rVert^2 = \sum_{n \in \mathbb{Z}} |\langle e_n, f \rangle|^2$.

::: proposition prop:hilb-basel (Tổng nghịch đảo các bình phương)
$$ \sum_{n = 1}^{\infty} \frac{1}{n^2} = \frac{\pi^2}{6} . $$
:::

::: proof
Áp dụng đẳng thức Parseval cho $f(x) = x$. Các hệ số là $c_0 = 0$ và $|c_n|^2 = \frac{1}{n^2}$ với $n \ne 0$, và $\lVert f \rVert^2 = \frac{1}{2\pi} \int_{-\pi}^{\pi} x^2 \, dx = \frac{\pi^2}{3}$. Vậy $\frac{\pi^2}{3} = \sum_{n \ne 0} \frac{1}{n^2} = 2 \sum_{n \ge 1} \frac{1}{n^2}$.
:::

::: lean prop:hilb-basel
:::

Cùng các bước đó với $x^2$, có các hệ số $c_0 = \frac{\pi^2}{3}$ và $c_n = \frac{2 (-1)^n}{n^2}$, cho $\sum 1/n^4 = \pi^4/90$ trong @exr:hilb-basel-four.

## Hội tụ trong $L^2$ và tại từng điểm

Hội tụ trong $L^2$ cho biết rất ít về từng điểm riêng lẻ. Tại $x = \pi$ mỗi $S_N$ bằng $0$, trong khi $f(\pi) = \pi$. Tại $x = \frac{\pi}{2}$ các tổng cho $2 (1 - \frac13 + \frac15 - \dots) = \frac{\pi}{2}$, chuỗi Leibniz, nên tại đó chuỗi hội tụ về $f$. N3 đã chứng minh bằng định lý phạm trù Baire rằng chuỗi Fourier của một hàm liên tục nào đó phân kỳ tại $0$ (@cor:baire-fourier-divergence). Một tập sau về giải tích Fourier sẽ nghiên cứu sự hội tụ tại từng điểm.

## Hệ Haar

Chuỗi Fourier dùng các sóng trơn, và một bước nhảy của $f$ lan ra mọi hệ số. Hệ Haar dùng các bậc thang thay vào đó. Cho $\psi = \mathbf{1}_{[0, 1/2)} - \mathbf{1}_{[1/2, 1)}$ trên $[0, 1]$. Với $j \ge 0$ và $0 \le k < 2^j$, đặt
$$ \psi_{j,k}(x) = 2^{j/2} \, \psi(2^j x - k) . $$
Vậy $\psi_{j,k}$ bằng $2^{j/2}$ trên nửa trái và bằng $-2^{j/2}$ trên nửa phải của khoảng $[k 2^{-j}, (k + 1) 2^{-j})$, và bằng $0$ ở những chỗ khác. Hệ Haar là hằng số $1$ cùng với mọi $\psi_{j,k}$. @fig:hilb-haar vẽ tám hàm đầu tiên của nó.

::: figure fig:hilb-haar {fig=n7-hilb-haar width=0.95}
Tám hàm đầu tiên của hệ Haar trên $[0, 1]$: hằng số $1$ và các hàm $\psi_{j,k}$ ở các mức $j = 0, 1, 2$, với các độ cao $\pm 1$, $\pm \sqrt 2$ và $\pm 2$. Chúng sinh ra các hàm bậc thang có $8$ bậc bằng nhau.
:::

Hai hàm Haar cùng mức có giá rời nhau. Với hai mức $j < j'$, hàm $\psi_{j,k}$ là hằng trên giá của $\psi_{j',k'}$, và $\psi_{j',k'}$ có tích phân $0$. Vậy hệ Haar là trực giao, và $\int \psi_{j,k}^2 = 2^j \cdot 2^{-j} = 1$ làm cho nó trực chuẩn.

::: proposition prop:hilb-haar-complete (Hệ Haar là đầy đủ)
Hệ Haar là một hệ trực chuẩn đầy đủ của $L^2[0, 1]$. Với mỗi $n$, cho $V_n$ là không gian các hàm bậc thang là hằng trên mỗi khoảng $[m 2^{-n}, (m + 1) 2^{-n})$. Nó là bao tuyến tính của $1$ và các $\psi_{j,k}$ với $j < n$, và phép chiếu $P_{V_n} f$ lấy giá trị trung bình của $f$ trên mỗi khoảng này.
:::

::: lean prop:hilb-haar-complete
:::

@exr:hilb-haar-complete đưa ra chứng minh. Các hàm $1$ và $\psi_{j,k}$ với $j < n$ là $2^n$ vectơ trực chuẩn của $V_n$, và hợp của các $V_n$ là trù mật.

::: example ex:hilb-haar-x (Chuỗi Haar của $x$)
Cho $f(x) = x$. Khi đó $\langle 1, f \rangle = \frac12$ và $\langle \psi_{0,0}, f \rangle = \int_0^{1/2} x \, dx - \int_{1/2}^1 x \, dx = \frac18 - \frac38 = -\frac14$. Vậy $P_{V_1} f = \frac12 - \frac14 \psi_{0,0}$, hàm này bằng $\frac14$ trên $[0, \frac12)$ và bằng $\frac34$ trên $[\frac12, 1)$, tức là hai giá trị trung bình. Tương tự, $\langle \psi_{j,k}, f \rangle = -\frac14 \, 2^{-3j/2}$, và đẳng thức Parseval kiểm chứng điều này:
$$ \frac14 + \sum_{j \ge 0} 2^j \cdot \frac{1}{16} \, 2^{-3j} = \frac14 + \frac{1}{16} \cdot \frac43 = \frac13 = \int_0^1 x^2 \, dx . $$
Trên một bậc có độ dài $h$, trung bình bình phương của $x$ trừ giá trị trung bình của nó là $\frac{h^2}{12}$, nên $\lVert f - P_{V_n} f \rVert^2 = \frac{4^{-n}}{12}$.
:::

::: check chk:hilb-fourier
1. Hãy tìm các hệ số Fourier của $f = \mathbf{1}_{[0, \pi]}$ trên $[-\pi, \pi]$, và dùng đẳng thức Parseval để tìm $\sum_{n \text{ lẻ}, \, n > 0} \frac{1}{n^2}$.
2. Hãy tìm các hệ số Haar của $f = \mathbf{1}_{[0, 1/4)}$, và kiểm tra đẳng thức Parseval.
3. Các tổng Fourier của $x$ đều bằng $0$ tại $x = \pi$. Vì sao điều này không mâu thuẫn với $S_N \to f$ trong $L^2$?
:::
