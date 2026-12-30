---
title: "Lời giải"
source: content/A18-noncommutative-rings/01-weyl-algebra/solutions.md
source_hash: "cbd93176"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:weya-opening
1. $\partial x^2 = (x\partial + 1) x = x \partial x + x = x(x\partial + 1) + x = x^2 \partial + 2x$.
2. Toán tử cho $x^2 \cdot 6x + 4x \cdot 3x^2 + 2x^3 = 20 x^3$, và $\partial^2 x^5 = 20 x^3$. Hai kết quả trùng nhau, như @ex:weya-two-two dự đoán.
3. $c_m = m^2$, vì $x\partial$ nhân $x^m$ với $m$.
:::

::: answer chk:weya-basis
1. $\partial_1 x_1 x_2 \partial_2 = (x_1 \partial_1 + 1) x_2 \partial_2 = x_1 x_2 \partial_1 \partial_2 + x_2 \partial_2$, vì $\partial_1$ giao hoán với $x_2$.
2. $3x^2 \partial^2 + \partial$.
3. $\partial^2 x = x \partial^2 + 2\partial$, nên $\rho(\partial^2 x)(1) = x y^2 + 2y$. Tính trực tiếp: $X(1) = x$, $D(x) = 1 + xy$, và $D(1 + xy) = 2y + xy^2$.
4. $\theta(\partial^3) = 0$ trong đặc số $3$, nên $\theta(\partial^3 + x)$ là phép nhân với $x$.
:::

::: answer chk:weya-filtrations
1. Theo thứ tự chuẩn, phần tử này là $\partial^3 + x^3 \partial + x^2$. Cấp của nó là $3$, với ký hiệu $\xi^3$. Bậc Bernstein của nó là $4$, với ký hiệu $x^3 \xi$.
2. $\dim B_1 = 3$, với cơ sở $1, x, \partial$. $\dim B_2 = 6$, với cơ sở $1, x, \partial, x^2, x\partial, \partial^2$. Cả hai đều khớp với $\binom{m+2}{2}$.
3. Vành phân bậc liên kết là giao hoán theo @prop:weya-graded, nên @lem:weya-symbol-product (2) áp dụng được.
:::

::: answer chk:weya-simple
1. $[x\partial^2, x] = 2x\partial$, rồi $[2x\partial, x] = 2x$, rồi $[\partial, 2x] = 2$, khác $0$.
2. Trong đặc số $2$, $[\partial, x^2] = 2x = 0$ và $x^2$ giao hoán với $x$, nên $x^2$ thuộc tâm. Trên $\mathbb{Q}$, $[\partial, x^2] = 2x \neq 0$, nên $x^2$ không thuộc tâm.
3. Mọi bước của (1). @prop:weya-graded đúng trên mọi trường, một vành đa thức trên một trường là một miền nguyên, và @lem:weya-symbol-product đúng cho mọi vành lọc. Không bước nào chia cho một số nguyên.
4. $3^{2 \cdot 2} = 81$, theo @prop:weya-centre.
:::

::: answer chk:weya-noetherian
1. Mỗi phần tử của $L$ có dạng $P\partial$, với ký hiệu $\sigma(P)\xi$ theo @lem:weya-symbol-product. Đơn thức $x^a \xi^{b+1}$ là ký hiệu của $x^a \partial^b \cdot \partial$. Vậy $\operatorname{gr} L = \xi\, k[x, \xi]$.
2. $\tau(x^2 \partial) = \tau(\partial) \tau(x)^2 = -\partial x^2 = -x^2 \partial - 2x$.
3. Ở bước đầu tiên. Mọi phần tử khác không đều phải có một bậc $d \geq 0$, để tồn tại một phần tử $u$ có bậc nhỏ nhất và $u - v \neq 0$ có bậc nhỏ hơn.
4. $\partial A_1 \supsetneq \partial^2 A_1 \supsetneq \cdots$. Nếu $\partial^m = \partial^{m+1} P$, thì $1 = \partial P$ trong miền $A_1$. Bậc Bernstein của $\partial P$ ít nhất là $1$, mâu thuẫn.
:::

::: answer chk:weya-operators
1. Với $g \in k[x]$, $[\frac{d}{dx}, f](g) = (fg)' - f g' = f' g$. Vậy $[\frac{d}{dx}, f]$ là phép nhân với $f'$, và phép nhân này nằm trong $D_0$.
2. Cách làm cho $g_0 = \varphi(1) = 0$ và $g_1 = \varphi(x) - g_0 x = x^3$. Vậy $P = x^3 \partial$.
3. Chứng minh dùng đặc số $0$ để chia cho $c!$ và để có tính đơn ánh của $\theta$. Bao hàm thức $\theta(F_m A_n) \subseteq D_m(S)$ và @lem:weya-low-degree đúng trong mọi đặc số.
:::

::: answer chk:weya-left-ideals
1. Viết $P = Q\partial + f(x)$, như trong chứng minh của @prop:weya-annihilator. Khi đó $P \cdot 1 = f$. Vậy $P \cdot 1 = 0$ khi và chỉ khi $P \in A_1 \partial$.
2. $\partial^3 = \partial \cdot \partial^2$ và $x^2 \partial - x = x(x\partial - 1)$. Vậy $U = \partial$ và $V = x$.
3. Bốn. Lập luận trong @sec:weya-left-ideals cho ít nhất $3 + 1 = 4$, và $x^3, x^2 y, x y^2, y^3$ sinh ra iđêan đó.
:::

::: answer chk:weya-dixmier
1. $J_F$ có các hàng $(1, 0)$ và $(2x, 1)$, nên $\det J_F = 1$, và $J_F^{-1}$ có các hàng $(1, 0)$ và $(-2x, 1)$. Vậy $D_1 = \partial_1 - 2x \partial_2$ và $D_2 = \partial_2$. Nghịch đảo là $G(u, v) = (u, v - u^2)$. Cuối cùng, $[D_1, y + x^2] = 2x - 2x = 0$.
2. Các tích $xy$ và $y^2$ không đổi khi $x$ và $y$ đổi dấu, nên $F_1$ cũng không đổi. Mọi số hạng của $F_2$ và của $F_3$ có bậc toàn phần lẻ theo $x$ và $y$, nên cả hai đều đổi dấu.
3. Ánh xạ $(F_1, F_2, F_3, x_4)$ là một phản ví dụ trong chiều $4$, như trong @thm:weya-dixmier-fails. Thêm biến chỉ làm tăng chiều. Một phản ví dụ trong chiều $3$ không cho biết gì về chiều $2$.
:::

::: answer chk:weya-next
1. $\sigma_{m, \lambda}(\sigma_{m, \mu}(x)) = \sigma_{m, \lambda}(x + \mu \partial^m) = x + (\lambda + \mu) \partial^m$, và cả hai ánh xạ đều giữ nguyên $\partial$. Hai tự đồng cấu trùng nhau tại $x$ và $\partial$ thì bằng nhau.
2. $\sigma_{1,1} \circ \tau_{1,-1} \circ \sigma_{1,1}$. Ánh xạ này biến $x$ thành $\sigma_{1,1}(\tau_{1,-1}(x + \partial)) = \sigma_{1,1}(\partial) = \partial$. Nó biến $\partial$ thành $\sigma_{1,1}(\partial - x) = \partial - x - \partial = -x$.
3. Một đẳng cấu giữ nguyên số chiều. Một đại số con $B \subseteq A$ với $\dim B = \dim A < \infty$ chính là $A$.
:::

## Bài tập

::: solution exr:weya-normal-cube
Theo @exr:weya-dpow-xpow, hoặc tính bằng tay, $\partial^3 x = x \partial^3 + 3 \partial^2$ và $\partial x^3 = x^3 \partial + 3x^2$. Trên $x^2$, đẳng thức thứ nhất cho $\partial^3(x^3) = 6$ và $0 + 3 \cdot 2 = 6$. Đẳng thức thứ hai cho $\partial(x^5) = 5x^4$ và $x^3 \cdot 2x + 3x^2 \cdot x^2 = 5x^4$.
:::

::: solution exr:weya-bracket-square
Quy tắc thứ hai của @eq:weya-leibniz với $a = b = \partial$ cho $[\partial^2, f] = \partial [\partial, f] + [\partial, f] \partial = \partial f' + f' \partial$. Theo @lem:weya-brackets, $\partial f' = f' \partial + f''$. Vậy $[\partial^2, f] = 2 f' \partial + f''$.
:::

::: solution exr:weya-euler-falling
Theo @ex:weya-euler-cube, $E^2 = x^2 \partial^2 + x\partial$, nên $E(E-1) = E^2 - E = x^2 \partial^2$. Tiếp theo, $E(E-1)(E-2) = E^3 - 3E^2 + 2E$. Với $E^3 = x^3 \partial^3 + 3x^2 \partial^2 + x\partial$, biểu thức này bằng $x^3 \partial^3$. Tổng quát, $E(E-1) \cdots (E-j+1) = x^j \partial^j$, khớp với tác động lên $x^m$.
:::

::: solution exr:weya-bernstein-count
Bậc $0$: $1$. Bậc $1$: $x_1, x_2, \partial_1, \partial_2$. Bậc $2$: mười tích của hai trong bốn chữ này, cho phép lặp lại và với $x$ ở bên trái: $x_1^2, x_2^2, x_1 x_2, \partial_1^2, \partial_2^2, \partial_1 \partial_2, x_1 \partial_1, x_1 \partial_2, x_2 \partial_1, x_2 \partial_2$. Tổng cộng $1 + 4 + 10 = 15 = \binom{6}{4}$.
:::

::: solution exr:weya-dpow-xpow
Viết $c_j(a) = j! \binom{a}{j} \binom{b}{j}$, với $b$ cố định. Ta quy nạp theo $a$. Với $a = 0$, cả hai vế đều là $x^b$. Theo @lem:weya-brackets, $\partial x^m = x^m \partial + m x^{m-1}$. Nhân bên trái công thức cho $a$ với $\partial$:

$$ \partial x^{b-j} \partial^{a-j} = x^{b-j} \partial^{a+1-j} + (b - j)\, x^{b-j-1} \partial^{a-j} . $$

Vậy hệ số của $x^{b-j} \partial^{a+1-j}$ trong $\partial^{a+1} x^b$ là $c_j(a) + (b - j + 1)\, c_{j-1}(a)$. Vì $(b - j + 1) \binom{b}{j-1} = j \binom{b}{j}$, hệ số này bằng $j! \binom{b}{j} \bigl( \binom{a}{j} + \binom{a}{j-1} \bigr) = c_j(a+1)$. Mọi hệ số đều là số nguyên, nên công thức đúng trong mọi đặc số. Với $a = b = 3$:

$$ \partial^3 x^3 = x^3 \partial^3 + 9 x^2 \partial^2 + 18 x \partial + 6 . $$
:::

::: solution exr:weya-kx-module
Cho $k$ có đặc số $0$, và cho $N \neq 0$ là một môđun con. Chọn $f \in N$ có bậc $d$ với hệ số cao nhất $c \neq 0$. Khi đó $\partial^d \cdot f = d!\, c$ là một hằng số khác không nằm trong $N$, nên $1 \in N$. Khi đó $x^m \cdot 1 = x^m \in N$ với mọi $m$, và $N = k[x]$.

Trong đặc số $p$, không gian $N = x^p k[x]$ đóng với phép nhân với $x$. Ngoài ra $\partial \cdot x^m = m x^{m-1}$, bằng $0$ khi $m = p$ và nằm trong $N$ khi $m > p$. Vậy $N$ là một môđun con. Nó chứa $x^p$ và không chứa $1$.
:::

::: solution exr:weya-fourier
Ta có $[\varphi(\partial), \varphi(x)] = [-x, \partial] = [\partial, x] = 1$. Vậy $\varphi$ là một tự đồng cấu theo tính chất sau @def:weya-weyl-algebra. Khi đó $\varphi^2(x) = \varphi(\partial) = -x$ và $\varphi^2(\partial) = \varphi(-x) = -\partial$. Vậy $\varphi^4$ giữ nguyên $x$ và $\partial$, và $\varphi^4$ là ánh xạ đồng nhất. Do đó $\varphi$ là song ánh, với nghịch đảo $\varphi^3$. Ngoài ra $\varphi \neq \mathrm{id}$. Ánh xạ $\varphi^2$ là ánh xạ đồng nhất khi và chỉ khi $-x = x$, tức là trong đặc số $2$. Vậy cấp bằng $4$, hoặc bằng $2$ trong đặc số $2$.
:::

::: solution exr:weya-gauge
$[\partial + f(x), x] = [\partial, x] + [f(x), x] = 1$, nên $\psi_f$ tồn tại. Ánh xạ $\psi_g$ giữ nguyên $x$, nên nó giữ nguyên mọi đa thức theo $x$. Do đó $\psi_g(\psi_f(\partial)) = \psi_g(\partial) + f(x) = \partial + g(x) + f(x)$. Vậy $\psi_g \circ \psi_f$ và $\psi_{f+g}$ trùng nhau trên các phần tử sinh, nên chúng bằng nhau. Vì $\psi_0$ là ánh xạ đồng nhất, nghịch đảo của $\psi_f$ là $\psi_{-f}$, và $\psi_f$ là một tự đẳng cấu. Với $f = \lambda x^m$, đây là $\tau_{m, \lambda}$ của @sec:weya-next.
:::

::: solution exr:weya-units
Các hằng số khác không là khả nghịch. Cho $PQ = 1$. Khi đó $P$ và $Q$ khác không. Trang bị cho $A_n(k)$ lọc Bernstein. Vành phân bậc liên kết của nó là một miền theo @prop:weya-graded. Theo @lem:weya-symbol-product, bậc của $PQ$ là $\deg P + \deg Q$, và bậc này bằng $\deg 1 = 0$. Vậy $\deg P = 0$, và $P \in B_0 = k$.
:::

::: solution exr:weya-xp-ideal
Theo @prop:weya-centre, $x_1^p$ thuộc tâm. Vậy $P x_1^p Q = P Q x_1^p$ nằm trong $A_n x_1^p$ với mọi $P$ và $Q$, và $A_n x_1^p$ là một iđêan hai phía. Nó chứa $x_1^p \neq 0$. Giả sử $1 = P x_1^p$. Với lọc Bernstein, @lem:weya-symbol-product cho $0 = \deg P + p \geq p$, điều này sai. Vậy $1 \notin A_n x_1^p$.
:::

::: solution exr:weya-keller-char-p
$f'(t) = 1 + p t^{p-1} = 1$. Các nghiệm của $f$ là $0$ và các nghiệm của $t^{p-1} + 1$. Trường $k$ đóng đại số, nên $t^{p-1} + 1$ có một nghiệm $t_0$, và $t_0 \neq 0$. Khi đó $f(0) = f(t_0) = 0$, nên $f$ không là đơn ánh trên $k$. Một nghịch đảo đa thức sẽ làm $f$ là đơn ánh. Vậy trong đặc số $p$, giả thuyết Jacobi sai ngay với $n = 1$, trong khi trong đặc số $0$ nó đúng với $n = 1$. Vì lý do này, các giả thuyết được phát biểu trong đặc số $0$.
:::

::: solution exr:weya-alpoege-compute
1. Các bậc là $7$, $6$ và $4$, đến từ các số hạng $x^3 y^3 z$, $3x^3 y^2 z$ và $-x^3 z$. `Det3(Jacobian(Alpoege()))` là hằng số $-2$.
2. `Eval` cho $(-\frac14, 0, 0)$ tại mỗi điểm trong ba điểm.
3. Viết $D_i = \sum_l c_{il} \partial_l$. Khi đó $D_i(F_j) = (J_F J_F^{-1})_{ji} = \delta_{ij}$, và chương trình xác nhận điều này. Hệ số của $\partial_l$ trong $[D_i, D_j]$ là $D_i(c_{jl}) - D_j(c_{il})$. Chương trình tìm được $0$, nên $[D_i, D_j] = 0$, như chứng minh của @thm:weya-dixmier-jacobian khẳng định trong trường hợp tổng quát.

Phép thử `TestAlpoegeIdentities` của `examples/A18/weyl` thực hiện các kiểm tra của phần 3, và `TestAlpoege` thực hiện các kiểm tra của phần 1 và phần 2.
:::

::: solution exr:weya-cyclic
1. Ánh xạ $\tau$ là $k$-tuyến tính và song ánh, và $\tau(x^a \partial^b) = \tau(\partial)^b \tau(x)^a = (-1)^b \partial^b x^a$. Nó biến cơ sở của @prop:weya-basis thành các phần tử $\pm \partial^b x^a$, nên các phần tử này lập thành một cơ sở.
2. Viết $P = \sum c_{ab}\, \partial^b x^a$. Khi đó $Px = \sum c_{ab}\, \partial^b x^{a+1}$. Vậy $A_1 x$ là bao tuyến tính của các $\partial^b x^a$ với $a \geq 1$, và các lớp $e_b$ của các $\partial^b$ lập thành một cơ sở của $M$. Ngoài ra $\partial e_b = e_{b+1}$, vì $\partial \cdot \partial^b = \partial^{b+1}$. Theo @lem:weya-brackets, $x \partial^b = \partial^b x - b \partial^{b-1}$. Vậy $x e_b = -b\, e_{b-1}$, và $x e_0 = 0$.
3. Cho $N \neq 0$ là một môđun con và $v = \sum_{b \leq m} c_b e_b \in N$ với $c_m \neq 0$. Theo phần 2, $x^m e_b = 0$ với $b < m$, và $x^m e_m = (-1)^m m!\, e_0$. Vậy $x^m v = (-1)^m m!\, c_m e_0$, khác $0$ trong đặc số $0$. Do đó $e_0 \in N$, rồi $e_b = \partial^b e_0 \in N$ với mọi $b$, và $N = M$.
:::

::: solution exr:weya-hasse
1. $[\partial^{(c)}, x](x^m) = \bigl( \binom{m+1}{c} - \binom{m}{c} \bigr) x^{m+1-c} = \binom{m}{c-1} x^{m-(c-1)}$, theo quy tắc Pascal. Bây giờ quy nạp theo $c$; $\partial^{(0)}$ là ánh xạ đồng nhất, nằm trong $D_0$. Cho $V$ là tập các $s \in k[x]$ với $[\partial^{(c)}, s] \in D_{c-1}$. Đây là một không gian con, chứa $1$, và chứa $x$ theo giả thiết quy nạp. Nó đóng với phép nhân, vì $[\varphi, st] = [\varphi, s] t + s [\varphi, t]$ và $S D_{c-1} S \subseteq D_{c-1}$. Vậy $V = k[x]$, và $\partial^{(c)} \in D_c$.
2. $\theta(\partial^c)(x^m) = m(m-1) \cdots (m-c+1)\, x^{m-c} = c! \binom{m}{c} x^{m-c}$.
3. Theo @prop:weya-operators, $\theta(\partial^b) = 0$ với $b \geq p$. Vậy mỗi phần tử của $\theta(A_1)$ có dạng $\psi = \sum_{b < p} g_b(x)\, \theta(\partial^b)$. Giả sử $\psi = \partial^{(p)}$. Với $c < p$, $\partial^{(p)}(x^c) = 0$. Quy nạp theo $c < p$: $0 = \psi(x^c) = c!\, g_c$, nên $g_c = 0$, vì $c!$ khác $0$ trong $k$. Khi đó $\psi = 0$, nhưng $\partial^{(p)}(x^p) = 1$.
:::

::: solution exr:weya-not-fg
1. Trên $\operatorname{End}_k(S)$, đặt $L(\psi) = s\psi$ và $R(\psi) = \psi s$. Khi đó $LR = RL$, và $[\psi, s] = (R - L)(\psi)$. Trong $\mathbb{F}_p[t]$, ta có $(1 + t)^q = 1 + t^q$ nhờ ánh xạ Frobenius, nên $p$ chia hết $\binom{q}{i}$ với $0 < i < q$. Khi đó định lý nhị thức cho $R$ và $-L$ cho $(R - L)^q = R^q - L^q$; với $p = 2$, lưu ý rằng $-1 = 1$. Vậy $(R - L)^q(\psi) = \psi s^q - s^q \psi = [\psi, s^q]$.
2. Với $\varphi \in D_m(S)$, lấy móc $m$ lần với $s$ cho một phần tử của $D_0(S) = S$, và thêm một lần nữa cho $0$. Nếu $q > m$, phần 1 cho $[\varphi, s^q] = 0$. Lấy $s = x$.
3. $[\partial^{(q)}, x^q](1) = \partial^{(q)}(x^q) - x^q \partial^{(q)}(1) = 1$.
4. Giả sử $g_1, \dots, g_N$ sinh ra $D(S)$ như một $k$-đại số. Chúng nằm trong một $D_m(S)$ nào đó. Chọn $r$ với $q = p^r > m$. Các ánh xạ giao hoán với $x^q$ lập thành một đại số con của $\operatorname{End}_k(S)$. Theo phần 2, đại số con này chứa mọi $g_i$, nên nó chứa $D(S)$. Nhưng $\partial^{(q)} \in D_q(S)$ theo @exr:weya-hasse, và phần 3 mâu thuẫn với điều này. Các phần tử sinh như một vành cũng sinh ra như một $k$-đại số, nên trường hợp đó cũng đã được xét. Bài tập này là của chúng tôi.
:::

::: solution exr:weya-lean
Đồng nhất thức thứ nhất là quy tắc tích. Hai ánh xạ tuyến tính bằng nhau khi chúng trùng nhau trên mỗi đa thức $f$, nên đồng nhất thức thứ hai quy về cùng phép tính đó:

```lean
open Polynomial

example {K : Type*} [CommRing K] (f : K[X]) :
    derivative (X * f) - X * derivative f = f := by
  rw [derivative_mul, derivative_X, one_mul, add_sub_cancel_right]

example {K : Type*} [CommRing K] :
    (derivative : K[X] →ₗ[K] K[X]) ∘ₗ LinearMap.mulLeft K (X : K[X])
      - LinearMap.mulLeft K (X : K[X]) ∘ₗ derivative = LinearMap.id := by
  refine LinearMap.ext fun f => ?_
  simp [derivative_mul]
```

Hệ thức chỉ cần quy tắc tích, và quy tắc này đúng trên mọi vành giao hoán. Tính đơn ánh trong @prop:weya-operators cần nhiều hơn: toán tử $\theta(\partial^p)$ bằng $0$ trong đặc số $p$.
:::
