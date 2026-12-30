---
title: "Bài tập"
source: content/A20-kac-moody-algebras/02-kac-moody-by-generators/exercises.md
source_hash: "a3aa1156"
translator: agent
reviewed_by: ""
---

Trong các bài tập này, $(\mathfrak{h}, \Pi, \Pi^\vee)$ là một thể hiện của $A$, và kể từ @exr:kmal-degree-11 trở đi, $A$ là một ma trận Cartan suy rộng.

::: exercise exr:kmal-realization-a2 {level=1}
Dựng một thể hiện của $\begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$ như trong chứng minh của @prop:kmal-realization, và chỉ ra rằng đẳng cấu với mọi thể hiện khác là duy nhất.
:::

::: exercise exr:kmal-jacobi {level=1}
Dùng đồng nhất thức Jacobi và @eq:kmal-relations để chỉ ra rằng $[h, [e_1, e_2]] = \langle \alpha_1 + \alpha_2, h \rangle [e_1, e_2]$ với $h \in \mathfrak{h}$.
:::

::: exercise exr:kmal-omega-order {level=1}
Chỉ ra rằng $\omega^2 = 1$ và $\omega(\mathfrak{n}_+) = \mathfrak{n}_-$.
:::

::: exercise exr:kmal-degree-11 {level=1}
Chỉ ra rằng bậc $\alpha_1 + \alpha_2$ của $\mathfrak{g}(A)$ có chiều $1$ khi $a_{12} \neq 0$ và có chiều $0$ khi $a_{12} = 0$.
:::

::: exercise exr:kmal-blocks {level=2}
Cho $A = \begin{pmatrix} A_1 & 0 \\ 0 & A_2 \end{pmatrix}$ với các khối vuông. Chỉ ra rằng $\mathfrak{g}(A) \cong \mathfrak{g}(A_1) \oplus \mathfrak{g}(A_2)$. Hãy dùng @prop:kmal-recognition.
:::

::: exercise exr:kmal-centralizer {level=2}
Chỉ ra rằng $\mathfrak{h}$ là tâm hóa tử của chính nó trong $\mathfrak{g}(A)$: nếu $[x, h] = 0$ với mọi $h \in \mathfrak{h}$ thì $x \in \mathfrak{h}$.
:::

::: exercise exr:kmal-centre-derived {level=2}
Chỉ ra rằng tâm $\mathfrak{c}$ nằm trong $\mathfrak{h}' = \sum_i \mathbb{C}\alpha_i^\vee$, và do đó nằm trong $\mathfrak{g}'(A)$.
:::

::: exercise exr:kmal-free-dims {level=2}
Công thức Witt cho chiều của bậc $(a, b)$ của đại số Lie tự do trên hai chữ, với $N = a + b$:
$$ \frac{1}{N} \sum_{d \mid \gcd(a, b)} \mu(d)\, \frac{(N/d)!}{(a/d)!\,(b/d)!}, $$
ở đây $\mu$ là hàm Möbius. Hãy tính số này với mọi $(a, b) \neq (0, 0)$ sao cho $a + b \le 5$, và kiểm tra các bậc $(2, 0)$, $(1, 1)$ và $(2, 1)$ bằng cách liệt kê các móc.
:::

::: exercise exr:kmal-transpose {level=2}
Cho $A = \begin{pmatrix} 2 & -1 \\ -2 & 2 \end{pmatrix}$. Chỉ ra rằng bậc $(1, 1)$ có chiều $1$ trong cả $\mathfrak{g}(A)$ và $\mathfrak{g}(A^T)$, nhưng bậc $(2, 1)$ có chiều $0$ trong $\mathfrak{g}(A)$ và chiều $1$ trong $\mathfrak{g}(A^T)$. Vì sao hai đại số này vẫn đẳng cấu?
:::

::: exercise exr:kmal-serre-sharp {level=2}
Chỉ ra rằng $[e_1, [e_1, e_2]] = 0$ trong $\mathfrak{g}(A)$ khi và chỉ khi $a_{12}$ bằng $0$ hoặc $-1$.
:::

::: exercise exr:kmal-leibniz {level=2}
Cho $D$ là một phép suy dẫn của một đại số Lie $\mathfrak{g}$. Chứng minh rằng $D^N[y, z] = \sum_p \binom{N}{p}[D^p y, D^{N-p} z]$, và chỉ ra rằng nếu mỗi phần tử của một tập sinh bị một lũy thừa nào đó của $D$ triệt tiêu thì $D$ lũy linh địa phương.
:::

::: exercise exr:kmal-compute {level=2 compute=true}
Chạy chương trình `examples/A20/kacmoody`, hoặc tự viết một chương trình, cho $\begin{pmatrix} 2 & -3 \\ -3 & 2 \end{pmatrix}$ tới chiều cao $8$, và so với bảng của @sec:kmal-examples. Sau đó tìm $\operatorname{mult}(2, 2)$ và $\operatorname{mult}(3, 3)$ với $\begin{pmatrix} 2 & -4 \\ -4 & 2 \end{pmatrix}$.
:::

::: exercise exr:kmal-diagram-auto {level=3}
Cho $\sigma$ là một hoán vị của các chỉ số sao cho $a_{\sigma(i)\sigma(j)} = a_{ij}$ với mọi $i, j$. Chỉ ra rằng có một tự đẳng cấu của $\mathfrak{g}(A)$ thỏa mãn $e_i \mapsto e_{\sigma(i)}$ và $f_i \mapsto f_{\sigma(i)}$, và thu hẹp của nó là một tự đẳng cấu của $\mathfrak{g}'(A)$.
:::

::: exercise exr:kmal-graded-ideals {level=3}
Cho $A$ không phân tích được, và cho $I$ là một iđêan của $\mathfrak{g}'(A)$ bằng tổng các phần của nó ở các bậc $\alpha \in Q$. Chỉ ra rằng $I = \mathfrak{g}'(A)$ hoặc $I \subseteq \mathfrak{c}$. Vì sao điều này không chỉ ra rằng $\mathfrak{g}'(A)/\mathfrak{c}$ đơn?
:::

::: exercise exr:kmal-two-generators {level=3}
Chỉ ra rằng $\mathfrak{g}'(A)$ được sinh bởi $n + 1$ phần tử $e_1, \dots, e_n$ và $f = f_1 + \dots + f_n$. Hãy dùng sự kiện rằng hai cột của một ma trận Cartan suy rộng không bao giờ bằng nhau.
:::

::: exercise exr:kmal-lean {level=2 lean=true}
Trong Mathlib, `Matrix.ToLieAlgebra` dùng phần tử Serre `adE` $(i, j) = (\operatorname{ad} E_i)^{m}[E_i, E_j]$ với $m$ bằng `(-A i j).toNat`. Với một ma trận cỡ $2$, chỉ ra rằng khi $i \neq j$ đây là phần tử của @thm:kmal-serre, và khi $i = j$ nó bằng $0$ trong đại số Lie tự do. Sau đó giải thích vì sao có một toàn ánh từ `Matrix.ToLieAlgebra` lên $\mathfrak{g}'(A)$.
:::
