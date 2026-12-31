---
title: Phần mà ta không điều khiển được
source: content/C24-control-theory/02-controllability/04-ctrb-decomposition.md
source_hash: "6545fd71"
translator: agent
reviewed_by: ""
---

Trong @ex:ctrb-tanks với lưu lượng vào ở bể giữa, hiệu $x_1 - x_3$ tuân theo $(x_1 - x_3)' = -(x_1 - x_3)$, dù điều khiển làm gì đi nữa. Hai hướng còn lại thì điều khiển được. Mục này chỉ ra rằng mọi cặp đều tách ra theo cách này, trong những tọa độ thích hợp, và nó cho một tiêu chuẩn bằng vectơ riêng để tìm phần mà ta không điều khiển được.

## Phép phân tích

Cho $V = \operatorname{im} \mathcal{C}(A, B)$ là không gian tới được và $r = \dim V$. Không gian $V$ chứa $\operatorname{im} B$. Nó là một [[invariant-subspace|không gian con bất biến]] của $A$: các cột của $A \cdot A^k B$ là các cột của $\mathcal{C}(A, B)$ với $k < n - 1$, và $A^n B$ là một tổ hợp của $B, \dots, A^{n-1} B$ theo @thm:minp-cayley-hamilton.

::: theorem thm:ctrb-decomposition (Phân tích thành một phần điều khiển được và phần còn lại) {lean="none: chưa có kế hoạch gắn với Lean"}
Có một ma trận khả nghịch $S$ sao cho, với các khối cỡ $r$ và $n - r$,
$$ S^{-1} A S = \begin{bmatrix} A_{11} & A_{12} \\ 0 & A_{22} \end{bmatrix} , \qquad S^{-1} B = \begin{bmatrix} B_1 \\ 0 \end{bmatrix} , $$ {#eq:ctrb-decomposition}
và cặp $(A_{11}, B_1)$ điều khiển được. Ở đây cho phép $r = n$, khi đó không có khối thứ hai, và cho phép $r = 0$, khi đó không có khối thứ nhất; trường hợp sau xảy ra khi và chỉ khi $B = 0$. Giả sử một ma trận khả nghịch $S'$ cho dạng @eq:ctrb-decomposition với một cặp thứ nhất điều khiển được có cỡ $r'$ nào đó. Khi đó $r' = r$, $r$ cột đầu tiên của $S'$ sinh ra $V$, và ma trận mới $A_{22}'$ đồng dạng với $A_{22}$. Vậy [[characteristic-polynomial|đa thức đặc trưng]] của $A_{22}$, và do đó các trị riêng của nó cùng với bội của chúng, chỉ phụ thuộc vào $(A, B)$.
:::

::: proof
Sự tồn tại. Chọn một cơ sở $v_1, \dots, v_r$ của $V$, mở rộng nó thành một cơ sở $v_1, \dots, v_n$ của $\mathbb{R}^n$, và cho $S$ là ma trận có các cột này. Cột $j$ của $S^{-1} A S$ chứa các tọa độ của $A v_j$. Với $j \le r$, vectơ $A v_j$ nằm trong $V$, nên $n - r$ tọa độ cuối của nó bằng không. Các cột của $B$ nằm trong $V$, nên $n - r$ hàng cuối của $S^{-1} B$ bằng không. Viết $\tilde A$ và $\tilde B$ cho hai ma trận của @eq:ctrb-decomposition. Khi đó $\tilde A^k \tilde B$ có khối trên $A_{11}^k B_1$ và khối dưới $0$. Theo @eq:ctrb-coordinates, ma trận $\mathcal{C}(\tilde A, \tilde B)$ có hạng $r$, nên khối trên $[B_1, A_{11} B_1, \dots, A_{11}^{n-1} B_1]$ của nó có hạng $r$. Vì $r \le n$, @thm:minp-cayley-hamilton áp dụng cho $A_{11}$ chỉ ra rằng $r$ khối đầu tiên sinh ra cùng một không gian. Vậy $\operatorname{rank} \mathcal{C}(A_{11}, B_1) = r$, và $(A_{11}, B_1)$ điều khiển được theo @thm:ctrb-kalman. Nếu $r = 0$, thì $\operatorname{im} B \subseteq V = \{0\}$; ngược lại, $B = 0$ cho $V = \{0\}$.

Tính duy nhất. Giả sử $S'$ cho dạng này với một cặp thứ nhất điều khiển được có cỡ $r'$. Như trên, $\mathcal{C}(\tilde A', \tilde B')$ có khối trên với hạng $r'$, nên ảnh của nó là $\mathbb{R}^{r'} \times \{0\}$. Theo @eq:ctrb-coordinates, $V = S' (\mathbb{R}^{r'} \times \{0\})$, tức là bao tuyến tính của $r'$ cột đầu tiên của $S'$. Do đó $r' = r$. Đặt $M = S^{-1} S'$. Ma trận này biến $\mathbb{R}^r \times \{0\}$ lên chính nó, nên nó có dạng khối dưới đây, với $P$ và $R$ khả nghịch, và
$$ M = \begin{bmatrix} P & Q \\ 0 & R \end{bmatrix} , \qquad M^{-1} = \begin{bmatrix} P^{-1} & -P^{-1} Q R^{-1} \\ 0 & R^{-1} \end{bmatrix} , \qquad \tilde A' = M^{-1} \tilde A M . $$
Khối dưới bên phải của $M^{-1} \tilde A M$ là $R^{-1} A_{22} R$. Vậy $A_{22}' = R^{-1} A_{22} R$, và các [[similar-matrices|ma trận đồng dạng]] có cùng đa thức đặc trưng.
:::

Dạng @eq:ctrb-decomposition là phần điều khiển được của **phân tích Kalman**. Trong các tọa độ $z = S^{-1} x = (z_1, z_2)$, hệ có dạng
$$ z_1' = A_{11} z_1 + A_{12} z_2 + B_1 u , \qquad z_2' = A_{22} z_2 . $$
Điều khiển tác động lên $z_1$, còn $z_2$ biến đổi độc lập với nó, như @fig:ctrb-decomposition cho thấy. Các khối $A_{11}$, $A_{12}$ và $B_1$ không duy nhất. Một phép đổi với $Q \ne 0$ hoặc $P \ne I$ làm chúng thay đổi, và chỉ $V$ và lớp đồng dạng của $A_{22}$ là giữ nguyên.

::: figure fig:ctrb-decomposition {fig=c24-ctrb-decomposition width=0.7}
Phép phân tích @eq:ctrb-decomposition dưới dạng một sơ đồ. Đầu vào $u$ đi vào khối của $z_1$. Khối của $z_2$ tác động lên $z_1$ qua $A_{12}$, nhưng không có mũi tên nào đi vào khối này.
:::

## Tiêu chuẩn Hautus

::: theorem thm:ctrb-hautus (Tiêu chuẩn Hautus) {lean="none: chưa có kế hoạch gắn với Lean"}
Với $\lambda \in \mathbb{C}$, hạng của ma trận phức $[\lambda I - A, B]$ cỡ $n \times (n + m)$ nhỏ hơn $n$ khi và chỉ khi $\lambda$ là một trị riêng của $A_{22}$ trong @eq:ctrb-decomposition. Đặc biệt, $(A, B)$ điều khiển được khi và chỉ khi
$$ \operatorname{rank}_{\mathbb{C}} [\lambda I - A, B] = n \qquad \text{với mọi trị riêng } \lambda \in \mathbb{C} \text{ của } A . $$ {#eq:ctrb-hautus}
Hạng nhỏ hơn $n$ khi và chỉ khi có một vectơ hàng phức $q \ne 0$ với $qA = \lambda q$ và $qB = 0$.
:::

::: proof
Câu cuối đúng vì các hàng của $[\lambda I - A, B]$ phụ thuộc tuyến tính trên $\mathbb{C}$ khi và chỉ khi có một $q \ne 0$ với $q (\lambda I - A) = 0$ và $qB = 0$.

Cho $\lambda$ là một trị riêng của $A_{22}$, nên $r < n$. Ma trận $A_{22}^{\mathsf T}$ có cùng trị riêng đó, nên có một vectơ hàng phức $z \ne 0$ với $z A_{22} = \lambda z$. Đặt $q = (0, z) S^{-1}$. Khi đó $q \ne 0$, $qB = (0, z) S^{-1} B = z \cdot 0 = 0$, và $q A S = (0, z) S^{-1} A S = (0, z A_{22}) = \lambda (0, z)$, nên $qA = \lambda q$.

Ngược lại, cho $q \ne 0$ với $qA = \lambda q$ và $qB = 0$, và viết $qS = (q_1, q_2)$. Từ $qB = 0$ ta được $q_1 B_1 = 0$, và từ $qAS = \lambda qS$ ta được $q_1 A_{11} = \lambda q_1$. Khi đó $q_1 A_{11}^k B_1 = \lambda^k q_1 B_1 = 0$ với mọi $k$, nên $q_1 \mathcal{C}(A_{11}, B_1) = 0$. Ma trận thực này có hạng $r$ trên $\mathbb{R}$. Hạng trên $\mathbb{C}$ cũng vậy, vì cả hai đều là cỡ lớn nhất của một định thức con khác không. Vậy $r$ hàng của nó độc lập tuyến tính trên $\mathbb{C}$, và $q_1 = 0$. Khi đó $q_2 \ne 0$, và khối thứ hai của $qAS = \lambda qS$ cho $q_2 A_{22} = \lambda q_2$. Vậy $\lambda$ là một trị riêng của $A_{22}$.

Về @eq:ctrb-hautus: nếu $\lambda$ không là trị riêng của $A$, thì $\lambda I - A$ khả nghịch và hạng bằng $n$. Cặp điều khiển được khi và chỉ khi $r = n$, tức là khi không có $A_{22}$ và không có $\lambda$ nào làm hạng giảm xuống.
:::

Điều kiện @eq:ctrb-hautus là **tiêu chuẩn Hautus**. Nó chỉ ra các mode mà điều khiển bỏ sót: các trị riêng của $A_{22}$. Một vectơ hàng $q$ với $qA = \lambda q$ là một vectơ riêng trái của $A$, và tiêu chuẩn nói rằng cặp không điều khiển được khi và chỉ khi có một vectơ riêng trái trực giao với mọi cột của $B$.

::: example ex:ctrb-tanks-hautus (Các bể với lưu lượng vào ở bể giữa)
Với $A$ của @ex:ctrb-tanks và $b = e_2$, hàng $q = (1, 0, -1)$ thỏa $qA = (-1, 0, 1) = -q$ và $qb = 0$. Vậy tiêu chuẩn Hautus không thỏa mãn tại $\lambda = -1$. Để có một phép phân tích, lấy cơ sở $e_2$, $e_1 + e_3$ của $V$ và thêm $e_1 - e_3$. Khi đó $A e_2 = -2 e_2 + (e_1 + e_3)$, $A(e_1 + e_3) = 2 e_2 - (e_1 + e_3)$ và $A(e_1 - e_3) = -(e_1 - e_3)$. Với $S = [e_2, e_1 + e_3, e_1 - e_3]$,
$$ A_{11} = \begin{bmatrix} -2 & 2 \\ 1 & -1 \end{bmatrix} , \qquad A_{12} = 0 , \qquad A_{22} = -1 , \qquad B_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix} . $$
Các trị riêng của $A_{11}$ là $0$ và $-3$, và mode $-1$ mà lưu lượng vào bỏ sót là sự giảm dần của $x_1 - x_3$.
:::

Tiêu chuẩn cần các giá trị phức của $\lambda$. Lấy $A = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$ và $B = 0$. Với mọi $\lambda$ thực, ma trận $\lambda I - A$ có định thức $\lambda^2 + 1 \ne 0$, nên hạng của $[\lambda I - A, B]$ bằng $2$. Nhưng cặp này không điều khiển được, và hạng giảm xuống tại $\lambda = \pm i$.

## Phản hồi và các cặp tổng quát

::: proposition prop:ctrb-generic (Tính điều khiển được khi thêm phản hồi, và với hầu hết mọi cặp) {lean="none: chưa có kế hoạch gắn với Lean"}
1. Với mọi ma trận thực $K$ cỡ $m \times n$, hai cặp $(A, B)$ và $(A + BK, B)$ có cùng không gian tới được. Vậy cặp này điều khiển được khi và chỉ khi cặp kia điều khiển được.
2. Với $n, m \ge 1$, tập các cặp điều khiển được là mở và trù mật trong không gian $\mathbb{R}^{n \times n} \times \mathbb{R}^{n \times m}$ của mọi cặp.
:::

::: proof
Phần 1. Không gian $V$ của $(A, B)$ chứa $\operatorname{im} B$ và bất biến dưới $A$, nên nó bất biến dưới $A + BK$. Bằng quy nạp, mỗi cột của $(A + BK)^k B$ nằm trong $V$, và không gian tới được của $(A + BK, B)$ nằm trong $V$. Vì $A = (A + BK) + B(-K)$, cùng lập luận đó cho bao hàm thức theo chiều kia.

Phần 2. Mỗi phần tử của $\mathcal{C}(A, B)$ là một đa thức theo các phần tử của $A$ và $B$. Cho $p(A, B)$ là tổng bình phương của mọi định thức con cỡ $n \times n$ của $\mathcal{C}(A, B)$. Cặp điều khiển được khi và chỉ khi $p(A, B) > 0$. Vì $p$ liên tục, tập này là mở. Về tính trù mật, cho $N$ là ma trận có các số một ở ngay trên đường chéo và số không ở mọi chỗ khác, và cho $B_0$ là ma trận có cột đầu tiên là $e_n$ và số không ở mọi chỗ khác. Vì $N e_j = e_{j-1}$, ma trận $\mathcal{C}(N, B_0)$ chứa các cột $e_n, e_{n-1}, \dots, e_1$, nên $p(N, B_0) > 0$. Với một cặp cho trước, đặt $f(t) = p((1 - t) A + t N, (1 - t) B + t B_0)$. Đây là một đa thức theo $t$ với $f(1) > 0$, nên nó chỉ có hữu hạn không điểm. Do đó $f(t) > 0$ với mọi $t > 0$ đủ nhỏ, và các cặp điều khiển được này gần $(A, B)$ tùy ý.
:::

Phản hồi giữ nguyên không gian tới được nhưng không giữ nguyên ma trận Gram. Với $n = m = 1$, $A = 0$ và $B = 1$, ta được $W_T = T$. Với $K = -1$, cặp $(-1, 1)$ có $W_T = \int_0^T e^{-2s} \, ds = (1 - e^{-2T})/2$, luôn nhỏ hơn $1/2$. Phần 2 cần $m \ge 1$: khi không có đầu vào, không có cặp nào với $n \ge 1$ điều khiển được.

::: check chk:ctrb-decomposition
1. Với $A = \operatorname{diag}(1, 2)$ và $b = e_1$, hãy cho phép phân tích @eq:ctrb-decomposition và mode mà điều khiển bỏ sót.
2. Áp dụng tiêu chuẩn Hautus cho $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ và $b = e_1$. Giá trị $\lambda$ nào không thỏa mãn, và với $q$ nào?
3. Tìm một $K$ sao cho $A + BK$ có trị riêng kép $-1$ với bộ tích phân kép. Cặp mới có điều khiển được không?
:::
