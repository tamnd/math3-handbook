---
title: "Tính toán"
source: content/P7-mathematical-statistics/10-contiguity/10-cgla-computing.md
source_hash: "6216cc98"
translator: agent
reviewed_by: ""
---

Bổ đề thứ ba cũng là một phương pháp. Chỉ với một bộ mẫu mô phỏng dưới giả thuyết, ta tìm được lực tại nhiều giả thuyết đối.

Theo @eq:cgla-split, lực tại một tham số $\theta$ là một kỳ vọng dưới $\theta_0$ nếu các mật độ có cùng các không điểm: $E_\theta \phi = E_{\theta_0} \phi L$ với tỉ số hợp lý $L$. Vậy ta gán cho mỗi mẫu trọng số $L$.

::: algorithm alg:cgla-weights (Lực từ các trọng số)
Đầu vào: một kiểm định $\phi$, một phân phối $P_{\theta_0}$ mà từ đó ta có thể rút mẫu, các mật độ $p_\theta$ có cùng các không điểm với $p_{\theta_0}$, cỡ mẫu $n$, số mẫu $N$ và một vectơ $h$. Đầu ra: một ước lượng của lực tại $\theta = \theta_0 + h/\sqrt n$ và một ước lượng của sai số chuẩn của nó.

1. Với $j = 1, \ldots, N$, rút $x_1, \ldots, x_n$ từ $P_{\theta_0}$, và tính $l_j = \sum_i \ln \frac{p_\theta(x_i)}{p_{\theta_0}(x_i)}$.
2. Đặt $w_j = e^{l_j} \phi(x_1, \ldots, x_n)$.
3. Trả về trung bình $\bar w$ và $\big( \frac1N \sum_j w_j^2 - \bar w^2 \big)^{1/2}/\sqrt N$.
:::

```go file=examples/P7/local/local.go region=weights
for range reps {
    l := 0.0 // the logarithm of the likelihood ratio
    for i := range x {
        x[i] = draw(rng)
        l += logRatio(x[i], shift)
    }
    if reject(x) {
        w := math.Exp(l)
        sum += w
        squares += w * w
    }
}
power = sum / float64(reps)
se = math.Sqrt((squares/float64(reps) - power*power) / float64(reps))
```

Ước lượng này không chệch, nhưng phương sai của nó tăng nhanh. Trong thí nghiệm dịch chuyển Gauss, tỉ số hợp lý có phương sai $e^{h^{\mathsf T} I h} - 1$. Ta đã thử kiểm định dấu với $n = 100$ giá trị từ $N(h/10, 1)$ và $N = 20000$ mẫu. Kiểm định bác bỏ khi có ít nhất $59$ giá trị dương.

| $h$ | ước lượng | sai số chuẩn ước lượng | lực chính xác | giới hạn |
| --- | --- | --- | --- | --- |
| $1$ | $0.180$ | $0.008$ | $0.1825$ | $0.1985$ |
| $2$ | $0.451$ | $0.040$ | $0.4559$ | $0.4804$ |
| $3$ | $0.695$ | $0.137$ | $0.7522$ | $0.7730$ |

Tại $h = 3$, phương sai của tỉ số hợp lý là $e^9 - 1 \approx 8102$. Khi đó sai số chuẩn thật là $0.64$. Ước lượng $0.137$ quá nhỏ, vì thiếu các mẫu hiếm gặp có trọng số lớn nhất. Kích thước của kiểm định này là $0.0443$, nên lực chính xác của nó thấp hơn giới hạn.

*Cỡ mẫu.* Theo @eq:cgla-sample-size và hệ số góc $c$ của một kiểm định, số dữ liệu cần để có lực $\beta$ tại độ dịch chuyển $\theta$ là khoảng $(z_\alpha + \Phi^{-1}(\beta))^2/(c \theta)^2$. Với dữ liệu chuẩn, $\alpha = 0.05$, $\beta = 0.8$ và $\theta = 0.2 \sigma$, công thức cho $154.6$ với kiểm định t, $161.9$ với kiểm định hạng có dấu Wilcoxon và $242.8$ với kiểm định dấu.

::: check chk:cgla-computing
1. Trong thí nghiệm dịch chuyển Gauss với $k = 1$ và $I = 1$, tính kỳ vọng và mômen bậc hai của trọng số $e^{hX - h^2/2}$ dưới $h = 0$.
2. Số mẫu $N$ phải tăng lên bao nhiêu lần để sai số chuẩn thật giảm còn một phần năm?
3. Có thể dùng @alg:cgla-weights để tìm lực với các phân phối đều trên $(0, \theta)$ có $\theta > \theta_0$ từ các mẫu dưới $\theta_0$ hay không?
:::
