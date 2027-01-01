---
title: Trung bình của một ma trận trên một nhóm
source: content/A17-matrix-analysis/04-schur-horn/04-shor-pinching.md
source_hash: "9d08c753"
translator: agent
reviewed_by: ""
---

Cho $A \in H_4$ và $W = \operatorname{diag}(1, 1, -1, -1)$. Phép liên hợp bởi $W$ đổi dấu hai khối cỡ $2 \times 2$ nằm ngoài đường chéo và giữ nguyên hai khối trên đường chéo. Vậy trung bình $\tfrac12 (A + WAW^*)$ là $A$ với các khối nằm ngoài đường chéo được thay bằng $0$. Một trung bình của các liên hợp unita của $A$ có thể xóa các phần của một ma trận. Mục này nghiên cứu các trung bình như vậy.

Cố định các cỡ $n_1, \dots, n_k \ge 1$ với $n_1 + \dots + n_k = n$, và viết mỗi ma trận $A$ cỡ $n \times n$ thành các khối $A_{pq}$ cỡ $n_p \times n_q$. **Phép giữ khối chéo** (pinching) của $A$ là ma trận chéo khối
$$ \mathcal{C}(A) = \begin{pmatrix} A_{11} & & 0 \\ & \ddots & \\ 0 & & A_{kk} \end{pmatrix} . $$
Nó giữ các khối trên đường chéo và thay các khối khác bằng $0$. Khi mọi khối đều có cỡ $1$, phép giữ khối chéo là phần chéo $\operatorname{diag}(a_{11}, \dots, a_{nn})$.

::: proposition prop:shor-pinching (Một phép giữ khối chéo là một trung bình) {lean="none: Mathlib có các ma trận khối, nhưng không có trung bình này"}
Cho $\omega = e^{2\pi i/k}$, và cho $W$ là ma trận chéo khối có khối thứ $p$ là $\omega^{p - 1}I_{n_p}$. Khi đó $W$ là unita, và với mỗi ma trận $A$ cỡ $n \times n$
$$ \mathcal{C}(A) = \frac1k \sum_{m = 0}^{k - 1} W^mAW^{-m} . $$
Nếu $A \in H_n$, thì $\mathcal{C}(A) \in H_n$ và $\lambda(\mathcal{C}(A)) \prec \lambda(A)$.
:::

::: proof
$W$ là ma trận chéo với các phần tử có giá trị tuyệt đối $1$, nên $W^*W = I$. Khối $(p, q)$ của $W^mAW^{-m}$ là $\omega^{m(p - 1)}A_{pq}\omega^{-m(q - 1)} = \omega^{m(p - q)}A_{pq}$. Với một số nguyên $r$,
$$ \sum_{m = 0}^{k - 1} \omega^{mr} = \begin{cases} k & \text{nếu } k \text{ chia hết } r , \\ (\omega^{rk} - 1)/(\omega^r - 1) = 0 & \text{trong trường hợp khác} , \end{cases} $$
vì $\omega^{rk} = 1$. Với $1 \le p, q \le k$, số $k$ chia hết $p - q$ chỉ khi $p = q$. Vậy trung bình có các khối $A_{pp}$ trên đường chéo và $0$ ở những chỗ khác.

Cho $A \in H_n$. Mỗi $W^mAW^{-m} = W^mA(W^m)^*$ là ma trận Hermite có các trị riêng của $A$, nên trung bình là ma trận Hermite. Đặt $f_j(X) = \lambda_1(X) + \dots + \lambda_j(X)$. Với $X \in H_n$ và $c \ge 0$, ta có $f_j(cX) = cf_j(X)$. Vậy phần 1 của @cor:wmin-fan-sum, dùng $k - 1$ lần, cho
$$ f_j(\mathcal{C}(A)) \le \sum_{m = 0}^{k - 1} f_j\Big(\frac1k W^mAW^{-m}\Big) = \frac1k \sum_{m = 0}^{k - 1} f_j(A) = f_j(A) . $$
Vết của $\mathcal{C}(A)$ và của $A$ bằng nhau, nên $\lambda(\mathcal{C}(A)) \prec \lambda(A)$.
:::

Vì $W^k = I$, các ma trận $I, W, \dots, W^{k - 1}$ tạo thành một nhóm, và phép giữ khối chéo là trung bình của $A$ trên nhóm này. Với các khối cỡ $1$, mệnh đề lại cho định lý Schur: các trị riêng của $\operatorname{diag}(a_{11}, \dots, a_{nn})$ là các phần tử chéo.

## Một ví dụ với hai khối

Với $k = 2$, ta có $\omega = -1$, nên $W = \operatorname{diag}(I_{n_1}, -I_{n_2})$ và $\mathcal{C}(A) = \tfrac12 (A + WAW^*)$. Lấy
$$ A = \begin{pmatrix} 2 & 1 & 1 & 0 \\ 1 & 2 & 0 & 1 \\ 1 & 0 & 2 & 1 \\ 0 & 1 & 1 & 2 \end{pmatrix} $$
với hai khối cỡ $2$, như trong @fig:shor-pinching. Ở đây $A = 2I + G$, trong đó $G$ là ma trận kề của một chu trình độ dài $4$. Các vectơ $(1, 1, 1, 1)$, $(1, -1, -1, 1)$, $(1, 0, 0, -1)$ và $(0, 1, -1, 0)$ là các vectơ riêng của $A$, và các trị riêng của nó là $4, 0, 2, 2$. Phép giữ khối chéo gồm hai bản sao của $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$, nên $\lambda(\mathcal{C}(A)) = (3, 3, 1, 1)$. Các tổng riêng $3, 6, 7, 8$ nhiều nhất bằng $4, 6, 8, 8$, như mệnh đề nói.

::: figure fig:shor-pinching {fig=a17-shor-pinching width=0.95}
Ma trận $A$ của ví dụ, liên hợp $WAW^*$ với $W = \operatorname{diag}(1, 1, -1, -1)$, và trung bình $\mathcal{C}(A)$ của chúng. Hai khối tô bóng trên đường chéo là như nhau trong cả ba ma trận. Các phần tử nằm ngoài các khối chéo đổi dấu trong $WAW^*$, và chúng triệt tiêu nhau trong trung bình.
:::

Với nhiều khối hơn, nói chung một trung bình của hai liên hợp là không đủ. Lấy $n = 3$, các khối cỡ $1$, và $A = \tfrac13 \mathbf{1}\mathbf{1}^T$, có hạng $1$. Khi đó $\mathcal{C}(A) = \tfrac13 I$ có hạng $3$. Một trung bình $tUAU^* + (1 - t)VAV^*$ có hạng nhiều nhất là $2$, nên nó không bao giờ là $\mathcal{C}(A)$. Ở đây mệnh đề dùng ba liên hợp.

## Trung bình và tính trội

Chứng minh của @prop:shor-pinching chỉ dùng sự kiện $\mathcal{C}(A)$ là một trung bình của các liên hợp unita của $A$. Với hai ma trận Hermite, việc là một trung bình như vậy tương đương với tính trội của các trị riêng.

::: theorem thm:shor-uhlmann (Trung bình của các liên hợp unita) {lean="none: Mathlib không có tính trội"}
Cho $A, B \in H_n$. Khi đó $\lambda(A) \prec \lambda(B)$ khi và chỉ khi có các ma trận unita $U_1, \dots, U_m$ và các số $t_1, \dots, t_m \ge 0$ với $t_1 + \dots + t_m = 1$ và
$$ A = \sum_{i = 1}^m t_iU_iBU_i^* . $$
:::

::: proof
Cho $A = \sum_i t_iU_iBU_i^*$. Như trong chứng minh của @prop:shor-pinching, phần 1 của @cor:wmin-fan-sum cho $f_j(A) \le \sum_i t_if_j(U_iBU_i^*) = f_j(B)$ với mỗi $j$. Các vết bằng nhau, vì $\operatorname{tr}(U_iBU_i^*) = \operatorname{tr} B$ và $\sum_i t_i = 1$. Vậy $\lambda(A) \prec \lambda(B)$.

Ngược lại, cho $a = \lambda(A) \prec b = \lambda(B)$. Theo phần 4 của @thm:majz-hlp, $a = \sum_i t_iP_ib$ với các ma trận hoán vị $P_i$, $t_i \ge 0$ và $\sum_i t_i = 1$. Với một ma trận hoán vị $P$, ta có $\operatorname{diag}(Pb) = P\operatorname{diag}(b)P^T$, nên $\operatorname{diag}(a) = \sum_i t_iP_i \operatorname{diag}(b) P_i^T$. Theo định lý phổ, $A = V\operatorname{diag}(a)V^*$ và $B = Y\operatorname{diag}(b)Y^*$ với $V$ và $Y$ unita. Khi đó
$$ A = \sum_i t_i \, VP_i \operatorname{diag}(b) P_i^TV^* = \sum_i t_iU_iBU_i^* , \qquad U_i = VP_iY^* , $$
và mỗi $U_i$ là unita.
:::

Các ma trận $D = (|u_{ij}|^2)$ của định lý Schur là ngẫu nhiên kép, nhưng không phải mọi ma trận ngẫu nhiên kép đều có dạng này. Lấy
$$ M = \frac12 \begin{pmatrix} 1 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 1 \end{pmatrix} , $$
một ma trận ngẫu nhiên kép. Cho $U$ là một ma trận cỡ $3 \times 3$ với $|u_{ij}|^2 = m_{ij}$. Khi đó $u_{13} = u_{31} = 0$, nên trong hàng $1$ và hàng $3$ của $U$, chỉ các phần tử của cột $2$ mới có thể cùng khác $0$. Tích trong của hai hàng này là $\overline{u_{12}}\,u_{32}$, có giá trị tuyệt đối $1/2$. Vậy hai hàng này không trực giao, và $U$ không unita. Do đó $M$ không phải là ma trận ngẫu nhiên unita.

::: check chk:shor-pinching
1. Tìm phép giữ khối chéo của $\begin{pmatrix} 1 & 2 & 3 \\ 2 & 4 & 5 \\ 3 & 5 & 6 \end{pmatrix}$ với các khối cỡ $1$ và $2$, và ma trận $W$ của mệnh đề.
2. Với $k = 3$, viết ra $\omega^{m(p - q)}$ với $m = 0, 1, 2$ khi $p - q = 1$, và kiểm tra rằng tổng bằng $0$.
3. Viết $\operatorname{diag}(2, 1, 0)$ thành một trung bình của các liên hợp unita của $\operatorname{diag}(3, 0, 0)$.
:::
