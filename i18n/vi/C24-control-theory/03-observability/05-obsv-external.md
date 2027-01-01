---
title: Điều mà bên ngoài nhìn thấy
source: content/C24-control-theory/03-observability/05-obsv-external.md
source_hash: "9a098db0"
translator: agent
reviewed_by: ""
---

Lấy $x' = Ax + bu$ và $y = cx$ với
$$ A = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix} , \qquad b = \begin{bmatrix} 0 \\ 1 \end{bmatrix} , \qquad c = \begin{bmatrix} 1 & 1 \end{bmatrix} . $$
Các trị riêng của $A$ là $-1$ và $-2$, nên ta dự đoán sẽ thấy các mode $e^{-t}$ và $e^{-2t}$ trong đầu ra. Xuất phát tại $x(0) = 0$ và đẩy bằng điều khiển $u$. Đầu ra cho thấy những mode nào? Mục này chỉ ra rằng với những thí nghiệm như vậy, chỉ phần của trạng thái mà điều khiển tới được và đầu ra thấy được là có ý nghĩa, và nó tính câu trả lời: chỉ có $e^{-2t}$.

## Bốn phần

Không gian trạng thái có thể có số chiều $n = 0$. Khi đó $A$, $B$ và $C$ là các ma trận rỗng, trạng thái là điểm duy nhất $0$, và đầu ra là $y = Du$. Một hệ như vậy được coi là điều khiển được và quan sát được. Trong mục này, $R = \operatorname{im} \mathcal{C}(A, B)$ là không gian tới được của Chương 2, tức là không gian $V$ của @thm:ctrb-decomposition, và $N = N(C, A)$. Cả hai đều bất biến dưới $A$: với $R$ theo @thm:ctrb-decomposition, với $N$ theo @thm:obsv-kalman.

::: theorem thm:obsv-four-parts (Bốn phần của một hệ) {lean="none: chưa có kế hoạch gắn với Lean"}
Đặt $V_1 = R \cap N$. Chọn các không gian con $V_2$, $V_3$ và $V_4$ với
$$ R = V_1 \oplus V_2 , \qquad N = V_1 \oplus V_3 , \qquad \mathbb{R}^n = (R + N) \oplus V_4 . $$
Khi đó $\mathbb{R}^n = V_1 \oplus V_2 \oplus V_3 \oplus V_4$. Cho $n_j = \dim V_j$, trong đó cho phép mỗi $n_j = 0$, và cho $S$ có các cột là một cơ sở của $V_1$, rồi của $V_2$, của $V_3$ và của $V_4$. Với các khối có cỡ $n_1, \dots, n_4$,
$$ S^{-1} A S = \begin{bmatrix} A_{11} & A_{12} & A_{13} & A_{14} \\ 0 & A_{22} & 0 & A_{24} \\ 0 & 0 & A_{33} & A_{34} \\ 0 & 0 & 0 & A_{44} \end{bmatrix} , $$ {#eq:obsv-four-parts}
$$ S^{-1} B = \begin{bmatrix} B_1 \\ B_2 \\ 0 \\ 0 \end{bmatrix} , \qquad CS = \begin{bmatrix} 0 & C_2 & 0 & C_4 \end{bmatrix} . $$
Cặp $(A_{22}, B_2)$ điều khiển được, cặp $(C_2, A_{22})$ quan sát được, và
$$ C A^k B = C_2 A_{22}^k B_2 \quad (k \ge 0) , \qquad C e^{At} B = C_2 e^{A_{22} t} B_2 \quad (t \in \mathbb{R}) . $$ {#eq:obsv-markov-part}
Các không gian $R$, $N$, $V_1$ và $R + N$, và do đó các cỡ $n_1, \dots, n_4$, chỉ phụ thuộc vào $(A, B, C)$. Các không gian $V_2$, $V_3$, $V_4$ và các cơ sở là những lựa chọn.
:::

::: proof
Tổng. Vì $V_1 \subseteq R \cap N$, ta có $R + N = V_1 + V_2 + V_3$, và
$$ \dim (R + N) = \dim R + \dim N - \dim (R \cap N) = n_1 + n_2 + n_3 . $$
Vậy tổng $V_1 + V_2 + V_3$ là tổng trực tiếp, và cùng với $V_4$ nó lấp đầy $\mathbb{R}^n$. Do đó $S$ khả nghịch.

Các khối bằng $0$. Khối cột thứ $j$ của $S^{-1} A S$ chứa các tọa độ của $A v$ với các vectơ cơ sở $v$ của $V_j$. Không gian con $V_1 = R \cap N$ bất biến dưới $A$, nên $A V_1 \subseteq V_1$, và các khối $2$, $3$, $4$ của khối cột thứ nhất bằng $0$. Tiếp theo, $A V_2 \subseteq R = V_1 \oplus V_2$, nên các khối $3$ và $4$ của khối cột thứ hai bằng $0$. Tiếp theo, $A V_3 \subseteq N = V_1 \oplus V_3$, nên các khối $2$ và $4$ của khối cột thứ ba bằng $0$. Các cột của $B$ nằm trong $R$, nên hai khối cuối của $S^{-1} B$ bằng $0$. Cuối cùng, $V_1$ và $V_3$ nằm trong $N \subseteq \ker C$, nên khối thứ nhất và khối thứ ba của $CS$ bằng $0$.

Viết $\tilde A = S^{-1} A S$, $\tilde B = S^{-1} B$ và $\tilde C = CS$. Một vectơ có dạng $(\xi_1, \xi_2, 0, 0)$ được $\tilde A$ biến thành $(A_{11} \xi_1 + A_{12} \xi_2, A_{22} \xi_2, 0, 0)$. Bằng quy nạp, $\tilde A^k$ biến $(\xi_1, \xi_2, 0, 0)$ thành một vectơ $(\ast, A_{22}^k \xi_2, 0, 0)$.

Tính điều khiển được. Các cột của $\tilde A^k \tilde B = S^{-1} A^k B$ có dạng $(\ast, A_{22}^k B_2, 0, 0)$. Bao tuyến tính của chúng là $S^{-1} R$, tập mọi vectơ $(\xi_1, \xi_2, 0, 0)$. Vậy các khối thứ hai, tức là các cột của $A_{22}^k B_2$ với $k = 0, \dots, n - 1$, sinh ra $\mathbb{R}^{n_2}$. Theo @thm:minp-cayley-hamilton cho $A_{22}$, $n_2$ khối đầu tiên trong số đó sinh ra cùng không gian ấy, nên $(A_{22}, B_2)$ điều khiển được theo @thm:ctrb-kalman.

Tính quan sát được. Cho $C_2 A_{22}^k \xi = 0$ với mọi $k \ge 0$, và đặt $x = S (0, \xi, 0, 0) \in V_2$. Khi đó $C A^k x = \tilde C \tilde A^k (0, \xi, 0, 0) = C_2 A_{22}^k \xi = 0$ với mọi $k$, nên $x \in N$. Ngoài ra $x \in V_2 \subseteq R$, nên $x \in R \cap N = V_1$. Vì $V_1 \cap V_2 = \{0\}$, ta có $x = 0$ và $\xi = 0$. Vậy $N(C_2, A_{22}) = 0$, và $(C_2, A_{22})$ quan sát được theo @thm:obsv-kalman.

Các tích. $C A^k B = \tilde C \tilde A^k \tilde B$, và các cột của $\tilde A^k \tilde B$ là $(\ast, A_{22}^k B_2, 0, 0)$. Các khối của hàng $\tilde C$ ứng với các khối $1$ và $3$ bằng $0$, và các khối $3$ và $4$ của vectơ bằng $0$. Vậy $C A^k B = C_2 A_{22}^k B_2$. Nhân với $t^k / k!$ rồi cộng lại: điều này cho công thức thứ hai của @eq:obsv-markov-part.

Câu cuối đúng vì chỉ $(A, B, C)$ có mặt trong các định nghĩa của $R$ và $N$.
:::

Bốn phần là: $V_1$ tới được và không thấy được, $V_2$ tới được và thấy được, $V_3$ không tới được và không thấy được, $V_4$ không tới được, nhưng thấy được. Các khối của @eq:obsv-four-parts cho biết chúng tác động lên nhau như thế nào. @fig:obsv-four-parts vẽ kết quả. Một điều khiển đi vào các phần $1$ và $2$. Các phần $2$ và $4$ tác động lên đầu ra.

::: figure fig:obsv-four-parts {fig=c24-obsv-four-parts width=0.75}
Bốn phần của @thm:obsv-four-parts dưới dạng các hộp. Một mũi tên từ hộp $j$ tới hộp $i$ biểu thị một khối $A_{ij}$, $B_i$ hoặc $C_j$ có thể khác $0$. Đường duy nhất từ điều khiển $u$ tới đầu ra $y$, đi qua hộp $2$, được tô màu.
:::

## Ma trận hữu tỉ và các tham số Markov

Cho $x(0) = 0$. Theo @eq:obsv-output, đầu ra là
$$ y(t) = \int_0^t C e^{A(t - s)} B u(s) \, ds + D u(t) . $$ {#eq:obsv-zero-start}
Nó chỉ phụ thuộc vào $D$ và vào hàm ma trận $\Psi(t) = C e^{At} B$. Các kỹ sư gọi $\Psi$ là đáp ứng xung của hệ. Với $s \in \mathbb{C}$ không là trị riêng của $A$, đặt
$$ G(s) = C (sI - A)^{-1} B + D . $$ {#eq:obsv-g}
Theo quy tắc Cramer, mỗi phần tử của $(sI - A)^{-1}$ là một đa thức bậc không quá $n - 1$ chia cho $\det (sI - A)$, là đa thức bậc $n$. Vậy mỗi phần tử của $G$ là một hàm hữu tỉ có tử số với bậc không quá bậc của mẫu số. Một ma trận gồm các hàm như vậy được gọi là hợp thức. Các kỹ sư gọi $G$ là hàm truyền của hệ. C6 đi tới nó bằng phép biến đổi Laplace, còn ở đây ta không cần phép biến đổi đó: ta so sánh các ma trận hữu tỉ qua các khai triển của chúng tại vô cùng.

Cho $\rho(A)$ là giá trị tuyệt đối lớn nhất của một trị riêng của $A$. Với một số thực $w$ có $|w| \rho(A) < 1$, ma trận $wA$ có bán kính phổ $|w| \rho(A) < 1$, nên theo @prop:man-neumann, $(I - wA)^{-1} = \sum_k w^k A^k$. Với $w \ne 0$, đặt $s = 1/w$. Khi đó $(sI - A)^{-1} = w (I - wA)^{-1}$, và
$$ G(1/w) = D + \sum_{k=0}^{\infty} C A^k B \, w^{k+1} . $$ {#eq:obsv-expansion}
Các ma trận $h_k = C A^{k-1} B$ với $k \ge 1$ là các **tham số Markov** của hệ. Chúng là các hệ số của $G$ tại vô cùng, và theo @prop:lsys-exp-derivative chúng cũng là các đạo hàm $\Psi^{(k-1)}(0)$ của đáp ứng xung.

::: proposition prop:obsv-external (Hành vi như nhau từ trạng thái nghỉ) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $(A, B, C, D)$ và $(\tilde A, \tilde B, \tilde C, \tilde D)$ là hai hệ có cùng số đầu vào $m$ và cùng số đầu ra $p$, với số chiều $n \ge 0$ và $\tilde n \ge 0$. Các mệnh đề sau là tương đương:

(a) Với mỗi $T > 0$ và mỗi điều khiển chấp nhận được $u$ trên $[0, T]$, các đầu ra @eq:obsv-zero-start của hai hệ bằng nhau trên $[0, T]$.

(b) $D = \tilde D$, và $C e^{At} B = \tilde C e^{\tilde A t} \tilde B$ với mọi $t \ge 0$.

(c) $D = \tilde D$, và $C A^k B = \tilde C \tilde A^k \tilde B$ với mọi $k \ge 0$.

(d) $G(s) = \tilde G(s)$ với mỗi $s$ không là trị riêng của $A$ hay của $\tilde A$.

Đặc biệt, $G(s) = C_2 (sI - A_{22})^{-1} B_2 + D$ với các khối của @thm:obsv-four-parts: ma trận hữu tỉ và các tham số Markov chỉ phụ thuộc vào phần tới được và thấy được.
:::

::: proof
Viết $\Psi(t) = C e^{At} B$ và $\tilde \Psi(t) = \tilde C e^{\tilde A t} \tilde B$, và đặt $\Delta \Psi = \Psi - \tilde \Psi$ và $\Delta D = D - \tilde D$. Với $n = 0$, ta hiểu $\Psi = 0$ và $G = D$.

(a) kéo theo (b). Cố định $T > 0$ và $v \in \mathbb{R}^m$, và lấy điều khiển hằng $u = v$. Theo @eq:obsv-zero-start, hiệu của hai đầu ra tại $t \in [0, T]$ là
$$ \int_0^t \Delta \Psi(r) v \, dr + \Delta D \, v = 0 . $$
Tại $t = 0$ tích phân bằng $0$, nên $\Delta D \, v = 0$ với mỗi $v$, và $\Delta D = 0$. Khi đó $\int_0^t \Delta \Psi(r) v \, dr = 0$ với mọi $t \in [0, T]$. Hàm dưới dấu tích phân liên tục, nên đạo hàm theo $t$ cho $\Delta \Psi(t) v = 0$ với $0 < t < T$, và do tính liên tục cũng đúng tại $t = 0$ và $t = T$. Điều này đúng với mỗi $v$ và mỗi $T$, nên $\Delta \Psi = 0$ trên $[0, \infty)$.

(b) kéo theo (a) theo @eq:obsv-zero-start.

(b) và (c). Theo @prop:lsys-exp-derivative, $\Psi$ có các đạo hàm liên tục $\Psi^{(k)}(t) = C A^k e^{At} B$, và $\tilde \Psi$ cũng vậy. Nếu $\Delta \Psi = 0$ trên $[0, \infty)$, các đạo hàm của nó triệt tiêu trên $(0, \infty)$, và cho $t \to 0$ ta được $C A^k B = \tilde C \tilde A^k \tilde B$. Ngược lại, các tích bằng nhau cho các chuỗi $\sum_k t^k C A^k B / k!$ bằng nhau.

(c) và (d). Cho $\delta > 0$ với $\delta \rho(A) < 1$ và $\delta \rho(\tilde A) < 1$. Trên khoảng $(-\delta, \delta)$, đặt $\hat G(w) = D + \sum_k C A^k B \, w^{k+1}$, và định nghĩa $\hat{\tilde G}$ theo cùng cách đó. Theo @eq:obsv-expansion, $\hat G(w) = G(1/w)$ và $\hat{\tilde G}(w) = \tilde G(1/w)$ với $0 < |w| < \delta$. Nếu (c) đúng, thì $\hat G = \hat{\tilde G}$, nên $G(s) = \tilde G(s)$ với mọi số thực $s$ có $|s| > 1/\delta$. Mỗi phần tử của $G - \tilde G$ là một hàm hữu tỉ, một đa thức chia cho $\det(sI - A) \det(sI - \tilde A)$. Một đa thức có vô số nghiệm thì bằng $0$, nên (d) đúng. Ngược lại, cho (d) đúng. Khi đó $\hat G(w) = \hat{\tilde G}(w)$ với $0 < |w| < \delta$, và tại $w = 0$ cả hai chuỗi đều liên tục, nên $D = \hat G(0) = \hat{\tilde G}(0) = \tilde D$. Hai chuỗi lũy thừa trùng nhau trên $(-\delta, \delta)$, từng phần tử một, và theo @cor:ps-uniqueness các hệ số của chúng trùng nhau. Vậy (c) đúng.

Câu cuối. Theo @eq:obsv-markov-part, các hệ $(A, B, C, D)$ và $(A_{22}, B_2, C_2, D)$ thỏa (c), nên chúng thỏa (d).
:::

::: example ex:obsv-cancel (Một mode bị triệt tiêu)
Lấy hệ của câu hỏi mở đầu. Vì $A$ có dạng điều khiển được của @thm:ctrb-companion, $(sI - A)^{-1} b = (1, s)^{\mathsf T} / (s^2 + 3s + 2)$, và
$$ G(s) = \frac{s + 1}{s^2 + 3s + 2} = \frac{s + 1}{(s + 1)(s + 2)} = \frac{1}{s + 2} . $$
Cặp $(A, b)$ điều khiển được, nên $R = \mathbb{R}^2$. Các hàng của $\mathcal{O}(c, A)$ là $(1, 1)$ và $(-2, -2)$, nên hạng của nó là $1$, và $N$ là bao tuyến tính của $(1, -1)$. Vectơ này là một vectơ riêng của $A$ ứng với $-1$. Vậy $V_1 = N$, $n_1 = n_2 = 1$ và $n_3 = n_4 = 0$. Chọn $V_2$ là bao tuyến tính của $e_2$, nên
$$ S = \begin{bmatrix} 1 & 0 \\ -1 & 1 \end{bmatrix} , \qquad S^{-1} A S = \begin{bmatrix} -1 & 1 \\ 0 & -2 \end{bmatrix} , $$
với $S^{-1} b = e_2$ và $cS = \begin{bmatrix} 0 & 1 \end{bmatrix}$. Phần tới được và thấy được là $A_{22} = -2$, $B_2 = 1$, $C_2 = 1$, với $G(s) = 1/(s + 2)$. Các tham số Markov là $(-2)^{k-1}$, tức là $1, -2, 4, -8, \dots$. Điều khiển tới được mode $e^{-t}$, nhưng đầu ra không bao giờ cho thấy nó.
:::

Mệnh đề chỉ so sánh các đầu ra từ điểm xuất phát $0$. Ví dụ tiếp theo cho thấy giả thiết này là cần thiết.

::: example ex:obsv-external-fails (Các ma trận hữu tỉ bằng nhau, các đầu ra khác nhau)
Lấy $n = 1$ với $A = 1$, $B = 0$, $C = 1$ và $D = 0$. Khi đó $G = 0$, là ma trận hữu tỉ của hệ có số chiều $0$ với $D = 0$, và từ điểm xuất phát $0$ cả hai hệ đều cho $y = 0$ với mỗi điều khiển. Từ điểm xuất phát $x(0) = 1$, hệ thứ nhất cho $y(t) = e^t$, tăng không bị chặn. Phần $V_4 = \mathbb{R}$, không tới được, nhưng thấy được, không xuất hiện trong $G$, và chỉ một thí nghiệm từ một điểm xuất phát khác mới cho thấy nó.
:::

::: check chk:obsv-external
1. Tính $G(s)$ với $A = \operatorname{diag}(-1, -3)$, $B = (1, 1)$ và $C = \begin{bmatrix} 1 & 0 \end{bmatrix}$. Tọa độ thứ hai là phần nào trong bốn phần?
2. Tính ba tham số Markov đầu tiên của hệ của câu hỏi mở đầu trực tiếp từ $c A^k b$.
3. Một hệ với $D = 0$ và $G = 0$ có thể điều khiển được và quan sát được không? Với số chiều nào?
:::
