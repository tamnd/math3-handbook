---
title: Tính loại của phương trình
source: content/N9-partial-differential-equations/01-examples-classification/08-pcl-computing.md
source_hash: "1b8a0ac8"
translator: agent
reviewed_by: ""
---

Gói `examples/N9/classify` tìm loại của một phương trình tại một điểm, và sự tăng của sai số trong bài toán Hadamard.

::: algorithm alg:pcl-type (Loại tính từ các trị riêng)
Đầu vào: ma trận đối xứng $M = (a_{ij})$ của ký hiệu tại một điểm, và một dung sai $\varepsilon > 0$. Đầu ra: các số $n_+$, $n_-$, $n_0$ và loại.

1. Tính các trị riêng $\lambda_1, \dots, \lambda_n$ của $M$ bằng các phép quay Jacobi.
2. Đặt $m = \max_i |\lambda_i|$. Nếu $m = 0$, trả về “không có cấp 2”.
3. Đếm $\lambda_i$ là bằng không nếu $|\lambda_i| \le \varepsilon m$, và đếm dấu của các trị riêng còn lại.
4. Trả về loại theo @def:pcl-types-n, hoặc “không loại nào” nếu các số đếm không khớp với loại nào.
:::

Một phép quay Jacobi làm cho một phần tử ngoài đường chéo bằng $0$. Sau vài lượt quét qua mọi cặp, ma trận là ma trận chéo, sai khác một sai số làm tròn. Không có dung sai, sai số làm tròn có thể làm đổi loại của một ma trận parabolic. Hàm `classify` làm bước 4.

```go file=examples/N9/classify/classify.go region=type
// classify returns the type for the numbers of positive, negative and
// zero eigenvalues.
func classify(pos, neg, zero int) string {
    n := pos + neg + zero
    switch {
    case zero == n:
        return "not of order 2"
    case pos == n || neg == n:
        return "elliptic"
    case zero == 0 && (pos == 1 || neg == 1):
        return "hyperbolic"
    case zero == 1 && (pos == n-1 || neg == n-1):
        return "parabolic"
    }
    return "none"
}
```

Bảng sau cho kết quả của chương trình với $\varepsilon = 10^{-12}$. Dòng cuối là dòng chảy dừng của một chất khí với số Mach $M$, lấy từ @exr:pcl-mach.

| Phương trình | Trị riêng | Loại |
| --- | --- | --- |
| $u_{xx} + 4u_{xy} + u_{yy} = 0$ | $3$, $-1$ | hyperbolic |
| $u_{xx} - 2u_{xy} + u_{yy} = u_x$ | $2$, $0$ | parabolic |
| $y u_{xx} + u_{yy} = 0$ tại $y = -0.25$ | $1$, $-0.25$ | hyperbolic |
| $2(u_{xy} + u_{yz} + u_{zx}) = 0$ | $2$, $-1$, $-1$ | hyperbolic |
| $(1 - M^2) u_{xx} + u_{yy} = 0$ tại $M = 0.8$ | $1$, $0.36$ | eliptic |

Một phép thử của gói kiểm tra @prop:pcl-sylvester: nó so sánh loại của $M$ và $J M J^{\mathsf T}$ với $100$ cặp ngẫu nhiên $M$ và $J$.

## Sự tăng của một sai số

::: algorithm alg:pcl-hadamard (Thừa số tăng trong bài toán Hadamard)
Đầu vào: một tần số $n \ge 1$ và một độ cao $y > 0$. Đầu ra: lôgarit thập phân của thừa số tăng $G = \sinh(ny)/n$.

1. Tính $\log G = ny + \log \frac{1 - e^{-2ny}}{2n}$, công thức này không bị tràn số khi $ny$ lớn.
2. Trả về $\log G / \log 10$.
:::

```go file=examples/N9/classify/classify.go region=growth
// Growth returns the decimal logarithm of sinh(ny)/n for n >= 1, y > 0.
func Growth(n, y float64) float64 {
    return (n*y + math.Log(-math.Expm1(-2*n*y)/(2*n))) / math.Ln10
}
```

Một sai số $\varepsilon \sin nx$ trong dữ kiện $u_y(x, 0)$ cho sai số $\varepsilon G \sin nx$ trong nghiệm tại độ cao $y$. Với $y = 1$, chương trình cho $G = 1.1 \cdot 10^3$ tại $n = 10$ và $G = 1.3 \cdot 10^{41}$ tại $n = 100$. Với thừa số $e^{-10}$ trong dữ kiện Hadamard, số thứ hai trở thành $6.1 \cdot 10^{36}$.

Một lưới với bước $h$ theo $x$ có thể mang các hàm sin tới tần số $\pi/h$. Với $h = 0.1$, $n$ lớn nhất là $31$, với $G = 4.7 \cdot 10^{11}$ tại $y = 1$. Với $h = 0.01$, nó là $314$, với $G = 3.7 \cdot 10^{133}$. Độ chính xác kép có sai số tương đối $10^{-16}$. Vậy lưới mịn hơn lại cho kết quả tệ hơn.

::: pitfall pit:pcl-grid (Một hình vẽ trơn không chứng minh được gì)
Trên một lưới thô, nghiệm tính được của bài toán Hadamard có thể trông trơn và đúng, vì lưới không mang các tần số cao. Hãy tìm loại của phương trình trước, và kiểm tra rằng dữ kiện phù hợp với loại đó. Chia đôi bước lưới và so sánh.
:::

::: check chk:pcl-computing
1. Tại sao @alg:pcl-type so sánh $|\lambda_i|$ với $\varepsilon m$ mà không so với $\varepsilon$?
2. Với $y = 0.1$ và $n = 100$, hãy ước lượng $G$ mà không dùng chương trình.
3. Các trị riêng của $M$ và của $J M J^{\mathsf T}$ có nhất thiết bằng nhau không?
:::
