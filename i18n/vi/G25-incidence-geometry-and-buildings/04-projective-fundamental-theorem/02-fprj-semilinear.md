---
title: "Ánh xạ nửa tuyến tính"
source: content/G25-incidence-geometry-and-buildings/04-projective-fundamental-theorem/02-fprj-semilinear.md
source_hash: "336908df"
translator: agent
reviewed_by: ""
---

Như trong Chương 2, một không gian vectơ trên một vành chia $D$ là một không gian vectơ phải, và các quy tắc về cơ sở và số chiều giống như trên một trường (@sec:dsrg-plane). Các vectơ của $D^n$ là các cột, và các ma trận tác động từ bên trái. Khi đó $A(x\alpha) = (Ax)\alpha$, nên một ma trận cho một ánh xạ tuyến tính. Với $x \ne 0$, ta viết $[x] = xD$ cho điểm của $\mathbf{P}(V)$.

::: definition def:fprj-semilinear (Ánh xạ nửa tuyến tính) {lean="none: Mathlib has semilinear maps as linear maps over a ring homomorphism; the tie waits for Math3/G25/Ch04ProjectiveFundamentalTheorem.lean"}
Cho $V$ là một không gian vectơ trên $D$ và $V'$ là một không gian vectơ trên $D'$, và cho $\sigma \colon D \to D'$ là một đẳng cấu vành. Một ánh xạ $f \colon V \to V'$ là $\sigma$-nửa tuyến tính nếu
$$ f(x + y) = f(x) + f(y) \quad \text{và} \quad f(x\alpha) = f(x)\sigma(\alpha) $$
với mọi $x, y \in V$ và $\alpha \in D$. Một **ánh xạ nửa tuyến tính** là một ánh xạ $\sigma$-nửa tuyến tính với một $\sigma$ nào đó.
:::

Nếu $f \ne 0$, thì $f$ xác định $\sigma$: lấy $x$ với $f(x) \ne 0$, và so sánh $f(x)\sigma(\alpha)$ với $f(x)\tau(\alpha)$. Một ánh xạ nửa tuyến tính biến mỗi không gian con $U$ thành một không gian con, vì $f(x)\beta = f(x\sigma^{-1}(\beta))$. Nếu $f$ là đơn ánh, thì nó bảo toàn tính độc lập, và $\dim f(U) = \dim U$. Vậy ánh xạ $\mathbf{P}(f) \colon [x] \mapsto [f(x)]$ được xác định tốt, và ánh xạ này biến mỗi đường thẳng của $\mathbf{P}(V)$ lên một đường thẳng. Nếu $f$ là song ánh, thì $\mathbf{P}(f)$ là một phép cộng tuyến từ $\mathbf{P}(V)$ lên $\mathbf{P}(V')$.

Cho $\sigma$ là một tự đẳng cấu của $D$. Với một cột $x \in D^n$, cho $\sigma(x)$ là cột gồm các $\sigma(x_i)$. Ánh xạ này là $\sigma$-nửa tuyến tính. Nếu $f \colon D^n \to D^m$ là $\sigma$-nửa tuyến tính và $A$ là ma trận có các cột $f(e_j)$, thì
$$ f(x) = f\Bigl(\sum_j e_j x_j\Bigr) = \sum_j f(e_j)\sigma(x_j) = A\sigma(x) . $$ {#eq:fprj-coordinates}
Ánh xạ của @ex:fprj-squares là $\mathbf{P}(\sigma)$ với tự đẳng cấu Frobenius $\sigma$ của $\mathbb{F}_4$.

::: example ex:fprj-scalar (Một vô hướng không tuyến tính)
Cho $c \in D^{\times}$, và cho $\mu_c(x) = xc$. Khi đó $\mu_c(x\alpha) = x\alpha c = (xc)(c^{-1}\alpha c)$. Vậy $\mu_c$ là $\sigma$-nửa tuyến tính với tự đẳng cấu trong $\sigma(\alpha) = c^{-1}\alpha c$. Ánh xạ này tuyến tính khi và chỉ khi $c$ thuộc tâm $Z(D)$. Trên các quaternion, $\mu_i$ không tuyến tính: $\mu_i(xj) = xji = -xk$, nhưng $\mu_i(x)j = xij = xk$. Trong mọi trường hợp, $\mathbf{P}(\mu_c)$ là ánh xạ đồng nhất, vì $[xc] = [x]$.

Tương tự, nếu $f$ là $\sigma$-nửa tuyến tính, thì $x \mapsto f(x)c$ là $\sigma'$-nửa tuyến tính với $\sigma'(\alpha) = c^{-1}\sigma(\alpha)c$, và ánh xạ này cho cùng một ánh xạ trên các điểm với $f$.
:::

Vậy các ánh xạ nửa tuyến tính khác nhau có thể cho cùng một phép cộng tuyến, và định lý nói rằng không có điều gì khác xảy ra.

::: theorem thm:fprj-fundamental (Định lý cơ bản của hình học xạ ảnh) {lean="none: Mathlib has Projectivization.map for an injective semilinear map, but not the converse; the tie waits for Math3/G25/Ch04ProjectiveFundamentalTheorem.lean"}
Cho $V$ là một không gian vectơ trên $D$ và $V'$ là một không gian vectơ trên $D'$. Các số chiều có thể vô hạn.

1. Giả sử $\dim V \ge 3$, và cho $\varphi \colon \mathbf{P}(V) \to \mathbf{P}(V')$ là một song ánh biến mỗi đường thẳng của $\mathbf{P}(V)$ lên một đường thẳng của $\mathbf{P}(V')$. Khi đó có một đẳng cấu $\sigma \colon D \to D'$ và một ánh xạ $\sigma$-nửa tuyến tính song ánh $f \colon V \to V'$ với $\varphi = \mathbf{P}(f)$.
2. Giả sử $\dim V \ge 2$. Cho $f$ là $\sigma$-nửa tuyến tính và $f'$ là $\sigma'$-nửa tuyến tính, cả hai đều là đơn ánh, với $\mathbf{P}(f') = \mathbf{P}(f)$. Khi đó có $c \in D'^{\times}$ với $f'(x) = f(x)c$ với mọi $x$, và $\sigma'(\alpha) = c^{-1}\sigma(\alpha)c$ với mọi $\alpha$.
:::

Đây là **định lý cơ bản của hình học xạ ảnh**. Trong chứng minh, một điểm $[a]$ được chọn cố định chọn một vectơ $f(x)$ trong mỗi điểm $\varphi[x]$ ở ngoài $[a]$. Sau đó, các đường thẳng của một mặt phẳng cho các tổng, và các đường thẳng qua $[a]$ cho $\sigma$.

::: proof
*Các đường thẳng.* Vì $\varphi$ là đơn ánh, các đường thẳng khác nhau có các ảnh khác nhau. Một đường thẳng của $\mathbf{P}(V')$ qua $\varphi(P) \ne \varphi(Q)$ là $\varphi(PQ)$. Vậy $\varphi^{-1}$ cũng biến các đường thẳng lên các đường thẳng, và ba điểm cùng nằm trên một đường thẳng khi và chỉ khi các ảnh của chúng cùng nằm trên một đường thẳng. Vậy $\varphi$ biến các điểm của ba vectơ độc lập thành các điểm của ba vectơ độc lập.

*Các vectơ $f(x)$.* Cố định $a \ne 0$ và $a'$ với $\varphi[a] = [a']$. Cho $x \notin aD$ và $\varphi[x] = [x']$. Điểm $[x + a]$ nằm trên đường thẳng $[x][a]$ và khác $[x]$ và khác $[a]$. Vậy $\varphi[x + a] = [x'\beta + a'\gamma] = [x'\beta\gamma^{-1} + a']$ với $\beta, \gamma \ne 0$, và có một vectơ $u \ne 0$ của $\varphi[x]$ thỏa
$$ u + a' \in \varphi[x + a] . $$ {#eq:fprj-choice}
Nếu $u'$ là một vectơ khác như vậy, thì $u' + a' = (u + a')\lambda$, nên $u' - u\lambda = a'(\lambda - 1)$ nằm trong $x'D' \cap a'D' = 0$. Vậy $\lambda = 1$ và $u' = u$. Cho $f(x)$ là vectơ $u$ này.

*Các tổng trong một mặt phẳng.* Cho $a, x, y$ độc lập. Khi đó $a', f(x), f(y)$ độc lập. @fig:fprj-additive cho thấy hai bước. Điểm $[x + y + a]$ nằm trên đường thẳng qua $[x + a]$ và $[y]$ và nằm trên đường thẳng qua $[y + a]$ và $[x]$. Vậy $\varphi[x + y + a]$ nằm trên đường thẳng qua $[f(x) + a']$ và $[f(y)]$ và nằm trên đường thẳng qua $[f(y) + a']$ và $[f(x)]$. Một vectơ $(f(x) + a')\lambda + f(y)\mu = (f(y) + a')\nu + f(x)\rho$ thỏa $\lambda = \rho$, $\mu = \nu$ và $\lambda = \nu$. Vậy $\varphi[x + y + a] = [f(x) + f(y) + a']$. Tiếp theo, $[x + y]$ nằm trên đường thẳng $[x][y]$ và nằm trên đường thẳng qua $[a]$ và $[x + y + a]$. Một vectơ $f(x)\lambda + f(y)\mu = a'\nu + (f(x) + f(y) + a')\rho$ thỏa $\lambda = \mu = \rho$ và $\nu = -\rho$. Vậy $\varphi[x + y] = [f(x) + f(y)]$. Vectơ $f(x) + f(y)$ của $\varphi[x + y]$ thỏa @eq:fprj-choice với $x + y \notin aD$. Vậy
$$ f(x + y) = f(x) + f(y) \quad \text{nếu $a, x, y$ độc lập.} $$ {#eq:fprj-sum-plane}

::: figure fig:fprj-additive {fig=g25-fprj-additive width=0.62}
Mặt phẳng của $[a]$, $[x]$ và $[y]$. Điểm $[x + y + a]$ là nơi đường thẳng qua $[x + a]$ và $[y]$ và đường thẳng qua $[y + a]$ và $[x]$ cắt nhau. Đường thẳng từ $[a]$ qua điểm này cắt đường thẳng $[x][y]$ tại $[x + y]$. Một phép cộng tuyến bảo toàn cả hai bước, và vì vậy phép cộng tuyến đó bảo toàn các tổng.
:::

*Mọi tổng ở ngoài $aD$.* Cho $x, y, x + y \notin aD$ với $a, x, y$ phụ thuộc. Chọn $z \notin \langle a, x \rangle$. Điều này có thể làm được vì $\dim V \ge 3$. Khi đó $a, x, y + z$ và $a, y, z$ và $a, x + y, z$ là các bộ ba độc lập. Theo @eq:fprj-sum-plane,
$$ f(x + y) + f(z) = f(x + y + z) = f(x) + f(y + z) = f(x) + f(y) + f(z) . $$
Vậy $f(x + y) = f(x) + f(y)$ mỗi khi $x$, $y$ và $x + y$ không thuộc $aD$.

*Một ánh xạ $\sigma$ chung.* Với $x \notin aD$ và $\alpha \ne 0$, ta có $[x\alpha] = [x]$, nên $f(x\alpha) = f(x)\sigma_x(\alpha)$ với đúng một $\sigma_x(\alpha) \in D'^{\times}$. Đặt $\sigma_x(0) = 0$. Nếu $a, x, y$ độc lập, thì $a, x\alpha, y\alpha$ cũng độc lập, và
$$ f(x)\sigma_x(\alpha) + f(y)\sigma_y(\alpha) = f(x\alpha + y\alpha) = f(x + y)\sigma_{x + y}(\alpha) = f(x)\sigma_{x+y}(\alpha) + f(y)\sigma_{x+y}(\alpha) . $$
Vì $f(x)$ và $f(y)$ độc lập, $\sigma_x = \sigma_y$. Nếu $a, x, y$ phụ thuộc, lấy $z \notin \langle a, x \rangle$, và khi đó $\sigma_x = \sigma_z = \sigma_y$. Vậy có một ánh xạ chung $\sigma \colon D \to D'$ với $f(x\alpha) = f(x)\sigma(\alpha)$ với mọi $x \notin aD$.

*$\sigma$ là một đẳng cấu.* Ta có $\sigma(1) = 1$ và $\sigma(\alpha\beta) = \sigma(\alpha)\sigma(\beta)$, từ $f(x\alpha\beta) = f(x\alpha)\sigma(\beta)$. Cố định $x \notin aD$ và $z \notin \langle a, x \rangle$. Các tổng $z = (z - x) + x$ và $z - x = z + x(-1)$ cho
$$ f(z) = f(z - x) + f(x) = f(z) + f(x)\sigma(-1) + f(x) , $$
nên $\sigma(-1) = -1$. Nếu $\alpha, \beta, \alpha + \beta$ khác $0$, thì $f(x\alpha + x\beta) = f(x\alpha) + f(x\beta)$ cho $\sigma(\alpha + \beta) = \sigma(\alpha) + \sigma(\beta)$. Nếu một trong ba phần tử đó là $0$, thì điều này suy ra từ $\sigma(0) = 0$ và $\sigma(-\alpha) = -\sigma(\alpha)$. Vậy $\sigma$ là một đồng cấu vành, và nó là đơn ánh. Cho $\beta' \in D'^{\times}$. Điểm $[f(x)\beta' + a']$ của đường thẳng $\varphi[x]\varphi[a]$ không là điểm nào trong hai điểm này, nên điểm đó là $\varphi[x\alpha + a]$ với một $\alpha \ne 0$ nào đó. Các vectơ $f(x\alpha) = f(x)\sigma(\alpha)$ và $f(x)\beta'$ đều thỏa @eq:fprj-choice với $x\alpha$. Vậy $\sigma(\alpha) = \beta'$, và $\sigma$ là toàn ánh.

*Các vectơ của $aD$.* Cho $x \notin aD$. Theo @eq:fprj-choice, $f(x + a) = (f(x) + a')\lambda$ với một $\lambda$ nào đó. Lấy $z \notin \langle a, x \rangle$. Khi đó $f(a + z) = (f(z) + a')\mu$, và
$$ (f(x) + a')\lambda + f(z) = f(x + a + z) = f(x) + (f(z) + a')\mu . $$
Các vectơ $f(x)$, $f(z)$ và $a'$ độc lập, nên $\lambda = 1$ và $\mu = 1$. Vậy $f(x + a) = f(x) + a'$. Bây giờ đặt $f(a\alpha) = a'\sigma(\alpha)$. Với $\alpha \ne 0$, ta được $f(x + a\alpha) = f(x\alpha^{-1} + a)\sigma(\alpha) = f(x) + a'\sigma(\alpha)$.

*$f$ là nửa tuyến tính.* Bây giờ quy tắc $f(x\alpha) = f(x)\sigma(\alpha)$ đúng với mọi $x$. Ta kiểm tra $f(u + v) = f(u) + f(v)$. Nếu $u, v \in aD$, thì điều này đúng vì $\sigma$ có tính cộng. Nếu đúng một trong hai vectơ thuộc $aD$, thì đây là công thức ở trên. Nếu $u$, $v$ và $u + v$ không thuộc $aD$, thì điều này đã được chỉ ra ở trên. Nếu $u, v \notin aD$ và $u + v = a\alpha$, thì $f(v) = f(-u + a\alpha) = -f(u) + a'\sigma(\alpha)$, nên $f(u) + f(v) = f(a\alpha)$.

*$f$ là song ánh, và $\mathbf{P}(f) = \varphi$.* Theo cách dựng, $f(x) \ne 0$ và $[f(x)] = \varphi[x]$ với $x \ne 0$, nên $f$ là đơn ánh. Không gian con $f(V)$ có giao khác $0$ với mỗi điểm của $\mathbf{P}(V')$, vì $\varphi$ là toàn ánh. Vậy $f(V) = V'$.

*Phần 2.* Với mỗi $x \ne 0$, $f'(x) = f(x)c_x$ với $c_x \in D'^{\times}$. Với $x$ và $y$ độc lập,
$$ f(x)c_x + f(y)c_y = f'(x + y) = f(x)c_{x+y} + f(y)c_{x+y} , $$
nên $c_x = c_y$. Nếu $x$ và $y$ phụ thuộc, lấy $z$ độc lập với $x$, và khi đó $c_x = c_z = c_y$. Vậy mọi $c_x$ là cùng một $c$. Khi đó $f(x)\sigma(\alpha)c = f'(x\alpha) = f(x)c\sigma'(\alpha)$, nên $\sigma'(\alpha) = c^{-1}\sigma(\alpha)c$.
:::

Không bước nào chia cho $2$ hoặc dùng một cơ sở, nên chứng minh đúng trên $\mathbb{F}_2$.

::: remark rem:fprj-real (Trường hợp thực)
Tự đẳng cấu duy nhất của $\mathbb{R}$ là ánh xạ đồng nhất (@lem:afg-real-automorphism). Vậy mỗi phép cộng tuyến của $\mathbf{P}^n(\mathbb{R})$ với $n \ge 2$ là một phép biến đổi xạ ảnh, như @thm:pmap-fundamental đã nói cho trường hợp $n = 2$.
:::

::: check chk:fprj-semilinear
1. Trên $\mathbb{C}$, ánh xạ $x \mapsto \bar{x}$ trên $\mathbb{C}^2$ có phải là nửa tuyến tính không? Ánh xạ này cho phép cộng tuyến nào?
2. Trong chứng minh, vì sao $[x + a]$ khác $[x]$ và khác $[a]$?
3. Cho $f(x) = xi$ trên $\mathbb{H}^3$ và $f'(x) = xj$. Tìm $c$ với $f'(x) = f(x)c$, và kiểm tra $\sigma'(\alpha) = c^{-1}\sigma(\alpha)c$ với $\alpha = i$.
:::
