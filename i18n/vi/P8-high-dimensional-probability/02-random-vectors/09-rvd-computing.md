---
title: "Tính toán"
source: content/P8-high-dimensional-probability/02-random-vectors/09-rvd-computing.md
source_hash: "17f34054"
translator: agent
reviewed_by: ""
---

Làm thế nào để lấy một điểm ngẫu nhiên của mặt cầu hay của hình cầu? Lấy một điểm của hình lập phương $[-1, 1]^n$ thì dễ, và ta có thể loại các điểm nằm ngoài hình cầu. Trong số chiều $3$, hình cầu chiếm $52$ phần trăm thể tích của hình lập phương, nhưng trong số chiều $20$ nó chỉ chiếm phần $2.5 \cdot 10^{-8}$. @lem:rvd-direction cho một phương pháp trong mọi số chiều.

::: algorithm alg:rvd-sphere (Một điểm ngẫu nhiên của mặt cầu và của hình cầu)
Đầu vào: số chiều $n \ge 1$.

1. Lấy $n$ số chuẩn tắc độc lập $x = (x_1, \ldots, x_n)$, và tính $r = \lvert x \rvert$. Nếu $r = 0$ thì lấy lại.
2. Với mặt cầu, trả về $\theta = x / r$.
3. Với hình cầu, lấy $u$ có phân phối đều trên $[0, 1]$, và trả về $u^{1/n} \theta$.
:::

```go file=examples/P8/vectors/vectors.go region=sphere
// Sphere returns a random point of the unit sphere of dimension n - 1.
func Sphere(rng *rand.Rand, n int) []float64 {
    x := Gauss(rng, n)
    r := Norm(x)
    for r == 0 { // has the probability 0, and is possible for floats
        x = Gauss(rng, n)
        r = Norm(x)
    }
    for i := range x {
        x[i] /= r
    }
    return x
}

// Ball returns a random point of the unit ball of dimension n.
func Ball(rng *rand.Rand, n int) []float64 {
    x := Sphere(rng, n)
    r := math.Pow(rng.Float64(), 1/float64(n))
    for i := range x {
        x[i] *= r
    }
    return x
}
```

Bước 2 đúng theo @lem:rvd-direction. Với bước 3, ta dùng tọa độ cực (@thm:cvar-polar). Độ dài và hướng của một điểm có phân phối đều trong hình cầu độc lập với nhau, và hướng có phân phối đều. Độ dài không vượt quá $\rho$ với xác suất $\rho^n = \mathbb{P}(u^{1/n} \le \rho)$. Khi $n$ lớn, $u^{1/n}$ gần $1$, như trong @ex:rvd-ball-shell.

::: example ex:rvd-sample (Độ dài và góc của một mẫu)
Hàm `LengthsAndAngles` lấy các cặp vectơ Gauss chuẩn tắc với hạt giống $1$. Hàm này ghi lại độ dài của vectơ thứ nhất và góc giữa hai vectơ.

| $n$ | số cặp | độ dài trung bình | độ lệch chuẩn | nhỏ nhất và lớn nhất | góc trung bình | độ lệch chuẩn |
| --- | --- | --- | --- | --- | --- | --- |
| $3$ | $200000$ | $1.594$ | $0.673$ | $0.04$, $5.46$ | $90.0^\circ$ | $39.1^\circ$ |
| $100$ | $20000$ | $9.974$ | $0.703$ | $7.23$, $12.93$ | $90.0^\circ$ | $5.75^\circ$ |
| $1000$ | $2000$ | $31.640$ | $0.716$ | $28.64$, $34.22$ | $90.0^\circ$ | $1.79^\circ$ |

Các độ dài trung bình phù hợp với @ex:rvd-gaussian-length, chỉ sai khác do sai số lấy mẫu. Với $N$ cặp, sai số này có cỡ $0.7 / \sqrt N$, ở đây là $0.0016$, $0.005$ và $0.016$. Độ lệch chuẩn của độ dài hầu như không thay đổi. Với hai số chiều lớn, độ lệch chuẩn của góc gần với một radian chia cho $\sqrt n$.
:::

Khoảng cách giữa hai vectơ Gauss chuẩn tắc độc lập có phân phối của $\sqrt2 \, \lvert g \rvert$. Vậy mọi khoảng cách trong một đám mây điểm đều gần $\sqrt{2n}$, nếu số điểm nhỏ so với một hàm mũ của $n$. Khi đó, với một điểm cho trước, điểm gần nó nhất hầu như không gần hơn điểm xa nó nhất.

::: check chk:rvd-computing
1. Vì sao một điểm có phân phối đều trong hình lập phương $[-1, 1]^n$, chia cho độ dài của nó, không có phân phối đều trên mặt cầu?
2. Làm thế nào để lấy một điểm có phân phối đều trong tập $\{ x \in \mathbb{R}^n : 1 \le \lvert x \rvert \le 2 \}$?
:::
