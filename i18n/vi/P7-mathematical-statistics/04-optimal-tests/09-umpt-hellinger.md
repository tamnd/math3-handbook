---
title: "Có thể phân biệt hai phân phối tốt đến mức nào?"
source: content/P7-mathematical-statistics/04-optimal-tests/09-umpt-hellinger.md
source_hash: "3cdcfea7"
translator: agent
reviewed_by: ""
---

Sai lầm của một kiểm định giữa hai phân phối có thể nhỏ đến mức nào, với một số dữ liệu cho trước và khi số này tăng?

## Tổng sai lầm tốt nhất

Cho $P$ và $Q$ có các mật độ $p$ và $q$ đối với một độ đo σ-hữu hạn $\mu$, chẳng hạn $\mu = P + Q$. Một kiểm định $\phi$ của $P$ đối với $Q$ có hai sai lầm $E_P \phi$ và $E_Q (1 - \phi)$. Như trong @eq:pexp-total-variation, đặt $d_{TV}(P, Q) = \sup_A \lvert P(A) - Q(A) \rvert = \frac12 \int \lvert p - q \rvert \, d\mu$.

::: proposition prop:umpt-error-sum (Tổng tốt nhất của hai sai lầm) {lean="none: Mathlib không có kiểm định ngẫu nhiên hóa với hai sai lầm"}
Giá trị nhỏ nhất của $E_P \phi + E_Q (1 - \phi)$ trên mọi kiểm định là
$$ \int \min(p, q) \, d\mu = 1 - d_{TV}(P, Q) , $$ {#eq:umpt-overlap}
và kiểm định bác bỏ $P$ khi $q > p$ có tổng này.
:::

::: proof
Tổng là $1 + \int \phi \, (p - q) \, d\mu$. Tổng này nhỏ nhất khi $\phi = 1$ tại những nơi $p < q$ và $\phi = 0$ tại những nơi $p > q$. Giá trị khi đó là $\int q \, d\mu - \int_{\{p < q\}} (q - p) \, d\mu = \int \min(p, q) \, d\mu$. Vì $\min(p, q) = \frac12 (p + q - \lvert p - q \rvert)$, giá trị này bằng $1 - \frac12 \int \lvert p - q \rvert \, d\mu$.
:::

Với $n$ dữ liệu độc lập, phần chung của hai mật độ khó tính. Đại lượng sau đây dễ tính cho các tích.

::: definition def:umpt-hellinger (Khoảng cách Hellinger và độ tương hợp)
**Độ tương hợp** của $P$ và $Q$ và **khoảng cách Hellinger** $H(P, Q) \ge 0$ của chúng được cho bởi
$$ \begin{aligned} \rho(P, Q) &= \int \sqrt{p q} \, d\mu , \\ H^2(P, Q) &= \int \big( \sqrt p - \sqrt q \big)^2 \, d\mu = 2 - 2 \rho(P, Q) . \end{aligned} $$ {#eq:umpt-hellinger}
:::

Hai số này không phụ thuộc vào $\mu$: với một độ đo khác, hai mật độ được nhân với cùng một thừa số. Một số tác giả đặt thừa số $\frac12$ trước tích phân của $H^2$. Gọi $D(P \Vert Q) = \int p \ln \frac pq \, d\mu$ là [[relative-entropy|entropy tương đối]] (@def:ldev-relative-entropy), với giá trị $\infty$ nếu $P$ có xác suất dương trên tập các điểm có $q = 0$.

::: proposition prop:umpt-affinity-bounds (Các cận qua độ tương hợp) {lean="none: Mathlib có entropy tương đối, nhưng không có khoảng cách Hellinger"}
1. Nếu $P = P_1 \otimes P_2$ và $Q = Q_1 \otimes Q_2$ thì $\rho(P, Q) = \rho(P_1, Q_1) \, \rho(P_2, Q_2)$. Với $n$ dữ liệu độc lập, độ tương hợp là $\rho^n$.
2. Với $\rho = \rho(P, Q)$, ta có
$$ \tfrac12 \rho^2 \le 1 - \sqrt{1 - \rho^2} \le 1 - d_{TV}(P, Q) \le \rho . $$ {#eq:umpt-affinity-bounds}
3. Ta có $\rho^2 \ge e^{-D(P \Vert Q)}$. Vậy $1 - d_{TV}(P, Q) \ge \frac12 e^{-D(P \Vert Q)}$.
:::

::: proof
*Phần 1* là định lý Tonelli cho $\sqrt{p_1 q_1} \sqrt{p_2 q_2}$.

*Phần 2.* Từ $\min(p, q) \le \sqrt{pq}$, ta được bất đẳng thức cuối cùng. Bất đẳng thức Cauchy-Schwarz cho
$$ \begin{aligned} d_{TV}(P, Q)^2 &= \frac14 \Big( \int \lvert \sqrt p - \sqrt q \rvert \, \big( \sqrt p + \sqrt q \big) \, d\mu \Big)^2 \\ &\le \frac14 (2 - 2 \rho)(2 + 2 \rho) = 1 - \rho^2 . \end{aligned} $$
Đó là bất đẳng thức thứ hai. Bất đẳng thức thứ nhất là $\sqrt{1 - u} \le 1 - \frac u2$ với $u = \rho^2$.

*Phần 3.* Nếu $D(P \Vert Q) = \infty$ thì không có gì phải chứng minh. Trong trường hợp còn lại, $q > 0$ đúng $P$-hầu chắc chắn và $\ln \frac pq$ khả tích dưới $P$, và $\rho = E_P \exp \big( -\frac12 \ln \frac pq \big) \ge \exp \big( -\frac12 D(P \Vert Q) \big)$ theo bất đẳng thức Jensen (@prop:lsp-jensen).
:::

Với $n$ dữ liệu và các phân phối $P_n$, $Q_n$ của một quan sát, có thể phụ thuộc vào $n$, đặt $H_n = H(P_n, Q_n)$. Độ tương hợp là $(1 - \frac12 H_n^2)^n$. Vậy theo @eq:umpt-affinity-bounds, tổng sai lầm tốt nhất tiến tới $1$ nếu $n H_n^2 \to 0$, và tiến tới $0$ nếu $n H_n^2 \to \infty$. Vì thế $n$ dữ liệu bắt đầu phân biệt được hai phân phối ở khoảng cách $H \approx 1/\sqrt n$.

::: example ex:umpt-two-normal (Độ dời 0.2 với 100 dữ liệu)
Độ tương hợp của $N(0, 1)$ và $N(h, 1)$ là $e^{-h^2/8}$ (@exr:umpt-normal-affinity). Với $h = 0.2$ và $n = 100$, độ tương hợp của hai mẫu là $e^{-0.5} = 0.6065$. Trung bình $\bar X$ là thống kê đủ, và kiểm định tốt nhất bác bỏ khi $\bar X > 0.1$. Mỗi sai lầm của kiểm định này là $0.1587$, và tổng là $0.3173$ (@fig:umpt-error-sum). Các cận của @eq:umpt-affinity-bounds cho các giá trị $0.1839$, $0.2049$ và $0.6065$ ở hai phía của tổng này. Ở đây entropy tương đối của hai mẫu là $\frac{n h^2}{2} = 2$, và phần 3 chỉ cho cận dưới $\frac12 e^{-2} = 0.0677$.
:::

::: figure fig:umpt-error-sum {fig=p7-umpt-error-sum width=0.8}
Các mật độ $p$ (nét liền) và $q$ (nét đứt) của trung bình của $100$ giá trị từ $N(0, 1)$ và từ $N(0.2, 1)$. Diện tích nằm dưới cả hai đường cong (phần tô nhạt) là tổng sai lầm tốt nhất, $0.3173$. Đường chấm là $\sqrt{pq}$. Diện tích dưới đường này là độ tương hợp $0.6065$.
:::

## Bổ đề Stein

Bây giờ giữ kích thước bằng $\alpha$ và cho $n$ tăng. Sai lầm loại II tiến tới $0$ nhanh đến mức nào? Gọi $P^n$ và $Q^n$ là phân phối của $n$ dữ liệu độc lập. Với $0 < \alpha < 1$, đặt
$$ \beta_n(\alpha) = \min \{E_{Q^n} (1 - \phi) : E_{P^n} \phi \le \alpha\} . $$ {#eq:umpt-second-error}
Giá trị nhỏ nhất này tồn tại theo @thm:hyt-neyman-pearson.

::: theorem thm:umpt-stein (Bổ đề Stein) {lean="none: Mathlib có entropy tương đối và luật mạnh số lớn, nhưng không có sai lầm của kiểm định"}
Với mọi $\alpha$ thỏa mãn $0 < \alpha < 1$,
$$ - \frac1n \ln \beta_n(\alpha) \to D(P \Vert Q) , \qquad n \to \infty . $$ {#eq:umpt-stein}
Điều này cũng đúng nếu $D(P \Vert Q)$ là $0$ hoặc $\infty$, với $-\ln 0 = \infty$.
:::

Giới hạn không phụ thuộc vào $\alpha$. Ý tưởng như sau: dưới $P$, trung bình của $\ln \frac pq$ trên dữ liệu gần $D$, và ở đó mật độ của $Q^n$ vào khoảng $e^{-nD}$ lần mật độ của $P^n$.

::: proof
Trước hết, giả sử $q > 0$ đúng $P$-hầu chắc chắn. Đặt $l(x) = \ln \frac{p(x)}{q(x)}$. Dưới $P$, hàm này hữu hạn, và phần âm của nó khả tích, vì $E_P (e^{-l}) \le 1$ và $l^- \le e^{-l}$. Vậy $E_P l = D(P \Vert Q) = D$ tồn tại trong $[0, \infty]$. Đặt $L_n = \frac1n \sum_{i \le n} l(X_i)$.

*Sai lầm không nhỏ hơn mức đó.* Cho $D < \infty$ và $\delta > 0$, và gọi $B_n$ là biến cố $L_n \le D + \delta$. Theo luật số lớn (@prop:slaw-iid-truncation), $P^n(B_n) \to 1$. Trên $B_n$, mật độ của $Q^n$ ít nhất bằng $e^{-n(D + \delta)}$ lần mật độ của $P^n$. Vậy với mỗi kiểm định có $E_{P^n} \phi \le \alpha$,
$$ E_{Q^n} (1 - \phi) \ge e^{-n(D + \delta)} E_{P^n} \big[ (1 - \phi) \, ; \, B_n \big] \ge e^{-n(D + \delta)} \big( P^n(B_n) - \alpha \big) . $$
Thừa số cuối cùng tiến tới $1 - \alpha > 0$. Do đó $\limsup_n -\frac1n \ln \beta_n(\alpha) \le D + \delta$ với mọi $\delta > 0$. Với $D = \infty$ thì không có gì phải chứng minh.

*Sai lầm nhỏ đến mức đó.* Cho $d < D$ là một số thực, và cho $\phi$ bác bỏ $P$ khi $L_n < d$. Với $D$ hữu hạn, luật số lớn cho $P^n(L_n < d) \to 0$. Với $D = \infty$, lấy $M$ sao cho $E_P \min(l, M) > d$. Có một $M$ như vậy theo định lý hội tụ đơn điệu. Vì $L_n$ ít nhất bằng trung bình của các số $\min(l(X_i), M)$, ta có cùng kết luận. Vậy kích thước không vượt quá $\alpha$ với mọi $n$ đủ lớn. Tại những nơi $\phi$ không bác bỏ, mật độ của $Q^n$ không vượt quá $e^{-nd}$ lần mật độ của $P^n$, hoặc một $x_i$ nào đó có $p(x_i) = 0$. Trong trường hợp thứ hai, ta cho $\phi$ bác bỏ. Việc này không làm thay đổi kích thước. Vậy $\beta_n(\alpha) \le e^{-nd}$ với mọi $n$ đủ lớn.

*Trường hợp còn lại.* Cho $P(q = 0) = \varepsilon > 0$. Khi đó $D = \infty$. Xét kiểm định không bác bỏ $P$ nếu một $x_i$ nào đó có $q(x_i) = 0$, và bác bỏ $P$ nếu không có $x_i$ nào như vậy. Biến cố thứ nhất không bao giờ xảy ra dưới $Q^n$, và dưới $P^n$, xác suất để biến cố này không xảy ra là $(1 - \varepsilon)^n$. Vậy $\beta_n(\alpha) = 0$ với mọi $n$ đủ lớn.
:::

::: example ex:umpt-coin (Đồng xu cân đối và đồng xu có xác suất ngửa 0.6)
Với xác suất ngửa $0.5$ dưới $P$ và $0.6$ dưới $Q$, ta được $D(P \Vert Q) = 0.5 \ln \frac{0.5}{0.6} + 0.5 \ln \frac{0.5}{0.4} = 0.0204$. Theo chiều ngược lại, giá trị là $0.0201$. Với kích thước $0.05$, giá trị chính xác của $-\frac1n \ln \beta_n$ là $0.0103$ khi $n = 100$, trong đó $\beta_n = 0.359$, và là $0.0151$ khi $n = 2000$ (@fig:umpt-stein). Vậy $e^{-nD}$ là một xấp xỉ kém của chính sai lầm này.
:::

::: figure fig:umpt-stein {fig=p7-umpt-stein width=0.8}
Giá trị của $-\frac1n \ln \beta_n(0.05)$ với $n$ lần tung một đồng xu, có xác suất ngửa $0.5$ dưới $P$ và $0.6$ dưới $Q$. Đường nằm ngang là giới hạn $0.0204$.
:::

Ở đây hai sai lầm có vai trò khác nhau: chỉ sai lầm thứ hai tiến tới $0$. Nếu cả hai tiến tới $0$ và ta muốn tổng của chúng nhỏ, thì số mũ là một số khác, $-\ln \inf_{0 < s < 1} \int p^{1 - s} q^s \, d\mu$. @sec:ldev-uses chứng minh điều này cho một đồng xu. Mục 2.8 của P5 chứng minh một dạng của bổ đề dành cho lý thuyết thông tin.

::: check chk:umpt-hellinger
1. Các số $\rho$, $H$ và $d_{TV}$ bằng bao nhiêu khi $P = Q$, và khi hai phân phối tập trung trên hai tập rời nhau?
2. Trong ba bất đẳng thức ở phần 2 của @prop:umpt-affinity-bounds, những bất đẳng thức nào là đẳng thức khi $P = Q$? Bất đẳng thức $\rho^2 \ge e^{-D}$ có là đẳng thức không?
3. Trong chứng minh của @thm:umpt-stein, giá trị $\alpha = 1$ làm hỏng chỗ nào?
:::
