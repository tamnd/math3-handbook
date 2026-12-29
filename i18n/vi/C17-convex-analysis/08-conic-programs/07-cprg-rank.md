---
title: "Hạng thấp"
source: content/C17-convex-analysis/08-conic-programs/07-cprg-rank.md
source_hash: "4748ccc9"
translator: agent
reviewed_by: ""
---

Tập các $X \succeq 0$ trong $\mathbb{S}^2$ với $\operatorname{tr} X = 2$ chứa $I$, có hạng 2. Viết $I = V V^{\mathsf T}$ với $V = I$, và đi theo $Z = \operatorname{diag}(1, -1)$, ma trận này có vết 0. Khi đó $X(t) = I - t Z = \operatorname{diag}(1 - t, 1 + t)$ giữ vết bằng 2 và vẫn $\succeq 0$ với $0 \le t \le 1$. Tại $t = 1$ ta được $\operatorname{diag}(0, 2)$, có hạng 1. Một phương trình để lại chỗ cho một ma trận hạng 1.

## Định lý Barvinok và Pataki

::: theorem thm:cprg-barvinok-pataki (Barvinok và Pataki) {lean="none: Mathlib không có các quy hoạch nửa xác định"}
Cho $A_1, \dots, A_m, C \in \mathbb{S}^n$ và $b \in \mathbb{R}^m$, và cho $F = \{ X \in \mathbb{S}^n_+ : \langle A_i, X \rangle = b_i , \ i = 1, \dots, m \}$.

1. Nếu $F \ne \emptyset$, thì $F$ chứa một ma trận có hạng $r$ với $r (r + 1)/2 \le m$.
2. Nếu $\langle C, X \rangle$ đạt giá trị nhỏ nhất trên $F$, thì có một điểm cực tiểu có hạng $r$ với $r (r + 1)/2 \le m$.
:::

::: proof
Cho $X \in F$ có hạng $r$ với $r (r + 1)/2 > m$. Ta tìm $X' \in F$ có hạng nhỏ hơn, với $\langle C, X' \rangle = \langle C, X \rangle$ khi $X$ là một điểm cực tiểu. Vì hạng không thể giảm mãi, lặp lại bước này sẽ chứng minh cả hai phần.

Theo @thm:spectral-real, $X = V V^{\mathsf T}$ với $V$ cỡ $n \times r$ và có hạng $r$: lấy các vectơ riêng của các trị riêng dương $\lambda_j$, nhân với $\sqrt{\lambda_j}$. Ánh xạ tuyến tính $Z \mapsto (\langle V^{\mathsf T} A_i V, Z \rangle)_{i=1}^m$ đi từ $\mathbb{S}^r$, không gian có số chiều $r (r + 1)/2$, vào $\mathbb{R}^m$. Vậy hạt nhân của nó có một phần tử $Z \ne 0$. Thay $Z$ bằng $-Z$ nếu cần, ta có thể giả sử trị riêng lớn nhất $\lambda$ của $Z$ là $> 0$. Đặt
$$ X(t) = V (I - t Z) V^{\mathsf T} . $$
Vì $\langle A_i, V M V^{\mathsf T} \rangle = \langle V^{\mathsf T} A_i V, M \rangle$, ta được $\langle A_i, X(t) \rangle = \langle A_i, X \rangle - t \cdot 0 = b_i$ với mọi $t$. Với $\lvert t \rvert < 1/\lVert Z \rVert$ và với $0 \le t \le 1/\lambda$, ma trận $I - t Z$ là $\succeq 0$, nên $X(t) \in F$. Tại $t^* = 1/\lambda$, ma trận $I - t^* Z$ suy biến, và $X' = X(t^*)$ có hạng nhiều nhất là $\operatorname{rank}(I - t^* Z) < r$.

Nếu $X$ là một điểm cực tiểu, thì $t \mapsto \langle C, X(t) \rangle = \langle C, X \rangle - t \langle V^{\mathsf T} C V, Z \rangle$ là hàm afin, và nó đạt giá trị nhỏ nhất tại điểm trong $t = 0$ của một khoảng các $t$ chấp nhận được. Vậy nó là hằng số, và $X'$ cũng là một điểm cực tiểu.
:::

Định lý không đòi hỏi $F$ bị chặn: bước trên chỉ dùng trị riêng lớn nhất của $Z$. Với $m \le 2$ nó cho $r \le 1$, và với $m \le 5$ nó cho $r \le 2$. Cận này nói về một phần tử: ví dụ ở đầu mục cho thấy $F$ cũng chứa các ma trận có hạng cao hơn. Hàm `ReduceRank` của chương trình lặp lại bước này. Phép kiểm thử của nó xuất phát từ 50 hệ ngẫu nhiên với $3 \le n \le 8$ và một ma trận có hạng đầy đủ, và lần nào nó cũng kết thúc với $r (r + 1)/2 \le m$ và mọi $\langle A_i, X \rangle$ không đổi, sai khác không quá $10^{-7}$.

## Elliptope

*Elliptope* là tập các ma trận tương quan cỡ $3 \times 3$,
$$ \mathcal E = \Big\{ (a, b, c) : X = \begin{pmatrix} 1 & a & b \\ a & 1 & c \\ b & c & 1 \end{pmatrix} \succeq 0 \Big\} . $$
Đây là trường hợp $n = 3$, $m = 3$, với các phương trình $X_{ii} = 1$. Một ma trận $x x^{\mathsf T}$ với $x \in \{ \pm 1 \}^3$ cho $(a, b, c) = (x_1 x_2, x_1 x_3, x_2 x_3)$, với tích $abc = 1$. Đó là bốn điểm $(1, 1, 1)$, $(1, -1, -1)$, $(-1, 1, -1)$ và $(-1, -1, 1)$. Mọi điểm hạng 1 đều có dạng này, vì $X_{ii} = x_i^2 = 1$. Đoạn thẳng nối hai điểm trong số đó nằm trên biên: chẳng hạn, $\det X = 1 - 1 - 2 t^2 + 2 t^2 = 0$ tại $(1, t, t)$ (@fig:cprg-elliptope).

::: figure fig:cprg-elliptope (Elliptope) {fig=c17-cprg-elliptope}
Tập các $(a, b, c)$ làm cho ma trận tương quan cỡ $3 \times 3$ nửa xác định dương. Bốn góc của nó là các ma trận hạng 1, và sáu đoạn thẳng nối chúng nằm trên biên. Chấm đậm là điểm cực tiểu $(-\frac12, -\frac12, -\frac12)$ của $a + b + c$, có hạng 2.
:::

Cận $r \le 2$ của @thm:cprg-barvinok-pataki không thể làm tốt hơn đối với các điểm cực tiểu. Cực tiểu hóa $a + b + c$ trên $\mathcal E$. Với $X \succeq 0$ ta có $0 \le \mathbf 1^{\mathsf T} X \mathbf 1 = 3 + 2 (a + b + c)$, nên $a + b + c \ge -\frac32$. Dấu bằng đòi hỏi $\mathbf 1^{\mathsf T} X \mathbf 1 = 0$, nên $X \mathbf 1 = 0$ theo @thm:spec-square-root, và điều này buộc $a = b = c = -\frac12$. Điểm cực tiểu duy nhất là $X = \frac32 I - \frac12 \mathbf 1 \mathbf 1^{\mathsf T}$, với các trị riêng $\frac32, \frac32, 0$ và hạng 2. Bốn điểm hạng 1 cho $a + b + c = 3$ hoặc $-1$.

## Nới lỏng các bài toán bậc hai

Một bài toán bậc hai là $\min \{ f_0(x) : f_i(x) = 0 , \ i = 1, \dots, k \}$ với các hàm bậc hai $f_i$. Với các ma trận $M_{f_i}$ của @eq:cprg-homogenize và $Y = (x, 1)(x, 1)^{\mathsf T}$, ta có $f_i(x) = \langle M_{f_i}, Y \rangle$. *Phép nới lỏng Shor* bỏ điều kiện $Y$ có hạng 1:
$$ \min \{ \langle M_{f_0}, Y \rangle : \langle M_{f_i}, Y \rangle = 0 , \ i = 1, \dots, k , \ Y_{n+1, n+1} = 1 , \ Y \succeq 0 \} . $$ {#eq:cprg-shor}
Mỗi $x$ chấp nhận được cho một $Y$ chấp nhận được với cùng giá trị hàm mục tiêu, nên giá trị của bài toán nới lỏng nhiều nhất bằng giá trị của bài toán ban đầu. Nếu bài toán nới lỏng có một điểm cực tiểu $y y^{\mathsf T}$ hạng 1, thì $y_{n+1}^2 = 1$, và $x = y_{n+1} (y_1, \dots, y_n)$ là nghiệm của bài toán ban đầu.

Với $k = 1$, bài toán nới lỏng có $m = 2$ phương trình. Nếu nó đạt giá trị nhỏ nhất, thì @thm:cprg-barvinok-pataki cho một điểm cực tiểu hạng 1, và phép nới lỏng là chính xác. Với $f_1(x) = 1 - \lVert x \rVert^2$, mọi phần tử của tập chấp nhận được của @eq:cprg-shor có vết bằng 2, nên tập này compact và giá trị nhỏ nhất tồn tại. Vậy giá trị nhỏ nhất của một hàm bậc hai bất kỳ trên mặt cầu đơn vị bằng giá trị của một quy hoạch nửa xác định.

::: remark rem:cprg-s-lemma-again (Lại là S-bổ đề)
S-bổ đề có một chứng minh thứ hai theo hướng này. Giả sử bài toán nới lỏng của $\min \{ f(x) : g(x) \ge 0 \}$ có một điểm cực tiểu. Bước của chứng minh giữ $\langle M_g, Y \rangle \ge 0$ với $t$ nhỏ, và nó hoặc hạ hạng, hoặc biến bất đẳng thức thành một phương trình, và sau đó phần 2 áp dụng được với $m = 2$. Vậy có một điểm cực tiểu hạng 1, và giá trị của bài toán nới lỏng là $\min f \ge 0$. Khi đó chứng chỉ $\lambda$ đến từ một nghiệm tối ưu của bài toán đối ngẫu có cùng giá trị. Điều này cần đối ngẫu mạnh cho các quy hoạch nửa xác định, chủ đề của Chương 9, nên ta chỉ phác thảo con đường này.
:::

## Một bài toán lát cắt

Một lát cắt của một đồ thị có các đỉnh $1, \dots, n$ và tập cạnh $E$ được cho bởi các dấu $x \in \{ \pm 1 \}^n$. Cỡ của nó là số cạnh $ij$ với $x_i \ne x_j$, tức là $\sum_{ij \in E} \frac12 (1 - x_i x_j) = \frac14 x^{\mathsf T} L x$. Ở đây $L$ là [[graph-laplacian|ma trận Laplace]], với $x^{\mathsf T} L x = \sum_{ij \in E} (x_i - x_j)^2$. Bài toán lát cắt cực đại cực đại hóa đại lượng này theo $x$. Bài toán nới lỏng của nó và bài toán đối ngẫu là
$$ p = \max \{ \tfrac14 \langle L, X \rangle : X_{ii} = 1 , \ X \succeq 0 \} , \qquad d = \min \Big\{ \sum_i y_i : \operatorname{Diag}(y) - \tfrac14 L \succeq 0 \Big\} . $$ {#eq:cprg-cut}
Ở đây $\sum_i y_i - \frac14 \langle L, X \rangle = \langle \operatorname{Diag}(y) - \frac14 L, X \rangle \ge 0$ vì $\mathbb{S}^n_+$ tự đối ngẫu (@prop:cvxs-self-dual). Vì $x x^{\mathsf T}$ chấp nhận được với $p$, cỡ của mọi lát cắt đều không vượt quá $p \le d$. Giá trị nhỏ nhất trong $d$ đạt được, vì tập chấp nhận được đóng và mỗi $y$ chấp nhận được có $y_i \ge \frac14 L_{ii}$.

Lấy chu trình $C_5$, với các cạnh $\{ i, i + 1 \}$ theo modulo 5. Lát cắt lớn nhất của nó là 4: đi một vòng quanh chu trình, dấu đổi một số chẵn lần, nên nhiều nhất 4 trong 5 cạnh bị cắt, và $x = (1, -1, 1, -1, 1)$ cắt 4 cạnh. Các trị riêng của $L$ là $2 - 2 \cos (2 \pi k/5)$, $k = 0, \dots, 4$, và trị riêng lớn nhất là $\lambda_1(L) = 2 - 2 \cos \frac{4 \pi}{5} = \frac{5 + \sqrt 5}{2}$.

- Điểm đối ngẫu $y = \frac14 \lambda_1(L) \mathbf 1$ chấp nhận được, vì $\operatorname{Diag}(y) - \frac14 L = \frac14 (\lambda_1(L) I - L) \succeq 0$. Giá trị của nó là $\frac54 \lambda_1(L) = \frac{5 (5 + \sqrt 5)}{8} \approx 4.5225$.
- Điểm gốc $X_{ij} = \cos \frac{4 \pi (i - j)}{5}$ bằng $X = W W^{\mathsf T}$, trong đó hàng $i$ của $W$ là $(\cos \frac{4 \pi i}{5}, \sin \frac{4 \pi i}{5})$. Vậy $X \succeq 0$, $X_{ii} = 1$, và $X$ có hạng 2. Mỗi cạnh trong 5 cạnh đóng góp $X_{ii} + X_{jj} - 2 X_{ij} = 2 - 2 \cos \frac{4 \pi}{5}$ vào $\langle L, X \rangle$, nên $\frac14 \langle L, X \rangle = \frac{5 (5 + \sqrt 5)}{8}$.

Hai giá trị bằng nhau, nên $p = d = \frac{5 (5 + \sqrt 5)}{8}$, và cả hai điểm đều tối ưu. Cận này lớn hơn lát cắt lớn nhất 4 khoảng $0.52$. Ma trận $X$ tối ưu có hạng 2, đúng như @thm:cprg-barvinok-pataki cho phép với $m = 5$. Phép kiểm thử của chương trình kiểm tra lát cắt, $\lambda_1(L)$ và cả hai giá trị với sai số $10^{-12}$.

::: check chk:cprg-rank
(a) @thm:cprg-barvinok-pataki bảo đảm hạng nào cho $\{ X \in \mathbb{S}^4_+ : \operatorname{tr} X = 1 , \ X_{12} = 0 , \ X_{34} = 0 \}$? Hãy đưa ra một phần tử như vậy. (b) Chứng minh rằng $X = \frac12 \mathbf 1 \mathbf 1^{\mathsf T} + \frac12 I$ nằm trong elliptope, và tìm hạng của nó. (c) Với chu trình $C_3$, tìm lát cắt lớn nhất và cận $d$ của @eq:cprg-cut với $y = \frac14 \lambda_1(L) \mathbf 1$.
:::
