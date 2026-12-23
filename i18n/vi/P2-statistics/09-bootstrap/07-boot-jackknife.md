---
title: Phương pháp jackknife
source: content/P2-statistics/09-bootstrap/07-boot-jackknife.md
source_hash: "f2ac792a"
translator: agent
reviewed_by: ""
---

Trước khi máy tính có thể rút hàng nghìn mẫu lấy lại, các nhà thống kê dùng một tập mẫu con nhỏ hơn: $n$ mẫu, mỗi mẫu bỏ đi một quan sát. Đó là phương pháp jackknife. Nó chỉ cần $n$ lần tính thống kê, nó khử chính xác số hạng $\frac1n$ của độ chệch, và với các thống kê trơn, nó cho một sai số chuẩn gần với sai số chuẩn bootstrap. Với trung vị thì nó thất bại.

## Các ước lượng bỏ một

::: definition def:boot-jackknife (Jackknife)
Cho $\hat\theta = s(x_1, \dots, x_n)$. Ước lượng bỏ một $\hat\theta_{(i)}$ là thống kê của $n - 1$ giá trị khi bỏ $x_i$, và $\hat\theta_{(\cdot)} = \frac1n \sum_i \hat\theta_{(i)}$ là trung bình của chúng. Các ước lượng theo **phương pháp jackknife** của độ chệch và của phương sai của $\hat\theta$ là
$$ \hat b_J = (n - 1)\big( \hat\theta_{(\cdot)} - \hat\theta \big) , \qquad v_J = \frac{n - 1}{n} \sum_{i=1}^n \big( \hat\theta_{(i)} - \hat\theta_{(\cdot)} \big)^2 . $$
Ước lượng đã hiệu chỉnh độ chệch là $\hat\theta_J = \hat\theta - \hat b_J = n\hat\theta - (n - 1)\hat\theta_{(\cdot)}$, và $\sqrt{v_J}$ là sai số chuẩn jackknife.
:::

::: lean def:boot-jackknife
:::

Các thừa số $n - 1$ trông có vẻ lạ. Các ước lượng bỏ một gần nhau hơn nhiều so với các bản sao độc lập của $\hat\theta$, vì hai ước lượng bất kỳ chung nhau $n - 2$ giá trị. Các thừa số bù lại điều đó, như hai kết quả tiếp theo cho thấy.

::: algorithm alg:boot-jackknife (Jackknife)
Đầu vào: dữ liệu $x_1, \dots, x_n$ và một thống kê $s$. Đầu ra: các ước lượng bỏ một, $\hat b_J$ và $\sqrt{v_J}$.

1. Với $i = 1, \dots, n$, đặt $\hat\theta_{(i)}$ bằng $s$ của dữ liệu khi bỏ $x_i$.
2. Tính trung bình $\hat\theta_{(\cdot)}$ và phương sai mẫu $w$ của chúng.
3. Trả về $\hat b_J = (n - 1)(\hat\theta_{(\cdot)} - s(x))$ và $\sqrt{v_J} = \sqrt{\frac{(n-1)^2}{n} w}$.
:::

```go file=examples/P2/bootstrap/bootstrap.go region=jackknife
n := len(x)
loo = make([]float64, n)
rest := make([]float64, n-1)
for i := range x {
    copy(rest, x[:i])
    copy(rest[i:], x[i+1:])
    loo[i] = stat(rest)
}
m, v := MeanVar(loo)
nf := float64(n)
bias = (nf - 1) * (m - stat(x))
se = math.Sqrt((nf - 1) * (nf - 1) / nf * v) // (n-1)/n times the sum of squares
return loo, bias, se
```

## Độ chệch

Quenouille đưa ra ước lượng jackknife của độ chệch [@quenouille1956; @efron2016, Section 10.6]. Nhiều ước lượng có độ chệch khai triển được theo lũy thừa của $\frac1n$. Phương pháp jackknife khử số hạng đầu tiên.

::: theorem thm:boot-jackknife-bias (Jackknife khử độ chệch bậc 1/n)
Giả sử với mọi cỡ mẫu $k$, thống kê $\hat\theta$ của $k$ giá trị i.i.d. có kỳ vọng $E\, \hat\theta = \theta + \frac ak + \frac{b}{k^2}$, với các hằng số $a$ và $b$. Khi đó với $n \ge 2$,
$$ E\, \hat\theta_J = \theta - \frac{b}{n(n-1)} . $$
Đặc biệt, $\hat\theta_J$ không chệch khi $b = 0$.
:::

::: proof
Mỗi $\hat\theta_{(i)}$ là thống kê của $n - 1$ giá trị i.i.d., nên $E\, \hat\theta_{(i)} = \theta + \frac{a}{n-1} + \frac{b}{(n-1)^2}$, và $E\, \hat\theta_{(\cdot)}$ có cùng giá trị đó. Khi đó
$$ E\, \hat\theta_J = n\theta + a + \frac bn - (n - 1)\theta - a - \frac{b}{n-1} = \theta + b\Big( \frac1n - \frac{1}{n-1} \Big) = \theta - \frac{b}{n(n-1)} . $$
:::

::: lean thm:boot-jackknife-bias
:::

Phương sai thế vào có $E\, \hat\sigma_n^2 = \sigma^2 - \frac{\sigma^2}{n}$ theo @prop:boot-plug-in-variance, nên $a = -\sigma^2$ và $b = 0$, và hiệu chỉnh jackknife của nó là không chệch. @exr:boot-jackknife-variance chỉ ra rằng nó chính là $S_n^2$.

## Phương sai

Tukey nhận ra rằng cùng các giá trị bỏ một ấy ước lượng được một phương sai, và đặt tên cho phương pháp là jackknife (con dao nhíp), như một công cụ thô sơ nhưng tiện dùng [@efron2016, Section 10.6]. Với trung bình, nó cho đúng câu trả lời thông thường.

::: proposition prop:boot-jackknife-mean (Jackknife của trung bình)
Với $\hat\theta = \bar x$, ước lượng jackknife của độ chệch bằng 0 và $v_J = \frac{s^2}{n}$, trong đó $s^2$ là phương sai mẫu.
:::

::: proof
Khi bỏ $x_i$, trung bình là $\hat\theta_{(i)} = \frac{n\bar x - x_i}{n - 1}$. Trung bình của các giá trị này là $\frac{n\bar x - \bar x}{n-1} = \bar x$, nên $\hat b_J = 0$. Ngoài ra $\hat\theta_{(i)} - \bar x = \frac{\bar x - x_i}{n - 1}$, nên
$$ v_J = \frac{n-1}{n} \sum_{i=1}^n \frac{(x_i - \bar x)^2}{(n-1)^2} = \frac1n \cdot \frac{1}{n-1} \sum_{i=1}^n (x_i - \bar x)^2 = \frac{s^2}{n} . $$
:::

::: lean prop:boot-jackknife-mean
:::

Với dữ liệu giấc ngủ, các trung bình bỏ một là $\frac{15.8 - x_i}{9}$, từ 1.24 đến 1.76, và sai số chuẩn jackknife là $\frac{s}{\sqrt{10}} = 0.389$. Với các thống kê trơn, như tỉ số của các trung bình hay một hệ số tương quan, sai số chuẩn jackknife và sai số chuẩn bootstrap gần nhau. Efron mô tả jackknife như một xấp xỉ tuyến tính của bootstrap [@efron1979, p. 1]. @fig:boot-jackknife cho thấy các trung bình bỏ một của dữ liệu giấc ngủ, và cả các trung vị.

::: figure fig:boot-jackknife {fig=p2-boot-jackknife width=0.68}
Các ước lượng bỏ một của dữ liệu giấc ngủ. Trên: mười trung bình, quanh đường nét đứt tại $\bar x = 1.58$; hai trong số đó trùng nhau. Dưới: mười trung vị, đều bằng 1.3.
:::

## Trung vị

@fig:boot-jackknife cho thấy vấn đề. Mọi trung vị bỏ một của dữ liệu giấc ngủ đều bằng 1.3, nên $v_J = 0$, trong khi sai số chuẩn bootstrap là 0.229. Nguyên nhân mang tính tổng quát.

::: proposition prop:boot-jackknife-median (Jackknife của trung vị) {lean="none: needs the law of the difference of two order statistics of a uniform sample; Mathlib does not have it"}
Cho $n = 2m$, cho $\hat\theta$ là trung vị, và cho $D = X_{(m+1)} - X_{(m)}$. Khi đó $v_J = \frac{n-1}{4} D^2$. Nếu các $X_i$ có phân phối đều trên $(0, 1)$, thì $P(D > d) = (1 - d)^n$ với $0 \le d \le 1$, và $n v_J$ hội tụ theo phân phối tới $\frac{E^2}{4}$ với $E$ có phân phối mũ trung bình 1. Giá trị đúng là hằng số $\frac14$, phương sai của phân phối giới hạn của $\sqrt n (\hat\theta - \frac12)$.
:::

::: proof
Bỏ đi một trong $m$ giá trị nhỏ nhất. $2m - 1$ giá trị còn lại có giá trị ở giữa là $X_{(m+1)}$. Bỏ đi một trong $m$ giá trị lớn nhất, và giá trị ở giữa là $X_{(m)}$. Vậy một nửa số $\hat\theta_{(i)}$ bằng $X_{(m)}$ và một nửa bằng $X_{(m+1)}$, trung bình của chúng là trung điểm, và mỗi giá trị cách trung điểm một khoảng $\frac D2$. Vậy $v_J = \frac{n-1}{n} \cdot n \cdot \frac{D^2}{4}$.

Với các giá trị đều, cặp $(X_{(m)}, X_{(m+1)})$ có mật độ $c\, u^{m-1} (1 - v)^{m-1}$ trên $0 < u < v < 1$, với $c = \frac{n!}{(m-1)!\,(m-1)!}$: một giá trị rơi gần $u$, một giá trị gần $v$, $m - 1$ giá trị dưới $u$ và $m - 1$ giá trị trên $v$. Vậy
$$ P(D > d) = \int_0^{1-d} c\, u^{m-1} \int_{u+d}^1 (1 - v)^{m-1} \, dv \, du = \frac cm \int_0^{1-d} u^{m-1} (1 - d - u)^m \, du . $$
Đặt $u = (1 - d) w$. Tích phân trở thành $(1 - d)^{2m} \int_0^1 w^{m-1} (1 - w)^m \, dw = (1-d)^n \frac{(m-1)!\, m!}{n!}$, theo tích phân Beta, và $\frac cm \cdot \frac{(m-1)!\,m!}{n!} = 1$.

Khi đó $P(nD > y) = (1 - \frac yn)^n \to e^{-y}$ theo @lem:clt-exp-limit, nên $nD$ hội tụ theo phân phối tới $E$. Vì $n v_J = \frac{n-1}{4n} (nD)^2$, định lý Slutsky (@thm:sdist-slutsky) và ánh xạ liên tục $y \mapsto y^2$ cho giới hạn $\frac{E^2}{4}$. Khẳng định cuối cùng là @prop:sdist-quantile-asymptotic với $p = \frac12$ và mật độ 1.
:::

Vậy $\frac{n v_J}{1/4}$ tiến tới biến ngẫu nhiên $E^2$, có trung bình 2 và phương sai 20, thay vì tiến tới 1. Efron đưa ra giới hạn này và đối chiếu nó với bootstrap, phương pháp ước lượng đúng phương sai của trung vị [@efron1979, Section 3]. Trung vị nhảy giữa các thống kê thứ tự kề nhau, và $n$ thay đổi nhỏ của jackknife không thấy được độ lớn của bước nhảy.

::: pitfall pit:boot-jackknife-unsmooth (Jackknife cần một thống kê trơn)
Chỉ dùng sai số chuẩn jackknife cho các thống kê thay đổi trơn theo dữ liệu: trung bình, tỉ số của các trung bình, hệ số tương quan, các hàm trơn của mômen. Với trung vị, phân vị và giá trị lớn nhất, hãy dùng bootstrap. Efron và Hastie gọi bootstrap là đáng tin cậy hơn jackknife với các thống kê không trơn [@efron2016, Section 10.2].
:::

::: check chk:boot-jackknife
1. Với dữ liệu 1, 2, 6, tìm các trung bình bỏ một và $v_J$. So sánh với $\frac{s^2}{3}$.
2. Tìm ước lượng jackknife của độ chệch của phương sai thế vào với dữ liệu 1, 2, 6.
3. Với $n = 2m$ và dữ liệu có $X_{(m)} < X_{(m+1)}$, các trung vị bỏ một nhận bao nhiêu giá trị phân biệt?
:::
