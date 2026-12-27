---
title: Sự tồn tại
source: content/P6-stochastic-calculus/06-martingale-problem/05-wsol-existence.md
source_hash: "8c21b893"
translator: agent
reviewed_by: ""
---

Phép lặp Picard cần các hệ số Lipschitz. Với các hệ số chỉ liên tục, ta đi một con đường yếu hơn. Lược đồ Euler-Maruyama (@def:ssde-euler-maruyama) cho một quá trình $X^h$ với mỗi bước $h$. Các quá trình này không nhất thiết hội tụ trên một không gian, nhưng các phân phối của chúng trên $C^d$ có điểm giới hạn, theo định lý Prokhorov, và mỗi điểm giới hạn giải bài toán martingale. Điều cốt yếu là môđun liên tục của $X^h$ có một cận không phụ thuộc vào $h$ (@fig:wsol-modulus).

::: figure fig:wsol-modulus {fig=p6-wsol-modulus width=0.95 panels=2}
Lược đồ cho $dX_t = \sigma(X_t) \, dB_t$ xuất phát từ $0$ với $\sigma(y) = 1 + \min(1, \sqrt{\lvert y \rvert})$. (a) Các xấp xỉ với $h = 1/4$ (nét chấm), $1/16$ (nét đứt) và $1/256$ (nét liền) trên cùng một quỹ đạo Brown. (b) Trung bình trên $500$ quỹ đạo của môđun $\max \{ \lvert X^h_t - X^h_s \rvert : \lvert t - s \rvert \le \delta \}$ trên $[0, 1]$, với $\delta$ từ $1/64$ đến $1/4$. Với $h = 1/4$, trung bình này tăng từ $0.619$ lên $1.761$, và với $h = 1/256$, từ $0.647$ lên $1.888$.
:::

::: theorem thm:wsol-existence (Sự tồn tại của nghiệm yếu)
Cho $m = d$, cho $b$ và $\sigma$ bị chặn và liên tục, và cho $a = \sigma \sigma^{\mathsf T}$ là eliptic đều: $\xi^{\mathsf T} a(y) \xi \ge \lambda \lvert \xi \rvert^2$ với mọi $y, \xi \in \mathbb{R}^d$, trong đó $\lambda > 0$ là một hằng số. Khi đó @eq:wsol-sde có một nghiệm yếu xuất phát từ mỗi $x \in \mathbb{R}^d$.
:::

::: proof
*Bước 1: các mômen.* Cho $0 < h \le 1$, cho $B$ là một chuyển động Brown trong $\mathbb{R}^d$, và cho $X^h$ là lược đồ liên tục của @def:ssde-euler-maruyama xuất phát từ $x$, với $\eta(s) = h \lfloor s/h \rfloor$. Gọi $K$ là một cận của $\lvert b \rvert$ và $\lvert \sigma \rvert$. Với $s < t \le T$, phần trôi của $X^h_t - X^h_s$ có độ lớn không quá $K (t - s)$. Mỗi thành phần của phần ngẫu nhiên là một martingale theo $t$ với móc $\int_s^t \sum_k \sigma_{ik}(X^h_{\eta(r)})^2 \, dr \le K^2 (t - s)$, nên @thm:bdg-bdg với $p = 4$ chặn mômen bậc bốn của nó bởi $C_4 K^4 (t - s)^2$. Do đó
$$ \mathbb{E} \lvert X^h_t - X^h_s \rvert^4 \le C \, (t - s)^2 \qquad \text{với } 0 \le s \le t \le T , $$ {#eq:wsol-moment}
với $C$ phụ thuộc vào $K$, $d$ và $T$ nhưng không phụ thuộc vào $h$.

*Bước 2: tính chặt.* Cố định $N$ và $\gamma = 1/8$. Các Bước 1 và 2 trong chứng minh của @thm:bmc-kolmogorov-chentsov, với $\alpha = 4$, $\beta = 1$ và $T = N$, áp dụng được cho mỗi tọa độ $Y$ của $X^h$. Chúng cho một biến ngẫu nhiên $K_Y$ với $\lvert Y_t - Y_s \rvert \le c \, K_Y \lvert t - s \rvert^\gamma$ khi $s, t \in [0, N]$ và $\lvert t - s \rvert < 1$, trước hết trên các điểm nhị phân rồi ở mọi nơi theo tính liên tục, trong đó $c$ chỉ phụ thuộc vào $\gamma$, còn $\mathbb{E} K_Y^4 \le N C \sum_n 2^{-n/2}$. Theo bất đẳng thức Markov, môđun của $Y$ trên $[0, N]$ thỏa mãn $\mathbb{P}(\omega_Y(\delta) \ge \varepsilon) \le c^4 \, \mathbb{E} K_Y^4 \, \delta^{1/2} / \varepsilon^4$, đều theo $h$. Cố định một dãy $h_n \to 0$ trong $(0, 1]$. Sau phép đổi thời gian $u \mapsto N u$, @thm:dnsk-tightness, áp dụng cho dãy các phân phối của $X^{h_n}$, cho thấy các phân phối của mỗi tọa độ trên $[0, N]$ lập thành một họ chặt. Các phân phối của $X^{h_n}$ trên $C([0, N], \mathbb{R}^d)$ cũng vậy, vì tích của hữu hạn tập compact là compact. Với $\eta > 0$ cho trước, chọn các tập compact $K_N$ sao cho $\mathbb{P}(X^{h_n}|_{[0, N]} \notin K_N) \le \eta 2^{-N}$ với mọi $n$. Theo một lập luận đường chéo, tập các quỹ đạo $y$ có $y|_{[0, N]} \in K_N$ với mọi $N$ là compact đối với $\rho$, và $X^{h_n}$ nằm ngoài tập này với xác suất không quá $\eta$. Vậy các phân phối $\mathbb{P}^{h_n}$ của $X^{h_n}$ lập thành một họ chặt trên $C^d$. Theo @thm:wconv-prokhorov, một dãy con, mà ta vẫn gọi là $\mathbb{P}^{h_n}$, hội tụ yếu tới một phân phối $\mathbb{P}$.

*Bước 3: giới hạn giải bài toán martingale.* Trước hết, $\mathbb{E}^{\mathbb{P}} \min(1, \lvert X_0 - x \rvert) = \lim_n \mathbb{E}^{\mathbb{P}^{h_n}} \min(1, \lvert X_0 - x \rvert) = 0$, nên $\mathbb{P}(X_0 = x) = 1$. Cố định $f \in C_c^\infty$, $s < t$, và $G(y) = g(y(s_1), \dots, y(s_k))$ với $s_i \le s$ và $g$ bị chặn và liên tục. Vì $\mathcal{L} f$ bị chặn và liên tục, hàm
$$ \Phi(y) = \Bigl( f(y(t)) - f(y(s)) - \int_s^t \mathcal{L} f(y(r)) \, dr \Bigr) G(y) $$
bị chặn và liên tục trên $C^d$, nên $\mathbb{E}^{\mathbb{P}^{h_n}} \Phi \to \mathbb{E}^{\mathbb{P}} \Phi$. Theo công thức Itô, $f(X^h_t) - f(x) - \int_0^t \mathcal{L}^h_r \, dr$ là một martingale, trong đó $\mathcal{L}^h_r$ là $\mathcal{L} f(X^h_r)$ với các hệ số lấy tại $X^h_{\eta(r)}$ thay cho $X^h_r$. Vì $G(X^h)$ đo được đối với $\mathcal{F}_s$, ta có
$$ \mathbb{E} \, \Phi(X^h) = \mathbb{E} \Bigl[ G(X^h) \int_s^t \bigl( \mathcal{L}^h_r - \mathcal{L} f(X^h_r) \bigr) \, dr \Bigr] . $$
Hàm dưới dấu tích phân bị chặn, và nó triệt tiêu trừ khi $X^h_r$ nằm trong giá của $f$. Ở đó nó nhỏ khi $\lvert X^h_{\eta(r)} - X^h_r \rvert$ nhỏ, vì $a$ và $b$ liên tục đều trên các tập compact, và $\mathbb{E} \lvert X^h_r - X^h_{\eta(r)} \rvert^4 \le C h^2$ theo @eq:wsol-moment. Vậy hàm dưới dấu tích phân dần tới $0$ theo xác suất, và theo định lý hội tụ bị chặn, $\mathbb{E} \, \Phi(X^h) \to 0$. Do đó $\mathbb{E}^{\mathbb{P}} \Phi = 0$. Họ các biến cố $A \in \mathcal{C}_s$ có $\mathbb{E}^{\mathbb{P}}[(M^f_t - M^f_s) \mathbf{1}_A] = 0$ đóng đối với hiệu của hai biến cố lồng nhau và đối với hợp tăng. Họ này chứa các tập $\{y(s_1) \in U_1, \dots, y(s_k) \in U_k\}$ với $U_i$ mở, vì $\mathbf{1}_{U_i}$ là giới hạn tăng của các hàm liên tục. Các tập này lập thành một π-hệ sinh ra $\mathcal{C}_s$, nên theo @thm:salg-pi-lambda, $M^f$ là một martingale dưới $\mathbb{P}$.

*Bước 4: một nghiệm yếu.* Với $\xi \in \mathbb{R}^d$, ta có $\lvert \sigma^{\mathsf T} \xi \rvert^2 = \xi^{\mathsf T} a \xi \ge \lambda \lvert \xi \rvert^2$, nên $\sigma(y)$ khả nghịch và $\lvert \sigma(y)^{-1} \rvert \le \lambda^{-1/2}$. Theo @thm:wsol-equivalence, phần 3, $\mathbb{P}$ là phân phối của một nghiệm yếu xuất phát từ $x$.
:::

Tính eliptic chỉ được dùng ở Bước 4. Skorokhod đã chứng minh rằng các hệ số liên tục với $\lvert b(y) \rvert + \lvert \sigma(y) \rvert \le K (1 + \lvert y \rvert)$ cho một nghiệm yếu xuất phát từ mỗi $x$, không cần điều kiện nào trên $a$ [@skorokhod1965]. Chứng minh là chứng minh ở trên, với dạng tổng quát của phần 3 và một phép cắt để xử lý sự tăng trưởng [@ikedawatanabe1989, Chapter IV]. Định lý này được phát biểu ở đây mà không chứng minh. Nó áp dụng cho phương trình Cox-Ingersoll-Ross của @ex:ssde-cir, có các hệ số $\kappa(\theta - y)$ và $\sigma \sqrt{\lvert y \rvert}$ liên tục và tăng không nhanh hơn tuyến tính. Phương trình đó có tính duy nhất theo quỹ đạo theo @thm:ssde-yamada, nên @thm:wsol-yamada-watanabe biến nghiệm yếu thành một nghiệm mạnh, duy nhất theo phân phối.

::: example ex:wsol-scheme-law (Phân phối của lược đồ khi bước giảm)
Cho $d = m = 1$, $b = 0$, $x = 0$ và $\sigma(y) = 1 + \min(1, \sqrt{\lvert y \rvert})$. Hàm $\sigma$ này liên tục, có giá trị trong $[1, 2]$ và không Lipschitz tại $0$. @thm:wsol-existence cho một nghiệm yếu. Vì $\lvert \sigma(y) - \sigma(z) \rvert \le \sqrt{\lvert y - z \rvert}$, @thm:ssde-yamada cho tính duy nhất theo quỹ đạo, nên phân phối $\mathbb{P}$ của nghiệm là duy nhất. Mọi điểm giới hạn của $\mathbb{P}^h$ đều là $\mathbb{P}$, do đó, theo tính chặt, cả họ hội tụ tới $\mathbb{P}$ khi $h \to 0$. Hàm `EulerEnds` của `examples/P6/weaksolutions`, với hạt giống $62$ và $100000$ quỹ đạo cho mỗi bước, cho:

| $h$ | $\mathbb{E} X_1$ | $\mathbb{E} X_1^2$ | $\mathbb{P}(X_1 \le 1)$ |
| --- | --- | --- | --- |
| $1/4$ | $0.0006$ | $2.4601$ | $0.7635$ |
| $1/16$ | $0.0034$ | $2.7935$ | $0.7595$ |
| $1/64$ | $-0.0037$ | $2.8772$ | $0.7642$ |
| $1/256$ | $-0.0014$ | $2.8776$ | $0.7634$ |

Các trung bình ở gần $0$, đúng như tính đối xứng $\sigma(-y) = \sigma(y)$ đòi hỏi. Mômen bậc hai là $\mathbb{E} \int_0^1 \sigma(X_s)^2 \, ds$, nằm giữa $1$ và $4$. Nó tăng từ $2.46$ lên $2.88$ rồi ở lại cách $2.88$ không quá một sai số chuẩn, khoảng $0.015$. @fig:wsol-tightness cho thấy biểu đồ tần suất của lược đồ thô nhất thấp hơn ở giữa.
:::

::: figure fig:wsol-tightness {fig=p6-wsol-tightness width=0.95}
Các biểu đồ tần suất của $X^h_1$ trong @ex:wsol-scheme-law trên $100000$ quỹ đạo, với $h = 1/4$ (nét chấm), $1/16$ (nét đứt) và $1/256$ (nét liền). Đỉnh tại $0$ cao lên khi bước giảm, từ khoảng $0.31$ lên $0.35$ và $0.42$; ở xa vùng giữa, ba biểu đồ tần suất gần nhau.
:::

::: check chk:wsol-existence
1. Bước 3 của chứng minh dùng tính liên tục của $b$ và $\sigma$ ở chỗ nào?
2. Vì sao cận $\mathbb{E} \lvert X^h_t - X^h_s \rvert^2 \le C (t - s)$ không đủ cho Bước 2?
:::
