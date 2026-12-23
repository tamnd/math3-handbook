---
title: "Dao độ giảm dần"
source: content/N11-elliptic-equations/09-de-giorgi-nash-moser/03-edg-oscillation.md
source_hash: "16e18ea5"
translator: agent
reviewed_by: ""
---

## Giá của một bước nhảy

@thm:edg-bounded kiểm soát độ lớn của $u$, chứ không kiểm soát các thay đổi của nó. Một hàm bị chặn có thể nhảy. Điều cấm một bước nhảy là năng lượng: một hàm trong $W^{1,2}$ không thể đi từ mức này sang mức khác mà không có gradient ở giữa, và một gradient trên một tập nhỏ thì tốn nhiều năng lượng (@fig:edg-isoperimetric).

::: lemma lem:edg-isoperimetric (Giá của một bước nhảy)
Cho $u \in W^{1,2}(B_r)$ và $k < l$. Gọi $P = \{ u \le k \}$, $Q = \{ u \ge l \}$ và $M = \{ k < u < l \}$ là ba phần của $B_r$. Khi đó
$$ (l - k) \, |P| \, |Q| \le C \, r^{n+1} \int_M |\nabla u| \, dx \le C \, r^{n+1} \, |M|^{1/2} \Big( \int_M |\nabla u|^2 \, dx \Big)^{1/2} , $$ {#eq:edg-isoperimetric}
trong đó $C$ chỉ phụ thuộc vào $n$.
:::

::: figure fig:edg-isoperimetric {fig=n11-edg-isoperimetric width=0.9}
(a) Ba tập của @lem:edg-isoperimetric trong một đĩa. (b) Một lát cắt của $u$ dọc theo đường nét đứt. Hàm leo từ $k$ lên $l$ trên tập tô màu $M$. Nếu $M$ mỏng, thì độ dốc lớn.
:::

::: proof
Đặt $v = \min \big( (u - k)_+ , \, l - k \big)$. Khi đó $v = 0$ trên $P$, $v = l - k$ trên $Q$, và $\nabla v$ bằng $\nabla u$ trên $M$ và bằng $0$ ở những chỗ khác (@lem:esb-truncation). Gọi $m$ là trung bình của $v$ trên $B_r$. Theo @thm:esm-poincare-wirtinger với $p = 1$, đổi tỉ lệ sang $B_r$,
$$ m \, |P| + (l - k - m) \, |Q| \le \int_{B_r} |v - m| \, dx \le C r \int_M |\nabla u| \, dx . $$
Vế trái ít nhất là $(l - k) \min(|P|, |Q|) \ge (l - k) \, |P| \, |Q| / |B_r|$. Bất đẳng thức thứ hai là bất đẳng thức Cauchy-Schwarz.
:::

Vậy nếu $u$ có một cận năng lượng và cả $P$ lẫn $Q$ đều có kích thước không nhỏ hơn một số dương cho trước, thì $M$ cũng vậy. Đây là ý tưởng thứ hai của De Giorgi, và dưới đây là cách ông dùng nó.

::: lemma lem:edg-oscillation (Một khoảng cách bên dưới giá trị lớn nhất)
Cho $\theta \in (0, 1)$. Có $\eta \in (0, \frac12)$ chỉ phụ thuộc vào $n$, $q$, $a_0$, $a_1$ và $\theta$ với tính chất sau. Cho $w$ thỏa mãn các bất đẳng thức mức @eq:edg-levels trong $B_R$ với một số $N \le \eta$, cho $w \le 1$ trong $B_R$, và
$$ |\{ w \le 0 \} \cap B_{R/2}| \ge \theta \, |B_{R/2}| . $$
Khi đó $w \le 1 - \eta$ trong $B_{R/4}$.
:::

::: proof
*Kế hoạch.* Ta nhìn $w$ qua một kính lúp phóng to vùng ngay dưới $1$ lên $2$ lần, hết lần này đến lần khác. Ở mỗi bước, tập không điểm không nhỏ đi. Nếu tập các giá trị lớn cũng không nhỏ đi, thì vùng ở giữa sẽ có thể tích không nhỏ hơn một số dương cố định ở mỗi bước, mà các vùng này rời nhau. Vậy sau một số bước bị chặn, tập các giá trị lớn trở nên nhỏ. Khi đó @thm:edg-bounded nói rằng không có giá trị lớn nào trong hình cầu nhỏ hơn.

Lấy $R = 1$. Với $j \ge 0$, đặt
$$ w_j = 2^j (w - 1) + 1 , \qquad \text{khi đó} \quad w_0 = w , \quad w_{j+1} = 2 w_j - 1 , \quad w_j \le 1 . $$
Khi đó $w_j = 2^j (w - (1 - 2^{-j}))$ thỏa mãn các bất đẳng thức mức với số $2^j N$. Gọi
$$ P_j = \{ w_j \le 0 \} , \quad M_j = \{ 0 < w_j < \tfrac12 \} , \quad Q_j = \{ w_j \ge \tfrac12 \} = \{ w_{j+1} \ge 0 \} $$
là các phần của $B_{1/2}$. Ta có $P_j \supset P_0$, nên $|P_j| \ge \theta |B_{1/2}|$. Tập $M_j$ là $\{ 1 - 2^{-j} < w < 1 - 2^{-j-1} \}$. Vậy các tập $M_j$ rời nhau.

Cho $J \ge 1$ và $2^J N \le 1$. Với $j < J$, dùng @eq:edg-levels với $k = 0$ và một hàm cắt cố định bằng $1$ trên $B_{1/2}$. Vì $0 \le (w_j)_+ \le 1$, ta được $\int_{B_{1/2}} |\nabla (w_j)_+|^2 \, dx \le C$. Bây giờ, áp dụng @lem:edg-isoperimetric cho $(w_j)_+$ với các mức $0$ và $\frac12$, ta được
$$ \tfrac12 \, \theta \, |B_{1/2}| \, |Q_j| \le C |M_j|^{1/2} , \qquad \text{nên} \quad |Q_j|^2 \le C_1 |M_j| . $$ {#eq:edg-thin-zone}
Cho $\mu > 0$. Nếu $|Q_j| > \mu$ với mọi $j < J$, thì $J \mu^2 \le C_1 \sum_j |M_j| \le C_1 |B_{1/2}|$. Vậy với $J > C_1 |B_{1/2}| / \mu^2$, có một $j < J$ với $|Q_j| \le \mu$.

Với $j$ này, ta có $0 \le (w_{j+1})_+ \le 1$, và $(w_{j+1})_+ = 0$ trong $B_{1/2} \setminus Q_j$. Với hằng số $C_2 \ge 1$ của @thm:edg-bounded, trong hình cầu $B_{1/2}$,
$$ \sup_{B_{1/4}} w_{j+1} \le C_2 \Big( \Big( \frac{\mu}{|B_{1/2}|} \Big)^{1/2} + 2^{j+1} N \Big) . $$
Trước hết chọn $\mu = |B_{1/2}| / (4 C_2)^2$, rồi chọn $J$, và sau đó chọn $\eta = 2^{-J} / (4 C_2)$. Với $N \le \eta$, vế phải không vượt quá $\frac14 + \frac14$. Vậy $w_{j+1} \le \frac12$ trong $B_{1/4}$, tức là $w \le 1 - 2^{-j-2} \le 1 - 2^{-J-1} \le 1 - \eta$.
:::

Số bước $J$ là lớn. Vì thế $\eta$ rất nhỏ, nhưng nó không phụ thuộc vào điều gì mà ta không biết.

## Tính liên tục Hölder

::: lemma lem:edg-decay (Từ một bước đến mọi tỉ lệ)
Cho $\omega \colon (0, \rho] \to [0, \infty)$ tăng, và cho $0 < \eta < 1$, $\sigma > 0$ và $K \ge 0$ với
$$ \omega(r/4) \le (1 - \eta) \, \omega(r) + K (r/\rho)^\sigma \qquad \text{với } 0 < r \le \rho . $$ {#eq:edg-decay-step}
Cho $0 < \gamma \le \min(\sigma, 1)$ với $4^\gamma (1 - \eta) \le 1 - \frac\eta2$. Khi đó $\omega(r) \le C (r/\rho)^\gamma ( \omega(\rho) + K )$ với $0 < r \le \rho$, trong đó $C$ chỉ phụ thuộc vào $\eta$.
:::

::: proof
Đặt $z_j = 4^{j\gamma} \omega(4^{-j} \rho)$. Khi đó $z_{j+1} \le (1 - \frac\eta2) z_j + 4K$, vì $4^{j\gamma} 4^{-j\sigma} \le 1$ và $4^\gamma \le 4$. Bằng quy nạp, $z_j \le \omega(\rho) + \frac{8K}{\eta}$. Nếu $4^{-j-1} \rho < r \le 4^{-j} \rho$, thì $\omega(r) \le 4^{-j\gamma} z_j \le 4 \, (r/\rho)^\gamma z_j$.
:::

::: theorem thm:edg-holder (Định lý De Giorgi-Nash-Moser)
Cho $U \subset \mathbb{R}^n$ mở và bị chặn, $q > n$, $f \in L^{q/2}(U)$ và $F \in L^q(U; \mathbb{R}^n)$. Có $\gamma \in (0, 1)$ và $C$ chỉ phụ thuộc vào $n$, $q$, $a_0$ và $a_1$ với tính chất sau. Cho $u \in H^1(U)$ là một nghiệm yếu của $-\operatorname{div}(A \nabla u) = f - \operatorname{div} F$ trong $U$. Sau khi sửa trên một tập có độ đo không, $u$ liên tục, và với mỗi hình cầu $B_R = B_R(x_0) \subset U$ và mỗi $m \in \mathbb{R}$
$$ |u(x) - u(y)| \le C \Big( \frac{|x - y|}{R} \Big)^\gamma \big( m_2(u - m, B_R) + N_R \big) \qquad \text{với } x, y \in B_{R/2} . $$ {#eq:edg-holder}
Nếu $f = 0$ và $F = 0$, thì $\gamma$ và $C$ chỉ phụ thuộc vào $n$, $a_0$ và $a_1$.
:::

Đây là **định lý De Giorgi-Nash-Moser**.

::: proof
Cho $x \in B_{R/2}(x_0)$ và $\rho = \frac R4$. Mọi hình cầu $B_r$ trong chứng minh này đều có tâm $x$. Ta có $B_{2\rho} \subset B_R(x_0)$, nên khi áp dụng @thm:edg-bounded cho $u - m$, ta được
$$ \sup_{B_\rho} |u - m| \le C E , \qquad E = m_2(u - m, B_R(x_0)) + N_R . $$
Gọi $\omega(r) = \sup_{B_r} u - \inf_{B_r} u$ là *dao độ* của $u$ trong $B_r$ với $r \le \rho$. Số đo dữ liệu trong $B_r$ không vượt quá $(r/\rho)^\delta N_R$.

*Một bước.* Giả sử $\omega(r) > 0$, và gọi $c$ là điểm giữa của $\sup_{B_r} u$ và $\inf_{B_r} u$. Hàm $w = \frac{2}{\omega(r)} (u - c)$ có $|w| \le 1$ trong $B_r$. Một trong hai tập $\{ w \le 0 \}$ và $\{ -w \le 0 \}$ chiếm ít nhất một nửa $B_{r/2}$. Ta có thể giả sử đó là tập thứ nhất, vì $-u$ là nghiệm của một phương trình có cùng dạng. Gọi $\eta$ là số của @lem:edg-oscillation ứng với $\theta = \frac12$. Hàm $w$ thỏa mãn các bất đẳng thức mức với số $\frac{2}{\omega(r)} (r/\rho)^\delta N_R$. Nếu số này không vượt quá $\eta$, thì $w \le 1 - \eta$ trong $B_{r/4}$, và do đó $\omega(r/4) \le (1 - \frac\eta2) \, \omega(r)$. Nếu không, thì $\omega(r) < \frac2\eta (r/\rho)^\delta N_R$. Trong cả hai trường hợp
$$ \omega(r/4) \le \Big( 1 - \frac\eta2 \Big) \, \omega(r) + \frac2\eta \Big( \frac r\rho \Big)^\delta N_R . $$ {#eq:edg-one-step}

*Mọi bước.* Theo @lem:edg-decay, có $\gamma$ chỉ phụ thuộc vào $\eta$ và $\delta$ với $\omega(r) \le C (r/\rho)^\gamma (\omega(\rho) + N_R) \le C (r/R)^\gamma E$. Cho $x, y \in B_{R/2}(x_0)$ là các điểm Lebesgue của $u$. Nếu $|x - y| < \frac\rho2$, thì $B_{2|x-y|}(x)$ là một lân cận của cả hai điểm, và $|u(x) - u(y)| \le \omega(2|x - y|)$. Đây là @eq:edg-holder. Nếu $|x - y| \ge \frac\rho2$, dùng $|u(x) - u(y)| \le 2CE$. Vậy $u$ liên tục đều trên các điểm Lebesgue của $B_{R/2}(x_0)$, tức là trên hầu hết các điểm, và nó thác triển thành một hàm liên tục với cùng bất đẳng thức. Khi không có vế phải, lấy $q = 2n$.
:::

Bước @eq:edg-one-step nói rằng dao độ mất đi một phần cố định của chính nó từ hình cầu này sang hình cầu tiếp theo. Đây là **sự giảm dao độ** (@fig:edg-oscillation). Đó là một phát biểu về một tỉ lệ, và nó đúng ở mọi tỉ lệ với cùng một số $\eta$, vì $a_0$ và $a_1$ không thay đổi khi ta thay đổi tỉ lệ. Với $A$ liên tục, toán tử sẽ trông ngày càng giống một toán tử có hệ số hằng. Ở đây không có gì tốt lên trong các hình cầu nhỏ. Vì thế ta được một số mũ, chứ không được một đạo hàm.

::: figure fig:edg-oscillation {fig=n11-edg-oscillation width=0.75}
Giá trị lớn nhất và giá trị nhỏ nhất của $u = r^{1/2} \cos \theta$ trong các hình cầu bán kính $4^{-j}$, với $j = 0, \dots, 4$. Các hộp cho thấy dải các giá trị trong mỗi hình cầu. Từ hộp này sang hộp tiếp theo, chiều rộng giảm với thừa số $\frac12$, tức là $4^{-1/2}$.
:::

Số $\gamma$ là bao nhiêu? Chứng minh cho một số nhỏ hơn $\sqrt{a_0 / a_1}$ rất nhiều. Trong đa số ứng dụng, điều này không quan trọng: mọi $\gamma > 0$ đều là một khởi đầu, và một lập luận thứ hai sẽ cải thiện nó. @sec:edg-hilbert là ví dụ tốt nhất.

::: check chk:edg-oscillation
1. Trong @lem:edg-isoperimetric, cho $n = 1$, $r = 1$, và cho $u$ leo từ $k$ lên $l$ trên một khoảng có độ dài $\varepsilon$ ở chính giữa. Hãy tính hai vế của bất đẳng thức thứ nhất, không kể $C$.
2. Hàm bằng $0$ trong nửa trái của hình cầu và bằng $1$ trong nửa phải bị chặn và thỏa mãn $w \le 1$. Giả thiết nào của @lem:edg-oscillation không được thỏa mãn?
3. Giả sử $\omega(r/4) \le \frac12 \omega(r)$ với mọi $r \le 1$. Từ đó suy ra số mũ nào?
4. Chứng minh của @thm:edg-holder dùng ở đâu việc $u$ là một nghiệm, chứ không chỉ là một nghiệm dưới?
:::
