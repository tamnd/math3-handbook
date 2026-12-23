---
title: "Tính toán"
source: content/N13-harmonic-analysis/11-restriction/09-hrs-computing.md
source_hash: "c85db81c"
translator: agent
reviewed_by: ""
---

## Toán tử thác triển qua một tổng

Trên đường tròn đơn vị ta viết $\omega_j = (\cos\theta_j, \sin\theta_j)$ với $\theta_j = \frac{2\pi j}{M}$. Tích phân $Eg(x)$ là tích phân của một hàm trơn tuần hoàn theo $\theta$ nếu $g$ trơn. Với các tích phân như vậy, một tổng có các trọng số bằng nhau có sai số nhỏ.

::: algorithm alg:hrs-extension (Thác triển của một hàm trên đường tròn)
Đầu vào: một hàm $g$ trên đường tròn đơn vị, một điểm $x \in \mathbb{R}^2$, và số nút $M$.

1. Đặt $s = 0$.
2. Với $j = 0, 1, \dots, M - 1$: cộng $g(\omega_j) \, e^{2\pi i x \cdot \omega_j}$ vào $s$.
3. Giá trị xấp xỉ của $Eg(x)$ là $\frac{2\pi}{M} \, s$.
:::

Ta cần bao nhiêu nút? Hàm dưới dấu tích phân chứa hàm $e^{2\pi i |x| \cos\theta}$ của $\theta$. Các hệ số Fourier của hàm này chỉ nhỏ với các tần số vượt quá $2\pi|x|$. Vậy $M$ phải lớn hơn $2\pi|x|$. Với $g = 1$ và $|x| = 10$ giá trị chính xác là $2\pi J_0(20\pi) = 0.4463$, và $2\pi|x| \approx 62.8$. Tại $x = (10, 0)$ tổng với $M = 60$ nút có sai số lớn hơn $2$. Với $M = 100$ sai số tại $x = (6, 8)$ nhỏ hơn $10^{-9}$.

```go file=examples/N13/restriction/extension.go region=extension
var s complex128
for j := range m {
    theta := 2 * math.Pi * float64(j) / float64(m)
    phase := 2 * math.Pi * (x[0]*math.Cos(theta) + x[1]*math.Sin(theta))
    s += g(theta) * cmplx.Rect(1, phase)
}
return complex(2*math.Pi/float64(m), 0) * s
```

Với tổng này ta có thể vẽ hai phép thử của Mục 11.3 (@fig:hrs-extension).

::: figure fig:hrs-extension {fig=n13-hrs-extension width=0.95}
Môđun $|Eg(x)|$ trong hình vuông $|x_1|, |x_2| \le 6$, được tính bằng các tổng như trong @alg:hrs-extension. Trái: $g = 1$. Các vành khăn giảm như $|x|^{-1/2}$ theo mọi hướng. Phải: $g = 1$ trên cung $|\theta| \le \frac14$ và bằng $0$ ở nơi khác. Phần lớn khối lượng nằm trong một ống dọc theo hướng $(1, 0)$ của điểm giữa của cung.
:::

Với một mặt cầu trong $\mathbb{R}^3$ ta dùng được cùng loại tổng đó, với các nút và các trọng số trên mặt cầu. Phép thử so sánh nó với $\frac{2\sin(2\pi|x|)}{|x|}$ trong @ex:hrs-constant.

## Tính lũy thừa bậc bốn bằng cách đếm

Với các đa thức có tần số trong $\mathbb{Z}^2$ ta không cần tích phân nào. Ta tính các hệ số $b_m$ của $P^2$ và dùng @eq:hrs-energy.

::: algorithm alg:hrs-energy (Chuẩn trong $L^4$ nhờ đếm các tổng)
Đầu vào: một tập hữu hạn $\Lambda \subset \mathbb{Z}^2$ và các số nguyên $c_k$ với $k \in \Lambda$.

1. Tạo một bảng rỗng $b$ có các khóa trong $\mathbb{Z}^2$ và có giá trị $0$ với mỗi khóa mới.
2. Với mọi cặp $(k, l) \in \Lambda \times \Lambda$: cộng $c_k c_l$ vào $b_{k + l}$.
3. Tổng của $b_m^2$ theo mọi khóa $m$ là $\lVert P \rVert_4^4$ với $P = \sum c_k e^{2\pi i k \cdot x}$.
:::

```go file=examples/N13/restriction/energy.go region=energy
b := map[Point]int{}
for k, ck := range c {
    for l, cl := range c {
        b[Point{k.X + l.X, k.Y + l.Y}] += ck * cl
    }
}
sum := 0
for _, v := range b {
    sum += v * v
}
return sum
```

Với $N$ điểm thuật toán này cần $N^2$ bước và không có phép làm tròn nào. Với đường tròn $|k| = 5$ và $c_k = 1$ nó trả về $396$.

::: check chk:hrs-computing
1. Với mỗi $M$, @alg:hrs-extension tính chính xác cái gì: toán tử thác triển của độ đo nào?
2. Số $M$ phải lớn ít nhất bao nhiêu để có một hình vẽ của $|Eg|$ trên hình tròn $|x| \le 50$?
3. Với một điểm $k$ có $c_k = 2$, @alg:hrs-energy trả về giá trị nào?
:::
