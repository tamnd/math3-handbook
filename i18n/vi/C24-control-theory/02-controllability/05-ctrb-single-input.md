---
title: Một đầu vào và dạng điều khiển được
source: content/C24-control-theory/02-controllability/05-ctrb-single-input.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Phương trình $y'' + a_1 y' + a_2 y = u$ của một vật nặng gắn vào lò xo, có ma sát, trở thành một hệ với trạng thái $z = (y, y')$:
$$ z' = \begin{bmatrix} 0 & 1 \\ -a_2 & -a_1 \end{bmatrix} z + \begin{bmatrix} 0 \\ 1 \end{bmatrix} u . $$
Ở đây $\mathcal{C} = \begin{bmatrix} 0 & 1 \\ 1 & -a_1 \end{bmatrix}$ có định thức $-1$, nên cặp này điều khiển được với mọi $a_1$ và $a_2$. Mục này chỉ ra điều ngược lại: trong những tọa độ thích hợp, mọi cặp điều khiển được với một đầu vào đều là một phương trình cấp $n$ như vậy. Các tọa độ này là duy nhất, và Chương 4 dùng chúng để đặt các trị riêng của $A + bk$.

## Định lý

Với $m = 1$, ta viết $b$ cho cột $B$. Cho đa thức đặc trưng của $A$ là
$$ \chi_A(s) = \det(sI - A) = s^n + a_1 s^{n-1} + \dots + a_{n-1} s + a_n , $$
và cho $A_c$ là ma trận cỡ $n \times n$ có các số một ở ngay trên đường chéo, hàng cuối là $(-a_n, -a_{n-1}, \dots, -a_1)$, và số không ở mọi chỗ khác. Nhắc lại vectơ cyclic từ @def:rcf-cyclic-subspace: $b$ là cyclic đối với $A$ nếu $b, Ab, A^2 b, \dots$ sinh ra $\mathbb{R}^n$.

::: theorem thm:ctrb-companion (Dạng điều khiển được) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $b \in \mathbb{R}^n$.

1. Cặp $(A, b)$ điều khiển được khi và chỉ khi $b$ là một vectơ cyclic của $A$. Một $b$ như vậy tồn tại khi và chỉ khi [[minimal-polynomial|đa thức tối tiểu]] của $A$ bằng $\chi_A$.
2. Nếu $(A, b)$ điều khiển được, thì có đúng một ma trận khả nghịch $S$ với
$$ S^{-1} A S = A_c , \qquad S^{-1} b = e_n . $$ {#eq:ctrb-controller-form}
Ma trận đó là $S = \mathcal{C}(A, b) \, \mathcal{C}(A_c, e_n)^{-1}$.
3. Trong các tọa độ $z = S^{-1} x$, hệ có dạng $z_k' = z_{k+1}$ với $k < n$, và $z_1$ là nghiệm của
$$ z_1^{(n)} + a_1 z_1^{(n-1)} + \dots + a_{n-1} z_1' + a_n z_1 = u . $$ {#eq:ctrb-order-n}
:::

::: proof
Phần 1. Theo @thm:minp-cayley-hamilton, bao tuyến tính của $b, Ab, A^2 b, \dots$ là bao tuyến tính của $n$ cột của $\mathcal{C}(A, b) = [b, Ab, \dots, A^{n-1} b]$. Vậy $b$ là cyclic khi và chỉ khi ma trận này có hạng $n$, và theo @thm:ctrb-kalman điều đó chính là tính điều khiển được. Theo @cor:rcf-cyclic-test, $A$ có một vectơ cyclic khi và chỉ khi đa thức tối tiểu của nó bằng $\chi_A$.

Phần 2, sự tồn tại. Đặt $v_n = b$ và $v_k = A v_{k+1} + a_{n-k} b$ với $k = n - 1, \dots, 1$. Bằng quy nạp,
$$ v_k = A^{n-k} b + a_1 A^{n-k-1} b + \dots + a_{n-k} b . $$
Vậy $v_k$ là $A^{n-k} b$ cộng một tổ hợp của các lũy thừa thấp hơn. Các vectơ $v_n, v_{n-1}, \dots, v_1$ nhận được từ $b, Ab, \dots, A^{n-1} b$ qua một phép đổi tam giác với các số một trên đường chéo, nên chúng tạo thành một cơ sở, và $S = [v_1, \dots, v_n]$ khả nghịch. Với $k \ge 2$, định nghĩa cho $A v_k = v_{k-1} - a_{n-k+1} v_n$. Với $k = 1$,
$$ A v_1 = A^n b + a_1 A^{n-1} b + \dots + a_{n-1} A b = \chi_A(A) b - a_n b = -a_n v_n $$
theo @thm:minp-cayley-hamilton. Cột $k$ của $S^{-1} A S$ chứa các tọa độ của $A v_k$ trong cơ sở này: $-a_n e_n$ với $k = 1$, và $e_{k-1} - a_{n-k+1} e_n$ với $k \ge 2$. Đó là các cột của $A_c$. Ngoài ra $S^{-1} b = S^{-1} v_n = e_n$.

Phần 2, tính duy nhất. Cho $S$ thỏa mãn @eq:ctrb-controller-form. Theo @eq:ctrb-coordinates, $\mathcal{C}(A_c, e_n) = S^{-1} \mathcal{C}(A, b)$. Cả hai ma trận đều có hạng $n$, nên $S = \mathcal{C}(A, b) \, \mathcal{C}(A_c, e_n)^{-1}$, và không thể có $S$ nào khác.

Phần 3. Các hàng của $z' = A_c z + e_n u$ là $z_k' = z_{k+1}$ với $k < n$ và $z_n' = -a_n z_1 - \dots - a_1 z_n + u$. Các hàng đầu cho $z_k = z_1^{(k-1)}$, nên $z_1$ có $n - 1$ đạo hàm liên tục, và $z_1^{(n-1)} = z_n$ liên tục tuyệt đối. Hàng cuối trở thành @eq:ctrb-order-n, với hầu hết mọi $t$.
:::

Cặp $(A_c, e_n)$ là **dạng chính tắc điều khiển được** của $(A, b)$. Nó chỉ phụ thuộc vào $\chi_A$. Mọi cặp điều khiển được $(A, b)$ có cùng đa thức đặc trưng đều có cùng dạng điều khiển được, nên hai cặp như vậy liên hệ với nhau qua một phép đổi tọa độ duy nhất.

So sánh với @thm:rcf-cyclic-companion. Trong cơ sở $b, Ab, \dots, A^{n-1} b$, ma trận của $A$ là ma trận đồng hành $C(\chi_A)$ của A2, với các số một ở ngay dưới đường chéo và cột cuối là $(-a_n, \dots, -a_1)$, và $b$ trở thành $e_1$. Dạng điều khiển được là ma trận chuyển vị, $A_c = C(\chi_A)^{\mathsf T}$, với đầu vào ở tọa độ cuối. Ma trận chuyển vị là dạng biến thành một phương trình duy nhất @eq:ctrb-order-n, và tập sách này dùng nó từ đây về sau.

::: example ex:ctrb-controller-form (Một dạng điều khiển được tính bằng tay)
Cho $A = \begin{bmatrix} 1 & 1 \\ 0 & 2 \end{bmatrix}$ và $b = e_2$. Khi đó $Ab = (1, 2)^{\mathsf T}$, $\det \mathcal{C}(A, b) = -1$, và $\chi_A(s) = (s - 1)(s - 2) = s^2 - 3s + 2$. Vậy $a_1 = -3$, $a_2 = 2$ và
$$ A_c = \begin{bmatrix} 0 & 1 \\ -2 & 3 \end{bmatrix} , \qquad v_2 = b = \begin{bmatrix} 0 \\ 1 \end{bmatrix} , \qquad v_1 = Ab - 3b = \begin{bmatrix} 1 \\ -1 \end{bmatrix} , \qquad S = \begin{bmatrix} 1 & 0 \\ -1 & 1 \end{bmatrix} . $$
Kiểm tra: $AS = \begin{bmatrix} 0 & 1 \\ -2 & 2 \end{bmatrix} = S A_c$. Trong các tọa độ mới $z_1 = x_1$, và $z_1'' - 3 z_1' + 2 z_1 = u$.
:::

Với một đầu vào, không thể bỏ điều kiện về đa thức tối tiểu. Với $A = I_2$, đa thức tối tiểu là $s - 1$, còn $\chi_A(s) = (s - 1)^2$. Mỗi $b$ cho $Ab = b$, nên $\mathcal{C}(A, b)$ có hạng nhiều nhất là $1$, và không có một đầu vào duy nhất nào điều khiển được hệ này. Với hai đầu vào, $B = I_2$ thỏa mãn.

::: check chk:ctrb-single-input
1. Viết dạng điều khiển được của $A = \operatorname{diag}(-1, -2)$ với $b = (1, 1)^{\mathsf T}$, và phương trình @eq:ctrb-order-n.
2. Với những số thực $\lambda_1, \lambda_2$ nào thì $A = \operatorname{diag}(\lambda_1, \lambda_2)$ có một vectơ cyclic?
3. Trong @ex:ctrb-controller-form, tính $\mathcal{C}(A_c, e_2)$ và kiểm tra công thức $S = \mathcal{C}(A, b) \, \mathcal{C}(A_c, e_2)^{-1}$.
:::
