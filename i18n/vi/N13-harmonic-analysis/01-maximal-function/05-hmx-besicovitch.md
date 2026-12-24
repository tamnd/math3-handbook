---
title: "Độ đo bất kỳ"
source: content/N13-harmonic-analysis/01-maximal-function/05-hmx-besicovitch.md
source_hash: "a565f1a0"
translator: agent
reviewed_by: ""
---

Cho $\mu$ là một độ đo Radon trên $\mathbb{R}^n$, và cho $f \in L^1_{\mathrm{loc}}(\mu)$. Hàm cực đại có tâm đối với $\mu$ là
$$ M_\mu f(x) = \sup_{r} \frac{1}{\mu(B_r(x))} \int_{B_r(x)} |f| \, d\mu , $$ {#eq:hmx-measure-maximal}
ở đó $r$ chạy qua các bán kính với $\mu(B_r(x)) > 0$ (và giá trị là $0$ nếu không có hình cầu nào như vậy). Bổ đề Vitali thay một hình cầu $B$ bằng $3B$, và $\mu(3B)$ có thể lớn hơn $\mu(B)$ rất nhiều. Ta cần một phủ bằng chính các hình cầu đó. Định lý Besicovitch cho một phủ như vậy, nếu mỗi điểm cần phủ là tâm của hình cầu riêng của nó.

## Trước hết là một ví dụ

Điều kiện về các tâm là cần thiết. Cho $\mu$ là độ đo trên mặt phẳng với khối lượng $1$ tại $0$ và tại mỗi điểm trong $N$ điểm cách đều $x_1, \dots, x_N$ của đường tròn đơn vị. Cho $f = 1_{\{0\}}$, nên $\lVert f \rVert_{L^1(\mu)} = 1$.

*Các hình tròn không tâm.* Hình tròn đóng có đường kính nối $0$ với $x_j$ không chứa khối lượng nào khác. Một hình tròn mở lớn hơn một chút với cùng tâm chứa $0$ và $x_j$ và vẫn không chứa khối lượng nào khác. Trung bình của $f$ trên nó là $\frac12$. Vậy hàm cực đại không tâm ít nhất là $\frac12$ tại cả $N + 1$ điểm, và một cận yếu với hằng số $C$ cho $N + 1 \le \frac{C}{\alpha}$ với mỗi $\alpha < \frac12$. Do đó $C \ge \frac{N + 1}{2}$, và không hằng số nào dùng được cho mọi $N$.

*Các hình tròn có tâm.* Một hình tròn có tâm $x_j$ và chứa $0$ có bán kính lớn hơn $1$. Vậy nó chứa mỗi $x_i$ lệch khỏi $x_j$ một góc không quá $60°$, và đó là $1 + 2q$ điểm với $q = \lfloor N/6 \rfloor$. Cùng với khối lượng tại $0$ ta được $M_\mu f(x_j) = \frac{1}{2 + 2q}$. Vì $N + 1 \le 6q + 6$, ta có $\alpha \, \mu\{M_\mu f > \alpha\} \le \frac{N + 1}{2 + 2q} \le 3$ với $\alpha < M_\mu f(x_j)$. Với $\alpha$ lớn hơn, nhiều nhất chỉ có điểm $0$ thuộc tập này, và tích nhỏ hơn $1$. Cận này không phụ thuộc vào $N$.

## Định lý phủ

::: theorem thm:hmx-besicovitch (Định lý phủ Besicovitch)
Đặt $N_n = 50^n$. Cho $A \subseteq \mathbb{R}^n$ bị chặn, và với mỗi $x \in A$ cho $\bar{B}(x)$ là một hình cầu đóng có tâm $x$ và bán kính $r(x) > 0$. Khi đó có $N_n$ họ con đếm được $\mathcal{G}_1, \dots, \mathcal{G}_{N_n}$ của các hình cầu này sao cho các hình cầu của mỗi $\mathcal{G}_i$ rời nhau, và các hình cầu của mọi $\mathcal{G}_i$ cùng nhau phủ $A$.
:::

::: lean thm:hmx-besicovitch
:::

Đây là **định lý phủ Besicovitch**. Ta chọn lần lượt từng hình cầu, mỗi lần chọn một hình gần như lớn nhất mà tâm chưa được phủ. Các hình cầu được chọn phủ $A$. Mỗi hình trong số đó gặp ít hơn $N_n$ hình cầu được chọn trước nó, nên ta có thể tô các hình cầu bằng $N_n$ màu sao cho các hình cùng màu rời nhau. Để đếm, một hình cầu có cỡ gần bằng hình cầu chọn sau được xét bằng thể tích, còn một hình lớn hơn nhiều được xét bằng góc.

::: proof
Ta có thể giả sử $A \ne \emptyset$. Đặt $R = \sup_A r(x)$. Nếu $R = \infty$, thì một hình cầu $\bar B(x)$ nào đó có bán kính lớn hơn đường kính của $A$ và phủ $A$. Vậy cho $R < \infty$.

*Cách chọn.* Đặt $A_1 = A$. Nếu $A_k \ne \emptyset$, chọn $x_k \in A_k$ với $r(x_k) > \frac34 \sup_{A_k} r$. Viết $r_k = r(x_k)$ và $B_k = \bar{B}(x_k)$, và cho $A_{k+1} = A_k \setminus B_k$. Nếu $A_{k+1}$ rỗng, ta dừng. Với $i < k$ điểm $x_k$ nằm trong $A_{i+1} \subseteq A_i$, nên $|x_i - x_k| > r_i$ và $r_k < \frac43 r_i$. Các hình cầu có tâm $x_k$ và bán kính $\frac13 r_k$ rời nhau, vì $|x_i - x_k| > r_i = \frac13 r_i + \frac23 r_i > \frac13 r_i + \frac12 r_k$ với $i < k$.

*Các hình cầu phủ $A$.* Điều này là rõ nếu việc chọn dừng lại. Nếu không, các hình cầu rời nhau có bán kính $\frac13 r_k$ nằm trong một tập bị chặn, nên tổng của các $r_k^n$ hữu hạn, và $r_k \to 0$. Nếu một điểm $x \in A$ không nằm trong $B_k$ nào, thì $x \in A_k$ với mỗi $k$, và $r(x) < \frac43 r_k \to 0$. Điều này không thể xảy ra.

*Phép đếm.* Cố định $k$, và cho $I$ là tập các $i < k$ mà $B_i$ gặp $B_k$. Với $i \in I$ ta có $|x_i - x_k| \le r_i + r_k$. Đổi tỉ lệ và tịnh tiến để $x_k = 0$ và $r_k = 1$. Khi đó $\frac34 < r_i < |x_i| \le r_i + 1$ với $i \in I$.

*Các hình cầu với $r_i \le 9$.* Các hình cầu có tâm $x_i$ và bán kính $\frac14 < \frac13 r_i$ rời nhau. Chúng nằm trong hình cầu có tâm $0$ và bán kính $11$, vì $|x_i| + \frac14 \le 10 + \frac14$. So sánh các thể tích, ta thấy có nhiều nhất $44^n$ chỉ số $i$ như vậy.

*Các hình cầu với $r_i > 9$.* Lấy hai hình trong số đó, $i < j$, và đặt $a = |x_i|$, $b = |x_j|$. Cả hai lớn hơn $9$. Cho $\theta$ là góc giữa $x_i$ và $x_j$ tại $0$. Ta có $|x_i - x_j| > r_i \ge a - 1$ và $b \le r_j + 1 < \frac43 r_i + 1 < \frac43 a + 1$. Theo định lý côsin
$$ \cos\theta = \frac{a^2 + b^2 - |x_i - x_j|^2}{2ab} < \frac{a^2 + b^2 - (a - 1)^2}{2ab} = \frac{b^2 + 2a - 1}{2ab} < \frac{b}{2a} + \frac1b . $$
Ở đây $\frac{b}{2a} < \frac23 + \frac{1}{2a}$, nên $\cos\theta < \frac23 + \frac{1}{18} + \frac19 = \frac56$. Khi đó các vectơ đơn vị $u_i = x_i / |x_i|$ thỏa mãn $|u_i - u_j|^2 = 2 - 2\cos\theta > \frac13$, và vì thế $|u_i - u_j| > \frac12$. Các hình cầu có tâm $u_i$ và bán kính $\frac14$ rời nhau và nằm trong hình cầu có tâm $0$ và bán kính $\frac54$. Vậy có nhiều nhất $5^n$ chỉ số $i$ như vậy.

*Các màu.* Tập $I$ có nhiều nhất $44^n + 5^n \le 50^n - 1$ phần tử. Đi qua $k = 1, 2, \dots$, và cho $B_k$ một màu từ $1$ đến $N_n$ mà không $B_i$ nào với $i \in I$ có. Có một màu như vậy, vì $I$ có ít hơn $N_n$ phần tử. Khi đó hai hình cầu cùng màu không bao giờ gặp nhau. Cho $\mathcal{G}_i$ là họ các hình cầu có màu $i$.
:::

Số $50^n$ còn xa số tốt nhất, nhưng nó chỉ phụ thuộc vào $n$. Với các hình tròn đóng mà không hình nào chứa tâm của hình khác, một điểm $p$ nằm trong nhiều nhất năm hình. Thật vậy, khoảng cách giữa hai tâm lớn hơn cả hai bán kính, và vì thế lớn hơn các khoảng cách từ hai tâm đến $p$. Do đó góc tại $p$ giữa hai tâm là góc lớn nhất trong tam giác của nó, và nó lớn hơn $60°$. @fig:hmx-besicovitch cho thấy năm hình.

::: figure fig:hmx-besicovitch {fig=n13-hmx-besicovitch width=0.95}
Trái: năm hình tròn có bán kính từ $1$ đến $1.3$ quanh một điểm chung $p$. Không hình nào chứa tâm của hình khác, và góc nhỏ nhất tại $p$ giữa hai tâm là $70°$. Phải: các hình tròn cho một tập $40$ điểm, được chọn như trong chứng minh. Cả $13$ hình tròn này phủ tập đó, không điểm nào của mặt phẳng nằm trong hơn $3$ hình, và $3$ màu là đủ.
:::

## Cận yếu

::: theorem thm:hmx-radon (Định lý cực đại cho một độ đo Radon) {lean="none: Mathlib không có hàm cực đại cho một độ đo Radon"}
Cho $\mu$ là một độ đo Radon trên $\mathbb{R}^n$, và cho $N_n$ là số trong @thm:hmx-besicovitch.

1. Hàm $M_\mu f$ là một hàm Borel với mỗi $f \in L^1_{\mathrm{loc}}(\mu)$.
2. Với $f \in L^1(\mu)$ và $\alpha > 0$, $\mu\{M_\mu f > \alpha\} \le \frac{N_n}{\alpha} \lVert f \rVert_{L^1(\mu)}$.
3. Với $1 < p < \infty$ và $f \in L^p(\mu)$, $\lVert M_\mu f \rVert_{L^p(\mu)} \le 2 (N_n p')^{1/p} \lVert f \rVert_{L^p(\mu)}$, và $M_\mu f \le \lVert f \rVert_{L^\infty(\mu)}$ với $p = \infty$.
:::

::: proof
*Phần 1.* Cho $\nu$ là độ đo $\mu$ hoặc độ đo có mật độ $|f|$ đối với $\mu$. Nếu $x_i \to x$, thì mỗi điểm của hình cầu mở $B_r(x)$ nằm trong $B_r(x_i)$ với mọi $i$ đủ lớn. Vậy bổ đề Fatou cho $\nu(B_r(x)) \le \liminf_i \nu(B_r(x_i))$. Do đó $x \mapsto \nu(B_r(x))$ nửa liên tục dưới, và nó là một hàm Borel. Khi đó thương trong @eq:hmx-measure-maximal là một hàm Borel trên tập Borel $\{x : \mu(B_r(x)) > 0\}$. Với $x$ cố định, cả $\mu(B_r(x))$ và tích phân đều liên tục trái theo $r$, nên các bán kính hữu tỉ cho cùng một cận trên đúng. Cận trên đúng của một số đếm được các hàm Borel là một hàm Borel.

*Phần 2.* Cho $\rho > 0$ và $A = \{M_\mu f > \alpha\} \cap B_\rho(0)$. Với $x \in A$ có $r$ với $\int_{B_r(x)} |f| \, d\mu > \alpha \, \mu(B_r(x)) > 0$. Khi $s$ tăng tới $r$, các hình cầu đóng bán kính $s$ tăng tới hình cầu mở $B_r(x)$, và các tích phân và các độ đo hội tụ. Vậy có một hình cầu đóng $\bar{B}(x)$ có tâm $x$ với $\alpha \, \mu(\bar{B}(x)) < \int_{\bar{B}(x)} |f| \, d\mu$.

Áp dụng @thm:hmx-besicovitch cho $A$ và các hình cầu này. Các hình cầu của một họ $\mathcal{G}_i$ rời nhau, nên tổng các tích phân trên chúng không quá $\lVert f \rVert_1$, và
$$ \mu(A) \le \sum_{i=1}^{N_n} \sum_{\bar{B} \in \mathcal{G}_i} \mu(\bar{B}) \le \frac1\alpha \sum_{i=1}^{N_n} \sum_{\bar{B} \in \mathcal{G}_i} \int_{\bar{B}} |f| \, d\mu \le \frac{N_n}{\alpha} \lVert f \rVert_1 . $$
Bây giờ cho $\rho \to \infty$.

*Phần 3.* Trường hợp $p = \infty$ là rõ, nên cho $p < \infty$. Như trong N6, ta cắt $f$ ở độ cao $\frac\alpha2$. Cho $f_1 = f$ ở chỗ $|f| > \frac\alpha2$, và $f_1 = 0$ ở chỗ khác. Khi đó $f_1 \in L^1(\mu)$, vì $|f_1| \le (\frac2\alpha)^{p-1} |f|^p$. Mỗi trung bình của $|f|$ không quá $\frac\alpha2$ cộng với trung bình của $|f_1|$, nên
$$ \mu\{M_\mu f > \alpha\} \le \mu\Big\{ M_\mu f_1 > \frac\alpha2 \Big\} \le \frac{2N_n}{\alpha} \int_{\{|f| > \alpha/2\}} |f| \, d\mu . $$ {#eq:hmx-cut-bound}
Thay điều này vào @eq:hmx-layer-cake và dùng định lý Tonelli:
$$ \int (M_\mu f)^p \, d\mu \le 2N_n p \int |f| \int_0^{2|f|} \alpha^{p-2} \, d\alpha \, d\mu = 2^p N_n p' \int |f|^p \, d\mu . $$
Lấy căn bậc $p$, ta được khẳng định.
:::

## Đạo hàm của các độ đo

::: corollary cor:hmx-differentiation (Phép lấy đạo hàm các độ đo Radon)
Cho $\mu$ là một độ đo Radon trên $\mathbb{R}^n$.

1. Nếu $f \in L^1_{\mathrm{loc}}(\mu)$, thì với $\mu$-hầu khắp $x$
$$ \lim_{r \to 0} \frac{1}{\mu(B_r(x))} \int_{B_r(x)} |f - f(x)| \, d\mu = 0 . $$ {#eq:hmx-measure-lebesgue}
2. Cho $\nu$ là một độ đo Radon với phân tích Lebesgue $\nu = f\mu + \nu_s$, $\nu_s \perp \mu$ (@thm:radn-lebesgue-decomposition), ở đó $f$ là mật độ của phần liên tục tuyệt đối (@thm:radn-radon-nikodym). Khi đó với $\mu$-hầu khắp $x$
$$ \lim_{r \to 0} \frac{\nu(B_r(x))}{\mu(B_r(x))} = f(x) . $$ {#eq:hmx-measure-derivative}
:::

::: proof
Các điểm $x$ mà $\mu(B_r(x)) = 0$ với một $r > 0$ nào đó nằm trong một hình cầu có tâm hữu tỉ, bán kính hữu tỉ và độ đo $0$. Có đếm được các hình cầu như vậy. Vậy với hầu khắp $x$ mọi thương đều được định nghĩa.

*Phần 1.* Khẳng định với $x \in B_\rho(0)$ chỉ phụ thuộc vào $f$ trong $B_{\rho+1}(0)$, nên ta có thể giả sử $f \in L^1(\mu)$. Cho $\Lambda f(x)$ là giới hạn trên của các trung bình trong @eq:hmx-measure-lebesgue khi $r \to 0$. Với $g \in C_c(\mathbb{R}^n)$ ta có $\Lambda g = 0$ theo tính liên tục. Do đó $\Lambda f \le \Lambda(f - g) \le M_\mu(f - g) + |f - g|$. Tập $\{\Lambda f > 2\alpha\}$ nằm trong hợp của các tập $\{M_\mu(f - g) > \alpha\}$ và $\{|f - g| > \alpha\}$. Theo @thm:hmx-radon và bất đẳng thức Markov, hợp này có độ đo không quá $\frac{N_n + 1}{\alpha} \lVert f - g \rVert_1$. Các $g$ như vậy trù mật trong $L^1(\mu)$ (@thm:rmk-cc-dense), nên $\{\Lambda f > 2\alpha\}$ nằm trong một tập có độ đo $0$ với mỗi $\alpha$. Lấy $\alpha = 1, \frac12, \frac13, \dots$.

*Phần 2.* Hàm $f$ thuộc $L^1_{\mathrm{loc}}(\mu)$, vì $\nu$ hữu hạn trên các tập bị chặn. Theo phần 1, chỉ cần chứng minh $\nu_s(B_r(x)) / \mu(B_r(x)) \to 0$ với $\mu$-hầu khắp $x$. Cho $Z$ là một tập Borel với $\mu(Z) = 0$ và $\nu_s(\mathbb{R}^n \setminus Z) = 0$. Cố định $\alpha, \rho > 0$, và cho $D$ là tập các $x \in B_\rho(0) \setminus Z$ mà mọi hình cầu quanh $x$ có độ đo dương và giới hạn trên của thương lớn hơn $\alpha$.

Cho $\varepsilon > 0$. Độ đo $\nu_s$ hữu hạn trên các tập compact, nên nó là một độ đo Radon (@thm:rmk-regular). Vì $\nu_s(B_\rho(0) \setminus Z) = 0$, có một tập mở $U \supseteq B_\rho(0) \setminus Z$ với $\nu_s(U) < \varepsilon$. Với mỗi $x \in D$ có một hình cầu $B_r(x) \subseteq U$ với $\nu_s(B_r(x)) > \alpha \, \mu(B_r(x))$. Như trong chứng minh của @thm:hmx-radon, khi đó có một hình cầu đóng trong $U$ có tâm $x$ và cùng tính chất. @thm:hmx-besicovitch phủ $D$ bằng $N_n$ họ hình cầu rời nhau loại này. Vậy $D$ nằm trong một tập Borel có $\mu$-độ đo không quá $\frac{N_n}{\alpha} \nu_s(U) < \frac{N_n \varepsilon}{\alpha}$. Điều này đúng với mỗi $\varepsilon$, nên $D$ là một tập con của một tập có độ đo không. Cuối cùng lấy đếm được các $\alpha \to 0$ và $\rho \to \infty$.
:::

::: lean cor:hmx-differentiation
:::

::: check chk:hmx-besicovitch
1. Trong ví dụ lấy $N = 6$. Tìm các khối lượng nằm trong một hình tròn có tâm $x_1$ và bán kính lớn hơn $1$ một chút.
2. Vì sao chứng minh của @thm:hmx-besicovitch chọn một hình cầu với $r(x_k) > \frac34 \sup_{A_k} r$ mà không chọn một hình lớn nhất?
3. Cho $\mu = \delta_0$ là khối lượng đơn vị tại $0$, và cho $\nu$ là độ đo Lebesgue trên $\mathbb{R}$. @eq:hmx-measure-derivative nói gì?
:::
