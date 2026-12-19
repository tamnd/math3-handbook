---
title: Lời giải
source: content/A6-modules/08-tensor-algebras/solutions.md
source_hash: "8f16b3a1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:talg-tensor-algebra
1. $(x + y)^2 = xx + xy + yx + yy$, và $(x + y)^3$ là tổng của cả $8$ từ có độ dài $3$.
2. $T^3(\mathbb{Z}^3)$ có hạng $3^3 = 27$. Tổng có hạng $1 + 3 + 9 + 27 = 40$.
3. $F(yxy) = E_{21}E_{12}E_{21} = E_{22}E_{21} = E_{21}$, và $F((xy)^5) = E_{11}^5 = E_{11}$.
:::

::: answer chk:talg-symmetric
1. Hạng $4$: $x^3, x^2y, xy^2, y^3$. Hạng $10$: $x^3, y^3, z^3$, sáu đơn thức dạng như $x^2y$, và $xyz$.
2. $(x + y)^3 = x^3 + 3x^2y + 3xy^2 + y^3$. $8$ từ chia thành các lớp có cỡ $1, 3, 3, 1$.
3. Như trong @ex:talg-sym-z2, $\mathbb{Z}/3$ là cyclic, nên mỗi $x \otimes y - y \otimes x$ bằng $0$. Iđêan $I$ sinh bởi các phần tử này bằng $0$, và $S(\mathbb{Z}/3) \cong \mathbb{Z}[x]/(3x)$.
:::

::: answer chk:talg-exterior
1. $(e_1 + e_3) \wedge (e_2 - e_1) = e_{12} - e_{23} + e_{13}$, vì $e_3 \wedge e_2 = -e_{23}$ và $e_3 \wedge e_1 = -e_{13}$. Tiếp theo, $e_{13} \wedge e_2 = -e_{123}$, với cặp duy nhất $(3, 2)$.
2. $\binom{4}{2} = 6$. Phần chẵn có hạng $1 + 6 + 1 = 8$.
3. $\mathbb{Z}/6$ được sinh bởi một phần tử, nên $\Lambda^2(\mathbb{Z}/6) = 0$.
:::

::: answer chk:talg-determinants
1. Định thức thứ nhất là $-5 = 1$, nên nghịch đảo là ma trận phụ hợp $\begin{bmatrix} 1 & 4 \\ 3 & 1 \end{bmatrix}$. Định thức thứ hai là $3$, không phải phần tử khả nghịch.
2. $\chi_A(x) = \det \begin{bmatrix} x & -1 \\ -t & x \end{bmatrix} = x^2 - t$, và $A^2 = tI$.
3. $f(e_{i+1}) = e_i$, nên $f$ là toàn ánh, và $f(e_1) = 0$. Môđun này không hữu hạn sinh.
:::

::: answer chk:talg-fitting
1. $\operatorname{Fitt}_0 = (60)$, $\operatorname{Fitt}_1 = (2)$ và $\operatorname{Fitt}_2 = \mathbb{Z}$. Vậy $d_1 = 2$, $d_2 = 30$, và nhóm là $\mathbb{Z}/2 \oplus \mathbb{Z}/30$.
2. $\mathbb{Z}^2$: $0$, $0$, $\mathbb{Z}$. $\mathbb{Z} \oplus \mathbb{Z}/5$, với cột $(0, 5)$: $0$, $(5)$, $\mathbb{Z}$.
3. $R/(x^2)$: $(x^2)$ và $R$. $R/(x) \oplus R/(x)$: $(x^2)$, $(x)$ và $R$. Các iđêan $\operatorname{Fitt}_0$ trùng nhau, nhưng các linh hóa tử $(x^2)$ và $(x)$ thì không.
:::

::: answer chk:talg-clifford
1. $e_{12} e_{23} = e_1 e_2 e_2 e_3 = -e_{13}$. Với $e_{123}^2$, $N = 3$ và tích các $a_i$ là $-1$, nên $e_{123}^2 = 1$.
2. $(1 + e_1)^2 = 1 + 2e_1 + e_1^2 = 2(1 + e_1)$. Nó không khả nghịch, vì $(1 + e_1)(1 - e_1) = 1 - e_1^2 = 0$.
3. $q(e_1) = q(e_2) = 0$ và $B_q(e_1, e_2) = q(1, 1) = 1$. Vậy $e_1^2 = e_2^2 = 0$ và $e_1 e_2 + e_2 e_1 = 1$.
:::

## Bài tập

::: solution exr:talg-dimensions
1. $8$, $4$ và $0$.
2. $\binom{n+1}{2} + \binom{n}{2} = \frac{n(n+1) + n(n-1)}{2} = n^2$.
:::

::: solution exr:talg-wedge
$(e_1 + e_2) \wedge (e_1 - e_2) = -e_1 \wedge e_2 + e_2 \wedge e_1 = -2e_{12}$. Tiếp theo, $(e_1 + 2e_2) \wedge (3e_1 + 4e_2) = 4e_{12} + 6e_2 \wedge e_1 = -2e_{12}$. Cả hai hệ số đều là định thức của các ma trận tọa độ.
:::

::: solution exr:talg-fitting-z4
$\mathbb{Z}/4$ có ma trận $(4)$, nên $\operatorname{Fitt}_0 = (4)$ và $\operatorname{Fitt}_1 = \mathbb{Z}$. $\mathbb{Z}/2 \oplus \mathbb{Z}/2$ cho $(4)$, $(2)$ và $\mathbb{Z}$. $\mathbb{Z}$ cho $0$ và $\mathbb{Z}$. $\operatorname{Fitt}_1$ phân biệt được hai môđun đầu.
:::

::: solution exr:talg-wedge-z2z2
1. $\Lambda^2(M)$ được sinh bởi các $e_i \wedge e_j$. Ở đây $e_1 \wedge e_1 = e_2 \wedge e_2 = 0$ và $e_2 \wedge e_1 = -e_1 \wedge e_2$. Một tích của ba phần tử sinh lặp lại một phần tử, nên nó bằng $0$.
2. Thay đổi $a$ một lượng $2$ làm $ad - bc$ thay đổi một lượng $2d$, nên ánh xạ xác định tốt modulo $2$, và tương tự với $b$, $c$ và $d$. Nó song tuyến tính, và giá trị của nó tại $(x, x)$ bằng $0$. Vậy nó cho một ánh xạ tuyến tính $L: \Lambda^2(M) \to \mathbb{Z}/2$ với $L(e_1 \wedge e_2) = 1$. Ngoài ra $2(e_1 \wedge e_2) = (2e_1) \wedge e_2 = 0$. Vậy $\Lambda^2(M) \cong \mathbb{Z}/2$.
3. Lại có $e_1 \wedge e_2$ sinh, và $4(e_1 \wedge e_2) = 6(e_1 \wedge e_2) = 0$, nên $2(e_1 \wedge e_2) = 0$. Ánh xạ $ad - bc$ modulo $2$ xác định tốt, vì $4$ và $6$ chẵn. Nó gửi $e_1 \wedge e_2$ tới $1$.
:::

::: solution exr:talg-sym-sum
Các phép bao hàm cho $S(M), S(N) \to S(M \oplus N)$ (@thm:talg-polynomials), và @thm:tnsm-algebra cho $\Phi(a \otimes b) = ab$. Ngược lại, $(x, y) \mapsto x \otimes 1 + 1 \otimes y$ mở rộng thành $\Psi$. Cả hai hợp thành đều giữ cố định các phần tử sinh. Với $M = N = R$ đây là @ex:tnsm-polynomials.
:::

::: solution exr:talg-det-z6
1. Đây là ma trận của @ex:talg-adjugate-zt tại $t = 1$. Vậy $\det A = 2$ và $\operatorname{adj}(A) = \begin{bmatrix} 1 & 5 & 1 \\ 1 & 1 & 5 \\ 5 & 1 & 1 \end{bmatrix}$ modulo $6$. Vì $2$ không phải là phần tử khả nghịch của $\mathbb{Z}/6$, $A$ không khả nghịch (@prop:talg-det-unit).
2. $A \cdot 3\operatorname{adj}(A) = 6I = 0$. Cột thứ nhất của $3\operatorname{adj}(A)$ là $v = (3, 3, 3)$, và $Av = (6, 6, 6) = 0$.
3. Trên $\mathbb{Z}/5$ và trên $\mathbb{Z}/9$, $2$ là phần tử khả nghịch, nên $A$ khả nghịch trên cả hai.
:::

::: solution exr:talg-clifford-split
1. $T(\mathbb{R}) = \mathbb{R}[x]$, và $J_q$ được sinh bởi các phần tử $a^2x^2 - a^2$, nên $J_q = (x^2 - 1)$.
2. $f(a) = (a, -a)$ thỏa $f(a)^2 = q(a) \cdot 1$, nên nó mở rộng thành $\Phi$, một toàn ánh giữa hai không gian số chiều $2$. Các lũy đẳng là $(1 \pm e)/2$.
:::

::: solution exr:talg-presented-symmetric
Cho $\pi: R^n \to M$ gửi $e_i$ tới phần tử sinh thứ $i$. Theo @thm:talg-polynomials nó cho $R[x_1, \dots, x_n] \to S(M)$, ánh xạ này linh hóa mỗi $\ell_j$, nên nó cho $\Phi: R[x]/J \to S(M)$. Ngược lại, $\pi(v) \mapsto \sum_i v_i x_i + J$ xác định tốt, nên nó mở rộng thành $\Psi$. Cả hai hợp thành đều giữ cố định các phần tử sinh. Với $\mathbb{Z}/2$ ta được $\mathbb{Z}[x]/(2x)$. Với $\mathbb{Z} \oplus \mathbb{Z}/3$, với cột $(0, 3)$, ta được $\mathbb{Z}[x_1, x_2]/(3x_2)$.
:::

::: solution exr:talg-fitting-generators
1. Giả sử $2a + xb = 0$. Khi đó $x$ chia hết $2a$, và $x$ nguyên tố trong miền phân tích duy nhất $\mathbb{Z}[x]$, nên $a = xg$. Khi đó $b = -2g$, và $(a, b) = -g(-x, 2)$.
2. Với cột $(-x, 2)$: $0$, $(2, x)$ và $R$. Vì $R/(2, x) \cong \mathbb{Z}/2$, ta có $\operatorname{Fitt}_1(I) \neq R$, và $I$ cần hai phần tử sinh.
3. $R/I$ có một phần tử sinh và ma trận $\begin{bmatrix} 2 & x \end{bmatrix}$. Vậy $\operatorname{Fitt}_0 = (2, x)$ và $\operatorname{Fitt}_1 = R$.
:::

::: solution exr:talg-cayley-hamilton-two
1. $A^2 = \begin{bmatrix} a^2 + bc & ab + bd \\ ca + dc & cb + d^2 \end{bmatrix}$ và $(a + d)A = \begin{bmatrix} a^2 + ad & ab + bd \\ ac + cd & ad + d^2 \end{bmatrix}$. Hiệu của chúng là $(bc - ad)I$.
2. Từ $\chi_A(A) = 0$, $A(A^{n-1} + c_{n-1}A^{n-2} + \dots + c_1 I) = -c_0 I$. Ở đây $c_0 = \chi_A(0) = \det(-A) = (-1)^n \det A$ là phần tử khả nghịch. Vậy $A^{-1} = -c_0^{-1}(A^{n-1} + c_{n-1}A^{n-2} + \dots + c_1 I)$.
:::

::: solution exr:talg-even-clifford
1. Theo @eq:talg-blade, $e_S e_T$ là một bội của $e_{S \triangle T}$, và $|S \triangle T| = |S| + |T| - 2|S \cap T|$. Có $2^{n-1}$ tập con chẵn, vì $(1 + 1)^n + (1 - 1)^n$ bằng hai lần số đó.
2. Cơ sở là $1, e_{12}$, với $e_{12}^2 = -1$. Vậy $a + b e_{12} \mapsto a + bi$ là một đẳng cấu lên $\mathbb{C}$.
:::

::: solution exr:talg-compute
1. Bảng có $e_S e_T = \pm e_{S \triangle T}$ trong mỗi ô, với dấu của @eq:talg-blade, trong đó mỗi $a_i = -1$.
2. Chương trình xác nhận rằng $e_S w = w e_S$ với cả $8$ lưỡi, rằng $w^2 = 1$, và rằng $u^2 = (1 + 2w + w^2)/4 = u$. `TestCliffordThree` kiểm tra các sự kiện này.
3. Các phần tử của ma trận cho $\operatorname{Fitt}_1 = (2)$. Các định thức con là $-8$, $48$ và $32$, nên $\operatorname{Fitt}_0 = (8)$. Vậy $d_1 = 2$, $d_2 = 4$, và nhóm là $\mathbb{Z}/2 \oplus \mathbb{Z}/4$.
:::

::: solution exr:talg-lean
Lấy `ι_sq_zero` cho $u + v$, rồi khai triển bình phương. Hai trong bốn số hạng là bình phương, nên chúng triệt tiêu. Phần còn lại nói rằng $uv + vu = 0$.

```lean
example (u v : Fin 3 → ℚ) :
    ExteriorAlgebra.ι ℚ u * ExteriorAlgebra.ι ℚ v =
      -(ExteriorAlgebra.ι ℚ v * ExteriorAlgebra.ι ℚ u) := by
  have h := ExteriorAlgebra.ι_sq_zero (R := ℚ) (u + v)
  rw [map_add, add_mul, mul_add, mul_add, ExteriorAlgebra.ι_sq_zero,
    ExteriorAlgebra.ι_sq_zero, zero_add, add_zero] at h
  exact eq_neg_of_add_eq_zero_left h
```
:::

::: solution exr:talg-annihilator-power
1. Bao hàm thứ hai là @prop:talg-fitting-annihilator. Với $a_i \in \operatorname{Ann}(M)$, các cột của $\operatorname{diag}(a_1, \dots, a_n)$ là các quan hệ, nên $a_1 \cdots a_n \in \operatorname{Fitt}_0(M)$.
2. $\operatorname{Ann}(M) = (2)$, $\operatorname{Ann}(M)^2 = (4)$ và $\operatorname{Fitt}_0(M) = (4)$. Bao hàm thứ nhất là một đẳng thức, còn bao hàm thứ hai thì không.
3. Một iđêan nguyên tố chứa $\operatorname{Ann}(M)^n$ thì chứa $\operatorname{Ann}(M)$. Dùng phần 1.
:::

::: solution exr:talg-block-det
Theo phép chuyển: trên $\mathbb{Q}$ với $\det A \neq 0$,
$$ \begin{bmatrix} A & B \\ 0 & D \end{bmatrix} = \begin{bmatrix} A & 0 \\ 0 & I \end{bmatrix} \begin{bmatrix} I & A^{-1}B \\ 0 & D \end{bmatrix} , $$
và quy tắc tích (@thm:det-product) áp dụng được. Khai triển theo các cột cuối của thừa số thứ nhất cho $\det A$, và khai triển theo các cột đầu của thừa số thứ hai cho $\det D$. Vậy $g = \det \begin{bmatrix} X & Y \\ 0 & Z \end{bmatrix} - \det X \det Z$, một đa thức theo các phần tử biến của ma trận, triệt tiêu tại mọi điểm nguyên với $\det X \neq 0$. Khi đó $g \cdot \det X$ triệt tiêu tại mọi điểm nguyên, nên nó bằng $0$. Vành đa thức là một miền nguyên, nên $g = 0$.

Theo @eq:talg-det-top: với ma trận khối $N$, $Ne_1 \wedge \dots \wedge Ne_p = \det A \, e_{1 \dots p}$. Với $j > p$, $Ne_j$ là một cột của $D$ ở $s$ vị trí cuối cộng với một vectơ trong không gian sinh bởi $e_1, \dots, e_p$, vectơ này bị triệt tiêu trong tích ngoài với $e_{1 \dots p}$. Phần còn lại là $\det A \det D\, e_{1 \dots p+s}$.
:::

::: solution exr:talg-wedge-rank
Theo @thm:talg-exterior-basis, $\Lambda^n(R^m)$ tự do hạng $\binom{m}{n}$, hạng này bằng $0$ khi $n > m$ và bằng $1$ khi $n = m$.

1. Một đẳng cấu $R^m \to R^n$ cho $\Lambda^n(R^m) \cong \Lambda^n(R^n) \cong R \neq 0$. Vậy $n \leq m$, và do tính đối xứng $m \leq n$.
2. Giả sử $g$ là toàn ánh. Mỗi $y_1 \wedge \dots \wedge y_n$ bằng $\Lambda^n(g)(x_1 \wedge \dots \wedge x_n)$ với các $x_i$ nào đó thỏa $g(x_i) = y_i$, nên $\Lambda^n(g)$ là toàn ánh lên $\Lambda^n(R^n) \cong R \neq 0$. Vậy $\Lambda^n(R^m) \neq 0$, và $m \geq n$.
:::

::: solution exr:talg-clifford1878
1. Một phần tử sinh $e_i$ đi qua hai thừa số còn lại của $e_{123}$, nên $e_i w = w e_i$, và $w$ nằm trong tâm. Theo @eq:talg-blade, $w^2 = (-1)^3(-1)^3 = 1$. Khi đó $u_\pm^2 = (1 \pm 2w + 1)/4 = u_\pm$, $u_+ + u_- = 1$ và $u_+ u_- = (1 - w^2)/4 = 0$.
2. $i^2 = e_{23}^2 = -1$, $j^2 = e_{13}^2 = -1$ và $k^2 = -1$. Ngoài ra $ij = e_2 e_3 e_3 e_1 = -e_2 e_1 = e_{12} = k$, nên $ijk = k^2 = -1$. Các quy tắc này cho @eq:rng-hamilton-rules. Vậy $a + bi + cj + dk \mapsto a + be_{23} + ce_3e_1 + de_{12}$ là một đồng cấu $\mathbb{H} \to C^0$. Nó là song ánh, vì $1, e_{23}, e_{13}, e_{12}$ là một cơ sở của $C^0$.
3. Vì các $u_\pm$ là các lũy đẳng nằm trong tâm với $u_+ + u_- = 1$, ánh xạ là một đẳng cấu đại số. Các lưỡi lẻ bằng $\pm$ các lưỡi chẵn nhân với $w$, và $wu_\pm = \pm u_\pm$, nên $x \mapsto xu_\pm$ gửi $C^0$ lên $Cu_\pm$. Các số chiều không vượt quá $4$ và có tổng bằng $8$, nên $C^0 \cong Cu_\pm$ và $C \cong \mathbb{H} \times \mathbb{H}$.
:::

::: solution exr:talg-fitting1936
1. Với các phần tử sinh $(1, 0)$ và $(0, 1)$, một quan hệ là $(0, b)$ với $b \in (x, y)$. Vậy các quan hệ được sinh bởi $(0, x)$ và $(0, y)$. Định thức con cỡ $2 \times 2$ bằng $0$, nên $\operatorname{Fitt}_0 = 0$, $\operatorname{Fitt}_1 = (x, y)$ và $\operatorname{Fitt}_2 = R$.
2. Đây là các iđêan của @ex:talg-fitting-xy. Trong $R \oplus R/(x, y)$, phần tử $(0, 1) \neq 0$ thỏa $x \cdot (0, 1) = 0$. Trong iđêan $(x, y)$ của miền nguyên $R$, $x$ không linh hóa phần tử nào ngoài $0$. Vậy hai môđun không đẳng cấu.
3. Theo @thm:snf-structure, $M \cong R/(d_1) \oplus \dots \oplus R/(d_n)$ với $d_1 \mid \dots \mid d_n$, trong đó cho phép $d_i = 1$ và $d_i = 0$. Dùng cùng một $n$ cho cả hai môđun, với các $d_i = 1$ thêm vào. Theo @eq:talg-fitting-pid các iđêan xác định các tích $d_1 \cdots d_r$ sai khác phần tử khả nghịch. Các $d_i$ bằng không đứng cuối, nên số lượng của chúng là $n$ trừ đi $r$ lớn nhất với $d_1 \cdots d_r \neq 0$. Các $d_r$ khác không là thương của các tích này.
:::
