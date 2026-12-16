---
title: "Bài tập"
source: content/P2-statistics/11-analysis-of-variance/exercises.md
source_hash: "e35538fa"
translator: agent
reviewed_by: ""
---

::: exercise exr:anova-table-from-summaries {level=1}
Ba lớp làm cùng một bài kiểm tra. Sĩ số là 8, 10 và 12, các điểm trung bình là 62, 70 và 66, và các phương sai mẫu là 50, 40 và 45. Điền bảng ANOVA và tìm thống kê $F$.
:::

::: exercise exr:anova-f-point {level=1}
Dùng các bảng (@sec:p2-tables) để tìm $F_{3,16,0.05}$ và $F_{2,27,0.01}$. Thống kê $F$ của @exr:anova-table-from-summaries có bác bỏ ở mức 0.05 không?
:::

::: exercise exr:anova-two-way-df {level=1}
Một thiết kế $4 \times 3$ có $n = 3$ đơn vị trong mỗi ô. Cho biết số bậc tự do của $A$, $B$, $AB$, sai số và toàn phần, và kiểm tra rằng chúng cộng lại khớp nhau.
:::

::: exercise exr:anova-decomposition-hand {level=2}
Hai nhóm có dữ liệu $1, 3$ và $4, 6, 8$. Tính $\operatorname{SST}$, $\operatorname{SSB}$ và $\operatorname{SSW}$ từ các định nghĩa của chúng, và kiểm tra @thm:anova-decomposition.
:::

::: exercise exr:anova-f-equals-t2 {level=2}
Với dữ liệu của @exr:anova-decomposition-hand, tính thống kê $t$ hai mẫu gộp và thống kê $F$, và kiểm tra rằng $F = t^2$.
:::

::: exercise exr:anova-ems {level=2}
Bốn nhóm, mỗi nhóm $n = 6$ đơn vị, có các hiệu ứng $\alpha = (-2, 0, 0, 2)$ và $\sigma = 3$. Tìm $\mathbb{E}[\operatorname{MSB}]$, $\mathbb{E}[\operatorname{MSW}]$ và tỉ số của chúng.
:::

::: exercise exr:anova-contrast-interval {level=2}
Với dữ liệu của Lan, hãy cho một khoảng 95 phần trăm cho tương phản $\mu_D - \frac13(\mu_A + \mu_B + \mu_C)$ theo @prop:anova-contrast-interval, rồi theo phương pháp Scheffé.
:::

::: exercise exr:anova-paired-block {level=2}
Năm học sinh làm một bài kiểm tra trước và sau một khóa học, với các điểm $(12, 15)$, $(10, 14)$, $(14, 15)$, $(9, 13)$ và $(11, 12)$. Tính thống kê $t$ ghép cặp, rồi bảng phân tích khối, và kiểm tra @prop:anova-paired-as-block.
:::

::: exercise exr:anova-unbalanced {level=2}
Một thiết kế $2 \times 2$ có dữ liệu các ô $(2, 2, 2)$, $(4)$ ở hàng 1 và $(4)$, $(6, 6, 6)$ ở hàng 2. Chứng tỏ rằng $\operatorname{SSA} + \operatorname{SSB} + \operatorname{SSAB} + \operatorname{SSE}$, với các công thức của @sec:anova-two-way, không bằng $\operatorname{SST}$.
:::

::: exercise exr:anova-f-null-direct {level=3}
Chứng minh @thm:anova-f-null mà không dùng phép chiếu. Chứng tỏ rằng vectơ $\big(\frac{\sqrt{n_i}(\overline{Y}_{i\cdot} - \mu)}{\sigma}\big)_i$ có phân phối $\mathcal{N}(\mathbf{0}, I_k)$ dưới $H_0$, rằng $\frac{\operatorname{SSB}}{\sigma^2}$ là bình phương khoảng cách từ nó đến một đường thẳng, và dùng @thm:sdist-normal-sample trong mỗi nhóm cho $\operatorname{SSW}$.
:::

::: exercise exr:anova-scheffe-f {level=3}
Từ chứng minh của @thm:anova-scheffe, chứng tỏ rằng kiểm định $F$ ở mức $\alpha$ bác bỏ $H_0$ khi và chỉ khi có một tương phản mà khoảng Scheffé của nó không chứa 0. Đó là tương phản nào?
:::

::: exercise exr:anova-two-way-proof {level=3}
Hoàn thành chứng minh của @thm:anova-two-way-decomposition. Kiểm tra cả sáu hệ thức trực giao của bốn phần, và tìm số chiều của mỗi không gian con trong bốn không gian con.
:::

::: exercise exr:anova-contrast-f {level=3}
Cho $c^{(1)}, \ldots, c^{(k-1)}$ là các tương phản đôi một trực giao. Chứng tỏ rằng dưới $H_0$ các $\frac{\operatorname{SS}_l}{\sigma^2}$ độc lập có phân phối $\chi^2(1)$, và $\frac{\operatorname{SS}_l}{\operatorname{MSW}} \sim F(1, N - k)$. Hãy cho một tập như vậy với $k = 3$ nhóm có cỡ bằng nhau.
:::

::: exercise exr:anova-fisher-z {level=4 source=fisher1925}
Cuốn sách năm 1925 của Fisher lập bảng cho thống kê $z = \frac12\log F$ thay cho $F$. Chứng tỏ rằng điểm $\alpha$ trên của $z$ là $\frac12\log F_{m,n,\alpha}$. Tính $z$ cho dữ liệu của Lan và điểm của $z$ với $(3, 16)$ và $\alpha = 0.05$. Vì sao Fisher có thể đã chuộng $z$ cho một bảng in?
:::

::: exercise exr:anova-scheffe-tukey {level=4 source=scheffe1953}
Scheffé so sánh phương pháp của ông với phương pháp Tukey cho các hiệu từng cặp. Với $k = 2$, chứng tỏ rằng cả hai cho khoảng của kiểm định $t$ hai mẫu. Với $k = 4$, $\nu = 16$ và $\alpha = 0.05$, so sánh các nửa độ rộng $\frac{q}{\sqrt2}$ và $\sqrt{3F}$ cho một hiệu của hai trung bình, với $q_{4,16,0.05} = 4.046$.
:::

::: exercise exr:anova-tukey-gaps {level=4 source=tukey1949}
Năm 1949 Tukey chia các trung bình đã sắp thứ tự thành các nhóm theo các khoảng trống giữa các trung bình kề nhau. Hãy sắp thứ tự các trung bình của Lan và tìm các khoảng trống. Có khoảng trống nào lớn hơn nửa độ rộng Tukey $3.13$ của @ex:anova-lan-pairs không? Những cặp nào chênh nhau hơn $3.13$, và những tập phân bón nào không cho thấy khác biệt bên trong chúng?
:::

::: exercise exr:anova-compute {level=2 compute=true}
Với `PowerSim` của `examples/P2/anova`, hãy ước lượng lực của kiểm định $F$ 5 phần trăm với $k = 4$ nhóm, cỡ hiệu ứng $f = 0.25$ và $n = 10, 20, 30, 50$ mỗi nhóm, với 4000 lần chạy cho mỗi trường hợp. Tìm $n$ nhỏ nhất trong danh sách này có lực ít nhất 0.8, và so sánh với @fig:anova-power.
:::

## Cùng trao đổi

- Một bài báo báo cáo hai mươi kiểm định $t$ giữa các cặp chế độ ăn và tìm thấy một kiểm định với $p = 0.03$. Bạn sẽ hỏi các tác giả điều gì?
- Kiểm định tương tác trong @ex:anova-minh có $p = 0.098$. Có đúng không khi bỏ tương tác và kiểm định các hiệu ứng chính trong mô hình cộng tính?
- Lan không thể ngẫu nhiên hóa: loại phân bón cũ phải được bón cho các thửa gần đường. Phân tích phương sai còn có thể nói được gì?
