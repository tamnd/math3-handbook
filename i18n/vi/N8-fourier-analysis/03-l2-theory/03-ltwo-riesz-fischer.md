---
title: "Định lý Riesz-Fischer"
source: content/N8-fourier-analysis/03-l2-theory/03-ltwo-riesz-fischer.md
source_hash: "52ce1d8c"
translator: agent
reviewed_by: ""
---

Gọi $\ell^2(\mathbb{Z})$ là không gian các dãy phức $c = (c_n)_{n \in \mathbb{Z}}$ với $\sum_n |c_n|^2 < \infty$. Đây là một không gian Hilbert với $\langle a, c \rangle = \sum_n \overline{a_n} c_n$, tức không gian $L^2$ của độ đo đếm trên $\mathbb{Z}$, và nó đầy đủ theo @thm:lsp-riesz-fischer. Theo bất đẳng thức Bessel, các hệ số của $f \in L^2(\mathbb{T})$ tạo thành một dãy $\hat f \in \ell^2(\mathbb{Z})$. Có phải mọi dãy của $\ell^2(\mathbb{Z})$ đều nhận được theo cách này?

::: theorem thm:ltwo-riesz-fischer (Định lý Riesz-Fischer trên đường tròn)
Cho $c \in \ell^2(\mathbb{Z})$. Có một $f \in L^2(\mathbb{T})$ với $\hat f(n) = c_n$ với mọi $n$, và nó duy nhất nếu ta đồng nhất các hàm bằng nhau hầu khắp nơi. Các tổng riêng $\sum_{|n| \le N} c_n e_n$ hội tụ tới $f$ trong $L^2(\mathbb{T})$. Ánh xạ $f \mapsto \hat f$ là một đẳng cấu unita từ $L^2(\mathbb{T})$ lên $\ell^2(\mathbb{Z})$.
:::

::: proof
Đặt $P_N = \sum_{|n| \le N} c_n e_n$. Với $M > N$, tính trực chuẩn cho $\lVert P_M - P_N \rVert_2^2 = \sum_{N < |n| \le M} |c_n|^2$, đại lượng này dần tới $0$ khi $N \to \infty$, vì $\sum |c_n|^2$ hội tụ. Vậy $(P_N)$ là một dãy Cauchy. Không gian $L^2(\mathbb{T})$ đầy đủ (@thm:lsp-riesz-fischer), nên $P_N \to f$ với một $f \in L^2(\mathbb{T})$ nào đó. Với $m$ cố định và $N \ge |m|$, ta có $\langle e_m, P_N \rangle = c_m$, và $|\langle e_m, f - P_N \rangle| \le \lVert f - P_N \rVert_2 \to 0$. Vậy $\hat f(m) = c_m$. Tính duy nhất là phần 3 của @thm:ltwo-parseval-fejer.

Ánh xạ $f \mapsto \hat f$ tuyến tính. Nó bảo toàn chuẩn theo @thm:ltwo-parseval-fejer và bảo toàn tích trong theo @prop:ltwo-polarized, và nó là toàn ánh theo phần đầu. Vậy nó là unita.
:::

::: lean thm:ltwo-riesz-fischer
:::

Đây là **định lý Riesz-Fischer trên đường tròn** [@riesz1907a; @fischer1907]. Tên của @thm:lsp-riesz-fischer đến từ nó: tính đầy đủ của $L^2$ là bước tạo ra $f$. Cùng với @thm:hilb-parseval, định lý nói rằng $L^2(\mathbb{T})$ và $\ell^2(\mathbb{Z})$ là hai dạng của cùng một không gian Hilbert. Một phép tính trong không gian này có thể làm trong không gian kia, như @fig:ltwo-isometry cho thấy.

::: figure fig:ltwo-isometry {fig=n8-ltwo-isometry width=0.95}
(a) Sóng vuông $f$ trong $L^2(\mathbb{T})$, có năng lượng $\lVert f \rVert_2^2 = 1$. (b) Dãy $|\hat f(n)|$ của nó trong $\ell^2(\mathbb{Z})$ với $|n| \le 15$, với $|\hat f(n)| = \frac{2}{\pi |n|}$ khi $n$ lẻ. Tổng bình phương các số này bằng $1$. Tổng của chính các số đó thì phân kỳ.
:::

Sóng vuông cho thấy định lý thêm được gì so với Chương 1. Các hệ số $\frac{2}{\pi i n}$ của nó, với $n$ lẻ, có $\sum |\hat f(n)| = \infty$, nên @thm:fser-absolute-convergence không áp dụng được. Chúng bình phương khả tổng, với $\sum |\hat f(n)|^2 = 1$ theo @eq:ltwo-slope. Vậy chuỗi hội tụ tới sóng vuông trong $L^2(\mathbb{T})$, với sai số $\lVert f - S_N f \rVert_2$ của @fig:ltwo-fejer. Sự hội tụ tại các điểm cần đến Chương 2.

Phép đẳng cự cũng giúp tính tổng chuỗi. Hàm $f(\theta) = \theta^2$ trên $(-\pi, \pi)$ liên tục trên $\mathbb{T}$ và thuộc lớp $C^1$ từng khúc. Hệ số góc $f'(\theta) = 2\theta$ của nó trên $(-\pi, \pi)$ có các hệ số $2 (-1)^n i / n$ với $n \ne 0$ (@ex:fser-jumps). Theo @prop:fser-derivative, $\hat f(n) = 2 (-1)^n / n^2$ với $n \ne 0$, không cần tích phân từng phần, và $\hat f(0) = \frac{\pi^2}{3}$.

::: corollary cor:ltwo-zeta-four (Tổng các lũy thừa bậc bốn)
$$ \zeta(4) = \sum_{n \ge 1} \frac{1}{n^4} = \frac{\pi^4}{90} \approx 1.0823232 . $$
:::

::: proof
Với các hệ số này, @eq:ltwo-parseval cho $\theta^2$ chính là phép tính của @exr:hilb-basel-four: $\frac{\pi^4}{5} = \frac{\pi^4}{9} + 8 \zeta(4)$.
:::

::: lean cor:ltwo-zeta-four
:::

Mục 3.7 tìm tất cả các giá trị $\zeta(2k)$ cùng một lúc.

::: check chk:ltwo-riesz-fischer
1. Có một $f \in L^2(\mathbb{T})$ với $\hat f(n) = 1$ với mọi $n$ không?
2. Chứng tỏ rằng có một $f \in L^2(\mathbb{T})$ với $\hat f(n) = \frac{1}{|n|}$ với $n \ne 0$ và $\hat f(0) = 0$, và rằng nó là hàm thực và chẵn.
3. Vì sao chứng minh của @thm:ltwo-riesz-fischer cần tính đầy đủ của $L^2(\mathbb{T})$?
:::
