---
title: "Tính toán"
source: content/T3-analytic-number-theory/12-riemann-hypothesis/09-anrh-computing.md
source_hash: "bf5e4434"
translator: agent
reviewed_by: ""
---

Các chương trình của chương này nằm trong gói `examples/T3/critical`.

## Các điểm Gram và cận Turing

Phương pháp Newton tìm ra $g_n$ sau vài bước, vì $\vartheta'(t)$ gần bằng $\frac12 \log \frac{t}{2\pi}$:

```go file=examples/T3/critical/gram.go region=gram
t := 2 * math.Pi * math.E * math.Max(math.E, float64(n+1))
for {
    slope := math.Log(t/(2*math.Pi)) / 2
    step := (zeta.Theta(t) - math.Pi*float64(n)) / slope
    t -= step
    if math.Abs(step) < 1e-11*t {
        return t
    }
}
```

Để tính cận trên @eq:anrh-turing-method, công thức Simpson lấy tích phân của phần trơn:

```go file=examples/T3/critical/turing.go region=turing
a, b := x[0], x[len(x)-1]
smooth := func(t float64) float64 { return 1 + zeta.Theta(t)/math.Pi }
area := 2 + math.Log(b)/5 + simpson(smooth, a, b, 200)
for _, u := range x[1:] {
    area -= b - u
}
return area / (b - a)
```

::: algorithm alg:anrh-hardy-z (Các không điểm giữa hai độ cao)
**Đầu vào:** các độ cao $0 < a < b$ và một bước $h$.

1. Tính $Z(t)$ với $t = a, a + h, a + 2h, \dots$ tới $b$.
2. Với mỗi cặp điểm liền nhau $t, t'$ có dấu trái nhau:
   | Chia đôi khoảng cho tới khi nó ngắn hơn độ chính xác mong muốn, và mỗi lần lấy nửa có đổi dấu.
3. Chứng minh các dấu tại những điểm nằm giữa hai không điểm liền nhau của danh sách bằng @eq:anzf-em-bound.

**Đầu ra:** một danh sách các không điểm trên đường tới hạn, mỗi không điểm đều được chứng minh. Danh sách có thể không đầy đủ.
:::

## Mọi không điểm tới 1 000

Chương trình tìm được 649 không điểm tới 1 000. Các điểm nằm giữa những không điểm liền nhau và ở hai đầu có dấu đã được chứng minh, nên có ít nhất 649 không điểm trên đường tới hạn. Với các không điểm ở trên 1 000, ta tính cận $U$ cho $N(1000)$:

| $x_m$ | 1005 | 1010 | 1020 | 1030 |
| --- | --- | --- | --- | --- |
| $U$ | 650.0475 | 649.8188 | 649.6546 | 649.5989 |

Khoảng đầu tiên quá ngắn. Với $x_m = 1010$, ta có $U < 650$. Theo @alg:anrh-turing, có đúng 649 không điểm với $0 < \gamma_\rho \le 1000$. Tất cả đều nằm trên đường tới hạn, và chúng là các không điểm đơn. Lệnh `go test ./T3/critical/ -args -long` chạy các phép kiểm tra này và các phép kiểm tra cho những bảng khác của chương. Lần chạy này mất 34 giây trên một máy chủ có 6 nhân.

Các dấu đi kèm với một cận cho sai số của công thức Euler-Maclaurin. Sai số làm tròn của các số dấu phẩy động được ước lượng, nhưng ước lượng này không được chứng minh.

## Khoảng cách giữa hai không điểm liền nhau

Khoảng cách trung bình giữa các không điểm ở gần độ cao $t$ xấp xỉ bằng $\frac{2\pi}{\log(t/2\pi)}$. Ta chuẩn hóa:
$$ \delta_n = (\gamma_{n+1} - \gamma_n) \, \frac{1}{2\pi} \log \frac{\gamma_n}{2\pi} . $$ {#eq:anrh-spacing}
649 không điểm tới 1 000 cho 648 giá trị của $\delta_n$. Trung bình của chúng là 0.998. Giá trị nhỏ nhất là 0.236, tại $\gamma_n = 750.656$, và giá trị lớn nhất là 2.201, tại $\gamma_n = 650.669$. Chỉ có 45 trong số 648 giá trị nhỏ hơn $\frac12$. Với các điểm ngẫu nhiên độc lập, số giá trị như vậy được kỳ vọng là khoảng 255. Các không điểm dường như đẩy nhau (@fig:anrh-spacing).

::: figure fig:anrh-spacing {fig=t3-anrh-spacing width=0.9}
Các khoảng cách chuẩn hóa $\delta_n$ của 1 000 không điểm đầu tiên. Đường cong nét liền: mật độ $\frac{32}{\pi^2} u^2 e^{-4u^2/\pi}$. Đó là công thức của Wigner cho khoảng cách giữa hai trị riêng liền nhau của các ma trận Hermite ngẫu nhiên, một xấp xỉ tốt của phân phối chính xác. Đường cong nét đứt: $e^{-u}$ cho các điểm độc lập.
:::

Đường cong nét liền ứng với hai điểm liền nhau. Mật độ @eq:anrh-pair-density đếm mọi cặp không điểm, nên nó là một hàm khác.

Hai không điểm có thể ở gần nhau hơn nhiều. Năm 1956, Lehmer phát hiện rằng $Z(t)$ có các không điểm tại $7005.06287$ và $7005.10056$ [@lehmer1956]. Giữa chúng, $|Z(t)|$ luôn nhỏ hơn $0.00397$, và khoảng cách chuẩn hóa là 0.0421. Nếu đường cong quay lại sớm hơn một chút, thì trên đường tới hạn sẽ thiếu hai không điểm.

::: check chk:anrh-computing
1. Vì sao $x_m = 1005$ chưa đủ cho chứng minh?
2. Chương trình với bước 0.1 bỏ sót cặp không điểm của Lehmer. Phương pháp Turing cho thấy điều đó như thế nào?
:::
