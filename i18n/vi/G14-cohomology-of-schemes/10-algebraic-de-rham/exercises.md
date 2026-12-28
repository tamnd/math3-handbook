---
title: "Bài tập"
source: content/G14-cohomology-of-schemes/10-algebraic-de-rham/exercises.md
source_hash: "4c3fb9b4"
translator: agent
reviewed_by: ""
---

Trong các bài tập này, $k$ là một trường, và các lược đồ trơn là tách và có kiểu hữu hạn trên $k$.

::: exercise exr:adrc-three-points {level=1}
Cho $k$ có đặc số $0$ và $X = \mathbb{A}^1 \smallsetminus \{0, 1, -1\}$. Nêu một cơ sở của $H^1_{\mathrm{dR}}(X/k)$. Viết các lớp của $\frac{dz}{z^3 - z}$ và của $\frac{z\,dz}{(z^2 - 1)^2}$ theo cơ sở này.
:::

::: exercise exr:adrc-quadric {level=1}
Vẽ hình thoi Hodge của $\mathbb{P}^1 \times \mathbb{P}^1$. Tìm vành $\bigoplus_n H^n_{\mathrm{dR}}(\mathbb{P}^1 \times \mathbb{P}^1/k)$ bằng các phần tử sinh và các hệ thức, và tìm lớp $c_1(\mathcal{O}(a, b))$ trong vành này.
:::

::: exercise exr:adrc-dlog {level=1}
Cho $u$ là một phần tử khả nghịch trên một lược đồ trơn $X$ trên $k$. Chỉ ra rằng $\frac{du}{u}$ là đóng và $u \mapsto \bigl[\frac{du}{u}\bigr]$ là một đồng cấu $\Gamma(X, \mathcal{O}_X)^\times \to H^1_{\mathrm{dR}}(X/k)$. Tìm hạt nhân của nó với $X = \mathbb{G}_m$, trong đặc số $0$ và trong đặc số $\ell > 0$.
:::

::: exercise exr:adrc-node {level=2}
Cho $k$ có đặc số $0$ và $B = k[x, y]/(xy)$ là vành của hai đường thẳng cắt nhau.

1. Tìm một cơ sở của $\Omega_{B/k}$ trên $k$, và chỉ ra rằng $x\,dy$ khác $0$ nhưng $x \cdot x\,dy = y \cdot x\,dy = 0$.
2. Tính đối đồng điều của $B \to \Omega_{B/k} \to \Omega^2_{B/k}$.
3. Tính $\Omega_{B/k}/dB$. Hai tính chất nào của các đường cong trơn không còn đúng ở đây?
:::

::: exercise exr:adrc-punctured-plane {level=2}
Cho $k$ có đặc số $0$ và $X = \mathbb{A}^2 \smallsetminus \{0\}$. Tính mọi $H^n_{\mathrm{dR}}(X/k)$, và nêu một đối xích cho một cơ sở của $H^3_{\mathrm{dR}}(X/k)$. Vì sao kết quả này chỉ ra rằng $X$ không afin? Mặt cầu nào có cùng các số Betti?
:::

::: exercise exr:adrc-residue-sequence {level=2}
Cho $k$ có đặc số $0$, và cho $X$ là một đường cong xạ ảnh trơn liên thông hình học, có giống $g$. Cho $P_1, \dots, P_r \in X(k)$ với $r \geq 1$, $D = \sum P_i$ và $j : U = X \smallsetminus D \to X$.

1. Chỉ ra rằng $\mathcal{O}_X \to \Omega^1_X(\log D)$ có cùng siêu đối đồng điều với $j_\ast\mathcal{O}_U \to j_\ast\Omega^1_U$, và đây là $H^n_{\mathrm{dR}}(U/k)$. Với $m \geq 1$, so sánh $\mathcal{O}_X(mD)/\mathcal{O}_X((m-1)D)$ với thương tiếp theo của các dạng.
2. Suy ra một dãy khớp $0 \to H^1_{\mathrm{dR}}(X/k) \to H^1_{\mathrm{dR}}(U/k) \to k^r \to k \to 0$. Tìm $\dim_k H^1_{\mathrm{dR}}(U/k)$. So sánh với hai ví dụ trong chương này.
:::

::: exercise exr:adrc-chern-line {level=2}
Dùng phủ $U_0$, $U_1$ của $\mathbb{P}^1$ và $z = x_1/x_0$. Nêu các đối xích cho $c_1(\mathcal{O}(m))$ và, từ các cơ sở $dz$ và $dw$ với $w = z^{-1}$, cho $c_1(\Omega^1_{\mathbb{P}^1})$. So sánh hai kết quả.
:::

::: exercise exr:adrc-two-quadrics {level=2}
Cho $X$ là một mặt xạ ảnh trơn liên thông hình học.

1. Chỉ ra rằng $h^{1,1} = 2h^{1,0} - \chi(X, \Omega^1_X)$.
2. Cho $X \subset \mathbb{P}^4$ là một giao đầy đủ trơn của hai mặt bậc hai. Tìm $h^{1,0}$, $h^{0,1}$, $h^{0,2}$ và $h^{1,1}$. Các nhóm $H^n_{\mathrm{dR}}(X/k)$ có số chiều bao nhiêu?
:::

::: exercise exr:adrc-gysin {level=3}
Cho $k$ có đặc số $0$, cho $X$ là một đường cong trơn trên $k$, $P \in X(k)$ và $U = X \smallsetminus \{P\}$. Từ @exr:adrc-residue-sequence, suy ra một dãy khớp dài
$$ \cdots \to H^{n-2}_{\mathrm{dR}}(P/k) \xrightarrow{\ \gamma\ } H^n_{\mathrm{dR}}(X/k) \to H^n_{\mathrm{dR}}(U/k) \to H^{n-1}_{\mathrm{dR}}(P/k) \to \cdots . $$
Chỉ ra rằng $\gamma(1) = c_1(\mathcal{O}_X(P))$. Với $X$ xạ ảnh và liên thông hình học, suy ra rằng $c_1(\mathcal{O}_X(P)) \neq 0$.
:::

::: exercise exr:adrc-abelian-surface {level=3}
Cho $k$ có đặc số khác $2$, và cho $X = E \times E'$ là tích của hai đường cong như trong @prop:adrc-elliptic. Tìm hình thoi Hodge và mọi $\dim_k H^n_{\mathrm{dR}}(X/k)$. Chỉ ra rằng tích cho ta một đẳng cấu $\Lambda^2H^1_{\mathrm{dR}}(X/k) \cong H^2_{\mathrm{dR}}(X/k)$.
:::

::: exercise exr:adrc-pole-order {level=3 compute=true}
Cho $k$ có đặc số $0$, cho $f \in k[x]$ có bậc $2g + 1$ và không có nghiệm bội, và gọi $U$ là đường cong $y^2 = f(x)$. Đây là phần bù của một điểm $O$ trong một đường cong xạ ảnh trơn $X$ giống $g$. Tại $O$, các hàm $x$ và $y$ có cực điểm cấp lần lượt là $2$ và $2g + 1$.

1. Chỉ ra rằng $x^i\,dx/y$ với $0 \leq i < 2g$ là một cơ sở của $H^1_{\mathrm{dR}}(U/k)$. Tìm cấp của $x^i\,dx/y$ tại $O$.
2. Gọi $P_m$ là không gian các lớp của những dạng trên $U$ có một cực điểm cấp nhiều nhất là $m$ tại $O$. Tìm $\dim_k P_m$ với mọi $m \geq 0$. Không gian $P_0$ là gì?
3. Với $f = x^5 + 1$, viết tay $x^8\,dx/y$, $x^9\,dx/y$ và $x^{13}\,dx/y$ theo cơ sở. Kiểm tra các kết quả bằng chương trình của chương này.
4. Dùng chương trình cho $y^2 = x^7 - x + 1$ và $n = 6, \dots, 12$. Những số nguyên tố nào có thể chia hết các mẫu số đối với $x^n\,dx/y$?
:::

::: exercise exr:adrc-periods {level=4}
Cho $E$ là đường cong $y^2 = x^3 + ax + b$ trên $\mathbb{C}$, như trong @prop:adrc-elliptic, và $\omega = dx/y$. Không gian $E^{\mathrm{an}}$ là một mặt xuyến $\mathbb{R}^2/\mathbb{Z}^2$. Ta chọn các tọa độ $t_1$, $t_2$ của nó sao cho $dt_1 \wedge dt_2$ phù hợp với hướng của $E^{\mathrm{an}}$ xem như một đa tạp phức. Gọi $\gamma_1$, $\gamma_2$ là các vòng của $t_1$ và $t_2$, được dời ra khỏi $O$. Đặt $\omega_i = \int_{\gamma_i}\omega$ và $\eta_i = \int_{\gamma_i}x\omega$. Ta chỉ ra hệ thức Legendre
$$ \omega_1\eta_2 - \omega_2\eta_1 = 8\pi i . $$

1. Cho $\alpha$, $\beta$ là các dạng trơn đóng bậc $1$ trên mặt xuyến với các tích phân $\alpha_i$, $\beta_i$ trên $\gamma_i$. Chỉ ra rằng $\int \alpha \wedge \beta = \alpha_1\beta_2 - \alpha_2\beta_1$.
2. Cho $\rho$ là một hàm trơn bằng $1$ ở gần $O$ và bằng $0$ ở ngoài một đĩa nhỏ quanh $O$. Chỉ ra rằng $\tilde{\eta} = x\omega - d(2\rho x^2/y)$ là một dạng trơn đóng trên toàn bộ $E^{\mathrm{an}}$ với các tích phân $\eta_1$, $\eta_2$. Dạng này đến từ đối chu trình $[\eta]$ như thế nào?
3. Tính $\int \omega \wedge \tilde{\eta}$ bằng định lý Stokes và một thặng dư tại $O$.
4. So sánh với @thm:adrc-poincare: vết đại số cho ta số nào, và nhân tử nào đến từ tôpô? Suy ra rằng $[\omega]$ và $[\eta]$ được gửi đến một cơ sở của $H^1(E^{\mathrm{an}}, \mathbb{C})$.
:::

::: exercise exr:adrc-lean {level=2 lean=true}
Chứng minh trong Lean rằng $d(z^m) = mz^{m-1}\,dz$ trong môđun vi phân của $k[z]$ trên $k$. Suy ra rằng $d(z^\ell) = 0$ trong đặc số $\ell$.

```lean
import Mathlib.RingTheory.Kaehler.Basic
import Mathlib.Algebra.Polynomial.Basic
import Mathlib.Algebra.CharP.Defs

open Polynomial KaehlerDifferential

variable (k : Type*) [Field k]

theorem d_pow (m : ℕ) :
    D k k[X] (X ^ m) = ((m : k[X]) * X ^ (m - 1)) • D k k[X] X := by
  sorry

theorem d_pow_char (l : ℕ) [CharP k l] : D k k[X] (X ^ l) = 0 := by
  sorry
```
:::

## Cùng trao đổi

1. Những kết quả nào của chương này đúng trên mọi trường, và những kết quả nào cần đặc số $0$? Có một quy luật cho các lược đồ afin và cho các lược đồ xạ ảnh không?
2. Một đối xích cho một lớp trên một đường cong là một cặp dạng và một hàm. Giải thích cho một người học giải tích rằng hàm đó dùng để làm gì.
3. Nêu hai hình thoi trong chương này có cùng $\dim_k H^1_{\mathrm{dR}}$ nhưng khác $h^{0,2}$. Các số Betti có phân biệt được chúng không?

Dự án: mở rộng chương trình cho các đường cong phẳng $y^r = f(x)$ trên một trường có $\ell$ phần tử. Với $X$ xạ ảnh, các nhóm là hữu hạn, nhưng với đường cong afin thì không. Những lớp nào trên đường cong afin đến từ $X$?
