---
title: Thời gian rời rạc
source: content/C24-control-theory/06-linear-quadratic-regulator/08-lqrg-discrete.md
source_hash: "c02f2c2c"
translator: agent
reviewed_by: ""
---

Một máy tính đặt một điều khiển mới một lần trong mỗi chu kỳ, như trong @prop:fbck-sampling. Khi đó trạng thái tuân theo $x_{k+1} = A x_k + B u_k$, và chi phí là một tổng. Lấy một biến trạng thái với $x_{k+1} = 2 x_k + u_k$ và chi phí $\sum_k (x_k^2 + u_k^2)$. Nếu chi phí tốt nhất từ $x$ khi còn $j$ bước là $p_j x^2$ thì thêm một bước có chi phí $\min_u \bigl( x^2 + u^2 + p_j (2x + u)^2 \bigr)$. Giá trị nhỏ nhất đạt tại $u = -2 p_j x / (1 + p_j)$, và giá trị đó là $p_{j+1} x^2$ với $p_{j+1} = 1 + 4 p_j / (1 + p_j)$. Không có phương trình vi phân nào: phương trình Riccati trở thành một ánh xạ.

## Ánh xạ Riccati

Dữ liệu là $A \in \mathbb{R}^{n \times n}$, $B \in \mathbb{R}^{n \times m}$, một ma trận đối xứng $Q \succeq 0$ và một ma trận đối xứng $R \succ 0$. Với một ma trận đối xứng $X \succeq 0$, ma trận $M_X = R + B^{\mathsf T} X B$ xác định dương. Đặt
$$ \mathcal{F}(X) = Q + A^{\mathsf T} X A - A^{\mathsf T} X B \, M_X^{-1} B^{\mathsf T} X A , \qquad K_X = -M_X^{-1} B^{\mathsf T} X A . $$ {#eq:lqrg-riccati-map}
Ta gọi $\mathcal{F}$ là ánh xạ Riccati. Dạng rời rạc của bình phương là đẳng thức
$$ x^{\mathsf T} Q x + u^{\mathsf T} R u + (Ax + Bu)^{\mathsf T} X (Ax + Bu) = x^{\mathsf T} \mathcal{F}(X) x + (u - K_X x)^{\mathsf T} M_X (u - K_X x) $$ {#eq:lqrg-discrete-square}
với mọi $x \in \mathbb{R}^n$ và $u \in \mathbb{R}^m$. Để kiểm tra đẳng thức này, khai triển cả hai vế và dùng $M_X K_X = -B^{\mathsf T} X A$. Với $u = Kx$ cho một độ lợi $K$, và $A_K = A + BK$, nó có dạng
$$ Q + K^{\mathsf T} R K + A_K^{\mathsf T} X A_K = \mathcal{F}(X) + (K - K_X)^{\mathsf T} M_X (K - K_X) . $$ {#eq:lqrg-discrete-any-gain}
Vậy $\mathcal{F}(X)$ là ma trận nhỏ nhất trong các ma trận ở vế trái, và nó đạt được tại $K = K_X$. Từ đó suy ra ba kết quả. Thứ nhất, $\mathcal{F}(X) = Q + K_X^{\mathsf T} R K_X + A_{K_X}^{\mathsf T} X A_{K_X} \succeq 0$. Thứ hai, $\mathcal{F}$ đơn điệu: nếu $X \preceq Y$ thì $\mathcal{F}(X) \preceq Q + K_Y^{\mathsf T} R K_Y + A_{K_Y}^{\mathsf T} X A_{K_Y} \preceq \mathcal{F}(Y)$. Thứ ba, $\mathcal{F}$ liên tục trên các ma trận nửa xác định dương.

::: proposition prop:lqrg-discrete-finite (Thời hạn hữu hạn rời rạc) {lean="none: Mathlib chưa có các hệ điều khiển"}
Cho $N \ge 1$ và $S \succeq 0$, và cho chi phí của một dãy điều khiển $u_0, \dots, u_{N-1}$ là
$$ J_N(x_0, u) = \sum_{k=0}^{N-1} \bigl( x_k^{\mathsf T} Q x_k + u_k^{\mathsf T} R u_k \bigr) + x_N^{\mathsf T} S x_N . $$
Đặt $P_N = S$ và $P_k = \mathcal{F}(P_{k+1})$ với $k = N - 1, \dots, 0$. Khi đó $P_k \succeq 0$, chi phí nhỏ nhất là $x_0^{\mathsf T} P_0 x_0$, và một điều khiển là tối ưu khi và chỉ khi $u_k = K_{P_{k+1}} x_k$ với mỗi $k$.
:::

::: proof
Theo kết quả thứ nhất, mỗi $P_k$ nửa xác định dương. Áp dụng @eq:lqrg-discrete-square với $X = P_{k+1}$, $x = x_k$ và $u = u_k$. Vì $A x_k + B u_k = x_{k+1}$,
$$ x_k^{\mathsf T} Q x_k + u_k^{\mathsf T} R u_k + x_{k+1}^{\mathsf T} P_{k+1} x_{k+1} - x_k^{\mathsf T} P_k x_k = (u_k - K_{P_{k+1}} x_k)^{\mathsf T} M_{P_{k+1}} (u_k - K_{P_{k+1}} x_k) . $$
Ở vế trái, tổng theo $k = 0, \dots, N - 1$ rút gọn thành $J_N(x_0, u) - x_0^{\mathsf T} P_0 x_0$. Mỗi số hạng ở vế phải lớn hơn hoặc bằng $0$, và nó bằng $0$ khi và chỉ khi $u_k = K_{P_{k+1}} x_k$, vì $M_{P_{k+1}} \succ 0$.
:::

## Thời hạn vô hạn

Một ma trận có mọi trị riêng nằm trong hình tròn đơn vị mở đóng vai trò của một ma trận Hurwitz. Theo @thm:man-gelfand, với một ma trận $F$ như vậy có $c$ và $\theta < 1$ sao cho $\|F^k\| \le c \, \theta^k$ với mọi $k$. Phương trình Lyapunov rời rạc mang tên Stein.

::: lemma lem:lqrg-stein (Phương trình Stein) {lean="none: Mathlib chưa có các phương trình Lyapunov rời rạc"}
Cho mọi trị riêng của $F \in \mathbb{R}^{n \times n}$ nằm trong hình tròn đơn vị mở, và cho $M$ là ma trận đối xứng. Khi đó $X = F^{\mathsf T} X F + M$ có đúng một nghiệm, $X = \sum_{k=0}^\infty (F^{\mathsf T})^k M F^k$. Nếu $M \succeq 0$ thì $X \succeq 0$. Dọc theo $x_{k+1} = F x_k$ ta có $\sum_{k=0}^\infty x_k^{\mathsf T} M x_k = x_0^{\mathsf T} X x_0$.
:::

::: proof
Chuỗi hội tụ, vì các số hạng của nó có chuẩn nhỏ hơn hoặc bằng $c^2 \theta^{2k} \|M\|$. Tổng $X$ của nó thỏa $F^{\mathsf T} X F = X - M$, vì chuỗi của $F^{\mathsf T} X F$ là chuỗi của $X$ bỏ đi số hạng đầu tiên. Nếu $X$ và $Y$ là các nghiệm thì $D = X - Y$ thỏa $D = F^{\mathsf T} D F = (F^{\mathsf T})^k D F^k$ với mọi $k$, và vế phải tiến tới $0$. Hai khẳng định cuối đúng với từng số hạng, vì $x_k^{\mathsf T} M x_k = x_0^{\mathsf T} (F^{\mathsf T})^k M F^k x_0$.
:::

::: theorem thm:lqrg-discrete (Phương trình Riccati đại số rời rạc) {lean="none: Mathlib chưa có các hệ điều khiển"}
Cho $Q \succeq 0$ và $R \succ 0$, và giả sử:

(a) với một $K_0$ nào đó, mọi trị riêng của $A + B K_0$ nằm trong hình tròn đơn vị mở;

(b) mỗi trị riêng $\lambda$ của $A$ mà có một vectơ riêng $v \in \mathbb{C}^n$ với $Q v = 0$ đều thỏa $|\lambda| < 1$.

Khi đó các khẳng định sau đúng.

1. Ánh xạ $\mathcal{F}$ có đúng một điểm bất động $P \succeq 0$.
2. Mọi trị riêng của $A_P = A + B K_P$ nằm trong hình tròn đơn vị mở.
3. Với mỗi $V \succeq 0$, các phần tử lặp $\mathcal{F}^k(V)$ hội tụ tới $P$.
4. Với mỗi $x_0$ và mỗi dãy điều khiển, $\sum_{k=0}^\infty (x_k^{\mathsf T} Q x_k + u_k^{\mathsf T} R u_k) \ge x_0^{\mathsf T} P x_0$, với dấu bằng cho luật điều khiển $u_k = K_P x_k$.
:::

Điều kiện (b) là dạng rời rạc của tính phát hiện được. Nó đúng nếu với một $L$ nào đó, $A - LQ$ có mọi trị riêng nằm trong hình tròn đơn vị mở: một vectơ riêng $v$ của $A$ với $Q v = 0$ là một vectơ riêng của $A - LQ$ với cùng trị riêng. Nó cũng đúng nếu $Q \succ 0$.

Hướng chứng minh có bốn bước.

- Các phần tử lặp $\Pi_k = \mathcal{F}^k(0)$ là các chi phí của các thời hạn hữu hạn; chúng tăng, và ma trận chi phí của $K_0$ chặn chúng, nên chúng hội tụ tới một điểm bất động $P$.
- Tại mỗi điểm bất động nửa xác định dương, @eq:lqrg-discrete-any-gain với $K = K_P$ và điều kiện (b) chỉ ra rằng vòng kín ổn định.
- Từ một điểm xuất phát bất kỳ, các phần tử lặp nằm giữa $\Pi_k$ và $P + (A_P^{\mathsf T})^k (V - P) A_P^k$, và cả hai cận đều tiến tới $P$.
- Các thời hạn hữu hạn chặn dưới chi phí trên thời hạn vô hạn, và luật điều khiển $K_P$ đạt được cận đó.

::: proof
Bước 1: một điểm bất động. Đặt $\Pi_k = \mathcal{F}^k(0)$. Khi đó $\Pi_1 = Q \succeq 0 = \Pi_0$, và theo tính đơn điệu $\Pi_{k+1} \succeq \Pi_k$ với mọi $k$. Cho $F_0 = A + B K_0$, và cho $X_0$ là nghiệm của $X_0 = F_0^{\mathsf T} X_0 F_0 + Q + K_0^{\mathsf T} R K_0$ theo @lem:lqrg-stein. Khi đó $X_0 \succeq 0$, và @eq:lqrg-discrete-any-gain cho $\mathcal{F}(X_0) \preceq X_0$. Theo tính đơn điệu và quy nạp, $\Pi_k \preceq \mathcal{F}^k(X_0) \preceq X_0$. Như trong bước 4 của chứng minh của @thm:lqrg-infinite, $\Pi_k$ hội tụ tới một ma trận $P \succeq 0$, và $\mathcal{F}(P) = P$ vì $\mathcal{F}$ liên tục.

Bước 2: tính ổn định tại mỗi điểm bất động. Cho $\tilde P \succeq 0$ với $\mathcal{F}(\tilde P) = \tilde P$. Theo @eq:lqrg-discrete-any-gain với $K = K_{\tilde P}$, $\tilde P = Q + K_{\tilde P}^{\mathsf T} R K_{\tilde P} + A_{\tilde P}^{\mathsf T} \tilde P A_{\tilde P}$. Cho $A_{\tilde P} v = \lambda v$ với $v \ne 0$. Khi đó
$$ (1 - |\lambda|^2) \, v^* \tilde P v = v^* Q v + |R^{1/2} K_{\tilde P} v|^2 . $$
Nếu $|\lambda| \ge 1$ thì vế trái nhỏ hơn hoặc bằng $0$, nên $Q v = 0$ và $K_{\tilde P} v = 0$. Khi đó $A v = \lambda v$, mâu thuẫn với (b). Vậy mọi trị riêng của $A_{\tilde P}$ nằm trong hình tròn đơn vị mở. Với $\tilde P = P$, đây là phần 2.

Bước 3: sự hội tụ. Cho $V \succeq 0$ và $X_k = \mathcal{F}^k(V)$. Theo tính đơn điệu, $X_k \succeq \Pi_k$. Theo @eq:lqrg-discrete-any-gain với $K = K_P$ và phương trình của bước 2, $\mathcal{F}(X) \preceq Q + K_P^{\mathsf T} R K_P + A_P^{\mathsf T} X A_P = P + A_P^{\mathsf T} (X - P) A_P$ với mỗi $X \succeq 0$. Theo quy nạp, $X_k \preceq P + (A_P^{\mathsf T})^k (V - P) A_P^k$, vì $Y \preceq Z$ kéo theo $A_P^{\mathsf T} Y A_P \preceq A_P^{\mathsf T} Z A_P$. Cả hai cận đều tiến tới $P$, cận trên theo @cor:jor-stability. Vậy $X_k \to P$. Điều này chứng minh phần 3. Một điểm bất động thứ hai $\tilde P \succeq 0$ sẽ cho dãy hằng $X_k = \tilde P$, nên $\tilde P = P$. Điều này chứng minh phần 1.

Bước 4: chi phí nhỏ nhất. Theo @prop:lqrg-discrete-finite với $S = 0$, chi phí nhỏ nhất qua $N$ bước là $x_0^{\mathsf T} \Pi_N x_0$. Vậy mỗi dãy điều khiển có chi phí trên thời hạn vô hạn lớn hơn hoặc bằng $x_0^{\mathsf T} \Pi_N x_0$ với mỗi $N$, do đó lớn hơn hoặc bằng $x_0^{\mathsf T} P x_0$. Với luật điều khiển $u_k = K_P x_k$, @eq:lqrg-discrete-square với $X = P$ cho $x_k^{\mathsf T} Q x_k + u_k^{\mathsf T} R u_k = x_k^{\mathsf T} P x_k - x_{k+1}^{\mathsf T} P x_{k+1}$. Tổng theo $k < N$ là $x_0^{\mathsf T} P x_0 - x_N^{\mathsf T} P x_N$, và theo phần 2, $x_N = A_P^N x_0 \to 0$.
:::

::: example ex:lqrg-discrete-scalar (Một biến trạng thái không ổn định)
Lấy $x_{k+1} = 2 x_k + u_k$ với $q = r = 1$, như ở phần mở đầu. Khi đó $\mathcal{F}(p) = 1 + 4p / (1 + p)$. Từ $p = 0$, các phần tử lặp là
$$ 0 , \quad 1 , \quad 3 , \quad 4 , \quad 4.2 , \quad 55/13 = 4.230769 , \quad 72/17 = 4.235294 , \dots $$
Các điểm bất động là nghiệm của $p^2 - 4p - 1 = 0$, và điểm bất động không âm là $p = 2 + \sqrt5 = 4.236068$. Độ lợi là $K_P = -2p / (1 + p) = -(1 + \sqrt5)/2$, và vòng kín là $x_{k+1} = \frac{3 - \sqrt5}{2} x_k$, với $\frac{3 - \sqrt5}{2} = 0.382$.
:::

## Khi tính phát hiện được không được thỏa mãn

Với $q = 0$ trong ví dụ vừa rồi, điều kiện (b) không được thỏa mãn, vì $A = 2$ và $Q = 0$. Bây giờ $\mathcal{F}(p) = 4p / (1 + p)$ có hai điểm bất động $0$ và $3$. Các phần tử lặp từ $p_0 = 0$ đứng yên tại $0$, với độ lợi $0$ và vòng kín không ổn định $x_{k+1} = 2 x_k$. Từ mỗi $p_0 > 0$, chúng hội tụ tới $3$, với độ lợi $-1.5$ và vòng kín $x_{k+1} = 0.5 \, x_k$. Vậy phần 3 không còn đúng, và điểm bất động phụ thuộc vào điểm xuất phát.

Chương 7 dùng ánh xạ này cho bộ lọc Kalman, với cặp $(A^{\mathsf T}, C^{\mathsf T})$ thay cho $(A, B)$ và một ma trận hiệp phương sai của nhiễu $W \succeq 0$ thay cho $Q$. Khi đó điều kiện (a) nói rằng với một $L$ nào đó, $A - LC$ có mọi trị riêng nằm trong hình tròn đơn vị mở. Điều kiện (b) đúng khi với một $F$ nào đó, $A + W^{1/2} F$ có tính chất này: một vectơ riêng $v$ của $A^{\mathsf T}$ với $W v = 0$ là một vectơ riêng của $A^{\mathsf T} + F^{\mathsf T} W^{1/2}$ với cùng trị riêng.

::: check chk:lqrg-discrete
1. Với $A = 0$, $\mathcal{F}(X)$ và $K_X$ là gì? Vì sao luật điều khiển tối ưu là $u = 0$?
2. Vì sao điều kiện (b) đúng khi $Q \succ 0$?
3. Trong ví dụ với $q = 0$, các phần tử lặp từ $p_0 = 0.001$ đạt tới điểm bất động nào?
:::
