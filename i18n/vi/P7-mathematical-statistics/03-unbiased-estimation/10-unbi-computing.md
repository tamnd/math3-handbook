---
title: "Tính các cận"
source: content/P7-mathematical-statistics/03-unbiased-estimation/10-unbi-computing.md
source_hash: "3dd611a9"
translator: agent
reviewed_by: ""
---

## Tính thông tin bằng mô phỏng

Nếu tích phân @eq:unbi-information không có dạng đóng, ta rút dữ liệu từ mô hình và lấy trung bình. Các giá trị rút đó cũng dùng để kiểm tra xem trung bình của hàm điểm có bằng $0$ hay không.

::: algorithm alg:unbi-information (Thông tin từ lôgarit của mật độ)
Đầu vào: một hàm cho $\ln p_\theta(x)$, một điểm $\theta \in \mathbb{R}^k$, $N$ giá trị rút từ $P_\theta$, và một bước $\varepsilon > 0$. Đầu ra: hàm điểm trung bình $\bar s$, một ma trận $\hat I$, và trung bình chuẩn hóa lớn nhất $z$.

1. Với mỗi giá trị rút $x$, tính hàm điểm bằng sai phân trung tâm, $s_i = \frac{1}{2\varepsilon} ( \ln p_{\theta + \varepsilon e_i}(x) - \ln p_{\theta - \varepsilon e_i}(x) )$, với các vectơ đơn vị $e_i$.
2. Gọi $\bar s$ là trung bình của các vectơ $s$, và gọi $\hat I$ là trung bình của các ma trận $s s^{\mathsf T}$.
3. Đặt $z = \max_i \lvert \bar s_i \rvert \, ( (\hat I_{ii} - \bar s_i^2)/N )^{-1/2}$. Một số hạng có $\bar s_i = 0$ được tính là $0$, và một số hạng có $\bar s_i \ne 0$ và $\hat I_{ii} = \bar s_i^2$ được tính là $\infty$. Nếu $z > 4$, báo rằng một điều kiện có thể không được thỏa mãn.
:::

```go file=examples/P7/bounds/bounds.go region=information
for range n {
    s := Score(logp, theta, draw(), step)
    for i := range s {
        mean[i] += s[i] / size
        for j := range s {
            info[i][j] += s[i] * s[j] / size
        }
    }
}
```

Với phân phối gamma có $a = 2$, $b = 1$ và $N = 200{,}000$ giá trị rút, chương trình cho $z = 0.21$ và các phần tử $0.6449$, $0.9996$ và $1.9984$ của $\hat I$. Các giá trị đúng là $0.6449$, $1$ và $2$. Với phân phối đều trên $(0, 1)$ có tham số $\theta = 1$, hàm điểm là $-1$ với mọi giá trị rút. Chương trình báo điều đó. Một $z$ nhỏ không chứng minh được các điều kiện.

## Ba cận và ba mô hình

Bảng sau dành cho mười giá trị. Cận van Trees là cận cho sai số bình phương trung bình của mọi ước lượng, lấy trung bình theo tiên nghiệm cosin trên đoạn có nửa độ dài $1$ quanh điểm đang xét.

| mô hình và mục tiêu | Cramér-Rao | Hammersley-Chapman-Robbins | van Trees | không chệch tốt nhất |
| --- | --- | --- | --- | --- |
| Poisson, $e^{-\lambda}$ tại $\lambda = 3.6$ | $2.69 \cdot 10^{-4}$ | $3.24 \cdot 10^{-4}$ | $0.67 \cdot 10^{-4}$ | $3.24 \cdot 10^{-4}$ |
| $N(\theta, 1)$, $\theta$ tại $0$ | $0.1$ | $0.1$ | $0.0503$ | $0.1$ |
| đều trên $(0, \theta)$, $\theta$ tại $1$ | không có | $0.00559$ | không có | $0.00833$ |

Chữ “không có” nghĩa là các điều kiện không được thỏa mãn.

## Một ước lượng không chệch từ phương pháp jackknife

[[jackknife|Phương pháp jackknife]] của P2 mỗi lần bỏ đi một giá trị. Với một thống kê $\hat\psi$ có các giá trị $\hat\psi_{(i)}$ khi bỏ $X_i$, nó cho
$$ \hat\psi_J = n \hat\psi - \frac{n - 1}{n} \sum_{i=1}^n \hat\psi_{(i)} . $$ {#eq:unbi-jackknife}
Nếu độ chệch của $\hat\psi$ đúng bằng $\frac an$ với mọi cỡ mẫu, thì phương pháp jackknife khử nó (@thm:boot-jackknife-bias). Nếu độ chệch có các số hạng khác, thì một phần của chúng còn lại.

::: example ex:unbi-jackknife (Phương pháp jackknife không khử hết độ chệch)
Cho $\hat\psi = e^{-\bar X}$ với $n$ số đếm Poisson. Trung bình của nó là $f(n) = \exp ( n \lambda (e^{-1/n} - 1) )$, và trung bình của ước lượng jackknife là $n f(n) - (n - 1) f(n - 1)$. Với $n = 10$ và $\lambda = 3.6$, độ chệch đổi từ $0.00520$ thành $-0.00031$. Với các số đếm trong @eq:smod-counts, phương pháp jackknife cho $0.0242$.
:::

::: check chk:unbi-computing
1. Cho $\ln p_\theta(x)$ là một đa thức bậc $2$ theo $\theta$. Chứng minh rằng sai phân trung tâm cho đúng hàm điểm. Với mô hình nào trong bảng thì điều này đúng?
2. Một chương trình tính $\ln p_\theta$ bỏ quên thừa số $\frac{1}{b^a}$ của phân phối gamma. Với $a = 2$ và $b = 1$, @alg:unbi-information báo trung bình nào của hàm điểm?
3. Áp dụng phương pháp jackknife cho $\bar X^2$ với hai giá trị $1$ và $3$. Bạn được thống kê U nào?
:::
