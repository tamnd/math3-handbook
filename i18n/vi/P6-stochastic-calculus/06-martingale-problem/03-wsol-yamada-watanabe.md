---
title: Định lý Yamada-Watanabe
source: content/P6-stochastic-calculus/06-martingale-problem/03-wsol-yamada-watanabe.md
source_hash: "b40859cb"
translator: agent
reviewed_by: ""
---

Hai nghiệm yếu có thể sống trên các không gian khác nhau, nên tính duy nhất theo quỹ đạo không nói trực tiếp điều gì về chúng. Cách khắc phục là dựng một không gian chứa bản sao của cả hai, với một chuyển động Brown chung (@fig:wsol-gluing). Để làm việc này, trước hết ta kiểm tra rằng một cặp có là nghiệm hay không chỉ phụ thuộc vào phân phối đồng thời của $(X, B)$.

::: figure fig:wsol-gluing {fig=p6-wsol-gluing width=0.95}
Không gian trong chứng minh của @thm:wsol-yamada-watanabe. Mỗi nghiệm $(X^j, B^j)$ trên không gian riêng của nó cho phân phối có điều kiện $Q^j(w, \cdot)$ của $X^j$ khi biết $B^j = w$, và @eq:wsol-gluing ghép hai phân phối này trên một tích của các không gian quỹ đạo, với một quỹ đạo Brown chung $w$.
:::

::: lemma lem:wsol-law (Có là nghiệm hay không chỉ phụ thuộc vào phân phối đồng thời)
Cho $X$ là một quá trình liên tục và thích nghi trong $\mathbb{R}^d$, $B$ là một chuyển động Brown trong $\mathbb{R}^m$ đối với $(\mathcal{F}_t)$, và $\sigma$ là một hàm Borel sao cho, hầu chắc chắn, $\int_0^t \lvert \sigma(X_s) \rvert^2 \, ds < \infty$ với mọi $t$. Khi đó có các ánh xạ Borel $\Phi_n \colon C^d \times C^m \to C^d$, chỉ phụ thuộc vào $\sigma$, sao cho $\rho(\Phi_n(X, B), \int_0^\cdot \sigma(X_s) \, dB_s) \to 0$ theo xác suất. Nói riêng:

1. phân phối của bộ ba $(X, B, \int_0^\cdot \sigma(X_s) \, dB_s)$ chỉ phụ thuộc vào phân phối của cặp $(X, B)$;
2. Giả sử $(X, B)$ là một nghiệm yếu của @eq:wsol-sde, và $(X', B')$ là một cặp cùng loại, có cùng phân phối, trên một không gian có bộ lọc khác. Khi đó $(X', B')$ là một nghiệm yếu với cùng phân phối ban đầu.
:::

::: proof
Đặt $t_k = k/n$. Với $x \in C^d$, gọi $H^n(x)$ là hàm bậc thang bằng $n \int_{t_{k-1}}^{t_k} \sigma(x(r)) \, dr$ trên $(t_k, t_{k+1}]$ với $k \ge 1$, và bằng $0$ trên $[0, t_1]$ cũng như ở mọi nơi mà một tích phân phân kỳ. Đặt $\Phi_n(x, w)(t) = \sum_k H^n_{t_{k+1}}(x) \, (w(t_{k+1} \wedge t) - w(t_k \wedge t))$. Các ánh xạ này là Borel theo định lý Fubini. Trên $(t_k, t_{k+1}]$, quá trình $H^n(X)$ nhận một giá trị đo được đối với $\mathcal{F}_{t_k}$, nên tích phân của nó theo $B$ là tổng $\Phi_n(X, B)$.

Cố định $T$ và một quỹ đạo với $f = \sigma(X_\cdot) \in L^2[0, T]$, và viết $A_n f = H^n(X)$. Theo bất đẳng thức Cauchy-Schwarz, giá trị trên $(t_k, t_{k+1}]$ có bình phương không vượt quá $n \int_{t_{k-1}}^{t_k} \lvert f \rvert^2 \, dr$, nên $\lVert A_n f \rVert_{L^2[0, T]} \le \lVert f \rVert_{L^2[0, T]}$. Với $g$ liên tục, $A_n g(s)$ là một trung bình của $g$ trên các điểm cách $s$ không quá $2/n$, trừ trên $[0, t_1]$, nên $A_n g \to g$ trong $L^2[0, T]$. Các hàm liên tục trù mật trong $L^2[0, T]$ (@thm:lsp-dense), và cùng với cận $\lVert A_n \rVert \le 1$, điều này cho $A_n f \to f$. Vậy $K^n = H^n(X) - \sigma(X)$ thỏa mãn $\int_0^T \lvert K^n_s \rvert^2 \, ds \to 0$ hầu chắc chắn.

Cho $\delta > 0$ và đặt $\tau_n = \inf\{t : \int_0^t \lvert K^n_s \rvert^2 \, ds \ge \delta\}$. Bất đẳng thức Doob (@prop:ctm-doob) và phép đẳng cự (@cor:itoi-isometry) cho $\mathbb{E} \sup_{t \le T \wedge \tau_n} \lvert \int_0^t K^n \, dB \rvert^2 \le 4 \delta$, nên
$$ \mathbb{P}\Bigl( \sup_{t \le T} \Bigl\lvert \int_0^t K^n_s \, dB_s \Bigr\rvert > \varepsilon \Bigr) \le \mathbb{P}\Bigl( \int_0^T \lvert K^n_s \rvert^2 \, ds \ge \delta \Bigr) + \frac{4 \delta}{\varepsilon^2} . $$
Số hạng thứ nhất dần tới $0$, và $\delta$ là tùy ý. Điều này đúng với mỗi $T$, và đó chính là sự hội tụ theo $\rho$.

Với phần 1, phân phối của $(X, B, \Phi_n(X, B))$ là ảnh của phân phối của $(X, B)$, và các bộ ba này hội tụ theo xác suất, do đó theo phân phối, tới $(X, B, \int \sigma(X) \, dB)$. Với phần 2, điều kiện $\int_0^t (\lvert b(x(s)) \rvert + \lvert \sigma(x(s)) \rvert^2) \, ds < \infty$ với mọi $t$ là một điều kiện Borel trên quỹ đạo $x$, nên nó đúng hầu chắc chắn với $X'$. Tập các bộ ba $(x, w, y)$ có $x(t) = x(0) + \int_0^t b(x(s)) \, ds + y(t)$ với mọi $t$ hữu tỉ là một tập Borel, và theo phần 1 nó có cùng xác suất $1$ đối với cả hai bộ ba. Theo tính liên tục, đẳng thức khi đó đúng với mọi $t$.
:::

Các ánh xạ $\Phi_n$ không liên quan đến bộ lọc. Vậy tích phân $\int \sigma(X) \, dB$ là như nhau với mọi bộ lọc mà đối với nó $X$ thích nghi và $B$ là một chuyển động Brown.

::: theorem thm:wsol-yamada-watanabe (Yamada và Watanabe)
Cho $x \in \mathbb{R}^d$. Giả sử @eq:wsol-sde có một nghiệm yếu xuất phát từ $x$, và có tính duy nhất theo quỹ đạo với các nghiệm xuất phát từ $x$. Khi đó:

1. có tính duy nhất theo phân phối với các nghiệm xuất phát từ $x$;
2. có một ánh xạ $F \colon C^m \to C^d$ sao cho với mỗi $t$, quỹ đạo của $F(w)$ trên $[0, t]$ đo được đối với $\mathbb{W}$-đầy đủ hóa của $\mathcal{W}_t = \sigma(w(s) : s \le t)$. Trên mọi không gian có bộ lọc với một chuyển động Brown $B$ trong $\mathbb{R}^m$ đối với $(\mathcal{F}_t)$, quá trình $F(B)$ là một nghiệm mạnh xuất phát từ $x$. Mọi nghiệm mạnh xuất phát từ $x$ trên không gian đó đều bằng $F(B)$ hầu chắc chắn.
:::

::: proof
*Bước 1: một không gian.* Cho $(X^1, B^1)$ và $(X^2, B^2)$ là các nghiệm yếu xuất phát từ $x$. Theo nhận xét sau @thm:cexp-regular-exists, mở rộng định lý đó cho các không gian mêtric đầy đủ và khả li, $X^j$ có một phân phối có điều kiện chính quy $Q^j(w, \cdot)$ khi biết $B^j$: $\mathbb{P}(X^j \in A, B^j \in D) = \int_D Q^j(w, A) \, \mathbb{W}(dw)$. Trên $\Omega = C^d \times C^d \times C^m$ với các tọa độ $(x^1, x^2, w)$, đặt
$$ \mathbb{P}(dx^1, dx^2, dw) = \mathbb{W}(dw) \, Q^1(w, dx^1) \, Q^2(w, dx^2) . $$ {#eq:wsol-gluing}
Bây giờ hai nghiệm đã được dán lại dọc theo $w$, và $(x^j, w)$ có phân phối của $(X^j, B^j)$.

*Bước 2: $w$ là một chuyển động Brown đối với cả hai.* Cố định $t$ và đặt $\theta_t w = w(t + \cdot) - w(t)$. Trên không gian của $X^j$, cặp $(X^j_{\cdot \wedge t}, B^j_{\cdot \wedge t})$ đo được đối với $\mathcal{F}_t$, và $\theta_t B^j$ độc lập với $\mathcal{F}_t$. Kiểm tra trên các tập $\{B^j_{\cdot \wedge t} \in D, \theta_t B^j \in E\}$ và dùng @thm:salg-pi-lambda, ta được $\mathbb{P}(X^j \in A \mid B^j) = \mathbb{P}(X^j \in A \mid B^j_{\cdot \wedge t})$ với $A \in \mathcal{C}_t$. Vậy $Q^j(\cdot, A)$ trùng $\mathbb{W}$-hầu khắp nơi với một hàm $q_j$ đo được đối với $\mathcal{W}_t$. Dưới $\mathbb{W}$, quỹ đạo $\theta_t w$ độc lập với $\mathcal{W}_t$ và có phân phối $\mathbb{W}$ (@prop:brown-increments). Do đó, với $A_1, A_2 \in \mathcal{C}_t$, $D \in \mathcal{W}_t$ và một tập Borel $E$,
$$ \begin{aligned} \mathbb{P}(x^1 \in A_1, x^2 \in A_2, w \in D, \theta_t w \in E) &= \int \mathbf{1}_D \, q_1 \, q_2 \, \mathbf{1}_E(\theta_t w) \, d\mathbb{W} \\ &= \mathbb{P}(x^1 \in A_1, x^2 \in A_2, w \in D) \, \mathbb{W}(E) . \end{aligned} $$
Theo @thm:salg-pi-lambda, $\theta_t w$ độc lập với $\sigma(x^1(s), x^2(s), w(s) : s \le t)$. Gọi $(\mathcal{G}_t)$ là bộ lọc này sau khi được đầy đủ hóa và làm cho liên tục phải. Tính độc lập chuyển sang $\mathcal{G}_t$, vì các số gia sau $t + \varepsilon$ độc lập với $\mathcal{G}_t$ và $w$ liên tục. Vậy $w$ là một chuyển động Brown đối với $(\mathcal{G}_t)$, và $x^1$ và $x^2$ thích nghi.

*Bước 3: tính duy nhất theo quỹ đạo.* Theo @lem:wsol-law, phần 2, mỗi $(x^j, w)$ là một nghiệm yếu xuất phát từ $x$ trên $(\Omega, (\mathcal{G}_t), \mathbb{P})$. Đây là hai nghiệm trên cùng một không gian với cùng một chuyển động Brown, nên $x^1 = x^2$ hầu chắc chắn. Khi đó $X^1$ và $X^2$ có phân phối của $x^1$ và của $x^2$, và hai phân phối này bằng nhau. Đây là phần 1.

*Bước 4: một hàm của nhiễu.* Lấy cùng một nghiệm yếu hai lần, nên $Q^1 = Q^2 = Q$. Bước 3 cho $\int (Q(w, \cdot) \otimes Q(w, \cdot))(\Delta) \, \mathbb{W}(dw) = 1$ với đường chéo $\Delta$ của $C^d \times C^d$. Vậy với $\mathbb{W}$-hầu mọi $w$ và mọi tập Borel $A$, $Q(w, A) \, Q(w, A^c) = 0$, và $Q(w, \cdot)$ chỉ nhận các giá trị $0$ và $1$. Một phân phối như vậy trên một không gian mêtric khả li là một khối lượng điểm. Thật vậy, với mỗi $k$, trong số đếm được các hình cầu bán kính $1/k$ phủ không gian, có một hình cầu có khối lượng $1$. Giao của các hình cầu này có khối lượng $1$ và có nhiều nhất một điểm. Ánh xạ $w \mapsto (Q(w, \cdot) \otimes Q(w, \cdot))(\Delta)$ đo được, theo @thm:salg-pi-lambda áp dụng cho các tập tích, nên tập $N_0$ nơi nó nhỏ hơn $1$ là một tập đo được có độ đo không. Ở ngoài $N_0$, phân phối $Q(w, \cdot)$ là một khối lượng điểm. Gọi $F(w)$ là điểm này với $w \notin N_0$, và là quỹ đạo hằng $x$ với $w \in N_0$. Với $A \in \mathcal{C}_t$, $\mathbf{1}_A(F(w)) = Q(w, A)$ ở ngoài $N_0$, và $Q(\cdot, A) = q$ hầu khắp nơi, với $q$ đo được đối với $\mathcal{W}_t$ theo Bước 2. Đây là tính đo được của $F$, và $(F(w), w)$ có phân phối của $(X^1, B^1)$.

*Bước 5: mọi không gian.* Cho $B$ là một chuyển động Brown đối với $(\mathcal{F}_t)$ trên một không gian có bộ lọc. Nó có phân phối $\mathbb{W}$, nên nghịch ảnh của các tập có $\mathbb{W}$-độ đo không là các tập có độ đo không, và các tập này thuộc $\mathcal{F}_0$. Do đó $F(B)$ liên tục và thích nghi, và $(F(B), B)$ có phân phối của nghiệm yếu $(X^1, B^1)$. Theo @lem:wsol-law, nó là một nghiệm, do đó là một nghiệm mạnh xuất phát từ $x$ trên không gian này, và theo tính duy nhất theo quỹ đạo, mọi nghiệm mạnh khác đều bằng nó.
:::

Đây là **định lý Yamada-Watanabe**. Các Bước 1 đến 3 chỉ dùng hai nghiệm được cho, nên riêng tính duy nhất theo quỹ đạo đã kéo theo tính duy nhất theo phân phối. Với giá trị ban đầu ngẫu nhiên, chứng minh vẫn như vậy: lấy điều kiện theo cặp $(X_0, B)$ thay cho $B$. Phần 2 cho nhiều hơn điều mà @def:ssde-strong-solution đòi hỏi: nghiệm là một hàm cố định của nhiễu, như nhau trên mọi không gian. Cùng với @thm:ssde-yamada, định lý biến các nghiệm yếu thành nghiệm mạnh. Trong trường hợp một chiều, một độ trôi Lipschitz và một hệ số khuếch tán với $\lvert \sigma(x) - \sigma(y) \rvert \le \sqrt{\lvert x - y \rvert}$ cho tính duy nhất theo quỹ đạo, và khi đó chỉ cần một nghiệm yếu là đủ. Mục 6.5 tìm được một nghiệm yếu khi $b$ và $\sigma$ còn bị chặn và $\sigma^2$ bị chặn dưới bởi một hằng số dương, và phát biểu định lý Skorokhod, áp dụng cho các hệ số có tăng trưởng tuyến tính. Tính duy nhất theo phân phối không cho tính duy nhất theo quỹ đạo: phương trình Tanaka trong Mục 6.8 có tính chất thứ nhất mà không có tính chất thứ hai.

::: check chk:wsol-yamada-watanabe
1. Ở chỗ nào chứng minh dùng việc $B^j$ là một chuyển động Brown đối với bộ lọc của không gian của $X^j$, chứ không chỉ là một chuyển động Brown?
2. Với $dX_t = dB_t$ xuất phát từ $0$, hạch $Q(w, \cdot)$ và ánh xạ $F$ của chứng minh là gì?
:::
