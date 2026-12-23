---
title: "Tương phản và so sánh bội"
source: content/P2-statistics/11-analysis-of-variance/04-anova-contrasts.md
source_hash: "0dcb89aa"
translator: agent
reviewed_by: ""
---

Kiểm định $F$ nói rằng các loại phân bón khác nhau, nhưng không nói những loại nào. Bốn loại phân bón của Lan được tạo từ hai thành phần: A không có thành phần nào, B có nitơ, C có kali, và D có cả hai. Cô muốn biết hiệu ứng của nitơ, hiệu ứng của kali, và sáu hiệu giữa các cặp. Mỗi đại lượng này là một tổ hợp tuyến tính của các trung bình nhóm.

## Tương phản

::: definition def:anova-contrast (Tương phản)
Một **tương phản** của các trung bình nhóm là $\psi = \sum_i c_i\mu_i$ với $\sum_i c_i = 0$. Ước lượng của nó là $\hat\psi = \sum_i c_i\overline{Y}_{i\cdot}$.
:::

::: lean def:anova-contrast
:::

Vì $\sum_i c_i = 0$, một tương phản không phụ thuộc vào $\mu$: $\psi = \sum_i c_i\alpha_i$. Hiệu $\mu_2 - \mu_1$ là một tương phản với $c = (-1, 1, 0, 0)$, và hiệu ứng của nitơ, $\frac12(\mu_B + \mu_D) - \frac12(\mu_A + \mu_C)$, cũng vậy. Các trung bình nhóm độc lập với các phương sai $\frac{\sigma^2}{n_i}$, nên $\hat\psi$ không chệch với phương sai $\sigma^2\sum_i \frac{c_i^2}{n_i}$.

::: proposition prop:anova-contrast-interval (Một khoảng cho một tương phản)
Dưới mô hình của @def:anova-one-way-model, với $s^2 = \operatorname{MSW}$,
$$ T = \frac{\hat\psi - \psi}{s\sqrt{\sum_i c_i^2/n_i}} \sim t(N - k) , $$
và $\hat\psi \pm t_{N-k,\alpha/2}\, s\sqrt{\sum_i c_i^2/n_i}$ là một khoảng tin cậy cho $\psi$ với mức $1 - \alpha$.
:::

::: proof
$\hat\psi$ là một hàm tuyến tính của các trung bình nhóm chuẩn, nên $U = \frac{\hat\psi - \psi}{\sigma\sqrt{\sum_i c_i^2/n_i}} \sim \mathcal{N}(0, 1)$. Theo @thm:anova-f-null, $V = \frac{(N - k)s^2}{\sigma^2} \sim \chi^2(N - k)$ và $V$ độc lập với các trung bình nhóm, do đó độc lập với $U$. Khi đó $T = \frac{U}{\sqrt{V/(N - k)}}$ có phân phối $t(N - k)$ của @def:sdist-t.
:::

::: lean prop:anova-contrast-interval
:::

## Các tương phản trực giao

Hai tương phản $c$ và $d$ trực giao khi $\sum_i \frac{c_id_i}{n_i} = 0$. Với các nhóm có cỡ bằng nhau, đây là tính trực giao thông thường của $c$ và $d$.

::: proposition prop:anova-orthogonal-contrasts (Các tương phản trực giao tách tổng bình phương)
Dưới mô hình chuẩn:

1. ước lượng của hai tương phản trực giao là độc lập;
2. nếu $c^{(1)}, \ldots, c^{(k-1)}$ là các tương phản đôi một trực giao, thì $\operatorname{SSB} = \sum_{l=1}^{k-1} \operatorname{SS}_l$, với $\operatorname{SS}_l = \frac{\hat\psi_l^2}{\sum_i (c^{(l)}_i)^2/n_i}$.
:::

::: proof
Với một tương phản $c$, gọi $\mathbf{v}_c$ là vectơ của $\mathbb{R}^N$ có thành phần $\frac{c_i}{n_i}$ tại mỗi vị trí của nhóm $i$. Khi đó $\hat\psi_c = \mathbf{v}_c^{\mathsf T}\mathbf{Y}$. Vectơ $\mathbf{v}_c$ không đổi trên các nhóm, nên nó nằm trong $V_T$, và $\mathbf{v}_c^{\mathsf T}\mathbf{1} = \sum_i c_i = 0$, nên nó nằm trong không gian $L$ của chứng minh @thm:anova-f-null. Ngoài ra $\mathbf{v}_c^{\mathsf T}\mathbf{v}_d = \sum_i \frac{c_id_i}{n_i}$.

1. $\operatorname{Cov}(\hat\psi_c, \hat\psi_d) = \sigma^2\mathbf{v}_c^{\mathsf T}\mathbf{v}_d = 0$. Cặp này có phân phối chuẩn, nên các ước lượng độc lập (@thm:sdist-mvn-independence).
2. $\operatorname{SS}_l = \frac{(\mathbf{v}_l^{\mathsf T}\mathbf{Y})^2}{\lVert\mathbf{v}_l\rVert^2}$ là bình phương độ dài hình chiếu của $\mathbf{Y}$ lên đường thẳng của $\mathbf{v}_l$. $k - 1$ vectơ trực giao $\mathbf{v}_l$ sinh ra $L$, có số chiều $k - 1$. Vậy tổng các $\operatorname{SS}_l$ là bình phương độ dài hình chiếu lên $L$, tức là $\operatorname{SSB}$.
:::

::: lean prop:anova-orthogonal-contrasts
:::

::: example ex:anova-factorial-contrasts (Nitơ và kali)
Với $n_i = 5$ và $s^2 = 3$, lấy ba tương phản trực giao
$$ \text{nitơ: } \tfrac12(-1, 1, -1, 1), \qquad \text{kali: } \tfrac12(-1, -1, 1, 1), \qquad \text{cả hai: } \tfrac12(1, -1, -1, 1) . $$
Các ước lượng là $\hat\psi = 4$, 1 và 0 kg, mỗi ước lượng có sai số chuẩn $\sqrt{3 \cdot 1/5} = 0.775$. Các tổng bình phương là $\frac{16}{0.2} = 80$, 5 và 0, và chúng cộng lại bằng $\operatorname{SSB} = 85$. Nitơ có $t = 5.16$ với 16 bậc tự do. Kali có $t = 1.29$, và hai thành phần không tương tác. Mỗi tổng bình phương có một bậc tự do và cho một kiểm định $F$ riêng.
:::

## Nhiều tương phản cùng lúc

Mỗi khoảng của @prop:anova-contrast-interval có mức $1 - \alpha$, nhưng một họ các khoảng như vậy thì không. Ba phương pháp cho các khoảng đúng đồng thời.

*Bonferroni.* Với $m$ tương phản cố định từ trước, dùng $t_{N-k,\alpha/(2m)}$ thay cho $t_{N-k,\alpha/2}$. Theo @prop:cint-bonferroni, họ khoảng có mức ít nhất $1 - \alpha$.

*Tukey.* Với mọi $\binom{k}{2}$ hiệu các trung bình khi các nhóm có cùng cỡ $n$, dùng phân phối của khoảng biến thiên Student hóa. Gọi $Z_1, \ldots, Z_k$ độc lập có phân phối $\mathcal{N}(0, 1)$ và $V \sim \chi^2(\nu)$ độc lập với chúng. Phân phối của $Q = \frac{\max_i Z_i - \min_i Z_i}{\sqrt{V/\nu}}$ là phân phối khoảng biến thiên Student hóa với các tham số $k$ và $\nu$, và $q_{k,\nu,\alpha}$ là điểm $\alpha$ trên của nó.

::: proposition prop:anova-tukey (Các khoảng Tukey) {lean="none: phân vị của studentized range được định nghĩa bằng phân phối này; môđun không có phân phối của studentized range"}
Với $k$ nhóm, mỗi nhóm $n$ đơn vị, dưới mô hình chuẩn, với $s^2 = \operatorname{MSW}$ và $\nu = k(n - 1)$,
$$ \mathbb{P}\Big(|(\overline{Y}_{i\cdot} - \overline{Y}_{j\cdot}) - (\mu_i - \mu_j)| \le q_{k,\nu,\alpha}\frac{s}{\sqrt n} \text{ với mọi } i < j\Big) = 1 - \alpha . $$
:::

::: proof
Đặt $Z_i = \frac{\sqrt n(\overline{Y}_{i\cdot} - \mu_i)}{\sigma}$, độc lập có phân phối $\mathcal{N}(0, 1)$, và $V = \frac{\nu s^2}{\sigma^2} \sim \chi^2(\nu)$, độc lập với chúng theo @thm:anova-f-null. Số lớn nhất trong các $|Z_i - Z_j|$ là $\max_i Z_i - \min_i Z_i$. Vậy mọi bất đẳng thức đều đúng khi và chỉ khi $Q \le q_{k,\nu,\alpha}$.
:::

Phân phối của $Q$ không có dạng đóng. Hàm phân phối của nó là một tích phân kép, được các bảng và chương trình tính bằng phương pháp số. Các khoảng này là **phương pháp Tukey**. Với $k = 4$ và $\nu = 16$, $q_{4,16,0.05} = 4.046$.

*Scheffé.* Với mọi tương phản cùng lúc, kể cả những tương phản được chọn sau khi nhìn dữ liệu, có **phương pháp Scheffé**.

::: theorem thm:anova-scheffe (Các khoảng Scheffé)
Dưới mô hình chuẩn, với $s^2 = \operatorname{MSW}$ và $S^2 = (k - 1)F_{k-1,N-k,\alpha}$,
$$ \mathbb{P}\Big(|\hat\psi_c - \psi_c| \le S\, s\sqrt{\textstyle\sum_i c_i^2/n_i} \text{ với mọi tương phản } c\Big) = 1 - \alpha . $$
:::

::: proof
Đặt $D_i = \overline{Y}_{i\cdot} - \mu_i$ và $\overline{D} = \frac1N\sum_i n_iD_i$. Vì $\sum_i c_i = 0$, $\hat\psi_c - \psi_c = \sum_i c_iD_i = \sum_i \frac{c_i}{\sqrt{n_i}} \cdot \sqrt{n_i}(D_i - \overline{D})$. Theo bất đẳng thức Cauchy-Schwarz (@thm:cauchy-schwarz),
$$ (\hat\psi_c - \psi_c)^2 \le \Big(\sum_i \frac{c_i^2}{n_i}\Big) \sum_i n_i(D_i - \overline{D})^2 , $$
với dấu bằng khi $c_i = n_i(D_i - \overline{D})$, và đây là một tương phản. Vậy
$$ \max_c \frac{(\hat\psi_c - \psi_c)^2}{s^2\sum_i c_i^2/n_i} = \frac{\sum_i n_i(D_i - \overline{D})^2}{s^2} = (k - 1)F^* , $$
trong đó $F^*$ là thống kê $F$ của dữ liệu $Y_{ij} - \mu_i$. Dữ liệu này tuân theo mô hình với mọi hiệu ứng bằng 0 và có cùng $\operatorname{SSW}$. Theo @thm:anova-f-null, $F^* \sim F(k - 1, N - k)$. Mọi khoảng đều đúng khi và chỉ khi $F^* \le F_{k-1,N-k,\alpha}$.
:::

::: lean thm:anova-scheffe
:::

@fig:anova-scheffe vẽ chứng minh cho ba nhóm. Chứng minh cũng cho thấy kiểm định $F$ bác bỏ $H_0$ khi và chỉ khi có một tương phản mà khoảng Scheffé của nó không chứa 0.

::: figure fig:anova-scheffe {fig=p2-anova-scheffe width=0.6}
Cận Scheffé với $k = 3$ nhóm. Các tương phản tạo thành một mặt phẳng, và mỗi thống kê $\frac{\hat\psi_c - \psi_c}{\sigma\sqrt{\sum_i c_i^2/n_i}}$ là hình chiếu của một vectơ $\mathbf{w}$ lên phương của $c$. Mọi hình chiếu đều không vượt quá $\lVert\mathbf{w}\rVert$, và $\lVert\mathbf{w}\rVert^2$ có phân phối $\chi^2(2)$. Đường tròn bán kính $\sqrt{\chi^2_{2,0.05}} = 2.45$ chặn mọi phương cùng lúc.
:::

::: example ex:anova-lan-pairs (Sáu hiệu của Lan)
Sai số chuẩn của một hiệu là $s\sqrt{2/5} = 1.095$ kg. Nửa độ rộng của các khoảng 95 phần trăm là $t_{16,0.025} \cdot 1.095 = 2.32$ với một khoảng không hiệu chỉnh, $3.30$ với Bonferroni khi $m = 6$, $\frac{4.046}{\sqrt2} \cdot 1.095 = 3.13$ với Tukey và $\sqrt{3 \cdot 3.239} \cdot 1.095 = 3.41$ với Scheffé. Các hiệu $B - A = 4$, $D - A = 5$ và $D - C = 4$ vượt quá tất cả các số này. $B - C = 3$ chỉ có ý nghĩa khi không hiệu chỉnh (@fig:anova-contrasts).
:::

::: figure fig:anova-contrasts {fig=p2-anova-contrasts width=1}
Sáu hiệu giữa các trung bình của Lan với các khoảng 95 phần trăm: $t$ không hiệu chỉnh, Bonferroni, Tukey và Scheffé, từ trái sang phải trong mỗi nhóm. Đường thẳng đứng là 0. Với các cặp trung bình, các khoảng Tukey ngắn nhất trong ba phương pháp đồng thời.
:::

Với các cặp trung bình, phương pháp Tukey tốt nhất trong ba phương pháp. Bonferroni thắng khi có ít tương phản cố định từ trước. Scheffé trả giá cho tính tổng quát của nó, nhưng đó là phương pháp duy nhất trong ba phương pháp cho phép các tương phản được chọn sau khi nhìn dữ liệu.

::: example ex:anova-lan-holm (Thủ tục Holm trên sáu cặp)
Nếu Lan muốn các kiểm định chứ không phải các khoảng, [[holm-procedure|thủ tục Holm]] của @alg:hyt-holm bác bỏ nhiều hơn Bonferroni và giữ được mức theo họ. Sáu thống kê $t$ với 16 bậc tự do có các giá trị p hai phía 0.0003 với $D - A$, 0.0022 với $B - A$ và $D - C$, 0.015 với $B - C$, và 0.37 với $C - A$ và $D - B$. Thủ tục Holm so sánh chúng theo thứ tự với $\frac{0.05}{6}$, $\frac{0.05}{5}$, $\frac{0.05}{4}$, $\frac{0.05}{3}$ và $\frac{0.05}{2}$. Bốn giá trị đầu nằm dưới các ngưỡng của chúng, và $0.37 > 0.025$ dừng thủ tục. Vậy thủ tục Holm cũng tìm ra $B - C$, điều mà các khoảng của @ex:anova-lan-pairs bỏ sót. Cái giá là thủ tục Holm không cho khoảng nào cho từng hiệu.
:::

::: pitfall pit:anova-data-snooping (Các tương phản được chọn sau khi nhìn dữ liệu)
Lan thấy $B$ và $D$ cao và kiểm định $\frac12(\mu_B + \mu_D) - \frac12(\mu_A + \mu_C)$ bằng một khoảng $t$ thông thường. Tương phản này được chọn vì nó lớn, nên khoảng của nó có xác suất phủ thấp hơn mức đã nêu. Với một tương phản tìm ra từ dữ liệu, hãy dùng khoảng Scheffé.
:::

::: check chk:anova-contrasts
1. $c = (1, 1, -2)$ có phải là một tương phản không? Nó có trực giao với $(1, -1, 0)$ khi $n_1 = n_2 = n_3$ không?
2. Với $k = 3$, $n_i = 4$ và $s^2 = 2$, tìm sai số chuẩn của $\hat\mu_1 - \hat\mu_2$.
3. Với $k = 4$ và $N - k = 16$, hệ số nhân nào lớn hơn: $t_{16,0.05/12} = 3.008$ hay $\sqrt{3F_{3,16,0.05}} = 3.117$? Phương pháp nào dùng nó?
:::
