---
title: "Phép nhân nhanh các số nguyên"
source: content/D12-algorithms/03-divide-conquer/05-dac-karatsuba.md
source_hash: "65d5486f"
translator: agent
reviewed_by: ""
---

Một số nguyên có $n$ chữ số trong cơ số $B$ là $x = \sum_{j<n} x_j B^j$ với các chữ số $0 \le x_j < B$. Phương pháp ở trường nhân mỗi chữ số của $x$ với mỗi chữ số của $y$, tức là $n^2$ tích chữ số, rồi cộng các hàng. Mục 16.5 của D1 đã trình bày ý tưởng của Karatsuba và cận của nó bằng định lý thợ. Mục này biến ý tưởng đó thành một thuật toán trên các mảng chữ số và đếm chính xác số tích của nó.

## Ba tích thay vì bốn

Xem các chữ số là các hệ số của một đa thức: $x = a(B)$ với $a(t) = \sum_j x_j t^j$. Nhân các đa thức trước, và nhớ ở cuối. Tích $c = ab$ có các hệ số $c_k = \sum_{i+j=k} x_i y_j$, và chúng có thể vượt quá $B$. Sau đó lượt nhớ viết $c(B)$ trong cơ số $B$ trong $O(n)$ bước. Trong gói Go, $B = 10^4$, và một hệ số vừa một từ với mỗi kích thước mà ta kiểm thử.

Tách $a = a_0 + t^h a_1$ và $b = b_0 + t^h b_1$, trong đó $a_0$ và $b_0$ chứa $h = \lfloor n/2 \rfloor$ hệ số thấp. Phương pháp ở trường cần bốn tích trong
$$
ab = a_0 b_0 + t^h (a_0 b_1 + a_1 b_0) + t^{2h} a_1 b_1 .
$$
Số hạng giữa là $(a_0 + a_1)(b_0 + b_1) - a_0 b_0 - a_1 b_1$, nên ba tích có kích thước một nửa là đủ.

::: algorithm alg:dac-karatsuba (Phép nhân Karatsuba)
1. cho các hệ số của $a$ và $b$, hai đa thức mỗi đa thức có $n$ hệ số, và một kích thước $s \ge 1$
2. nếu $n \le s$, trả về tích theo phương pháp ở trường của $a$ và $b$
3. đặt $h = \lfloor n/2 \rfloor$, và tách $a = a_0 + t^h a_1$ và $b = b_0 + t^h b_1$
4. đặt $z_0 = a_0 b_0$ và $z_2 = a_1 b_1$, bằng hai lời gọi
5. đặt $z_1 = (a_0 + a_1)(b_0 + b_1)$, bằng một lời gọi
6. trả về $z_0 + t^h (z_1 - z_0 - z_2) + t^{2h} z_2$
:::

Các nửa $a_1$ và $b_1$ và các tổng $a_0 + a_1$ và $b_0 + b_1$ mỗi cái có $n - h$ hệ số, nên mỗi lời gọi nhận hai đa thức có cùng độ dài. Kết quả $z_1 - z_0 - z_2 = a_0 b_1 + a_1 b_0$ là chính xác, vì chưa có phép nhớ nào được thực hiện. Dưới kích thước $s$, phương pháp ở trường nhanh hơn việc gọi thêm, như các bài tập đo được.

```go file=examples/D12/divide/karatsuba.go region=karatsuba
func Karatsuba(a, b []int, cut int) []int {
    n := len(a)
    if n <= max(cut, 1) {
        return School(a, b)
    }
    h := n / 2
    a0, a1, b0, b1 := a[:h], a[h:], b[:h], b[h:]
    z0 := Karatsuba(a0, b0, cut)
    z2 := Karatsuba(a1, b1, cut)
    z1 := Karatsuba(addPoly(a0, a1), addPoly(b0, b1), cut)
    c := make([]int, 2*n-1)
    for i, v := range z0 { // z0 + (z1 - z0 - z2) B^h + z2 B^2h
        c[i] += v
        c[i+h] -= v
    }
    for i, v := range z2 {
        c[i+2*h] += v
        c[i+h] -= v
    }
    for i, v := range z1 {
        c[i+h] += v
    }
    return c
}
```

**Thuật toán Karatsuba** là @alg:dac-karatsuba theo sau bởi lượt nhớ. Chi phí của nó được đếm bằng số tích chữ số.

::: theorem thm:dac-karatsuba (Cận của Karatsuba)
Với $s = 1$, @alg:dac-karatsuba thực hiện đúng $3^k = n^{\log_2 3}$ tích chữ số với $n = 2^k$. Với mọi $n$, nó cần $\Theta(n^{\log_2 3})$ bước, và $\log_2 3 \approx 1.585$.
:::

::: proof
Thuật toán đúng theo quy nạp mạnh theo $n$, nhờ đẳng thức cho số hạng giữa. Gọi $K(n)$ là số tích chữ số với $n = 2^k$. Khi đó $K(1) = 1$ và $K(2^k) = 3K(2^{k-1})$, nên $K(2^k) = 3^k$, và $3^k = 2^{k \log_2 3} = n^{\log_2 3}$. Với mọi $n$, số bước thỏa $T(n) = T(\lfloor n/2 \rfloor) + 2T(\lceil n/2 \rceil) + \Theta(n)$, vì các tổng, các hiệu và các phép dịch cần $\Theta(n)$ bước. Đây là một hệ thức truy hồi Akra-Bazzi có phần nguyên trên và $\sum_i a_i b_i^p = 3 \cdot 2^{-p}$. Vậy $p = \log_2 3$, và tích phân của @thm:dac-akra-bazzi bị chặn, như trong @ex:dac-master-case.
:::

::: lean thm:dac-karatsuba
:::

@fig:dac-karatsuba so sánh hai số đếm. Tại $n = 1024$, phương pháp ở trường thực hiện 1,048,576 tích chữ số và phương pháp Karatsuba thực hiện 59,049, ít hơn khoảng 18 lần. Mỗi lời gọi cũng thực hiện các phép cộng, và chúng làm cho chi phí thực lớn hơn số tích. Trong gói Go với $s = 32$, phương pháp này nhanh hơn phương pháp ở trường từ khoảng 256 chữ số trong cơ số $10^4$.

::: figure fig:dac-karatsuba {fig=d12-dac-karatsuba width=0.7}
Số tích chữ số của phương pháp ở trường, $n^2$, và của phương pháp Karatsuba, $3^k$ với $n = 2^k$, trên các thang lôgarit. Các đường có hệ số góc 2 và $\log_2 3 \approx 1.585$, và tại $n = 1024$ chúng cách nhau một hệ số khoảng 18.
:::

## Hơn ba tích

Năm 1963, A. L. Toom tách mỗi số thành ba phần [@knuth1997, Section 4.3.3]. Các phần là các hệ số của hai đa thức bậc 2, có tích bậc 4. Năm giá trị của tích xác định nó, như @sec:dac-point-value cho thấy, và mỗi giá trị là một tích của các số có kích thước $n/3$. Vậy $T(n) = 5T(n/3) + O(n)$, và $T(n) = \Theta(n^{\log_3 5})$ với $\log_3 5 \approx 1.465$. Với $k$ phần, $2k - 1$ tích cho số mũ $\log_k(2k - 1)$, dần tới 1 khi $k$ tăng, nhưng chi phí của các phép cộng tăng theo $k$.

Năm 1971, A. Schönhage và V. Strassen nhân với $O(n \log n \log \log n)$ phép toán bit [@schonhage1971]. Phương pháp của họ dùng biến đổi Fourier nhanh của @sec:dac-fft. Năm 2021, D. Harvey và J. van der Hoeven đạt tới $O(n \log n)$ phép toán bit [@harvey2021]. @fig:dac-multiplication-history cho thấy các số mũ theo năm.

::: figure fig:dac-multiplication-history {fig=d12-dac-multiplication-history width=0.8}
Số mũ của phương pháp tốt nhất đã biết để nhân hai số có $n$ chữ số, theo năm, tính đến năm 2021. Nó là 2 với phương pháp ở trường, $\log_2 3$ với Karatsuba (1962) và $\log_3 5$ với Toom (1963). Nó là 1 với các thừa số $\log n \log \log n$ (1971) và $\log n$ (2021). Đường cong nét đứt cho thấy các số mũ $\log_k(2k - 1)$ của cách tách của Toom thành $k$ phần, được vẽ không có năm.
:::

::: check chk:dac-karatsuba
1. Nhân $12 \cdot 34$ bằng ba tích của phương pháp Karatsuba trong cơ số 10.
2. Phương pháp thực hiện bao nhiêu tích chữ số với $n = 64$ và $s = 1$? Với $s = 8$ thì sao, khi phương pháp ở trường thực hiện 64 tích dưới kích thước 8?
3. Tại sao phương pháp Karatsuba nhân các đa thức trước khi nhớ?
:::
