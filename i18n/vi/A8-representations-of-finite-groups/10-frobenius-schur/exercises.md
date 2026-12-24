---
title: "Bài tập"
source: content/A8-representations-of-finite-groups/10-frobenius-schur/exercises.md
source_hash: "afd56f87"
translator: agent
reviewed_by: ""
---

::: exercise exr:fsi-cyclic-three {level=1}
Hãy tính $\nu(\chi)$ cho ba đặc trưng của $C_3$ theo @def:fsi-indicator, và cho biết kiểu của mỗi đặc trưng.
:::

::: exercise exr:fsi-s4-involutions {level=1}
Hãy chứng minh rằng $S_4$ có $10$ phần tử $\sigma$ với $\sigma^2 = 1$, rồi so sánh với $\sum_\lambda f^\lambda$ và với các bậc của $S_4$.
:::

::: exercise exr:fsi-s3-plane {level=1}
Hãy tìm kiểu của đặc trưng bậc $2$ của $S_3$ bằng $\nu$, rồi tìm lại bằng các phép đối xứng của một tam giác.
:::

::: exercise exr:fsi-a4-three {level=1}
Hãy chứng minh rằng đặc trưng $\psi$ bậc $3$ của $A_4$ có kiểu thực, bằng $\nu(\psi)$ và một lần nữa bằng các phép quay của một tứ diện đều.
:::

::: exercise exr:fsi-self-dual-matrices {level=2}
Cho $\rho$ là một biểu diễn ma trận với đối ngẫu $\rho^*(g) = \rho(g^{-1})^{\mathsf T}$. Hãy chứng minh rằng $M$ là ma trận của một dạng bất biến khi và chỉ khi $M\rho(g) = \rho^*(g)M$ với mọi $g$. Từ đó suy ra rằng các phần 2 và 3 của @prop:fsi-self-dual tương đương.
:::

::: exercise exr:fsi-form-matrices {level=2}
Cho $M$ là ma trận khả nghịch của một dạng bất biến của một biểu diễn ma trận bất khả quy $\rho$. Hãy chứng minh rằng $M^{-1}M^{\mathsf T}$ giao hoán với mọi $\rho(g)$, rồi suy ra $M^{\mathsf T} = \pm M$ (@prop:fsi-form-type).
:::

::: exercise exr:fsi-odd-squares {level=2}
Cho $|G|$ lẻ. Hãy chứng minh rằng $x \mapsto x^2$ là một song ánh của $G$, nên $\nu(\chi) = \langle \chi, 1 \rangle$, rồi suy ra @cor:fsi-odd-order một lần nữa.
:::

::: exercise exr:fsi-q8-alternating {level=2}
Với $\psi$ của $Q_8$, hãy tính $\nu(\psi) = -1$ theo từng phần tử. Sau đó giải $\sigma(g)^{\mathsf T} M \sigma(g) = M$ với $g = i, j$, và chứng minh rằng mọi dạng bất biến đều là một bội của $\delta$.
:::

::: exercise exr:fsi-a5 {level=2}
Hãy dùng @thm:ctab-a5 để chứng minh rằng cả năm đặc trưng của $A_5$ đều có $\nu = 1$. Từ đó suy ra số phần tử cấp $2$ trong $A_5$, và kiểm tra lại bằng các kiểu chu trình.
:::

::: exercise exr:fsi-young-real {level=2}
Hãy chứng minh, không dùng Chương 9, rằng mỗi $\chi^\lambda$ có kiểu thực. Hãy dùng bao tuyến tính thực $W$ của các tabloid có hình dạng $\lambda$, @prop:symr-triangular và @cor:symr-rational.
:::

::: exercise exr:fsi-every-table {level=2 compute=true}
Hãy tính $\nu$ cho mỗi hàng của bảng đặc trưng của mỗi nhóm trong cuốn sách, và kiểm tra @thm:fsi-square-roots tại mỗi lớp. Những nhóm nào có một hàng kiểu quaternion? Hãy giải thích hàng đó của $\mathrm{SL}_2(\mathbb{F}_3)$ bằng $r(1)$.
:::

::: exercise exr:fsi-lean-quaternion {level=2 lean=true}
Trong Mathlib, `QuaternionGroup 2` là $Q_8$, với các phần tử `a i` và `xa i` cho `i : ZMod 4`. Ở đây `a 2` là $-1$, và các `xa i` là $\pm j$, $\pm k$. Hãy chứng minh rằng mỗi `xa i` có cấp $4$ và có bình phương $-1$.

```lean
import Mathlib.GroupTheory.SpecificGroups.Quaternion

open QuaternionGroup

example (i : ZMod (2 * 2)) :
    orderOf (xa (n := 2) i) = 4 ∧ xa (n := 2) i ^ 2 = a 2 := by
  sorry
```
:::

::: lean exr:fsi-lean-quaternion
:::

::: exercise exr:fsi-indicator-trace {level=3}
Hãy chứng minh rằng $T \mapsto A^{\mathsf T} T A$ có vết $\operatorname{tr}(A)^2$ trên mọi ma trận $n \times n$ và có vết $\frac{1}{2}(\operatorname{tr}(A)^2 + \operatorname{tr}(A^2))$ trên các ma trận đối xứng. Hãy lấy trung bình theo $A = \rho(g)$ để chứng minh @thm:fsi-indicator một lần nữa.
:::

::: exercise exr:fsi-roots-center {level=3}
Hãy chứng minh rằng $z = \sum_{x \in G} x^2$ nằm trong tâm của $\mathbb{C}[G]$ và tác động trên một biểu diễn bất khả quy có đặc trưng $\chi$ như phép nhân với $|G|\nu(\chi)/\chi(1)$. Hãy viết $z$ theo các $e_\chi$ để chứng minh @thm:fsi-square-roots một lần nữa.
:::

::: exercise exr:fsi-real-count-trace {level=3}
Hãy chứng minh @prop:fsi-real-count bằng vết của $Tf(g) = f(g^{-1})$ trên các hàm lớp, tính trong hai cơ sở.
:::

::: exercise exr:fsi-quaternionic-even {level=3}
Cho $V$ bất khả quy, có kiểu quaternion và bậc $n$.

1. Hãy chứng minh rằng $n$ chẵn, bằng $\mathbb{H}$ và một lần nữa bằng A2, @thm:form-symplectic-basis.
2. Gọi $V_{\mathbb{R}}$ là $V$ xem như một biểu diễn thực. Hãy chứng minh rằng $\operatorname{End}_{\mathbb{R}G}(V_{\mathbb{R}}) \cong \mathbb{H}$ và $V_{\mathbb{R}}$ là đơn.
:::

::: exercise exr:fsi-frobenius-schur1906 {level=4 source=frobeniusschur1906}
Frobenius và Schur đã chứng minh rằng một nhóm hữu hạn các ma trận giữ nguyên một dạng đối xứng không suy biến thì tương đương với một nhóm các ma trận thực. Cho $G$ là một nhóm hữu hạn các ma trận unita với $g^{\mathsf T}Sg = S$, trong đó $S$ đối xứng và khả nghịch.

1. Hãy chứng minh rằng $H = \overline{S}S$ là Hermite và xác định dương, rằng nó giao hoán với $G$, và rằng $S H = \overline{H} S$.
2. Hãy chứng minh rằng $S_1 = SH^{-1/2}$ đối xứng, được $G$ giữ nguyên, và thỏa mãn $\overline{S_1}S_1 = I$.
3. Hãy chứng minh rằng một ma trận unita đối xứng có dạng $W^{\mathsf T}W$ với một ma trận unita $W$.
4. Với $S_1 = W^{\mathsf T}W$, hãy chứng minh rằng các ma trận $WgW^{-1}$ là thực.
:::

::: exercise exr:fsi-schur-index-q8 {level=4 source=isaacs1976}
Cho $\psi$ là đặc trưng bậc $2$ của $Q_8$, và $F \subseteq \mathbb{C}$ là một trường.

1. Nếu $a^2 + b^2 = -1$ trong $F$, hãy tìm các ma trận trên $F$ cho $i$ và $j$ cho ra $\psi$.
2. Từ đó suy ra $m_F(\psi) = 1$ với $F = \mathbb{Q}(i)$ và $F = \mathbb{Q}(\sqrt{-2})$.
3. Hãy chứng minh rằng $m_F(\psi) = 2$ với $F \subseteq \mathbb{R}$.
:::
