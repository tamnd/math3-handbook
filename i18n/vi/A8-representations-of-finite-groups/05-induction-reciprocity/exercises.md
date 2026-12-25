---
title: "Bài tập"
source: content/A8-representations-of-finite-groups/05-induction-reciprocity/exercises.md
source_hash: "ce4b0f23"
translator: agent
reviewed_by: ""
---

::: exercise exr:indr-c3-trivial {level=1}
Tính $\operatorname{Ind}_{C_3}^{S_3}1$ bằng công thức theo lớp, phân tích nó, và so sánh với @fig:indr-reciprocity.
:::

::: exercise exr:indr-regular {level=1}
Chứng minh rằng $\operatorname{Ind}_1^G 1$ là đặc trưng chính quy, và dùng luật thuận nghịch để chứng minh rằng mỗi $\chi \in \operatorname{Irr}(G)$ xuất hiện trong nó $\chi(1)$ lần.
:::

::: exercise exr:indr-s4-d4 {level=1}
Cho $D_4 = \langle r, s \rangle \le S_4$ với $r = (1\ 2\ 3\ 4)$ và $s = (1\ 3)$. Trên các lớp $1$, $r^2$, $\{r, r^3\}$, $\{(1\ 3), (2\ 4)\}$, $\{(1\ 2)(3\ 4), (1\ 4)(2\ 3)\}$ của nó, nhóm này có các đặc trưng $\lambda_1 = 1, 1, 1, -1, -1$, $\lambda_2 = 1, 1, -1, 1, -1$, $\lambda_3 = 1, 1, -1, -1, 1$ và $\rho = 2, -2, 0, 0, 0$, bên cạnh đặc trưng $1$. Thu hẹp năm đặc trưng bất khả quy của $S_4$ về $D_4$, và tìm các đặc trưng cảm sinh của năm đặc trưng của $D_4$.
:::

::: exercise exr:indr-gl2-lines {level=1}
Cho $q = 2$. Chứng minh rằng $\mathrm{GL}_2(\mathbb{F}_2)$ tác động trung thành lên $3$ đường thẳng của $\mathbb{F}_2^2$, nên nó là $S_3$, và $\pi - 1$ là đặc trưng của mặt phẳng.
:::

::: exercise exr:indr-transitivity-modules {level=2}
Cho $K \le H \le G$ và cho $W$ là một $\mathbb{C}[K]$-môđun. Dựng một đẳng cấu $\mathbb{C}[G] \otimes_{\mathbb{C}[H]}(\mathbb{C}[H] \otimes_{\mathbb{C}[K]} W) \cong \mathbb{C}[G] \otimes_{\mathbb{C}[K]} W$ của các $\mathbb{C}[G]$-môđun.
:::

::: exercise exr:indr-push-pull-modules {level=2}
Cho $W$ là một biểu diễn của $H$ và $V$ là một biểu diễn của $G$. Chứng minh rằng $g \otimes (w \otimes v) \mapsto (g \otimes w) \otimes gv$ cho một đẳng cấu $\operatorname{Ind}(W \otimes \operatorname{Res}V) \cong \operatorname{Ind}W \otimes V$.
:::

::: exercise exr:indr-rank-reciprocity {level=2}
Cho $G$ tác động bắc cầu lên $X$ và lên $Y$, với các đặc trưng hoán vị $\pi_X$ và $\pi_Y$, và cho $H$ là nhóm con ổn định của một điểm của $X$. Chứng minh rằng $\langle \pi_X, \pi_Y \rangle$ là số quỹ đạo của $G$ trên $X \times Y$, và cũng là số quỹ đạo của $H$ trên $Y$. Tính nó cho $S_4$ trên các điểm và trên các cạnh.
:::

::: exercise exr:indr-dihedral {level=2}
Cho $n$ chẵn. Tìm bốn đặc trưng tuyến tính của $D_n$, và chứng minh rằng các $\operatorname{Ind}\lambda_k$ với $k = 1, \dots, n/2 - 1$ phân biệt và bất khả quy. Chứng minh rằng đây là tất cả các đặc trưng bất khả quy của $D_n$.
:::

::: exercise exr:indr-affine-p {level=2}
Cho $p$ là một số nguyên tố, và gọi $F$ là nhóm các ánh xạ $x \mapsto ax + b$ của $\mathbb{Z}/p$ với $a \ne 0$. Tìm các lớp của nó, và chứng minh rằng các đặc trưng bất khả quy của nó là $p - 1$ đặc trưng tuyến tính và một đặc trưng bậc $p - 1$, được cảm sinh từ các phép tịnh tiến.
:::

::: exercise exr:indr-q8 {level=2}
Dựng bảng đặc trưng của $Q_8$. Tìm bốn đặc trưng tuyến tính từ $Q_8/\{\pm 1\}$, và cảm sinh một đặc trưng tuyến tính trung thành của $\langle i \rangle$.
:::

::: exercise exr:indr-compute {level=2 compute=true}
Dựng $S_5$ dưới dạng các hoán vị của $\{1, \dots, 5\}$ và dựng tác động của nó trên $10$ cặp $\{i, j\}$. Dùng `induce.PermRank` để tìm đặc trưng hoán vị và hạng. Phân tích nó thành $1$, đặc trưng $\chi_4 = \pi - 1$ của các điểm, và một đặc trưng bất khả quy nữa $\chi_5$, và kiểm tra rằng $\chi_5$ có chuẩn $1$. Làm tương tự cho $A_5$ tác động bằng phép liên hợp lên $6$ nhóm con cấp $5$ của nó, và kiểm tra rằng hạng bằng $2$.
:::

::: exercise exr:indr-lean-char-tensor {level=2 lean=true}
Mathlib viết tích tensor của các biểu diễn $\rho$ và $\sigma$ là `ρ.tprod σ`. Chứng minh rằng đặc trưng của nó là tích của các đặc trưng, điều mà @prop:indr-push-pull dùng đến, bằng `Representation.char_tensor`.

```lean
import Mathlib.RepresentationTheory.Character

example {k G V W : Type*} [Field k] [Group G] [AddCommGroup V] [Module k V]
    [AddCommGroup W] [Module k W] [FiniteDimensional k V] [FiniteDimensional k W]
    (ρ : Representation k G V) (σ : Representation k G W) (g : G) :
    (ρ.tprod σ).character g = ρ.character g * σ.character g := by
  sorry
```
:::

::: lean exr:indr-lean-char-tensor
:::

::: exercise exr:indr-doubly-transitive-commutant {level=3}
Cho $G$ tác động bắc cầu lên $X$ với hạng $r$. Chứng minh rằng các ma trận $T$ trên $\mathbb{C}X$ giao hoán với $G$ là các ma trận thỏa $T_{gx, gy} = T_{x, y}$, và chúng tạo thành một không gian có số chiều $r$. Suy ra @prop:indr-rank từ @prop:chor-hom-dim.
:::

::: exercise exr:indr-artin-span {level=3}
Chứng minh mà không dùng định lý của Artin rằng các đặc trưng $\operatorname{Ind}_A^G\lambda$, với $A$ cyclic và $\lambda$ tuyến tính, sinh ra các hàm lớp của $G$ trên $\mathbb{C}$. Dùng luật thuận nghịch cho một hàm lớp trực giao với tất cả các đặc trưng đó.
:::

::: exercise exr:indr-function-character {level=3}
Tính trực tiếp đặc trưng của mô hình hàm $F$ của @prop:indr-function-model. Dùng các không gian con $F_i$ gồm các hàm có giá nằm trong $Hg_i^{-1}$, và tìm vết của $g$ trên $F_i$ khi $g$ biến $F_i$ vào chính nó.
:::

::: exercise exr:indr-normal-restriction {level=3}
Cho $H$ là nhóm con chuẩn tắc của $G$ và $\psi \in \operatorname{Irr}(H)$. Với $g \in G$, đặt $\psi^g(h) = \psi(g^{-1}hg)$. Chứng minh rằng $\operatorname{Res}\operatorname{Ind}\psi = \sum_i \psi^{g_i}$ lấy trên các phần tử đại diện của các lớp kề, và $\operatorname{Ind}\psi$ bất khả quy đúng khi $\psi^g \ne \psi$ với mọi $g \notin H$. Kiểm tra điều này với $D_n$ và $F_{20}$.
:::

::: exercise exr:indr-brauer-reduction {level=4 source=brauer1947}
Gọi $V$ là tập các tổ hợp nguyên của các đặc trưng ảo $\operatorname{Ind}_E^G\varphi$, với $E$ sơ cấp và $\varphi \in R(E)$.

1. Chứng minh rằng $V$ là một iđêan của vành $R(G)$.
2. Chứng minh rằng $|G| \cdot 1 \in V$.
3. Giả sử với mỗi số nguyên tố $p$ chia hết $|G|$ có một số nguyên $m_p$ nguyên tố cùng nhau với $p$ sao cho $m_p \cdot 1 \in V$. Chứng minh rằng $V = R(G)$.
4. Mỗi đặc trưng bất khả quy của một nhóm sơ cấp được cảm sinh từ một đặc trưng tuyến tính của một nhóm con [@serre1977, Section 8.5]. Suy ra @thm:indr-brauer từ phần 3.
:::

::: exercise exr:indr-frobenius-1898 {level=4 source=frobenius1898}
Frobenius định nghĩa $\operatorname{Ind}\psi$ bằng công thức của @def:indr-induced-character, không dùng môđun.

1. Từ luật thuận nghịch, chứng minh rằng $\operatorname{Ind}\psi$ là một đặc trưng khi $\psi$ là một đặc trưng.
2. Chứng minh rằng $\langle \operatorname{Res}\chi, \operatorname{Res}\chi \rangle_H = [G : H]$ với $\chi \in \operatorname{Irr}(G)$ đúng khi $\chi$ bằng $0$ bên ngoài $H$.
3. Tìm một $\chi$ như vậy cho $A_4 \le S_4$.
:::
