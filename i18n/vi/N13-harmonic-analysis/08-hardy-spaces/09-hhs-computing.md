---
title: "Tính toán"
source: content/N13-harmonic-analysis/08-hardy-spaces/09-hhs-computing.md
source_hash: "68cb28e1"
translator: agent
reviewed_by: ""
---

## Chuẩn của một biến đổi

Cho $f$ là một hàm bậc thang trên đường thẳng với các điểm nhảy $x_0 < \dots < x_m$ và bước nhảy $s_j$ tại $x_j$. Như trong @eq:hhs-antiderivative, với $L(t) = t \log |t|$,
$$ Hf(x) = \frac1\pi \sum_{j=0}^m s_j \log |x - x_j| = F'(x) , \qquad F(x) = \frac1\pi \sum_{j=0}^m s_j \, L(x - x_j) . $$ {#eq:hhs-step-transform}
Nếu $\int f = 0$, thì $F(x) \to 0$ khi $x \to \pm\infty$. Vậy ta chỉ cần các điểm mà tại đó $Hf$ đổi dấu.

::: algorithm alg:hhs-hilbert-l1 (Chuẩn của $Hf$ trong $L^1$)
Đầu vào: các điểm nhảy $x_j$ và các bước nhảy $s_j$ của một hàm bậc thang $f$ có $\int f = 0$, và một số $K$.

1. Tính dấu của $Hf$ tại $K$ điểm trong mỗi khoảng $(x_{j-1}, x_j)$, và tại $K$ điểm ở mỗi phía của $[x_0, x_m]$ với khoảng cách tăng dần.
2. Nếu dấu tại hai điểm kề nhau khác nhau, tìm một không điểm $z$ của $Hf$ ở giữa chúng bằng phương pháp chia đôi.
3. Cho $z_1 < \dots < z_r$ là các không điểm này. Kết quả là $|F(z_1)| + \sum_{i=2}^r |F(z_i) - F(z_{i-1})| + |F(z_r)|$.
:::

```go file=examples/N13/hardy/hardy.go region=hilbert-l1
sum, before := 0.0, 0.0
for _, z := range f.Zeros(cells) {
    value := f.Primitive(z)
    sum += math.Abs(value - before)
    before = value
}
return sum + math.Abs(before)
```

Số hạng đầu và số hạng cuối là giá trị chính xác của các tích phân trên hai đuôi. Kết quả sai nếu hai lần đổi dấu nằm giữa hai điểm kề nhau, nên ta so sánh các kết quả với $K$ và $2K$. Với $f_N$, chương trình cho các số của Mục 8.1, và với $N \ge 100$ kết quả cách $\frac4\pi (\log N + 1 + \log 2)$ không quá $10^{-4}$.

## Các nguyên tử của một bảng

Với một bảng, chứng minh của @lem:hhs-dyadic là một thuật toán hữu hạn.

::: algorithm alg:hhs-atoms (Các nguyên tử nhị phân của một bảng)
Đầu vào: các giá trị của $f$ trên $2^m$ ô bằng nhau của $Q = [0, 1)$, với trung bình $0$.

1. Tính các trung bình $f_R$ trên mọi khoảng nhị phân $R$ như trong @alg:hbm-seminorm. Cho $2^K \ge \max |f|$ và $g_K = f$.
2. Với $k = K - 1, K - 2, \dots$, tìm các $R$ tối đại sao cho $|f_R| > 2^k$, hoặc $|f_{R'}| > 2^k$ với một nửa $R'$ của $R$. Cho $g_k = f_R$ trên mỗi $R$ như vậy, và $g_k = f$ ở những nơi khác.
3. Trên mỗi $R$ của bước 2, mảnh $(g_{k+1} - g_k) 1_R$ là $c$ nhân với một nguyên tử, trong đó $c$ là $|R|$ nhân với môđun lớn nhất của mảnh.
4. Dừng khi $g_k = 0$.
:::

Thuật toán dừng muộn nhất khi $2^k$ nhỏ hơn mọi $|f_R| \ne 0$. Trong các phép thử với các bảng ngẫu nhiên, tổng các hệ số nhỏ hơn $4$ lần $\int_Q M_Q f \, dx$. Cận của @lem:hhs-dyadic là $12$.

::: example ex:hhs-table (Một ô cao)
Cho $f = 2^m - 1$ trên ô đầu trong $2^m$ ô và $f = -1$ trên các ô còn lại. Khi đó $\lVert f \rVert_1 = 2 - 2^{1-m} < 2$ với mọi $m$. Chương trình tìm được $m$ nguyên tử, mỗi nguyên tử có hệ số $1$, trên các khoảng $[0, 2^{-i})$ với $0 \le i < m$. Đây là tổng @eq:hhs-telescoping ở một tỉ lệ khác.
:::

::: check chk:hhs-computing
1. Tính bằng tay các mảnh của @alg:hhs-atoms cho bảng $3, -1, -1, -1$.
2. Điều gì xảy ra trong @alg:hhs-atoms nếu trung bình của bảng khác $0$?
3. Hàm $F$ trong @eq:hhs-step-transform có dáng điệu thế nào ở vô cực nếu $\int f \ne 0$?
:::
