---
title: Khoảng tin cậy bootstrap
source: content/P2-statistics/09-bootstrap/04-boot-intervals.md
source_hash: "e321bc11"
translator: agent
reviewed_by: ""
---

P1 đã xây dựng một [[confidence-interval|khoảng tin cậy]] cho trung bình từ định lý giới hạn trung tâm (@def:confidence-interval), và Chương 5 xây dựng các khoảng chính xác cho mẫu chuẩn từ một [[statistical-pivot|đại lượng trục]], chẳng hạn [[t-interval|khoảng t]] (@thm:cint-t-interval). Bootstrap cho khoảng tin cậy với mọi thống kê, từ các phân vị của các bản lặp của nó. Có nhiều cách làm, và chúng khác nhau khi phân phối bootstrap bị lệch. Mục này trình bày bốn cách và so sánh xác suất phủ của chúng.

Trong suốt mục này, $\hat\theta_1^*, \dots, \hat\theta_B^*$ là các bản lặp, $1 - \alpha$ là mức, và $q_p^*$ là [[sample-quantile|phân vị mẫu]] bậc $p$ của các bản lặp (@def:desc-sample-quantile): bản lặp thứ $\lceil pB \rceil$ theo thứ tự tăng dần.

## Bốn khoảng tin cậy

Khoảng chuẩn chỉ dùng sai số chuẩn: $\hat\theta \pm z_{\alpha/2} \, \widehat{\operatorname{se}}_{\mathrm{boot}}$, với $z_{0.025} = 1.96$. Nó giả thiết $\hat\theta$ gần chuẩn, và bỏ qua hình dạng của phân phối bootstrap.

::: definition def:boot-percentile (Khoảng phân vị)
**Khoảng phân vị bootstrap** mức $1 - \alpha$ là $\big[ q_{\alpha/2}^*, \; q_{1 - \alpha/2}^* \big]$.
:::

::: lean def:boot-percentile
:::

Khoảng phân vị đọc câu trả lời trực tiếp từ biểu đồ tần số ghép nhóm. Khoảng cơ bản thì bắt đầu từ sai số. Bootstrap xấp xỉ phân phối của $\hat\theta - \theta$ bằng phân phối của $\hat\theta^* - \hat\theta$, có các phân vị là $q_p^* - \hat\theta$. Khi đó
$$ P\big( q_{\alpha/2}^* - \hat\theta \le \hat\theta - \theta \le q_{1-\alpha/2}^* - \hat\theta \big) \approx 1 - \alpha , $$
và giải theo $\theta$ cho khoảng cơ bản $\big[ 2\hat\theta - q_{1-\alpha/2}^*, \; 2\hat\theta - q_{\alpha/2}^* \big]$. Đó là khoảng phân vị lấy đối xứng qua $\hat\theta$. Khi phân phối bootstrap có đuôi phải dài, khoảng cơ bản có nhánh trái dài.

Cách thứ tư bootstrap một sai số chuẩn hóa Student, như Student đã làm với trung bình chuẩn. Nó cần một sai số chuẩn $\widehat{\operatorname{se}}$ tính được từ mỗi mẫu, như $\frac{s}{\sqrt n}$ với trung bình.

::: definition def:boot-bootstrap-t (Khoảng bootstrap-t)
Cho $\widehat{\operatorname{se}}$ là một sai số chuẩn tính từ dữ liệu, và $\widehat{\operatorname{se}}_b^*$ là cùng công thức đó áp dụng cho mẫu lấy lại $b$. Cho $t_p^*$ là phân vị mẫu bậc $p$ của các giá trị
$$ Z_b^* = \frac{\hat\theta_b^* - \hat\theta}{\widehat{\operatorname{se}}_b^*} , \qquad b = 1, \dots, B . $$
**Khoảng bootstrap-t** mức $1 - \alpha$ là $\big[ \hat\theta - t_{1-\alpha/2}^* \, \widehat{\operatorname{se}}, \; \hat\theta - t_{\alpha/2}^* \, \widehat{\operatorname{se}} \big]$.
:::

::: lean def:boot-bootstrap-t
:::

Với trung bình, $Z^*$ là bản sao bootstrap của [[studentized-mean|trung bình chuẩn hóa Student]] (@cor:sdist-studentized-mean). Khoảng bootstrap-t thay các phân vị của phân phối t của Student bằng các phân vị tính từ dữ liệu.

::: algorithm alg:boot-percentile (Khoảng phân vị)
Đầu vào: dữ liệu $x$, một thống kê $s$, số $B$ mẫu lấy lại, mức $1 - \alpha$, và một bộ sinh có hạt giống. Đầu ra: khoảng phân vị.

1. Với $b = 1, \dots, B$, rút một mẫu lấy lại $x^{*b}$ của $x$ và đặt $\hat\theta_b^* = s(x^{*b})$.
2. Trả về các bản lặp thứ $\lceil \frac{\alpha}{2} B \rceil$ và thứ $\lceil (1 - \frac\alpha2) B \rceil$ theo thứ tự tăng dần.
:::

```go file=examples/P2/bootstrap/bootstrap.go region=percentile
t := Replicates(rng, x, stat, B)
return Quantile(t, alpha/2), Quantile(t, 1-alpha/2)
```

::: algorithm alg:boot-t (Khoảng bootstrap-t)
Đầu vào: dữ liệu $x$, một thống kê $s$, một công thức sai số chuẩn $\widehat{\operatorname{se}}$, số $B$, mức $1 - \alpha$, và một bộ sinh có hạt giống. Đầu ra: khoảng bootstrap-t.

1. Tính $\hat\theta = s(x)$ và $\widehat{\operatorname{se}}(x)$.
2. Với $b = 1, \dots, B$, rút một mẫu lấy lại $x^{*b}$. Nếu $\widehat{\operatorname{se}}(x^{*b}) > 0$, ghi lại $Z_b^* = \frac{s(x^{*b}) - \hat\theta}{\widehat{\operatorname{se}}(x^{*b})}$.
3. Trả về $\hat\theta - t_{1-\alpha/2}^* \widehat{\operatorname{se}}(x)$ và $\hat\theta - t_{\alpha/2}^* \widehat{\operatorname{se}}(x)$, với các phân vị của các $Z_b^*$ đã ghi lại.
:::

```go file=examples/P2/bootstrap/bootstrap.go region=bootstrap-t
theta, s := stat(x), se(x)
z := make([]float64, 0, B)
for range B {
    xs := Resample(rng, x)
    if sb := se(xs); sb > 0 {
        z = append(z, (stat(xs)-theta)/sb)
    }
}
return theta - Quantile(z, 1-alpha/2)*s, theta - Quantile(z, alpha/2)*s
```

Một mẫu lấy lại có mọi giá trị bằng nhau thì có $\widehat{\operatorname{se}}^* = 0$. Với mười giá trị phân biệt, xác suất của nó là $10 \cdot 10^{-10}$, và đoạn mã bỏ qua nó.

::: example ex:boot-sleep-intervals (Năm khoảng tin cậy cho dữ liệu giấc ngủ)
Với trung bình của dữ liệu giấc ngủ, $B = 2000$ mẫu lấy lại (hạt giống 2026) cho $\widehat{\operatorname{se}}_{\mathrm{boot}} = 0.371$, $q_{0.025}^* = 0.96$ và $q_{0.975}^* = 2.42$. Các khoảng 95% là:

| khoảng | cận dưới | cận trên |
| --- | --- | --- |
| chuẩn, $1.58 \pm 1.96 \cdot 0.371$ | 0.85 | 2.31 |
| phân vị | 0.96 | 2.42 |
| cơ bản, $3.16 - 2.42$ và $3.16 - 0.96$ | 0.74 | 2.20 |
| bootstrap-t | 0.93 | 3.05 |
| Student, $1.58 \pm 2.262 \cdot 0.389$ | 0.70 | 2.46 |

Các phân vị bootstrap-t là $t_{0.025}^* = -3.78$ và $t_{0.975}^* = 1.67$, khác xa $\pm 2.262$ của Student. Các mẫu lấy lại không chứa giá trị 4.6 có trung bình nhỏ và $s^*$ nhỏ, nên $Z^*$ của chúng lớn và âm. Điều đó kéo dài khoảng về bên phải. @fig:boot-intervals vẽ năm khoảng trên biểu đồ tần số ghép nhóm của các bản lặp.
:::

::: figure fig:boot-intervals {fig=p2-boot-intervals width=0.68}
Biểu đồ tần số ghép nhóm của 2000 trung bình bootstrap của dữ liệu giấc ngủ và năm khoảng 95% cho trung bình: khoảng chuẩn, khoảng phân vị, khoảng cơ bản và khoảng bootstrap-t, cùng khoảng t của Student màu xám. Đường nét đứt là $\bar x = 1.58$.
:::

## Đổi tham số

Ta có thể báo cáo một tham số tỉ lệ hoặc lôgarit của nó, một hệ số tương quan hoặc phép biến đổi Fisher của nó. Một phương pháp xây dựng khoảng tin cậy không nên phụ thuộc vào lựa chọn đó. Khoảng phân vị có tính chất này.

::: proposition prop:boot-percentile-invariance (Khoảng phân vị tôn trọng các ánh xạ đơn điệu)
Cho $m$ là một hàm tăng ngặt, và ước lượng $\varphi = m(\theta)$ bằng $m(\hat\theta)$. Nếu khoảng phân vị cho $\varphi$ dùng các bản lặp $m(\hat\theta_1^*), \dots, m(\hat\theta_B^*)$ của cùng các mẫu lấy lại, thì nó bằng $\big[ m(q_{\alpha/2}^*), \; m(q_{1-\alpha/2}^*) \big]$.
:::

::: proof
Vì $m$ tăng ngặt, $\hat\theta_a^* < \hat\theta_b^*$ khi và chỉ khi $m(\hat\theta_a^*) < m(\hat\theta_b^*)$. Vậy sắp xếp các giá trị $m(\hat\theta_b^*)$ đặt chúng theo thứ tự của các $\hat\theta_b^*$, và giá trị thứ $k$ theo thứ tự mới là $m$ của giá trị thứ $k$ theo thứ tự cũ. Lấy $k = \lceil \frac\alpha2 B \rceil$ và $k = \lceil (1 - \frac\alpha2) B \rceil$.
:::

::: lean prop:boot-percentile-invariance
:::

Khoảng chuẩn và khoảng cơ bản không có tính chất này, vì $m(2\hat\theta - q) \ne 2m(\hat\theta) - m(q)$ trừ khi $m$ là afin. Khoảng bootstrap-t cũng không có [@efron2016, Section 11.2]. Tính chất này giải thích khi nào khoảng phân vị hoạt động tốt. Giả sử có một hàm tăng $m$ làm cho cả $m(\hat\theta) - m(\theta)$ lẫn bản sao bootstrap $m(\hat\theta^*) - m(\hat\theta)$ của nó đều có phân phối chuẩn với trung bình 0 và cùng phương sai. Khi đó khoảng phân vị cho $m(\theta)$ là đúng, và ảnh của nó cho $\theta$ cũng vậy. Ta không cần biết $m$.

## Xác suất phủ

[[coverage-probability|Xác suất phủ]] của một khoảng bootstrap (@def:cint-coverage) chỉ xấp xỉ bằng mức của nó. Một mô phỏng cho thấy xấp xỉ này tốt đến đâu. @fig:boot-coverage rút mẫu từ phân phối mũ với trung bình 1, một phân phối lệch, và đếm xem mỗi khoảng 95% chứa 1 thường xuyên đến mức nào.

::: figure fig:boot-coverage {fig=p2-boot-coverage width=0.68}
Xác suất phủ của ba khoảng bootstrap 95% cho trung bình của một phân phối mũ, theo cỡ mẫu $n$, từ 1000 mẫu với mỗi $n$ và $B = 1000$ mẫu lấy lại với mỗi mẫu. Sai số chuẩn Monte Carlo của mỗi điểm vào khoảng 0.007.
:::

Tại $n = 5$, khoảng phân vị phủ trong 78% số mẫu và khoảng cơ bản trong 76%. Khoảng bootstrap-t phủ trong 93%, và nó luôn gần 95% với mọi $n$. Cả ba đều tốt lên khi $n$ tăng. Efron và Hastie mô tả một cải tiến của khoảng phân vị, khoảng BCa, “bias-corrected and accelerated” (hiệu chỉnh độ chệch và tăng tốc). Nó dịch chuyển và co giãn các mức phân vị bằng hai hằng số ước lượng từ dữ liệu, và sai số phủ của nó có bậc $\frac1n$ thay vì $\frac{1}{\sqrt n}$ [@efron2016, Section 11.4].

::: pitfall pit:boot-small-n (Khoảng bootstrap cho mẫu nhỏ)
Một khoảng bootstrap từ năm hoặc mười quan sát có thể phủ ít hơn nhiều so với mức danh nghĩa của nó. Phân phối bootstrap mô tả dữ liệu, và một mẫu nhỏ của một phân phối lệch hiếm khi chứa đuôi dài của nó. Hãy báo cáo phương pháp, $B$ và cỡ mẫu, và đừng đọc một khoảng phân vị từ mười điểm như một khẳng định 95%.
:::

::: check chk:boot-intervals
1. Với $B = 1000$ và $\alpha = 0.1$, những bản lặp nào theo thứ tự tăng dần cho khoảng phân vị?
2. Khoảng phân vị của một độ lệch chuẩn là $[2, 5]$. Khoảng phân vị của phương sai từ cùng các mẫu lấy lại là gì?
3. Với $\hat\theta = 10$, $q_{0.025}^* = 8$ và $q_{0.975}^* = 15$, tìm khoảng cơ bản.
:::
