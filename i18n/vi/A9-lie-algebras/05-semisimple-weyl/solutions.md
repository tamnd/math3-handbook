---
title: "Lời giải"
source: content/A9-lie-algebras/05-semisimple-weyl/solutions.md
source_hash: "b397cd1a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ssla-opening
1. $s = \operatorname{diag}(2, -1, -1)$ và $n = 5E_{23}$. Chúng giao hoán, vì $s$ là số $-1$ trên không gian sinh bởi $e_2$ và $e_3$.
2. $\det(e - f) = 1 \neq 0$, nên nó chéo hóa được, với các trị riêng $\pm i$. Nó không lũy linh.
3. $x = I + E_{12}$, với các phần $I$ và $E_{12}$.
:::

::: answer chk:ssla-jordan
1. $\det(h + e) = -1 \neq 0$, nên $h + e$ chéo hóa được. Các phần là $x_s = h + e$ và $x_n = 0$.
2. $x_s = y_s + z_s$, với các phần lấy trong $L_1$ và $L_2$. Ánh xạ $\operatorname{ad}(y_s + z_s)$ chéo hóa được trên mỗi iđêan trong hai iđêan, $\operatorname{ad}(y_n + z_n)$ lũy linh trên mỗi iđêan, và mọi móc giữa $L_1$ và $L_2$ bằng $0$. Tính duy nhất cho khẳng định.
3. $(ax)_s = ax_s$, vì $ax_s$ và $ax_n$ có ba tính chất đối với $ax$.
:::

::: answer chk:ssla-trace-forms
1. Ba phần tử trực giao với nhau, và vết của các bình phương của chúng là $2$, $-2$ và $2$. Vậy cơ sở đối ngẫu là $\tfrac12(e + f)$, $-\tfrac12(e - f)$, $\tfrac12h$.
2. Có, vì $x$ tác động bằng $0$ lên $V \oplus V$ chỉ khi nó tác động bằng $0$ lên $V$. Vết cộng lại trên hai hạng tử, nên $\beta_{V \oplus V} = 2\beta_V$.
3. $-\tfrac12e_1$, $-\tfrac12e_2$, $-\tfrac12e_3$.
:::

::: answer chk:ssla-casimir
1. $\tfrac18m(m + 2) = 3$ cho $m(m + 2) = 24$, nên $m = 4$.
2. Mọi $x_i$ tác động bằng $0$, nên $c_\beta = 0$.
3. $efv_m = 0$, $\tfrac12h^2v_m = \tfrac12m^2v_m$ và $fev_m = fv_{m-1} = mv_m$. Tổng là $\tfrac12m(m + 2)v_m$, cùng giá trị như trên $v_0$.
:::

::: answer chk:ssla-weyl
1. $L' = L/K$ nửa đơn vì $L$ nửa đơn. Vậy dạng vết của môđun trung thành $V$ không suy biến, và phần tử Casimir tồn tại. Ngoài ra $L = [L, L]$ cho $LV \subseteq W$ và chỉ ra rằng $X$ tầm thường.
2. $V = V(1) \oplus U$ với $\dim U = 2$. Vậy $V$ là $V(1) \oplus V(1)$ hoặc $V(1) \oplus V(0) \oplus V(0)$.
3. Có. Nếu $V = W \oplus U$, ánh xạ thương cho một đẳng cấu từ $U$ đến $V/W$.
:::

::: answer chk:ssla-consequences
1. Có. Thứ nhất, $x \otimes 1$ và $1 \otimes x$ lũy linh và giao hoán, nên tổng của chúng lũy linh. Thứ hai, $x = x_n$ trong $\mathfrak{sl}_n$, và @thm:ssla-preserve-jordan nói rằng $x$ tác động bằng một toán tử lũy linh lên mọi môđun.
2. $\dim V_3 = 1$ và $\dim V_1 = 3$, nên $n_3 = 1$ và $n_1 = 2$. Vậy $V \cong V(3) \oplus V(1) \oplus V(1)$.
3. $x(v - v') = 0$ với mọi $x \in L$. Vậy $v - v'$ sinh ra một môđun con tầm thường, hoặc nó bằng $0$. Nếu $V$ không có môđun con tầm thường nào ngoài $0$, thì $v$ là duy nhất.
:::

::: answer chk:ssla-limits
1. Có. Một môđun con $W$ là tổng trực tiếp của các giao của nó với các không gian riêng $V_a$ của $h$. Chọn một phần bù của $W \cap V_a$ trong mỗi $V_a$. Mọi không gian con của $V_a$ bất biến, nên tổng của các phần bù này là một môđun con.
2. $e$ đưa $X^2 \mapsto 0$, $XY \mapsto X^2$ và $Y^2 \mapsto 2XY = 0$. $f$ đưa $X^2 \mapsto 2XY = 0$, $XY \mapsto Y^2$ và $Y^2 \mapsto 0$. Vậy $e = E_{12}$ và $f = E_{32}$.
3. $S = \mathfrak{sl}_n(\mathbb{C})$. Căn của $\mathfrak{gl}_n(\mathbb{C})$ là $\mathbb{C}I$, và $\mathfrak{gl}_n = \mathfrak{sl}_n \oplus \mathbb{C}I$.
:::

::: answer chk:ssla-link-a8
1. Phép chiếu đưa $(a, b)$ đến $(a, a)$. Liên hợp của nó bởi phép đổi chỗ đưa $(a, b)$ đến $(b, b)$. Trung bình đưa $(a, b)$ đến $\tfrac12(a + b, a + b)$, và hạt nhân của nó là $\mathbb{C}(e_1 - e_2)$.
2. $x = \tfrac12(e - f)$ và $y = -\tfrac{i}{2}(e + f)$. Cả hai phản Hermite có vết $0$, và $x + iy = \tfrac12(e - f) + \tfrac12(e + f) = e$.
3. $\lvert G \rvert = p = 0$ trong trường, nên ta không thể chia cho nó.
:::

## Bài tập

::: solution exr:ssla-parts
Khối $\begin{bmatrix} 3 & 1 \\ -1 & 1 \end{bmatrix}$ có vết $4$ và định thức $4$, nên đa thức đặc trưng của nó là $(t - 2)^2$. Đặt
$$ s = \operatorname{diag}(2, 2, -4), \qquad n = x - s = \begin{bmatrix} 1 & 1 & 0 \\ -1 & -1 & 0 \\ 0 & 0 & 0 \end{bmatrix} . $$
Khi đó $n^2 = 0$. Ngoài ra $sn = 2n = ns$, và $s$ là đường chéo. Vậy đây là các phần của $x$ như một ma trận. Cả hai có vết $0$, nên cả hai nằm trong $\mathfrak{sl}_3$, và theo Mục 5.2 $x_s = s$ và $x_n = n$.

Các trị riêng của $\operatorname{ad} x$ là các trị riêng của $\operatorname{ad} s$. Đó là các hiệu của $2, 2, -4$: $0$ bốn lần (hai lần từ $E_{12}, E_{21}$ và hai lần từ các ma trận đường chéo có vết $0$), $6$ hai lần và $-6$ hai lần.
:::

::: solution exr:ssla-casimir-c2
Ta có $(e + f)^2 = I$, $h^2 = I$ và $(e - f)^2 = -I$. Vậy vết của các bình phương là $2, 2, -2$. Tích của hai vectơ cơ sở khác nhau có vết $0$: $(e + f)(e - f) = fe - ef = -h$, và $eh$ và $fh$ có đường chéo bằng không. Vậy cơ sở đối ngẫu là $\tfrac12(e + f)$, $\tfrac12h$, $-\tfrac12(e - f)$, và
$$ c = \tfrac12(e + f)^2 + \tfrac12h^2 - \tfrac12(e - f)^2 = \tfrac12I + \tfrac12I + \tfrac12I = \tfrac32I . $$
:::

::: solution exr:ssla-line-e
Các không gian $0$ và $\mathbb{C}^2$ luôn là các môđun con, và mỗi không gian là phần bù của không gian kia.

Với $\mathbb{C}e$, một đường thẳng là môđun con gồm các vectơ riêng của $e = E_{12}$. Trị riêng duy nhất là $0$, với không gian riêng $\mathbb{C}e_1$. Vậy $\mathbb{C}e_1$ là môđun con duy nhất có số chiều $1$, và nó không có phần bù.

Với $\mathfrak{b}_2$, mọi môđun con là một môđun con đối với $\mathbb{C}e$. Đường thẳng $\mathbb{C}e_1$ bất biến dưới các ma trận tam giác trên. Vậy các môđun con vẫn là ba môđun con đó, và $\mathbb{C}e_1$ lại không có phần bù.

Với $\mathfrak{sl}_2$, mọi môđun con lại là một môđun con đối với $\mathbb{C}e$, và đường thẳng $\mathbb{C}e_1$ không bất biến, vì $fe_1 = e_2$. Vậy các môđun con chỉ là $0$ và $\mathbb{C}^2$, và cả hai có phần bù.
:::

::: solution exr:ssla-cube
Trên $v_i \otimes v_j \otimes v_k$ phần tử $h$ có trị riêng $\pm 1 \pm 1 \pm 1$. Vậy các trị riêng là $3$ và $-3$, mỗi số một lần, và $1$ và $-1$, mỗi số ba lần. Theo @eq:ssla-multiplicity, $n_3 = 1$ và $n_1 = 3 - 1 = 2$, và mọi $n_m$ khác bằng $0$. Vậy
$$ V(1) \otimes V(1) \otimes V(1) \cong V(3) \oplus V(1) \oplus V(1) . $$
Phần tử Casimir là $\tfrac12 \cdot 3 \cdot 5 = \tfrac{15}{2}$ trên $V(3)$ và $\tfrac32$ trên hai môđun $V(1)$. Mỗi không gian riêng có số chiều $4$.
:::

::: solution exr:ssla-derivation-parts
Trên $x \otimes y$ đẳng thức $Db = bD'$ nói rằng $D[x, y] = [Dx, y] + [x, Dy]$. Vậy nó đúng khi và chỉ khi $D$ là một phép suy dẫn.

Đặt $S' = D_s \otimes 1 + 1 \otimes D_s$ và $N' = D_n \otimes 1 + 1 \otimes D_n$. Khi đó $D' = S' + N'$. Các tensor của các vectơ riêng của $D_s$ sinh ra $L \otimes L$ và là các vectơ riêng của $S'$, nên $S'$ chéo hóa được. Các toán tử $D_n \otimes 1$ và $1 \otimes D_n$ lũy linh và giao hoán, nên $N'$ lũy linh. $S'$ và $N'$ giao hoán vì $D_s$ và $D_n$ giao hoán. Vậy $S'$ và $N'$ là các phần của $D'$.

Đặt $r = (\dim L)^2$. Theo định lý phần dư Trung Hoa có một đa thức $p$ sao cho $p(t) - a$ chia hết cho $(t - a)^r$ với mỗi trị riêng $a$ của $D$ hoặc của $D'$. Trên không gian riêng suy rộng của $D$ ứng với $a$, $p(D)$ là số $a$. Vậy $p(D) = D_s$, và cũng như vậy $p(D') = S'$.

Từ $Db = bD'$ ta được $D^ib = b(D')^i$ với mọi $i$, và do đó $p(D)b = bp(D')$. Đây là $D_sb = bS'$. Theo đoạn đầu, áp dụng cho $D_s$, toán tử $D_s$ là một phép suy dẫn. Vậy $D_n = D - D_s$ cũng là một phép suy dẫn.
:::

::: solution exr:ssla-casimir-commutes
Gọi $\Phi(u \otimes v)$ là ánh xạ $z \mapsto \beta(v, z)u$. Vì $\beta$ không suy biến, $v \mapsto \beta(v, \,\cdot\,)$ là một đẳng cấu $L \to L^*$, nên $\Phi$ là một đẳng cấu từ $L \otimes L$ đến $\operatorname{End}(L)$. Đại số $L$ tác động lên $L \otimes L$ bởi $x(u \otimes v) = [x, u] \otimes v + u \otimes [x, v]$, và lên $\operatorname{End}(L)$ bởi $xT = \operatorname{ad} x\, T - T\operatorname{ad} x$.

$\Phi$ tôn trọng các tác động. Ánh xạ $\Phi(x(u \otimes v))$ đưa $z$ đến $\beta(v, z)[x, u] + \beta([x, v], z)u$. Theo tính bất biến $\beta([x, v], z) = -\beta([v, x], z) = -\beta(v, [x, z])$. Vậy ảnh của $z$ là $[x, \Phi(u \otimes v)(z)] - \Phi(u \otimes v)([x, z])$, tức $(x\Phi(u \otimes v))(z)$.

Đặt $q = \sum_i x_i \otimes y_i$. Theo @eq:ssla-coordinates, $\Phi(q)(z) = \sum_i \beta(y_i, z)x_i = z$. Vậy $q$ đi đến $\operatorname{id}$. Vì $x\operatorname{id} = \operatorname{ad} x - \operatorname{ad} x = 0$ và $\Phi$ là đơn ánh, $xq = 0$, tức là
$$ \sum_i \left([x, x_i] \otimes y_i + x_i \otimes [x, y_i]\right) = 0 . $$
Ánh xạ tuyến tính $L \otimes L \to \operatorname{End}(W)$ với $u \otimes v \mapsto u_Wv_W$ đưa vế trái đến $\sum_i ([x, x_i]y_i + x_i[x, y_i]) = [x_W, c_\beta]$. Vậy hoán tử này bằng $0$.
:::

::: solution exr:ssla-casimir-scalar
1. Dạng Killing không suy biến, nên có một ánh xạ tuyến tính $T : L \to L$ với $\beta_V(x, y) = \kappa(Tx, y)$ cho mọi $x, y$. Cả hai dạng bất biến, nên
$$ \kappa(T[z, x], y) = \beta_V([z, x], y) = -\beta_V(x, [z, y]) = -\kappa(Tx, [z, y]) = \kappa([z, Tx], y) . $$
Vậy $T$ giao hoán với mọi $\operatorname{ad} z$. Một không gian riêng của $T$ là một iđêan và khác $0$, nên nó là $L$, và $T$ là một số $j$. Hạt nhân của tác động lên $V$ là một iđêan và khác $L$, nên nó bằng $0$, và $V$ trung thành. Theo @prop:ssla-trace-nondegenerate, $\beta_V \neq 0$, nên $j \neq 0$.
2. $c_V = c_{j\kappa} = j^{-1}c_\kappa$. Vậy $c_\kappa = jc_V = j\dim L/\dim V$ trên $V$. Với $V(m)$, $\beta_{V(m)} = \tfrac16m(m + 1)(m + 2)\operatorname{tr}(xy)$ và $\kappa = 4\operatorname{tr}(xy)$. Vậy $j = \tfrac1{24}m(m + 1)(m + 2)$. Khi đó $c_\kappa = j \cdot 3/(m + 1) = \tfrac18m(m + 2)$, như trong @ex:ssla-casimir-sl2.
:::

::: solution exr:ssla-sl-n
Dạng $\operatorname{tr}(xy)$ cũng không suy biến và bất biến trên $\mathfrak{gl}_n$. Ở đó cơ sở đối ngẫu của các $E_{ij}$ là $E_{ji}$. Vậy phần tử Casimir của $\mathfrak{gl}_n$ trên $\mathbb{C}^n$ là
$$ \sum_{i,j} E_{ij}E_{ji} = \sum_{i,j} E_{ii} = nI . $$
Bây giờ lấy một cơ sở khác của $\mathfrak{gl}_n$: một cơ sở $x_1, \dots, x_d$ của $\mathfrak{sl}_n$ và ma trận $I$. Vì $\operatorname{tr}(xI) = 0$ với $x \in \mathfrak{sl}_n$ và $\operatorname{tr}(I \cdot I) = n$, cơ sở đối ngẫu là $y_1, \dots, y_d, \tfrac1nI$, trong đó các $y_i$ là cơ sở đối ngẫu trong $\mathfrak{sl}_n$. Phần tử Casimir không phụ thuộc vào cơ sở. Vậy $nI = c + \tfrac1nI$, và $c = (n - \tfrac1n)I = \frac{n^2 - 1}{n}I$. Với $n = 3$ đây là $\tfrac83I$.
:::

::: solution exr:ssla-codim-one
Như trong chính văn, $LV \subseteq W$. Nếu $\dim V = 1$, thì $W = 0$ và $X = V$. Cho $\dim V > 1$, và giả sử bổ đề đúng cho mọi môđun có số chiều nhỏ hơn trên mọi đại số nửa đơn. Nếu $L$ tác động bằng $0$ lên $V$, lấy một phần bù bất kỳ.

Nếu không, gọi $K \neq L$ là hạt nhân của tác động. Đại số $L/K$ nửa đơn và có cùng các môđun con, nên ta có thể giả sử rằng $V$ trung thành. Đặt $c = c_V$ và $N = \dim V$. Theo sự tách một không gian dưới một toán tử,
$$ V = V_0 \oplus V_1, \qquad V_0 = \ker c^N, \quad V_1 = \operatorname{im} c^N . $$
Cả hai là các môđun con, vì $c$ giao hoán với $L$. Vết của $c$ là $\dim L \neq 0$, nên $c$ không lũy linh, và $V_1 \neq 0$. Từ $cV \subseteq W$ ta được $V_1 \subseteq W$.

Vậy $V_0 \not\subseteq W$, vì nếu không thì $W = V$. Khi đó $W \cap V_0$ có đối chiều $1$ trong $V_0$, và $\dim V_0 < \dim V$. Theo quy nạp $V_0 = (W \cap V_0) \oplus X$ với một môđun con tầm thường $X$ có số chiều $1$. Vì $X \cap W \subseteq X \cap (W \cap V_0) = 0$ và $\dim W + \dim X = \dim V$, ta có $V = W \oplus X$.
:::

::: solution exr:ssla-converse
Theo @prop:nsol-no-abelian chỉ cần chỉ ra rằng $L$ không có iđêan abel $I \neq 0$. Giả sử nó có một iđêan như vậy. Môđun phụ hợp có môđun con $I$, nên $L = I \oplus J$ với một môđun con $J$ của môđun phụ hợp, tức là một iđêan. Khi đó $L/J \cong I$ abel. Cho $\lambda : L \to \mathbb{C}$ là một ánh xạ tuyến tính với $\lambda(J) = 0$ và $\lambda \neq 0$. Vì $[L, L] \subseteq J$, $\lambda([x, y]) = 0$ với mọi $x, y$.

Cho $x \in L$ tác động lên $\mathbb{C}^2$ bởi $\lambda(x)E_{12}$. Các toán tử này giao hoán, và $[x, y]$ tác động bằng $0$. Vậy $\mathbb{C}^2$ là một môđun. Với một $x$ có $\lambda(x) = 1$ tác động là tác động của $E_{12}$, nên $\mathbb{C}e_1$ không có phần bù theo @ex:ssla-no-complement. Đây là một mâu thuẫn.
:::

::: solution exr:ssla-compute-sl3
Lấy `l := algebras.SL(3)` và môđun `c3 := casimir.Natural(l)`. Khi đó `q, _ := casimir.Dual(casimir.Gram(c3))` là ma trận của cơ sở đối ngẫu. Ma trận `casimir.Casimir(q, c3)` bằng $\tfrac83$ lần ma trận đơn vị cỡ $3$. Ma trận `casimir.Casimir(q, casimir.Adjoint(l))` bằng $6$ lần ma trận đơn vị cỡ $8$. Hàm `casimir.Scalar` kiểm tra cả hai. Phép thử `TestCasimirSL3` của gói làm điều tương tự. Với `casimir.Gram(casimir.Adjoint(l))` làm dạng, vô hướng thứ hai trở thành $1$.
:::

::: solution exr:ssla-lean
```lean
import Mathlib

example (K V : Type*) [Field K] [PerfectField K] [AddCommGroup V] [Module K V]
    [FiniteDimensional K V] (f : Module.End K V) :
    ∃ s n : Module.End K V, s.IsSemisimple ∧ IsNilpotent n ∧ Commute s n ∧ f = s + n := by
  obtain ⟨n, hn, s, hs, hnil, hss, h⟩ := f.exists_isNilpotent_isSemisimple
  refine ⟨s, n, hss, hnil, ?_, h.trans (add_comm n s)⟩
  exact Algebra.commute_of_mem_adjoin_singleton_of_commute hn
    (Algebra.commute_of_mem_adjoin_self hs).symm
```

Định lý của Mathlib cho $n$ và $s$ trong đại số sinh bởi $f$, với $f = n + s$. Ở đây `hn` và `hs` nói rằng chúng nằm trong đại số này. Một phần tử giao hoán với $f$ giao hoán với mọi đa thức theo $f$. Ta dùng điều này hai lần: $s$ giao hoán với $f$, và do đó $s$ giao hoán với $n$.
:::

::: solution exr:ssla-weyl
Cho $W \subseteq V$ là một môđun con và $\pi : V \to W$ là một phép chiếu tuyến tính. Không gian $\mathcal{W}$ các $\varphi \in \operatorname{Hom}(V, W)$ với $\varphi|_W = 0$ là một môđun con: với $\varphi \in \mathcal{W}$ và $w \in W$, $(x\varphi)(w) = x\varphi(w) - \varphi(xw) = 0$.

Đặt $\delta(x) = x\pi$ trong $\operatorname{Hom}(V, W)$. Với $w \in W$ ta có $(x\pi)(w) = x\pi(w) - \pi(xw) = xw - xw = 0$. Vậy $\delta$ là một ánh xạ tuyến tính $L \to \mathcal{W}$. Vì $\operatorname{Hom}(V, W)$ là một môđun, $\delta([x, y]) = [x, y]\pi = x(y\pi) - y(x\pi) = x\delta(y) - y\delta(x)$. Theo @prop:ssla-whitehead cho môđun $\mathcal{W}$, có một $\varphi \in \mathcal{W}$ với $x\pi = x\varphi$ cho mọi $x \in L$.

Đặt $\psi = \pi - \varphi$. Khi đó $x\psi = 0$ với mọi $x$, nên $\psi : V \to W$ là một đồng cấu môđun. Ngoài ra $\psi|_W = \pi|_W - 0 = \operatorname{id}_W$. Vậy $V = W \oplus \ker \psi$, và $\ker \psi$ là một môđun con.

Như trong chính văn, sự tách thành các môđun con bất khả quy suy ra bằng quy nạp theo $\dim V$. Lập luận không luẩn quẩn, vì chứng minh của @prop:ssla-whitehead chỉ dùng @lem:ssla-codim-one.
:::

::: solution exr:ssla-preserve-jordan
Đặt $L' = \varphi(L)$, và cho $\varphi(x) = s + n$ là phân tích Jordan-Chevalley trên $V$. Theo @eq:ssla-ad-parts, $\operatorname{ad} s$ và $\operatorname{ad} n$ là các phần của $\operatorname{ad} \varphi(x)$ trên $\mathfrak{gl}(V)$. Chúng là các đa thức theo $\operatorname{ad} \varphi(x)$, nên chúng đưa $L'$ vào $L'$. Vậy trên $L'$ chúng là các phần của thu hẹp của $\operatorname{ad} \varphi(x)$ lên $L'$.

Các toán tử $\operatorname{ad} \varphi(x_s)$ và $\operatorname{ad} \varphi(x_n)$ cũng đưa $L'$ vào $L'$, với tổng $\operatorname{ad} \varphi(x)$. Chúng giao hoán. Toán tử thứ nhất chéo hóa được trên $L'$, vì $\varphi$ đưa một cơ sở gồm các vectơ riêng của $\operatorname{ad} x_s$ đến các vectơ riêng, hoặc $0$, sinh ra $L'$. Toán tử thứ hai lũy linh trên $L'$ vì $\operatorname{ad} x_n$ lũy linh. Theo tính duy nhất, $\operatorname{ad} s$ và $\operatorname{ad} \varphi(x_s)$ trùng nhau trên $L'$. Vậy $a = s - \varphi(x_s)$ giao hoán với $L'$.

Cho $W$ là một môđun con bất khả quy của $V$. Toán tử $s$ là một đa thức theo $\varphi(x)$, nên $aW \subseteq W$. Vì $a$ giao hoán với $L'$, mỗi không gian riêng của $a|_W$ là một môđun con, và $a|_W$ là một số. Vết của nó là $\operatorname{tr}(\varphi(x)|_W) - \operatorname{tr}(n|_W) - \operatorname{tr}(\varphi(x_s)|_W)$. Vết thứ nhất và vết thứ ba bằng $0$ vì $L = [L, L]$, và vết thứ hai cũng vậy vì $n$ lũy linh. Vậy $a|_W = 0$. Theo @thm:ssla-weyl, $V$ là một tổng của các môđun con bất khả quy, nên $a = 0$. Điều này cho $s = \varphi(x_s)$ và $n = \varphi(x) - s = \varphi(x_n)$.
:::

::: solution exr:ssla-whitehead
1. Đặt $u = \sum_i x_i\delta(y_i)$ với các cơ sở đối ngẫu dưới $\beta_V$, và cho $x \in L$. Ta dùng $x\delta(y_i) = \delta([x, y_i]) + y_i\delta(x)$:
$$ xu = \sum_i [x, x_i]\delta(y_i) + \sum_i x_i(x\delta(y_i)) = \sum_i [x, x_i]\delta(y_i) + \sum_i x_i\delta([x, y_i]) + \sum_i x_iy_i\delta(x) . $$
Với $[x, x_i] = \sum_j a_{ij}x_j$ và $[x, y_i] = -\sum_j a_{ji}y_j$, hai tổng đầu là $\sum_{i,j} a_{ij}x_j\delta(y_i)$ và $-\sum_{i,j} a_{ji}x_i\delta(y_j)$. Chúng triệt tiêu nhau. Tổng thứ ba là $c_V\delta(x) = \lambda\delta(x)$. Theo @prop:ssla-casimir-scalar, $\lambda = \dim L/\dim V \neq 0$. Vậy $\delta(x) = x(\lambda^{-1}u)$.
2. Cho $V$ bất khả quy. Nếu $V$ tầm thường, thì $\delta([x, y]) = 0$ với mọi $x, y$. Vì $L = [L, L]$, $\delta = 0$, và $v = 0$ dùng được.

   Bây giờ cho $V$ bất khả quy và không tầm thường, và gọi $K$ là hạt nhân của tác động. Theo @lem:kill-split, $L = K \oplus K^{\perp}$ với các iđêan $K$ và $K^{\perp}$, và $L' = K^{\perp}$ nửa đơn. $V$ là một môđun bất khả quy trung thành của $L'$. Theo phần 1 có một $v \in V$ với $\delta(y) = yv$ cho mọi $y \in L'$. Ánh xạ $\delta'(x) = \delta(x) - xv$ thỏa mãn cùng phương trình như $\delta$, và nó bằng $0$ trên $L'$. Với $x \in K$ và $y \in L'$ ta có $[x, y] = 0$. Vậy $0 = \delta'([x, y]) = x\delta'(y) - y\delta'(x) = -y\delta'(x)$. Vậy $L'$, và do đó $L$, tác động bằng $0$ lên $\delta'(x)$. Các vectơ mà $L$ tác động bằng $0$ lên tạo thành một môđun con khác $V$, nên nó bằng $0$. Vậy $\delta'(x) = 0$ và $\delta(x) = xv$ với mọi $x \in L$.

   Với $V$ tổng quát ta dùng quy nạp theo $\dim V$. Các trường hợp $V = 0$ và $V$ bất khả quy đã xong. Nếu không, cho $U$ là một môđun con với $0 \neq U \neq V$. Ánh xạ $x \mapsto \delta(x) + U$ từ $L$ đến $V/U$ thỏa mãn @eq:ssla-cocycle. Theo quy nạp có một $v_1 \in V$ với $\delta(x) - xv_1 \in U$ cho mọi $x$. Ánh xạ $x \mapsto \delta(x) - xv_1$ từ $L$ đến $U$ cũng thỏa mãn @eq:ssla-cocycle. Theo quy nạp nó là $x \mapsto xv_2$ với $v_2 \in U$. Vậy $\delta(x) = x(v_1 + v_2)$.
:::

::: solution exr:ssla-so4
*Bất khả quy.* Đặt $S = V(m) \otimes V(n)$ và cho $W \neq 0$ là một môđun con. Các phần tử $(h, 0)$ và $(0, h)$ là đường chéo trong cơ sở $v_i \otimes v_j$, với các cặp trị riêng $(m - 2i, n - 2j)$. Các cặp này khác nhau. Vậy $W$ sinh bởi một số trong các vectơ $v_i \otimes v_j$ (@thm:inv-simultaneous-diagonal). Cho $v_i \otimes v_j \in W$. Phần tử $(e, 0)$ đưa nó đến $(m - i + 1)v_{i-1} \otimes v_j$, với một hệ số khác $0$ khi $i \ge 1$. Phần tử $(0, e)$ làm điều tương tự cho $j$. Vậy $v_0 \otimes v_0 \in W$. Khi đó $(f, 0)$ và $(0, f)$ cho mọi $v_i \otimes v_j$. Vậy $W = S$.

*Không đẳng cấu.* Trị riêng lớn nhất của $(h, 0)$ trên $S$ là $m$, và trị riêng lớn nhất của $(0, h)$ là $n$. Vậy môđun xác định $m$ và $n$.

*Mọi môđun.* Cho $V$ là một môđun bất khả quy trên $L$. Ta viết $a$ và $b$ cho các tác động của $(a, 0)$ và $(0, b)$. Như một môđun trên $A$, $V$ có một môđun con bất khả quy, đẳng cấu với một $S = V(m)$ nào đó (@thm:sltw-classification). Gọi $H$ là không gian các đồng cấu $\varphi : S \to V$ của các môđun trên $A$. Nó khác $0$. Với $b \in B$ và $\varphi \in H$ đặt $(b\varphi)(s) = b\varphi(s)$. Ánh xạ này lại nằm trong $H$, vì $a$ và $b$ giao hoán trên $V$. Vậy $H$ là một môđun trên $B$. Ánh xạ
$$ \varepsilon : S \otimes H \to V, \qquad \varepsilon(s \otimes \varphi) = \varphi(s) $$
là một đồng cấu môđun trên $L$: $\varepsilon(as \otimes \varphi + s \otimes b\varphi) = \varphi(as) + b\varphi(s) = (a + b)\varphi(s)$. Cho $H' \subseteq H$ là một môđun con bất khả quy trên $B$, nên $H' \cong V(n)$ với một $n$ nào đó. Theo phần đầu, $S \otimes H' \cong V(m) \otimes V(n)$ bất khả quy. Trên nó $\varepsilon$ khác $0$, vì $\varphi(s) \neq 0$ với một $s$ nào đó khi $\varphi \neq 0$. Vậy hạt nhân của $\varepsilon$ trên $S \otimes H'$ bằng $0$, và ảnh là một môđun con của $V$ khác $0$. Vậy nó là $V$, và $V \cong V(m) \otimes V(n)$.
:::

::: solution exr:ssla-casimir-waerden
Ta viết $\gamma_m = \tfrac12m(m + 2)$ cho giá trị của $c$ trên $V(m)$ (@prop:sltw-c-scalar). Theo @prop:ssla-casimir-commutes, $c$ giao hoán với $\mathfrak{sl}_2$ trên mọi môđun.

1. Các số $\gamma_m$ và $\gamma_n$ khác nhau. Vì $c$ là $\gamma_n$ trên $V/W$, $(c - \gamma_n)V \subseteq W$, và do đó $(c - \gamma_m)(c - \gamma_n) = 0$ trên $V$. Vậy $V = V' \oplus V''$ với $V' = \ker(c - \gamma_m)$ và $V'' = \ker(c - \gamma_n)$, và cả hai là các môđun con. Ta có $W \subseteq V'$. Toán tử $c$ có trị riêng $\gamma_m$ trên $V$ đúng $\dim W$ lần, vì trên $V/W$ nó là $\gamma_n$. Vậy $V' = W$, và $V''$ là một phần bù.
2. Trước hết là công thức. Từ $hf = f(h - 2)$ ta được $hf^j = f^j(h - 2j)$. Với $k \ge 1$ và $ev = 0$,
$$ ef^kv = \sum_{i=0}^{k-1} f^i[e, f]f^{k-1-i}v = \sum_{i=0}^{k-1} f^{k-1}(h - 2(k - 1 - i))v = kf^{k-1}(h - (k - 1))v . $$
Với $k = m + 1$ đây là khẳng định.

   Trên $W$ và trên $V/W$ toán tử $h$ có các trị riêng $m, m - 2, \dots, -m$, mỗi số một lần. Vậy trên $V$ mỗi số này là một trị riêng với một không gian riêng suy rộng có số chiều $2$, và không có trị riêng nào khác. Gọi $E$ là không gian riêng suy rộng ứng với $m$. Vì $(h - a - 2)e = e(h - a)$, $e$ đưa không gian riêng suy rộng ứng với $a$ vào không gian ứng với $a + 2$. Cũng như vậy $f$ đưa nó vào không gian ứng với $a - 2$. Vậy $eE = 0$ và $f^{m+1}E = 0$. Với $v \in E$ công thức cho $f^m(h - m)v = 0$. Vectơ $(h - m)v$ nằm trong $W \cap E$, vì $h$ là $m$ trên đường thẳng $(E + W)/W$. Không gian này là đường thẳng của $v_0 \in W \cong V(m)$, và $f^mv_0 = m!\,v_m \neq 0$. Vậy $(h - m)v = 0$, và $h$ là đường chéo trên $E$.

   Lấy $v \in E$ với $v \notin W$. Khi đó $ev = 0$, $hv = mv$ và $f^{m+1}v = 0$. Gọi $U$ là không gian sinh bởi $v, fv, \dots, f^mv$. Nó bất biến dưới $f$ và $h$. Theo công thức $ef^kv = k(m - k + 1)f^{k-1}v$, nó cũng bất biến dưới $e$. Vậy $U$ là một môđun con. Ảnh của nó trong $V/W$ khác $0$, nên là toàn bộ môđun bất khả quy $V/W$. Vì $\dim U \le m + 1 = \dim V/W$, ánh xạ $U \to V/W$ là một đẳng cấu. Vậy $U \cap W = 0$ và $V = W \oplus U$.
3. Ta chỉ ra bằng quy nạp theo $\dim V$ rằng $V$ là một tổng của các môđun con bất khả quy. Với $V = 0$ hoặc $V$ bất khả quy điều này đúng. Nếu không, cho $W$ là một môđun con bất khả quy. Theo quy nạp $V/W$ là tổng của các môđun con bất khả quy $V_i/W$, trong đó $W \subseteq V_i \subseteq V$. Theo @thm:sltw-classification, $W$ và $V_i/W$ đẳng cấu với các môđun $V(m)$ và $V(n)$. Theo phần 1 và phần 2, $V_i = W \oplus U_i$ với $U_i \cong V_i/W$ bất khả quy. Vậy $V = W + \sum_i U_i$ là một tổng của các môđun con bất khả quy. Khi đó theo @thm:ssm-equivalent, mọi môđun con của $V$ có một phần bù.
:::

::: solution exr:ssla-weyl-su2
1. Cho $(\ ,\ )$ là một tích trong Hermite bất kỳ trên $V$, và đặt
$$ \langle v, w \rangle = \int (\Phi(g^{-1})v, \Phi(g^{-1})w)\,dg . $$
Hàm dưới dấu tích phân liên tục. Dạng này tuyến tính theo một biến và tuyến tính liên hợp theo biến kia, như $(\ ,\ )$. Với $v \neq 0$ hàm $(\Phi(g^{-1})v, \Phi(g^{-1})v)$ dương và liên tục trên nhóm compact $G$. Vậy nó ít nhất là một $\epsilon > 0$ nào đó, và $\langle v, v \rangle \ge \epsilon$. Vậy đây là một tích trong. Gọi $F(g)$ là hàm dưới dấu tích phân ứng với $v$ và $w$. Với $u \in G$, $\Phi(g^{-1})\Phi(u) = \Phi((u^{-1}g)^{-1})$. Vậy $\langle \Phi(u)v, \Phi(u)w \rangle = \int F(u^{-1}g)\,dg = \int F(g)\,dg = \langle v, w \rangle$.
2. Cho $x \in \mathfrak{su}_2$. Khi đó $\exp(tx) \in G$ với $t$ thực, và $\langle \exp(tx_V)v, \exp(tx_V)w \rangle = \langle v, w \rangle$. Đạo hàm tại $t = 0$ là
$$ \langle xv, w \rangle + \langle v, xw \rangle = 0 . $$
Vậy $x_V$ phản Hermite. Cho $W$ là một môđun con của $V$, và $W^{\perp}$ là không gian trực giao của nó đối với $\langle\ ,\ \rangle$. Với $v \in W^{\perp}$, $w \in W$ và $x \in \mathfrak{su}_2$, $\langle xv, w \rangle = -\langle v, xw \rangle = 0$, vì $xw \in W$. Vậy $xW^{\perp} \subseteq W^{\perp}$. Không gian $W^{\perp}$ là một không gian con phức, nên nó cũng bất biến dưới $ix$. Theo @eq:ssla-su2 nó bất biến dưới $\mathfrak{sl}_2(\mathbb{C})$. Vậy $W^{\perp}$ là một phần bù của $W$.
3. Ma trận $ih = \operatorname{diag}(i, -i)$ nằm trong $\mathfrak{su}_2$. Vậy $ih_V$ phản Hermite, và $h_V$ Hermite. Một toán tử Hermite chéo hóa được với các trị riêng thực. Ngoài ra $\exp(2\pi ih) = \operatorname{diag}(e^{2\pi i}, e^{-2\pi i}) = I$ trong $G$, nên $\exp(2\pi ih_V) = \Phi(I) = \operatorname{id}$. Nếu $a$ là một trị riêng của $h_V$, thì $e^{2\pi ia} = 1$. Vậy $a$ là một số nguyên.
:::
