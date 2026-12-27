---
title: "Định lý"
source: content/P7-mathematical-statistics/11-bernstein-von-mises/04-brvm-theorem.md
source_hash: "78148a79"
translator: agent
reviewed_by: ""
---

Ở gần $\theta_0$, lôgarit của hàm hợp lý gần như là một parabol (@thm:cgla-lan), và tiên nghiệm gần như là hằng số ở thang này. Vì vậy mật độ hậu nghiệm gần như là mật độ chuẩn (@fig:brvm-one-likelihood).

::: figure fig:brvm-one-likelihood {fig=p7-brvm-one-likelihood width=0.98 panels=2}
Một đồng xu với $6$ mặt ngửa trong $20$ lần tung và tiên nghiệm $\operatorname{Beta}(20, 5)$. (a) Lôgarit của thương giữa hàm hợp lý và giá trị lớn nhất của nó (nét liền), và parabol có cùng đỉnh và cùng độ cong tại đỉnh (nét đứt). (b) Hàm hợp lý (nét liền) và mật độ tiên nghiệm (nét chấm), mỗi hàm được chia cho giá trị lớn nhất của nó.
:::

Ta viết $I = I(\theta_0)$ và $\Delta_n = n^{-1/2} \sum_{i \le n} s_{\theta_0}(X_i)$ như trong @eq:cgla-delta. Khi $\theta$ có phân phối $\Pi_n$, gọi $\tilde\Pi_n$ là phân phối của $h = \sqrt n \, (\theta - \theta_0)$.

::: theorem thm:brvm-main (Bernstein-von Mises) {lean="none: không có trong Mathlib"}
Cho mô hình khả vi theo trung bình bình phương tại điểm trong $\theta_0$ của $\Theta$ với thông tin $I$ khả nghịch, và giả sử $\theta_0$ là tách biệt theo nghĩa của @eq:brvm-separated. Giả sử trên một hình cầu nào đó quanh $\theta_0$, tiên nghiệm có một mật độ $\pi(\theta)$ liên tục tại $\theta_0$ với $\pi(\theta_0) > 0$. Khi đó dưới $P_{\theta_0}$:

1. ta có $d_{TV} ( \tilde\Pi_n , N(I^{-1} \Delta_n, I^{-1}) ) \to 0$ theo xác suất;
2. nếu $\sqrt n \, (T_n - \theta_0) = I^{-1} \Delta_n + o_P(1)$, và các ma trận xác định dương $\hat I_n$ hội tụ tới $I$ theo xác suất, thì
$$ d_{TV} ( \Pi_n , N( T_n, (n \hat I_n)^{-1} ) ) \to 0 \quad \text{theo xác suất} . $$ {#eq:brvm-main}
:::

Đây là **định lý Bernstein-von Mises**. Phân phối ngẫu nhiên $\Pi_n$ gần với một phân phối chuẩn có tâm $T_n$ thay đổi theo dữ liệu. Ở xa $\theta_0$, tiên nghiệm có thể là bất kỳ phân phối nào.

*Dàn ý của chứng minh.* Đặt $B_R = \{ h : \lvert h \rvert \le R \}$.

1. Trên một hình cầu cố định $B_R$, mật độ hậu nghiệm của $h$ gần với một mật độ chuẩn, nhờ tính chuẩn tiệm cận địa phương và tính liền kề.
2. Bán kính $R$ có thể tăng chậm ra vô hạn.
3. Nhờ các kiểm định, khối lượng hậu nghiệm ở ngoài $B_{M_n}$ tiến tới $0$ với mỗi dãy $M_n \to \infty$.
4. Một phân phối và thu hẹp của nó trên một tập có khối lượng gần như đầy đủ thì gần nhau.

::: proof
Mọi xác suất và kỳ vọng không có chỉ số đều lấy dưới $P_{\theta_0}$. Chọn $\varrho \in (0, 1]$ sao cho hình cầu $\lvert \theta - \theta_0 \rvert \le \varrho$ là tập con của $\Theta$, và trên hình cầu này mật độ tồn tại và không vượt quá $2 \pi(\theta_0)$. Đặt
$$ \begin{gathered} Z_n(h) = \frac{L_n(\theta_0 + h/\sqrt n)}{L_n(\theta_0)} , \qquad w_n(h) = \frac{\pi(\theta_0 + h/\sqrt n)}{\pi(\theta_0)} \, Z_n(h) , \\ v_n(h) = \exp ( h^{\mathsf T} \Delta_n - \tfrac12 h^{\mathsf T} I h ) . \end{gathered} $$
Trên $B_R$ với $R \le \varrho \sqrt n$, phân phối $\tilde\Pi_n$ có mật độ tỉ lệ với $w_n$. Mật độ của $N(I^{-1} \Delta_n, I^{-1})$ tỉ lệ với $v_n$.

*Hai hàm.* Cho $w, v \ge 0$ có các tích phân $W, V \in (0, \infty)$ trên một tập. Khi đó
$$ \frac12 \int \Big\lvert \frac wW - \frac vV \Big\rvert \, dh \le \frac1V \int \lvert w - v \rvert \, dh . $$ {#eq:brvm-weights}
Hàm dưới dấu tích phân ở vế trái không vượt quá $w \lvert \frac1W - \frac1V \rvert + \frac1V \lvert w - v \rvert$. Phần thứ nhất có tích phân $\frac1V \lvert V - W \rvert \le \frac1V \int \lvert w - v \rvert$.

*Bước 1.* Cố định $R \ge 1$. Ta chỉ ra rằng
$$ D_n(R) = \int_{B_R} \lvert w_n - v_n \rvert \, dh \to 0 \quad \text{theo xác suất} . $$ {#eq:brvm-ball}
Cố định $h \in B_R$. Theo @eq:cgla-lan, $Z_n(h) - v_n(h) \to 0$ theo xác suất, vì $v_n(h)$ bị chặn theo xác suất. Cho $K, \eta > 0$, đặt $A = \{ \lvert \Delta_n \rvert \le K \}$, và gọi $F$ là biến cố $\lvert Z_n(h) - v_n(h) \rvert > \eta$. Trên $A$, ta có $v_n(h) \le e^{RK}$. Do đó
$$ E [ \mathbf{1}_A \lvert Z_n(h) - v_n(h) \rvert ] \le \eta + E [ \mathbf{1}_F Z_n(h) ] + e^{RK} P(F) . $$
Số hạng ở giữa không vượt quá $P^n_{\theta_0 + h/\sqrt n}(F)$. Vì $P(F) \to 0$, số hạng này tiến tới $0$ nhờ tính liền kề (@cor:cgla-linear). Vậy vế trái tiến tới $0$. Vế trái không vượt quá $1 + e^{RK}$, vì $E Z_n(h) \le 1$. Theo định lý Tonelli và định lý hội tụ trội (@thm:mct-dominated), $E [ \mathbf{1}_A \int_{B_R} \lvert Z_n - v_n \rvert \, dh ] \to 0$. Xác suất của $A$ gần $1$ khi $K$ lớn, với mọi $n$, vì $\Delta_n$ hội tụ theo phân phối. Vậy $\int_{B_R} \lvert Z_n - v_n \rvert \, dh \to 0$ theo xác suất. Thừa số $\pi(\theta_0 + h/\sqrt n)/\pi(\theta_0)$ tiến tới $1$ đều trên $B_R$, và $\int_{B_R} v_n \, dh$ bị chặn theo xác suất. Từ đó suy ra @eq:brvm-ball.

*Một cận dưới.* Đặt $b_n = \frac12 \int_{B_1} v_n \, dh$. Vì $v_n \ge \exp(-\lvert \Delta_n \rvert - \frac12 \lvert I \rvert)$ trên $B_1$, biến $1/b_n$ bị chặn theo xác suất. Theo @eq:brvm-ball với $R = 1$, ta có $\int_{B_1} w_n \, dh \ge b_n$ với xác suất tiến tới $1$.

*Bước 2.* Gọi $d_n(R)$ là khoảng cách giữa hai phân phối sau khi cả hai được thu hẹp trên $B_R$ và chuẩn hóa. Nếu $\int_{B_R} w_n \, dh = 0$, đặt $d_n(R) = 1$. Khi đó $D_n(R) \ge 2 b_n$. Theo @eq:brvm-weights, $d_n(R) \le D_n(R)/(2 b_n) \to 0$ theo xác suất với mỗi $R \ge 1$ cố định. Vậy có các số $n_1 < n_2 < \cdots$ sao cho $P(d_n(j) > \frac1j) < \frac1j$ với mọi $n \ge n_j$. Đặt $M_n = j$ với $n_j \le n < n_{j + 1}$. Khi đó $M_n \to \infty$ và $d_n(M_n) \to 0$ theo xác suất. Ta có thể lấy các số $n_j$ đủ lớn để $M_n \le \varrho \sqrt n$.

*Bước 3.* Cho $M_n \to \infty$ là một dãy bất kỳ. Ta chỉ ra rằng
$$ \Pi_n \{ \lvert \theta - \theta_0 \rvert \ge M_n/\sqrt n \} \to 0 \quad \text{theo xác suất} . $$ {#eq:brvm-rate}
Gọi $U_n$ là tập này, $\phi_n$ là các kiểm định của @lem:brvm-tests, và đặt $r = \lvert \theta - \theta_0 \rvert$. Như trong @eq:brvm-swap,
$$ \begin{aligned} & E \Big[ (1 - \phi_n) \int_{U_n} \frac{L_n(\theta)}{L_n(\theta_0)} \, \pi(d\theta) \Big] \le \int_{U_n} E_\theta (1 - \phi_n) \, \pi(d\theta) \\ & \quad \le 2 \pi(\theta_0) \int_{r \ge M_n/\sqrt n} e^{-cn r^2} \, d\theta + e^{-cn \varrho^2} \\ & \quad = n^{-k/2} \Big( 2 \pi(\theta_0) \int_{\lvert h \rvert \ge M_n} e^{-c \lvert h \rvert^2} \, dh + n^{k/2} e^{-cn \varrho^2} \Big) . \end{aligned} $$
Ta đã tách tích phân tại $r = \varrho \le 1$. Biểu thức trong cặp ngoặc cuối cùng tiến tới $0$. Mẫu số của phân phối hậu nghiệm, chia cho $L_n(\theta_0)$, ít nhất bằng
$$ \int_{r \le 1/\sqrt n} \frac{L_n(\theta)}{L_n(\theta_0)} \, \pi(\theta) \, d\theta = n^{-k/2} \, \pi(\theta_0) \int_{B_1} w_n \, dh \ge n^{-k/2} \, \pi(\theta_0) \, b_n $$
với xác suất tiến tới $1$. Vậy $\Pi_n(U_n) \le \phi_n + o_P(1)/b_n \to 0$ theo xác suất.

*Bước 4.* Với một phân phối $Q$ và một tập $C$ có $Q(C) > 0$, phân phối có điều kiện $Q(\cdot \mid C)$ chỉ nhỏ hơn $Q$ trên phần bù của $C$. Vậy
$$ d_{TV} ( Q, Q(\cdot \mid C) ) = Q(C^c) . $$ {#eq:brvm-condition}
Lấy $C = B_{M_n}$ với dãy của bước 2. Với $\tilde\Pi_n$, khối lượng ở ngoài tiến tới $0$ theo bước 3; với phân phối chuẩn, điều đó đúng vì $\Delta_n$ bị chặn theo xác suất. Kết hợp với $d_n(M_n) \to 0$ và bất đẳng thức tam giác, ta chứng minh xong phần 1.

*Phần 2.* Khoảng cách trong @eq:brvm-main không thay đổi khi ta áp dụng cùng một phép dịch chuyển và cùng một phép đổi tỉ lệ cho cả hai phân phối. Vậy nó không vượt quá khoảng cách của phần 1 cộng với khoảng cách giữa $N(I^{-1} \Delta_n, I^{-1})$ và $N(\sqrt n (T_n - \theta_0), \hat I_n^{-1})$. Ta trừ đi $I^{-1} \Delta_n$. Theo bổ đề Scheffé (@prop:pexp-scheffe), khoảng cách giữa $N(0, I^{-1})$ và $N(t, J^{-1})$ là một hàm của $(t, J)$ liên tục tại $(0, I)$, nơi nó bằng $0$.
:::

::: example ex:brvm-coin (Trở lại với đồng xu)
Cho $0 < \theta_0 < 1$. Mô hình đồng xu khả vi theo trung bình bình phương (@prop:cgla-dqm-sufficient) với $I = \frac{1}{\theta_0 (1 - \theta_0)}$, và @ex:brvm-schwartz-coin có các kiểm định cần thiết. Vậy định lý đúng cho Ann và cho Carl. Với $T_n = \bar X$ và $\hat I_n = \frac{1}{\bar X (1 - \bar X)}$ (và $\hat I_n = 1$ nếu $\bar X \in \{0, 1\}$), phân phối chuẩn này là phân phối của Bob. Như vậy ta đã chứng minh phát biểu của @sec:conj-large-samples cho một đồng xu.
:::

Định lý không nói gì về tốc độ, và Carl cần nhiều dữ liệu hơn Ann rất nhiều (@fig:brvm-distance).

::: figure fig:brvm-distance {fig=p7-brvm-distance width=0.8}
Khoảng cách biến phân toàn phần giữa phân phối hậu nghiệm của một đồng xu có $30$ phần trăm mặt ngửa và $N(0.3, 0.21/n)$, trên các trục lôgarit: với tiên nghiệm đều (nét liền) và với tiên nghiệm $\operatorname{Beta}(20, 5)$ (nét đứt). Đường nét chấm là $0.233/\sqrt n$.
:::

::: check chk:brvm-theorem
1. Bước nào không còn đúng nếu mật độ tiên nghiệm bằng $0$ tại $\theta_0$? Điều gì xảy ra với mật độ $\frac32 \theta^2$ trên $(-1, 1)$ và $\theta_0 = 0$?
2. Tiên nghiệm có khối lượng $\frac12$ tại điểm $0.9$ và phần còn lại có phân phối đều, và $\theta_0 = 0.3$. Định lý có đúng không?
:::
