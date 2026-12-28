---
title: "Lời giải"
source: content/T8-diophantine-approximation/11-metric-approximation/solutions.md
source_hash: "57e0cdec"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dmet-opening
1. $W(\psi) = (0, 1)$. Cho $0 < \xi < 1$. Với mọi số nguyên tố $q$ đủ lớn, số $q\xi$ không phải là số nguyên. Khi đó khoảng mở từ $q\xi - 1$ đến $q\xi + 1$ chứa hai số nguyên liên tiếp, và một trong hai số đó không chia hết cho $q$. Với $\xi = 0$, điều kiện là $\lvert a\rvert < 1$, nên $a = 0$, và $q = 1$ là nghiệm duy nhất.
2. Không. Với $q \geq 3$, khoảng cách từ $\frac12$ đến một phân số tối giản $\frac aq$ ít nhất là $\frac1{2q}$. Nhưng $\frac1{q^2\log q} < \frac1{2q}$, vì $q\log q \geq 3\log3 > 2$.
3. Không. Với $q = 2^k$ và $k \geq 1$, ta có $\frac{\varphi(q)}q = \frac12$. Vậy vô hạn số hạng là $\frac1{200}$, và tổng phân kỳ.
:::

::: answer chk:dmet-zero-one
1. Mật độ của $D_j$ tại $x$ là một giới hạn trên các khoảng quanh $x$ có độ dài tiến đến $0$. Chứng minh áp dụng nó cho $[x - \ell_k, x + \ell_k]$ với vô hạn $k$.
2. Ở đây $q = 6$ và $q' = 3$, nên lớp là $1$. Ánh xạ $x \mapsto 2x + \frac12$ đưa $\frac56$ đến $\frac{13}6$, tức là $\frac16$ trên đường tròn.
3. Nó đưa $\frac aq$ đến $\frac a{q/p}$, một phân số tối giản với mẫu số khác. Giá trị $\psi(q/p)$ không liên quan gì đến $\psi(q)$.
:::

::: answer chk:dmet-duffin-schaeffer
1. Với $q = r$, hiệu $k = 0$ xuất hiện, ở $\varphi(q)$ cặp có $a = b$. Các giao của chúng có tổng độ đo là $\frac{2\psi(q)\varphi(q)}q$, và số này không bị chặn bởi một bội của $\psi(q)^2$.
2. $S_Q = \frac Q2$ và $D_Q = \frac{Q^2}2$, nên bổ đề cho $\operatorname{leb}(E) \geq \frac12$. Đây là giá trị chính xác.
3. Đúng khi và chỉ khi $c \leq \frac12$. Ta có $\frac{\varphi(q)}q = \frac12$ với các lũy thừa $q \geq 2$ của $2$. Nếu tổng của $\psi$ phân kỳ, thì số hạng $q = 1$ không giúp được gì cho một $c$ lớn hơn.
:::

::: answer chk:dmet-koukoulopoulos-maynard
1. Nửa hội tụ, @prop:dmet-convergence. Với nửa phân kỳ, chương này chỉ có trường hợp của @thm:dmet-duffin-schaeffer.
2. Không. Với các $q$ này, thương $\frac{\varphi(q)}q = \prod_{i\leq j}(1 - \frac1{p_i})$ tiến đến $0$. Vậy trung bình các thương của $J$ số $q$ đầu tiên như vậy tiến đến $0$, và @eq:dmet-average sai với mỗi $c > 0$.
3. Đặt $\psi_1 = \frac12$ tại vô hạn $q$ này và $\psi_1 = 0$ ở những chỗ khác. Khi đó $\sum\psi_1(q) = \infty$, và @eq:dmet-average đúng với $c = \frac1{10}$. Vậy $\operatorname{leb}(W(\psi_1)) = 1$ theo @thm:dmet-duffin-schaeffer, và $W(\psi_1) \subseteq W(\psi)$.
:::

::: answer chk:dmet-jarnik
1. $\frac23$ và $\frac1{100}$.
2. Với $\tau = 2$, ta có $\rho_k = \frac1{4n_k^2} > g_k$ với mỗi $n_k$, nên lựa chọn 1 là không thể: các khoảng của một tầng không nhất thiết có khe hở.
3. Số $\rho_{k-1}$ được cố định trước $n_k$, và $\log\frac1{\rho_k} = \tau\log(2n_k)$ tiến đến vô cùng cùng với $n_k$.
:::

::: answer chk:dmet-schmidt-game
1. Có. Nó chứa $\mathrm{Bad}$, và một chiến lược đạt đến $\mathrm{Bad}$ thì đạt đến mỗi tập lớn hơn.
2. Không. Cho khoảng của Bob có tâm $\frac12$ và bán kính $\rho$. Tâm của câu trả lời của Alice cách $\frac12$ không quá $(1 - \alpha)\rho < \alpha\rho$. Nếu $\beta \leq \frac{2\alpha-1}\alpha$, thì Bob lại có thể chọn tâm $\frac12$, vì $(1 - \alpha)\rho + \alpha\beta\rho \leq \alpha\rho$. Vậy anh đạt đến $\xi = \frac12$.
3. Nó cho $\gamma > 0$ với mọi $\beta$. Với $\alpha > \frac12$, số $\gamma$ không dương nếu $\beta$ nhỏ.
:::

::: answer chk:dmet-groshev
1. Với $\tau \leq \frac mn$, vì $\sum_rr^{m-1-\tau n}$ phân kỳ khi và chỉ khi $\tau$ thỏa mãn điều kiện này.
2. Với tọa độ thứ nhất $x$ của hàng, các tập là $\lVert x\rVert < \frac18$ và $\lVert2x\rVert < \frac18$. Cả hai có độ đo $\frac14$. Tập thứ hai gồm các $x$ cách $0$ hoặc $\frac12$ một khoảng nhỏ hơn $\frac1{16}$. Giao có độ đo $\frac18$, gấp đôi tích $\frac1{16}$.
3. Trong nửa phân kỳ. Với $m = 1$, mọi $q$ song song với nhau, và $P = \{1\}$.
:::

::: answer chk:dmet-littlewood
1. Nếu $\alpha$ vô tỉ, thì $q\lVert q\alpha\rVert < 1$ với vô hạn $q$, nên $q\lVert q\alpha\rVert^2 < \frac1q$. Nếu $\alpha$ hữu tỉ, thì tích là $0$ với vô hạn $q$.
2. Không. Với vô hạn $q$, ta có $\lVert q\sqrt2\rVert < \frac1q$, và số này nhỏ hơn $(\frac cq)^i$ nếu $q$ đủ lớn, vì $i < 1$. Và $\lVert q \cdot 0\rVert = 0$.
3. Hầu mọi $\xi$ chỉ có hữu hạn $q$ với $\lVert q\xi\rVert < q^{-1-\varepsilon}$. Sai số của dạng tối giản của $\frac pq$ cũng nhỏ hơn lũy thừa $-2 - \varepsilon$ của mẫu số của nó. Vậy đây là @prop:dmet-convergence với $\psi(q) = q^{-1-\varepsilon}$.
:::

::: answer chk:dmet-link-dynamics
1. $a_{k+1} \geq \log q_k$, vì sai số nhỏ hơn $\frac1{a_{k+1}q_k^2}$.
2. Một nghiệm $\frac aq$ có sai số nhỏ hơn $\frac1{100q^2}$, nên theo định lý Legendre, nó là một phân số hội tụ $\frac{p_k}{q_k}$. Nó cần một số nguyên tố $q_k$ và một thương riêng $a_{k+1} > 98$ tại cùng một vị trí $k$. Các chữ số $a_1, \dots, a_k$ xác định $q_k$, nhưng không có điều kiện đơn giản nào về chúng nói rằng $q_k$ là số nguyên tố.
:::

## Bài tập

::: solution exr:dmet-twelve
Các phân số là $\frac1{12}, \frac5{12}, \frac7{12}, \frac{11}{12}$. Theo @eq:dmet-measure, $\operatorname{leb}(A_{12}) = 2\psi(12)\frac4{12}$. Đây là $\frac16$ với $\psi(12) = \frac14$ và $\frac13$ với $\psi(12) = \frac12$.
:::

::: solution exr:dmet-square
Vì $\frac{\varphi(q)}q \leq 1$, tổng trong @prop:dmet-convergence không quá $\sum\frac1{q^2} < \infty$. Hợp có độ đo không quá $\sum_{q\geq10}\frac2{q^2} < 2\sum_{q\geq10}\frac1{q(q-1)} = \frac29$. Cho $\xi = \frac br$ với $r \geq 1$. Với một phân số tối giản $\frac aq \neq \xi$, khoảng cách ít nhất là $\frac1{qr}$. Số này lớn hơn $\frac{\psi(q)}q = \frac1{q^3}$ khi $q^2 > r$. Vậy $\xi$ chỉ nằm trong $A_q$ với hữu hạn $q$.
:::

::: solution exr:dmet-coprime
Ánh xạ $(a, b) \mapsto ar - bq$ từ $\mathbb{Z}/q \times \mathbb{Z}/r$ đến $\mathbb{Z}/qr$ là một đồng cấu. Nếu $ar - bq \equiv 0$ theo môđun $qr$, thì $q \mid a$ và $r \mid b$, nên ánh xạ là đơn ánh, và theo số phần tử, nó là song ánh. Một ước nguyên tố của $q$ chia hết $ar - bq$ khi và chỉ khi nó chia hết $a$, và một ước nguyên tố của $r$ khi và chỉ khi nó chia hết $b$. Vậy $k$ nguyên tố cùng nhau với $qr$ khi và chỉ khi $a$ nguyên tố cùng nhau với $q$ và $b$ nguyên tố cùng nhau với $r$.

Với $\psi = \frac12$, tập $A_4$ gồm hai khoảng, từ $\frac18$ đến $\frac38$ và từ $\frac58$ đến $\frac78$. Tập $A_5$ lấp đầy khoảng từ $\frac1{10}$ đến $\frac9{10}$, trừ ba điểm. Vậy giao có độ đo $\operatorname{leb}(A_4) = \frac12$. Tích là $\frac12 \cdot \frac45 = \frac25$.
:::

::: solution exr:dmet-vwa
Nếu $\xi \in W(\tau)$ với $\tau > 2$, thì $\xi \in W(2 + \frac1n)$ với một số nguyên $n \geq 1$ nào đó. Với $\tau = 2 + \frac1n$, tổng trong @prop:dmet-convergence không quá $\sum q^{1-\tau} = \sum q^{-1-1/n} < \infty$. Vậy mỗi $W(2 + \frac1n)$ có độ đo $0$, và hợp của họ đếm được các tập này cũng vậy.
:::

::: solution exr:dmet-primes
Với một số nguyên tố $p$, ta có $\frac12 \leq \frac{\varphi(p)}p = 1 - \frac1p \leq 1$, nên mỗi tổng không quá hai lần tổng kia. Nếu $\sum_p\psi(p) = \infty$, thì @eq:dmet-average đúng với $c = \frac12$ và mọi $Q$. Vậy $\operatorname{leb}(W(\psi)) = 1$ theo @thm:dmet-duffin-schaeffer. Nếu tổng hội tụ, thì độ đo là $0$ theo @prop:dmet-convergence. Tổng $\sum\frac1p$ phân kỳ (T1, @prop:cheb-reciprocals), nên độ đo thứ nhất là $1$. Tổng $\sum p^{-1.1} \leq \sum_{n\geq1}n^{-1.1}$ hội tụ, nên độ đo thứ hai là $0$.
:::

::: solution exr:dmet-block
Ở đây $\psi(q) = \frac q{300}$ với $q = 2, 3, 5, 6, 10, 15, 30$. Tổng thứ nhất là $\frac{2 + 3 + 5 + 6 + 10 + 15 + 30}{300} = \frac{71}{300}$. Tổng thứ hai là $\frac1{300}\sum\varphi(q) = \frac{30 - 1}{300} = \frac{29}{300}$. Điều kiện $\lVert q\xi\rVert < \frac q{300}$ có nghĩa là $\xi$ cách một phân số có mẫu số $q$, tối giản hay không, một khoảng nhỏ hơn $\frac1{300}$. Với mọi $q$ gộp lại, đây là các phân số $\frac b{30}$. Trên đường tròn có $30$ phân số như vậy, và các khoảng có độ dài $\frac2{300}$ của chúng rời nhau. Vậy độ đo là $\frac{60}{300} = \frac15$.
:::

::: solution exr:dmet-digit
Gọi $I$ là tập mọi số của $[0, 1)$ có $k$ chữ số đầu cho trước, một khoảng có độ dài $10^{-k}$. Các chữ số đầu không ảnh hưởng gì đến $E$, nên $E \cap I$ là một bản sao của $E$, thu nhỏ theo tỉ lệ $10^{-k}$. Do đó $\operatorname{leb}(E \cap I) = 10^{-k}\operatorname{leb}(E)$. Giả sử $\operatorname{leb}(E) > 0$, và cho $x$ là một điểm mật độ của $E$. Với các khoảng $I$ có $x \in I$, phần của $[x - 10^{-k}, x + 10^{-k}]$ nằm ngoài $E$ có độ đo $\varepsilon_k10^{-k}$ với $\varepsilon_k \to 0$. Vậy $\operatorname{leb}(E) \geq 1 - \varepsilon_k$, và $\operatorname{leb}(E) = 1$.

Tập các $\xi$ không có chữ số $7$ nào sau vị trí $k$ có độ đo $\lim_j(\frac9{10})^j = 0$. Phần bù của $E$ là hợp của các tập này với $k \geq 0$. Vậy $\operatorname{leb}(E) = 1$.
:::

::: solution exr:dmet-constant
Ta có $D_Q \leq KS_Q^2 + S_Q$, trong đó số hạng thứ hai đến từ $q = r$. Vậy $\frac{S_Q^2}{D_Q} \geq \frac{S_Q}{KS_Q + 1} \to \frac1K$, và @lem:dmet-quasi-independence cho khẳng định. Để có dấu bằng, cho mọi $A_q$ là khoảng $[0, \frac1K)$. Khi đó $\operatorname{leb}(A_q \cap A_r) = \frac1K = K \cdot \frac1{K^2}$, và $E = [0, \frac1K)$.
:::

::: solution exr:dmet-parts
Vì $\frac{\varphi(n)}n \geq \frac{\varphi(n)}q$ với $n \leq q$, ta có $F(q) \geq \frac{\Phi(q)}q$. Thương $\frac{\Phi(q)}{q^2}$ dương và tiến đến $\frac3{\pi^2}$ (T1, @prop:arf-phi-sum), nên nó ít nhất là một $c > 0$ nào đó với mọi $q \geq 1$. Khi đó $F(q) \geq cq$. Vì $\psi(q) - \psi(q + 1) \geq 0$, ta có
$$ \begin{aligned} \sum_{q\leq Q}\psi(q)\frac{\varphi(q)}q &= \psi(Q)F(Q) + \sum_{q<Q}\bigl(\psi(q) - \psi(q+1)\bigr)F(q) \\ &\geq c\Bigl(\psi(Q)Q + \sum_{q<Q}\bigl(\psi(q) - \psi(q+1)\bigr)q\Bigr) = c\sum_{q\leq Q}\psi(q) . \end{aligned} $$
Vậy @eq:dmet-average đúng với mọi $Q$. Nếu $\sum\psi(q) = \infty$, thì định lý cho độ đo $1$.
:::

::: solution exr:dmet-upper
Trên đường tròn, $A_q$ gồm không quá $q$ khoảng có độ dài $\frac{2\psi(q)}q$. Điểm $0$ có thể cắt một trong số đó thành hai. Vậy với mỗi $Q$, tập $W(\psi)$ được phủ bởi không quá $2q$ khoảng có độ dài không quá số này, với mọi $q \geq Q$. Tổng các lũy thừa bậc $s$ của các đường kính không quá $2^{1+s}\sum_{q\geq Q}q(\frac{\psi(q)}q)^s$, và nó tiến đến $0$ khi $Q \to \infty$. Các số hạng của một tổng hội tụ tiến đến $0$, nên các độ dài cũng tiến đến $0$. Do đó $\mathcal{H}^s(W(\psi)) = 0$ và $\dim_HW(\psi) \leq s$.

Với $\psi(q) = q^{1-\tau}$, tổng là $\sum q^{1-\tau s}$, và nó hội tụ khi $s > \frac2\tau$.
:::

::: solution exr:dmet-exponent-three
Vì $X \subseteq W(3)$, số chiều không quá $\frac23$. Cho $E$ và $\mu$ ứng với $\tau = 3$, nên $h(d) = d^{2/3}\log\frac1d$. Cho $n \geq 1$ và đặt $d_q = 2q^{-3-1/n}$. Tập $W(3 + \frac1n)$ được phủ bởi không quá $2q$ khoảng đóng có độ dài $d_q$ với mỗi $q \geq Q$. Theo @prop:dmet-mass, ta có
$$ \mu\bigl(W(3 + \tfrac1n)\bigr) \leq \sum_{q\geq Q}2q \cdot 32\,h(d_q) \leq 128\sum_{q\geq Q}q^{-1-\frac2{3n}}\log\bigl(q^{3+1/n}\bigr) $$
với $Q$ đủ lớn. Chuỗi hội tụ, nên tổng tiến đến $0$ khi $Q \to \infty$. Do đó $\mu(W(3 + \frac1n)) = 0$ với mọi $n$, và $\mu(X) \geq \mu(E \setminus \bigcup_nW(3 + \frac1n)) = 1$. Với mỗi $s < \frac23$, cận $\mu(U) \leq 32\,h(d) \leq 32bd^s$ trong bài đúng, và nguyên lý phân bố khối lượng cho $\dim_HX \geq s$.
:::

::: solution exr:dmet-liouville
Cho $\xi \in [0, 1)$ là một số Liouville và $\tau \geq 2$. Với mỗi $n \geq \tau$, có một phân số $\frac pq$ với $q \geq 2$ và $0 < \lvert\xi - \frac pq\rvert < q^{-n} \leq q^{-\tau}$. Dạng tối giản của nó có mẫu số $q' \leq q$, nên sai số cũng nhỏ hơn $q'^{-\tau}$. Các sai số dương và nhỏ hơn $2^{-n}$, nên có vô hạn phân số khác nhau xuất hiện. Vậy $\xi \in W(\tau)$. Do đó số chiều của tập các số Liouville trong $[0, 1)$ không quá $\frac2\tau$ với mọi $\tau \geq 2$, và nó là $0$. Tập mọi số Liouville là hợp của các tập tịnh tiến theo các số nguyên. Theo tính ổn định đếm được (N6, @prop:haus-countable-stability), số chiều của nó là $0$.
:::

::: solution exr:dmet-bad-null
Theo định lý Dirichlet, mỗi số vô tỉ $\xi$ thỏa mãn $\lvert\xi - \frac aq\rvert < \frac1{q^2}$ với vô hạn phân số, và ta có thể rút gọn chúng. Liệt kê các khoảng có bán kính $\frac1{q^2}$ quanh các phân số tối giản $\frac aq$ với $0 \leq a \leq q$ thành $I_1, I_2, \dots$, theo độ lớn của $q$. Độ dài của chúng tiến đến $0$. Hầu mọi $\xi \in [0, 1)$ nằm trong vô hạn $I_k$. Cho $n \geq 1$, và gọi $U_k$ là khoảng có cùng tâm với $I_k$ và có độ dài bằng $\frac1n$ độ dài của $I_k$. Theo @lem:dmet-cassels, hầu mọi $\xi$ nằm trong vô hạn $U_k$. Vậy với hầu mọi $\xi$, điều này đúng với mọi $n$ cùng một lúc. Một $\xi$ như vậy không thuộc $\mathrm{Bad}$: với mỗi $c > 0$, hãy lấy $n > \frac1c$. Tập $\mathrm{Bad}$ là hợp của các tập tịnh tiến của $\mathrm{Bad} \cap [0, 1)$ theo các số nguyên.
:::

::: solution exr:dmet-dense
Cho $S$ là một tập thắng và $I$ là một khoảng mở. Bob bắt đầu với $B_0 \subseteq I$, và Alice chơi theo một chiến lược thắng. Kết quả nằm trong $S \cap I$.

Cho $\alpha \leq \frac12$, và cho $z$ là một điểm. Trong mỗi lượt, Alice đi ra xa $z$ như trong chứng minh của @thm:dmet-bad-winning. Sau $t$ lượt, mỗi điểm của khoảng cách $z$ một khoảng dương. Vậy $\mathbb{R} \setminus \{z\}$ là $\alpha$-thắng. Với một tập đếm được, hãy lấy giao của các tập này theo các điểm $z$ của nó và dùng @prop:dmet-winning-intersection.
:::

::: solution exr:dmet-sum-of-two
Nếu $\eta \in \mathrm{Bad}$, thì $-\eta \in \mathrm{Bad}$ với cùng $c$. Vậy $x_i - \xi \in \mathrm{Bad}$ có nghĩa là $\xi - x_i \in \mathrm{Bad}$, hay $\xi \in \mathrm{Bad} + x_i$. Theo @thm:dmet-bad-winning và @prop:dmet-winning-intersection, tập
$$ \mathrm{Bad} \cap \bigcap_{i\geq1}(\mathrm{Bad} + x_i) $$
là $\frac12$-thắng. Vậy nó khác rỗng, và mọi $\xi$ trong nó có tính chất cần tìm. Nếu mọi $x_i$ là số $x$, thì $x = \xi + (x - \xi)$ là một tổng của hai số xấp xỉ kém.
:::

::: solution exr:dmet-littlewood-half
*Khẳng định thứ nhất.* Cho $\beta \notin \mathrm{Bad}$. Nếu $\beta$ hữu tỉ, thì tích là $0$ với mọi bội của mẫu số. Nếu không, mọi số $q\lVert q\beta\rVert$ đều dương, nhưng cận dưới đúng của chúng là $0$. Vậy có một dãy các $q$ tiến đến vô cùng với $q\lVert q\beta\rVert \to 0$. Vì $\lVert q\sqrt2\rVert \leq \frac12$, các tích tiến đến $0$ dọc theo dãy này. Lập luận đúng với mọi $\alpha$ thay cho $\sqrt2$.

*Hầu mọi cặp.* Vậy mọi cặp với $\beta \notin \mathrm{Bad}$ thỏa mãn @eq:dmet-littlewood. Tập $\mathbb{R} \times \mathrm{Bad}$ có độ đo $0$, theo @exr:dmet-bad-null và định lý Tonelli.

*Thừa số $\log q$.* Đặt $\psi(q) = \frac1{q\log q\log\log q}$ với $q \geq 16$, và cho $\psi$ là hằng số với $q \leq 16$. Hàm này không tăng. Tổng của nó phân kỳ, vì tích phân $\log\log\log x$ không bị chặn. Theo @cor:dmet-khinchin, hầu mọi $\beta$ có vô hạn $q$ với $\lVert q\beta\rVert < \psi(q)$. Với các $q$ này, ta có $q(\log q)\lVert q\sqrt2\rVert\lVert q\beta\rVert < \frac1{2\log\log q}$, và số này tiến đến $0$.
:::

::: solution exr:dmet-exact-order
Cận trên là $\dim_HW(3) = \frac23$. Với cận dưới, lấy $E$, $\mu$ và $h(d) = d^{2/3}\log\frac1d$ ứng với $\tau = 3$. Gọi $V$ là tập các $\xi \in [0, 1)$ có $\lvert\xi - \frac aq\rvert < q^{-3}(\log q)^{-4}$ với vô hạn phân số tối giản. Với mỗi $Q$ đủ lớn, nó được phủ bởi không quá $2q$ khoảng đóng có độ dài $d_q = 2q^{-3}(\log q)^{-4}$ với mọi $q \geq Q$. Vì $\log\frac1{d_q} \leq 3\log q + 4\log\log q \leq 7\log q$, @prop:dmet-mass cho
$$ \mu(V) \leq \sum_{q\geq Q}2q \cdot 32 \cdot 2^{2/3}q^{-2}(\log q)^{-8/3} \cdot 7\log q = 448 \cdot 2^{2/3}\sum_{q\geq Q}\frac1{q(\log q)^{5/3}} . $$
Chuỗi hội tụ vì $\frac53 > 1$, nên $\mu(V) = 0$. Tập $X$ chứa $E \setminus V$, và $\mu(E \setminus V) = 1$. Với mỗi $s < \frac23$, ta có $\mu(U) \leq 32bd^s$ với các tập đóng $U$ có đường kính nhỏ $d$. Vậy $\dim_HX \geq s$ theo nguyên lý phân bố khối lượng, và $\dim_HX = \frac23$.

Lôgarit trong $h$ tốn một lũy thừa của $\log q$. Mọi số mũ lớn hơn $3$ thay cho $4$ đều dùng được theo cùng cách này. Bugeaud chứng minh các kết quả chính xác hơn nhiều bằng những tập Cantor khác [@bugeaud2003].
:::

::: solution exr:dmet-lean
Tập trong bài tập là giới hạn trên của các hợp `A q` gồm $q + 1$ khoảng có độ dài $\frac{2\psi(q)}q$. Với $q \geq 1$, hợp `A q` có độ đo không quá $4\psi(q)$.

```lean
import Mathlib.MeasureTheory.OuterMeasure.BorelCantelli
import Mathlib.MeasureTheory.Measure.Lebesgue.Basic

open MeasureTheory Filter

example (ψ : ℕ → ℝ) (h0 : ∀ q, 0 ≤ ψ q) (h : Summable ψ) :
    volume {x : ℝ | ∃ᶠ q : ℕ in atTop, ∃ a ≤ q, |x - a / q| < ψ q / q} = 0 := by
  let A : ℕ → Set ℝ := fun q =>
    ⋃ a ∈ Finset.range (q + 1), Metric.ball ((a : ℝ) / q) (ψ q / q)
  have hA : ∀ q, volume (A q) ≤ ENNReal.ofReal (4 * ψ q) := by
    intro q
    calc volume (A q)
        ≤ ∑ a ∈ Finset.range (q + 1),
            volume (Metric.ball ((a : ℝ) / q) (ψ q / q)) :=
          measure_biUnion_finset_le _ _
      _ = ENNReal.ofReal (((q + 1 : ℕ) : ℝ) * (2 * (ψ q / q))) := by
          rw [ENNReal.ofReal_mul (Nat.cast_nonneg _), ENNReal.ofReal_natCast]
          simp [Real.volume_ball]
      _ ≤ ENNReal.ofReal (4 * ψ q) := by
          apply ENNReal.ofReal_le_ofReal
          rcases Nat.eq_zero_or_pos q with rfl | hq
          · simpa using h0 0
          · have h1 : (1 : ℝ) ≤ q := by exact_mod_cast hq
            have h2 : ψ q / q * q = ψ q := div_mul_cancel₀ _ (by positivity)
            have h3 : 0 ≤ ψ q / q := div_nonneg (h0 q) (by positivity)
            push_cast
            nlinarith [mul_le_mul_of_nonneg_left h1 h3]
  have hs : ∑' q, volume (A q) ≠ ⊤ := by
    refine ne_top_of_le_ne_top ?_ (tsum_le_tsum hA)
    rw [← ENNReal.ofReal_tsum_of_nonneg
      (fun q => mul_nonneg (by norm_num) (h0 q)) (h.mul_left 4)]
    exact ENNReal.ofReal_ne_top
  have hE : {x : ℝ | ∃ᶠ q : ℕ in atTop, ∃ a ≤ q, |x - a / q| < ψ q / q}
      = limsup A atTop := by
    ext x
    simp [mem_limsup_iff_frequently_mem, A, Real.dist_eq]
  rw [hE]
  exact measure_limsup_atTop_eq_zero hs
```
:::
