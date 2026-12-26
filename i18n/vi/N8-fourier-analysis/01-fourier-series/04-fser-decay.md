---
title: "Độ trơn và sự giảm dần"
source: content/N8-fourier-analysis/01-fourier-series/04-fser-decay.md
source_hash: "795b5f5f"
translator: agent
reviewed_by: ""
---

Mỗi đạo hàm của $f$ đem lại thêm một lũy thừa của $n$ trong tốc độ giảm của $\hat f(n)$.

## Đạo hàm

Ta gọi một hàm liên tục $f$ trên $\mathbb{T}$ là $C^1$ từng khúc khi có các điểm $-\pi = t_0 < t_1 < \dots < t_m = \pi$ sao cho trên mỗi $[t_{j-1}, t_j]$, hàm $f$ trùng với một hàm $C^1$. Khi đó $f'$ tồn tại trừ tại các điểm $t_j$, và nó bị chặn và khả tích.

::: proposition prop:fser-derivative (Các hệ số của một đạo hàm) {lean="none: thư viện này chỉ có kết quả cho hàm có đạo hàm tại mọi điểm, chưa có cho hàm trơn từng khúc"}
Cho $f$ liên tục trên $\mathbb{T}$ và $C^1$ từng khúc. Khi đó $\widehat{f'}(n) = i n \hat f(n)$ với mọi $n \in \mathbb{Z}$.
:::

::: proof
Trên mỗi khúc, lấy tích phân từng phần (@thm:integration-by-parts):
$$ \int_{t_{j-1}}^{t_j} f'(\theta) e^{-i n \theta} \, d\theta = \Big[ f(\theta) e^{-i n \theta} \Big]_{t_{j-1}}^{t_j} + i n \int_{t_{j-1}}^{t_j} f(\theta) e^{-i n \theta} \, d\theta . $$
Cộng theo $j$. Vì $f$ liên tục, các số hạng biên triệt tiêu dần, chỉ còn $f(\pi) e^{-i n \pi} - f(-\pi) e^{i n \pi}$. Số này bằng $0$, vì $e^{-i n \pi} = e^{i n \pi}$ và $f(\pi) = f(-\pi)$. Chia cho $2\pi$.
:::

::: pitfall
Quy tắc này cần tính liên tục trên $\mathbb{T}$, không chỉ trên $(-\pi, \pi)$. Sóng răng cưa có $f' = 1$ trên $(-\pi, \pi)$, nên $\widehat{f'}(n) = 0$ với $n \ne 0$. Nhưng $i n \hat f(n) = i n (-1)^n i / n = (-1)^{n+1}$. Quy tắc thất bại vì sóng răng cưa có bước nhảy tại $\pi$, nên các số hạng biên trong chứng minh không triệt tiêu.
:::

::: proposition prop:fser-decay (Độ trơn cho sự giảm dần) {lean="none: the coefficients of a piecewise C1 derivative; Mathlib has the derivative rule only for smooth periodic functions and no piecewise C1 functions"}
Cho $k \ge 1$, và cho $f \in C^{k-1}(\mathbb{T})$ với $f^{(k-1)}$ là $C^1$ từng khúc. Khi đó $\widehat{f^{(k)}}(n) = (i n)^k \hat f(n)$, và với $n \ne 0$
$$ |\hat f(n)| \le \frac{\lVert f^{(k)} \rVert_1}{|n|^k} . $$ {#eq:fser-decay}
Hơn nữa $\sum_n |n|^{2k} |\hat f(n)|^2 \le \lVert f^{(k)} \rVert_2^2$, nên $|n|^k \hat f(n) \to 0$ khi $|n| \to \infty$.
:::

::: proof
Với $j < k - 1$, hàm $f^{(j)}$ là $C^1$ trên $\mathbb{T}$, nên @prop:fser-derivative cho $\widehat{f^{(j+1)}}(n) = i n \widehat{f^{(j)}}(n)$. Với $j = k - 1$ mệnh đề vẫn áp dụng được, vì $f^{(k-1)}$ liên tục trên $\mathbb{T}$ và $C^1$ từng khúc. Vậy $\widehat{f^{(k)}}(n) = (i n)^k \hat f(n)$, và @eq:fser-coefficient-bound cho @eq:fser-decay. Hàm $f^{(k)}$ bị chặn, nên nó nằm trong $L^2(\mathbb{T})$. Bất đẳng thức Bessel (@prop:hilb-bessel) cho hệ trực chuẩn $(e_n)$ cho $\sum |n|^{2k} |\hat f(n)|^2 = \sum |\widehat{f^{(k)}}(n)|^2 \le \lVert f^{(k)} \rVert_2^2$. Các số hạng của một chuỗi hội tụ dần tới $0$.
:::

Sóng tam giác liên tục và $C^1$ từng khúc, với đạo hàm bằng sóng vuông trên $(-\pi, 0)$ và $(0, \pi)$. Quy tắc cho $i n \cdot (-2)/(\pi n^2) = 2/(\pi i n)$ với $n$ lẻ, đúng là hệ số của sóng vuông trong @ex:fser-three-waves.

## Bước nhảy

::: example ex:fser-jumps (Các hệ số của một hàm có bước nhảy)
Cho $-\pi < t_1 < \dots < t_m = \pi$, và cho $f$ trên $\mathbb{T}$ trùng trên mỗi cung mở $(t_{j-1}, t_j)$ với một hàm $C^1$ trên cung đóng, trong đó $t_0 = -\pi$. Gọi $J_j = f(t_j^+) - f(t_j^-)$ là bước nhảy tại $t_j$, trong đó tại $t_m = \pi$ giá trị $f(\pi^+)$ có nghĩa là $f(-\pi^+)$. Lấy tích phân từng phần trên mỗi cung, như trong chứng minh của @prop:fser-derivative, giờ để lại các số hạng biên. Tại $t_j$ chúng gộp lại thành $J_j e^{-i n t_j} / (i n)$, và với $n \ne 0$
$$ 2\pi \hat f(n) = \frac{1}{i n} \Big( \sum_{j = 1}^{m} J_j e^{-i n t_j} + \int_{-\pi}^{\pi} f'(\theta) e^{-i n \theta} \, d\theta \Big) . $$ {#eq:fser-jumps}
Với sóng vuông, $J = 2$ tại $0$ và $J = -2$ tại $\pi$, và $f' = 0$. Vậy $2\pi \hat f(n) = (2 - 2 (-1)^n)/(i n)$, như trước. Với sóng răng cưa, $J = -2\pi$ tại $\pi$ và $f' = 1$, mà tích phân của nó nhân với $e^{-i n \theta}$ bằng $0$. Vậy $2\pi \hat f(n) = -2\pi (-1)^n / (i n)$, và $\hat f(n) = (-1)^n i / n$.
:::

Theo bổ đề Riemann-Lebesgue của mục sau, tích phân trong @eq:fser-jumps dần tới $0$. Vậy một bước nhảy duy nhất $J \ne 0$ cho $|n \hat f(n)| \to |J| / 2\pi$, và các hệ số có cấp đúng bằng $1/n$. @fig:fser-coefficients so sánh ba tốc độ: một bước nhảy, một góc, và một hàm có đạo hàm mọi cấp.

::: figure fig:fser-coefficients {fig=n8-fser-coefficients width=0.6}
Các độ lớn $|\hat f(n)|$ trên thang lôgarit. Sóng vuông có $2/(\pi n)$ với $n$ lẻ (chấm đặc, hệ số góc $-1$). Sóng tam giác có $2/(\pi n^2)$ với $n$ lẻ (chấm rỗng, hệ số góc $-2$). Hàm trơn $e^{\cos \theta}$ có các hệ số $0.565$, $0.136$, $0.0222$, $0.00274$, $0.000271$ và $0.0000225$ với $n = 1, \dots, 6$, giảm nhanh hơn mọi lũy thừa của $n$.
:::

Vì $e^{\cos \theta}$ là $C^k$ với mọi $k$, @eq:fser-decay chặn các hệ số của nó bởi một hằng số nhân $|n|^{-k}$ với mọi $k$.

## Biến phân bị chặn

Cận @eq:fser-decay với $k = 1$ cần một hàm liên tục. Các hàm có [[bounded-variation|biến phân bị chặn]] (@def:bv-bounded-variation) có thể có bước nhảy, và các hệ số của chúng vẫn có cấp $1/n$.

::: proposition prop:fser-bounded-variation (Các hệ số của một hàm có biến phân bị chặn) {lean="none: Mathlib has no bound on Fourier coefficients by the variation of a function"}
Cho $f$ có biến phân bị chặn $V$ trên $[-\pi, \pi]$. Khi đó với $n \ne 0$
$$ |\hat f(n)| \le \frac{V}{\pi |n|} . $$ {#eq:fser-bv}
:::

::: proof
Theo @thm:bv-jordan, $f$ là hiệu của hai hàm tăng, nên nó bị chặn và khả tích. Cho $K \ge 1$, $\theta_k = -\pi + 2\pi k / K$ và $E(\theta) = e^{-i n \theta} / (-i n)$, nên $E' = e^{-i n \theta}$, $|E| = 1/|n|$ và $E(\pi) = E(-\pi)$. Viết $f_k = f(\theta_k)$ và $E_k = E(\theta_k)$. Theo phép lấy tổng từng phần, tổng Riemann $R = \sum_{k = 1}^{K} f_k (E_k - E_{k-1})$ bằng
$$ R = (f_K - f_1) E_K - \sum_{k = 1}^{K - 1} (f_{k+1} - f_k) E_k , $$
với $E_0 = E_K$. Vậy $|R| \le V/|n| + V/|n|$. Trên $[\theta_{k-1}, \theta_k]$, hiệu $|f(\theta) - f_k|$ không vượt quá biến phân $V_k$ của $f$ trên đó, nên
$$ \Big| \int_{-\pi}^{\pi} f(\theta) e^{-i n \theta} \, d\theta - R \Big| \le \sum_{k = 1}^{K} \frac{2\pi}{K} V_k \le \frac{2\pi V}{K} . $$
Cho $K \to \infty$: $2\pi |\hat f(n)| \le 2V/|n|$.
:::

Cận này là tốt nhất. Trên $[-\pi, \pi]$, lấy $f = -1$ trên $[-\pi, 0)$, $f(0) = 0$ và $f = 1$ trên $(0, \pi]$. Biến phân của nó là $V = 2$, và nó có các hệ số của sóng vuông, nên $|\hat f(n)| = 2/(\pi n) = V/(\pi n)$ với $n$ lẻ. @exr:fser-bv-proof làm chặt cận này cho một hàm trên đường tròn, có tính cả bước nhảy tại $\pi$.

::: check chk:fser-decay
1. Cho $f(\theta) = \theta (\pi^2 - \theta^2)$ trên $[-\pi, \pi]$. Chứng minh rằng $f$ là $C^1$ trên $\mathbb{T}$, và dùng $f'' = -6\theta$ để tìm $\hat f(n)$ với $n \ne 0$.
2. Dãy $1/(1 + n^2)$ có thể là các hệ số của một hàm $C^2$ trên $\mathbb{T}$ không?
3. So sánh cận @eq:fser-bv cho sóng tam giác với các hệ số thật của nó.
:::
