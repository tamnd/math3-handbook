---
title: Lời giải
source: content/A6-modules/10-semisimple-modules/solutions.md
source_hash: "ba0da700"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ssm-simple
1. $\mathbb{Z}/6$ không đơn, vì $(2)$ là một môđun con. $\mathbb{Q}[x]/(x^2 - 2)$ đơn, vì $x^2 - 2$ bất khả quy trên $\mathbb{Q}$. $\mathbb{C}[x]/(x^2 + 1)$ không đơn, vì $x^2 + 1 = (x - i)(x + i)$ và $(x - i)/(x^2 + 1)$ là một môđun con thực sự khác $0$.
2. Không. Một ma trận tam giác trên biến $e_1$ thành một bội của $e_1$, nên đường thẳng $k e_1$ là một môđun con.
3. $\operatorname{Ann}(e_2)$ là tập các ma trận có cột thứ hai bằng $0$. Ánh xạ $A \mapsto A e_2$ biến $M_2(k)$ toàn ánh lên môđun đơn $k^2$, nên hạt nhân của nó là một iđêan trái tối đại.
:::

::: answer chk:ssm-schur
1. Ảnh của một ánh xạ $\mathbb{Z}/p \to \mathbb{Z}/q$ có cấp chia hết cả $p$ và $q$, nên ánh xạ đó bằng $0$. $\operatorname{End}_{\mathbb{Z}}(\mathbb{Z}/p) \cong \mathbb{Z}/p$, một trường.
2. Môđun này là trường $\mathbb{Q}(\sqrt 2)$, và một ánh xạ $\mathbb{Q}[x]$-tuyến tính giao hoán với $\sqrt 2$, tức là tác động của $x$. Vậy nó là phép nhân với một phần tử của $\mathbb{Q}(\sqrt 2)$, và vành đó là $\mathbb{Q}(\sqrt 2)$.
3. $S \cong \mathbb{C}[x]/(p)$ với $p$ bất khả quy, nên $p = x - \lambda$. Khi đó $x$ tác động trên $S$ như $\lambda$.
:::

::: answer chk:ssm-semisimple
1. $\mathbb{Z}/30 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/3 \oplus \mathbb{Z}/5$ là nửa đơn. $\mathbb{Z}/12$ thì không, vì môđun con $(3) \cong \mathbb{Z}/4$ của nó không nửa đơn (@prop:ssm-sub-quotient).
2. $0 \oplus \mathbb{Z}/2$ và đường chéo $\{(0, 0), (1, 1)\}$.
3. Không. Một nhóm con đơn có cấp nguyên tố, và $\mathbb{Q}$ không có phần tử cấp hữu hạn nào khác $0$. Vậy $\mathbb{Q} \neq 0$ không là tổng của các môđun con đơn.
:::

::: answer chk:ssm-operators
1. Có. Các trị riêng $1$ và $2$ phân biệt, nên $m_A = (x - 1)(x - 2)$ không có nhân tử bình phương.
2. $m_N = x^m$ với một $m$ nào đó, và $m \geq 2$ vì $N \neq 0$. Vậy $m_N$ có nhân tử bình phương, và @thm:ssm-operator áp dụng được.
3. Có. $m_A$ chia hết $x^2 + 1$, đa thức bất khả quy trên $\mathbb{R}$. Vậy $m_A = x^2 + 1$, không có nhân tử bình phương.
:::

::: answer chk:ssm-cyclic
1. $\mathbb{C}[C_3] \cong \mathbb{C}^3$ và $\mathbb{Q}[C_3] \cong \mathbb{Q} \times \mathbb{Q}(\omega)$, với $\omega$ là một căn bậc ba nguyên thủy của $1$.
2. $\mathbb{F}_3[C_3]$ không nửa đơn, vì $3$ chia hết $3$. $\mathbb{F}_2[C_3] \cong \mathbb{F}_2 \times \mathbb{F}_4$ là nửa đơn.
3. Các ước của $8$ là $1, 2, 4, 8$, nên các số chiều là $\varphi(d) = 1, 1, 2, 4$.
:::

::: answer chk:ssm-isotypic
1. Các thành phần là $\mathbb{Z}/2 \oplus \mathbb{Z}/2 \oplus 0$ và $0 \oplus 0 \oplus \mathbb{Z}/3$. Vành các tự đồng cấu là $M_2(\mathbb{F}_2) \times \mathbb{F}_3$.
2. $\operatorname{soc}(\mathbb{Z}/100) = (10)$, có cấp $10$. $\operatorname{soc}(\mathbb{Z}/4 \oplus \mathbb{Z}/2) = (2) \oplus \mathbb{Z}/2$, có cấp $4$.
3. $3^2 + 1^2 = 10$.
:::

::: answer chk:ssm-rings
1. $\mathbb{Z}/30 \cong \mathbb{F}_2 \times \mathbb{F}_3 \times \mathbb{F}_5$ là nửa đơn. $\mathbb{Z}/12$ thì không, vì các iđêan của nó là các nhóm con của nó, và $\mathbb{Z}/12$ không là một $\mathbb{Z}$-môđun nửa đơn.
2. Có hai: $\mathbb{C}^2$, trên đó nhân tử $\mathbb{C}$ tác động như $0$, và $\mathbb{C}$, trên đó $M_2(\mathbb{C})$ tác động như $0$.
3. Với một đường thẳng $W \subseteq k^2$, các ma trận có các hàng nằm trong $W$ lập thành một iđêan trái $L_W \cong k^2$, iđêan này đơn. Đây là các iđêan trái đơn. Khi đó $M_2(k) = L_{k(1,0)} \oplus L_{k(0,1)} = L_{k(1,0)} \oplus L_{k(1,1)}$.
:::

## Bài tập

::: solution exr:ssm-z12
1. $\mathbb{Z}/12 \cong \mathbb{Z}/4 \oplus \mathbb{Z}/3$. Nhóm $\mathbb{Z}/4$ có duy nhất một nhóm con tối tiểu, là $(2)$. Hai hạng tử khác $0$ đều sẽ chứa nó, nên chúng không thể giao nhau tại $0$.
2. Nó không nửa đơn, vì $\mathbb{Z}/4$ không nửa đơn. Đế là $(2)$, theo @prop:ssm-socle-zn. Một phần bù của $(6)$ có cấp $6$, và nhóm con duy nhất có cấp $6$ là $(2)$, nhóm này chứa $(6)$.
3. Chúng là $\mathbb{Z}/12$ chia cho các iđêan tối đại $(2)$ và $(3)$ của nó (@prop:ssm-simple-cyclic), tức là $\mathbb{Z}/2$ và $\mathbb{Z}/3$.
:::

::: solution exr:ssm-char2
Khi $\operatorname{char} k \neq 2$, các nhân tử $x - 1$ và $x + 1$ phân biệt, và @thm:rcrt-crt cho $M \cong k[x]/(x - 1) \oplus k[x]/(x + 1)$. Các hạng tử là các đường thẳng sinh bởi $x + 1$ và $x - 1$ trong $M$. Khi $\operatorname{char} k = 2$, $x^2 - 1 = (x + 1)^2$ có nhân tử bình phương, nên $M$ không nửa đơn theo @thm:ssm-operator.
:::

::: solution exr:ssm-z36
$\operatorname{soc}(\mathbb{Z}/36) = (6) = (18) \oplus (12)$, với các thành phần có cấp $2$ và $3$. $\operatorname{soc}(\mathbb{Z}/6 \oplus \mathbb{Z}/36) = \mathbb{Z}/6 \oplus (6)$. Các thành phần của nó là $(3) \oplus (18) \cong (\mathbb{Z}/2)^2$ và $(2) \oplus (12) \cong (\mathbb{Z}/3)^2$.
:::

::: solution exr:ssm-which-simple
1. $\mathbb{Q}$ trên $\mathbb{Z}$ không đơn, vì $\mathbb{Z} \subset \mathbb{Q}$. Trên $\mathbb{Q}$ nó đơn, với vành các tự đồng cấu là $\mathbb{Q}$.
2. Trên $k(t)$ nó đơn, với vành các tự đồng cấu là $k(t)$. Trên $k[t]$ thì không, vì $k[t] \subset k(t)$.
3. $x$ thỏa mãn $x^2 - x + 1 = 0$, phương trình không có nghiệm thực. Vậy môđun này là $\mathbb{R}[x]/(x^2 - x + 1) \cong \mathbb{C}$, môđun đơn, với vành các tự đồng cấu là $\mathbb{C}$.
:::

::: solution exr:ssm-quaternion-matrix
1. $\mathbb{H}^2$ đơn theo @prop:ssm-matrix-simple, và số chiều thực của nó là $8$.
2. Theo @ex:ssm-end-column, các tự đồng cấu là các phép nhân bên phải với các phần tử của $\mathbb{H}$, nên vành đó là $\mathbb{H}^{\mathrm{op}}$. Ánh xạ $q \mapsto \bar q$ đảo thứ tự của các tích, nên $\mathbb{H}^{\mathrm{op}} \cong \mathbb{H}$.
3. $\dim_{\mathbb{R}} R = 16$, và ${}_R R = C_1 \oplus C_2$ với $C_j \cong \mathbb{H}^2$. Vậy có $2$ bản sao.
:::

::: solution exr:ssm-q-c4
1. $x^4 - 1 = (x - 1)(x + 1)(x^2 + 1)$, nên $\mathbb{Q}[C_4] \cong \mathbb{Q} \times \mathbb{Q} \times \mathbb{Q}(i)$, với các số chiều $1, 1, 2$.
2. $x^2 + 1$ không có nghiệm theo modulo $3$, nên $\mathbb{F}_3[C_4] \cong \mathbb{F}_3^2 \times \mathbb{F}_9$. Theo modulo $5$, $x^4 - 1$ có bốn nghiệm $1, 2, 3, 4$, nên $\mathbb{F}_5[C_4] \cong \mathbb{F}_5^4$.
3. Trong đặc số $2$, $x^4 - 1 = (x + 1)^4$. Theo @prop:ssm-socle-zn, đế là đường thẳng sinh bởi $(x + 1)^3$.
:::

::: solution exr:ssm-f2-dim3
Một môđun nửa đơn là tổng của các $\mathbb{F}_2[x]/(p)$ với $p$ bất khả quy, và các hạng tử là duy nhất sai khác một đẳng cấu (@thm:flen-krull-schmidt). Các đa thức bất khả quy $p$ có bậc không quá $3$ là $x$, $x + 1$, $x^2 + x + 1$, $x^3 + x + 1$ và $x^3 + x^2 + 1$. Có $3$ dạng bậc, $1 + 1 + 1$, $1 + 2$ và $3$, và chúng cho $4 + 2 + 2 = 8$ cách chọn đa thức:

1. ba đa thức bậc $1$: $\operatorname{diag}(0,0,0)$, $\operatorname{diag}(0,0,1)$, $\operatorname{diag}(0,1,1)$, $\operatorname{diag}(1,1,1)$;
2. một đa thức bậc $1$ và một đa thức bậc $2$: $\operatorname{diag}(0, C)$ và $\operatorname{diag}(1, C)$, với $C$ là ma trận đồng hành của $x^2 + x + 1$;
3. một đa thức bậc $3$: các ma trận đồng hành của $x^3 + x + 1$ và $x^3 + x^2 + 1$.
:::

::: solution exr:ssm-no-nilpotent-ideal
1. Cho $x \in I$. Khi đó $x = xe + xf$, với $x - xe \in I$ và $xf \in J$. Vậy $xf \in I \cap J = 0$, và $x = xe$. Với $x = e$, điều này cho $e^2 = e$, và $I = Ie \subseteq Re \subseteq I$.
2. Nếu $I = Re$ và $I^n = 0$, thì $e = e^n \in I^n = 0$, nên $I = 0$.
3. Trong $T_2(k)$, đường thẳng $kE_{12}$ là một iđêan trái có bình phương bằng $0$. Trong $\mathbb{Z}/8$, iđêan $(2)$ có lập phương bằng $0$.
:::

::: solution exr:ssm-submodules-count
1. Các môđun con là các không gian con trên $\mathbb{F}_p$: $0$, toàn bộ môđun, và $(p^2 - 1)/(p - 1) = p + 1$ đường thẳng.
2. $\mathbb{Q}[C_6] \cong S_1 \oplus S_2 \oplus S_3 \oplus S_4$ với bốn hạng tử đơn, không có hai hạng tử nào đẳng cấu, vì các linh hóa tử $(\Phi_d)$ của chúng khác nhau. Một môđun con $N$ là nửa đơn theo @prop:ssm-sub-quotient. Theo @prop:ssm-isotypic, $N$ là tổng của các thành phần đẳng hình của nó, và mỗi $N_S$ nằm trong thành phần ứng với $S$ của $\mathbb{Q}[C_6]$, tức là một $S_i$. Vì $S_i$ đơn, $N_S$ là $0$ hoặc $S_i$. Vậy $N$ là tổng của một tập con các $S_i$, và điều đó cho $2^4 = 16$. Vành này giao hoán, nên mỗi môđun con là một iđêan.
:::

::: solution exr:ssm-multiplicities
$M \cong (\mathbb{Z}/2)^2 \oplus (\mathbb{Z}/3)^2 \oplus (\mathbb{Z}/5)^2$, vì $\mathbb{Z}/6 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/3$, và tương tự cho các hạng tử khác. Các thành phần đẳng hình là các nhóm con gồm các phần tử có cấp chia hết $2$, $3$ và $5$, mỗi thành phần có bội $2$. Các $v$ với $2v = 0$ là $(3a, 5b, 0)$, gồm bốn phần tử, tức là $(\mathbb{Z}/2)^2$, có số chiều $2$ trên $\mathbb{F}_2$. Theo @thm:ssm-end-isotypic, $\operatorname{End}(M) \cong M_2(\mathbb{F}_2) \times M_2(\mathbb{F}_3) \times M_2(\mathbb{F}_5)$, có cấp $2^4 \cdot 3^4 \cdot 5^4 = 810000$.
:::

::: solution exr:ssm-real-blocks
1. $A = \operatorname{diag}(J, J, 1)$ với $J = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$.
2. $S_1$ và $S_2$ đơn và không đẳng cấu, $\operatorname{End}(S_1) \cong \mathbb{C}$ theo @sec:ssm-schur, và $\operatorname{End}(S_2) = \mathbb{R}$. Vậy @thm:ssm-end-isotypic cho $M_2(\mathbb{C}) \times \mathbb{R}$, có số chiều thực $8 + 1 = 9$. Các ma trận giao hoán với $A$ là các ánh xạ $\mathbb{R}[x]$-tuyến tính của $M$, nên chúng lập thành một không gian có số chiều $9$.
3. Chúng là $\operatorname{diag}(B, c)$ với $c \in \mathbb{R}$ và $B$ là một ma trận $4 \times 4$ gồm bốn khối $2 \times 2$ dạng $aI + bJ$.
:::

::: solution exr:ssm-c2xc2
1. Trong $\mathbb{F}_3$, $2$ là phần tử khả nghịch. Với $s = \pm 1$, $u_s = (1 + sa)/2$ thỏa mãn $u_s^2 = u_s$, $u_1 + u_{-1} = 1$ và $u_1 u_{-1} = 0$. Điều tương tự đúng cho $v_t = (1 + tb)/2$. Vậy bốn tích $u_s v_t = (1 + sa)(1 + tb)/4$ là các phần tử lũy đẳng có tổng bằng $1$ và tích từng đôi bằng $0$. Mỗi $u_s v_t$ sinh ra một đường thẳng trên đó $a$ tác động như $s$ và $b$ như $t$. Vậy $\mathbb{F}_3[G] \cong \mathbb{F}_3^4$.
2. Cho $S$ là một môđun con đơn. Vì $(1 + a)^2 = 0$, hạt nhân của $1 + a$ trên $S$ là một môđun con khác $0$, nên nó bằng $S$. Điều tương tự đúng cho $1 + b$. Vậy $S$ nằm trong tập các vectơ bất động của $G$, tập này là đường thẳng sinh bởi $1 + a + b + ab = (1 + a)(1 + b)$. Đường thẳng này là đế. Nó không phải toàn bộ $\mathbb{F}_2[G]$, nên $\mathbb{F}_2[G]$ không nửa đơn.
:::

::: solution exr:ssm-socle-essential
Môđun con $N \neq 0$ có độ dài hữu hạn, nên một môđun con khác $0$ của $N$ có độ dài nhỏ nhất là môđun đơn. Nó nằm trong $N \cap \operatorname{soc}(M)$. Nếu $f$ đơn ánh trên đế và $\ker f \neq 0$, thì $\ker f$ giao với đế theo một môđun con khác $0$, mâu thuẫn. $\mathbb{Z}$-môđun $\mathbb{Z}$ có đế bằng $0$, vì mỗi nhóm con $n\mathbb{Z} \neq 0$ chứa $2n\mathbb{Z}$.
:::

::: solution exr:ssm-tensor-split
Theo @prop:tnsm-cc, $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C} \cong \mathbb{C} \times \mathbb{C}$. Tích của hai trường là tổng của hai iđêan đơn, nên nó nửa đơn. Các môđun đơn của nó là $\mathbb{C}$ với nhân tử thứ nhất tác động và $\mathbb{C}$ với nhân tử thứ hai tác động. Đại số $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{R}[x]/(x^2)$ là $\mathbb{C}[x]/(x^2)$, vì $1, x$ là một cơ sở. Iđêan thực sự khác $0$ duy nhất của nó là $(x)$, iđêan này không có phần bù. Vậy nó không nửa đơn.
:::

::: solution exr:ssm-schur1905
1. $\rho(h) \bar X \rho(h)^{-1} = \sum_g \rho(hg) X \rho(hg)^{-1} = \bar X$, vì $hg$ chạy khắp $G$.
2. Vậy $\bar X$ là $\mathbb{C}[G]$-tuyến tính trên môđun đơn $\mathbb{C}^n$, và @prop:ssm-schur-closed cho $\bar X = cI$. Mỗi số hạng có vết $\operatorname{tr} X$, nên $cn = |G| \operatorname{tr} X$.
3. Ở đây $n = 1$ và mỗi số hạng là $X$, nên $\bar X = 4X = (4 \operatorname{tr} X / 1) I$.
:::

::: solution exr:ssm-maschke1899
1. Với $h \in G$, $h \bar\pi h^{-1} = \frac{1}{|G|} \sum_g (hg) \pi (hg)^{-1} = \bar\pi$, nên $\bar\pi$ là $k[G]$-tuyến tính. Mỗi số hạng biến $V$ vào $gW = W$. Với $w \in W$, $g^{-1} w \in W$, nên $g \pi g^{-1} w = w$, và $\bar\pi w = w$.
2. Vậy $\bar\pi^2 = \bar\pi$ với ảnh $W$. Khi đó $V = W \oplus \ker \bar\pi$, và hạt nhân là một môđun con. Mỗi môđun con có một phần bù, và @thm:ssm-equivalent áp dụng được.
3. Ở đây $1/|G| = 1/2$ không tồn tại. Tổng $\pi + g \pi g^{-1}$ biến $1 + g$ thành $2(1 + g) = 0$, nên nó không là một phép chiếu lên $W$.
:::

::: solution exr:ssm-compute
1. Các số chiều là $\varphi(d)$ với các ước $d$ của $n$, mỗi ước cho một số chiều. Ví dụ, $n = 12$ cho $1, 1, 2, 2, 2, 4$.
2. Với $n = 1, 3, 5, \dots, 21$, các số đó là $1, 2, 2, 3, 3, 2, 2, 5, 3, 2, 6$. Số này bằng $2$ khi $n = 3, 5, 11, 13, 19$. Đó là các số nguyên tố $n$ mà $2$ có cấp $n - 1$ theo modulo $n$.
3. Mười hai trong mười sáu ma trận cho một $V_A$ nửa đơn. Bốn ngoại lệ là $\begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, $\begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}$, $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ và $\begin{bmatrix} 1 & 0 \\ 1 & 1 \end{bmatrix}$.
:::

::: solution exr:ssm-lean
Đây là `LinearMap.bijective_of_ne_zero` trong Mathlib.

```lean
example {R M N : Type*} [Ring R] [AddCommGroup M] [Module R M] [AddCommGroup N] [Module R N]
    [IsSimpleModule R M] [IsSimpleModule R N] (f : M →ₗ[R] N) (h : f ≠ 0) :
    Function.Bijective f :=
  LinearMap.bijective_of_ne_zero h
```
:::
