---
title: "Đại số nhóm trên số phức"
source: content/A8-representations-of-finite-groups/02-maschke/06-msk-group-algebra.md
source_hash: "06e3cbb7"
translator: agent
reviewed_by: ""
---

A6 đã tìm ra hình dạng của $\mathbb{C}[G]$ từ lý thuyết vành nửa đơn: $\mathbb{C}[G] \cong M_{n_1}(\mathbb{C}) \times \dots \times M_{n_r}(\mathbb{C})$, với $|G| = n_1^2 + \dots + n_r^2$ và $r$ là số lớp liên hợp (A6, @thm:artw-sum-of-squares). Vậy $G$ có đúng $r$ biểu diễn bất khả quy trên $\mathbb{C}$, có các bậc $n_1, \dots, n_r$. Bây giờ ta thấy cùng các sự kiện ấy bên trong biểu diễn chính quy, ở đó $G$ tác động lên $\mathbb{C}[G]$ bằng phép nhân bên trái (@def:rgal-regular).

::: theorem thm:msk-regular (Biểu diễn chính quy) {lean="none: chứng minh cần việc phân tích biểu diễn chính quy thành các biểu diễn bất khả quy cùng với bội của chúng, phần này dài và được để lại cho một lượt sau"}
Cho $W$ là một biểu diễn bất khả quy của $G$ trên $\mathbb{C}$. Khi đó $\operatorname{Hom}_G(\mathbb{C}[G], W) \cong W$, nên $W$ xuất hiện trong $\mathbb{C}[G]$ đúng $\dim W$ lần. Do đó, sai khác một tương đương, $G$ có hữu hạn biểu diễn bất khả quy $W_1, \dots, W_r$, và
$$ \mathbb{C}[G] \cong W_1^{\dim W_1} \oplus \dots \oplus W_r^{\dim W_r}, \qquad |G| = (\dim W_1)^2 + \dots + (\dim W_r)^2 . $$
:::

::: proof
Gửi một ánh xạ đan xen $f$ tới $f(1) \in W$. Vì $f(a) = f(a \cdot 1) = af(1)$, ánh xạ $f$ được xác định bởi $f(1)$. Với mỗi $w \in W$, ánh xạ $a \mapsto aw$ là $G$-tuyến tính và gửi $1$ tới $w$. Vậy $f \mapsto f(1)$ là một đẳng cấu lên $W$, và $m_W(\mathbb{C}[G]) = \dim W$ theo @prop:msk-multiplicity-hom. Như vậy mỗi $W$ bất khả quy đều xuất hiện trong $\mathbb{C}[G]$, một không gian có số chiều hữu hạn $|G|$, nên chỉ có hữu hạn biểu diễn như vậy. Đếm số chiều cho ta tổng các bình phương.
:::

Với $S_4$, các bậc là $1, 1, 2, 3, 3$, và $24 = 1 + 1 + 4 + 9 + 9$, như trong @fig:msk-isotypic. Với $S_3$, các bậc là $1, 1, 2$, và $6 = 1 + 1 + 4$. Ánh xạ $a \mapsto (\varepsilon(a), \operatorname{sgn}(a), \rho(a))$ là đẳng cấu $\mathbb{C}[S_3] \cong \mathbb{C} \times \mathbb{C} \times M_2(\mathbb{C})$ của A6, @prop:artw-cs3. @fig:msk-regular biểu diễn nó dưới dạng một ma trận khối.

::: figure fig:msk-regular {fig=a8-msk-regular width=0.95}
$\mathbb{C}[S_3] \cong \mathbb{C} \times \mathbb{C} \times M_2(\mathbb{C})$. Ảnh của $r$, của $s_3$ và của một phần tử tổng quát dưới dạng các ma trận chéo khối với các khối cỡ $1$, $1$ và $2$.
:::

Với nhóm cyclic $C_N$ có phần tử sinh $g$, cả $N$ biểu diễn bất khả quy đều có bậc $1$: $g \mapsto \omega^k$ với $\omega = e^{2\pi i/N}$. Trong biểu diễn chính quy, $g$ là phép dịch $Se_j = e_{j+1}$, chỉ số lấy theo mod $N$. Cơ sở Fourier $f_k$ của A2 thỏa mãn $Sf_k = \omega^{-k}f_k$, nên nó tách $\mathbb{C}[C_N]$ thành $N$ đường thẳng bất biến. Phép đổi cơ sở là ma trận unita $U$ với $U_{jk} = \omega^{jk}/\sqrt{N}$ (A2, @prop:cip-dft-unitary), được vẽ cho $N = 8$ trong @fig:msk-dft.

::: figure fig:msk-dft {fig=a8-msk-dft width=0.95}
Ma trận $U$ của cơ sở Fourier của $\mathbb{C}[C_8]$. Chiếc kim ở hàng $j$ và cột $k$ chỉ theo hướng của $\omega^{jk}$, với $\omega = e^{2\pi i/8}$.
:::

## Biến đổi Fourier

::: definition def:msk-fourier (Biến đổi Fourier trên nhóm hữu hạn)
Cho $f : G \to \mathbb{C}$. **Biến đổi Fourier trên nhóm hữu hạn** $G$ gửi $f$ tới ma trận $\hat{f}(\rho) = \sum_{g \in G} f(g)\rho(g)$ tại mỗi biểu diễn $\rho$ của $G$. Biến đổi Fourier của $f$ là danh sách $\hat{f}(\rho_1), \dots, \hat{f}(\rho_r)$ theo các biểu diễn bất khả quy $\rho_i$ trên $W_i$.
:::

::: lean def:msk-fourier
:::

Khi xem $f$ như $a = \sum_g f(g)g$ trong $\mathbb{C}[G]$, ta có $\hat{f}(\rho) = \rho(a)$. Phép nhân trong $\mathbb{C}[G]$ là tích chập $(f * h)(g) = \sum_{xy = g} f(x)h(y)$, nên $\widehat{f * h}(\rho) = \hat{f}(\rho)\hat{h}(\rho)$. Biến đổi Fourier là một đẳng cấu đại số $\mathbb{C}[G] \to \prod_i \operatorname{End}(W_i)$. Nó là đơn ánh: nếu $\rho_i(a) = 0$ với mọi $i$, thì $a$ tác động như $0$ trên $\mathbb{C}[G]$ theo @thm:msk-regular, nên $a = a \cdot 1 = 0$. Cả hai vế đều có số chiều $|G|$. Với $C_N$ và biểu diễn $g \mapsto \omega^{-k}$, $\hat{f}$ bằng $\sqrt{N}X_k$, trong đó $X$ là biến đổi Fourier rời rạc của A2, @def:cip-dft. Mục 3.5 nghịch đảo biến đổi Fourier bằng một công thức.

::: check chk:msk-group-algebra
1. Vì sao không nhóm nào cấp $6$ có biểu diễn bất khả quy bậc $3$?
2. Một nhóm cấp $8$ có đúng $4$ biểu diễn bậc $1$. Các bậc còn lại là bao nhiêu?
3. Cho $f(1) = 1$ và $f(g) = 0$ với $g \neq 1$. Tìm $\hat{f}(\rho)$.
:::
