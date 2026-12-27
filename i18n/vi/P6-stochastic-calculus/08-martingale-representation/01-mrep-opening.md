---
title: "Lập phương viết thành một tích phân"
source: content/P6-stochastic-calculus/08-martingale-representation/01-mrep-opening.md
source_hash: "4d7d5028"
translator: agent
reviewed_by: ""
---

Biến $B_1^3$ phụ thuộc vào quỹ đạo của $B$ chỉ qua điểm cuối của quỹ đạo. Biến này có phải là một tích phân ngẫu nhiên không? Hãy xét dự đoán tốt nhất về nó tại thời điểm $s \le 1$, tức là martingale $M_s = \mathbb{E}[B_1^3 \mid \mathcal{F}_s]$. Viết $B_1 = B_s + W$ với $W = B_1 - B_s$. Khi đó $W$ độc lập với $\mathcal{F}_s$ và có phân phối $N(0, 1 - s)$, nên $\mathbb{E}[W \mid \mathcal{F}_s] = 0$, $\mathbb{E}[W^2 \mid \mathcal{F}_s] = 1 - s$ và $\mathbb{E}[W^3 \mid \mathcal{F}_s] = 0$. Khai triển lập phương, ta được
$$ M_s = \mathbb{E}[(B_s + W)^3 \mid \mathcal{F}_s] = B_s^3 + 3 (1 - s) B_s . $$ {#eq:mrep-cube-martingale}

Vậy $M_s = f(s, B_s)$ với $f(s, x) = x^3 + 3 (1 - s) x$. Hàm $f$ này thỏa mãn phương trình truyền nhiệt ngược @eq:itof-backward-heat: $\partial_s f = -3x$ và $\frac12 \partial_{xx} f = 3x$. Công thức Itô có biến thời gian (@cor:itof-time) chỉ để lại số hạng chứa $dB$, và $f(0, 0) = 0$, $f(1, x) = x^3$, nên
$$ B_1^3 = \int_0^1 3 (B_s^2 + 1 - s) \, dB_s . $$ {#eq:mrep-cube}
Hàm dưới dấu tích phân $H_s = \partial_x f(s, B_s)$ là độ dốc của dự đoán tốt nhất theo vị trí hiện tại. Phép đẳng cự @eq:itoi-isometry cho phép kiểm tra điều này: vì $\mathbb{E} B_s^4 = 3 s^2$ nên $\mathbb{E} H_s^2 = 9 (2 s^2 + 1)$, và $\int_0^1 9 (2 s^2 + 1) \, ds = 15 = \mathbb{E} B_1^6$. Bình phương thì đơn giản hơn: công thức Itô cho $B_1^2 = 1 + \int_0^1 2 B_s \, dB_s$. Trong cả hai trường hợp, hằng số là trung bình, vì $\int_0^1 H \, dB$ với $H \in L^2(B^1)$ có trung bình $0$.

::: example ex:mrep-cube (Lập phương dọc theo một quỹ đạo)
Lấy một quỹ đạo của $B$ trên $[0, 1]$ gồm $1000$ bước từ bộ sinh của `examples/P6/representation` với hạt giống $2028$. Quỹ đạo kết thúc tại $B_1 = 1.1448$, nên $B_1^3 = 1.5002$. Các tổng trái của $3 (B_{t_k}^2 + 1 - t_k)(B_{t_{k+1}} - B_{t_k})$ kết thúc tại $1.5335$. Hàm dưới dấu tích phân bắt đầu ở $3$, dao động giữa $0.7174$ và $5.3052$, và kết thúc tại $3 B_1^2 = 3.9314$ (@fig:mrep-cube). Nó lớn ở những chỗ quỹ đạo xa $0$. Độ chênh $0.033$ là sai số của tổng trái, mà độ lệch chuẩn của nó trên một lưới có đường kính $h$ vào khoảng $3 \sqrt h = 0.095$.
:::

::: figure fig:mrep-cube {fig=p6-mrep-cube width=0.95 panels=2}
(a) Quỹ đạo của @ex:mrep-cube, gồm $1000$ bước. (b) Hàm dưới dấu tích phân $3 (B_s^2 + 1 - s)$ dọc theo quỹ đạo này, với một đường chấm ở giá trị đầu $3$; nó kết thúc tại $3 B_1^2 = 3.9314$.
:::

::: algorithm alg:mrep-leftsums (Tổng trái của một hàm dưới dấu tích phân)
Hàm `LeftSums` đọc một quỹ đạo $b$ trên lưới $t_k = k/n$ của $[0, 1]$ và một hàm dưới dấu tích phân $h(s, x)$, rồi trả về các tổng riêng của $h(t_k, b_k)(b_{k+1} - b_k)$, tức là các tích phân sơ cấp của Chương 2.

```go file=examples/P6/representation/representation.go region=leftsums
for k := 0; k < n; k++ {
    out[k+1] = out[k] + h(float64(k)*dt, b[k])*(b[k+1]-b[k])
}
```
:::

Phương pháp này thành công vì $\mathbb{E}[B_1^3 \mid \mathcal{F}_s]$ là một hàm trơn của $(s, B_s)$. Với cực đại $\max_{s \le 1} B_s$, dự đoán tốt nhất còn phụ thuộc vào cực đại trong quá khứ, chứ không chỉ vào $(s, B_s)$. Có phải mọi phiếm hàm bình phương khả tích của quỹ đạo là một hằng số cộng với một tích phân theo $B$ không? Mục 8.2 chứng minh rằng đúng là như vậy, và Mục 8.6 chứng tỏ rằng một đồng xu được tung độc lập với $B$ thì không phải là một tích phân như vậy.

::: check chk:mrep-opening
1. Hằng số và hàm dưới dấu tích phân là gì khi $F = B_1$, và khi $F = 5 + 2 B_{1/2}$?
2. Vì sao hằng số $c$ trong $F = c + \int_0^1 H \, dB$ luôn là $\mathbb{E} F$ khi $H \in L^2(B^1)$?
:::
