---
title: Lời giải
source: content/A2-advanced-linear-algebra/03-duality/solutions.md
source_hash: "13b501eb"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dual-functionals
1. $x_1 - 2x_3$ và $0$ là phiếm hàm. $x_1 x_2$ thì không, vì nhân đôi vectơ làm giá trị của nó nhân lên 4. $x_2 + 1$ thì không, vì giá trị của nó tại vectơ không bằng 1.
2. $\varphi(x, y) = 3x - y$, nên $\varphi(2, 5) = 6 - 5 = 1$. Hạt nhân là đường thẳng $3x - y = 0$, sinh bởi $(1, 3)$.
3. Với $p = a + bx + cx^2$, giá trị là $(a + b + c) + b = a + 2b + c$, nên hàng là $(1, 2, 1)$.
:::

::: answer chk:dual-basis
1. Ma trận có các cột $b_1, b_2$ là $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, với nghịch đảo $\begin{pmatrix} 1 & -1 \\ 0 & 1 \end{pmatrix}$. Các hàng của nó cho $\varphi_1 = x - y$ và $\varphi_2 = y$.
2. $\varphi_1(v) = 2$ và $\varphi_2(v) = 3$. Đúng là $2(1, 0) + 3(1, 1) = (5, 3)$.
3. Theo @eq:dual-expansions, $\varphi = 2\varphi_1 + 0 \varphi_2 - \varphi_3 = 2\varphi_1 - \varphi_3$.
:::

::: answer chk:dual-double-dual
1. $\operatorname{ev}_v(\varphi) = \varphi(1, 2) = 3 - 2 = 1$.
2. Chứng minh dùng $\dim V^{**} = \dim V$, điều có được từ @thm:dual-basis. Với $F[x]$, các phiếm hàm tọa độ không sinh ra $V^{*}$: phiếm hàm $p \mapsto p(1)$, tổng của mọi hệ số, không phải là một tổ hợp hữu hạn của chúng. Vậy phép đếm số chiều không còn đúng, và theo @prop:dual-double-dual-infinite thì kết luận cũng sai.
3. Đúng: $(\operatorname{ev}_v + \operatorname{ev}_w)(\varphi) = \varphi(v) + \varphi(w) = \varphi(v + w)$. Nó nói rằng $E$ bảo toàn phép cộng, một nửa của tính tuyến tính của $E$.
:::

::: answer chk:dual-annihilators
1. $W$ có số chiều 2, nên $W^0$ có số chiều 1. Phiếm hàm $x - 2y + z$ bằng không trên $W$, nên nó là một cơ sở của $W^0$.
2. Hai vectơ độc lập, nên $\dim W = 2$ và $\dim W^0 = 4 - 2 = 2$. Một cơ sở là $x_1 - x_3$, $x_2 - x_4$.
3. $\{0\}^0 = V^{*}$, vì mọi phiếm hàm bằng không tại 0, và $V^0 = \{0\}$. Công thức đọc là $0 + n = n$ và $n + 0 = n$.
:::

::: answer chk:dual-map
1. $T'(\psi)(x, y) = (2x - y) + (x + 3y) = 3x + 2y$.
2. Ánh xạ $x \mapsto Ax$ đi từ $F^5$ vào $F^3$, nên ánh xạ đối ngẫu đi từ $(F^3)^{*}$ vào $(F^5)^{*}$. Theo @thm:dual-map-matrix, ma trận của nó là ma trận cỡ $5 \times 3$ là $A^{\mathsf T}$.
3. $T'(\psi) = \psi \circ 0 = 0$ với mỗi $\psi$, nên $T' = 0$.
:::

::: answer chk:dual-rank
1. Theo định lý hạng và số khuyết, hạng là $6 - 3 = 3$, nên không gian hàng có số chiều 3. Ma trận $A^{\mathsf T}$ có cỡ $6 \times 4$ với hạng 3, nên không gian null của nó có số chiều $4 - 3 = 1$.
2. Không gian null của ma trận được sinh bởi $(1, -1, 1)$. Theo @thm:dual-map-rank, các tổ hợp của các hàng là các phiếm hàm bằng không tại đó. Vì $x - y$ nhận giá trị $1 + 1 = 2$ tại $(1, -1, 1)$, nó không phải là tổ hợp của các hàng.
3. Theo @eq:dual-kernel, $\ker T' = (\operatorname{im} T)^0 = W^0 = \{0\}$.
:::

::: answer chk:dual-interpolation
1. $l_0 = 1 - x$ và $l_1 = x$. Vì $p(0) = 3$ và $p(1) = 8$, ta có $p = 3 l_0 + 8 l_1$.
2. Theo @eq:dual-lagrange-expansions, các hệ số là $l_0(2) = -1$ và $l_1(2) = 2$, nên $p(2) = -p(0) + 2p(1)$. Với $p = 3 + 5x$, cả hai vế đều bằng 13.
3. $w_0 = \int_0^1 (1 - x) \, dx = \frac12$ và $w_1 = \int_0^1 x \, dx = \frac12$. Đây là [[trapezoidal-rule>|công thức hình thang]] trên một khoảng.
:::

## Bài tập

::: solution exr:dual-basis-r2
Ma trận $B$ có các cột $b_1, b_2$ có định thức $4 - 6 = -2$, và
$$ B^{-1} = \begin{pmatrix} -2 & \frac32 \\ 1 & -\frac12 \end{pmatrix} . $$
Vậy $\varphi_1 = -2x + \frac32 y$ và $\varphi_2 = x - \frac12 y$. Các giá trị là $\varphi_1(b_1) = -2 + 3 = 1$, $\varphi_1(b_2) = -6 + 6 = 0$, $\varphi_2(b_1) = 1 - 1 = 0$ và $\varphi_2(b_2) = 3 - 2 = 1$. Tọa độ của $(5, 6)$ là $\varphi_1(5, 6) = -1$ và $\varphi_2(5, 6) = 2$, và đúng là $-(1, 2) + 2(3, 4) = (5, 6)$.
:::

::: solution exr:dual-basis-r3
Cơ sở đối ngẫu là $\varphi_1 = x - y$, $\varphi_2 = y - z$, $\varphi_3 = z$. Chẳng hạn $\varphi_2$ nhận các giá trị 0, 1, 0 trên ba vectơ. Phiếm hàm $x + y + z$ nhận các giá trị 1, 2, 3 trên cơ sở, nên theo @eq:dual-expansions nó bằng $\varphi_1 + 2\varphi_2 + 3\varphi_3$. Khai triển ra, đó là $x - y + 2y - 2z + 3z = x + y + z$.
:::

::: solution exr:dual-annihilator-compute
1. Phiếm hàm $ax + by + cz$ bằng không tại $(1, 2, 3)$ đúng khi $a + 2b + 3c = 0$. Một cơ sở của tập nghiệm là $(-2, 1, 0)$, $(-3, 0, 1)$, nên $L^0$ có cơ sở $-2x + y$, $-3x + z$.
2. Phiếm hàm $x + y + z$ bằng không trên mặt phẳng, và linh hóa tử của một mặt phẳng có số chiều $3 - 2 = 1$. Vậy $x + y + z$ là một cơ sở.
3. Trong cả hai trường hợp, $1 + 2 = 3$ và $2 + 1 = 3$.
:::

::: solution exr:dual-functionals-polys
Viết $p = a + bx + cx^2$.

1. Là phiếm hàm: $p(2) = a + 2b + 4c$, với hàng $(1, 2, 4)$.
2. Không là phiếm hàm: $p = 1$ cho 1, trong khi $2p$ cho 4.
3. Là phiếm hàm: $p'(1) = b + 2c$, với hàng $(0, 1, 2)$.
4. Là phiếm hàm: $\int_0^1 (ax + bx^2 + cx^3) \, dx = \frac{a}{2} + \frac{b}{3} + \frac{c}{4}$, với hàng $(\frac12, \frac13, \frac14)$.
5. Không là phiếm hàm: $\deg x = 1$ và $\deg 2x = 1$, không phải 2.
:::

::: solution exr:dual-derivative
1. $D'(\operatorname{ev}_1)(p) = p'(1) = a_1 + 2a_2 + 3a_3$ với $p = a_0 + a_1 x + a_2 x^2 + a_3 x^3$. Vậy $D'(\operatorname{ev}_1) = \varphi_1 + 2\varphi_2 + 3\varphi_3$.
2. $D'(\varphi_k)(x^j) = \varphi_k(j x^{j - 1})$, bằng $j$ khi $j = k + 1$ và bằng 0 trong các trường hợp khác. Vậy $D'(\varphi_k) = (k + 1) \varphi_{k + 1}$ với $k \le 2$, và $D'(\varphi_3) = 0$. Ma trận của $D'$ có các phần tử 1, 2, 3 ở dưới đường chéo. Ma trận của $D$ có chúng ở trên đường chéo, nên hai ma trận là chuyển vị của nhau.
3. Các ảnh $\varphi_1, 2\varphi_2, 3\varphi_3$ độc lập, nên hạng của $D'$ là 3 và $\ker D'$ được sinh bởi $\varphi_3$. Ở phía bên kia, $\operatorname{im} D = \mathcal{P}_2$, và $\mathcal{P}_2^0$ được sinh bởi $\varphi_3$, đúng như @eq:dual-kernel nói.
:::

::: solution exr:dual-lagrange-nodes
1. Theo @eq:dual-lagrange, $l_{-1} = \frac{x(x - 1)}{2}$, $l_0 = 1 - x^2$ và $l_1 = \frac{x(x + 1)}{2}$.
2. $p = 2 l_{-1} + l_0 + 4 l_1 = (x^2 - x) + (1 - x^2) + (2x^2 + 2x) = 2x^2 + x + 1$. Nó nhận các giá trị 2, 1, 4 tại $-1, 0, 1$.
3. Các hệ số là các giá trị của phiếm hàm trên các $l_i$. Vì $l_{-1}'(0) = -\frac12$, $l_0'(0) = 0$ và $l_1'(0) = \frac12$, ta được $p'(0) = \frac{p(1) - p(-1)}{2}$. Đây là thương sai phân trung tâm, và nó chính xác trên $\mathcal{P}_2$.
:::

::: solution exr:dual-onto-injective
Theo @thm:dual-map-rank, $\operatorname{im} T' = (\ker T)^0$. Theo @eq:dual-annihilator-dimension, $\dim (\ker T)^0 = \dim V - \dim \ker T$. Vậy $T'$ là toàn ánh lên $V^{*}$, có số chiều $\dim V$, đúng khi $\dim \ker T = 0$, tức là khi $T$ là đơn ánh.
:::

::: solution exr:dual-rules
1. Với $\psi$ trong $W^{*}$ và $v$ trong $V$, $(S + T)'(\psi)(v) = \psi(Sv + Tv) = \psi(Sv) + \psi(Tv)$, bằng $(S'\psi + T'\psi)(v)$. Tương tự, $\psi(cTv) = c \psi(Tv)$ cho $(cT)' = cT'$.
2. Phần 1 nói rằng $T \mapsto T'$ bảo toàn phép cộng và phép nhân với vô hướng.
3. Cho $T' = 0$. Khi đó $\psi(Tv) = 0$ với mọi $\psi$ và $v$. Theo @prop:dual-evaluation-injective, áp dụng cho $W$, mỗi $Tv$ bằng 0, nên $T = 0$. Trong trường hợp hữu hạn chiều, cả hai không gian có số chiều $\dim V \cdot \dim W$, nên ánh xạ là một đẳng cấu. Trong các cơ sở, nó là $A \mapsto A^{\mathsf T}$, theo @thm:dual-map-matrix.
:::

::: solution exr:dual-quadrature-compute
Chương trình cho các trọng số $\frac38, \frac98, \frac98, \frac38$. Chẳng hạn $l_0 = -\frac16 (x - 1)(x - 2)(x - 3)$ có tích phân $-\frac16 \cdot (-\frac94) = \frac38$. Đây là công thức ba phần tám của Simpson. Trên $x^3$ công thức cho $\frac{9 + 72 + 81}{8} = \frac{81}{4}$, bằng $\int_0^3 x^3 \, dx$. Trên $x^4$ nó cho $\frac{9 + 144 + 243}{8} = \frac{99}{2}$, trong khi tích phân là $\frac{243}{5}$. Sai số là $\frac{9}{10}$.
:::

::: solution exr:dual-lean
```lean
import Mathlib

open Module

variable {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W]

example {ι : Type*} [DecidableEq ι] [Finite ι] (b : Basis ι K V) (i j : ι) :
    b.dualBasis i (b j) = if j = i then 1 else 0 :=
  b.dualBasis_apply_self i j

example (f : V →ₗ[K] W) (ψ : Dual K W) (v : V) :
    f.dualMap ψ v = ψ (f v) :=
  rfl

example [FiniteDimensional K V] (U : Subspace K V) :
    finrank K U + finrank K U.dualAnnihilator = finrank K V :=
  U.finrank_add_finrank_dualAnnihilator_eq
```
Mệnh đề thứ nhất là @eq:dual-delta. Mệnh đề thứ hai là định nghĩa của ánh xạ đối ngẫu, nên `rfl` chứng minh được nó. Mệnh đề thứ ba là @eq:dual-annihilator-dimension.
:::

::: solution exr:dual-annihilator-basis-proof
Với $j > k$, phiếm hàm $\varphi_j$ bằng không trên $b_1, \dots, b_k$, nên nó bằng không trên bao tuyến tính $W$ của chúng, và nó nằm trong $W^0$. Các $\varphi_j$ độc lập, vì chúng là một phần của một cơ sở của $V^{*}$. Chúng sinh ra $W^0$: nếu $\psi$ nằm trong $W^0$ thì theo @eq:dual-expansions $\psi = \sum_i \psi(b_i) \varphi_i$, và $\psi(b_i) = 0$ với $i \le k$. Vậy $\dim W^0 = n - k$.
:::

::: solution exr:dual-trace-form
Với một ma trận $A$, đặt $\tau_A(X) = \operatorname{tr}(AX)$. Mỗi $\tau_A$ là một phiếm hàm, và $A \mapsto \tau_A$ là tuyến tính. Phần tử $(r, s)$ của $A E_{ji}$ là $a_{rj}$ khi $s = i$ và bằng 0 trong các trường hợp khác, nên $\tau_A(E_{ji}) = a_{ij}$. Do đó $\tau_A = 0$ chỉ khi $A = 0$. Cả $F^{n \times n}$ và đối ngẫu của nó đều có số chiều $n^2$, nên $A \mapsto \tau_A$ là một đẳng cấu.

Bây giờ cho $f$ thỏa mãn $f(XY) = f(YX)$, và viết $f = \tau_A$. Khi đó $\operatorname{tr}(AXY) = \operatorname{tr}(AYX) = \operatorname{tr}(XAY)$, nên $\tau_{AX - XA}(Y) = 0$ với mọi $Y$. Do đó $AX = XA$ với mọi $X$. Với $X = E_{ij}$ và $i \neq j$, phần tử $(i, j)$ cho $a_{ii} = a_{jj}$, và phần tử $(k, j)$ với $k \neq i$ cho $a_{ki} = 0$. Vậy $A = cI$ và $f = c \operatorname{tr}$.
:::

::: solution exr:dual-gauss-two-point
1. Tính chính xác trên 1 cho $w_0 + w_1 = 2$. Tính chính xác trên $x$ cho $s(w_1 - w_0) = 0$, nên $w_0 = w_1 = 1$.
2. Cả hai vế đều tuyến tính, nên công thức chính xác trên $\mathcal{P}_3$ đúng khi nó chính xác trên $1, x, x^2, x^3$. Trên $x^3$ cả hai vế đều bằng 0, vì hàm là hàm lẻ và các nút đối xứng. Trên $x^2$ công thức cho $2s^2$ và tích phân là $\frac23$. Vậy $s^2 = \frac13$.
3. Đa thức $q = (x - t_0)^2 (x - t_1)^2$ có bậc 4 và bằng không tại cả hai nút, nên công thức cho 0. Nhưng $q \ge 0$, và $q$ dương ở ngoài các nút, nên $\int_{-1}^{1} q > 0$.
:::

::: solution exr:dual-intersection-annihilator
Một phiếm hàm bằng không trên $W_1$ thì bằng không trên $W_1 \cap W_2$, nên $W_1^0 \subseteq (W_1 \cap W_2)^0$. Điều tương tự đúng với $W_2$, và một không gian con chứa tổng của hai không gian con của nó. Vậy $W_1^0 + W_2^0 \subseteq (W_1 \cap W_2)^0$. Đặt $n = \dim V$ và $d_i = \dim W_i$. Theo công thức thứ nhất và @eq:dual-annihilator-dimension,
$$ \dim(W_1^0 + W_2^0) = (n - d_1) + (n - d_2) - \big(n - \dim(W_1 + W_2)\big) = n - \dim(W_1 \cap W_2) , $$
trong đó bước cuối dùng $\dim(W_1 + W_2) = d_1 + d_2 - \dim(W_1 \cap W_2)$. Số này bằng $\dim (W_1 \cap W_2)^0$, nên bao hàm là một đẳng thức.
:::

::: solution exr:dual-span-criterion
Nếu $\varphi = \sum_i c_i \varphi_i$ thì $\varphi$ bằng không ở nơi mọi $\varphi_i$ bằng không. Ngược lại, hạt nhân của $\Phi$ là $\ker \varphi_1 \cap \dots \cap \ker \varphi_m$, nên $\ker \Phi \subseteq \ker \varphi$. Định nghĩa $\lambda$ trên $\operatorname{im} \Phi$ bởi $\lambda(\Phi(v)) = \varphi(v)$. Định nghĩa này xác định tốt: nếu $\Phi(v) = \Phi(w)$ thì $v - w$ nằm trong $\ker \Phi$, nên $\varphi(v) = \varphi(w)$. Nó tuyến tính. Mở rộng một cơ sở của $\operatorname{im} \Phi$ thành một cơ sở của $F^m$, và cho $\lambda$ bằng 0 trên các vectơ mới. Khi đó $\lambda$ là một phiếm hàm trên $F^m$, nên $\lambda(y) = \sum_i c_i y_i$. Do đó $\varphi(v) = \lambda(\Phi(v)) = \sum_i c_i \varphi_i(v)$.
:::

::: solution exr:dual-erdos-kaplansky
1. Phép thu hẹp $\psi \mapsto \psi|_B$ là tuyến tính. Nó là đơn ánh, vì một ánh xạ tuyến tính được xác định bởi các giá trị của nó trên một cơ sở. Nó là toàn ánh theo @thm:fld-free-on-basis, vì mọi hàm trên $B$ mở rộng được thành một ánh xạ tuyến tính.
2. Mỗi vectơ là một tổ hợp của một tập con hữu hạn $S$ của một cơ sở $B$. Có $|B|$ tập con hữu hạn, vì $B$ vô hạn, và mỗi tập cho nhiều nhất $\max(|F|, \aleph_0)$ vectơ. Vậy $|V| \le |B| \cdot \max(|F|, \aleph_0) = \max(|F|, |B|)$. Ngược lại, $V$ chứa $B$, và nó chứa các bội $cb$ của một vectơ cơ sở, nên $|V| \ge \max(|F|, |B|)$.
3. Cho $a_1, \dots, a_k$ phân biệt, và cho $\sum_j c_j u_{a_j} = 0$. $k$ tọa độ đầu tiên cho một hệ tuyến tính có ma trận là ma trận Vandermonde của các $a_j$. Ma trận này khả nghịch, nên mọi $c_j = 0$. Do đó $\dim F^B \ge |F|$. Các dãy đơn vị cũng độc lập, nên $F^B$ vô hạn chiều. Theo phần 2, $|F^B| = \max(|F|, \dim F^B) = \dim F^B$. Nhưng $|F^B| = |F|^{\aleph_0}$, nên $\dim V^{*} = \dim F^B = |F|^{\aleph_0} \ge 2^{\aleph_0} > \aleph_0 = \dim V$.
:::

::: solution exr:dual-trace-form-field
1. Phép nhân với $c = a + b\sqrt 2$ gửi $1$ tới $a + b\sqrt 2$ và $\sqrt 2$ tới $2b + a\sqrt 2$. Ma trận của nó là $\begin{pmatrix} a & 2b \\ b & a \end{pmatrix}$, với vết $2a$.
2. Với $c = u + v\sqrt 2$ và $x = a + b\sqrt 2$, tích $cx$ có phần hữu tỉ $ua + 2vb$, nên $\operatorname{Tr}(cx) = 2ua + 4vb$. Ánh xạ $c \mapsto \operatorname{Tr}(c \, \cdot)$ từ $K$ vào đối ngẫu của nó là tuyến tính. Nó là đơn ánh: nếu $\operatorname{Tr}(cx) = 0$ với mọi $x$ thì $x = 1$ cho $u = 0$ và $x = \sqrt 2$ cho $v = 0$. Cả hai không gian có số chiều 2, nên nó là một đẳng cấu. Với phiếm hàm $a + b\sqrt 2 \mapsto b$, ta cần $2u = 0$ và $4v = 1$, nên $c = \frac{\sqrt 2}{4}$.
3. Phép nhân với $s$ có ma trận $\begin{pmatrix} 0 & t \\ 1 & 0 \end{pmatrix}$ trong cơ sở $1, s$, với vết 0. Phép nhân với $a$ trong $F$ có vết $2a = 0$, vì $2 = 0$ trong $F$. Vậy $\operatorname{Tr}$ bằng không trên $K$, và $x \mapsto \operatorname{Tr}(cx)$ bằng không với mọi $c$. Các phiếm hàm khác không của $K$ không có dạng này. Các trường mà ở đó điều này xảy ra được gọi là các mở rộng không tách được.
:::
