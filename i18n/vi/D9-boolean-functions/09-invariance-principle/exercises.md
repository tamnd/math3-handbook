---
title: "Bài tập"
source: content/D9-boolean-functions/09-invariance-principle/exercises.md
source_hash: "aab64873"
translator: agent
reviewed_by: ""
---

::: exercise exr:gsip-exp-noise {level=1}
Cho $n = 1$, $a \in \mathbb{R}$ và $f(z) = e^{a z}$. Tính $U_\rho f$ theo @def:gsip-noise. Sau đó khai triển $f$ theo các hàm $h_j$ nhờ @eq:gsip-generating, và kiểm tra kết quả bằng @prop:gsip-eigen.
:::

::: exercise exr:gsip-halfspace-stab {level=2}
Cho $a \in \mathbb{R}^n$ với $\lvert a \rvert = 1$ và $f(z) = \mathbf{1}\{\langle a, z \rangle \le 0\}$. Chỉ ra rằng $\operatorname{Stab}_\rho[f] = \frac{1}{4} + \frac{1}{2 \pi} \arcsin \rho$ với $-1 < \rho < 1$, với mọi $n$ và mọi $a$ như vậy.
:::

::: exercise exr:gsip-h2h3 {level=1}
Chỉ dùng các công thức của $h_2$ và $h_3$ cùng các mômen của $Z$ để tính $\mathbb{E}[h_2(Z) h_3(Z)]$, $\mathbb{E}[h_2(Z)^2]$ và $\mathbb{E}[h_3(Z)^2]$.
:::

::: exercise exr:gsip-cube-power {level=1}
Viết $z^3$ và $z^4$ dưới dạng tổ hợp của $h_0, \dots, h_4$. Sau đó tính $U_\rho (z^3)$.
:::

::: exercise exr:gsip-derivative {level=2}
Dùng @eq:gsip-hermite-formula để chỉ ra rằng $H_j' = j H_{j-1}$ với $j \ge 1$. Suy ra $h_j' = \sqrt{j} \, h_{j-1}$, và kiểm tra điều này cho $h_3$.
:::

::: exercise exr:gsip-step-coefficients {level=2}
Cho $\theta \in \mathbb{R}$ và $f(z) = \mathbf{1}\{z \le \theta\}$ trên $\mathbb{R}$. Dùng @eq:gsip-rodrigues để chỉ ra rằng $\hat{f}(0) = \Phi(\theta)$ và $\hat{f}(j) = -\Phi'(\theta) \, h_{j-1}(\theta)/\sqrt{j}$ với $j \ge 1$.
:::

::: exercise exr:gsip-majority-weights {level=3}
Dùng @exr:gsip-step-coefficients với $\theta = 0$ để tìm các hệ số Hermite của $\operatorname{sgn}$. Chỉ ra rằng bình phương của chúng là các số $c_j$ của @eq:nstb-arcsin. Sau đó chứng minh $\operatorname{Stab}_\rho[\operatorname{sgn}] = \frac{2}{\pi} \arcsin \rho$ trong không gian Gauss mà không dùng công thức Sheppard.
:::

::: exercise exr:gsip-completeness {level=3}
Cho $\mu$ là một phân phối trên $\mathbb{R}$ với $\int e^{c \lvert v \rvert} \, d\mu(v) < \infty$ cho một số $c > 0$ nào đó. Cho $f \in L^2(\mu)$ trực giao với mọi đa thức. Chỉ ra rằng $f = 0$ hầu khắp nơi. Trước hết, chỉ ra rằng $\int f(v) e^{i t v} \, d\mu(v)$ bằng $0$ với $\lvert t \rvert < c/2$ khi $f$ trực giao với mọi đa thức, rồi chỉ ra rằng tích phân này bằng $0$ với mọi $t$.
:::

::: exercise exr:gsip-lean-h2 {level=2 lean=true}
Chứng minh trong Lean với Mathlib rằng $h_2$ trực giao với $h_0$ đối với phân phối chuẩn tắc.

```lean
import Mathlib

open MeasureTheory ProbabilityTheory

theorem hermite_two_orth_zero :
    ∫ x, (x ^ 2 - 1) / Real.sqrt 2 ∂(gaussianReal 0 1) = 0 := by
  sorry
```
:::

::: exercise exr:gsip-sharp {level=3}
Cho $1 < p < q < \infty$ và $\sqrt{(p - 1)/(q - 1)} < \rho \le 1$. Dùng $f(z) = e^{a z}$ trên $\mathbb{R}$ để chỉ ra rằng $\lVert U_\rho f \rVert_q > \lVert f \rVert_p$ với mọi $a \ne 0$. Vậy không thể mở rộng miền của $\rho$ trong @thm:gsip-hypercontractive.
:::

::: exercise exr:gsip-sum-influences {level=1}
Cho $F = (x_1 + \dots + x_n)/\sqrt{n}$. Tìm mọi $\operatorname{Inf}_t[F]$ và vế phải của @eq:gsip-invariance. Với $\psi(s) = s^4$, so sánh vế phải đó với hiệu thật sự của các mômen bậc bốn đối với các dấu và các biến Gauss.
:::

::: exercise exr:gsip-fourth-nine {level=1}
Tìm một phân phối trên ba điểm thỏa mãn @eq:gsip-moments với $\mathbb{E}[Z^4] = 9$. Chỉ ra rằng một biến có phân phối đều trên $[-\sqrt{3}, \sqrt{3}]$ thỏa mãn @eq:gsip-moments với $\mathbb{E}[Z^4] = \frac{9}{5}$.
:::

::: exercise exr:gsip-cyclic-moments {level=2}
Cho $n \ge 5$ và cho $f$ là tổng vòng của @sec:gsip-opening. Hãy suy ra @eq:gsip-cyclic-moments như sau: khai triển $n^2 f^4$ thành một tổng theo các bộ bốn cạnh có thứ tự, rồi tìm những bộ bốn có trung bình khác không đối với các dấu và đối với các biến Gauss. Điều gì thay đổi khi $n = 4$?
:::

::: exercise exr:gsip-two-bits {level=2}
Cho $F = x_1 x_2$. Chỉ ra rằng @eq:gsip-invariance đúng với $\psi(s) = s^4$, nhưng cận đó vô dụng. Sau đó chỉ ra rằng $\Pr[\lvert F(x) \rvert \le \frac{1}{2}] = 0$, trong khi $\Pr[\lvert G_1 G_2 \rvert \le \frac{1}{2}] > 0$. Đại lượng nào trong định lý vẫn lớn?
:::

::: exercise exr:gsip-third-moment {level=2}
Cho $F$ là một đa thức đa tuyến tính bậc không quá $k$. Cho $X$ và $Y$ có các tọa độ độc lập với trung bình $0$ và phương sai $1$. Mỗi tọa độ chỉ có hữu hạn giá trị, và mỗi giá trị có xác suất ít nhất $\lambda$. Các mômen bậc ba có thể khác nhau. Cho $\psi''$ Lipschitz với hằng số $M$. Chỉ ra rằng hiệu của các trung bình không vượt quá $\frac{M}{3} (9/\lambda)^{3k/4} \sum_t \operatorname{Inf}_t[F]^{3/2}$.
:::

::: exercise exr:gsip-two-polynomials {level=2}
Cho $F_1$ và $F_2$ là các đa thức đa tuyến tính bậc không quá $k$, với $X$ và $Y$ như trong @thm:gsip-invariance. Cho $\Psi : \mathbb{R}^2 \to \mathbb{R}$ có các đạo hàm riêng cấp $4$ liên tục, tất cả đều bị chặn bởi $M$. Chặn hiệu của $\mathbb{E}[\Psi(F_1(X), F_2(X))]$ và $\mathbb{E}[\Psi(F_1(Y), F_2(Y))]$ bởi $\frac{2M}{3} \, 9^k \sum_t (\operatorname{Inf}_t[F_1]^2 + \operatorname{Inf}_t[F_2]^2)$.
:::

::: exercise exr:gsip-mean-abs {level=2}
Cho $F = (x_1 + \dots + x_n)/\sqrt{n}$. Dùng phần 1 của @cor:gsip-lipschitz để chặn $\lvert \mathbb{E} \lvert F(x) \rvert - \sqrt{2/\pi} \rvert$. Tính cả hai vế với $n = 100$, biết rằng $\mathbb{E} \lvert x_1 + \dots + x_n \rvert = n \binom{n - 1}{\lfloor (n - 1)/2 \rfloor} 2^{1 - n}$.
:::

::: exercise exr:gsip-cyclic-cdf {level=2 compute=true}
Với tổng vòng $f$, tính $\sup_u \lvert \Pr[f(x) \le u] - \Pr[f(G) \le u] \rvert$ với $n = 5, \dots, 100$. Dùng phân phối trên hình lập phương từ @sec:gsip-opening và các trị riêng ở phía Gauss. Chỉ ra rằng khoảng cách này ít nhất bằng một nửa khối lượng của nguyên tử lớn nhất của $f(x)$, và so sánh nó với $2 \Phi'(0)/\sqrt{n}$.
:::

::: exercise exr:gsip-cdf-degree {level=2}
Thừa nhận @eq:gsip-carbery-wright. Cho $F$ có bậc không quá $k \ge 1$ và $\operatorname{Var}(F(X)) = 1$, với $X$ là các dấu có phân phối đều. Chứng minh rằng $\lvert \Pr[F(X) \le u] - \Pr[F(G) \le u] \rvert \le (C k + 70) \, \delta^{1/(4k + 1)}$ với mọi $u$.
:::

::: exercise exr:gsip-carbery-wright-two {level=3}
Đây là bài tập của chúng tôi, một trường hợp của @eq:gsip-carbery-wright cho một biến. Cho $p(z) = a z^2 + b z + c$ với $\mathbb{E}[p(Z)^2] = 1$. Chỉ ra rằng $\Pr[\lvert p(Z) \rvert \le \varepsilon] \le 14 \sqrt{\varepsilon}$ với mọi $\varepsilon > 0$, theo bốn bước.

1. Chỉ ra rằng $\{\lvert p \rvert \le \varepsilon\}$ là hợp của nhiều nhất hai đoạn đóng.
2. Nếu $\lvert p \rvert \le \varepsilon$ tại $c_0 - L/2$, $c_0$ và $c_0 + L/2$, chỉ ra rằng $\lvert p(z) \rvert \le 2 \varepsilon (1 + 2 \lvert z - c_0 \rvert/L)^2$ với mọi $z$.
3. Chặn xác suất của một thành phần liên thông của tập này có độ dài không quá $1$ bởi $2.84 \sqrt{\varepsilon}$.
4. Chặn xác suất của một thành phần dài hơn bởi $6.56 \sqrt{\varepsilon}$, rồi cộng lại.
:::

## Cùng trao đổi

- Hình lập phương và không gian Gauss có cùng các đa thức đa tuyến tính nhưng có các hàm khác nhau. Dùng $x_1^2$ và $x_1 x_2$ để giải thích vì sao phép so sánh dùng các đa thức đa tuyến tính có độ ảnh hưởng nhỏ.
- Vì sao chứng minh của @thm:gsip-invariance cần các mômen bậc ba bằng nhau, trong khi @prop:gsip-sums chỉ cần các phương sai bằng nhau?
- *Dạy lại cho người khác.* Trong mười phút, hãy giải thích phép thay từng biến một với $\psi(s) = s^4$ và tổng vòng. Cho người nghe xem các hàng của @fig:gsip-replace, bước Taylor và bổ đề Bonami.
