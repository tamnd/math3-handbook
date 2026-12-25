---
title: "Tính toán"
source: content/N13-harmonic-analysis/07-bmo/09-hbm-computing.md
source_hash: "9630c22f"
translator: agent
reviewed_by: ""
---

## Nửa chuẩn của một bảng

Trong mục này số chiều là $1$, và $n$ là số ô. Một chương trình biết một hàm trên $[0, 1)$ qua các trung bình của nó trên $n = 2^m$ ô bằng nhau. Vậy nó thấy hàm bậc thang $f_m$ với các giá trị này.

::: algorithm alg:hbm-seminorm (Nửa chuẩn nhị phân của một bảng)
Đầu vào: các trung bình $f_0, \dots, f_{n-1}$ của $f$ trên $n = 2^m$ ô bằng nhau của $[0, 1)$.

1. Với cỡ $s = 2, 4, \dots, n$ chia các ô thành $\frac ns$ khối gồm $s$ ô kề nhau.
2. Trung bình trên một khối là nửa tổng của các trung bình trên hai nửa của nó. Các trung bình này đã biết từ cỡ $\frac s2$.
3. Cộng $|f_i - \text{trung bình}|$ trên khối, và chia cho $s$. Kết quả là số lớn nhất trong các số này.
:::

```go file=examples/N13/bmo/bmo.go region=seminorm
best := 0.0
mean := append([]float64(nil), f...)
for size := 2; size <= n; size *= 2 {
    for i := 0; i < n/size; i++ {
        mean[i] = (mean[2*i] + mean[2*i+1]) / 2
        sum := 0.0
        for _, v := range f[i*size : (i+1)*size] {
            sum += math.Abs(v - mean[i])
        }
        best = math.Max(best, sum/float64(size))
    }
}
return best
```

Chi phí là $O(n \log n)$. Kết quả là nửa chuẩn đúng $A_m$ của $f_m$ trên $\mathcal{D}([0, 1))$, không kể sai số làm tròn. Mỗi giá trị của $f_m$ là một trung bình của các giá trị của $f_{m+1}$, và việc lấy trung bình như vậy không làm dao độ trung bình trên một khối lớn hơn. Vậy $A_m \le A_{m+1}$. Vì $f_m \to f$ trong $L^1(0, 1)$, giới hạn là số $A$ của $f$. Với $f = \log x$ và $n = 4096$ chương trình tìm được $\frac2e$ với sai số dưới $10^{-8}$.

Không bảng hữu hạn nào chứng tỏ được rằng $f$ thuộc BMO, và chương trình chỉ thấy các khoảng nhị phân. Với $\log |x|$ trên đường thẳng nó bỏ sót giá trị $0.9306$ của Mục 7.2.

Phép thử cho @thm:hbm-john-nirenberg dùng các tổng ngẫu nhiên của các hàm Haar. Trong mỗi bước của $12$ bước, giá trị trên hai nửa của một khoảng lần lượt được cộng thêm $c$ và $-c$, với một số ngẫu nhiên $c \in [-1, 1]$. Với $50$ bảng như vậy chương trình tính $A_m$ và tỉ phần các ô có $|f_m - f_Q| > \alpha$, với $\alpha = 0.1, 0.2, \dots$ cho tới $40 A_m$. Mọi tỉ phần đều nhỏ hơn cận @eq:hbm-john-nirenberg.

## Ba phần của một tích

Với các hàm có chu kỳ $1$ ta dùng các mảnh của @alg:hlp-pieces. Có $m$ mảnh $\Delta_0 f, \dots, \Delta_{m-1} f$ và trung bình $f_Q$, $Q = [0, 1)$. Trung bình thay cho mọi mảnh có $j < 0$, nên $\Delta_{<j-2} f = f_Q + \sum_{k \le j-3} \Delta_k f$.

::: algorithm alg:hbm-paraproduct (Ba phần của một tích)
Đầu vào: các giá trị của $b$ và $f$ tại $n = 2^m$ điểm cách đều.

1. Tính các trung bình và các mảnh của $b$ và $f$ bằng @alg:hlp-pieces.
2. Tại mỗi điểm, lần lượt với $j = 0, \dots, m - 1$, lưu các tổng $\Delta_{<j-2} b$ và $\Delta_{<j-2} f$.
3. Cộng $\Delta_j b \cdot \Delta_{<j-2} f$ vào $\Pi_b f$, và $\Delta_j f \cdot \Delta_{<j-2} b$ vào $\Pi_f b$.
4. Cộng $\Delta_j b \cdot \Delta_k f$ với $|j - k| \le 2$ vào $R(b, f)$. Cộng cả tích của hai trung bình vào $R(b, f)$.
:::

Mỗi tích của trung bình hay một mảnh của $b$ với trung bình hay một mảnh của $f$ nằm trong đúng một phần. Vậy tổng của ba phần là $bf$, và phép thử tìm được sai số không quá $10^{-12}$ với $n = 4096$.

::: example ex:hbm-three-parts (Phần nào lớn?)
Cho $b(x) = -\log |2 \sin \pi x|$, một hàm có dáng điệu như $\log \frac{1}{|x|}$ gần $0$. Cho $f = (2h)^{-1/2}$ tại các điểm có khoảng cách tới các số nguyên nhỏ hơn $h$, và $f = 0$ ở nơi khác, nên $\lVert f \rVert_2 = 1$. Với $n = 2^{14}$ điểm các chuẩn trong $L^2(0, 1)$ là

| $h$ | $\lVert bf \rVert_2$ | $\lVert \Pi_b f \rVert_2$ | $\lVert R(b, f) \rVert_2$ | $\lVert \Pi_f b \rVert_2$ |
|---|---|---|---|---|
| $2^{-2}$ | $1.14$ | $0.75$ | $0.60$ | $0.07$ |
| $2^{-4}$ | $2.18$ | $0.63$ | $1.79$ | $0.36$ |
| $2^{-6}$ | $3.46$ | $0.59$ | $2.42$ | $1.26$ |
| $2^{-8}$ | $4.80$ | $0.56$ | $2.61$ | $2.46$ |

Chuẩn của $bf$ tăng như $\log \frac1h$, vì $b$ có độ lớn này ở nơi $f$ tập trung. Chuẩn của $\Pi_b f$ không tăng, và chuẩn của $R(b, f)$ tăng chậm dần rồi gần như dừng lại. Sự tăng nằm trong $\Pi_f b = \sum_k \Delta_k f \cdot \Delta_{<k-2} b$, phần duy nhất cần $b$ bị chặn.
:::

::: check chk:hbm-computing
1. Tính bằng tay kết quả của @alg:hbm-seminorm với bảng $0, 0, 0, 1$.
2. Cho $f(x) = x^{-1/2}$ trên $(0, 1)$. Khi $m \to \infty$, $A_m$ thay đổi thế nào?
3. Trung bình của $b$ xuất hiện trong phần nào của ba phần của @alg:hbm-paraproduct?
:::
