---
title: "Lời giải"
source: content/P7-mathematical-statistics/09-multiple-testing/solutions.md
source_hash: "5592ef77"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mltp-opening
1. Ta cần $1 - 0.95^m > 0.5$, tức là $m > \frac{\ln 0.5}{\ln 0.95} = 13.51$. Vậy từ $14$ kiểm định trở lên.
2. Tất cả. Tỉ phần này là $1$ mỗi khi có một kết quả.
3. Các giả thuyết có $p_i \le \frac{0.05}{1000} = 0.00005$.
:::

::: answer chk:mltp-closed
1. Các tập chứa $1$ tương ứng với các tập con của $\{2, 3, 4\}$. Vậy $2^3 = 8$ kiểm định phải bác bỏ.
2. Không phân phối nào thỏa mãn cả hai giả thuyết, nên kiểm định cho giao có thể luôn bác bỏ. Khi đó bao đóng bác bỏ mỗi $H_i$ khi và chỉ khi kiểm định riêng của nó ở mức $\alpha$ bác bỏ. Ở đây ta không mất gì khi làm thêm kiểm định thứ hai.
3. Cho khẳng định $\min_{i \in I} p_i = p_l$ với $l$ là chỉ số nhỏ nhất của $I$.
:::

::: answer chk:mltp-simes
1. Miền mà giá trị nhỏ hơn không vượt quá $\frac{\alpha}{2}$ có diện tích $1 - (1 - \frac{\alpha}{2})^2 = \alpha - \frac{\alpha^2}{4}$. Hình vuông mà cả hai giá trị thuộc $(\frac{\alpha}{2}, \alpha]$ cho thêm $\frac{\alpha^2}{4}$. Tổng là $\alpha$, đúng như định lý.
2. Kiểm định Bonferroni không bác bỏ: $0.012 > \frac{0.05}{6} = 0.0083$. Kiểm định Simes bác bỏ: với $k = 3$, ta có $0.024 \le \frac{3 \cdot 0.05}{6} = 0.025$.
3. Khi đó $p_{(1)} = p_{(2)} = U$, và biến cố nói rằng $U \le \frac{\alpha}{2}$ hoặc $U \le \alpha$. Xác suất của nó là $\alpha$.
:::

::: answer chk:mltp-bh
1. Với $k = 3$, ta có $0.04 \le 0.05$, nên quy tắc bác bỏ cả ba giả thuyết. Thủ tục Holm chỉ bác bỏ giả thuyết thứ nhất, vì $0.03 > 0.025$.
2. Tỉ lệ kỳ vọng là một trung bình trên nhiều nghiên cứu. Trong nghiên cứu này, có thể có hơn bốn kết quả sai trong $40$ kết quả.
3. Để tính kỳ vọng của $\mathbf{1}\{p_i \le \frac{q R_i}{m}\}$ khi biết $R_i$. Số $R_i$ chỉ phụ thuộc vào các giá trị p còn lại.
:::

::: answer chk:mltp-dependence
1. Có. Khi biết $p_i = u$, mọi giá trị đều là $u$, nên $h(u)$ bằng $1$ nếu $(u, \ldots, u) \in D$ và bằng $0$ trong trường hợp còn lại. Hàm này không giảm khi $D$ là tập tăng. Quy tắc bác bỏ mọi giả thuyết nếu $U \le q$, và nếu không thì không bác bỏ giả thuyết nào. Vậy tỉ lệ kỳ vọng là $q$.
2. Ở đây $s_3 = \frac{11}{6}$, và các số là $\frac{0.05 k}{3 s_3}$, tức là $0.0091$, $0.0182$ và $0.0273$.
3. Giá trị $p_i$ không phải là một hàm đơn điệu của $X_i$. Nếu biết $p_i$ thì $X_i$ là một trong hai giá trị $\pm x$. Ngoài ra, một tập tăng của các giá trị p không phải là một tập đơn điệu của các giá trị của $X$.
:::

::: answer chk:mltp-storey
1. Ở đây $\hat\pi = \frac{1 + m}{m (1 - \lambda)}$, nên mức là $\frac{q \, m (1 - \lambda)}{m + 1}$. Mức này nhỏ hơn $q$.
2. Cận này là $0.05 \cdot (1 - \frac12) = 0.025$.
3. Với $\lambda$ gần $0$, hầu hết các giá trị p lớn hơn $\lambda$, kể cả của các giả thuyết sai. Ước lượng gần với $\frac{m + 1}{m}$, và ta không được lợi gì. Với $\lambda$ gần $1$, chỉ có ít giá trị p lớn hơn $\lambda$, nên ước lượng phân tán nhiều, và số hạng cộng thêm $\frac{1}{m (1 - \lambda)}$ lớn.
:::

::: answer chk:mltp-two-groups
1. Theo định lý Bayes, $Q(z) = \frac{\pi_0 (1 - F_0(z))}{P(T_i \ge z)}$, và mẫu số không vượt quá $1$.
2. Tỉ lệ này là $\frac{0.95 \, f_0(3)}{0.95 \, f_0(3) + 0.05 \, f_1(3)} = 0.174$.
3. Ta có $E V = E \sum_i \delta_i \, \ell(T_i) \le 0.2 \, E \sum_i \delta_i = 0.2 \, E R$. Đây không phải là quy tắc tốt nhất với $q = 0.2$: theo @thm:mltp-local-fdr, quy tắc tốt nhất có ngưỡng $c > 0.2$ cho tỉ lệ địa phương.
:::

::: answer chk:mltp-sparse
1. Ta có $a = \sqrt{2 \ln 10^6} = 5.257$. Số trung bình là $10^6 (1 - \Phi(5.257)) = 0.073$.
2. Ta có $\rho(0.6) = 0.1$ và $(1 - \sqrt{0.4})^2 = 0.135$. Vậy $0.1 < r < 0.135$.
3. Số hạng này là $\frac{11 - 12.5}{\sqrt{250 \cdot 0.05 \cdot 0.95}} = -0.435$. Số giá trị p nhỏ ở đây ít hơn số kỳ vọng, nên ngưỡng này không cho dấu hiệu nào của một hiệu ứng.
:::

::: answer chk:mltp-intervals
1. Ở đây $R = m$, nên mức là $1 - q$.
2. Có. Ta luôn có $R = k$.
3. Với $\theta = 3$, khoảng sai nếu $X < 1.04$ hoặc $X > 4.96$. Các giá trị $X < 1.04$ hầu như không bao giờ được báo cáo. Vậy khoảng một nửa số sai lầm mất đi do việc chọn, nhưng chỉ $15$ phần trăm của tất cả các khoảng mất đi.
:::

::: answer chk:mltp-computing
1. Các tích là $3 \cdot 0.01 = 0.03$, $\frac32 \cdot 0.03 = 0.045$ và $0.04$. Lấy giá trị nhỏ nhất từ bên phải, ta được $0.03$, $0.04$, $0.04$.
2. Các tích là $\frac{15}{6} \cdot 0.0278 = 0.0695$ và $\frac{15}{7} \cdot 0.0298 = 0.0639$. Giá trị hiệu chỉnh ứng với $k = 6$ là giá trị nhỏ nhất trên mọi $k \ge 6$, nên cũng là $0.0639$.
3. Định lý cho một cận trên của kỳ vọng của $\frac{V}{\max(R, 1)}$, chứ không phải của $P(V \ge 1)$. Hai số này chỉ bằng nhau nếu tỉ lệ phát hiện sai luôn là $0$ hoặc $1$, chẳng hạn khi mọi giả thuyết đều đúng.
:::

## Bài tập

::: solution exr:mltp-by-hand
- Bonferroni: ngưỡng là $\frac{0.05}{6} = 0.0083$. Một giả thuyết, có giá trị p là $0.002$.
- Holm: ta có $0.002 \le 0.0083$, nhưng $0.011 > \frac{0.05}{5} = 0.01$. Một.
- Hochberg: các số là $0.0083$, $0.01$, $0.0125$, $0.0167$, $0.025$, $0.05$. Đi từ giá trị lớn nhất xuống: $0.6 > 0.05$, $0.030 > 0.025$, $0.021 > 0.0167$, và $0.012 \le 0.0125$. Ba.
- Benjamini-Hochberg: các số là $0.0083 k$. Vì $0.6 > 0.05$ và $0.030 \le 0.0417$, quy tắc này bác bỏ năm giả thuyết.
- Benjamini-Yekutieli: ta có $s_6 = 2.45$, và các số là $0.0034 k$, tức là $0.0034$, $0.0068$, $0.0102$, $0.0136$, $0.0170$, $0.0204$. Chỉ có $0.002$ không vượt quá số tương ứng, vì $0.011$, $0.012$, $0.021$, $0.030$ và $0.6$ đều lớn hơn số của chúng. Một.
:::

::: solution exr:mltp-many-true
1. Bất đẳng thức $1 - 0.95^m > 0.9$ đúng khi $m > \frac{\ln 0.1}{\ln 0.95} = 44.89$. Vậy từ $45$ kiểm định trở lên.
2. Ta cần $(1 - \alpha')^{100} = 0.95$, tức là $\alpha' = 1 - 0.95^{1/100} = 0.000513$. Số $0.0005$ của Bonferroni nhỏ hơn một chút, và không cần tính độc lập.
:::

::: solution exr:mltp-all-true
Mọi giả thuyết bị bác bỏ đều đúng, nên $V = R$. Tỉ lệ phát hiện sai $\frac{V}{\max(R, 1)}$ bằng $1$ khi $R \ge 1$ và bằng $0$ khi $R = 0$. Vậy nó bằng $\mathbf{1}\{V \ge 1\}$, và kỳ vọng của nó là $P(V \ge 1)$.
:::

::: solution exr:mltp-coin
Nếu quy tắc bác bỏ thì $R = m$ và $V = m_0$. Vậy tỉ lệ phát hiện sai kỳ vọng là $\frac{q \, m_0}{m}$, giống như trong @thm:mltp-bh. Tỉ lệ sai lầm theo họ là $q$ nếu $m_0 \ge 1$, và là $0$ trong trường hợp còn lại. Vậy một quy tắc vô ích có thể kiểm soát cả hai tỉ lệ. Một tỉ lệ sai lầm hạn chế các sai lầm, nhưng nó không nói rằng một quy tắc tìm ra được điều gì.
:::

::: solution exr:mltp-closure-simes
Các kiểm định bác bỏ với các điều kiện sau:

- với $\{i\}$: $p_i \le \alpha$;
- với $\{1, 2\}$: $p_1 \le \frac{\alpha}{2}$ hoặc $p_2 \le \alpha$;
- với $\{i, 3\}$, trong đó $i = 1, 2$: $p_i \le \frac{\alpha}{2}$ hoặc $p_3 \le \alpha$;
- với $\{1, 2, 3\}$: $p_1 \le \frac{\alpha}{3}$ hoặc $p_2 \le \frac{2 \alpha}{3}$ hoặc $p_3 \le \alpha$.

Nếu $p_3 \le \alpha$ thì mọi kiểm định đều bác bỏ, và bao đóng bác bỏ cả ba giả thuyết. Cho $p_3 > \alpha$. Khi đó $H_3$ không bị bác bỏ. Với $H_2$, tập $\{2, 3\}$ đòi hỏi $p_2 \le \frac{\alpha}{2}$, và khi đó ba kiểm định còn lại cũng bác bỏ. Vậy $H_2$ bị bác bỏ khi và chỉ khi $p_2 \le \frac{\alpha}{2}$. Với $H_1$, tập $\{1, 3\}$ đòi hỏi $p_1 \le \frac{\alpha}{2}$, và khi đó các kiểm định cho $\{1\}$ và $\{1, 2\}$ bác bỏ. Vậy $H_1$ bị bác bỏ khi và chỉ khi $p_1 \le \frac{\alpha}{2}$, đồng thời $p_1 \le \frac{\alpha}{3}$ hoặc $p_2 \le \frac{2 \alpha}{3}$.

Thủ tục Hochberg bác bỏ cả ba giả thuyết khi $p_3 \le \alpha$, nếu không thì bác bỏ $H_1$ và $H_2$ khi $p_2 \le \frac{\alpha}{2}$, và nếu không nữa thì bác bỏ $H_1$ khi $p_1 \le \frac{\alpha}{3}$. Vậy bao đóng bác bỏ mọi giả thuyết mà thủ tục Hochberg bác bỏ. Bao đóng bác bỏ nhiều hơn, cụ thể là thêm $H_1$, khi và chỉ khi
$$ \frac{\alpha}{3} < p_1 \le \frac{\alpha}{2} < p_2 \le \frac{2 \alpha}{3} \quad \text{và} \quad p_3 > \alpha . $$
:::

::: solution exr:mltp-opposite
Cả hai giả thuyết đều đúng, nên theo @exr:mltp-all-true, tỉ lệ kỳ vọng là xác suất có ít nhất một giả thuyết bị bác bỏ. Quy tắc bác bỏ nếu giá trị nhỏ hơn không vượt quá $\frac{q}{2}$ hoặc giá trị lớn hơn không vượt quá $q$.

Giá trị nhỏ hơn không vượt quá $\frac{q}{2}$ khi $p_1 \le \frac{q}{2}$ và khi $p_1 \ge 1 - \frac{q}{2}$, với xác suất $q$. Giá trị lớn hơn không vượt quá $q$ khi $1 - q \le p_1 \le q$. Điều này có thể xảy ra khi $q \ge \frac12$, với xác suất $2 q - 1$. Hai biến cố không có giá trị $p_1$ chung nào chừng nào $1 - q > \frac{q}{2}$, tức là khi $q < \frac23$. Khi $q \ge \frac23$, chúng phủ $[0, 1]$. Vậy tỉ lệ kỳ vọng là
$$ \begin{cases} q & \text{với } q \le \frac12 , \\ 3 q - 1 & \text{với } \frac12 \le q \le \frac23 , \\ 1 & \text{với } q \ge \frac23 . \end{cases} $$

Thương của tỉ lệ kỳ vọng và $q$ là $1$, rồi $3 - \frac1q$, rồi $\frac1q$. Thương này lớn nhất tại $q = \frac23$, với giá trị $\frac32$. Đó là $s_2$, nên cận $\alpha s_2$ của @prop:mltp-simes-worst đạt được với $\alpha = \frac23$.
:::

::: solution exr:mltp-two-tests
Khi $\mu = 0$, cả hai giả thuyết đều đúng và $p_1 = p_2$ có phân phối đều. Quy tắc bác bỏ cả hai khi $p_1 \le q$, và nếu không thì không bác bỏ giả thuyết nào. Vậy tỉ lệ phát hiện sai là $1$ với xác suất $q$ và là $0$ trong trường hợp còn lại, và tỉ lệ kỳ vọng là $q$.

Khi $\mu > 0$, chỉ $H_1$ đúng, và $p_2 < p_1$. Nếu $p_1 \le q$ thì cả hai bị bác bỏ, và tỉ lệ phát hiện sai là $\frac12$. Nếu $p_1 > q$ thì nhiều nhất $H_2$ bị bác bỏ, và tỉ lệ phát hiện sai là $0$. Vậy nó bằng $\frac12$ với xác suất $q$ và bằng $0$ trong trường hợp còn lại, và tỉ lệ kỳ vọng là $\frac{q}{2} = \frac{q m_0}{m}$. Phân phối này như nhau với mọi $\mu > 0$, và nó không tiến tới phân phối ứng với $\mu = 0$ khi $\mu \downarrow 0$.
:::

::: solution exr:mltp-storey-bias
Với một giá trị p hợp lệ, $P(p_i > \lambda) \ge 1 - \lambda$. Vậy số trung bình các giá trị p lớn hơn $\lambda$ ít nhất là $m_0 (1 - \lambda)$, và
$$ E \hat\pi \ge \frac{1 + m_0 (1 - \lambda)}{m (1 - \lambda)} = \frac{m_0}{m} + \frac{1}{m (1 - \lambda)} > \frac{m_0}{m} . $$
Trong trường hợp thứ hai, số trung bình đúng bằng $m_0 (1 - \lambda) + (m - m_0) \, \varepsilon$. Hiệu cần tìm là
$$ E \hat\pi - \frac{m_0}{m} = \frac{1 + (m - m_0) \, \varepsilon}{m (1 - \lambda)} . $$
Hiệu này do số $1$ cộng thêm và do các giả thuyết sai có giá trị p lớn.
:::

::: solution exr:mltp-largest
Khoảng này chứa $0$ khi và chỉ khi ước lượng lớn nhất thuộc $[-1.96, 1.96]$. Xác suất của điều đó là $0.975^{20} - 0.025^{20} = 0.603$, thấp hơn $0.95$ rất nhiều.

Quy tắc luôn chọn một tham số, nên nó đơn giản và $R = 1$. Khoảng có mức $1 - \frac{0.05}{20} = 0.9975$, và nửa độ rộng của nó là $z_{0.00125} = 3.023$. Khoảng này chứa $0$ với xác suất $0.99875^{20} - 0.00125^{20} = 0.975$. Vậy tỉ lệ phủ sai là $0.025$, nhỏ hơn $q = 0.05$. Các sai lầm ở đầu dưới hầu như không bao giờ xảy ra với ước lượng lớn nhất.
:::

::: solution exr:mltp-window
Số trung bình các giả thuyết đúng có thống kê thuộc khoảng này không vượt quá $10000 \cdot P(2.9 \le Z \le 3.1) = 8.98$. Vậy ước lượng là $\frac{8.98}{48} = 0.187$. Ước lượng này thận trọng, vì nó coi cả $10000$ giả thuyết là đúng, tức là nó dùng $\pi_0 \le 1$.

Trong mô hình, $\ell(3) = 0.174$. Thừa số $0.95$ biến $0.187$ thành $0.178$. Phần còn lại của hiệu là do số $48$, trong khi mô hình có số trung bình $48.4$, và do độ rộng của khoảng.
:::

::: solution exr:mltp-normal-simes
*Kiểm soát.* Cho $m_0 \ge 1$. Vectơ $(X_i)_{i \in I_0}$ có phân phối chuẩn, với các phương sai bằng $1$ và các hiệp phương sai không âm. Ta chỉ xét $m_0$ giả thuyết này; tất cả đều đúng. Các giá trị p của chúng là hợp lệ, vì từ $\mu_i \le 0$ ta có
$$ P(p_i \le t) = P(X_i \ge z_t) = 1 - \Phi(z_t - \mu_i) \le t . $$
Theo @prop:mltp-gaussian-prds, chúng có tính phụ thuộc hồi quy dương. Theo @thm:mltp-prds, với $m_0$ giả thuyết này và mức $q = \alpha$, tỉ lệ kỳ vọng của @alg:mltp-bh không vượt quá $\alpha$. Mọi giả thuyết đều đúng, nên tỉ lệ này là xác suất để thuật toán bác bỏ ít nhất một giả thuyết (@exr:mltp-all-true). Điều này xảy ra khi và chỉ khi $p^0_{(j)} \le \frac{j \alpha}{m_0}$ với một $j$ nào đó. Vậy @eq:mltp-simes-true đúng, và @prop:mltp-hochberg cho sự kiểm soát cần chứng minh.

*Không kiểm soát.* Cho $m = 2$, $\mu = 0$ và $\Sigma_{12} = -1$, nên $X_2 = -X_1$ và $p_2 = 1 - p_1$. Khi $m = 2$, các giá trị tới hạn $\frac{\alpha}{2}$ và $\alpha$ của Hochberg cũng là các giá trị tới hạn của @alg:mltp-bh với $q = \alpha$. Theo @exr:mltp-opposite, tỉ lệ sai lầm theo họ là $3 \alpha - 1$ khi $\frac12 < \alpha < \frac23$, và số này lớn hơn $\alpha$.

Sự kiểm soát cũng có thể mất ở một mức thường dùng. Nói chung, xác suất có ít nhất một giả thuyết bị bác bỏ khi $\mu = 0$ là
$$ \alpha - P \big( p_1, p_2 \le \tfrac{\alpha}{2} \big) + P \big( \tfrac{\alpha}{2} < p_1, p_2 \le \alpha \big) . $$
Với $\Sigma_{12} = -0.5$ và $\alpha = 0.05$, tích phân số cho hai xác suất này các giá trị $0.0000046$ và $0.0000302$. Vậy tỉ lệ này vượt $0.05$, nhưng chỉ vượt một lượng $0.00003$.
:::

::: solution exr:mltp-best-cut
*Phần 1.* Các giá trị p độc lập và có hàm phân phối
$$ G(t) = \pi_0 t + (1 - \pi_0) \, G_1(t) , \qquad G_1(t) = 1 - \Phi(z_t - \mu) . $$
Với $0 < t < 1$, đạo hàm của $G_1$ là $\exp(\mu z_t - \frac{\mu^2}{2})$. Đạo hàm này giảm ngặt từ $\infty$ xuống $0$. Vậy $G$ lõm ngặt và $G(0) = 0$. Do đó $\frac{G(t)}{t}$ liên tục và giảm ngặt, từ $\infty$ tại $0$ xuống $G(1) = 1$. Vì $\frac1q > 1$, có đúng một $t^* \in (0, 1)$ sao cho $\frac{t^*}{G(t^*)} = q$. Hơn nữa, $t < q G(t)$ khi $0 < t < t^*$ và $t > q G(t)$ khi $t > t^*$.

Gọi $N(t)$ là số giá trị p không vượt quá $t$, và đặt $G_m(t) = \frac1m \max(N(t), 1)$. Gọi $T_m = \frac{q}{m} \max(R, 1)$ là ngưỡng của thuật toán. Ta khẳng định rằng $T_m$ là số $t \in [0, 1]$ lớn nhất thỏa mãn $t \le q G_m(t)$.

- Tại $t = T_m$, điều này đúng, vì $N(T_m) \ge R$.
- Cho $t \le q G_m(t)$ và $n = N(t)$. Nếu $n = 0$ thì $t \le \frac{q}{m} \le T_m$. Nếu $n \ge 1$ thì $p_{(n)} \le t \le \frac{q n}{m}$. Vậy $n \le R$ và $t \le \frac{q R}{m} \le T_m$.

Theo @thm:desc-glivenko-cantelli, và vì $0 \le G_m - \frac{N}{m} \le \frac1m$, hầu chắc chắn $\sup_t \lvert G_m(t) - G(t) \rvert \to 0$. Cho $0 < \delta < \min(t^*, 1 - t^*)$. Hàm liên tục $t - q G(t)$ dương trên $[t^* + \delta, 1]$, nên nó có giá trị nhỏ nhất dương trên đoạn đó. Do đó khi $m$ lớn, không có $t \ge t^* + \delta$ nào thỏa mãn $t \le q G_m(t)$, và $T_m < t^* + \delta$. Tại $t = t^* - \delta$ ta có $t < q G(t)$, nên $t < q G_m(t)$ khi $m$ lớn, và $T_m \ge t^* - \delta$. Vì $\delta$ tùy ý, $T_m \to t^*$ hầu chắc chắn.

*Phần 2.* Quy tắc “bác bỏ nếu $p_i \le t$” có $E V = m \pi_0 t$ và $E R = m G(t)$. Với $t = t^*$, tỉ lệ biên là $\pi_0 \cdot \frac{t^*}{G(t^*)} = \pi_0 q$.

Tỉ lệ địa phương là
$$ \ell(x) = \Big( 1 + \frac{1 - \pi_0}{\pi_0} \, e^{\mu x - \mu^2 / 2} \Big)^{-1} . $$
Hàm này liên tục và giảm ngặt theo $x$, từ $1$ xuống $0$. Vậy $P(\ell(T_1) < \pi_0 q) > 0$, và @thm:mltp-local-fdr đúng với $\pi_0 q$ thay cho $q$, vì $0 < \pi_0 q < \pi_0$. Quy tắc tốt nhất ở đó bác bỏ khi $\ell(T_i) < c$. Biến cố $\ell(T_i) = c$ có xác suất $0$. Nếu $c < 1$, quy tắc bác bỏ khi $p_i < t$ với một $t \in (0, 1)$ nào đó. Nếu $c = 1$, quy tắc bác bỏ tất cả, và đó là trường hợp $t = 1$. Tỉ lệ biên của nó là $\pi_0 \frac{t}{G(t)} = \pi_0 q$. Nhưng $\frac{t}{G(t)}$ tăng ngặt, nên $t = t^*$. Sai khác một biến cố có xác suất $0$, quy tắc tốt nhất chính là quy tắc của ta.

Trong @ex:mltp-two-groups với $q = 0.05$, ngưỡng $t^* = 0.0013$ ứng với $T_i \ge 3.011$. Trong $10000$ giả thuyết, quy tắc bác bỏ trung bình $260$ giả thuyết, và $12.4$ trong số đó là đúng. Đó là tỉ phần $0.0475 = 0.95 \cdot 0.05$.
:::

::: solution exr:mltp-dense
*Phần 1.* Viết $a = a_m$ và $c = c_m$, trong đó $\Phi(c_m)^m = 1 - \alpha$. (Ở đây số $c$ của bài tập chỉ xuất hiện trong $a_m \to 0$.) Khi đó $\Phi(c_m) \to 1$, nên $c_m \to \infty$. Từ $m \ln \Phi(c_m) = \ln(1 - \alpha)$ và $\frac{\ln(1 - x)}{-x} \to 1$ khi $x \to 0$, ta được
$$ m \, (1 - \Phi(c_m)) \to - \ln(1 - \alpha) . $$
Như trong chứng minh của @prop:mltp-max-test, $c_m \le \sqrt{2 \ln m}$ khi $m$ lớn. Vậy $a_m c_m \to 0$.

Lực là $1 - \Phi(c_m - a_m)^m$. Ta chỉ ra rằng $\frac{1 - \Phi(c_m - a_m)}{1 - \Phi(c_m)} \to 1$. Thương này ít nhất là $1$. Để có cận trên, cho $\varphi_0$ là mật độ của $N(0, 1)$. Mật độ của $N(a, 1)$ là $\varphi_0(y) \, e^{a y - a^2/2}$, nên
$$ \begin{aligned} 1 - \Phi(c - a) &= \int_c^{2c} \varphi_0(y) \, e^{a y - a^2 / 2} \, dy + 1 - \Phi(2 c - a) \\ &\le e^{2 a c} \, (1 - \Phi(c)) + 1 - \Phi(2 c - a) . \end{aligned} $$
Với $h \ge 0$ và $y \ge c$, ta có $\varphi_0(y + h) \le e^{-c h} \varphi_0(y)$, nên $1 - \Phi(c + h) \le e^{-c h} (1 - \Phi(c))$. Khi $m$ lớn, ta có $c - a \ge \frac{c}{2}$, nên với $h = \frac{c}{2}$, số hạng cuối không vượt quá $e^{-c^2 / 2} (1 - \Phi(c))$. Do đó thương không vượt quá $e^{2 a c} + e^{-c^2/2} \to 1$.

Vậy $m (1 - \Phi(c_m - a_m)) \to - \ln (1 - \alpha)$. Do đó $\Phi(c_m - a_m)^m \to 1 - \alpha$, và lực tiến tới $\alpha$.

*Phần 2.* Viết $X_i = Z_i + a_m$ với các biến chuẩn tắc $Z_i$ độc lập. Dưới $H_1$ ta có $m a_m^2 = c \sqrt m$, nên
$$ \frac{\sum X_i^2 - m}{\sqrt{2 m}} = \frac{\sum (Z_i^2 - 1)}{\sqrt{2 m}} + \frac{2 a_m \sum Z_i}{\sqrt{2 m}} + \frac{c}{\sqrt 2} . $$
Các biến $Z_i^2$ có kỳ vọng $1$ và phương sai $2$. Theo @thm:chf-clt, số hạng thứ nhất hội tụ theo phân phối đến $N(0, 1)$. Số hạng thứ hai có kỳ vọng $0$ và phương sai $2 a_m^2 \to 0$, nên nó hội tụ theo xác suất đến $0$ (@thm:chebyshev-inequality). Theo @thm:wconv-slutsky, vế trái hội tụ theo phân phối đến $Z + \frac{c}{\sqrt 2}$ với $Z \sim N(0, 1)$. Kiểm định bác bỏ nếu vế trái lớn hơn $z_\alpha$. Vậy lực tiến tới
$$ P \Big( Z > z_\alpha - \frac{c}{\sqrt 2} \Big) = \Phi \Big( \frac{c}{\sqrt 2} - z_\alpha \Big) . $$
Dưới $H_0$, hai số hạng cuối không có mặt, và kích thước tiến tới $P(Z > z_\alpha) = \alpha$.

Với $\alpha = 0.05$ và $c = 3$, giới hạn là $0.683$. Mỗi hiệu ứng đều quá nhỏ để giá trị lớn nhất cho thấy, nhưng gộp lại thì có thể nhận ra chúng.
:::

::: solution exr:mltp-criticism
Đặt $L = \ln m$. Quy ước giá trị lớn nhất trên tập chỉ số rỗng là $0$. Với $H_0$, ta phải xét mọi ngưỡng cùng lúc, còn trong trường hợp kia, ta chỉ cần một ngưỡng tốt.

*Dưới $H_0$.* Các giá trị p độc lập và có phân phối đều. Với $0 \le t \le \frac12$, đặt
$$ Y(t) = \frac{N(t) - m t}{1 - t} = m - \frac{m - N(t)}{1 - t} , $$
và cho $\mathcal{F}_t$ là σ-đại số sinh bởi mọi $\min(p_i, t)$ và mọi biến cố $\{p_i \le t\}$. Khi biết $\mathcal{F}_t$, mỗi giá trị p lớn hơn $t$ có phân phối đều trên $(t, 1)$. Vì vậy với $t < t'$, số trung bình các giá trị p lớn hơn $t'$ là $(m - N(t)) \frac{1 - t'}{1 - t}$. Vậy $Y$ là một martingale. Mômen bậc hai của nó là
$$ E \, Y(t)^2 = \frac{m t (1 - t)}{(1 - t)^2} = \frac{m t}{1 - t} . $$

Cho $i$ là một chỉ số trong @eq:mltp-criticism và $t = p_{(i)}$. Khi đó $i \le N(t)$, và số hạng ứng với $i$ không vượt quá
$$ \frac{N(t) - m t}{\sqrt{m t (1 - t)}} = \frac{\sqrt{1 - t} \; Y(t)}{\sqrt{m t}} \le \frac{\lvert Y(t) \rvert}{\sqrt{m t}} . $$
Với xác suất không vượt quá $m \cdot \frac{1}{m L} = \frac1L$, có ít nhất một giá trị p nhỏ hơn $\frac{1}{m L}$. Nếu không, mọi ngưỡng $t$ cần xét đều thuộc $[\frac{1}{m L}, \frac12]$. Ta phủ khoảng này bằng các khối $[s, 2s]$ với $2 s = 2^{-k}$, $k = 1, \ldots, K$, trong đó $K$ là số nhỏ nhất thỏa mãn $2^{-K - 1} \le \frac{1}{m L}$. Khi đó $K \le 1 + \log_2(m L)$, và số này không vượt quá $3 L$ khi $m$ lớn.

Xét một khối. Nếu cận vừa nêu lớn hơn $L$ với một $t \in [s, 2 s]$ nào đó, thì $\lvert Y(t) \rvert > L \sqrt{m s}$ với $t$ này. Quá trình $Y^2$ là một martingale dưới. Theo @thm:mart-doob-maximal trên các lưới hữu hạn trong $[s, 2s]$ có chứa $2 s$, và theo tính liên tục phải của $Y$, xác suất của điều này không vượt quá
$$ \frac{E \, Y(2 s)^2}{L^2 m s} = \frac{2}{(1 - 2 s) L^2} \le \frac{4}{L^2} . $$
Kết hợp lại, ta được $P_0(\mathrm{HC}^* > L) \le \frac1L + 3 L \cdot \frac{4}{L^2} = \frac{13}{L} \to 0$.

*Dưới $H_1$: một ngưỡng.* Đặt $s = \min(4 r, 1)$, $v = \sqrt{2 s L}$ và $t = 1 - \Phi(v) < \frac12$. Vậy $N(t)$ là số các $X_i \ge v$. Giả sử $N(t) > m t$, và đặt $i = N(t) \ge 1$. Khi đó $0 < p_{(i)} \le t$. Với $b > t$, hàm $x \mapsto \frac{b - x}{\sqrt{x (1 - x)}}$ giảm trên $(0, t]$. Với $b = \frac{i}{m}$, ta được
$$ \mathrm{HC}^* \ge \frac{N(t) - m t}{\sqrt{m t (1 - t)}} \ge \frac{N(t) - m t}{\sqrt{m t}} . $$

*Độ lớn.* Với $u > 0$ cố định và $x = \sqrt{2 u L}$, ta có $1 - \Phi(x) \le \frac{\varphi_0(x)}{x}$ theo @prop:brown-gaussian-tail, và $1 - \Phi(x) \ge \varphi_0(x + 1)$ khi xét khoảng $[x, x + 1]$. Ở đây $\varphi_0(x) = \frac{m^{-u}}{\sqrt{2 \pi}}$, và $\varphi_0(x + 1) = \varphi_0(x) \, e^{-x - 1/2}$ với $\frac{x}{L} \to 0$. Vậy
$$ 1 - \Phi(\sqrt{2 u L}) = m^{-u + o(1)} . $$
Nói riêng, $t = m^{-s + o(1)}$. Đặt $d = \max(\sqrt s - \sqrt r, 0)$ và
$$ D = E_1 N(t) - m t = m^{1 - \beta} \big( \Phi(a - v) - t \big) , \qquad a - v = (\sqrt r - \sqrt s) \sqrt{2 L} . $$
Ta khẳng định rằng $\Phi(a - v) - t = m^{-d^2 + o(1)}$.

- Khi $r < 1$, ta có $d > 0$, nên $\Phi(a - v) = m^{-d^2 + o(1)}$. Ngoài ra $d < \sqrt s$, nên $t$ có cấp nhỏ hơn.
- Khi $r \ge 1$, ta có $s = 1$ và $d = 0$. Khi đó $\Phi(a - v) \ge \frac12$ và $t \to 0$.

Vậy $D = m^{A + o(1)}$ và $\frac{D}{\sqrt{m t}} = m^{B + o(1)}$ với
$$ A = 1 - \beta - d^2 , \qquad 2 B = 1 - 2 \beta + s - 2 d^2 . $$

*Cả hai số mũ đều dương.* Hàm $\rho$ là hàm tăng và $\rho(\frac34) = \frac14$.

- Cho $r < \frac14$. Khi đó $s = 4 r$ và $d^2 = r$. Từ $\rho(\beta) < r < \frac14$ ta được $\beta < \frac34$, nên $\rho(\beta) = \beta - \frac12$. Do đó $2 B = 1 - 2 \beta + 2 r > 0$, và $A = 1 - \beta - r > \frac14 - r > 0$.
- Cho $r \ge \frac14$. Khi đó $s = 1$ và $B = A = 1 - \beta - d^2$ với $d = \max(1 - \sqrt r, 0)$. Số này dương khi và chỉ khi $\sqrt r > 1 - \sqrt{1 - \beta}$. Khi $\beta > \frac34$, đây là giả thiết $r > \rho(\beta)$. Khi $\beta < \frac34$, vế phải nhỏ hơn $\frac12 \le \sqrt r$. Khi $\beta = \frac34$, vế phải là $\frac12$, và giả thiết là $r > \frac14$.

*Kết thúc.* Biến $N(t)$ là một tổng các hàm chỉ thị độc lập, nên phương sai của nó không vượt quá kỳ vọng $m t + D$ của nó. Theo @thm:chebyshev-inequality,
$$ P_1 \Big( N(t) - m t \le \frac D2 \Big) \le \frac{4 (m t + D)}{D^2} = \frac{4 m t}{D^2} + \frac4D \to 0 , $$
vì $A > 0$ và $B > 0$. Trong trường hợp còn lại, $\mathrm{HC}^* \ge \frac{D}{2 \sqrt{m t}} = m^{B + o(1)}$, và số này lớn hơn $L = \ln m$ khi $m$ lớn. Vậy kiểm định bác bỏ với xác suất tiến tới $1$.
:::

::: solution exr:mltp-factor
Trong giới hạn $m \to \infty$, tỉ phần các giá trị p không vượt quá một ngưỡng là một hàm chỉ của $Z$. Với mỗi giá trị $Z = z$, chương trình tìm ngưỡng $t$ lớn nhất mà tại đó $t$ bằng $q$ lần tỉ phần này, lấy tỉ phần các giả thuyết đúng trong các kết quả, rồi lấy tích phân theo $z$. Biến `groups` chứa ba nhóm của bài tập, mỗi nhóm với tỉ phần của nó, $\mu_i$, $b_i$ và tính đúng sai của các giả thuyết trong nhóm.

Khi đó `LimitRate(groups, 0.01, 20)` cho $0.0116$, và kết quả với số bước bằng một nửa trong tích phân trùng với kết quả này ở mọi chữ số trên. Vậy khi $m$ lớn, tỉ lệ kỳ vọng lớn hơn $0.01$, như trong Mục 9.5.

Với $m = 1000$, các nhóm có $960$, $10$ và $30$ kiểm định. Hàm `SimulateFactor` với $20000$ nghiên cứu và hạt giống $1$ cho tỉ lệ kỳ vọng $0.0100$ với sai số chuẩn $0.0003$. Vậy với $m = 1000$, không nhìn thấy phần vượt quá nào. Mô phỏng này không mâu thuẫn với định lý, vì định lý nói về $m$ lớn.
:::

::: solution exr:mltp-lean
Nếu `I₀` rỗng thì biến cố cũng rỗng. Trong trường hợp còn lại, biến cố nằm trong `φ I₀`, vì điều kiện đúng với `I = I₀`.

```lean
example {Ω ι : Type*} [MeasurableSpace Ω] (P : MeasureTheory.Measure Ω)
    (α : ENNReal) (I₀ : Finset ι) (φ : Finset ι → Set Ω)
    (h : I₀.Nonempty → P (φ I₀) ≤ α) :
    P {ω | ∃ i ∈ I₀, ∀ I : Finset ι, i ∈ I → ω ∈ φ I} ≤ α := by
  rcases I₀.eq_empty_or_nonempty with h₀ | h₀
  · simp [h₀]
  · refine (MeasureTheory.measure_mono ?_).trans (h h₀)
    rintro ω ⟨i, hi, hφ⟩
    exact hφ I₀ hi
```
:::
