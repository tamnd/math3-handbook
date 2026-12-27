---
title: "Tính toán"
source: content/P7-mathematical-statistics/05-m-estimators/11-mzes-computing.md
source_hash: "deae14a7"
translator: agent
reviewed_by: ""
---

Ước lượng Huber là một trung bình có trọng số: phương trình của nó là $\sum_i w_i (x_i - \theta) = 0$ với $w_i = \psi(x_i - \theta)/(x_i - \theta)$. Các trọng số phụ thuộc vào $\theta$, nên ta tính luân phiên các trọng số và $\theta$. Phương pháp này được gọi là bình phương tối thiểu có trọng số lặp (iteratively reweighted least squares). Đặt $w(r) = \min(1, \frac{c}{\lvert r \rvert})$ với một ngưỡng cố định $c > 0$, và $w(0) = 1$.

::: algorithm alg:mzes-irls (Tính ước lượng Huber bằng các trung bình có trọng số)
Đầu vào: dữ liệu $x_1, \ldots, x_n$, một ngưỡng $c$, một điểm bắt đầu (giá trị $\theta_j$ với $j = 0$). Đầu ra: một điểm ở gần một điểm thấp nhất của $L(\theta) = \sum_i \rho(x_i - \theta)$.

1. Với giá trị hiện tại $\theta_j$, tính các trọng số $w_i = w(x_i - \theta_j)$.
2. Đặt $\theta_{j+1} = \sum_i w_i x_i \big/ \sum_i w_i$.
3. Lặp lại cho đến khi sự thay đổi là nhỏ.
:::

```go file=examples/P7/mest/mest.go region=irls
for range rounds {
    num, den := 0.0, 0.0
    for _, v := range x {
        w := 1.0
        if r := math.Abs(v - theta); r > c {
            w = c / r // the weight psi(r)/r
        }
        num += w * v
        den += w
    }
    theta = num / den
    path = append(path, theta)
}
```

::: proposition prop:mzes-irls (Tiêu chuẩn không bao giờ tăng) {lean="none: Mathlib có hàm lồi, nhưng không có thuật toán này"}
1. Trong mỗi vòng của @alg:mzes-irls, ta có $L(\theta_{j+1}) \le L(\theta_j)$. Dấu bằng chỉ xảy ra nếu $\theta_{j+1} = \theta_j$, và khi đó $\theta_j$ là một điểm thấp nhất của $L$.
2. Mỗi điểm giới hạn của dãy này là một điểm thấp nhất của $L$. Nếu điểm thấp nhất là duy nhất thì dãy hội tụ về điểm đó.
:::

::: proof
*Phần 1.* Tổn thất Huber là $\rho(r) = g(r^2)$ với $g'(u) = \frac12 w(\sqrt u)$. Đạo hàm này không tăng, nên $g$ là hàm lõm và nằm dưới các tiếp tuyến của nó. Với $r_i = x_i - \theta_j$, tiếp tuyến tại $r_i^2$ cho
$$ \rho(x_i - \theta) \le \rho(r_i) + \tfrac12 w_i \big( (x_i - \theta)^2 - r_i^2 \big) , $$
với dấu bằng khi $\theta = \theta_j$. Tổng theo $i$ là một hàm bậc hai $Q(\theta) \ge L(\theta)$, tiếp xúc với $L$ tại $\theta_j$. Điểm thấp nhất của hàm này là $\theta_{j+1}$. Với $W = \sum_i w_i > 0$, ta có
$$ L(\theta_{j+1}) \le Q(\theta_{j+1}) = L(\theta_j) - \tfrac12 W \, (\theta_{j+1} - \theta_j)^2 . $$
Nếu $\theta_{j+1} = \theta_j$ thì $\sum_i w_i r_i = \sum_i \psi(r_i) = 0$. Tổng này là $-L'(\theta_j)$, và $L$ là hàm lồi, nên $\theta_j$ là một điểm thấp nhất.

*Phần 2.* Gọi $T$ là ánh xạ của một vòng. Ánh xạ này liên tục. Giả sử một dãy con $\theta_{j_l}$ hội tụ về $\theta^*$. Các số $L(\theta_j)$ không tăng, nên chúng hội tụ. Do đó $L(T(\theta^*)) = \lim_l L(\theta_{j_l + 1}) = L(\theta^*)$, và theo phần 1, $\theta^*$ là một điểm thấp nhất. Sau vòng đầu tiên, mọi $\theta_j$ nằm giữa giá trị nhỏ nhất và giá trị lớn nhất của dữ liệu. Vậy nếu điểm thấp nhất là duy nhất thì mỗi dãy con có một dãy con của nó hội tụ về điểm này.
:::

::: example ex:mzes-newcomb-rounds (Bốn vòng cho dữ liệu của Newcomb)
Ta bắt đầu tại trung vị $27$ với ngưỡng $c = 1.345 \cdot 4.448 = 5.982$.

| Vòng | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| $\theta$ | $27$ | $27.316$ | $27.369$ | $27.378$ | $27.380$ |
| $L(\theta)$ | $1297.18$ | $1293.67$ | $1293.57$ | $1293.57$ | $1293.57$ |

Cuối cùng, giá trị $-44$ có trọng số $0.084$ và giá trị $-2$ có trọng số $0.204$. Để tính sai số chuẩn, ta dùng @eq:mzes-hats. Ma trận $\hat V$ là tỉ lệ dữ liệu nằm trong ngưỡng, ở đây là $\frac{50}{66}$, và $\hat S$ là trung bình của bình phương các hiệu $x_i - \theta$ đã bị cắt. Kết quả $\sqrt{\hat S / n} \big/ \hat V$ là $0.64$, khoảng một nửa của sai số chuẩn $1.32$ của trung bình. Cách tính này coi tham số tỉ lệ là đã biết. Với các phân phối đối xứng, điều đó không tạo ra khác biệt trong giới hạn (@exr:mzes-huber-scale).
:::

Trong hồi quy, $\theta$ là một vectơ, và bước 2 là một phép khớp bình phương tối thiểu có trọng số. Nếu $\psi$ không đơn điệu thì phương trình có thể có nhiều nghiệm. Khi đó, hãy dùng một ước lượng ban đầu tốt và ít bước, như trong @thm:mzes-one-step.

::: check chk:mzes-computing
1. Sau một vòng, @alg:mzes-irls trả về giá trị nào nếu $c$ lớn hơn mọi khoảng cách?
2. Hãy kiểm tra từ bảng dữ liệu rằng có $16$ giá trị nằm ngoài ngưỡng quanh $27.38$.
3. Vì sao vòng lặp không thay đổi tham số tỉ lệ? Nếu có thay đổi thì điều gì có thể xảy ra với $L$?
:::
