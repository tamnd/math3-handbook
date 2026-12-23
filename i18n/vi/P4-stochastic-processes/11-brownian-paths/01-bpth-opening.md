---
title: Quỹ đạo gồ ghề đến mức nào
source: content/P4-stochastic-processes/11-brownian-paths/01-bpth-opening.md
source_hash: "98ad8ed0"
translator: agent
reviewed_by: ""
---

Cho $B$ là một chuyển động Brown như trong @def:brown-brownian. Với $0 < h \le 1$, ta xét số gia lớn nhất trên một khoảng thời gian $h$ trong khoảng đơn vị,
$$ M(h) = \max_{0 \le t \le 1 - h} \lvert B_{t+h} - B_t \rvert . $$
Một số gia cố định có phân phối $N(0, h)$, nên cỡ của nó là $\sqrt h$. Cực đại được lấy trên nhiều số gia nên lớn hơn. @alg:bpth-modulus tìm nó trên lưới của một quỹ đạo mô phỏng.

::: algorithm alg:bpth-modulus (Các số gia lớn nhất của một quỹ đạo)
```go file=examples/P4/bmpaths/bmpaths.go region=modulus
// Largest takes a path on a grid and returns the largest |B(t+h) - B(t)| over
// the grid times t, where h is w steps of the grid.
func Largest(b []float64, w int) float64 {
    top := 0.0
    for k := w; k < len(b); k++ {
        top = max(top, math.Abs(b[k]-b[k-w]))
    }
    return top
}

// LargestIncrements takes a path at the times k/2^n. It returns the largest
// increments for h = 2^-j with j = 0, ..., n.
func LargestIncrements(b []float64) []float64 {
    var out []float64
    for w := len(b) - 1; w >= 1; w /= 2 {
        out = append(out, Largest(b, w))
    }
    return out
}

// Levy returns sqrt(2 h log(1/h)).
func Levy(h float64) float64 { return math.Sqrt(2 * h * math.Log(1/h)) }
```
:::

::: lean alg:bpth-modulus
:::

Bảng sau cho một quỹ đạo mô phỏng với $2^{20}$ bước, từ hạt giống Go $1$. Cực đại chỉ được lấy trên các thời điểm lưới $t$.

| $h$ | $M(h)$ | $M(h) / \sqrt h$ | $\sqrt{2 \log(1/h)}$ | thương của hai cột cuối |
| --- | --- | --- | --- | --- |
| $2^{-4}$ | $0.97398$ | $3.896$ | $2.355$ | $1.654$ |
| $2^{-8}$ | $0.21252$ | $3.400$ | $3.330$ | $1.021$ |
| $2^{-12}$ | $0.06699$ | $4.287$ | $4.079$ | $1.051$ |
| $2^{-16}$ | $0.01945$ | $4.978$ | $4.710$ | $1.057$ |
| $2^{-20}$ | $0.00480$ | $4.915$ | $5.266$ | $0.933$ |

Cột thứ ba không ổn định: số gia lớn nhất không có cỡ $\sqrt h$. Cột thứ tư là một phỏng đoán. Có $1/h$ số gia rời nhau, và giá trị lớn nhất của $n$ biến $N(0, 1)$ độc lập nằm gần $\sqrt{2 \log n}$. Từ $h = 2^{-8}$ trở đi, cột cuối nằm gần $1$. Ở hàng cuối, cực đại chỉ được lấy trên $2^{20}$ bước rời nhau, nên nó bỏ sót các số gia bắt đầu giữa hai thời điểm lưới.

Chương này đặt ra ba câu hỏi.

1. *Thang nhỏ.* Với hầu hết mọi quỹ đạo, thương $M(h) / \sqrt{2 h \log(1/h)}$ có gần $1$ với mọi $h$ đủ nhỏ không? @sec:bpth-modulus trả lời là có.
2. *Thời gian lớn.* Tại một thời điểm cố định $t$, giá trị $B_t$ có cỡ $\sqrt t$. Dọc đường đi, nó lớn đến đâu? @sec:bpth-lil tìm ra cận $\sqrt{2 t \log \log t}$, và phép nghịch đảo thời gian biến cận này thành cỡ của quỹ đạo gần một thời điểm cố định.
3. *Hình dạng.* Quỹ đạo đi lên, đổi hướng và triệt tiêu ở đâu? Các mục sau bàn về các khoảng đơn điệu, các cực đại địa phương, các điểm tăng và các không điểm.

Mỗi câu trả lời đúng hầu chắc chắn: các quỹ đạo không có tính chất đó nằm trong một biến cố có xác suất $0$. Tại một thời điểm cố định $t$, chỉ một xác suất là đủ để quyết định. Để có kết quả cho mọi thời điểm cùng lúc, ta cần một biến cố không đáng kể không phụ thuộc vào $t$, trong khi có không đếm được thời điểm. Phần lớn công sức của chương này dành cho bước đó, và @fig:bpth-map cho thấy các kết quả phụ thuộc vào nhau như thế nào.

::: figure fig:bpth-map {fig=p4-bpth-map width=1.0}
Sơ đồ của chương. Luật 0-1 của Mục 11.2 cho các kết quả về không điểm và cực đại. Hai cận chính xác của các Mục 11.3 và 11.4 dùng đuôi Gauss và các bổ đề Borel-Cantelli.
:::

Từ @sec:bpth-modulus trở đi, ta giả sử $B_0 = 0$ và quỹ đạo liên tục với mọi $\omega$. Nếu điều này sai trên một biến cố không đáng kể, ta thay quỹ đạo ở đó bằng hằng số $0$. Việc này không làm thay đổi khẳng định nào về hầu hết mọi quỹ đạo.

::: check chk:bpth-opening
1. Với $h = 1$, thương $M(h) / \sqrt h$ có phân phối nào?
2. Hãy dùng phép co giãn $c^{-1/2} B_{ct}$ để biểu diễn số gia lớn nhất trên một khoảng thời gian $h$ trong $[0, T]$ qua $M(h/T)$.
3. Vì sao cực đại trên mọi $t$ ít nhất cũng lớn bằng cực đại trên các thời điểm lưới?
:::
