---
title: Vectơ riêng suy rộng
source: content/A2-advanced-linear-algebra/06-jordan-form/01-jor-generalized.md
source_hash: "7f795666"
translator: agent
reviewed_by: ""
---

Phép trượt $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ có một trị riêng là $1$, và các vectơ riêng của nó chỉ lấp đầy đường thẳng của $e_1$. Vectơ $e_2$ không phải là vectơ riêng, nhưng $(A - I) e_2 = e_1$ và $(A - I)^2 e_2 = 0$. Một lũy thừa của $A - I$ triệt tiêu nó. Những vectơ như vậy lấp đầy cả không gian, và chúng thay thế các vectơ riêng khi các vectơ riêng quá ít. Trong chương này $T$ là một toán tử trên một không gian $V$ số chiều $n \geq 1$ trên một trường $F$, và ta viết $T - \lambda$ thay cho $T - \lambda I$.

::: definition def:jor-generalized-eigenvector (Vectơ riêng suy rộng)
Cho $\lambda$ thuộc $F$. Một **vectơ riêng suy rộng** của $T$ ứng với $\lambda$ là một vectơ $v \neq 0$ với $(T - \lambda)^k v = 0$ với một $k \geq 1$ nào đó.
:::

::: lean def:jor-generalized-eigenvector
:::

::: definition def:jor-generalized-eigenspace (Không gian riêng suy rộng)
**Không gian riêng suy rộng** của $T$ ứng với $\lambda$ là
$$ G_\lambda(T) = \{ v \in V : (T - \lambda)^k v = 0 \text{ với một } k \geq 1 \}. $$
:::

::: lean def:jor-generalized-eigenspace
:::

Mỗi vectơ riêng là một vectơ riêng suy rộng, với $k = 1$. Vậy không gian riêng $E_\lambda = \ker(T - \lambda)$ nằm trong $G_\lambda$. Tập $G_\lambda$ là một không gian con: nó là hợp của các hạt nhân $\ker (T - \lambda)^k$, và các hạt nhân này lớn dần theo $k$. Bổ đề tiếp theo cho thấy chúng ngừng lớn, nên $G_\lambda$ là một trong số chúng.

::: lemma lem:jor-kernel-chain (Các hạt nhân lớn dần rồi dừng)
Cho $S$ là một toán tử trên $V$, với $\dim V = n$. Khi đó
$$ \{0\} = \ker S^0 \subseteq \ker S^1 \subseteq \ker S^2 \subseteq \cdots. $$
Nếu $\ker S^k = \ker S^{k+1}$ với một $k$ nào đó, thì $\ker S^{k+j} = \ker S^k$ với mọi $j \geq 0$. Dãy này dừng tại một $k \leq n$ nào đó, nên $\ker S^n = \ker S^{n+1} = \cdots$.
:::

::: proof
Nếu $S^k v = 0$, thì $S^{k+1} v = S(S^k v) = 0$. Vậy các hạt nhân lớn dần. Giả sử $\ker S^k = \ker S^{k+1}$, và $S^{k+2} v = 0$. Khi đó $S^{k+1}(Sv) = 0$, nên $Sv$ thuộc $\ker S^{k+1} = \ker S^k$. Do đó $S^{k+1} v = S^k(Sv) = 0$, và $\ker S^{k+2} = \ker S^{k+1}$. Quy nạp theo $j$ cho khẳng định thứ hai. Khi dãy còn lớn lên, mỗi bước tăng số chiều thêm ít nhất $1$, và số chiều không quá $n$. Vậy dãy lớn lên nhiều nhất $n$ lần, và $\ker S^n = \ker S^{n+1}$.
:::

::: lean lem:jor-kernel-chain
:::

Vậy $G_\lambda(T) = \ker (T - \lambda)^n$ với $n = \dim V$. Khi tính toán, ta tính các hạng $r_k = \operatorname{rank}(A - \lambda I)^k$ cho đến khi hai hạng liên tiếp bằng nhau. Khi đó $\dim \ker (A - \lambda I)^k = n - r_k$.

::: example ex:jor-four (Các hạt nhân của một ma trận cỡ 4 nhân 4)
Cho
$$ A = \begin{bmatrix} 2 & -1 & 0 & 0 \\ -1 & 2 & 1 & 0 \\ 0 & -1 & 2 & 0 \\ -1 & -2 & 1 & 2 \end{bmatrix}, \qquad N = A - 2I = \begin{bmatrix} 0 & -1 & 0 & 0 \\ -1 & 0 & 1 & 0 \\ 0 & -1 & 0 & 0 \\ -1 & -2 & 1 & 0 \end{bmatrix}. $$
Khi đó
$$ N^2 = \begin{bmatrix} 1 & 0 & -1 & 0 \\ 0 & 0 & 0 & 0 \\ 1 & 0 & -1 & 0 \\ 2 & 0 & -2 & 0 \end{bmatrix}, \qquad N^3 = 0. $$
Các hạng là $r_0 = 4$, $r_1 = 2$, $r_2 = 1$ và $r_3 = 0$. Vậy các hạt nhân của $N^k$ có số chiều $0, 2, 3, 4$, và $G_2(A) = \mathbb{Q}^4$. Không gian riêng $E_2 = \ker N$ là mặt phẳng sinh bởi $(1, 0, 1, 0)$ và $e_4$. Vectơ $e_1$ là một vectơ riêng suy rộng với $N e_1 \neq 0$, $N^2 e_1 = (1, 0, 1, 2) \neq 0$ và $N^3 e_1 = 0$. Đa thức đặc trưng là $(x - 2)^4$ và đa thức tối tiểu là $(x - 2)^3$. Ta dùng ma trận này trong suốt chương.
:::

@fig:jor-kernel-chain vẽ số chiều của các hạt nhân theo $k$. Mỗi đường cong đi lên rồi nằm ngang. Các bước nhỏ dần, một sự kiện mà Mục 6.3 chứng minh và sử dụng.

::: figure fig:jor-kernel-chain {fig=a2-jor-kernel-chain width=0.75}
Số chiều của $\ker (A - \lambda I)^k$ theo $k$. Với ma trận cỡ $4 \times 4$ của @ex:jor-four và $\lambda = 2$, các giá trị là $0, 2, 3, 4, 4$. Với ma trận cỡ $3 \times 3$ của @ex:jor-three và $\lambda = 3$, các giá trị là $0, 1, 2, 2$. Mỗi đường cong dừng ở số chiều của không gian riêng suy rộng, và các bước của nó không lớn lên.
:::

::: proposition prop:jor-generalized-invariant (Không gian riêng suy rộng)
Cho $\lambda$ thuộc $F$, và đặt $G = G_\lambda(T)$.

1. $G$ bất biến dưới $T$.
2. Trên $G$, toán tử $T - \lambda$ lũy linh.
3. Với $\mu \neq \lambda$, thu hẹp của $T - \mu$ lên $G$ khả nghịch.
4. $G \neq \{0\}$ đúng khi $\lambda$ là một trị riêng của $T$.
:::

::: proof
1. $G = \ker (T - \lambda)^n$ là hạt nhân của một đa thức của $T$, nên nó bất biến (@cor:minp-kernel-invariant).
2. $(T - \lambda)^n$ bằng $0$ trên $G$.
3. Cho $v$ thuộc $G$ với $(T - \mu) v = 0$. Khi đó $(T - \lambda) v = (\mu - \lambda) v$, nên $0 = (T - \lambda)^n v = (\mu - \lambda)^n v$. Vì $\mu \neq \lambda$, $v = 0$. Vậy $T - \mu$ đơn ánh trên không gian con bất biến hữu hạn chiều $G$, và do đó khả nghịch trên đó.
4. Nếu $\lambda$ là một trị riêng, các vectơ riêng của nó nằm trong $G$. Ngược lại, cho $v \neq 0$ thuộc $G$, và gọi $k \geq 1$ là số nhỏ nhất với $(T - \lambda)^k v = 0$. Khi đó $w = (T - \lambda)^{k-1} v \neq 0$ và $(T - \lambda) w = 0$, nên $w$ là một vectơ riêng.
:::

::: lean prop:jor-generalized-invariant
:::

Phần 3 nói rằng một vectơ riêng suy rộng ứng với $\lambda$ không phải là vectơ riêng suy rộng ứng với bất kỳ $\mu$ nào khác. Các không gian riêng suy rộng của các trị riêng phân biệt chỉ giao nhau tại $0$.

::: example ex:jor-three (Hai không gian riêng suy rộng)
Cho
$$ B = \begin{bmatrix} 3 & 1 & 0 \\ 0 & 3 & 0 \\ 1 & 1 & 2 \end{bmatrix}, \qquad \chi_B = (x - 3)^2 (x - 2). $$
Với $\lambda = 3$:
$$ B - 3I = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 0 \\ 1 & 1 & -1 \end{bmatrix}, \qquad (B - 3I)^2 = \begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \\ -1 & 0 & 1 \end{bmatrix}. $$
Không gian riêng $E_3$ là đường thẳng của $(1, 0, 1)$, và $G_3 = \ker (B - 3I)^2$ là mặt phẳng $z = x$, sinh bởi $(1, 0, 1)$ và $e_2$. Vectơ $e_2$ là một vectơ riêng suy rộng: $(B - 3I) e_2 = (1, 0, 1)$. Với $\lambda = 2$, $G_2 = E_2$ là đường thẳng của $e_3$, vì $(B - 2I) e_3 = 0$ và bội của $2$ là $1$. Mặt phẳng và đường thẳng cùng nhau sinh ra $\mathbb{R}^3$ (@fig:jor-generalized-spaces ở mục sau).
:::

Không gian riêng $E_3$ của @ex:jor-three có số chiều $1$, nhỏ hơn bội $2$ của nghiệm $3$ của $\chi_B$. Không gian riêng suy rộng $G_3$ có số chiều $2$. Mục sau chứng minh rằng điều này luôn xảy ra: số chiều của $G_\lambda$ là bội đại số của $\lambda$.

::: check chk:jor-generalized
Tìm không gian riêng và không gian riêng suy rộng của $\begin{bmatrix} 5 & 1 & 0 \\ 0 & 5 & 0 \\ 0 & 0 & 5 \end{bmatrix}$ ứng với $\lambda = 5$, và các hạng $r_0, r_1, r_2$ của các lũy thừa của $A - 5I$.
:::
