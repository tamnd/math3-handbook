---
title: "Tính toán"
source: content/P7-mathematical-statistics/11-bernstein-von-mises/09-brvm-computing.md
source_hash: "8d1c9a9d"
translator: agent
reviewed_by: ""
---

Với một tham số, ta có thể kiểm tra phân phối chuẩn cho dữ liệu đang có.

::: algorithm alg:brvm-distance (Khoảng cách từ một phân phối hậu nghiệm đến một phân phối chuẩn)
Đầu vào: hàm $f = \ell_n + \ln \pi$ sai khác một hằng số, một khoảng $[a, b]$ chứa gần như toàn bộ khối lượng hậu nghiệm, một phân phối chuẩn với mật độ $q$, và số ô $m$. Đầu ra: một giá trị xấp xỉ của khoảng cách $d_{TV}$.

1. Tính $f_i = f(x_i)$ tại các trung điểm $x_1, \ldots, x_m$ của $m$ ô bằng nhau có độ dài $s$, và gọi $f^*$ là giá trị lớn nhất trong các $f_i$.
2. Đặt $w_i = e^{f_i - f^*}$ và $W = \sum_i w_i$.
3. Trả về $\frac12 ( \sum_i \lvert \frac{w_i}{W} - s \, q(x_i) \rvert + \text{khối lượng chuẩn ở ngoài } [a, b] )$.
:::

Bảng của Mục 11.1 được tính bằng phương pháp này với $m = 200000$. Bước 2 trừ đi $f^*$, vì với $n = 10000$ lần tung, hàm hợp lý nhỏ hơn $10^{-2600}$, và máy tính coi nó là $0$.

## Một bước ngẫu nhiên

Trong nhiều chiều, một lưới sẽ quá lớn. Phương pháp Metropolis [@metropolis1953] tạo ra một bước ngẫu nhiên chỉ cần đến các hiệu của $f$. Từ điểm $x$, phương pháp này đề xuất $y = x + c Z$ với $Z \sim N(0, \Sigma)$. Nó đi tới $y$ với xác suất $\min(1, e^{f(y) - f(x)})$, và trong trường hợp còn lại, nó ở lại $x$. Phân phối hậu nghiệm là phân phối dừng của bước ngẫu nhiên này: nếu $x$ có phân phối đó thì điểm tiếp theo cũng có phân phối đó. Theo @eq:brvm-main, ma trận $\Sigma = (n \hat I_n)^{-1}$ có hình dạng phù hợp cho các bước.

```go file=examples/P7/posterior/posterior.go region=metropolis
next := logDensity(y)
if math.Log(rng.Float64()) < next-now {
    x, now = y, next
    moves++
}
points = append(points, x) // a refused step repeats the old point
```

::: example ex:brvm-two-coins (Hai đồng xu)
Một đồng xu cho $12$ mặt ngửa trong $20$ lần tung, đồng xu thứ hai cho $5$ mặt ngửa trong $20$ lần. Gọi $a$ là $\ln \frac{\theta}{1 - \theta}$ của đồng xu thứ hai, và gọi $a + b$ là số đó của đồng xu thứ nhất. Các tiên nghiệm của $a$ và $b$ là các phân phối $N(0, 4)$ độc lập. Ước lượng hợp lý cực đại của $b$ là $1.504$ với sai số chuẩn $0.689$. Một lưới mịn cho kỳ vọng hậu nghiệm $1.350$ và độ lệch chuẩn $0.645$. Ta thực hiện $100000$ bước, sau $1000$ bước đầu bị bỏ đi.

| $c$ | tỉ lệ bước được chấp nhận | trung bình của $b$ | sai số chuẩn |
| --- | --- | --- | --- |
| $0.1$ | $0.947$ | $1.393$ | $0.042$ |
| $1.7$ | $0.337$ | $1.341$ | $0.006$ |
| $10$ | $0.019$ | $1.332$ | $0.018$ |

Các điểm của bước ngẫu nhiên phụ thuộc lẫn nhau, nên sai số chuẩn được tính từ các trung bình của $50$ khối dài. Với $c = 1.7$, công thức cho các giá trị độc lập sẽ cho $0.002$. Xác suất hậu nghiệm của $b > 0$ là $0.984$ khi tính trên lưới và $0.982$ khi tính bằng bước ngẫu nhiên này. Phân phối chuẩn không dùng tiên nghiệm cho $0.985$.
:::

## Xác suất phủ với mẫu nhỏ

Đối với một đồng xu, xác suất phủ của một khoảng là một tổng hữu hạn theo số mặt ngửa. Bảng dưới đây cho xác suất phủ của khoảng giữa các phân vị hậu nghiệm $0.025$ và $0.975$ của Ann và của Carl, và của khoảng của Bob.

| $\theta_0$ | Ann, $n = 20$ | Bob, $n = 20$ | Ann, $n = 100$ | Bob, $n = 100$ | Carl, $n = 100$ | Carl, $n = 1000$ |
| --- | --- | --- | --- | --- | --- | --- |
| $0.05$ | $0.925$ | $0.639$ | $0.966$ | $0.877$ | $0.000$ | $0.261$ |
| $0.1$ | $0.957$ | $0.876$ | $0.936$ | $0.932$ | $0.000$ | $0.609$ |
| $0.3$ | $0.975$ | $0.947$ | $0.950$ | $0.950$ | $0.296$ | $0.870$ |
| $0.5$ | $0.959$ | $0.959$ | $0.943$ | $0.943$ | $0.758$ | $0.924$ |

Tất cả các số này tiến tới $0.95$ khi $n \to \infty$. Ở gần $0$, khoảng của Bob không tốt, vì nó có độ dài $0$ nếu không có mặt ngửa nào.

::: check chk:brvm-computing
1. Vì sao chương trình cho bước ngẫu nhiên không cần bằng chứng $\int L_n \, d\pi$?
2. Với $\theta_0 = 0.05$ và $n = 20$, từ xác suất để không có mặt ngửa nào, ta được cận nào cho xác suất phủ của khoảng của Bob?
:::
