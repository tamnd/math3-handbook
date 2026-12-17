---
title: Lời giải
source: content/S22-statistics/04-normal-curve/solutions.md
source_hash: "b4306aa5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:nor-density
1. Vùng đó là một hình chữ nhật có diện tích $4 \times 0.25 = 1$. Tỉ lệ từ 1 đến 2.5 là $1.5 \times 0.25 = 0.375$.
2. Không. Diện tích dưới nó là $3 \times 0.5 = 1.5$, không phải 1.
3. Đường cong đối xứng qua $x = 5$, nên trung vị là 5 phút theo @prop:nor-symmetric-median. Kiểm tra: diện tích bên trái 5 là $5 \times 0.1 = 0.5$.
:::

::: answer chk:nor-standard
1. $\varphi(2) = \frac{e^{-2}}{\sqrt{2\pi}} \approx \frac{0.1353}{2.5066} \approx 0.0540$.
2. $\varphi(-0.7) = \varphi(0.7)$ theo tính đối xứng, và $\varphi(0.7) > \varphi(0.9)$ vì $\varphi$ giảm với $z \ge 0$. Vậy $\varphi(-0.7)$ lớn hơn.
3. Không. Giá trị lớn nhất của $\varphi$ là $\varphi(0) \approx 0.3989$, nhỏ hơn 0.5.
:::

::: answer chk:nor-areas
1. Bên trái $-0.4$: $1 - \Phi(0.4) = 1 - 0.6554 = 0.3446$. Bên phải $-0.4$: $1 - 0.3446 = 0.6554$. Giữa $-0.4$ và $1.1$: $0.8643 - 0.3446 = 0.5197$.
2. $2\big(1 - \Phi(2.5)\big) = 2 \times 0.0062 = 0.0124$.
3. Theo @prop:nor-rules, phần 3, $\Phi(-0.3) = 1 - \Phi(0.3)$. Lý do là phép đối xứng qua trục $y$: nó biến diện tích bên trái $-0.3$ thành diện tích bên phải $0.3$.
:::

::: answer chk:nor-any
1. $184 = 170 + 2 \times 7$, cao hơn trung bình hai độ lệch chuẩn. Khoảng 95% nằm trong phạm vi hai độ lệch chuẩn, và 5% còn lại chia đều cho hai đuôi. Vậy khoảng 2.5% cao hơn 184 cm.
2. Hai đầu có $z = \frac{163 - 170}{7} = -1$ và $z = \frac{180.5 - 170}{7} = 1.5$. Tỉ lệ là $\Phi(1.5) - \Phi(-1) = 0.9332 - 0.1587 = 0.7745$.
3. Chiều cao của một đường cong mật độ không phải là một tỉ lệ. Đường cong với $\sigma = 0.5$ hẹp bằng một nửa đường cong chuẩn tắc và cao gấp đôi, nên diện tích của nó vẫn bằng 1.
:::

::: answer chk:nor-data
1. “Nhiều nhất 90” là diện tích bên trái 90.5, với $z = \frac{90.5 - 100}{9.13} \approx -1.04$. Bảng cho $\Phi(1.04) \approx 0.851$, nên xác suất khoảng $1 - 0.851 = 0.149$. Máy tính cho giá trị chính xác 0.1487.
2. Giá trị 100 có $z = \frac{100 - 85}{12} = 1.25$. Đường cong chuẩn đặt $1 - \Phi(1.25) = 0.1056$ diện tích của nó trên 100, nơi không thể có điểm nào. Vậy biểu đồ tần số ghép nhóm không gần chuẩn; nó có một đuôi dài về bên trái.
3. Một số đếm có xác suất dương tại mỗi số tự nhiên, và cột của nó phủ nửa đơn vị về mỗi phía. Với một đường cong mật độ, một số riêng lẻ có diện tích 0, nên không có gì phải hiệu chỉnh.
:::

## Bài tập

::: solution exr:nor-density-check
(a) Có: diện tích là $5 \times 0.2 = 1$. (b) Không: diện tích là $3 \times 0.5 = 1.5$. (c) Có: $f \ge 0$, và vùng đó là một tam giác có đáy 2 và chiều cao 1, có diện tích 1. (d) Không: vùng đó là một tam giác có diện tích $\frac12 \times 1 \times 1 = \frac12$.
:::

::: solution exr:nor-uniform
(a) $4 \times \frac18 = 0.5$. (b) $1 \times \frac18 = 0.125$. (c) 0, theo @prop:nor-point. (d) Đường cong đối xứng qua 4, nên trung vị là 4.
:::

::: solution exr:nor-table
(a) $0.7257$. (b) $1 - 0.9192 = 0.0808$. (c) $1 - 0.9893 = 0.0107$. (d) $0.6915 - 0.1587 = 0.5328$. (e) $0.9332 - 0.6915 = 0.2417$. (f) $2(1 - 0.9641) = 0.0718$.
:::

::: solution exr:nor-phi-values
(a) $\varphi(0.5) \approx 0.3521$ và $\varphi(-2.5) = \varphi(2.5) \approx 0.0175$.

(b) Theo phần 2 của @thm:nor-shape, $\varphi(-0.2) = \varphi(0.2)$ và $\varphi(-1) = \varphi(1)$. Theo phần 3, $\varphi$ giảm với $z \ge 0$, và $0.2 < 0.3 < 1$. Vậy $\varphi(-0.2) > \varphi(0.3) > \varphi(-1)$.
:::

::: solution exr:nor-test-scores
(a) $130 = 100 + 2 \times 15$, nên khoảng $\frac{5\%}{2} = 2.5\%$. (b) Từ $\mu - \sigma$ đến $\mu + \sigma$: khoảng 68%. (c) $70 = 100 - 2 \times 15$: khoảng 2.5%. (d) Từ $\mu$ đến $\mu + 3\sigma$: một nửa của 99.7%, khoảng 49.85%.
:::

::: solution exr:nor-apples
(a) $z = \frac{120 - 150}{20} = -1.5$, và $\Phi(-1.5) = 1 - 0.9332 = 0.0668$. (b) $z = -0.5$ và $z = 1.5$, và $0.9332 - (1 - 0.6915) = 0.6247$. (c) $z = 2.5$, và $1 - 0.9938 = 0.0062$.
:::

::: solution exr:nor-triangle-median
(a) $f(x) \ge 0$ trên $[0, 2]$, và vùng dưới đồ thị là một tam giác có đáy 2 và chiều cao $f(0) = 1$. Diện tích của nó là $\frac12 \times 2 \times 1 = 1$.

(b) Vùng bên trái $t$ là một hình thang có hai cạnh song song $f(0) = 1$ và $f(t) = 1 - \frac{t}{2}$ và chiều rộng $t$. Diện tích của nó là $\frac{t}{2}\left(1 + 1 - \frac{t}{2}\right) = t - \frac{t^2}{4}$.

(c) Giải $t - \frac{t^2}{4} = \frac12$, tức là $t^2 - 4t + 2 = 0$. Các nghiệm là $2 \pm \sqrt{2}$, và chỉ $2 - \sqrt{2} \approx 0.586$ nằm trong $[0, 2]$. Trung vị nằm bên trái 1, vì đường cong cao hơn ở bên trái: phần lớn diện tích nằm ở đó.
:::

::: solution exr:nor-coin-400
Lấy diện tích từ 189.5 đến 210.5. Hai đầu có $z = \pm\frac{10.5}{10} = \pm 1.05$, nên ước lượng là $2 \times 0.8531 - 1 = 0.7062$. Nó khác giá trị chính xác 0.0001.
:::

::: solution exr:nor-same-for-all
(a) Giá trị $\mu + \sigma$ có $z = 1$ với mọi $\mu$ và $\sigma$. Theo @thm:nor-any, tỉ lệ trên nó là $1 - \Phi(1) = 0.1587$ trong mọi trường hợp.

(b) Hai đầu có $z = -0.5$ và $z = 2$, nên tỉ lệ là $\Phi(2) - \Phi(-0.5) = 0.9772 - 0.3085 = 0.6687$.
:::

::: solution exr:nor-check-list
(a) Các độ lệch so với 20 là $-8, -5, -4, -2, -1, 0, 1, 2, 4, 13$. Các bình phương của chúng có tổng $64 + 25 + 16 + 4 + 1 + 0 + 1 + 4 + 16 + 169 = 300$. Vậy $\sigma^2 = \frac{300}{10} = 30$ và $\sigma = \sqrt{30} \approx 5.48$.

(b) Trong phạm vi một độ lệch chuẩn, từ 14.52 đến 25.48, có 8 giá trị từ 15 đến 24: 80%. Trong phạm vi hai, từ 9.05 đến 30.95, có 9 giá trị: 90%. Quy tắc dự đoán 68% và 95%.

(c) Với 10 giá trị, một giá trị làm thay đổi phần trăm 10 đơn vị, nên phép so sánh cho biết rất ít. Giá trị 33 nằm xa các giá trị khác, và chín giá trị còn lại gần đối xứng quanh 19.5. Ta không thể quyết định; ta cần thêm dữ liệu.
:::

::: solution exr:nor-rule-reverse
Khoảng đó là $\mu \pm 2\sigma$, nên $\mu = \frac{40 + 80}{2} = 60$ và $4\sigma = 40$, $\sigma = 10$. Giá trị 70 là $\mu + \sigma$, nên tỉ lệ trên nó khoảng $\frac{100\% - 68\%}{2} = 16\%$.
:::

::: solution exr:nor-two-machines
(a) Với A, $z = \frac{990 - 1000}{8} = -1.25$. Với B, $z = \frac{990 - 1005}{12} = -1.25$. Cả hai đều đóng $1 - \Phi(1.25) = 0.1056$ số túi dưới 990 g, cùng một tỉ lệ.

(b) Với A, $z = \frac{20}{8} = 2.5$ và tỉ lệ là $1 - 0.9938 = 0.0062$. Với B, $z = \frac{15}{12} = 1.25$ và tỉ lệ là 0.1056. Máy B đóng nhiều túi nặng hơn hẳn.
:::

::: solution exr:nor-set-mean
2.5% thấp nhất nằm dưới $z = -1.96$, vì $\Phi(-1.96) = 1 - 0.975 = 0.025$. Vậy ta cần $\frac{1000 - \mu}{8} = -1.96$, suy ra $\mu = 1000 + 1.96 \times 8 = 1015.68$. Hãy đặt trung bình khoảng 1016 g.
:::

::: solution exr:nor-small-sigma
(a) Theo @thm:nor-any, phần 2, đỉnh có chiều cao $\frac{1}{\sigma\sqrt{2\pi}}$. Nó lớn hơn 1 khi và chỉ khi $\sigma\sqrt{2\pi} < 1$, tức là khi $\sigma < \frac{1}{\sqrt{2\pi}} \approx 0.399$.

(b) Đường cong là đường cong chuẩn tắc bị nén theo chiều rộng với hệ số $\sigma$ và kéo giãn theo chiều cao với hệ số $\frac{1}{\sigma}$. Mỗi hình chữ nhật mỏng dưới nó giữ nguyên diện tích, nên tổng diện tích vẫn bằng 1 (@thm:nor-any, phần 3).
:::

::: solution exr:nor-ten-coins
(a) $P(X \le 3) = \frac{\binom{10}{0} + \binom{10}{1} + \binom{10}{2} + \binom{10}{3}}{2^{10}} = \frac{1 + 10 + 45 + 120}{1024} = \frac{176}{1024} \approx 0.1719$.

(b) Lấy diện tích bên trái 3.5, với $z = \frac{3.5 - 5}{\sqrt{2.5}} \approx -0.95$. Ước lượng là $0.1711$.

(c) Với $p = \frac12$, phân phối nhị thức đối xứng qua $\frac{n}{2}$, vì $\binom{n}{k} = \binom{n}{n - k}$, và đường cong chuẩn cũng vậy. Độ lệch ở @pit:nor-small-p đến từ một xác suất $p$ xa $\frac12$, và khi đó cần nhiều phép thử hơn rất nhiều.
:::

::: hint exr:nor-rectangles
Các trung điểm là 0.1, 0.3, 0.5, 0.7 và 0.9, và chiều cao tại đó khoảng 0.3970, 0.3814, 0.3521, 0.3123 và 0.2661. Nhân tổng của chúng với 0.2. Bạn sẽ được khoảng 0.3418, gần với $0.8413 - 0.5 = 0.3413$.
:::

::: hint exr:nor-mirror-general
Làm theo chứng minh của @prop:nor-symmetric-median. Phép đối xứng qua đường thẳng $x = c$ biến vùng bên trái $c - t$ thành vùng bên phải $c + t$. Với (b), lấy tổng diện tích 1 trừ đi hai đuôi.
:::

::: hint exr:nor-chebyshev
Viết $n\sigma^2 = \sum_{i=1}^{n} (x_i - \bar{x})^2$. Bỏ đi các số hạng của các giá trị nằm trong phạm vi $2\sigma$ quanh trung bình; chúng không âm. Mỗi số hạng trong $m$ số hạng còn lại lớn hơn $(2\sigma)^2 = 4\sigma^2$.
:::

::: hint exr:nor-galton-board
(a) $X$ có phân phối nhị thức với $n = 10$ và $p = \frac12$, nên $P(X = k) = \binom{10}{k} 2^{-10}$, và $\binom{10}{k} = \binom{10}{10 - k}$. (b) Dùng $\binom{n}{k + 1} = \binom{n}{k} \cdot \frac{n - k}{k + 1}$. Tỉ số lớn hơn 1 khi và chỉ khi $k < 4.5$. (c) $P(X = 5) = \frac{252}{1024} \approx 0.2461$, và diện tích dưới đường cong chuẩn từ 4.5 đến 5.5 khoảng 0.2482. $P(X \le 2) = \frac{56}{1024} \approx 0.0547$, và diện tích dưới đường cong chuẩn bên trái 2.5 khoảng 0.0569.
:::
