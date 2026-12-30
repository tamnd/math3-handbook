---
title: "Lời giải"
source: content/A18-noncommutative-rings/03-prime-semiprime-rings/solutions.md
source_hash: "b80520fc"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:prsr-opening

1. $E_{12} E_{21} = E_{11}$ và $E_{21} E_{12} = E_{22}$, theo @eq:prsr-matrix-units.
2. $r = E_{21}$: khi đó $E_{22} E_{21} E_{11} = E_{21} E_{11} = E_{21} \neq 0$.
3. $M_2(24\mathbb{Z})$, theo @eq:prsr-matrix-ideal-product.
:::

::: answer chk:prsr-prime-ideals

1. Một iđêan nguyên tố $P$ cần thỏa $P \neq R$. Iđêan duy nhất của vành $0$ là $0 = R$, nên vành $0$ không có iđêan nguyên tố nào, và $0$ không nguyên tố.
2. Cho $I = J = M_2(2\mathbb{Z})$. Khi đó $IJ = M_2(4\mathbb{Z})$ theo @eq:prsr-matrix-ideal-product, nhưng $2 E_{11} \in I$ không thuộc $M_2(4\mathbb{Z})$.
3. $a = (1, 0, 0)$ và $b = (0, 0, 1)$. Với $t = (x, y, z)$, ta được $a t b = (0, y, 0) \in N$.
:::

::: answer chk:prsr-prime-radical

1. $\{1, -1\}$ là một m-hệ: với $a, b$ trong tập này, lấy $r = 1$, và $ab = \pm 1$. Tập $\{2\}$ thì không: $2 r 2 = 4 r \neq 2$ với mọi số nguyên $r$.
2. $\{E_{12}\}$, với $r = E_{21}$: $E_{12} E_{21} E_{12} = E_{11} E_{12} = E_{12}$.
3. Cho $I^n = 0 \subseteq P$. Nếu $n = 1$, thì $I \subseteq P$. Nếu $n \geq 2$, thì $I \cdot I^{n-1} \subseteq P$, nên $I \subseteq P$ hoặc $I^{n-1} \subseteq P$, và quy nạp theo $n$ kết thúc chứng minh.
:::

::: answer chk:prsr-minimal-primes

1. Vành $\mathbb{Z} \times \mathbb{Z}$ là giao hoán. Các iđêan nguyên tố của nó là $p\mathbb{Z} \times \mathbb{Z}$ và $\mathbb{Z} \times p\mathbb{Z}$ với $p = 0$ hoặc $p$ nguyên tố (@exr:prsr-product). Các iđêan nguyên tố tối tiểu là $0 \times \mathbb{Z}$ và $\mathbb{Z} \times 0$, và $(0 \times \mathbb{Z})(\mathbb{Z} \times 0) = 0$.
2. $(\ker \alpha)^2 = \ker \alpha$: các tích của các phần tử của $\ker \alpha$ thuộc $\ker \alpha$, và $(0, b, c) = (0, b, c)(0, 0, 1)$.
3. Có. Mỗi iđêan nguyên tố chứa một iđêan nguyên tố tối tiểu theo @lem:prsr-minimal-exist, nên mỗi iđêan nguyên tố chứa $P$. Vậy giao của tất cả các iđêan nguyên tố là $P$.
:::

::: answer chk:prsr-levitzki

1. $\ell(2) = \{0, 4\}$ và $\ell(4) = \{0, 2, 4, 6\}$. Vì $4 = 2 \cdot 2$, mọi $x$ có $2x = 0$ đều có $4x = 0$.
2. $m = 2$ và $c = br$.
3. $N = \{(0, b, 0)\}$. Theo @thm:prsr-levitzki, iđêan trái nil lớn nhất là $\operatorname{Nil}_*(T)$, và $\operatorname{Nil}_*(T) = N$ theo @sec:prsr-minimal-primes.
:::

::: answer chk:prsr-artinian

1. $T_k$ có số chiều hữu hạn trên $k$, và các iđêan trái của nó là các không gian con, nên nó là Artin trái. Theo @prop:prsr-artinian và @ex:prsr-two-radicals, cả ba căn đều là $N = k E_{12}$.
2. $x_2$ nằm ở các vị trí $i$ có $v(i) = 2$, ba vị trí đầu tiên là $4$, $12$ và $20$. Đoạn dài nhất trên $x_0$ và $x_1$ là $x_0 x_1 x_0$, có độ dài $3 = 2^2 - 1$.
3. $p \nmid 1 + p$, nên $1/(1 + p)$ thuộc $\mathbb{Z}_{(p)}$, và nó là nghịch đảo của $1 + p$.
:::

::: answer chk:prsr-extensions

1. Iđêan nguyên tố duy nhất của $\mathbb{Z}/8$ là $2\mathbb{Z}/8$, nên $\operatorname{Nil}_*(\mathbb{Z}/8) = 2\mathbb{Z}/8$, và $\operatorname{Nil}_*(M_2(\mathbb{Z}/8)) = M_2(2\mathbb{Z}/8)$ theo @prop:prsr-matrices.
2. Có. $\mathbb{Z}[t]$ là một miền, nên nó là nguyên tố, và $M_2$ của một vành nguyên tố là nguyên tố theo @prop:prsr-first-examples.
3. $2t$. Theo @prop:prsr-polynomials, $\operatorname{Nil}_*((\mathbb{Z}/4)[t]) = (2\mathbb{Z}/4)[t]$.
:::

## Bài tập

::: solution exr:prsr-reduced-prime
Một vành nguyên tố khác $0$. Cho $ab = 0$. Khi đó $(ba)^2 = b (ab) a = 0$, nên $ba = 0$. Với $r \in R$, $(arb)^2 = ar (ba) rb = 0$, nên $arb = 0$. Vậy $aRb = 0$, và $a = 0$ hoặc $b = 0$, vì $R$ là nguyên tố.
:::

::: solution exr:prsr-matrices-z3
Theo @ex:prsr-matrices-z, các iđêan nguyên tố của $M_3(\mathbb{Z})$ là $0$ và các $M_3(p\mathbb{Z})$. Iđêan $M_3(p\mathbb{Z})$ chứa $M_3(12\mathbb{Z})$ khi và chỉ khi $p \mid 12$, nên đáp số là $M_3(2\mathbb{Z})$ và $M_3(3\mathbb{Z})$.

Với một iđêan $P \supseteq M_3(12\mathbb{Z})$ của $M_3(\mathbb{Z})$, vành thương của $M_3(\mathbb{Z}/12)$ theo ảnh của $P$ là $M_3(\mathbb{Z})/P$. Vậy theo @prop:prsr-elements, các iđêan nguyên tố của $M_3(\mathbb{Z}/12)$ là các ảnh $M_3(2\mathbb{Z}/12)$ và $M_3(3\mathbb{Z}/12)$. Giao của chúng là $\operatorname{Nil}_*(M_3(\mathbb{Z}/12)) = M_3(6\mathbb{Z}/12)$. Điều này khớp với @prop:prsr-matrices và @exr:prsr-z12.
:::

::: solution exr:prsr-nilpotent-2x2
Theo định lý Cayley-Hamilton, $A^2 - (\operatorname{tr} A) A + (\det A) \cdot 1 = 0$. Nếu $\operatorname{tr} A = \det A = 0$, thì $A^2 = 0$. Ngược lại, cho $A^n = 0$. Khi đó $(\det A)^n = 0$, nên $\det A = 0$ và $A^2 = (\operatorname{tr} A) A$. Bằng quy nạp, $A^n = (\operatorname{tr} A)^{n-1} A$. Nếu $A \neq 0$, điều này buộc $\operatorname{tr} A = 0$, và $A = 0$ cũng có vết bằng $0$.

Vậy các ma trận lũy linh là các ma trận $\begin{pmatrix} a & b \\ c & -a \end{pmatrix}$ với $a^2 + bc = 0$. Trên $\mathbb{Z}/p$, với $a = 0$, ta cần $bc = 0$, và có $2p - 1$ nghiệm. Với mỗi giá trị trong $p - 1$ giá trị $a \neq 0$, ta cần $bc = -a^2 \neq 0$: có $p - 1$ cách chọn $b \neq 0$, và khi đó $c$ được xác định. Tổng cộng là $2p - 1 + (p - 1)^2 = p^2$. Với $p = 2$, số này là $4$, tức là bốn ma trận của @ex:prsr-nilpotent-elements.
:::

::: solution exr:prsr-z12
$\mathbb{Z}/12$ là giao hoán. Các iđêan của nó là các $d\mathbb{Z}/12$ với $d \mid 12$, và vành thương theo $d\mathbb{Z}/12$ là $\mathbb{Z}/d$. Vành này là một miền khi và chỉ khi $d$ nguyên tố. Vậy các iđêan nguyên tố là $2\mathbb{Z}/12$ và $3\mathbb{Z}/12$. Không iđêan nào chứa iđêan kia, nên cả hai đều tối tiểu. Căn nguyên tố là giao của chúng, $6\mathbb{Z}/12 = \{0, 6\}$. Vì $6 \cdot 6 = 36 \equiv 0$, số $m$ nhỏ nhất là $2$. Chương trình `examples/A18/primes` tìm được cùng $6$ iđêan, $2$ iđêan nguyên tố và căn đó.
:::

::: solution exr:prsr-semiprime-meet
Giao này chứa $I$. Nếu $I = R$, không iđêan nguyên tố nào chứa $I$, và giao của họ rỗng là $R$. Cho $a \notin I$. Chứng minh của @thm:prsr-prime-radical, phần 3, dựng một m-hệ $S$ với $a \in S$ và $S \cap I = \emptyset$. Theo @lem:prsr-avoid, có một iđêan nguyên tố $P \supseteq I$ với $P \cap S = \emptyset$, nên $a \notin P$. Vậy $a$ không thuộc giao này.
:::

::: solution exr:prsr-centre
Cho $Z$ là tâm. Nó là một vành giao hoán, và $1 \neq 0$ trong $Z$, vì $R \neq 0$. Cho $a, b \in Z$ với $ab = 0$. Với $r \in R$, $arb = abr = 0$, nên $aRb = 0$. Vì $R$ là nguyên tố, $a = 0$ hoặc $b = 0$.
:::

::: solution exr:prsr-minimal-left
Chọn $a \neq 0$ trong $L$ và $b \neq 0$ trong $L'$. Vì $R$ là nguyên tố, có $r$ với $arb \neq 0$. Ánh xạ $\varphi(x) = x r b$ biến $L$ vào $L'$, vì $L'$ là một iđêan trái, và $\varphi(sx) = s \varphi(x)$. Hạt nhân của nó là một iđêan trái nằm trong $L$, và nó khác $L$, vì $\varphi(a) \neq 0$. Vậy hạt nhân bằng $0$ do tính tối tiểu. Ảnh là một iđêan trái khác không nằm trong $L'$, nên nó bằng $L'$. Vậy $\varphi$ là một đẳng cấu.
:::

::: solution exr:prsr-nilpotent-ra
Tích $(aR)^{n+1}$ được sinh bởi các tích $a r_1 a r_2 \cdots a r_{n+1} = a (r_1 a)(r_2 a) \cdots (r_n a) r_{n+1}$. Vậy $(aR)^{n+1} \subseteq a (Ra)^n R$, và $(Ra)^n = 0$ cho $(aR)^{n+1} = 0$. Theo cùng cách đó, $(Ra)^{n+1} \subseteq R (aR)^n a$.
:::

::: solution exr:prsr-commutative-minimal
Nếu $R = 0$, không có gì cần chứng minh. Trong trường hợp ngược lại, theo @thm:noeth-lasker-noether, $0 = Q_1 \cap \dots \cap Q_r$ với các iđêan nguyên sơ $Q_i$, và $P_i = \sqrt{Q_i}$ là nguyên tố theo @prop:noeth-primary-radical. Cho $P$ là một iđêan nguyên tố. Khi đó $Q_1 Q_2 \cdots Q_r \subseteq Q_1 \cap \dots \cap Q_r = 0 \subseteq P$, nên $Q_i \subseteq P$ với một $i$ nào đó. Theo @prop:noeth-primary-radical, $P_i \subseteq P$. Nếu $P$ tối tiểu, thì $P = P_i$. Vậy các iđêan nguyên tố tối tiểu nằm trong số $P_1, \dots, P_r$.
:::

::: solution exr:prsr-corner
Với $x \in eRe$, ta có $ex = x = xe$, nên $e$ là một phần tử đơn vị của $eRe$, và $eRe \neq 0$, vì $e \neq 0$. Cho $x, y \in eRe$ khác không. Vì $R$ là nguyên tố, $x r y \neq 0$ với một $r \in R$ nào đó. Khi đó $x r y = (xe) r (ey) = x (ere) y$ với $ere \in eRe$. Vậy $x (eRe) y \neq 0$.
:::

::: solution exr:prsr-product
Cho $e_1 = (1, 0)$ và $e_2 = (0, 1)$. Chúng thuộc tâm, $e_1 + e_2 = 1$ và $e_1 e_2 = 0$. Cho $U$ là một iđêan của $R \times S$. Mỗi $u \in U$ bằng $e_1 u + e_2 u$ với $e_i u \in U$, nên $U = I \times K$ với $I$ là một iđêan của $R$ và $K$ là một iđêan của $S$. Nếu $U$ là nguyên tố, thì $e_1 (R \times S) e_2 = 0 \subseteq U$ cho $e_1 \in U$ hoặc $e_2 \in U$, tức là $I = R$ hoặc $K = S$. Vì $(R \times S)/(R \times K) \cong S/K$, iđêan $R \times K$ là nguyên tố khi và chỉ khi $K$ là nguyên tố, và tương tự với $I \times S$. Vậy các iđêan nguyên tố là các $P \times S$ và các $R \times Q$ với $P$ là iđêan nguyên tố của $R$ và $Q$ là iđêan nguyên tố của $S$. Giao của chúng là $\operatorname{Nil}_*(R) \times \operatorname{Nil}_*(S)$.
:::

::: solution exr:prsr-nilpotent-sum
Đặt $M = m + n - 1$. Iđêan $(I + K)^M$ được sinh bởi các tích $y_1 \cdots y_M$, trong đó mỗi $y_j$ thuộc $I$ hoặc thuộc $K$. Hoặc có ít nhất $m$ thừa số thuộc $I$, hoặc có ít nhất $n$ thừa số thuộc $K$, vì nếu không thì $M \leq (m - 1) + (n - 1)$. Trong trường hợp thứ nhất, cắt tích thành $m$ khối, mỗi khối chứa một thừa số thuộc $I$. Mỗi khối thuộc $I$, vì $I$ là một iđêan, nên tích thuộc $I^m = 0$. Trường hợp thứ hai cũng vậy.
:::

::: solution exr:prsr-compute
Cho $T$ là vành tam giác với hệ số trong $\mathbb{Z}/n$, và $e = (1, 0, 0)$, $f = (0, 0, 1)$. Với $u = (a, b, c)$, ta có $eue = (a, 0, 0)$, $euf = (0, b, 0)$ và $fuf = (0, 0, c)$. Vậy một iđêan $U$ là tập các $(a, b, c)$ với $a \in I_1$, $b \in M$ và $c \in I_2$, với các tập con $I_1, M, I_2$ nào đó của $\mathbb{Z}/n$. Từ $(x, y, z)(a, b, c) = (xa, xb + yc, zc)$ và $(a, b, c)(x, y, z) = (ax, ay + bz, cz)$, một tập như vậy là một iđêan khi và chỉ khi $I_1$, $M$ và $I_2$ là các iđêan của $\mathbb{Z}/n$ với $I_1 + I_2 \subseteq M$.

Với $n = p$ nguyên tố, $\mathbb{Z}/p$ có các iđêan $0$ và $\mathbb{Z}/p$. Với $M = 0$, có $1$ bộ ba, và với $M = \mathbb{Z}/p$, có $4$ bộ ba, nên $T$ có $5$ iđêan. Với $n = 4$, các iđêan của $\mathbb{Z}/4$ tạo thành dây chuyền $0 \subset 2\mathbb{Z}/4 \subset \mathbb{Z}/4$. Với $M = 0$, $2\mathbb{Z}/4$ và $\mathbb{Z}/4$, có lần lượt $1$, $4$ và $9$ bộ ba, nên $T$ có $14$ iđêan.

Lập luận của @ex:prsr-triangular vẫn đúng khi thay $\mathbb{Z}$ bằng $\mathbb{Z}/n$. Vậy các iđêan nguyên tố là $\alpha^{-1}(P)$ và $\gamma^{-1}(P)$ với $P$ là các iđêan nguyên tố của $\mathbb{Z}/n$. Với $n = p$, có $2$ iđêan nguyên tố, và $\operatorname{Nil}_*(T) = N$ có $p$ phần tử. Với $n = 4$, iđêan nguyên tố duy nhất của $\mathbb{Z}/4$ là $2\mathbb{Z}/4$, nên $T$ có $2$ iđêan nguyên tố, mỗi iđêan có $32$ phần tử, và $\operatorname{Nil}_*(T)$ là bộ ba $(2\mathbb{Z}/4, \mathbb{Z}/4, 2\mathbb{Z}/4)$ với $16$ phần tử. Chương trình `examples/A18/primes` cho cùng các con số, và trong mỗi trường hợp, nó tìm được $\operatorname{Nil}_*(T) = J(T)$.
:::

::: solution exr:prsr-subdirect
Đặt $\varphi(r) = (r + P_1, \dots, r + P_n)$. Đây là một đồng cấu vành với hạt nhân $P_1 \cap \dots \cap P_n$. Theo @lem:prsr-minimal-exist, mỗi iđêan nguyên tố chứa một $P_i$ nào đó, nên hạt nhân là $\operatorname{Nil}_*(R)$, và nó bằng $0$ theo @prop:prsr-semiprime. Vậy $R \cong \varphi(R)$. Mỗi $R/P_i$ là một vành nguyên tố theo @prop:prsr-elements.
:::

::: solution exr:prsr-reduced-minimal
Trước hết, nếu $xy = 0$, thì $(yx)^2 = y (xy) x = 0$, nên $yx = 0$, và $(xry)^2 = xr (yx) ry = 0$, nên $xry = 0$ với mọi $r$.

Tiếp theo, nếu $s_1 s_2 \cdots s_k = 0$, thì $s_1 r_1 s_2 r_2 \cdots r_{k-1} s_k = 0$ với mọi $r_i$. Bằng quy nạp theo $j$, phần tử $s_1 r_1 \cdots r_{j-1} s_j \cdot s_{j+1} \cdots s_k$ bằng $0$: áp dụng bước thứ nhất cho $x = s_1 r_1 \cdots r_{j-1} s_j$ và $y = s_{j+1} \cdots s_k$ với $r = r_j$.

Cho $T$ là tập các tích $s_1 \cdots s_k$, $k \geq 1$, của các phần tử của $R \setminus P$. Giả sử $s_1 \cdots s_k = 0$. Vì $R \setminus P$ là một m-hệ, ta có thể chọn lần lượt $r_1, r_2, \dots$ sao cho $s_1 r_1 s_2 \notin P$, rồi $s_1 r_1 s_2 r_2 s_3 \notin P$, và cứ thế. Khi đó $s_1 r_1 \cdots r_{k-1} s_k \notin P$, nhưng phần tử này bằng $0$ theo bước thứ hai. Vậy $0 \notin T$.

$T$ đóng với phép nhân, nên nó là một m-hệ, và $1 \in T$. Theo @lem:prsr-avoid với $I = 0$, có một iđêan nguyên tố $Q$ với $Q \cap T = \emptyset$. Vì $R \setminus P \subseteq T$, ta được $Q \subseteq P$, và $Q = P$ vì $P$ tối tiểu. Vậy $P \cap T = \emptyset$: nếu $a, b \notin P$, thì $ab \in T$, nên $ab \notin P$. Do đó $R/P$ là một vành khác $0$ không có ước của không, tức là một miền.
:::

::: solution exr:prsr-lean
```lean
example {R : Type*} [Ring R] (P : TwoSidedIdeal R)
    (hP : ∀ a b : R, (∀ r : R, a * r * b ∈ P) → a ∈ P ∨ b ∈ P)
    (I J : TwoSidedIdeal R) (hIJ : ∀ x ∈ I, ∀ y ∈ J, x * y ∈ P) :
    (∀ x ∈ I, x ∈ P) ∨ (∀ y ∈ J, y ∈ P) := by
  by_contra h
  push_neg at h
  obtain ⟨⟨a, ha, haP⟩, ⟨b, hb, hbP⟩⟩ := h
  have key : ∀ r : R, a * r * b ∈ P := fun r => by
    rw [mul_assoc]
    exact hIJ a ha (r * b) (J.mul_mem_left r b hb)
  rcases hP a b key with h | h
  · exact haP h
  · exact hbP h
```

Chứng minh này đi theo các bước từ 2 sang 3 và từ 3 sang 1 trong @prop:prsr-elements: $r b$ thuộc $J$, nên $a r b = a (r b)$ là tích của một phần tử của $I$ và một phần tử của $J$.
:::
