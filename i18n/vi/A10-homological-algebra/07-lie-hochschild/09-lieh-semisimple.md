---
title: "Liên kết: đại số Lie nửa đơn"
source: content/A10-homological-algebra/07-lie-hochschild/09-lieh-semisimple.md
source_hash: "f12eaab5"
translator: agent
reviewed_by: ""
---

Mục này dành cho người đọc A9, và mọi đại số Lie ở đây có số chiều hữu hạn trên $\mathbb{C}$. A9 chứng minh định lý Poincaré, Birkhoff và Witt (@thm:pbw-theorem), nên với nó, giải thức của @thm:lieh-resolution là đầy đủ. Một đại số Lie $\mathfrak{g} \neq 0$ là nửa đơn khi $0$ là iđêan giải được duy nhất của nó (@def:nsol-semisimple). Với các đại số này, ta chứng minh các bổ đề Whitehead, rồi chứng minh định lý Levi mà A9 phát biểu.

::: theorem thm:lieh-whitehead-semisimple (Các bổ đề Whitehead) {lean="none: phát biểu dùng đối đồng điều đại số Lie như Ext trên đại số bao phổ dụng, mà Mathlib không có"}
Cho $\mathfrak{g}$ là một đại số Lie nửa đơn trên $\mathbb{C}$ và $M$ là một $\mathfrak{g}$-môđun có số chiều hữu hạn. Khi đó $H^1(\mathfrak{g}, M) = 0$ và $H^2(\mathfrak{g}, M) = 0$. Nếu $M$ là đơn và không tầm thường, thì $H^q(\mathfrak{g}, M) = 0$ với mọi $q$.
:::

::: proof
Cho $M$ là đơn và không tầm thường. Các phần tử tác động như $0$ lên $M$ lập thành một iđêan $I \neq \mathfrak{g}$. Theo @cor:kill-ideals và @thm:kill-simple-ideals, $\mathfrak{g} = I \oplus I'$ với một iđêan nửa đơn $I' \cong \mathfrak{g}/I$, và $M$ là một $I'$-môđun trung thành. Cho $\beta$ là dạng vết của $M$ trên $I'$, với các cơ sở đối ngẫu $x_i$ và $y_i$ của $I'$, và đặt $c = \sum_i x_iy_i \in U(I') \subseteq U(\mathfrak{g})$. Phép tính trong chứng minh của @prop:ssla-casimir-commutes chỉ dùng các móc, nên nó đúng trong $U(I')$. Vì $[I, I'] = 0$, $c$ nằm trong tâm của $U(\mathfrak{g})$. Ngoài ra, $\varepsilon(c) = 0$. Theo @prop:ssla-casimir-scalar, $c$ tác động lên $M$ như số $\dim I'/\dim M \neq 0$. Vậy $H^q(\mathfrak{g}, M) = 0$ theo @lem:lieh-central.

Với môđun tầm thường, $[\mathfrak{g}, \mathfrak{g}] = \mathfrak{g}$ theo @cor:kill-ideals, và do đó $H^1(\mathfrak{g}, \mathbb{C}) = 0$. Bằng quy nạp theo số chiều, như trong @thm:lieh-whitehead, $H^1(\mathfrak{g}, M) = 0$ với mọi $M$. Đây cũng là @prop:ssla-whitehead.

Cho $f \in C^2(\mathfrak{g}, \mathbb{C})$ là một đối chu trình. Định nghĩa $\varphi\colon \mathfrak{g} \to \mathfrak{g}^\ast = \operatorname{Hom}(\mathfrak{g}, \mathbb{C})$ bằng $\varphi(x)(z) = f(x, z)$. Theo @eq:lieh-hom-module, $(x\varphi(y))(z) = -f(y, [x, z])$. Với $df = 0$ từ @eq:lieh-low, ta có
$$ \big(x\varphi(y) - y\varphi(x) - \varphi([x, y])\big)(z) = f([x, z], y) - f([y, z], x) - f([x, y], z) = 0 . $$
Vậy $\varphi$ là một phép suy dẫn vào $\mathfrak{g}^\ast$, do đó $\varphi(x) = x\lambda$ với một $\lambda \in \mathfrak{g}^\ast$ nào đó. Điều này có nghĩa là $f(x, z) = -\lambda([x, z]) = (d\lambda)(x, z)$. Vậy $H^2(\mathfrak{g}, \mathbb{C}) = 0$, và phép quy nạp cho $H^2(\mathfrak{g}, M) = 0$.
:::

Chứng minh của @cor:lieh-reducible chỉ cần $H^1 = 0$. Vậy nó là một chứng minh thứ hai của định lý Weyl (@thm:ssla-weyl). Từ $H^2 = 0$, ta có một định lý mới. Căn $\operatorname{Rad}\mathfrak{g}$ là iđêan giải được lớn nhất của $\mathfrak{g}$ (@def:nsol-radical).

::: theorem thm:lieh-levi (Levi) {lean="none: chứng minh cần phân tích Levi, mà Mathlib không có"}
Cho $\mathfrak{g}$ là một đại số Lie có số chiều hữu hạn trên $\mathbb{C}$ với căn $\mathfrak{r}$. Khi đó $\mathfrak{g}$ có một đại số con $\mathfrak{s}$ với $\mathfrak{g} = \mathfrak{s} \oplus \mathfrak{r}$ như các không gian vectơ.
:::

::: proof
Ta dùng quy nạp theo $\dim \mathfrak{r}$. Nếu $\mathfrak{r} = 0$ hoặc $\mathfrak{r} = \mathfrak{g}$, không có gì để chứng minh. Nếu không, $\mathfrak{g}/\mathfrak{r}$ là nửa đơn (@prop:nsol-quotient-semisimple).

*Trường hợp thứ nhất: $\mathfrak{r}$ là abel.* Khi đó $\mathfrak{g}$ là một mở rộng của $\mathfrak{g}/\mathfrak{r}$ bởi đại số abel $\mathfrak{r}$. Lớp của nó nằm trong $H^2(\mathfrak{g}/\mathfrak{r}, \mathfrak{r}) = 0$, nên nó chẻ ra theo @thm:lieh-extensions. Lấy $\mathfrak{s}$ là ảnh của phép chẻ.

*Trường hợp thứ hai: $\mathfrak{r}' = [\mathfrak{r}, \mathfrak{r}] \neq 0$.* Theo đồng nhất thức Jacobi, $\mathfrak{r}'$ là một iđêan của $\mathfrak{g}$, và $\mathfrak{r}' \neq \mathfrak{r}$ vì $\mathfrak{r}$ là giải được. Căn của $\mathfrak{g}/\mathfrak{r}'$ là $\mathfrak{r}/\mathfrak{r}'$, có số chiều nhỏ hơn. Theo quy nạp, $\mathfrak{g}/\mathfrak{r}' = \mathfrak{l}/\mathfrak{r}' \oplus \mathfrak{r}/\mathfrak{r}'$ với một đại số con $\mathfrak{l}$ của $\mathfrak{g}$ chứa $\mathfrak{r}'$. Ở đây $\mathfrak{l}/\mathfrak{r}' \cong \mathfrak{g}/\mathfrak{r}$ là nửa đơn, nên $\mathfrak{r}'$ là căn của $\mathfrak{l}$. Lại theo quy nạp, $\mathfrak{l} = \mathfrak{s} \oplus \mathfrak{r}'$. Khi đó $\mathfrak{g} = \mathfrak{l} + \mathfrak{r} = \mathfrak{s} + \mathfrak{r}$, và $\mathfrak{s} \cap \mathfrak{r} \subseteq \mathfrak{l} \cap \mathfrak{r} = \mathfrak{r}'$ cho $\mathfrak{s} \cap \mathfrak{r} = 0$.
:::

Đây lại là định lý chính của Wedderburn, với căn thay cho $J$ và $H^2(\mathfrak{g}/\mathfrak{r}, -)$ thay cho $HH^2(A/J, -)$. Trong @ex:nsol-levi-affine, ta thấy $\mathfrak{s} \cong \mathfrak{sl}_2$ và $\mathfrak{r} = \mathbb{C}^2$.

::: check chk:lieh-semisimple
1. Tìm $\mathfrak{s}$ và $\mathfrak{r}$ với $\mathfrak{g} = \mathfrak{gl}_n(\mathbb{C})$.
2. $\mathfrak{s}$ có duy nhất trong @ex:nsol-levi-affine không?
:::
