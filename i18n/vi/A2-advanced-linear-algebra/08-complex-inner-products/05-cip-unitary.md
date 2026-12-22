---
title: Toán tử unita
source: content/A2-advanced-linear-algebra/08-complex-inner-products/05-cip-unitary.md
source_hash: "effac30d"
translator: agent
reviewed_by: ""
---

Các [[orthogonal-matrix|ma trận trực giao]] của A1 giữ nguyên độ dài và góc. Trên $\mathbb{C}$ cùng ý tưởng đó cho các toán tử unita, các phép đối xứng của một không gian tích trong phức. Trong cơ học lượng tử một hệ kín biến đổi theo thời gian bởi một toán tử unita, và biến đổi Fourier là unita.

## Sáu phép kiểm tra tương đương

::: definition def:cip-unitary (Toán tử unita)
Cho $V$ là một không gian tích trong phức hữu hạn chiều. Một toán tử $U$ trên $V$ là một **toán tử unita** khi $\langle Uu, Uv \rangle = \langle u, v \rangle$ với mọi $u$ và $v$ trong $V$. Một ma trận phức vuông $U$ là một **ma trận unita** khi $U^*U = I$.
:::

::: lean def:cip-unitary
:::

Theo định lý sau, một toán tử là unita khi và chỉ khi ma trận của nó trong một cơ sở trực chuẩn là unita.

::: theorem thm:cip-unitary-equivalent (Các phép kiểm tra toán tử unita)
Cho $U$ là một toán tử trên một không gian tích trong phức $V$ có số chiều hữu hạn $n$. Các điều sau tương đương:

1. $U$ là unita: $\langle Uu, Uv \rangle = \langle u, v \rangle$ với mọi $u$ và $v$;
2. $\lVert Uv \rVert = \lVert v \rVert$ với mọi $v$;
3. $U^*U = I$;
4. $U$ khả nghịch và $U^{-1} = U^*$;
5. $U$ gửi mỗi cơ sở trực chuẩn của $V$ tới một cơ sở trực chuẩn;
6. ma trận của $U$ trong một cơ sở trực chuẩn nào đó có các cột trực chuẩn.
:::

::: proof
(1) suy ra (2): đặt $u = v$. (2) suy ra (1) theo đẳng thức phân cực, như @sec:cip-orthonormal đã chỉ ra sau @prop:cip-polarization.

(1) suy ra (3): với mọi $u$ và $v$,
$$ \langle U^*Uu, v \rangle = \langle Uu, Uv \rangle = \langle u, v \rangle , $$
theo @eq:cip-adjoint với $w = Uu$. Vậy $\langle (U^*U - I)u, v \rangle = 0$ với mọi $v$, và $U^*Uu = u$. (3) suy ra (1): $\langle Uu, Uv \rangle = \langle U^*Uu, v \rangle = \langle u, v \rangle$.

(3) và (4) tương đương vì $V$ hữu hạn chiều: nếu $U^*U = I$ thì $U$ đơn ánh, nên $U$ khả nghịch, và $U^* = U^*UU^{-1} = U^{-1}$.

(1) suy ra (5): nếu $e_1, \dots, e_n$ trực chuẩn thì $\langle Ue_j, Ue_k \rangle = \langle e_j, e_k \rangle$, nên $Ue_1, \dots, Ue_n$ là một danh sách trực chuẩn gồm $n$ vectơ, tức là một cơ sở.

(5) suy ra (6): cố định một cơ sở trực chuẩn $e_1, \dots, e_n$. Cột $k$ của ma trận của $U$ chứa các tọa độ của $Ue_k$. Theo @eq:cip-parseval tích trong của hai cột bằng tích trong của hai vectơ $Ue_j$ và $Ue_k$, bằng 1 hoặc 0.

(6) suy ra (3): cho $M$ là ma trận của $U$ trong một cơ sở trực chuẩn, có các cột trực chuẩn. Phần tử $(j, k)$ của $M^*M$ là tích trong của các cột $j$ và $k$, nên $M^*M = I$. Theo @sec:cip-adjoint ma trận của $U^*$ trong cùng cơ sở đó là $M^*$, nên ma trận của $U^*U$ là $M^*M = I$, và $U^*U = I$.
:::

::: lean thm:cip-unitary-equivalent
:::

Phép kiểm tra 6 là phép nên dùng cho một ma trận. Phép kiểm tra 2 nói rằng $U$ giữ nguyên khoảng cách, và phép kiểm tra 4 làm cho việc tìm nghịch đảo không tốn gì.

::: check chk:cip-unitary
Ma trận $\frac{1}{\sqrt2}\begin{pmatrix} 1 & i \\ i & 1 \end{pmatrix}$ có unita không? Dùng phép kiểm tra 6.
:::

Tích và nghịch đảo của các toán tử unita là unita, vì $(UV)^*UV = V^*U^*UV = V^*V = I$ và $(U^{-1})^* = (U^*)^* = U$. Vậy các ma trận unita cỡ $n \times n$ lập thành một nhóm, [nhóm unita]{.idx} $\mathrm{U}(n)$. Với $n = 1$ nó là đường tròn đơn vị. Một ma trận unita thực là một ma trận trực giao (@def:orthogonal-matrix, A1). Phép kiểm tra 3 cho $|\det U|^2 = 1$.

## Trị riêng trên đường tròn đơn vị

Cho $Uv = \lambda v$ với $v \neq 0$. Khi đó $\lVert v \rVert = \lVert Uv \rVert = |\lambda|\,\lVert v \rVert$, nên $|\lambda| = 1$. Mọi trị riêng của một toán tử unita nằm trên đường tròn đơn vị. @fig:cip-unitary-spectrum cho thấy điều này với một ma trận unita ngẫu nhiên cấp 10, và với ma trận Fourier của @sec:cip-fourier.

::: figure fig:cip-unitary-spectrum {fig=a2-cip-unitary-spectrum width=0.95}
Các trị riêng của hai ma trận unita, được vẽ trong mặt phẳng phức cùng với đường tròn đơn vị. Bên trái: một ma trận unita ngẫu nhiên cấp 10 có mười trị riêng (tô màu), tất cả nằm trên đường tròn. Bên phải: ma trận Fourier cấp 8 chỉ có các trị riêng $1$, $-1$, $i$ và $-i$, với các bội được ghi bên cạnh, vì lũy thừa bậc bốn của nó là $I$.
:::

Các vectơ riêng ứng với các trị riêng khác nhau thì trực giao. Cho $Uu = \lambda u$ và $Uv = \mu v$ với $\lambda \neq \mu$. Khi đó
$$ \langle u, v \rangle = \langle Uu, Uv \rangle = \overline{\lambda}\mu\,\langle u, v \rangle . $$
Vì $|\lambda| = 1$, $\overline{\lambda} = 1/\lambda$, nên $\overline{\lambda}\mu = \mu/\lambda \neq 1$. Do đó $\langle u, v \rangle = 0$.

::: example ex:cip-rotation (Một phép quay trên $\mathbb{C}$)
Phép quay $R = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$ là trực giao, nên nó là unita. Với $0 < \theta < \pi$ nó không có vectơ riêng thực, vì nó xoay mọi đường thẳng của $\mathbb{R}^2$. Trên $\mathbb{C}$ nó có hai vectơ riêng:
$$ R\begin{pmatrix} 1 \\ -i \end{pmatrix} = \begin{pmatrix} \cos\theta + i\sin\theta \\ \sin\theta - i\cos\theta \end{pmatrix} = e^{i\theta}\begin{pmatrix} 1 \\ -i \end{pmatrix}, \qquad R\begin{pmatrix} 1 \\ i \end{pmatrix} = e^{-i\theta}\begin{pmatrix} 1 \\ i \end{pmatrix} . $$
Các vectơ riêng trực giao: $\langle (1, -i), (1, i) \rangle = 1 + i^2 = 0$. Trong cơ sở trực chuẩn $(1, \mp i)/\sqrt2$ phép quay là ma trận chéo.
:::

Theo định lý phổ của Chương 9, mọi toán tử unita có một cơ sở trực chuẩn gồm các vectơ riêng. Trên $\mathbb{R}$ điều này sai, như phép quay cho thấy.

## Tương đương unita

Cho $T$ là một toán tử trên $V$ với ma trận $A$ trong một cơ sở trực chuẩn $e_1, \dots, e_n$. Trong một cơ sở trực chuẩn thứ hai $f_1, \dots, f_n$ nó có ma trận $B = P^{-1}AP$, trong đó cột $k$ của $P$ chứa các tọa độ của $f_k$ trong cơ sở $e$. Các cột của $P$ trực chuẩn theo @eq:cip-parseval, nên $P$ là unita và
$$ B = P^*AP . $$ {#eq:cip-unitary-equivalence}
Hai ma trận liên hệ theo cách này là [tương đương unita]{.idx}. Tương đương unita giữ nguyên chuyển vị liên hợp, $B^* = P^*A^*P$, còn đồng dạng thông thường thì không. Chương 9 chỉ ra rằng một ma trận tương đương unita với một ma trận chéo khi và chỉ khi $A^*A = AA^*$.
