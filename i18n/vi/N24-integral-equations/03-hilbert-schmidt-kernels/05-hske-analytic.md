---
title: "Nhân giải tích"
source: content/N24-integral-equations/03-hilbert-schmidt-kernels/05-hske-analytic.md
source_hash: "f7d9215c"
translator: agent
reviewed_by: ""
---

Một nhân có đạo hàm mọi cấp có $n^r s_n \to 0$ với mọi $r$. Nếu nhân giải tích theo $x$, ta có thể nói nhiều hơn. Khi đó một chuỗi theo các đa thức Chebyshev hội tụ như một chuỗi hình học, và các tổng riêng của chuỗi ấy là các nhân suy biến.

Trong mục này, $J = [-1, 1]$. Phép đổi biến $x = a + \frac{b - a}{2} (t + 1)$ đưa mỗi đoạn $[a, b]$ về dạng này, và nhân mọi giá trị kỳ dị với cùng một hằng số. Với $\rho > 1$, đặt
$$ E_\rho = \Big\{ \frac12 \Big( w + \frac1w \Big) : 1 \le |w| < \rho \Big\} \subset \mathbb{C} . $$
Với $w = r e^{i \theta}$, điểm $\frac12 (w + \frac1w)$ là $\frac12 (r + \frac1r) \cos\theta + \frac{i}{2} (r - \frac1r) \sin\theta$. Vậy đường tròn $|w| = r$ biến thành một elip với các tiêu điểm $\pm 1$ và các bán trục $\frac12 (r + \frac1r)$ và $\frac12 (r - \frac1r)$. Tổng của hai bán trục là $r$. Đường tròn đơn vị biến thành đoạn $[-1, 1]$. Vậy $E_\rho$ là miền mở bên trong elip có tổng hai bán trục bằng $\rho$, như trong @fig:hske-ellipse.

::: figure fig:hske-ellipse {fig=n24-hske-ellipse width=0.72}
Các miền $E_\rho$ với $\rho = 1.5$, $\rho = 2$ và $\rho = 1 + \sqrt2$, cùng với các tiêu điểm chung $-1$ và $1$ của chúng. Các điểm $\pm i$ nằm trên biên của miền lớn nhất. Đó là các cực điểm của $\frac{1}{1 + x^2}$.
:::

::: theorem thm:hske-analytic (Giá trị kỳ dị của nhân giải tích) {lean="none: thư viện không có giá trị kỳ dị của toán tử tích phân"}
Cho $\rho > 1$, và cho $k$ là một hàm đo được trên $[-1, 1] \times I$. Giả sử rằng với hầu khắp $y \in I$, hàm $x \mapsto k(x, y)$ là thu hẹp lên $[-1, 1]$ của một hàm chỉnh hình trên $E_\rho$, và hàm chỉnh hình này có môđun không vượt quá $M(y)$ trên $E_\rho$, với $M \in L^2(I)$. Khi đó
$$ s_n(K) \le \frac{2 \sqrt2 \, \rho^2}{\rho - 1} \, \lVert M \rVert_{L^2(I)} \, \rho^{-n} \qquad (n \ge 1) . $$ {#eq:hske-analytic-bound}
:::

::: proof
Ý tưởng: ta chặn các hệ số Chebyshev của $k(\cdot, y)$ bằng một chuỗi Laurent, cắt chuỗi sau $N$ số hạng, và dùng xấp xỉ tốt nhất.

*Bước 1: các hệ số.* Cố định một $y$ như trong giả thiết, và viết $k(z, y)$ cho giá trị của thác triển tại $z \in E_\rho$. Hàm $F(w) = k(\frac12 (w + \frac1w), y)$ chỉnh hình trong hình vành khăn $\frac1\rho < |w| < \rho$, với $|F| \le M(y)$ và $F(\frac1w) = F(w)$. Theo @thm:laur-laurent, $F(w) = \sum_{n \in \mathbb{Z}} c_n w^n$, và vì các hệ số là duy nhất, $c_{-n} = c_n$. Công thức tích phân của $c_n$ trên đường tròn $|w| = r$ cho $|c_n| \le M(y) r^{-n}$ với mỗi $r < \rho$. Vậy $|c_n| \le M(y) \rho^{-n}$ với $n \ge 0$.

Đặt $w = e^{i\theta}$ và $x = \cos\theta$. Đa thức Chebyshev $T_n$ thỏa mãn $T_n(\cos\theta) = \cos n\theta$ (@def:sw-chebyshev-polynomial). Vậy
$$ k(x, y) = c_0 + \sum_{n \ge 1} c_n (e^{i n \theta} + e^{-i n \theta}) = c_0 + \sum_{n \ge 1} 2 c_n T_n(x) \qquad (-1 \le x \le 1) . $$ {#eq:hske-chebyshev}

*Bước 2: tính đo được.* Các hệ số $c_n$ phụ thuộc vào $y$. Vì $F(e^{i\theta})$ là hàm chẵn theo $\theta$, $c_n(y) = \frac1\pi \int_0^\pi k(\cos\theta, y) \cos n\theta \, d\theta$. Hàm $(\theta, y) \mapsto k(\cos\theta, y)$ đo được, và bị chặn bởi $M(y)$. Vậy $c_n$ đo được theo định lý Fubini, và $|c_n| \le M \rho^{-n}$ cho $c_n \in L^2(I)$.

*Bước 3: cắt chuỗi.* Cho $N \ge 0$, và gọi $h$ là tổng của các số hạng của @eq:hske-chebyshev với $n \le N - 1$. Đây là một nhân suy biến có hạng không vượt quá $N$. Vì $|T_n| \le 1$ trên $[-1, 1]$, với $N \ge 1$ ta có
$$ |k(x, y) - h(x, y)| \le \sum_{n \ge N} 2 M(y) \rho^{-n} = \frac{2 \rho}{\rho - 1} \, M(y) \, \rho^{-N} , $$
và với $N = 0$ điều này cũng đúng, vì $|k| \le M(y)$. Ta lấy tích phân của bình phương trên $[-1, 1] \times I$. Theo phần 1 của @lem:hske-approximation-numbers,
$$ s_{N+1}(K) \le \lVert K - H \rVert \le \lVert k - h \rVert \le \sqrt2 \, \frac{2 \rho}{\rho - 1} \, \lVert M \rVert \, \rho^{-N} . $$
Với $n = N + 1$, đây là @eq:hske-analytic-bound.
:::

Số $\rho$ là một khoảng cách: nó cho biết điểm kỳ dị gần nhất của $x \mapsto k(x, y)$ ở cách đoạn bao xa, khi đo bằng các elip.

::: example ex:hske-pole (Một nhân có các cực điểm)
Cho $k(x, y) = \frac{1}{1 + (x - y)^2}$ trên $[-1, 1]^2$. Xem như một hàm của $x$, nhân này có các cực điểm $y \pm i$. Miền $E_{1 + \sqrt2}$ có bán trục thẳng đứng $\frac12 \big( 1 + \sqrt2 - \frac{1}{1 + \sqrt2} \big) = 1$, nên không chứa cực điểm nào. Với mỗi $\rho < 1 + \sqrt2 = 2.414$, bao đóng của $E_\rho$ là một tập compact trong $E_{1 + \sqrt2}$. Trên bao đóng ấy, $|k(z, y)|$ có một cận không phụ thuộc vào $y$. Vậy $s_n = O(\rho^{-n})$ với mỗi $\rho < 2.414$. Các giá trị tính được là

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $s_n$ | 1.4250 | 0.4106 | 0.1186 | 0.03305 | 0.009272 | 0.002566 | 0.000714 |

Các thương $s_n / s_{n+1}$ vào khoảng $3.6$. Định lý cho một cận trên, và ở đây các số giảm nhanh hơn. Một lý do là chứng minh chỉ dùng $k$ như một hàm giải tích của $x$, trong khi nhân này còn giải tích theo cả $y$.
:::

Nếu $x \mapsto k(x, y)$ là một hàm nguyên với hầu khắp $y$, và cận trên đúng của nó trên mỗi $E_\rho$ thuộc $L^2(I)$ như một hàm của $y$, thì định lý đúng với mọi $\rho$. Vậy $s_n$ giảm nhanh hơn mọi dãy hình học. Khi đó, với mỗi $n$ ta có thể chọn $\rho$ một cách thích hợp.

::: example ex:hske-entire (Các nhân $e^{cxy}$ và $e^{-(x-y)^2}$)
Cho $c > 0$ và $k(x, y) = e^{cxy}$ trên $[0, 1]^2$. Với $x = \frac12 (1 + z)$ và $z \in E_\rho$, ta có $\operatorname{Re} x \le \frac12 + \frac14 (\rho + \frac1\rho)$. Vậy $|k| \le M = e^{c/2 + c\rho/4 + c/(4\rho)}$ với mọi $y \in [0, 1]$. Trong bước 3 của chứng minh, bây giờ đoạn có độ dài 1, nên không có thừa số $\sqrt2$, và
$$ s_n \le \frac{2 \rho^2}{\rho - 1} \, e^{c/2 + c/(4\rho)} \cdot e^{c\rho/4} \rho^{-n} . $$
Tích $e^{c\rho/4} \rho^{-n}$ nhỏ nhất khi $\rho = \frac{4n}{c}$, và ta được phép lấy giá trị này với $n > \frac c4$. Khi đó tích bằng $\big( \frac{4n}{ec} \big)^{-n}$, nên cận có thừa số $n^{-n}$.

Bây giờ $e^{-(x - y)^2} = e^{-x^2} e^{2xy} e^{-y^2}$. Vậy toán tử Gauss là $G = R T R$, trong đó $T$ có nhân $e^{2xy}$, và $R$ là phép nhân với $e^{-x^2}$, có chuẩn không vượt quá 1. Phần 4 của @lem:hske-approximation-numbers cho $s_n(G) \le s_n(T)$. Đây là câu trả lời cho câu hỏi ở đầu chương: nhân Gauss là hàm nguyên theo $x$, còn $\min(x, y)$ chỉ có một đạo hàm trong $L^2$.
:::

::: check chk:hske-analytic
1. Các bán trục của $E_2$ là bao nhiêu, và những điểm nào trong các điểm $1.2$, $1.3$ và $0.8 i$ thuộc $E_2$?
2. Cho $k(x, y) = \frac{1}{x - y - 2}$ với $x \in [-1, 1]$ và $y \in [0, 1]$. Với những $\rho$ nào thì áp dụng được @thm:hske-analytic?
3. Một nhân là một đa thức bậc 5 theo $x$, với các hệ số trong $L^2(I)$. Bạn có thể nói gì về $s_n$?
:::
