---
title: "Bài tập"
source: content/G14-cohomology-of-schemes/11-characteristic-p/exercises.md
source_hash: "463ecbc9"
translator: agent
reviewed_by: ""
---

Trong các bài tập này, $p$ là một số nguyên tố và $k$ là một trường có đặc số $p$. Các lược đồ trơn là tách và có kiểu hữu hạn trên $k$.

::: exercise exr:dgen-closed-forms {level=1}
Cho $p = 3$.

1. Viết $\omega = (z^{11} + 2z^5 + z^3)\,dz$ trên $\mathbb{A}^1$ dưới dạng tổng của một dạng khớp và một dạng $\sum_m a_m z^{3m+2}\,dz$. Dạng $C(\omega)$ là gì?
2. Chỉ ra rằng $\omega = x^2y^3\,dx + x^3y^2\,dy$ trên $\mathbb{A}^2$ là đóng, tính $C(\omega)$, và xác định xem $\omega$ có khớp không. Tìm một hàm $h$ với $\omega = h^2\,dh$.
:::

::: exercise exr:dgen-witt-sum {level=1}
Cho $p = 2$.

1. Tính $(1, 1) + (1, 0)$ trong $W_2(\mathbb{F}_2)$. Cặp $(1, 1)$ là số nào modulo $4$?
2. Cho $\mathbb{F}_4 = \{0, 1, \alpha, \alpha + 1\}$ với $\alpha^2 = \alpha + 1$. Chỉ ra rằng $x = (\alpha, 0) \in W_2(\mathbb{F}_4)$ thỏa mãn $x^2 + x + 1 = 0$. Suy ra $W_2(\mathbb{F}_4) \cong (\mathbb{Z}/4)[T]/(T^2 + T + 1)$.
:::

::: exercise exr:dgen-twist {level=1}

1. Nêu một phương trình của $X'$ với đường cong afin $X : y^2 = x^3 + tx + 1$ trên $\mathbb{F}_5(t)$. Chỉ ra rằng $X' = X$ nếu $X \subset \mathbb{A}^n$ có các phương trình với hệ số thuộc $\mathbb{F}_p$.
2. Cho $k = \mathbb{F}_2(t)$, và cho $X \subset \mathbb{P}^2_k$ là đường conic $x^2 + xy + y^2 = tz^2$. Chỉ ra rằng $X$ trơn, rằng $X(k)$ rỗng và $X'(k)$ khác rỗng. Vậy $X$ và $X'$ không đẳng cấu trên $k$.
:::

::: exercise exr:dgen-cartier-map {level=2}
Cho $D = \frac{d}{dz}$ trên $k[z]$, và cho $D^{p-1}$ là lũy thừa của nó.

1. Chỉ ra rằng $C(f\,dz) = g\,dz'$ với phần tử $g \in k[z']$ thỏa mãn $F^\ast g = -D^{p-1}(f)$.
2. Tính $C\bigl((1 + z + z^2)^4\,dz\bigr)$ với $p = 5$.
3. Suy ra đồng nhất thức $D^{p-1}\bigl(h^{p-1}\,D(h)\bigr) = -D(h)^p$ với mọi $h \in k[z]$. Kiểm tra nó với $p = 2$ bằng quy tắc tích.
:::

::: exercise exr:dgen-supersingular {level=2}
Cho $p$ lẻ, và cho $E$ là một đường cong $y^2 = f(x)$ trên một trường hoàn chỉnh $k$ như trong @prop:dgen-hasse.

1. Cho $f = x^3 + 1$ và $p \equiv 2$ modulo $3$. Chỉ ra rằng $c = 0$, và $E$ có đúng $p + 1$ điểm trên $\mathbb{F}_p$.
2. Với $f = x^3 + 1$ và $p = 5$, tìm một hàm $g$ trên $U_y$ với $\frac{dx}{y} = dg$.
3. Gọi $L$ là ảnh của ánh xạ $F^\ast : H^1_{\mathrm{dR}}(E'/k) \to H^1_{\mathrm{dR}}(E/k)$. Chỉ ra rằng $\dim_k L = 1$. Chỉ ra rằng $L$ là không gian con $H^0(E, \Omega^1_E)$ khi và chỉ khi $c = 0$.
:::

::: exercise exr:dgen-hodge-twist {level=2}

1. Cho $X$ trơn và riêng trên $k$. Chỉ ra rằng $X$ và $X'$ có cùng các số Hodge và cùng các số $\dim_k H^m_{\mathrm{dR}}$.
2. Cho $E$ như trong @prop:dgen-hasse với hệ số $c$. Hệ số nào ứng với $E'$?
3. Cho $k$ là trường có $p^2$ phần tử. Chỉ ra rằng $\#E(k) \equiv 1 - c^{p+1}$ modulo $p$. Kiểm tra điều này với $y^2 = x^3 + x + 1$ và $p = 5$, khi đó một máy tính đếm được $27$ điểm trên trường có $25$ phần tử.
:::

::: exercise exr:dgen-hasse-compute {level=2 compute=true}
Tính hệ số Hasse $c$ của $y^2 = x^3 + x + 1$ với mọi số nguyên tố lẻ $p < 100$, trừ $p = 31$. Với những số nào trong đó ta có $c = 0$? Chỉ ra rằng $c$ xác định số điểm $N$ trên $\mathbb{F}_p$ nếu $p > 16$, và tìm $N$ từ $c$ với $p = 97$. So sánh tất cả các số với một phép đếm trực tiếp. Vì sao ta bỏ qua $31$?
:::

::: exercise exr:dgen-lift-affine {level=3}
Cho $k$ hoàn chỉnh và $X$ trơn trên $k$. Một phép nâng của một tập mở $U \subset X$ là một bó vành $\tilde{\mathcal{O}}_U$ trên $U$ như trong @sec:dgen-deligne-illusie. Một đẳng cấu các phép nâng là tuyến tính trên $W_2(k)$ và là ánh xạ đồng nhất trên $\mathcal{O}_U$.

1. Chỉ ra rằng mỗi điểm của $X$ có một lân cận mở afin với một phép nâng. Chỉ ra rằng hai phép nâng của một tập mở afin $U$ đẳng cấu với nhau. Chỉ ra rằng các tự đẳng cấu của một phép nâng là các ánh xạ $1 + pD : \tilde{y} \mapsto \tilde{y} + p\,D(y)$ với các phép suy dẫn $D \in \Gamma(U, \mathcal{T}_X)$.
2. Lấy một phủ $\mathfrak{U}$ gồm các tập mở afin $U_\lambda$ với các phép nâng $A_\lambda$, và các đẳng cấu $\psi_{\lambda\mu} : A_\lambda \to A_\mu$ trên $U_\lambda \cap U_\mu$ với $\lambda < \mu$. Định nghĩa $D_{\lambda\mu\nu}$ bởi $\psi_{\mu\nu}\psi_{\lambda\mu} = \psi_{\lambda\nu}(1 + pD_{\lambda\mu\nu})$. Chỉ ra rằng đây là một đối chu trình, và lớp của nó trong $H^2(X, \mathcal{T}_X)$ bằng $0$ khi và chỉ khi $X$ có một phép nâng.
3. Suy ra rằng mọi lược đồ afin trơn và mọi đường cong trơn trên $k$ đều có một phép nâng.
:::

::: exercise exr:dgen-product-curves {level=3}
Cho $k$ là một trường bất kỳ, có đặc số $0$ hoặc $p$. Cho $C_1$ và $C_2$ là các đường cong xạ ảnh trơn trên $k$, liên thông hình học, có giống $g_1$ và $g_2$. Cho $\mathcal{L}$ trên $C_1$ và $\mathcal{M}$ trên $C_2$ là các bó khả nghịch có bậc dương, và cho $\mathcal{N} = \mathcal{L} \boxtimes \mathcal{M}$ trên $X = C_1 \times C_2$.

1. Chỉ ra rằng $H^j(X, \Omega^i_X \otimes \mathcal{N}) = 0$ với $i + j > 2$. Ta không cần phép nâng nào, và không cần điều kiện nào về $p$.
2. Cho $g_1 \geq 1$ và $g_2 \geq 2$. Chọn $\mathcal{M}$ với $H^1(X, \Omega^1_X \otimes \mathcal{N}) \neq 0$. Vậy cận $i + j > n$ trong @thm:dgen-vanishing không thể thay được bằng $i + j \geq n$.
:::

::: exercise exr:dgen-obstruction {level=4 source=deligneillusie1987}
Cho $k$ hoàn chỉnh và $X$ trơn trên $k$, có số chiều bất kỳ. Với một phủ afin $(U_\lambda)$ của $X$, một *phép chẻ* gồm các ánh xạ $\mathcal{O}_{X'}$-tuyến tính $\hat{f}_\lambda : \Omega^1_{U'_\lambda} \to F_\ast\Omega^1_{U_\lambda}$ và, với $\lambda < \mu$, các ánh xạ tuyến tính $\hat{h}_{\lambda\mu}$ từ $\Omega^1_{X'}$ đến $F_\ast\mathcal{O}_X$ trên $U'_\lambda \cap U'_\mu$. Các giá trị của $\hat{f}_\lambda$ là các dạng đóng, và $\hat{f}_\lambda$ cảm sinh $C^{-1}$. Hơn nữa, $\hat{f}_\mu - \hat{f}_\lambda = d \circ \hat{h}_{\lambda\mu}$ và $\hat{h}_{\lambda\mu} + \hat{h}_{\mu\nu} = \hat{h}_{\lambda\nu}$. Ta chỉ ra rằng $X$ có một phép nâng lên $W_2(k)$ khi và chỉ khi có một phép chẻ với một phủ afin nào đó. Đây là một phần của [@deligneillusie1987, Mục 3].

1. Cho $A_\lambda$, $\psi_{\lambda\mu}$ và $D_{\lambda\mu\nu}$ như trong @exr:dgen-lift-affine, với một phủ đủ mịn để mỗi $A_\lambda$ có một phép nâng Frobenius $G_\lambda$. Gọi $f_\lambda$ là ánh xạ ứng với $G_\lambda$. Định nghĩa $h_{\lambda\mu}$ bằng cách so sánh $G_\mu$ với $\psi_{\lambda\mu}G_\lambda\psi_{\lambda\mu}^{-1}$, và chỉ ra rằng $f_\mu - f_\lambda = d \circ h_{\lambda\mu}$.
2. Chỉ ra rằng $(h_{\lambda\mu} + h_{\mu\nu} - h_{\lambda\nu})(dy') = D_{\lambda\mu\nu}(y)^p$.
3. Suy ra rằng một phép nâng cho ta một phép chẻ.
4. Cho trước một phép chẻ với cùng phủ đó. Tìm các ánh xạ tuyến tính $g_\lambda : \Omega^1_{U'_\lambda} \to F_\ast\mathcal{O}_{U_\lambda}$ với $\hat{f}_\lambda - f_\lambda = d \circ g_\lambda$. Chỉ ra rằng các ánh xạ $\hat{h}_{\lambda\mu} - h_{\lambda\mu} - g_\mu + g_\lambda$ có giá trị trong $\mathcal{O}_{X'}$. Kết luận rằng $X$ có một phép nâng.
:::

::: exercise exr:dgen-lean {level=2 lean=true}
Cho $B$ là một đại số trên một vành $k$, và cho $p = 0$ trong $B$. Chứng minh trong Lean rằng $d(f^p) = 0$ trong môđun các vi phân, và $d$ là tuyến tính đối với phép nhân với các lũy thừa bậc $p$.

```lean
import Mathlib.RingTheory.Kaehler.Basic
import Mathlib.Algebra.CharP.Defs

open KaehlerDifferential

variable (k B : Type*) [CommRing k] [CommRing B] [Algebra k B]

theorem d_pow_char (p : ℕ) [CharP B p] (f : B) : D k B (f ^ p) = 0 := by
  sorry

theorem d_pow_char_mul (p : ℕ) [CharP B p] (f g : B) :
    D k B (f ^ p * g) = f ^ p • D k B g := by
  sorry
```
:::

## Cùng trao đổi

1. Dãy phổ $E_1^{i,j}$ của một lược đồ xạ ảnh trơn trên $\mathbb{Q}$ suy biến, và chứng minh lại xét các trường hữu hạn. Các số chiều có tính chất gì khiến cách làm này thực hiện được?
2. Giải thích “phép chia cho $p$” cho một người bạn chỉ biết rằng $p = 0$ trong $k$. Vành $W_2(k)$ giữ vai trò nào?
3. So sánh cách dùng $\dim X < p$ trong chương này với cách dùng mẫu số $m + 1$ trong nguyên hàm của $z^m\,dz$. Đó có phải là cùng một trở ngại không?

Dự án: mở rộng chương trình cho một đường cong phẳng trơn $g(x, y) = 0$ bậc $4$ trên $\mathbb{F}_p$. Các dạng của nó có một cơ sở gồm ba phần tử, và $C$ có một ma trận cỡ $3$. Tìm ma trận này cho một vài đường cong, và so sánh vết của nó với số điểm modulo $p$.
