---
title: "Phương pháp delta"
source: content/P7-mathematical-statistics/06-delta-method/02-dlth-delta.md
source_hash: "2264916b"
translator: agent
reviewed_by: ""
---

Một ước lượng được đưa qua một hàm trơn. Phân phối giới hạn của kết quả là gì?

## Nhỏ theo xác suất và bị chặn theo xác suất

::: definition def:dlth-stochastic-symbols (Các ký hiệu $o_P$ và $O_P$)
Cho $X_1, X_2, \ldots$ là các vectơ ngẫu nhiên và $R_1, R_2, \ldots$ là các biến ngẫu nhiên với $R_n \ge 0$.

1. Ký hiệu $X_n = o_P(1)$ có nghĩa là $X_n \to 0$ theo xác suất.
2. Ký hiệu $X_n = O_P(1)$ có nghĩa là với mỗi $\varepsilon > 0$ tồn tại một số $M$ sao cho $P(\lvert X_n \rvert > M) \le \varepsilon$ với mọi $n$.
3. Ký hiệu $X_n = o_P(R_n)$ có nghĩa là $X_n = R_n Y_n$ với $Y_n = o_P(1)$, và $X_n = O_P(R_n)$ có nghĩa là $X_n = R_n Y_n$ với $Y_n = O_P(1)$.
:::

Một công thức chứa các ký hiệu này được đọc từ trái sang phải: $o_P(1) = O_P(1)$ đúng, còn chiều ngược lại thì không.

::: lemma lem:dlth-rules (Các quy tắc cho hai ký hiệu) {lean="none: Mathlib không có các quy tắc tính này"}
1. Ta có $o_P(1) + o_P(1) = o_P(1)$, $O_P(1) + O_P(1) = O_P(1)$, $O_P(1) \cdot O_P(1) = O_P(1)$ và $O_P(1) \cdot o_P(1) = o_P(1)$.
2. Nếu $X_n \Rightarrow X$, thì $X_n = O_P(1)$.
3. Cho $X_n \Rightarrow X$ trong $\mathbb{R}^k$, cho các ma trận ngẫu nhiên $A_n$ cỡ $m \times k$ hội tụ theo xác suất đến một ma trận hằng $A$, và cho $b_n = o_P(1)$ trong $\mathbb{R}^m$. Khi đó $A_n X_n + b_n \Rightarrow A X$.
4. Cho $R \colon D \to \mathbb{R}^m$ đo được với $0 \in D \subseteq \mathbb{R}^k$, $R(0) = 0$, và $R(h)/\lvert h \rvert^p \to 0$ khi $h \to 0$ trong $D \setminus \{0\}$, trong đó $p > 0$. Nếu $X_n \in D$ và $X_n = o_P(1)$, thì $R(X_n) = o_P(\lvert X_n \rvert^p)$.
:::

::: proof
1. Nếu một tổng có chuẩn lớn hơn $M$, thì một số hạng có chuẩn lớn hơn $\frac M2$. Nếu một tích lớn hơn $M \varepsilon$, thì thừa số thứ nhất lớn hơn $M$ hoặc thừa số thứ hai lớn hơn $\varepsilon$. Ta chọn $M$ trước.
2. Chọn $M$ sao cho $P(\lvert X \rvert > M) < \varepsilon$ và $P(\lvert X \rvert = M) = 0$. Khi đó $P(\lvert X_n \rvert > M) < \varepsilon$ với mọi $n$ đủ lớn. Đối với các $n$ còn lại, ta tăng $M$.
3. Hiệu $e_n = A_n X_n + b_n - A X_n$ là $o_P(1)$ theo quy tắc 1 và 2. Với mỗi $t \in \mathbb{R}^m$, @thm:wconv-mapping và @thm:wconv-slutsky cho $t^{\mathsf T} (A X_n + e_n) \Rightarrow t^{\mathsf T} A X$. Phần còn lại là @thm:chf-cramer-wold.
4. Đặt $g(h) = R(h)/\lvert h \rvert^p$ và $g(0) = 0$. Với $\varepsilon > 0$, tồn tại $\delta > 0$ sao cho $\lvert g(h) \rvert \le \varepsilon$ khi $h \in D$, $\lvert h \rvert \le \delta$. Vậy $P(\lvert g(X_n) \rvert > \varepsilon) \le P(\lvert X_n \rvert > \delta) \to 0$.
:::

## Định lý

::: theorem thm:dlth-delta (Phương pháp delta nhiều biến) {lean="none: không có trong Mathlib"}
Cho $\theta \in D \subseteq \mathbb{R}^k$, và cho $\varphi \colon D \to \mathbb{R}^m$ đo được. Giả sử có một ma trận $\dot\varphi_\theta$ cỡ $m \times k$ sao cho
$$ \varphi(\theta + h) = \varphi(\theta) + \dot\varphi_\theta h + o(\lvert h \rvert) \qquad (h \to 0 , \; \theta + h \in D) . $$ {#eq:dlth-derivative}
Cho $T_n$ là các vectơ ngẫu nhiên trong $D$, cho $r_n \to \infty$, và cho $r_n (T_n - \theta) \Rightarrow T$. Khi đó
$$ r_n \big( \varphi(T_n) - \varphi(\theta) \big) = \dot\varphi_\theta \, r_n (T_n - \theta) + o_P(1) \Rightarrow \dot\varphi_\theta T . $$ {#eq:dlth-delta}
:::

::: proof
Theo quy tắc 2, $r_n (T_n - \theta) = O_P(1)$, nên $T_n - \theta = o_P(1)$. Đặt $R(h) = \varphi(\theta + h) - \varphi(\theta) - \dot\varphi_\theta h$. Theo @eq:dlth-derivative và quy tắc 4 với $p = 1$, ta được $r_n R(T_n - \theta) = o_P(1) \cdot \lvert r_n (T_n - \theta) \rvert = o_P(1)$. Đây là đẳng thức trong @eq:dlth-delta, và quy tắc 3 cho giới hạn.
:::

Đây là **phương pháp delta nhiều biến**. Với một biến, tốc độ $\sqrt n$ và một giới hạn chuẩn, nó trở thành @prop:sdist-delta-method. Ta chỉ cần đạo hàm tại một điểm $\theta$ (@fig:dlth-delta). Tại một điểm trong của $D$, đạo hàm này là ma trận thông thường của các đạo hàm riêng. Nếu $T$ có phân phối $N(0, \Sigma)$, thì phân phối giới hạn là $N(0, \dot\varphi_\theta \Sigma \dot\varphi_\theta^{\mathsf T})$.

::: figure fig:dlth-delta {fig=p7-dlth-delta width=0.85}
Phân phối chuẩn có kỳ vọng $1$ và độ lệch chuẩn $0.2$ (ở dưới) được đưa qua đường cong $\varphi(t) = 1/t$. Kết quả có mật độ nét liền ở bên trái. Nếu thay đường cong bằng tiếp tuyến tại $1$ (đường nét đứt), ta được mật độ chuẩn nét đứt.
:::

## Hàm của các mômen

Trường hợp hay gặp nhất là một hàm của nhiều trung bình.

::: example ex:dlth-correlation (Hệ số tương quan mẫu)
Cho $(X_i, Y_i)$ là các cặp độc lập có cùng một phân phối, với các mômen bậc bốn hữu hạn, các phương sai dương và hệ số tương quan $\rho$. Hệ số tương quan mẫu $r$ không đổi nếu $X$ hoặc $Y$ được cộng với một hằng số hoặc được nhân với một số dương. Vậy ta có thể giả sử các kỳ vọng bằng $0$ và các phương sai bằng $1$. Khi đó $r = \varphi(P_n X, P_n Y, P_n X^2, P_n Y^2, P_n XY)$ với
$$ \varphi(m) = \frac{m_5 - m_1 m_2}{\sqrt{(m_3 - m_1^2)(m_4 - m_2^2)}} . $$
Tại các kỳ vọng thật $(0, 0, 1, 1, \rho)$, đạo hàm là $(0, 0, -\frac\rho2, -\frac\rho2, 1)$. Theo @thm:lind-multivariate và @thm:dlth-delta,
$$ \sqrt n \, (r - \rho) = G_n \big( XY - \tfrac\rho2 (X^2 + Y^2) \big) + o_P(1) \Rightarrow N(0, \tau^2) , $$ {#eq:dlth-correlation}
trong đó $\tau^2 = E \big( XY - \frac\rho2 (X^2 + Y^2) \big)^2$.

*Các cặp chuẩn.* Ở đây $E X^2 Y^2 = 1 + 2 \rho^2$, $E X^3 Y = E X Y^3 = 3 \rho$ và $E X^4 = E Y^4 = 3$. Từ đó $\tau^2 = (1 - \rho^2)^2$.

*Lôgarit của Fisher.* Phương sai phụ thuộc vào $\rho$ chưa biết. Fisher đã dùng hàm $z(r) = \frac12 \ln \frac{1 + r}{1 - r}$ [@fisher1915]. Đạo hàm của hàm này là $1/(1 - r^2)$, nên với các cặp chuẩn, $\sqrt n \, (z(r) - z(\rho)) \Rightarrow N(0, 1)$. Ngay với $n = 20$, phân phối của $z(r)$ đã gần chuẩn, với một độ dịch nhỏ (@fig:dlth-correlation).

*Các con số.* Cho $r = 0.6$ với $50$ cặp chuẩn. Khi đó $z(r) = 0.6931$. Với mẫu nhỏ, sai số chuẩn $1/\sqrt{n - 3}$ tốt hơn $1/\sqrt n$; ta dùng điều này mà không chứng minh. Ta được khoảng $0.6931 \pm 1.96/\sqrt{47}$ cho $z(\rho)$. Hàm ngược của $z$ là hàm tang hyperbolic, nên khoảng cho $\rho$ là $(0.386, 0.753)$.
:::

::: figure fig:dlth-correlation {fig=p7-dlth-correlation width=0.95 panels=2}
Các phân phối chính xác với $20$ cặp chuẩn có $\rho = 0.8$ (nét liền), và các phân phối chuẩn của phương pháp delta (nét đứt). (a) Mật độ của $r$, so với $N(\rho, (1 - \rho^2)^2/20)$. (b) Mật độ của $z(r)$, so với $N(z(\rho), 1/17)$.
:::

::: pitfall pit:dlth-correlation-normal (Khoảng của Fisher cần các cặp chuẩn)
Cho $X$ có phân phối chuẩn tắc, cho $S = \pm 1$ với hai xác suất bằng nhau và độc lập với $X$, và đặt $Y = SX$. Khi đó $\rho = 0$. Nhưng cặp này không chuẩn, và $\tau^2 = E X^4 = 3$. Vậy khoảng của Fisher chứa $\rho$ thật với một xác suất tiến tới $2 \Phi(1.96/\sqrt3) - 1 = 0.742$. Một ước lượng của $\tau^2$ từ các mômen bậc bốn khắc phục được lỗi này.
:::

## Khi đạo hàm bằng 0

Nếu $\dot\varphi_\theta = 0$, thì số hạng tiếp theo của công thức Taylor quyết định giới hạn.

::: theorem thm:dlth-second-order (Phương pháp delta bậc hai) {lean="none: không có trong Mathlib"}
Cho $\theta \in D \subseteq \mathbb{R}^k$, và cho $\varphi \colon D \to \mathbb{R}$ đo được. Giả sử có một ma trận đối xứng $H$ sao cho
$$ \varphi(\theta + h) = \varphi(\theta) + \tfrac12 h^{\mathsf T} H h + o(\lvert h \rvert^2) \qquad (h \to 0 , \; \theta + h \in D) . $$
Cho $T_n$ là các vectơ ngẫu nhiên trong $D$ và $r_n (T_n - \theta) \Rightarrow T$ với $r_n \to \infty$. Khi đó
$$ r_n^2 \big( \varphi(T_n) - \varphi(\theta) \big) \Rightarrow \tfrac12 T^{\mathsf T} H T . $$
:::

::: proof
Đặt $X_n = r_n (T_n - \theta)$. Như trên, $T_n - \theta = o_P(1)$. Theo quy tắc 4 với $p = 2$, vế trái là $\frac12 X_n^{\mathsf T} H X_n + o_P(1) \cdot \lvert X_n \rvert^2 = \frac12 X_n^{\mathsf T} H X_n + o_P(1)$. Ánh xạ $x \mapsto \frac12 x^{\mathsf T} H x$ liên tục, nên @thm:wconv-mapping và quy tắc 3 kết thúc chứng minh.
:::

Đây là **phương pháp delta bậc hai**. Nếu $\theta$ là một điểm trong và $\varphi$ khả vi liên tục hai lần gần điểm này, thì $H$ là ma trận các đạo hàm cấp hai. Đặt $T = \Sigma^{1/2} Z$ với $Z$ chuẩn tắc, và gọi $\lambda_1, \ldots, \lambda_k$ là các trị riêng của $\frac12 \Sigma^{1/2} H \Sigma^{1/2}$. Khi đó giới hạn có phân phối của $\sum_j \lambda_j Z_j^2$.

::: example ex:dlth-half (Phương sai của một đồng xu cân đối)
Gọi $\hat p$ là tỉ lệ thành công trong $n$ phép thử. Hàm $p(1 - p)$ có đạo hàm $1 - 2p$. Vậy với $p \ne \frac12$, phân phối giới hạn của $\sqrt n \, (\hat p(1 - \hat p) - p(1 - p))$ là $N(0, (1 - 2p)^2 p (1 - p))$. Với $p = \frac12$, đạo hàm bằng $0$, và $H = -2$. Vậy $n (\frac14 - \hat p(1 - \hat p)) \Rightarrow \frac14 Z^2$ với $Z$ chuẩn tắc.
:::

## Phương sai của giới hạn

::: pitfall pit:dlth-variance (Phương sai của phân phối giới hạn có thể khác giới hạn của các phương sai)
Cho $\bar X$ là trung bình của $n$ giá trị từ $N(1, 1)$. Theo @thm:dlth-delta, $\sqrt n \, (1/\bar X - 1) \Rightarrow N(0, 1)$. Nhưng mật độ của $\bar X$ dương và liên tục tại $0$, và $\int_0^1 \frac{dx}{x} = \infty$. Vậy $E \lvert 1/\bar X \rvert = \infty$ với mỗi $n$: ước lượng này không có kỳ vọng và không có phương sai. Số $1/n$ là phương sai của một phân phối chuẩn gần với phân phối của $1/\bar X$, và không có ý nghĩa nào khác.
:::

## Các ước lượng gần như là trung bình

::: definition def:dlth-asymptotically-linear (Ước lượng tuyến tính tiệm cận)
Cho $X_1, X_2, \ldots$ độc lập có phân phối $P$, và cho $\theta \in \mathbb{R}^k$. Dãy $T_n$ là một **ước lượng tuyến tính tiệm cận** của $\theta$ nếu có một hàm $f$ với $P f = 0$, $P \lvert f \rvert^2 < \infty$ và $\sqrt n \, (T_n - \theta) = G_n f + o_P(1)$.
:::

Khi đó $\sqrt n \, (T_n - \theta) \Rightarrow N(0, P f f^{\mathsf T})$. Các ước lượng của @thm:mzes-asymptotic-normal có dạng này với $f = V^{-1} \psi_{\theta_0}$, và hệ số tương quan mẫu có dạng này theo @eq:dlth-correlation. Theo @thm:dlth-delta, $\varphi(T_n)$ là tuyến tính tiệm cận với hàm $\dot\varphi_\theta f$. Nếu hai ước lượng có các hàm $f$ và $g$, thì hai sai số có một giới hạn chuẩn đồng thời với hiệp phương sai $P f g^{\mathsf T}$. Chỉ biết hai phân phối giới hạn riêng rẽ thì chưa suy ra được phân phối giới hạn đồng thời.

::: check chk:dlth-delta
1. Cho $\sqrt n \, (T_n - 3) \Rightarrow N(0, 4)$. Tìm phân phối giới hạn của $\sqrt n \, (T_n^2 - 9)$ và của $\sqrt n \, (e^{T_n} - e^3)$.
2. Có phải $X_n = O_P(1)$ không, nếu $P(X_n = n) = \frac1n$ và $X_n = 0$ trong trường hợp còn lại? Tính $E X_n$.
3. Cho $\sqrt n \, T_n \Rightarrow N(0, 1)$. Tìm phân phối giới hạn của $n^{1/4} \lvert T_n \rvert^{1/2}$.
:::
