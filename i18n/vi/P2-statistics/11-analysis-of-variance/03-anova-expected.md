---
title: "Kỳ vọng của các bình phương trung bình và lực"
source: content/P2-statistics/11-analysis-of-variance/03-anova-expected.md
source_hash: "e19e3336"
translator: agent
reviewed_by: ""
---

Dưới $H_0$, hai bình phương trung bình ước lượng cùng một $\sigma^2$, và $F$ gần 1. Khi các trung bình khác nhau, $\operatorname{MSB}$ tăng lên. Mục này tính nó tăng bao nhiêu, và biến câu trả lời thành lực của kiểm định.

## Kỳ vọng của các bình phương trung bình

::: theorem thm:anova-expected-mean-squares (Kỳ vọng của các bình phương trung bình)
Giả sử $Y_{ij} = \mu + \alpha_i + \varepsilon_{ij}$ với $\sum_i n_i\alpha_i = 0$ và các sai số không tương quan có kỳ vọng 0 và phương sai $\sigma^2$. Khi đó
$$ \mathbb{E}[\operatorname{MSW}] = \sigma^2 , \qquad \mathbb{E}[\operatorname{MSB}] = \sigma^2 + \frac{1}{k - 1}\sum_{i=1}^k n_i\alpha_i^2 . $$
:::

::: proof
Gọi $P$ là một ma trận chiếu hạng $r$ và $\mathbf{Y} = \boldsymbol{\mu} + \boldsymbol{\varepsilon}$ với $\mathbb{E}[\boldsymbol{\varepsilon}] = \mathbf{0}$ và hiệp phương sai $\sigma^2 I$. Vì $P$ đối xứng với $P^2 = P$,
$$ \mathbb{E}\lVert P\mathbf{Y} \rVert^2 = \lVert P\boldsymbol{\mu} \rVert^2 + 2\boldsymbol{\mu}^{\mathsf T}P\,\mathbb{E}[\boldsymbol{\varepsilon}] + \mathbb{E}[\boldsymbol{\varepsilon}^{\mathsf T}P\boldsymbol{\varepsilon}] = \lVert P\boldsymbol{\mu} \rVert^2 + \sigma^2 \operatorname{tr} P , $$
bởi vì $\mathbb{E}[\boldsymbol{\varepsilon}^{\mathsf T}P\boldsymbol{\varepsilon}] = \sum_{a,b} P_{ab}\mathbb{E}[\varepsilon_a\varepsilon_b] = \sigma^2\sum_a P_{aa}$, và $\operatorname{tr} P = r$. Dùng các phép chiếu trong chứng minh của @thm:anova-f-null. Với $P = I - P_T$, $P\boldsymbol{\mu} = \mathbf{0}$ và $r = N - k$, nên $\mathbb{E}[\operatorname{SSW}] = (N - k)\sigma^2$. Với $P = P_T - P_0$, $P\boldsymbol{\mu}$ lặp lại $\mu_i - \mu = \alpha_i$ tại $n_i$ vị trí của nhóm $i$, vì $\mu$ là trung bình có trọng số của các $\mu_i$. Vậy $\lVert P\boldsymbol{\mu} \rVert^2 = \sum_i n_i\alpha_i^2$, $r = k - 1$, và công thức cho $\operatorname{MSB}$ được suy ra.
:::

::: lean thm:anova-expected-mean-squares
:::

Định lý không cần tính chuẩn. Nó nói rằng $\operatorname{MSB}$ ước lượng $\sigma^2$ cộng với một số đo độ phân tán của các hiệu ứng, với các trọng số $n_i$. Đây là lý do các giá trị lớn của $F$ là bằng chứng chống lại $H_0$, và cũng là lý do của miền bác bỏ một phía.

::: example ex:anova-ems (Một thí nghiệm được lập kế hoạch)
Kenji lên kế hoạch cho bốn nhóm, mỗi nhóm 10 cây con. Anh dự kiến các hiệu ứng $(-1.5, -0.5, 0.5, 1.5)$ cm và $\sigma = 2.8$ cm. Khi đó $\mathbb{E}[\operatorname{MSB}] = 7.84 + \frac{10 \cdot 5}{3} = 24.5$, so với $\mathbb{E}[\operatorname{MSW}] = 7.84$. Tỉ số của hai kỳ vọng là 3.1, gần điểm 5 phần trăm $F_{3,36,0.05} = 2.866$, nên kiểm định sẽ thường bỏ sót các hiệu ứng.
:::

## Hiệu ứng cố định và hiệu ứng ngẫu nhiên

Trong mô hình cho đến giờ, các hiệu ứng $\alpha_i$ là những số cố định: Lan đã chọn bốn loại phân bón của mình, và câu hỏi là về bốn loại này. Đôi khi các nhóm là một mẫu ngẫu nhiên từ một tổng thể lớn các nhóm, chẳng hạn bốn lô hạt giống trong số rất nhiều lô mà một nhà cung cấp bán. Khi đó câu hỏi là về tổng thể các lô, không phải về bốn lô trong dữ liệu.

Mô hình hiệu ứng ngẫu nhiên lấy $Y_{ij} = \mu + A_i + \varepsilon_{ij}$, với $A_1, \dots, A_k$ độc lập có phân phối $\mathcal{N}(0, \sigma_A^2)$ và độc lập với các sai số. Với các nhóm có cùng cỡ $n$, trung bình nhóm $\overline{Y}_{i\cdot} = \mu + A_i + \overline{\varepsilon}_{i\cdot}$ có phương sai $\sigma_A^2 + \frac{\sigma^2}{n}$, và $k$ trung bình nhóm độc lập với nhau. Phương sai mẫu của các trung bình nhóm có kỳ vọng này, và $\operatorname{MSB}$ bằng $n$ lần phương sai mẫu đó. Do đó
$$ \mathbb{E}[\operatorname{MSB}] = \sigma^2 + n\sigma_A^2 , \qquad \mathbb{E}[\operatorname{MSW}] = \sigma^2 . $$
Giả thuyết không bây giờ là $\sigma_A^2 = 0$, và dưới nó tỉ số $F$ có cùng phân phối $F_{k-1,N-k}$ như trước. Kiểm định không đổi; ý nghĩa của nó thì đổi. Hiệu $\operatorname{MSB} - \operatorname{MSW}$, chia cho $n$, là một ước lượng không chệch của $\sigma_A^2$. Nó có thể âm, và đó là bằng chứng cho thấy $\sigma_A^2$ nhỏ.

::: example ex:anova-seed-lots (Phương sai giữa các lô)
Giả sử bốn nhóm của Lan đến từ bốn lô hạt giống được rút ngẫu nhiên, với $\operatorname{MSB} = 28.33$ và $\operatorname{MSW} = 3$ như trong @ex:anova-lan-table. Ước lượng của phương sai giữa các lô là $\frac{28.33 - 3}{5} = 5.07$. Tỉ phần phương sai của một thửa do lô gây ra là $\frac{5.07}{5.07 + 3} = 0.63$. Fisher gọi tỉ phần này là tương quan nội lớp, vì nó là tương quan của hai thửa cùng một lô.
:::

## Lực

Dưới giả thuyết đối, $\frac{\operatorname{SSB}}{\sigma^2}$ không còn có phân phối khi bình phương. Nó có phân phối khi bình phương không trung tâm, và $F$ có phân phối $F$ không trung tâm, với tham số không trung tâm $\lambda = \frac{1}{\sigma^2}\sum_i n_i\alpha_i^2$. Chương 12 phát triển các phân phối này. [[power-function|Lực]] của kiểm định chỉ phụ thuộc vào các hiệu ứng qua $\lambda$. Với các nhóm bằng nhau có cỡ $n$, tiện viết $\lambda = nkf^2$, với cỡ hiệu ứng
$$ f = \frac{1}{\sigma}\sqrt{\frac1k\sum_i \alpha_i^2} . $$
Lực dễ ước lượng bằng mô phỏng: rút nhiều bộ dữ liệu từ giả thuyết đối, và đếm số lần $F > F_{k-1,N-k,\alpha}$. Hàm `PowerSim` của `examples/P2/anova` làm điều này, và @fig:anova-power cho thấy kết quả.

::: figure fig:anova-power {fig=p2-anova-power width=0.8}
Lực của kiểm định $F$ ở mức 0.05 với $k = 4$ nhóm có cỡ $n = 5$, 10 và 20, theo cỡ hiệu ứng $f$. Mỗi điểm đến từ 4000 bộ dữ liệu mô phỏng với các hiệu ứng tỉ lệ với $(-3, -1, 1, 3)$. Tại $f = 0$, lực bằng mức. Tại $f = 0.4$, lực xấp xỉ 0.22, 0.50 và 0.84.
:::

Các hiệu ứng của Kenji có $f = \frac{\sqrt{1.25}}{2.8} = 0.40$. Với 10 cây con mỗi nhóm, lực của anh chỉ khoảng một nửa. Với 20 cây, nó tăng lên khoảng 0.84. Một nghiên cứu lực kiểu này nên làm trước thí nghiệm, khi cỡ các nhóm vẫn còn thay đổi được.

::: pitfall pit:anova-no-difference (Một giá trị p lớn không chứng tỏ các trung bình bằng nhau)
Một kiểm định $F$ không bác bỏ nói rằng dữ liệu tương thích với các trung bình bằng nhau. Nó không nói rằng các trung bình bằng nhau. Với 5 thửa mỗi nhóm và $f = 0.4$, kiểm định bỏ sót ba lần trong bốn. Hãy báo cáo một khoảng cho các khác biệt (@sec:anova-contrasts), khoảng này cho thấy chúng có thể lớn đến đâu.
:::

::: check chk:anova-expected
1. Ba nhóm, mỗi nhóm 6 đơn vị, có các hiệu ứng $(-2, 0, 2)$ và $\sigma = 3$. Tìm $\mathbb{E}[\operatorname{MSB}]$ và $\mathbb{E}[\operatorname{MSW}]$.
2. Tìm cỡ hiệu ứng $f$ của câu 1.
3. @thm:anova-expected-mean-squares có cần sai số chuẩn không? @thm:anova-f-null thì sao?
:::
