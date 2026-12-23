---
title: "Tính toán"
source: content/N13-harmonic-analysis/04-singular-integrals/09-hcz-computing.md
source_hash: "c59ad21e"
translator: agent
reviewed_by: ""
---

Một bảng gồm $2^{nm}$ số biểu diễn một hàm trên hình lập phương $[0, 2^m)^n$, hằng trên các hình lập phương đơn vị và bằng $0$ ở ngoài. Ta đánh số các hình lập phương đơn vị sao cho mỗi hình lập phương nhị phân là một đoạn các số liên tiếp. Trên đường thẳng đây là thứ tự thông thường. Trong mặt phẳng các bit của số thứ tự lần lượt lấy từ $x_1$ và $x_2$: bốn con của một hình vuông là bốn phần tư của nó, phần này sau phần kia. Vậy một chương trình dùng được cho mọi $n$, với $B = 2^n$ con của mỗi hình lập phương. Các tổng tiền tố cho trung bình trên một đoạn trong một bước.

::: algorithm alg:hcz-decomposition (Phân tích Calderón-Zygmund của một bảng)
1. đầu vào: các số $a_0, \dots, a_{N-1}$ với $N = B^m$, và $\alpha > 0$
2. chừng nào trung bình của $|a_0|, \dots, |a_{N-1}|$ còn lớn hơn $\alpha$, thêm $(B - 1) N$ số không vào bảng và thay $N$ bằng $BN$
3. đặt $g = a$, và bắt đầu với hình lập phương gồm cả $N$ số
4. với một hình lập phương: nếu trung bình của $|a_j|$ trên nó lớn hơn $\alpha$, thì đó là một hình lập phương dừng. Khi đó đặt $g_j$ bằng trung bình của $a$ trên nó với mỗi $j$ trong nó. Nếu không, làm bước 4 cho từng con của nó, nếu nó có nhiều hơn một số
5. trả về $g$ và các hình lập phương dừng; $b = a - g$
:::

Bước 2 là cần thiết vì một hình lập phương dừng có thể lớn hơn hình lập phương của bảng. Số bước không quá một hằng số nhân với giá trị cuối của $N$.

```go file=examples/N13/singular/singular.go region=decompose
F, S := sums(a)
for F[len(a)] > alpha*float64(len(a)) {
    a = append(a[:len(a):len(a)], make([]float64, (kids-1)*len(a))...)
    F, S = sums(a)
}
g = append(g, a...)
var cut func(lo, size int)
cut = func(lo, size int) {
    hi, n := lo+size, float64(size)
    if F[hi]-F[lo] > alpha*n {
        for j := lo; j < hi; j++ {
            g[j] = (S[hi] - S[lo]) / n
        }
        stop = append(stop, Run{lo, size})
    } else if size > 1 {
        for q := lo; q < hi; q += size / kids {
            cut(q, size/kids)
        }
    }
}
cut(0, len(a))
```

Với các đạo hàm cấp hai ta làm việc trên hình xuyến, với các hàm có chu kỳ $1$ theo $x_1$ và $x_2$. Ở đó $R_j$ nhân hệ số $\hat f(k)$ với $-i k_j / |k|$ cho $k \ne 0$ và với $0$ cho $k = 0$. Nếu $f = \Delta u$, thì $f$ có trung bình $0$, và $\partial_i \partial_j u = -R_i R_j f$ như trong @eq:hcz-second-derivatives.

::: algorithm alg:hcz-riesz (Phép biến đổi Riesz trên một xuyến)
1. đầu vào: các giá trị $f(\frac pN, \frac qN)$ với $0 \le p, q < N$, với $N = 2^m$, và $j \in \{1, 2\}$
2. tính biến đổi Fourier rời rạc $F(k)$ với $k_1, k_2 \in \{-\frac N2, \dots, \frac N2 - 1\}$
3. thay $F(k)$ bằng $-i \frac{k_j}{|k|} F(k)$ với $k \ne 0$, và thay $F(0)$ bằng $0$
4. trả về biến đổi ngược
:::

```go file=examples/N13/singular/singular.go region=riesz
return Multiply(f, n, func(k1, k2 float64) complex128 {
    if k1 == 0 && k2 == 0 {
        return 0
    }
    k := [2]float64{k1, k2}
    return complex(0, -k[j-1]/math.Hypot(k1, k2))
})
```

Với biến đổi nhanh việc này cần $O(N^2 \log N)$ bước. Kết quả chính xác với các đa thức lượng giác có tần số dưới $\frac N2$. Với $f$ có trung bình $0$ các phép thử xác nhận $R_1^2 f + R_2^2 f = -f$ đến $12$ chữ số. Trong @exr:hcz-compute bạn dùng chương trình này để so sánh các chuẩn của $\partial_1 \partial_2 u$ và $\Delta u$ trong $L^p$.

::: check chk:hcz-computing
1. Áp dụng @alg:hcz-decomposition cho bảng $3, -1, 0, 0$ trên đường thẳng với $\alpha = \frac32$.
2. Thuật toán tìm ra những hình lập phương nào cho bảng $1$ với $N = 1$, $B = 4$ và $\alpha = \frac18$?
3. Với $f(x) = \cos 2\pi (3 x_1 + 4 x_2)$ thì $R_1 f$ là hàm nào trên xuyến?
:::
