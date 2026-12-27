---
title: "Tính toán"
source: content/P7-mathematical-statistics/12-convolution-theorem/09-cvlm-computing.md
source_hash: "d7dfab60"
translator: agent
reviewed_by: ""
---

Một ước lượng có hiệu quả không? Mô phỏng cho ta bằng chứng, nhưng không phải là một chứng minh.

Rủi ro chính xác @eq:cvlm-hodges-risk chỉ cần một dòng mã. Việc tìm kiếm theo $\mu$ đã cho các giá trị lớn nhất trong các Mục 12.1 và 12.8.

```go file=examples/P7/efficiency/efficiency.go region=risk
// CutRisk is the mean of (Z - mu)^2, where Y has the law N(mu, 1),
// Z = Y if |Y| >= c, and Z = 0 if not.
func CutRisk(mu, c float64) float64 {
    zero := Phi(c-mu) - Phi(-c-mu) // the chance of Z = 0
    return 1 + (mu*mu-1)*zero + (c-mu)*Dens(c-mu) + (c+mu)*Dens(c+mu)
}
```

## Kiểm tra bằng hàm điểm

Theo @eq:cvlm-split, một ước lượng chính quy có dạng $S_n \approx \dot\psi I^{-1} \Delta_n + R$, trong đó $R$ độc lập với $\Delta_n$. Vậy với $\Delta$ và $R$ như trong công thức đó
$$ E \, S \Delta^{\mathsf T} = \dot\psi , \qquad E \, (S - \dot\psi I^{-1} \Delta)^2 = E R^2 , $$ {#eq:cvlm-check}
nếu $L$ có các mômen bậc hai hữu hạn và $m = 1$. Số thứ nhất kiểm tra tính chính quy, và số thứ hai kiểm tra tính hiệu quả. Cả hai chỉ cần các mẫu tại một tham số.

::: algorithm alg:cvlm-efficiency (Kiểm tra một ước lượng bằng hàm điểm)
Đầu vào: một ước lượng thực $T$, một phân phối $P_{\theta_0}$ mà ta có thể lấy mẫu, hàm điểm $s$, thông tin $I$, các số $\psi(\theta_0)$ và $\dot\psi$, cỡ mẫu $n$ và số mẫu $N$. Đầu ra: các ước lượng của hai kỳ vọng trong @eq:cvlm-check cùng với các sai số chuẩn.

1. Với $j = 1, \ldots, N$, lấy $x_1, \ldots, x_n$ từ $P_{\theta_0}$. Tính $S_j = \sqrt n \, (T - \psi(\theta_0))$, $\Delta_j = n^{-1/2} \sum_i s(x_i)$ và $R_j = S_j - \dot\psi I^{-1} \Delta_j$.
2. Trả về trung bình của $S_j \Delta_j^{\mathsf T}$ và của $R_j^2$. Với mỗi trung bình, trả về độ lệch chuẩn trên $N$ mẫu chia cho $\sqrt N$.
3. Nếu trung bình thứ nhất cách xa $\dot\psi$ khi đo bằng sai số của nó, thì $T$ có lẽ không chính quy. Nếu trung bình này gần $\dot\psi$ và trung bình thứ hai nhỏ so với $\Sigma$, thì ước lượng có vẻ hiệu quả tại $\theta_0$.
:::

```go file=examples/P7/efficiency/efficiency.go region=check
for range reps {
    for i := range x {
        x[i] = draw(rng)
    }
    s := root * rule(x)      // the scaled error
    delta := score(x) / root // the scaled sum of the scores
    r := s - delta/info      // what the score does not explain
    slope += s * delta
    slope2 += s * delta * s * delta
    rest += r * r
    rest2 += r * r * r * r
}
```

Ta chạy chương trình với $n = 100$, $N = 20000$ và một hạt giống cố định, cho tâm $\theta_0 = 0$ của một họ vị trí. Phân phối logistic có hàm điểm $\tanh \frac x2$ và thông tin $\frac13$, nên cận là $3$.

| phân phối và ước lượng | trung bình của $S \Delta$ | trung bình của $R^2$ | giới hạn của $R^2$ |
| --- | --- | --- | --- |
| logistic, trung bình mẫu | $0.998 \pm 0.010$ | $0.287 \pm 0.003$ | $\frac{\pi^2}{3} - 3 = 0.290$ |
| logistic, trung vị | $0.999 \pm 0.011$ | $0.949 \pm 0.010$ | $4 - 3 = 1$ |
| logistic, một bước từ trung vị | $1.002 \pm 0.010$ | $0.0079 \pm 0.0002$ | $0$ |
| chuẩn, ước lượng Hodges | $0.015 \pm 0.003$ | $1.006 \pm 0.010$ | $1$ |

Ba quy tắc đầu là chính quy, và chỉ ước lượng một bước gần như không có nhiễu. Đối với ước lượng Hodges, trung bình thứ nhất gần $0$ chứ không gần $1$. Các giá trị chính xác của hai kỳ vọng tương ứng là $0.019$ và $0.981$.

Những điều mà phép kiểm tra này không thể cho thấy:

- Phép kiểm tra chỉ dành cho một $\theta_0$ và một $n$. Đối với trung vị, một lần chạy với $N = 400000$ cho ước lượng $0.963 \pm 0.002$ của $E R^2$, thấp hơn giới hạn khoảng $4$ phần trăm.
- Các sai số lớn hiếm gặp có thể làm thay đổi các mômen bậc hai mà không làm thay đổi phân phối giới hạn.
- Một trung bình của $S \Delta$ gần $\dot\psi$ không chứng minh được tính chính quy.

::: check chk:cvlm-computing
1. Một ước lượng cho kỳ vọng của phân phối chuẩn có trung bình của $S \Delta$ là $0.50$ với sai số $0.01$. Hãy đoán một ước lượng như vậy.
2. Sai số của các trung bình mô phỏng thay đổi thế nào nếu $N$ lớn gấp bốn lần?
3. Với các ước lượng chính quy, $E S^2 = \Sigma + E R^2$. Vì sao chỉ $E S^2$ thì không đủ cho phép kiểm tra?
:::
