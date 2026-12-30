---
title: "Giải một phương trình bậc ba"
source: content/T8-diophantine-approximation/10-thue-s-unit-equations/03-dsun-solving.md
source_hash: "f698da39"
translator: agent
reviewed_by: ""
---

Trong T2, phương trình $y^2 + 26 = x^3$ dẫn đến phương trình Thue
$$ s^3 - 9st^2 - 2t^3 = 1 $$ {#eq:dsun-index-eq}
(@eq:idfn-thue). T2 dừng lại ở đó. Bây giờ ta giải trọn vẹn @eq:dsun-index-eq, với định lý Matveev được phát biểu (@thm:dbak-matveev) là sự kiện duy nhất không có chứng minh.

## Trường số

Cho $\theta$ là một nghiệm của $f = t^3 - 9t - 2$ và $K = \mathbb{Q}(\theta)$ (@eq:idfn-theta). Các nghiệm $\theta_1 = -2.88202\ldots$, $\theta_2 = -0.22346\ldots$ và $\theta_3 = 3.10548\ldots$ là số thực. Vậy $K$ hoàn toàn thực, với $r = 2$ phần tử khả nghịch cơ bản. Biệt thức của $f$ là $-4(-9)^3 - 27 \cdot 2^2 = 2808 = 2^3 \cdot 3^3 \cdot 13$. Số này không phải là số chính phương, nên trường phân rã $K'$ của $f$ có bậc $6$, và là trường thực.

*Vành các số nguyên là $\mathbb{Z}[\theta]$.* Theo @thm:nrmd-index, bình phương của chỉ số $[\mathcal{O}_K : \mathbb{Z}[\theta]]$ chia hết $2808$, nên chỉ số chia hết $6$. Chỉ số không chia hết cho $3$, vì $f(t - 1) = t^3 - 3t^2 - 6t + 6$ là một đa thức Eisenstein tại $3$ (@lem:nrmd-eisenstein). Nếu nó chia hết cho $2$, thì một trong bảy số $(a + b\theta + c\theta^2)/2$ với $a, b, c \in \{0, 1\}$, không phải tất cả bằng $0$, là số nguyên đại số. Các đa thức đặc trưng của chúng cho thấy không số nào như vậy. Do đó $\mathcal{O}_K = \mathbb{Z}[\theta]$ và $d_K = 2808$.

## Hai phần tử khả nghịch cơ bản

Một phép tìm cho các phần tử khả nghịch $\varepsilon_1 = 1 + 9\theta - 3\theta^2$ và $\varepsilon_2 = 1 + 4\theta - 2\theta^2$ có chuẩn $1$. Các vectơ lôgarit của chúng (@def:unth-log) là $v_1 = (3.90915, 0.14925, -4.05840)$ và $v_2 = (3.30101, -5.07021, 1.76919)$, với $\lvert v_1\rvert^2 = 31.774$ và $\lvert v_2\rvert^2 = 39.734$.

::: example ex:dsun-units (Các phần tử khả nghịch này là cơ bản)
Mọi phần tử khả nghịch của $K$ là $\pm\varepsilon_1^a\varepsilon_2^b$ với $a, b \in \mathbb{Z}$, và số điều chỉnh là $R_K = 20.3128560863137\ldots$.

Trước hết, một phép tìm đầy đủ liệt kê mọi phần tử khả nghịch $\varepsilon$ với $\lvert\operatorname{Log}_K(\varepsilon)\rvert^2 \leq 45$. Vì các tọa độ có tổng bằng $0$, mỗi tọa độ thỏa mãn $l_i^2 \leq \frac23 \cdot 45 = 30$, nên $\lvert\sigma_i(\varepsilon)\rvert \leq e^{\sqrt{30}} < 240$. Điều này chặn các số nguyên $x_i$ trong $\varepsilon = x_0 + x_1\theta + x_2\theta^2$, và một phép tìm trong hộp đó cho đúng mười phần tử khả nghịch: $\pm1$, $\pm\varepsilon_1^{\pm1}$ và $\pm\varepsilon_2^{\pm1}$.

Tiếp theo, gọi $\Lambda'$ là dàn của $v_1$ và $v_2$. Mọi điểm $w = sv_1 + tv_2$ của mặt phẳng $H$ có một điểm của $\Lambda'$ ở khoảng cách không quá $\frac12(\lvert v_1\rvert + \lvert v_2\rvert) = 5.97$, bằng cách làm tròn $s$ và $t$. Nếu $w \notin \Lambda'$ là vectơ của một phần tử khả nghịch, thì hiệu là vectơ của một phần tử khả nghịch có bình phương độ dài không quá $5.97^2 < 35.7$ và không có trong danh sách, mâu thuẫn. Các căn của đơn vị là $\pm1$ vì $K$ là trường thực, và $R_K$ là một định thức con cỡ $2 \times 2$ của ma trận có các hàng $v_1$, $v_2$ (@def:unth-regulator).
:::

@fig:dsun-units cho thấy dàn này.

::: figure fig:dsun-units {fig=t8-dsun-units width=0.8}
Các vectơ lôgarit của các phần tử khả nghịch $\varepsilon_1^a\varepsilon_2^b$ với $\lvert a\rvert, \lvert b\rvert \leq 3$, trong mặt phẳng $H$ vẽ theo hai tọa độ đầu. Một nghiệm của @eq:dsun-index-eq với $t \neq 0$ có một liên hợp $\beta_{i_0}$ gần $0$ và hai liên hợp có độ lớn ít nhất $1.658$. Vậy vectơ của nó nằm trong một trong ba hình quạt tô đậm. Điểm $0$ là nghiệm $(1, 0)$.
:::

## Dạng tuyến tính

Cho $(s, t)$ là một nghiệm với $t \neq 0$. Đặt $\beta_i = s - t\theta_i$, khi đó $\beta_1\beta_2\beta_3 = 1$, và $\beta = s - t\theta = \pm\varepsilon_1^a\varepsilon_2^b$ theo @ex:dsun-units. Gọi $\lvert\beta_{i_0}\rvert$ là số nhỏ nhất, và $\{i_0, j, k\} = \{1, 2, 3\}$. Ta làm theo @prop:dsun-to-logarithms với các giá trị tuyệt đối và các hằng số tường minh.

*Độ lớn.* Khoảng cách nhỏ nhất giữa hai nghiệm là $g = \lvert\theta_1 - \theta_2\rvert = 2.65856$. Vì $\lvert\beta_{i_0}\rvert \leq 1$, ta được $\lvert\beta_l\rvert \geq g\lvert t\rvert - 1 \geq 1.658$ với $l \neq i_0$. Vậy $\lvert\beta_{i_0}\rvert \leq 1/1.658^2 < 0.364$. Đặt $L = -\log\lvert\beta_{i_0}\rvert > 0$. Hai lôgarit kia dương và có tổng $L$. Vậy cả ba có giá trị tuyệt đối không quá $L$.

*Các số mũ.* Vectơ $(\log\lvert\beta_1\rvert, \log\lvert\beta_2\rvert, \log\lvert\beta_3\rvert)$ bằng $av_1 + bv_2$. Hai tọa độ và một ma trận nghịch đảo cho $\lvert a\rvert \leq \mu_aL$ và $\lvert b\rvert \leq \mu_bL$, trong đó $\mu_a = 0.249606$ và $\mu_b = 0.199794$ là các tổng theo hàng nhỏ nhất của các giá trị tuyệt đối trong ba ma trận nghịch đảo.

*Số nhỏ.* Theo @eq:dsun-gamma với $i = i_0$, số
$$ \Gamma = \delta\frac{\beta_j}{\beta_k} - 1 = \frac{(\theta_j - \theta_k)\beta_{i_0}}{(\theta_{i_0} - \theta_j)\beta_k}, \qquad \delta = \frac{\theta_{i_0} - \theta_k}{\theta_{i_0} - \theta_j}, $$
khác $0$, và $\lvert\Gamma\rvert \leq K_0e^{-L}$, trong đó $K_0 = 1.35790$ là giá trị lớn nhất của $\lvert\theta_j - \theta_k\rvert/(\lvert\theta_{i_0} - \theta_j\rvert(g - 1))$ trên sáu thứ tự của các chỉ số. Vậy $\lvert\Gamma\rvert < \frac12$. Khi đó $\delta\beta_j/\beta_k > 0$, các dấu của $\beta$ triệt tiêu nhau trong thương, và
$$ \Lambda = a\log\alpha_1 + b\log\alpha_2 + \log\alpha_3, \qquad \alpha_1 = \Bigl\lvert\frac{\sigma_j(\varepsilon_1)}{\sigma_k(\varepsilon_1)}\Bigr\rvert,\ \alpha_2 = \Bigl\lvert\frac{\sigma_j(\varepsilon_2)}{\sigma_k(\varepsilon_2)}\Bigr\rvert,\ \alpha_3 = \lvert\delta\rvert , $$ {#eq:dsun-cubic-form}
thỏa mãn $\lvert\Lambda\rvert \leq 2\lvert\Gamma\rvert < 2K_0e^{-L}$.

## Cận ban đầu

Mọi $\alpha_l$ là số dương của trường thực $K'$ có bậc $d = 6$. Với một phần tử khả nghịch $\varepsilon$ có bậc $3$, độ cao là $h(\varepsilon) = \frac16\lVert\operatorname{Log}_K(\varepsilon)\rVert_1$, và $h(\alpha_1) \leq 2h(\varepsilon_1)$ (@prop:dbak-height-rules). Vậy được phép lấy $A_1 = 2\lVert v_1\rVert_1 = 16.2336$, $A_2 = 2\lVert v_2\rVert_1 = 20.2808$ và $A_3 = 6 \cdot 2(2h(\theta) + \log2) = 25.8511$, với $h(\theta) = \frac13\log\lvert\theta_1\theta_3\rvert = 0.730554$. Chúng cũng ít nhất là $\lvert\log\alpha_l\rvert$. Đặt $B = \max(\lvert a\rvert, \lvert b\rvert, 1)$. Khi đó @thm:dbak-matveev với $n = 3$ cho
$$ \log\lvert\Gamma\rvert > -1.4 \cdot 30^6 \cdot 3^{4.5} \cdot 6^2(1 + \log6)(1 + \log B)A_1A_2A_3 = -1.22479 \cdot 10^{17}(1 + \log B) . $$
Nhưng $\log\lvert\Gamma\rvert \leq \log K_0 - L \leq \log K_0 - B/\mu$ với $\mu = \max(\mu_a, \mu_b)$. Đây là một mâu thuẫn khi $B \geq 2 \cdot 10^{18}$. Do đó $\lvert a\rvert, \lvert b\rvert < 2 \cdot 10^{18}$.

## Hai lần rút gọn

Chia @eq:dsun-cubic-form cho $\log\alpha_2$. Với $\tau = \log\alpha_1/\log\alpha_2$ và $\nu = \log\alpha_3/\log\alpha_2$, số $\lvert a\tau + b + \nu\rvert$ nhỏ hơn $2K_0e^{-\lvert a\rvert/\mu_a}/\lvert\log\alpha_2\rvert$, vì $L \geq \lvert a\rvert/\mu_a$. Đây là @eq:dbak-reduction với $n = \lvert a\rvert$ và số $\pm\tau$. Bằng cách tương tự, phép chia cho $\log\alpha_1$ chặn $\lvert b\rvert$.

Với mỗi lựa chọn trong ba lựa chọn của $i_0$ và với $a$ và $b$, chương trình lấy mẫu số đầu tiên $q > 6M$ của một phân số hội tụ của $\tau$ với $\varepsilon = \lVert\nu q\rVert - M\lVert\tau q\rVert > 0$ (@lem:dbak-reduction). Với $M = 2 \cdot 10^{18}$, các $q$ này nằm giữa $1.4 \cdot 10^{19}$ và $2.6 \cdot 10^{20}$, với $\varepsilon$ nằm giữa $0.083$ và $0.363$. Các cận mới là $\lvert a\rvert \leq 12$ và $\lvert b\rvert \leq 9$. Vòng thứ hai với $M = 12$ dùng các mẫu số $434$, $267$, $144$, $749$, $118$ và $499$, và cho $\lvert a\rvert \leq 2$ và $\lvert b\rvert \leq 1$.

::: algorithm alg:dsun-solve (Một phương trình Thue bậc ba với ba nghiệm thực) {lean="none: an algorithm with interval arithmetic, not a theorem"}
Đầu vào: một đa thức bậc ba $f$ monic bất khả quy có hệ số nguyên và ba nghiệm thực, và hai phần tử khả nghịch sinh ra các phần tử khả nghịch của $\mathbb{Z}[\theta]$ sai khác dấu. Đầu ra: mọi nghiệm nguyên của $\operatorname{N}(s - t\theta) = 1$.

1. Tính các nghiệm và các số $\mu_a$, $\mu_b$, $A_1$, $A_2$, $A_3$ bằng số học khoảng. Chọn $T_0 \geq 0$ và $K_0$ sao cho $\lvert\Gamma\rvert \leq K_0e^{-L} < \frac12$ và $L > 0$ với mọi nghiệm có $\lvert t\rvert > T_0$. Ở trên, $T_0 = 0$.
2. Giải $B/\mu < \log K_0 + C(1 + \log B)$ để được cận ban đầu $M$.
3. Với mỗi $i_0$ và với $a$ và $b$, rút gọn cận bằng @lem:dbak-reduction. Làm việc này hai lần.
4. Với mọi $(a, b)$ trong hộp cuối cùng, tính chính xác $\pm\varepsilon_1^a\varepsilon_2^b$, và giữ các số có chuẩn $1$ và không có hạng tử $\theta^2$.
5. Thêm các nghiệm với $\lvert t\rvert \leq T_0$, từ một phương trình bậc ba của $s$ cho mỗi $t$.
:::

Chương trình của chương này làm việc với các khoảng có đầu mút là các phân số chính xác với mẫu số $2^{320}$, tức là khoảng $96$ chữ số thập phân. Nó kiểm tra mọi bất đẳng thức ở trên theo các khoảng, nên phép tính là một chứng minh. @fig:dsun-pipeline cho thấy các bước.

::: figure fig:dsun-pipeline {fig=t8-dsun-pipeline width=0.9}
Các bước giải @eq:dsun-index-eq, với cận của $\max(\lvert a\rvert, \lvert b\rvert)$ sau mỗi bước.
:::

## Câu trả lời

::: proposition prop:dsun-index-equation (Nghiệm duy nhất) {lean="none: rests on the stated theorem of Matveev and on a computation with intervals"}
Giả sử @thm:dbak-matveev. Nghiệm nguyên duy nhất của $s^3 - 9st^2 - 2t^3 = 1$ là $(s, t) = (1, 0)$.
:::

::: proof
Với $t = 0$, ta cần $s^3 = 1$, nên $s = 1$. Với $t \neq 0$, cận và hai lần rút gọn cho $\lvert a\rvert \leq 2$ và $\lvert b\rvert \leq 1$. Trong $30$ số $\pm\varepsilon_1^a\varepsilon_2^b$ của hộp này, chỉ $\pm1$ không có hạng tử $\theta^2$, và chúng cho $t = 0$. Vậy không có nghiệm nào với $t \neq 0$.
:::

*Trở lại T2.* Cùng với phép tính của T2, điều này chứng minh @rem:idfn-all-solutions: các nghiệm nguyên duy nhất của $y^2 + 26 = x^3$ là $(3, \pm1)$ và $(35, \pm207)$. Chứng minh mà T2 trích dẫn dùng các đường cong eliptic [@gebelpethozimmer1998].

*Các phần tử sinh của vành các số nguyên.* Một phần tử $\alpha = c + x\theta + y\theta^2$ của $\mathcal{O}_K$ sinh ra vành, $\mathbb{Z}[\alpha] = \mathcal{O}_K$, khi chỉ số của nó là $1$ (@def:nrmd-index). Vì $\theta_1 + \theta_2 + \theta_3 = 0$, ta có $\sigma_i(\alpha) - \sigma_j(\alpha) = (\theta_i - \theta_j)(x - y\theta_k)$ với $\{i, j, k\} = \{1, 2, 3\}$. Do đó, theo @thm:nrmd-index, chỉ số của $\alpha$ là $\lvert x^3 - 9xy^2 - 2y^3\rvert$. Vậy theo @prop:dsun-index-equation, các phần tử sinh của $\mathcal{O}_K$ đúng là các số $c \pm \theta$ với $c \in \mathbb{Z}$: sai khác dấu và phép tịnh tiến, $\theta$ là phần tử sinh duy nhất.

::: check chk:dsun-solving
1. Kiểm tra rằng $\operatorname{N}(\varepsilon_2) = 1$ từ ba liên hợp $\sigma_i(\varepsilon_2) = 1 + 4\theta_i - 2\theta_i^2$.
2. Vì sao $\lvert\Gamma\rvert < \frac12$ kéo theo $\delta\beta_j/\beta_k$ dương?
3. Phép tìm cuối cùng thử bao nhiêu cặp số mũ $(a, b)$, và bao nhiêu số $\pm\varepsilon_1^a\varepsilon_2^b$?
:::
