---
title: "Các iđêan"
source: content/A20-kac-moody-algebras/02-kac-moody-by-generators/07-kmal-ideals.md
source_hash: "54d4222d"
translator: agent
reviewed_by: ""
---

Với một ma trận Cartan suy rộng không phân tích được, một iđêan của $\mathfrak{g}(A)$ hoặc nhỏ, nằm trong tâm, hoặc lớn, chứa $\mathfrak{g}'(A)$. Không có gì nằm ở giữa.

::: proposition prop:kmal-ideals (Các iđêan của $\mathfrak{g}(A)$) {lean="none: planned for Math3/A20/Ch02KacMoody.lean, which is not written yet"}
Cho $A$ là một ma trận Cartan suy rộng không phân tích được. Mỗi iđêan $I$ của $\mathfrak{g}(A)$ hoặc chứa $\mathfrak{g}'(A)$, hoặc nằm trong tâm $\mathfrak{c}$.
:::

::: proof
Kế hoạch: tách $I$ thành các thành phần trọng; một thành phần nằm ngoài $\mathfrak{h}$ dẫn xuống một $e_i$ hoặc $f_i$ nào đó nhờ @lem:kmal-vacuum, và từ đó tới mọi phần tử sinh.

Theo @lem:kmal-weight-parts, $I = \bigoplus_\alpha (I \cap \mathfrak{g}_\alpha)$.

*Nếu $I \subseteq \mathfrak{h}$.* Với $h \in I$, phần tử $[h, e_i] = \langle \alpha_i, h \rangle e_i$ nằm trong $I \cap \mathfrak{g}_{\alpha_i} = 0$, nên $\langle \alpha_i, h \rangle = 0$ với mọi $i$, và $h \in \mathfrak{c}$.

*Nếu $I \cap \mathfrak{g}_\alpha \neq 0$ với một $\alpha \in Q_+ \setminus \{0\}$ nào đó.* Chọn một $\alpha$ như vậy có chiều cao nhỏ nhất và một phần tử khác không $a \in I \cap \mathfrak{g}_\alpha$. Nếu $\operatorname{ht}\alpha \ge 2$ thì $[f_k, a] \in I \cap \mathfrak{g}_{\alpha - \alpha_k}$, và không gian này bằng $0$ với mọi $k$: hoặc $\alpha - \alpha_k \notin Q_+$, hoặc nó có chiều cao nhỏ hơn. Khi đó $a = 0$ theo @lem:kmal-vacuum, điều này sai. Vậy $\alpha = \alpha_i$ với một $i$ nào đó, và $e_i \in I$, vì $\mathfrak{g}_{\alpha_i} = \mathbb{C}e_i$.

Gọi $J$ là tập các $j$ sao cho $e_j \in I$. Với $j \in J$, ta được $\alpha_j^\vee = [e_j, f_j] \in I$ và
$$ f_j = -\tfrac{1}{2}[\alpha_j^\vee, f_j] \in I, $$
vì $a_{jj} = 2$. Nếu $j \in J$ và $a_{jk} \neq 0$ thì $e_k = a_{jk}^{-1}[\alpha_j^\vee, e_k] \in I$, nên $k \in J$. Như vậy $a_{jk} = 0$ với $j \in J$ và $k \notin J$. Tập $J$ khác rỗng và $A$ không phân tích được (@def:gcmx-indecomposable), nên $J$ chứa mọi chỉ số. Do đó $I$ chứa mọi $e_k$ và $f_k$, và vì vậy nó chứa $\mathfrak{g}'(A)$ theo @prop:kmal-derived.

*Nếu $I \cap \mathfrak{g}_{-\alpha} \neq 0$ với một $\alpha \in Q_+ \setminus \{0\}$ nào đó.* Cũng lập luận ấy khi đổi vai trò của $e$ và $f$, cùng nửa sau của @lem:kmal-vacuum, cho một $f_i \in I$. Khi đó $\alpha_i^\vee \in I$ và $e_i = \tfrac{1}{2}[\alpha_i^\vee, e_i] \in I$, và ta tiếp tục như trên.
:::

Chứng minh dùng $a_{ii} \neq 0$. Ma trận $(0)$ không phải là một ma trận Cartan suy rộng, và với nó khẳng định sai. Thể hiện của nó có $\mathfrak{h} = \mathbb{C}\alpha^\vee \oplus \mathbb{C}d$ với $\langle \alpha^\vee, \alpha \rangle = 0$ và $\langle d, \alpha \rangle = 1$. Một iđêan khác không của $\tilde{\mathfrak{g}}((0)) = \mathbb{C}f \oplus \mathfrak{h} \oplus \mathbb{C}e$ có giao với $\mathfrak{h}$ bằng $0$ thì chứa $e$ hoặc $f$, và khi đó nó chứa $[e, f] = \alpha^\vee$. Vậy $\mathfrak{r} = 0$, và $\mathfrak{g}'((0))$ là [[heisenberg-lie-algebra|đại số Heisenberg]] sinh bởi $e, \alpha^\vee, f$ (@def:lalg-heisenberg). Bao tuyến tính của $e$ và $\alpha^\vee$ là một iđêan của $\mathfrak{g}((0))$; nó không chứa $f$, và nó không nằm trong tâm, vì $[d, e] = e$. Chứng minh gãy tại $f = -\tfrac{1}{2}[\alpha^\vee, f]$, vì ở đây $[\alpha^\vee, f] = 0$.

::: corollary cor:kmal-simple (Khi nào $\mathfrak{g}(A)$ đơn) {lean="none: planned for Math3/A20/Ch02KacMoody.lean, which is not written yet"}
Cho $A$ là một ma trận Cartan suy rộng. Đại số Lie $\mathfrak{g}(A)$ đơn (@def:lalg-simple) khi và chỉ khi $A$ không phân tích được và $\det A \neq 0$.
:::

::: proof
Cho $A$ không phân tích được và $\det A \neq 0$. Khi đó $\mathfrak{c} = 0$ theo @prop:kmal-centre, và $\mathfrak{h} = \mathfrak{h}'$, vì $\dim \mathfrak{h} = n$. Vậy $\mathfrak{g}'(A) = \mathfrak{g}(A)$ theo @prop:kmal-derived, và @prop:kmal-ideals chỉ để lại các iđêan $0$ và $\mathfrak{g}(A)$. Đại số này không abel, vì $[e_1, f_1] = \alpha_1^\vee \neq 0$.

Nếu $\det A = 0$ thì $\dim \mathfrak{h} = 2n - \operatorname{rank} A > n$, nên $\mathfrak{h}' \neq \mathfrak{h}$, và $\mathfrak{g}'(A)$ là một iđêan khác $0$ và khác $\mathfrak{g}(A)$.

Nếu $A$ phân tích được, với $J$ và $K$ như trong @def:gcmx-indecomposable, gọi $\mathfrak{g}_J$ là đại số con sinh bởi các $e_j$ và $f_j$ với $j \in J$. Với $k \in K$ và $j \in J$ ta có $a_{kj} = 0$, nên $[e_k, e_j] = 0$ theo @thm:kmal-serre, và $[e_k, f_j] = 0$; điều tương tự đúng với $f_k$. Một phép suy dẫn triệt tiêu các phần tử sinh của $\mathfrak{g}_J$ thì triệt tiêu $\mathfrak{g}_J$, nên $\operatorname{ad} e_k$ và $\operatorname{ad} f_k$ triệt tiêu $\mathfrak{g}_J$. Mỗi $\operatorname{ad} h$ biến các phần tử sinh của $\mathfrak{g}_J$ thành các bội của chính chúng, nên nó giữ $\mathfrak{g}_J$ ổn định. Như vậy $\mathfrak{g}_J$ là một iđêan khác không. Nó nằm trong tổng của $\mathfrak{h}$ và các $\mathfrak{g}_\alpha$ với $\alpha$ thuộc bao tuyến tính của các $\alpha_j$, $j \in J$, nên nó không chứa $e_k$.
:::

Với $n = 1$, ma trận Cartan suy rộng duy nhất là $(2)$, và $\mathfrak{g}((2)) = \mathfrak{sl}_2$ đơn, đúng như hệ quả nói. Với một ma trận afin không phân tích được, $\mathfrak{c} = \mathbb{C}K$ có chiều $1$ và $\mathfrak{g}(A) / \mathfrak{g}'(A) \cong \mathfrak{h}/\mathfrak{h}'$ có chiều $1$. Mỗi không gian con của $\mathfrak{c}$ là một iđêan, và mỗi không gian con chứa $\mathfrak{g}'(A) = [\mathfrak{g}, \mathfrak{g}]$ cũng vậy. Vậy các iđêan tạo thành dây chuyền của @fig:kmal-ideals.

::: figure fig:kmal-ideals {fig=a20-kmal-ideals width=0.8}
Các iđêan của $\mathfrak{g}(A)$ với một ma trận afin không phân tích được $A$: có đúng bốn iđêan $0 \subset \mathbb{C}K \subset \mathfrak{g}'(A) \subset \mathfrak{g}(A)$. Mỗi bước thêm một chiều, trừ bước từ $\mathbb{C}K$ tới $\mathfrak{g}'(A)$, bước này thêm vô hạn chiều.
:::

::: pitfall pit:kmal-derived-ideals
@prop:kmal-ideals không nói rằng $\mathfrak{g}'(A)/\mathfrak{c}$ đơn. Với $(2, -2; -2, 2)$, Chương 5 chỉ ra rằng $\mathfrak{g}'(A)/\mathfrak{c}$ là đại số vòng $\mathfrak{sl}_2 \otimes \mathbb{C}[t, t^{-1}]$, và các phần tử có nhân tử $t - 1$ tạo thành một iđêan khác không và khác toàn bộ đại số. Chứng minh không dùng được cho $\mathfrak{g}'(A)$, vì một iđêan của $\mathfrak{g}'(A)$ không nhất thiết ổn định dưới $\operatorname{ad} d$, nên nó không nhất thiết là tổng các thành phần trọng của nó (@pit:kmal-derived-grading).
:::

::: check chk:kmal-ideals
Trong các đại số $\mathfrak{g}(A)$ sau, đại số nào đơn: $A = (2)$, $\begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$, $2I_2$, $\begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix}$, $\begin{pmatrix} 2 & -3 \\ -3 & 2 \end{pmatrix}$?
:::
