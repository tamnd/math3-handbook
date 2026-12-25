---
title: "Tính các tương quan"
source: content/N16-ergodic-theory/04-mixing/09-wmx-computing.md
source_hash: "8d5b2f3c"
translator: agent
reviewed_by: ""
---

Một số tương quan là những tổng hữu hạn chính xác: các lũy thừa của một ma trận trong @eq:wmx-markov-correlation, các sóng trong @ex:wmx-cat. Với phép biến đổi Chacon và với mỗi thời điểm $n$, một từ hữu hạn cho ta giá trị chính xác của tương quan của $B = [0, \frac23)$.

Cho $n \ge 1$ và chọn một tháp $k$ với $h_k \ge n$. Cho $x$ nằm trong tầng $i$ của tháp này. Nếu $i + n < h_k$, thì $T^n x$ nằm trong tầng $i + n$. Nếu không, $x$ đi qua đỉnh một lần. Theo @ex:wmx-chacon một nửa của tầng không gặp tầng đệm nào ở đó và đến tầng $i + n - h_k$, còn nửa kia gặp một tầng đệm và đến chỗ ngay bên dưới.

::: algorithm alg:wmx-correlation (Các tương quan, chính xác và bằng mẫu)
Đầu vào: một thời điểm $n \ge 1$. Để lấy mẫu, còn cần một ánh xạ $T$ tính được chính xác trên một tập hữu hạn các điểm, một tập $A$, một số $N$ và các số ngẫu nhiên.

1. Chính xác, cho phép biến đổi Chacon: xây dựng các từ $B_0, B_1, \dots$ và dừng ở từ $B_k$ đầu tiên có độ dài $h_k \ge n$. Đặt $p = 0$.
2. Với mỗi $i$ có $B_k(i) = 0$ xét chỗ $i + n$. Nếu chỗ này nằm bên trong $B_k$ và có ký hiệu $0$, cộng $2$ vào $p$. Nếu nó nằm bên ngoài, cộng $1$ cho mỗi ký hiệu $0$ ở các chỗ $i + n - h_k$ và $i + n - h_k - 1$ của $B_k$; chỗ $-1$ được tính là một tầng đệm.
3. Xuất ra phân số $p / 3^{k+1}$.
4. Lấy mẫu, cho hệ bất kỳ: chọn $N$ điểm ngẫu nhiên $x$ và xuất ra tỉ lệ $\hat p$ của các điểm có $x \in A$ và $T^n x \in A$, cùng với sai số chuẩn $\sqrt{\hat p (1 - \hat p) / N}$.
:::

Mẫu số đến từ $w_k = 2 / 3^{k+1}$.

```go file=examples/N16/mixing/mixing.go region=chacon-correlation
// Correlation returns p and q such that the set of the x with x and T^n x in
// [0, 2/3) has the measure p/q, where T is Chacon's map.
func Correlation(n int) (p, q int) {
    k := 0
    for len(Word(k)) < n {
        k++
    }
    w := Word(k)
    h := len(w)
    for i, s := range w {
        j := i + n
        switch {
        case s == 1:
        case j < h:
            p += 2 * int(1-w[j])
        case j == h:
            p += int(1 - w[0])
        default:
            p += int(1-w[j-h]) + int(1-w[j-h-1])
        }
    }
    return p, int(math.Round(math.Pow(3, float64(k+1))))
}
```

Kết quả là chính xác với mỗi $n$ (@fig:wmx-correlations, bên phải). Tại các chiều cao, khoảng cách tới $\frac49 = 0.4444$ dần tới $\frac1{18}$. Tại các lũy thừa $9, 27, 81, 243, 729$ của $3$ khoảng cách này lớn hơn so với tại các chiều cao $13, 40, 121, 364, 1093$:

| $n$ | $1$ | $3$ | $4$ | $9$ | $13$ | $27$ | $40$ | $729$ | $1093$ | $1095$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $m(B \cap T^{-n}B)$ | 0.3333 | 0.4444 | 0.4444 | 0.5185 | 0.4815 | 0.5432 | 0.4938 | 0.5551 | 0.4998 | 0.3890 |

Giá trị lớn nhất với $1 \le n \le 2000$ là $\frac{1214}{2187}$ tại $n = 729$. Nhưng những thời điểm có khoảng cách lớn là hiếm. Trung bình của khoảng cách tới $\frac49$ theo $n < N$ là $0.0519$, $0.0257$ và $0.0164$ với $N = 10$, $100$ và $1000$. Theo @eq:wmx-weak nó dần tới $0$.

Với ánh xạ con mèo và một đĩa tròn $A$, ta lấy một mẫu gồm các điểm ngẫu nhiên. Các điểm có tọa độ $a / 2^{64}$. Chương trình tính với các số nguyên $a$ modulo $2^{64}$, nên quỹ đạo là chính xác. Với đĩa có tâm $(\frac12, \frac12)$ và bán kính $0.3$ và $N = 10^6$ điểm, ta được:

| $n$ | $0$ | $1$ | $2$ | $3$ | $4$ | $6$ | $8$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\hat p$ | 0.2826 | 0.0000 | 0.0893 | 0.0743 | 0.0786 | 0.0798 | 0.0801 |
| sai số chuẩn | 0.0005 | 0.0000 | 0.0003 | 0.0003 | 0.0003 | 0.0003 | 0.0003 |

Tích là $m(A)^2 = 0.0799$. Sau một bước không có điểm nào của đĩa nằm trong đĩa, và từ $n = 6$ trở đi các giá trị cách tích không quá một sai số chuẩn.

Một mẫu không thể chứng minh rằng một giới hạn tồn tại.

## Các hệ cho đến nay

| Hệ | Ergodic | Trộn yếu | Trộn |
| --- | --- | --- | --- |
| phép quay theo một số vô tỉ $\alpha$ | có, @thm:mps-rotation | không, @ex:wmx-rotation-square | không |
| ánh xạ nhân đôi | có | có | có, @thm:wmx-mixing-examples |
| phép dịch Bernoulli | có | có | có, @thm:wmx-mixing-examples |
| ánh xạ con mèo | có, @thm:wmx-toral | có | có, @thm:wmx-mixing-examples |
| phép biến đổi Chacon | có | có, @thm:wmx-chacon | không |

::: check chk:wmx-computing
1. Tính $m(B \cap T^{-2}B)$ cho phép biến đổi Chacon bằng @alg:wmx-correlation với $k = 1$.
2. Một mẫu cần bao nhiêu điểm để sai số chuẩn nhiều nhất là $10^{-4}$, với $\hat p$ bất kỳ?
:::
