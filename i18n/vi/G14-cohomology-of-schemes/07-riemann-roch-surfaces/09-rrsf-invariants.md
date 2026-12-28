---
title: "Các bất biến của một mặt"
source: content/G14-cohomology-of-schemes/07-riemann-roch-surfaces/09-rrsf-invariants.md
source_hash: "1aef69a6"
translator: agent
reviewed_by: ""
---

Một đường cong trơn có một số, đó là giống. Một mặt $X$ có ba số $q$, $p_g$ và $K^2$, với $\chi(\mathcal{O}_X) = 1 - q + p_g$. Trong mục này $q$ lại là độ bất thường. Các số này cho biết điều gì, và chúng có độc lập với nhau không?

## Qua một phép nổ

::: proposition prop:rrsf-birational (Các số của một phép nổ) {lean="none: Mathlib không có các phép nổ"}
Cho $\pi : \widetilde{X} \to X$ là phép nổ của một mặt tại một điểm đóng. Khi đó $\widetilde{X}$ và $X$ có cùng $q$, cùng $p_g$ và cùng $\chi(\mathcal{O})$. Nhưng $K_{\widetilde{X}}^2 = K_X^2 - 1$.
:::

::: proof
Theo @thm:rrsf-blow-up-cohomology, $h^i(\mathcal{O}_{\widetilde{X}}) = h^i(\mathcal{O}_X)$ với mọi $i$. Theo @thm:rrsf-blow-up, $K_{\widetilde{X}} \sim \pi^\ast K_X + E$ với $\pi^\ast K_X \cdot E = 0$ và $E^2 = -1$.
:::

Vậy $q$ và $p_g$ không thay đổi qua các phép nổ, còn $K^2$ đếm chúng.

## Mặt kẻ

Cho $C$ là một đường cong xạ ảnh trơn liên thông có giống $g$ trên $k$, và cho $\mathcal{E}$ là một bó tự do địa phương hạng $2$ trên $C$. [[projective-bundle|Phân thớ xạ ảnh]] $\pi : \mathbb{P}(\mathcal{E}) \to C$ của Mục 3.7 là một **mặt kẻ hình học**. Các thớ của nó trên các điểm đóng là các đường thẳng xạ ảnh.

::: proposition prop:rrsf-ruled (Các mặt kẻ) {lean="none: Mathlib không có các phân thớ xạ ảnh"}
Cho $X = \mathbb{P}(\mathcal{E})$, cho $\xi$ là một ước với $\mathcal{O}_X(\xi) \cong \mathcal{O}(1)$, và cho $F$ là một thớ.

1. Lược đồ $X$ là một mặt với $q = g$ và $p_g = 0$.
2. Ánh xạ $\mathbb{Z} \oplus \operatorname{Pic} C \to \operatorname{Pic} X$, $(n, \mathcal{N}) \mapsto \mathcal{O}(n) \otimes \pi^\ast\mathcal{N}$, là một đẳng cấu.
3. Ta có $F^2 = 0$, $\xi \cdot F = 1$ và $\xi^2 = \deg\mathcal{E}$. Vậy $\operatorname{Num} X = \mathbb{Z}\xi \oplus \mathbb{Z}F$.
4. Ta có $K \equiv -2\xi + (2g - 2 + \deg\mathcal{E})F$ và $K^2 = 8(1 - g)$.
:::

::: proof

1. Địa phương trên $C$, cấu xạ $\pi$ là $\mathbb{P}^1_V \to V$. Vậy nó trơn có số chiều tương đối $1$, và $X$ trơn trên $k$ có số chiều $2$ (@prop:smo-permanence). Cho $\mathcal{H}$ là một bó dồi dào trên $C$, và cho $s_0, \dots, s_m$ là các lát cắt sinh ra $\mathcal{E} \otimes \mathcal{H}^n$. Theo phần 1 của @thm:cpsp-projective-bundle, chúng là các lát cắt của $\mathcal{O}(1) \otimes \pi^\ast\mathcal{H}^n$, và chúng cho ta một cấu xạ $X \to \mathbb{P}^m_k \times C$. Trên một tập afin nhỏ $\operatorname{Spec} A \subset C$, cấu xạ này đến từ một toàn ánh $A[z_0, \dots, z_m] \to A[x_0, x_1]$ giữa các vành phân bậc. Vậy nó là một phép nhúng đóng, và $X$ là xạ ảnh. Theo phần 5 của cùng định lý ấy, $h^i(\mathcal{O}_X) = h^i(\mathcal{O}_C)$, và số này là $1, g, 0$ với $i = 0, 1, 2$. Nói riêng, $X$ liên thông.
2. Giả sử $\mathcal{O}(n) \otimes \pi^\ast\mathcal{N}$ là tầm thường. Bậc của nó trên một thớ là $n = 0$, và $\mathcal{N} \cong \pi_\ast\pi^\ast\mathcal{N} \cong \mathcal{O}_C$. Vậy ánh xạ là đơn ánh. Cho $\mathcal{L}$ là một bó khả nghịch trên $X$. Thớ tại điểm tổng quát của $\pi$ là đường thẳng $\mathbb{P}^1$ trên trường hàm $K(C)$. Theo @cor:lbd-pic-pn, có một $n$ sao cho $\mathcal{L}(-n)$ là tầm thường trên thớ này. Một cơ sở ở đó là một lát cắt hữu tỉ $s$ của $\mathcal{L}(-n)$, không có không điểm và cực điểm trên thớ tại điểm tổng quát. Vậy mỗi đường cong trong ước của $s$ có ảnh là một điểm đóng của $C$, và nó là một thớ $\pi^\ast P$. Do đó $\mathcal{L}(-n) \cong \pi^\ast\mathcal{O}_C(\sum_i m_iP_i)$.
3. Hai số đầu tiên suy ra từ @eq:rrsf-fibres và $\deg\mathcal{O}(1)|_F = 1$. Với số thứ ba, ta cần $\omega_X$. Theo @prop:smo-locally-free, @lem:smo-det và phần 3 của @thm:cpsp-projective-bundle,
   $$ \omega_X \cong \pi^\ast\omega_C \otimes \omega_{X/C} \cong \pi^\ast(\omega_C \otimes \det\mathcal{E}) \otimes \mathcal{O}(-2) . $$ {#eq:rrsf-ruled-canonical}
   Theo @def:rrsf-intersection, $\xi^2 = \chi(\mathcal{O}_X) - 2\chi(\mathcal{O}(-1)) + \chi(\mathcal{O}(-2))$. Mọi ảnh trực tiếp của $\mathcal{O}(-1)$ đều bằng $0$, nên mọi nhóm đối đồng điều của $\mathcal{O}(-1)$ bằng $0$ (@cor:shfc-leray). Theo tính đối ngẫu, $\chi(\mathcal{O}(-2)) = \chi(\pi^\ast(\omega_C \otimes \det\mathcal{E}))$, và số này là $\chi(\omega_C \otimes \det\mathcal{E}) = 2g - 2 + \deg\mathcal{E} + 1 - g$. Kết hợp lại, ta được $\xi^2 = (1 - g) + (g - 1 + \deg\mathcal{E}) = \deg\mathcal{E}$. Theo phần 2, các lớp của $\xi$ và $F$ sinh ra $\operatorname{Num} X$. Chúng độc lập, vì $(x\xi + yF) \cdot F = x$ và $yF \cdot \xi = y$.
4. Khẳng định thứ nhất là @eq:rrsf-ruled-canonical. Với $e = \deg\mathcal{E}$, ta được $K^2 = 4e - 4(2g - 2 + e) = 8(1 - g)$.
:::

::: example ex:rrsf-hirzebruch (Một đường cong có bình phương -n)
Cho $C = \mathbb{P}^1_k$, $n \geq 0$ và $X = \mathbb{P}(\mathcal{O} \oplus \mathcal{O}(-n))$. Khi đó $\xi^2 = -n$. Một thương khả nghịch $\mathcal{E} \to \mathcal{N}$ là một cấu xạ $\sigma : C \to X$ trên $C$ với $\sigma^\ast\mathcal{O}(1) \cong \mathcal{N}$ (@def:fop-projective-bundle). Ảnh $S$ của nó có $S \cdot F = 1$ và $S \cdot \xi = \deg\mathcal{N}$. Vậy $S \equiv \xi + bF$ với $-n + b = \deg\mathcal{N}$, và $S^2 = -n + 2b$.

Phép chiếu lên $\mathcal{O}(-n)$ cho ta một đường cong $S_0 \equiv \xi$ với $S_0^2 = -n$. Phép chiếu lên $\mathcal{O}$ cho ta $S_1 \equiv \xi + nF$ với $S_1^2 = n$. Hai đường cong này rời nhau, và $S_0 \cdot S_1 = -n + n = 0$ khớp với điều đó. Với $n = 0$, mặt này là mặt bậc hai.

Giả sử $n > 0$, và cho $D \neq S_0$ là một đường cong trên $X$ với $D \equiv a\xi + bF$. Khi đó $a = D \cdot F \geq 0$ và $b - an = D \cdot S_0 \geq 0$. Vậy $D^2 = a(2b - an) \geq 0$. Do đó $S_0$ là đường cong duy nhất có bình phương âm, và $n$ được xác định bởi $X$. Hai mặt loại này với các số $n$ khác nhau thì không đẳng cấu, và tất cả chúng đều có $q = p_g = 0$ và $K^2 = 8$.
:::

## Công thức Noether

Gọi $\chi(\Omega^i_X)$ là đặc trưng Euler của bó các $i$-dạng, và đặt
$$ e(X) = \sum_{i, j} (-1)^{i + j}h^j(X, \Omega_X^i) = 2\chi(\mathcal{O}_X) - \chi(\Omega_X) . $$ {#eq:rrsf-hodge-sum}
Đẳng thức thứ hai đúng vì $\chi(\Omega^2_X) = \chi(\omega_X) = \chi(\mathcal{O}_X)$. Phát biểu tiếp theo là **công thức Noether**.

::: theorem thm:rrsf-noether (Công thức Noether) {lean="none: được phát biểu ở đây, không được chứng minh"}
Với mỗi mặt $X$ ta có $12\chi(\mathcal{O}_X) = K^2 + e(X)$.
:::

Ta phát biểu định lý này và không chứng minh nó, và không có chứng minh nào trong chương này dùng nó. Định lý nằm trong Mục 4.1 của [@liedtke2013], cho mọi đặc số, với số Chern thứ hai $c_2(X)$ ở vị trí của $e(X)$. Trong Mục 13.5, công thức này và đẳng thức $c_2(X) = e(X)$ được suy ra từ một định lý khác được phát biểu ở đó. Công thức cùng tên cho các đường cong phẳng (@thm:blw-noether) là một kết quả khác. Ta có thể kiểm tra định lý vừa phát biểu trên mọi mặt mà ta biết.

::: example ex:rrsf-noether (Ba phép kiểm tra)

1. *Mặt trong không gian.* Cho $X \subset P = \mathbb{P}^3_k$ là một mặt trơn bậc $d$. Ta có các dãy khớp
   $$ 0 \to \mathcal{O}_X(-d) \to \Omega_P|_X \to \Omega_X \to 0 , \qquad 0 \to \Omega_P|_X \to \mathcal{O}_X(-1)^4 \to \mathcal{O}_X \to 0 $$
   (@cor:sdua-smooth, @eq:cpsp-euler-sequence). Theo @eq:rrsf-space, $\chi(\mathcal{O}_X(-1)) = \chi(\mathcal{O}_X) + \frac{1}{2}d(d - 3)$ và $\chi(\mathcal{O}_X(-d)) = \chi(\mathcal{O}_X) + d^2(d - 2)$. Vậy
   $$ \chi(\Omega_X) = 2\chi(\mathcal{O}_X) + 2d(d - 3) - d^2(d - 2) , \qquad e(X) = d(d^2 - 4d + 6) . $$ {#eq:rrsf-space-euler}
   Với $d = 1, \dots, 7$, số này là $3, 4, 9, 24, 55, 108, 189$. Và $K^2 + e(X) = d(d - 4)^2 + d(d^2 - 4d + 6) = 2d^3 - 12d^2 + 22d$, tức là $12 + 12\binom{d - 1}{3}$.
2. *Mặt kẻ.* Dãy $0 \to \pi^\ast\omega_C \to \Omega_X \to \omega_{X/C} \to 0$ cho ta $\chi(\Omega_X) = 2(g - 1)$. Thật vậy, $\chi(\pi^\ast\omega_C) = \chi(\omega_C) = g - 1$, và theo tính đối ngẫu, $\chi(\omega_{X/C}) = \chi(\pi^\ast\omega_C)$. Vậy $e(X) = 4(1 - g)$, và $8(1 - g) + 4(1 - g) = 12(1 - g)$.
3. *Phép nổ.* Ánh xạ $\pi^\ast\Omega_X \to \Omega_{\widetilde{X}}$ là một đẳng cấu bên ngoài $E$, nên nó là đơn ánh. Trong mảnh $v = su$, đối hạt nhân của nó được sinh bởi $ds$, và $u\,ds = dv - s\,du$ bằng $0$ trong đó. Vậy đối hạt nhân là $\Omega_E \cong \mathcal{O}_E(-2)$ với $\chi = -1$. Do đó $e(\widetilde{X}) = e(X) + 1$, và nếu công thức đúng với $X$ thì nó đúng với $\widetilde{X}$.
:::

Vậy công thức này được chứng minh ở đây cho mặt phẳng, cho các mặt trong $\mathbb{P}^3_k$, cho các mặt kẻ và cho mọi phép nổ của chúng. Nó nói rằng $K^2$ và $e(X)$ không độc lập với $q$ và $p_g$. Việc phân loại các mặt theo các số này không phải là một chủ đề của tập sách này.

::: check chk:rrsf-invariants

1. Mặt phẳng $\mathbb{P}^2_k$ có thể đẳng cấu với một mặt $\mathbb{P}(\mathcal{E})$ hay không?
2. Một mặt bậc ba trơn là mặt phẳng được nổ tại sáu điểm. Tìm $e(X)$ bằng hai cách.
3. Cho $X$ là một mặt với $K \sim 0$ và $q = 0$. Công thức Noether nói gì về $e(X)$, và về $h^1(X, \Omega_X)$ nếu $h^0(X, \Omega_X) = 0$?
:::
