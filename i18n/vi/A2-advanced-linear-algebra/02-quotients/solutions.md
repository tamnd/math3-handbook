---
title: Lời giải
source: content/A2-advanced-linear-algebra/02-quotients/solutions.md
source_hash: "7fea5c37"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:quo-cosets
1. $(5, 5) - (3, 1) = (2, 4) = 2(1, 2)$ thuộc $W$, nên hai lớp kề đầu bằng nhau. $(4, 4) - (3, 1) = (1, 3)$ không phải là một bội của $(1, 2)$, nên hai lớp kề sau không bằng nhau.
2. Chúng là các đường thẳng đứng $\{(a, b, t) : t \in \mathbb{R}\}$, mỗi đường ứng với một điểm $(a, b)$ của mặt phẳng $z = 0$.
3. Không gian con có $2^2 = 4$ vectơ, và các lớp kề chia 16 vectơ của $\mathbb{F}_2^4$ thành $16/4 = 4$ lớp kề, mỗi lớp 4 vectơ.
:::

::: answer chk:quo-quotient-space
1. Đường thẳng có cơ sở bậc thang $(1, 1, 1)$ với phần tử trụ ở cột 1. Dạng chuẩn là $(2, 3, 5) - 2(1, 1, 1) = (0, 1, 3)$, và $\dim \mathbb{R}^3/W = 3 - 1 = 2$.
2. Theo @prop:quo-coset-equal, $v + W = 0 + W$ khi và chỉ khi $v - 0 = v$ thuộc $W$, và $0 + W$ là phần tử không của $V/W$.
:::

::: answer chk:quo-first-isomorphism
1. $\ker T$ là bao tuyến tính của $(1, -1, 1)$. Các lớp kề là các đường thẳng song song với nó. Đẳng cấu biến đường thẳng qua $v$ thành $T(v)$, và $T$ là toàn ánh lên $\mathbb{R}^2$ vì $T(1, 0, 0) = (1, 0)$ và $T(0, 0, 1) = (0, 1)$. Vậy $\mathbb{R}^3/\ker T \cong \mathbb{R}^2$.
2. Khi $W$ là trục $y$, $T$ bằng không trên $W$, nên nó phân tích qua $\mathbb{R}^2/W$. Khi $W$ là trục $x$ thì không, vì $T(1, 0) = 1 \neq 0$.
:::

::: answer chk:quo-more-isomorphisms
1. $U \cap W$ là bao tuyến tính của $e_2$ và $U + W$ là bao tuyến tính của $e_1, e_2, e_3$. Cả hai vế có số chiều $2 - 1 = 3 - 2 = 1$.
2. Theo @thm:quo-correspondence, đó là các không gian con của $\mathbb{R}^3$ chứa $W$: chính mặt phẳng $W$, cho $\{0\}$, và $\mathbb{R}^3$, cho toàn bộ đường thẳng $\mathbb{R}^3/W$.
:::

::: answer chk:quo-codimension
1. Ánh xạ $p \mapsto (p(0), p'(0))$ vào $\mathbb{R}^2$ là tuyến tính và toàn ánh, với $1 \mapsto (1, 0)$ và $x \mapsto (0, 1)$. Hạt nhân của nó là không gian con đã cho, nên đối chiều là 2.
2. $x^4 + x + 1 = (x^2 + 1)(x^2 - 1) + x + 2$. Số dư là $x + 2$, nên lớp kề là $2 \cdot (1 + (x^2 + 1)) + 1 \cdot (x + (x^2 + 1))$.
:::

::: answer chk:quo-exact-sequences
1. Có. Ánh xạ thứ nhất là đơn ánh, ánh xạ thứ hai là toàn ánh, và hạt nhân của $(x, y) \mapsto x - y$ là đường thẳng $x = y$, chính là ảnh của ánh xạ thứ nhất.
2. $s(t) = (t, 0)$ và $s(t) = (0, -t)$. Cả hai đều cho $g(s(t)) = t$.
:::

## Bài tập

::: solution exr:quo-cosets-r3
1. Có: $(1, 2, 3) - (3, 2, 1) = (-2, 0, 2) = -2(1, 0, -1)$.
2. Không: $(1, 0, 1)$ không phải là một bội của $(1, 0, -1)$.
3. Đó là đường thẳng $\{(t, 1, -t)\}$, đi qua $(0, 1, 0)$ và song song với $W$. Nó không phải là một không gian con, vì nó không chứa 0.
:::

::: solution exr:quo-equal-cosets
1. Nếu $u + W = v + W$, thì $u = u + 0$ thuộc $v + W$. Ngược lại, nếu $u = v + w$, thì $u - v = w$ thuộc $W$, và @prop:quo-coset-equal cho $u + W = v + W$.
2. Nếu $x$ thuộc cả hai, phần 1 cho $x + W = u + W$ và $x + W = v + W$.
3. Một không gian con chứa 0. Nếu $0 \in v + W$, thì phần 1 cho $v + W = 0 + W = W$, nên $v \in W$. Ngược lại, $v + W = W$ khi $v \in W$.
:::

::: solution exr:quo-basis-r3
1. Trừ hàng thứ hai khỏi hàng thứ nhất cho $(1, 0, -1)$ và $(0, 1, 1)$, với các phần tử trụ ở cột 1 và cột 2.
2. $(1, 2, 3) - 1 \cdot (1, 0, -1) = (0, 2, 4)$, rồi $(0, 2, 4) - 2 \cdot (0, 1, 1) = (0, 0, 2)$.
3. Cột 3 không phải là cột trụ, nên $e_3 + W$ là một cơ sở. Tọa độ của $(1, 2, 3) + W$ là phần tử thứ ba của dạng chuẩn của nó, bằng 2. Kiểm tra: $(1, 2, 3) - (0, 0, 2) = (1, 1, 0) + (0, 1, 1)$ thuộc $W$.
:::

::: solution exr:quo-affine
1. $W$ là mặt phẳng $x + 2y + z = 0$, và $v = (4, 0, 0)$ là một nghiệm. Theo @thm:solution-structure, các nghiệm là $v + W$.
2. Nếu $Ax_0 = b$, thì $Ax = b$ khi và chỉ khi $A(x - x_0) = 0$, nên tập nghiệm là $x_0 + \ker A$. Nếu $b$ và $b'$ cho cùng một lớp kề, thì một $x$ trong lớp kề đó có $b = Ax = b'$.
:::

::: solution exr:quo-polynomials-mod-p
1. Modulo $x^3 - 2$, lớp kề của $x^3$ là lớp kề của 2, và lớp kề của $x^4$ là lớp kề của $2x$. Vậy lớp kề đã cho là lớp kề của $3 + 2x$, với tọa độ $(3, 2, 0)$.
2. $x^2 \equiv -2x - 3$, nên $x^3 \equiv -2x^2 - 3x \equiv -2(-2x - 3) - 3x = x + 6 = x + 1$. Kiểm tra: $(x^2 + 2x + 3)(x - 2) = x^3 - x - 6 = x^3 - x - 1$ trên $\mathbb{F}_5$.
3. Theo @prop:quo-polys-mod-p, nó có một cơ sở gồm 2 lớp kề, nên nó có $5^2 = 25$ phần tử.
:::

::: solution exr:quo-induced-maps
1. Ánh xạ $q \circ T \colon V \to V/W$ là tuyến tính, và nó bằng không trên $W$, vì $T(w) \in W$. Theo @thm:quo-universal, nó phân tích thành $\bar{T} \circ q$, đó chính là công thức đã cho.
2. $T(t, 0, 0) = (t, 0, 0)$, nên $T(W) \subseteq W$. Tiếp theo, $T(e_2) = (1, 1, 0) = e_2 + e_1$, nên $\bar{T}(e_2 + W) = e_2 + W$, và $\bar{T}(e_3 + W) = 2e_3 + W$. Ma trận là $\begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}$.
3. Ở đây $e_1 + W = 0 + W$, nhưng $T(e_1) + W = e_2 + W$ và $T(0) + W = W$ khác nhau, nên công thức không cho một ánh xạ nào.
:::

::: solution exr:quo-hamming
1. Các cột 1, 2 và 4 của $H$ là $e_1$, $e_2$, $e_3$ (các chữ số nhị phân tính từ hàng thấp), nên $H$ có hạng 3. Khi đó $\dim C = 7 - 3 = 4$, và $C$ có $2^4 = 16$ từ mã.
2. $H \colon \mathbb{F}_2^7 \to \mathbb{F}_2^3$ là toàn ánh với hạt nhân $C$, nên $\bar{H}$ là một đẳng cấu $\mathbb{F}_2^7 / C \cong \mathbb{F}_2^3$. Giá trị $Hx$ gọi tên lớp kề $x + C$, và hai vectơ nằm trong cùng một lớp kề khi và chỉ khi $Hx = Hy$.
3. Vectơ 0 có hội chứng 0, và $e_j$ có hội chứng là cột $j$, tức các chữ số nhị phân của $j$. 8 hội chứng này khác nhau đôi một, và có 8 lớp kề, nên mỗi lớp kề chứa đúng một trong 8 vectơ đó.
4. Nếu $c$ được gửi đi và nhận được $c + e_j$, thì hội chứng là $H(c + e_j) = He_j$, các chữ số nhị phân của $j$. Vậy hội chứng là vị trí của lỗi, và cộng thêm $e_j$ sẽ sửa lỗi đó.
:::

::: solution exr:quo-second-iso-example
1. $U \cap W$ là bao tuyến tính của $e_3$, và $U + W = \mathbb{R}^4$.
2. $e_1 + U \cap W$ và $e_2 + U \cap W$ tạo thành một cơ sở của $U/(U \cap W)$, và $e_1 + W$, $e_2 + W$ tạo thành một cơ sở của $\mathbb{R}^4/W$. Đẳng cấu biến $e_i + U \cap W$ thành $e_i + W$ với $i = 1, 2$.
:::

::: solution exr:quo-universal-unique
Áp dụng tính chất của $Q$ cho $T = q$, ánh xạ này bằng không trên $W$: có một $\psi \colon Q \to V/W$ duy nhất với $\psi \circ p = q$. Theo @thm:quo-universal áp dụng cho $p$, có một $\varphi \colon V/W \to Q$ duy nhất với $\varphi \circ q = p$. Khi đó $\psi \circ \varphi \circ q = q$, và cũng có $\mathrm{id} \circ q = q$, nên tính duy nhất trong @thm:quo-universal cho $\psi \circ \varphi = \mathrm{id}$. Tương tự, $\varphi \circ \psi \circ p = p = \mathrm{id} \circ p$, và tính chất của $Q$ cho $\varphi \circ \psi = \mathrm{id}$. Vậy $\varphi$ là một đẳng cấu. Nó là duy nhất, vì $\varphi \circ q = p$ xác định nó trên mọi lớp kề.
:::

::: solution exr:quo-alternating-proof
Đặt $K_i = \ker f_i$, với $f_n$ là ánh xạ không trên $V_n$, nên $K_n = V_n$, và $K_1 = 0$. Tính khớp cho $\operatorname{im} f_i = K_{i+1}$. Định lý hạng và số khuyết cho $\dim V_i = \dim K_i + \dim K_{i+1}$ với $i < n$, và $\dim V_n = \dim K_n$. Trong tổng đan dấu, mỗi $\dim K_j$ với $2 \leq j \leq n$ xuất hiện hai lần, từ $V_{j-1}$ và từ $V_j$, với dấu ngược nhau. Vậy tổng bằng $\pm \dim K_1 = 0$.
:::

::: solution exr:quo-continuous-mod-zero
1. Ánh xạ $f \mapsto (f(0), f(1))$ là tuyến tính với hạt nhân $W_1$. Nó là toàn ánh, vì $f(x) = a + (b - a)x$ đi tới $(a, b)$. Vậy $\operatorname{codim} W_1 = 2$.
2. Phép thu hẹp $R$ lên $[0, \tfrac12]$ là tuyến tính với hạt nhân $W_2$. Nó là toàn ánh: mở rộng một hàm liên tục $g$ trên $[0, \tfrac12]$ bằng hằng số $g(\tfrac12)$. Theo @thm:quo-first-isomorphism, $V/W_2 \cong C[0, \tfrac12]$. Không gian đó chứa các hàm độc lập $1, x, x^2, \dots$, nên nó vô hạn chiều.
:::

::: solution exr:quo-sequences-mod-finite
Giả sử $\sum_{k=1}^m c_k a_{\ell_k}$ thuộc $W$ với các số nguyên tố phân biệt $\ell_1, \dots, \ell_m$, và $c_1 \neq 0$. Số hạng tại $n = \ell_1^j$ bằng $c_1$ với mọi $j \geq 1$, vì $\ell_1^j$ là một bội của $\ell_1$ và không là bội của $\ell_k$ nào khác. Vậy dãy có vô hạn số hạng khác không, mâu thuẫn. Do đó mọi $c_k = 0$. Có vô hạn số nguyên tố, nên $V/W$ vô hạn chiều.
:::

::: solution exr:quo-correspondence-count
Theo @thm:quo-correspondence, $W \mapsto W/U$ là một song ánh từ các không gian con $W \supseteq U$ lên các không gian con của $\mathbb{F}_q^n / U$. Theo @thm:quo-dimension, $\dim W/U = m - k$, và $\mathbb{F}_q^n/U \cong \mathbb{F}_q^{n-k}$. Với $q = 2$, $n = 4$, $k = 1$, $m = 2$ ta đếm các đường thẳng của $\mathbb{F}_2^3$: có $(2^3 - 1)/(2 - 1) = 7$ mặt phẳng của $\mathbb{F}_2^4$ chứa một đường thẳng cho trước.
:::

::: solution exr:quo-cardinal-dimension
1. Mở rộng một cơ sở $(w_j)_{j \in J}$ của $W$ thành một cơ sở của $V$ bằng các vectơ mới $(v_k)_{k \in K}$ (@thm:fld-basis-exists). Theo @thm:quo-dimension, các $v_k + W$ là một cơ sở của $V/W$, nên $\dim V = |J| + |K| = \dim W + \dim V/W$.
2. Nếu $\dim V/W$ hữu hạn và $\dim V$ vô hạn, thì $\dim W$ vô hạn. Với một bản số vô hạn $\kappa$ và một số hữu hạn $n$, $\kappa + n = \kappa$, nên $\dim V = \dim W + n = \dim W$.
3. Không gian $W$ các đa thức chẵn, sinh bởi $1, x^2, x^4, \dots$. Các lũy thừa lẻ cho một cơ sở $x + W, x^3 + W, \dots$ của $V/W$, và cả hai số chiều đều đếm được.
:::

::: solution exr:quo-modules
Định nghĩa của lớp kề, của không gian thương và của $q$ chỉ dùng tổng và bội, nên chúng được mang sang. Các chứng minh của @thm:quo-universal, @thm:quo-first-isomorphism và của các định lý đẳng cấu thứ hai và thứ ba chỉ dùng hạt nhân, ảnh và tính đóng của một môđun con. Không chứng minh nào dùng nghịch đảo của một vô hướng, nên chúng đúng cho môđun. @thm:quo-dimension không đúng. Môđun con $2\mathbb{Z}$ có cơ sở $\{2\}$, cơ sở này không là một phần của bất kỳ cơ sở nào của $\mathbb{Z}$, vì mọi cơ sở của $\mathbb{Z}$ là $\{1\}$ hoặc $\{-1\}$. Hơn nữa $\mathbb{Z}/2\mathbb{Z}$ có hai phần tử nhưng không có cơ sở nào cả, vì $2x = 0$ với mọi phần tử $x$ của nó. @prop:quo-split không đúng cho $0 \to 2\mathbb{Z} \to \mathbb{Z} \to \mathbb{Z}/2\mathbb{Z} \to 0$. Một lát cắt $s$ sẽ biến lớp của 1 thành một số nguyên $n$ với $2n = s(0) = 0$, nên $n = 0$. Khi đó $g(s(1)) = 0 \neq 1$.
:::

::: solution exr:quo-normal-form-compute
Dạng bậc thang có các hàng $(1, 0, 1, 2)$ và $(0, 1, 1, 1)$, với các phần tử trụ ở cột 1 và cột 2. Một dạng chuẩn là $(0, 0, a, b)$, và cả 25 vectơ như vậy đều xuất hiện. Vậy có 25 lớp kề, mỗi lớp 25 vectơ, và $25 = 5^{4 - 2}$, đúng như @thm:quo-dimension nói.
:::

::: solution exr:quo-lean-first-iso
```lean
import Mathlib

variable {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W]

example (f : V →ₗ[K] W) :
    Nonempty ((V ⧸ LinearMap.ker f) ≃ₗ[K] LinearMap.range f) :=
  ⟨f.quotKerEquivRange⟩

example (f : V →ₗ[K] W) (v : V) :
    f.quotKerEquivRange (Submodule.Quotient.mk v) = ⟨f v, LinearMap.mem_range_self f v⟩ :=
  rfl

example [FiniteDimensional K V] (U : Submodule K V) :
    Module.finrank K (V ⧸ U) + Module.finrank K U = Module.finrank K V :=
  Submodule.finrank_quotient_add_finrank U
```

Ví dụ thứ nhất cho chính đẳng cấu đó. Ví dụ thứ hai đúng theo `rfl`: Mathlib định nghĩa `quotKerEquivRange` bằng công thức của @thm:quo-first-isomorphism. Ví dụ thứ ba là @eq:quo-dimension, với các số hạng theo một thứ tự khác.
:::
