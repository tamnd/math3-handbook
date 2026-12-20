---
title: Bài tập
source: content/A6-modules/11-artin-wedderburn/exercises.md
source_hash: "d6f0c431"
translator: agent
reviewed_by: ""
---

::: exercise exr:artw-q-m2q {level=1}
Cho $R = \mathbb{Q} \times M_2(\mathbb{Q})$.

1. Tìm các $R$-môđun đơn sai khác một đẳng cấu, và vành tự đồng cấu của mỗi môđun.
2. Viết ${}_R R$ thành tổng trực tiếp của các môđun đơn, và kiểm tra số chiều trên $\mathbb{Q}$.
:::

::: exercise exr:artw-m3h {level=1}
Cho $R = M_3(\mathbb{H})$. Tìm $\dim_{\mathbb{R}} R$, $R$-môđun đơn $S$ và $\dim_{\mathbb{R}} S$. Chứng minh rằng $\operatorname{End}_R(S) \cong \mathbb{H}$, và tìm số bản sao của $S$ trong ${}_R R$.
:::

::: exercise exr:artw-c-c4 {level=1}
Chứng minh rằng $\mathbb{C}[C_4] \cong \mathbb{C}^4$, với $C_4 = \langle x \rangle$. Tìm lũy đẳng nguyên thủy $e$ với $xe = ie$.
:::

::: exercise exr:artw-which-simple {level=1}
Hãy xác định vành nào là đơn, và vành nào là nửa đơn: $M_3(\mathbb{F}_5)$, $\mathbb{Z}/7 \times \mathbb{Z}/7$, $\mathbb{H}$, các ma trận tam giác trên $T_2(\mathbb{Q})$, đại số Weyl $A_1(\mathbb{Q})$, và $\mathbb{Z}$.
:::

::: exercise exr:artw-m2z-ideals {level=2}
1. Tìm iđêan hai phía của $M_2(\mathbb{Z})$ sinh bởi $\begin{bmatrix} 4 & 6 \\ 0 & 10 \end{bmatrix}$.
2. Cho $L$ là tập các ma trận nguyên có các hàng nằm trong $\mathbb{Z}(1, 2)$. Chứng minh rằng $L$ là một iđêan trái và không phải là iđêan hai phía.
3. Chứng minh rằng $M_2(\mathbb{Z})/M_2(n\mathbb{Z}) \cong M_2(\mathbb{Z}/n)$, và tìm các $n$ để nó là một vành đơn.
:::

::: exercise exr:artw-r-c3 {level=2}
Cho $C_3 = \langle x \rangle$. Chứng minh rằng $\mathbb{R}[C_3] \cong \mathbb{R} \times \mathbb{C}$, với hai lũy đẳng tâm $\frac{1}{3}(1 + x + x^2)$ và $\frac{1}{3}(2 - x - x^2)$. Viết $\mathbb{C}[C_3]$ và $\mathbb{Q}[C_3]$ thành tích của các trường.
:::

::: exercise exr:artw-d4-q8 {level=2}
Cho $D_4 = \langle r, s \mid r^4 = s^2 = 1, \ srs^{-1} = r^{-1} \rangle$.

1. Chứng minh rằng $\mathbb{R}[D_4] \cong \mathbb{R}^4 \times M_2(\mathbb{R})$. Hãy dùng các lũy đẳng tâm $\frac{1}{2}(1 \pm r^2)$, và gửi $r$ và $s$ thành $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ và $\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$.
2. Tìm một cơ sở của tâm của $\mathbb{R}[D_4]$, và đối chiếu số chiều của nó với phần 1.
:::

::: exercise exr:artw-center-mnd {level=2}
Cho $D$ là một vành chia. Chứng minh rằng tâm của $M_n(D)$ là tập các ma trận vô hướng $cI$ với $c$ thuộc tâm của $D$. Suy ra rằng $M_n(D) \cong M_m(D')$ với $D, D'$ là các trường kéo theo $n = m$ và $D \cong D'$.
:::

::: exercise exr:artw-q-c3c3 {level=2}
Chứng minh rằng $\mathbb{Q}[C_3 \times C_3] \cong \mathbb{Q} \times \mathbb{Q}(\zeta_3)^4$ và $\mathbb{Q}[C_9] \cong \mathbb{Q} \times \mathbb{Q}(\zeta_3) \times \mathbb{Q}(\zeta_9)$. Chứng minh rằng hai vành này không đẳng cấu, mặc dù cả hai đều trở thành $\mathbb{C}^9$ trên $\mathbb{C}$.
:::

::: exercise exr:artw-brauer-fails {level=2}
Cho $R = T_3(\mathbb{Q})$ là vành các ma trận tam giác trên $3 \times 3$.

1. Chứng minh rằng $\mathbb{Q} E_{11}$ và $\mathbb{Q} E_{13}$ là các iđêan trái tối tiểu của $R$.
2. Iđêan nào trong hai iđêan này có dạng $Re$ với một lũy đẳng $e$, và iđêan nào có phần bù trong ${}_R R$? Hãy so sánh với @lem:artw-brauer.
:::

::: exercise exr:artw-weyl-char-p {level=3}
Cho $k$ là một trường với $\operatorname{char} k = p > 0$, và cho $A$ là vành sinh trên $k$ bởi $X$ và $\partial$ với $\partial X - X \partial = 1$. Chứng minh rằng $X^p$ nằm trong tâm của $A$. Cho $X$ tác động như $x$ và $\partial$ như $d/dx$. Hãy dùng môđun $k[x]$ để chứng minh rằng $X^p \neq 0$, và dùng môđun $k[x]/(x^p)$ để chứng minh rằng $A X^p \neq A$. Vậy $A$ không đơn.
:::

::: exercise exr:artw-central-idempotents {level=3}
Cho $R \cong R_1 \times \dots \times R_r$ với mỗi $R_i$ đơn. Chứng minh rằng mỗi iđêan hai phía của $R$ là một tích $\prod_{i \in S} R_i$ với một tập con $S$, nên $R$ có đúng $2^r$ iđêan hai phía. Gọi $e_i$ là phần tử đơn vị của $R_i$, xem như một phần tử của $R$. Chứng minh rằng $e_1, \dots, e_r$ là các lũy đẳng tâm $e \neq 0$ duy nhất không phải là tổng của hai lũy đẳng tâm trực giao khác $0$.
:::

::: exercise exr:artw-dim8 {level=3}
1. Liệt kê các $\mathbb{C}$-đại số nửa đơn có số chiều $8$, sai khác một đẳng cấu.
2. Chứng minh rằng $M_2(\mathbb{C})^2$ không phải là $\mathbb{C}[G]$ với bất kỳ nhóm $G$ nào. Đại số nào trong hai đại số còn lại là $\mathbb{C}[G]$ với một nhóm abel $G$?
:::

::: exercise exr:artw-end-infinite {level=3}
Cho $V$ là một không gian vectơ có số chiều vô hạn đếm được trên một trường $k$, và $R = \operatorname{End}_k(V)$. Chứng minh rằng các ánh xạ có hạng hữu hạn tạo thành một iđêan hai phía $I$ với $0 \neq I \neq R$. Cho $v_1, v_2, \dots$ là một cơ sở của $V$ và $W_m = \langle v_1, \dots, v_m \rangle$. Hãy dùng các iđêan trái $\{f : f(W_m) = 0\}$ để chứng minh rằng $R$ không phải là vành Artin trái.
:::

::: exercise exr:artw-wedderburn1908 {level=4 source=wedderburn1908}
Cho $A$ là một đại số hữu hạn chiều trên một trường $k$.

1. Chứng minh rằng tổng của hai iđêan hai phía lũy linh là lũy linh. Suy ra rằng $A$ có một iđêan hai phía lũy linh lớn nhất $N$.
2. Chứng minh rằng $A/N$ không có iđêan hai phía lũy linh nào khác $0$. Kết hợp với @thm:artw-no-nilpotent, suy ra rằng $A/N$ nửa đơn.
3. Tìm $N$ và $A/N$ với $A = T_2(k)$, và chứng minh rằng $N$ bạn tìm được là iđêan lũy linh lớn nhất.
:::

::: exercise exr:artw-artin1927 {level=4 source=artin1927}
Artin giả thiết cả hai điều kiện dây chuyền trên các iđêan trái. Bài tập này cho thấy điều kiện dây chuyền giảm đi được bao xa khi không có điều kiện kia.

1. Cho $R$ là một vành Artin trái không có ước của không, và $a \neq 0$. Hãy dùng dây chuyền $Ra \supseteq Ra^2 \supseteq \dots$ để chứng minh rằng $a$ có nghịch đảo trái. Suy ra rằng $R$ là một vành chia.
2. Chứng minh rằng một vành Artin trái không có phần tử lũy linh nào khác $0$ là một tích hữu hạn các vành chia.
3. Chứng minh rằng $\mathbb{Z}$ không có ước của không và không phải là vành chia. Giả thiết nào không thỏa mãn?
:::

::: exercise exr:artw-compute {level=2 compute=true}
Dùng `CyclicQ`, `RealCyclic` và `AbelianQ` của `examples/A6/wedderburn`, hoặc một chương trình của riêng bạn làm theo @alg:artw-blocks.

1. Với $n \leq 24$, liệt kê số chiều của các trường của $\mathbb{Q}[C_n]$ và cặp $(a, b)$ với $\mathbb{R}[C_n] \cong \mathbb{R}^a \times \mathbb{C}^b$. Kiểm tra rằng $a + 2b = n$.
2. Với những $n \leq 24$ nào thì $\mathbb{Q}[C_n]$ và $\mathbb{R}[C_n]$ có cùng số nhân tử?
3. Chứng minh rằng năm nhóm abel cấp $16$ cho năm vành $\mathbb{Q}[G]$ khác nhau.
:::

::: exercise exr:artw-lean {level=2 lean=true}
Trong Mathlib, `IsSimpleRing R` nói rằng $R$ là một vành đơn. Hãy chứng minh rằng $M_2(\mathbb{Q})$ đơn, như trong @thm:artw-matrix-simple.

```lean
example : IsSimpleRing (Matrix (Fin 2) (Fin 2) ℚ) := by
  sorry
```
:::
