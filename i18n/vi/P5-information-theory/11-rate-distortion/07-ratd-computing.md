---
title: "Tính hàm tốc độ theo độ méo"
source: content/P5-information-theory/11-rate-distortion/07-ratd-computing.md
source_hash: "a5a1acee"
translator: agent
reviewed_by: ""
---

Một bảng độ méo không nhất thiết dẫn đến một công thức ngắn cho $R(D)$. Nhưng $R(D)$ là giá trị nhỏ nhất của một hàm lồi dưới một điều kiện tuyến tính, nên máy tính có thể tìm được số này. Trước hết ta bỏ điều kiện đó. Ta đặt một giá $s > 0$, tính bằng bit, cho mỗi đơn vị độ méo và tìm giá trị nhỏ nhất của $I(p, W) + s \, d(p, W)$.

@fig:ratd-slope cho thấy ý nghĩa của việc này. Mọi điểm $(d(p, W), I(p, W))$ thuộc đường cong $R$ hoặc nằm phía trên đường cong đó. Các kênh thử có $I + s \, d = c$ nằm trên một đường thẳng có hệ số góc $-s$. Giá trị $c$ nhỏ nhất ứng với đường thẳng thấp nhất còn chạm vào đường cong.

::: figure fig:ratd-slope {fig=p5-ratd-slope width=0.8}
Đường cong $R$ của đồng xu có $p = 0.2$ và tiếp tuyến của đường cong với hệ số góc $-\log 9 = -3.17$. Đường thẳng tiếp xúc với đường cong tại $D = 0.1$ và cắt trục tung tại $A(s) = 0.570$. Không có kênh thử nào nằm dưới đường thẳng này.
:::

## Một giá trị nhỏ nhất trên các phân phối

Với một phân phối $r$ trên các câu trả lời và một độ dốc $s > 0$, đặt
$$ Z_r(x) = \sum_{\hat x} r(\hat x) \, 2^{-s \, d(x, \hat x)} , \qquad F(r) = - \sum_x p(x) \log Z_r(x) . $$ {#eq:ratd-free}
Vì $d$ hữu hạn, ta có $0 < Z_r(x) \le 1$. Phân phối $r$ cũng cho một kênh thử
$$ W^r(\hat x \mid x) = \frac{r(\hat x) \, 2^{-s \, d(x, \hat x)}}{Z_r(x)} . $$ {#eq:ratd-tilted}
Kênh này ưu tiên các câu trả lời có độ méo nhỏ, và $s$ càng lớn thì sự ưu tiên càng mạnh.

::: theorem thm:ratd-slope (Một độ dốc) {lean="none: chưa có trong Mathlib"}
Cho $p$ là một phân phối trên $\mathcal{X}$, $d$ là một hàm độ méo và $s > 0$.

1. Các giá trị nhỏ nhất trong dòng sau tồn tại và bằng nhau:
$$ A(s) := \min_W \big( I(p, W) + s \, d(p, W) \big) = \min_r F(r) . $$ {#eq:ratd-slope}
Nếu $r$ là một phân phối tốt nhất thì $W^r$ là một ma trận tốt nhất, và $r$ là phân phối của đầu ra của ma trận này.
2. Đặt $A(0) = 0$. Với mỗi $D > D_{\min}$, ta có $R(D) = \max_{s \ge 0} \big( A(s) - s D \big)$.
:::

::: proof
*Phần 1.* Với một ma trận $W$ và một phân phối $r$, đặt $G(W, r) = \sum_x p(x) D(W_x \,\Vert\, r) + s \, d(p, W)$, trong đó giá trị $\infty$ được phép. Gọi $q$ là phân phối đầu ra của $W$. Theo @lem:cpty-compensation, ta có
$$ G(W, r) = I(p, W) + s \, d(p, W) + D(q \,\Vert\, r) . $$ {#eq:ratd-g-one}
Vậy với $W$ cố định, $r$ tốt nhất là $q$, và giá trị nhỏ nhất là $I(p, W) + s \, d(p, W)$. Bây giờ cố định $r$. Ta thay $s \, d(x, \hat x) = -\log 2^{-s d(x, \hat x)}$ vào và được
$$ G(W, r) = \sum_x p(x) \sum_{\hat x} W(\hat x \mid x) \log \frac{W(\hat x \mid x)}{r(\hat x) \, 2^{-s d(x, \hat x)}} = F(r) + \sum_x p(x) \, D(W_x \,\Vert\, W^r_x) . $$ {#eq:ratd-g-two}
Vậy với $r$ cố định, $W$ tốt nhất là $W^r$, và giá trị nhỏ nhất là $F(r)$.

Các phân phối $r$ tạo thành một tập compact, và $F$ liên tục trên tập đó, nên tồn tại một $r$ tốt nhất. Các kênh thử cũng tạo thành một tập compact, nên tồn tại một $W$ tốt nhất. Cả hai vế của @eq:ratd-slope đều là giá trị nhỏ nhất của $G$ trên mọi cặp $(W, r)$, nên hai vế bằng nhau. Nếu $r$ là tốt nhất thì $W^r$ thỏa mãn $I(p, W^r) + s \, d(p, W^r) + D(q \,\Vert\, r) = F(r) = A(s)$. Tổng của hai số hạng đầu ít nhất là $A(s)$. Vậy $D(q \,\Vert\, r) = 0$, nghĩa là $q = r$, và $W^r$ là tốt nhất.

*Phần 2.* Cho $W$ là một ma trận tốt nhất ứng với $D$. Với $s > 0$, ta có $A(s) \le I(p, W) + s \, d(p, W) \le R(D) + sD$, và với $s = 0$ điều này là rõ ràng. Vậy $R(D) \ge A(s) - sD$ với mọi $s \ge 0$.

Để có đẳng thức, ta cần một đường thẳng đi qua $(D, R(D))$ và không vượt lên trên đường cong. Với $D_1 < D < D_2$, tính lồi nói rằng hệ số góc từ $D_1$ đến $D$ không vượt quá hệ số góc từ $D$ đến $D_2$. Gọi $-s$ là cận trên đúng của các hệ số góc thứ nhất. Khi đó $R(D') \ge R(D) - s(D' - D)$ với mọi $D' \ge D_{\min}$. Vì $R$ không tăng nên $s \ge 0$. Với mỗi ma trận $W$ có độ méo $D'$, ta được $I(p, W) + s D' \ge R(D') + s D' \ge R(D) + sD$. Vậy $A(s) \ge R(D) + sD$.
:::

Làm sao biết một phân phối $r$ là phân phối tốt nhất? Đối với dung lượng, ta đã có phép kiểm tra của @thm:cpty-kkt. Ở đây cũng tương tự. Với mỗi câu trả lời, đặt
$$ c_r(\hat x) = \sum_x p(x) \, \frac{2^{-s \, d(x, \hat x)}}{Z_r(x)} . $$ {#eq:ratd-factor}
Khi đó $\sum_{\hat x} r(\hat x) c_r(\hat x) = \sum_x p(x) \frac{Z_r(x)}{Z_r(x)} = 1$.

::: theorem thm:ratd-kkt (Phép kiểm tra cho phân phối tốt nhất) {lean="none: chưa có trong Mathlib"}
Một phân phối $r$ là tốt nhất trong @eq:ratd-slope khi và chỉ khi $c_r(\hat x) \le 1$ với mọi câu trả lời $\hat x$. Khi đó $c_r(\hat x) = 1$ với mỗi câu trả lời có $r(\hat x) > 0$. Với mỗi phân phối $r$, ta có
$$ F(r) - A(s) \le \log \max_{\hat x} c_r(\hat x) . $$ {#eq:ratd-stop}
:::

::: proof
Cho $r$ và $r'$ là các phân phối. Theo bất đẳng thức Jensen (@prop:jensen-finite) cho lôgarit, ta có
$$ F(r) - F(r') = \sum_x p(x) \log \frac{Z_{r'}(x)}{Z_r(x)} \le \log \sum_x p(x) \frac{Z_{r'}(x)}{Z_r(x)} = \log \sum_{\hat x} r'(\hat x) \, c_r(\hat x) . $$
Tổng cuối cùng không vượt quá giá trị lớn nhất của $c_r$. Với $r'$ là một phân phối tốt nhất, đây là @eq:ratd-stop. Vậy nếu $c_r \le 1$ tại mọi câu trả lời thì $F(r) \le A(s)$.

Ngược lại, giả sử $r$ là tốt nhất. Chuyển một phần $\lambda$ của trọng số sang một câu trả lời $\hat x$, nghĩa là lấy $r_\lambda = (1 - \lambda) r + \lambda \delta_{\hat x}$. Khi đó $Z_{r_\lambda}(x) = Z_r(x) + \lambda (2^{-s d(x, \hat x)} - Z_r(x))$, và đạo hàm của $F(r_\lambda)$ tại $\lambda = 0$ là
$$ - \log e \, \sum_x p(x) \, \frac{2^{-s d(x, \hat x)} - Z_r(x)}{Z_r(x)} = - \log e \, \big( c_r(\hat x) - 1 \big) . $$
Đạo hàm này không thể âm, nên $c_r(\hat x) \le 1$. Trung bình của $c_r$ theo $r$ bằng 1, nên $c_r = 1$ tại mọi câu trả lời có $r > 0$.
:::

::: example ex:ratd-unknown (Câu trả lời “không biết”)
Với một bit cân đối, câu trả lời có thể là 0, 1 hoặc “?”. Một câu trả lời đúng tốn 0, dấu “?” tốn 1, và một bit sai tốn 3. Khi nào ta nên nói “?”?

Viết $z = 2^{-s}$. Do tính đối xứng, ta cho $r$ đặt trọng số $u$ vào mỗi bit và trọng số $1 - 2u$ vào dấu “?”. Khi đó $Z_r(x) = u(1 + z^3) + (1 - 2u) z$ với cả hai $x$. Thừa số của một bit là $\frac{1 + z^3}{2 Z_r}$ và thừa số của “?” là $\frac z{Z_r}$. Vậy ta so sánh $1 + z^3$ với $2z$. Hai số này bằng nhau nếu $(z - 1)(z^2 + z - 1) = 0$. Với $s > 0$, điều đó có nghĩa là $z = \frac{\sqrt 5 - 1}2 = 0.618$ và $s = 0.694$.

Với $s$ lớn hơn, phân phối tốt nhất có $u = \frac12$, và “?” không xuất hiện. Với $s$ nhỏ hơn, phân phối tốt nhất luôn nói “?”. Tại $s = 0.694$, mỗi $u$ trong $[0, \frac12]$ đều vượt qua phép kiểm tra. Vậy đường cong $R$ có một đoạn thẳng với độ dốc này. Đoạn thẳng đi từ điểm $(0.573, 0.296)$ trên đường cong $1 - h(\frac D3)$ đến điểm $(1, 0)$. Trên đoạn này, một hỗn hợp của cả hai loại câu trả lời là tốt nhất.
:::

## Phép lặp

Hai giá trị nhỏ nhất trong chứng minh chỉ ra cách tính. Lấy một phân phối $r$ bất kỳ, chuyển sang $W$ tốt nhất đối với phân phối này, rồi chuyển sang $r$ tốt nhất đối với $W$ đó. Richard Blahut tìm ra phương pháp này năm 1972, cùng với phương pháp cho dung lượng [@blahut1972]. Phân phối mới là $\sum_x p(x) W^r(\hat x \mid x) = r(\hat x) \, c_r(\hat x)$. Vậy mỗi bước lặp nhân từng trọng số với thừa số tương ứng.

```go file=examples/P5/distortion/distortion.go region=step
// Step returns the law after r in the iteration for the source p, the table d
// and the slope -s. It also returns F(r) and a lower bound for the least
// value of F.
func Step(p []float64, d [][]float64, s float64, r []float64) (next []float64, value, low float64) {
    c := make([]float64, len(r)) // the factors
    for x, row := range d {
        z := 0.0
        for a, w := range r {
            z += w * math.Exp2(-s*row[a])
        }
        value -= p[x] * math.Log2(z)
        for a := range r {
            c[a] += p[x] * math.Exp2(-s*row[a]) / z
        }
    }
    next = make([]float64, len(r))
    most := 0.0
    for a, w := range r {
        next[a] = w * c[a]
        most = max(most, c[a])
    }
    return next, value, value - math.Log2(most)
}
```

::: theorem thm:ratd-blahut (Phép lặp Blahut) {lean="none: chưa có trong Mathlib"}
Cho $s > 0$, cho $r_1$ là phân phối đều trên $\hat{\mathcal{X}}$, và đặt $r_{t+1}(\hat x) = r_t(\hat x) \, c_{r_t}(\hat x)$. Khi đó mọi trọng số luôn dương, $F(r_{t+1}) \le F(r_t)$, và với mỗi $t \ge 1$, ta có
$$ 0 \le F(r_t) - A(s) \le \frac{\log \lvert \hat{\mathcal{X}} \rvert}t . $$ {#eq:ratd-blahut}
:::

::: proof
*Không bước nào làm giá trị tăng lên.* Mỗi thừa số $c_r(\hat x)$ dương, nên các trọng số luôn dương. Đặt $W_t = W^{r_t}$. Phân phối đầu ra của ma trận này là $r_{t+1}$. Theo @eq:ratd-g-two và @eq:ratd-g-one, ta có
$$ F(r_{t+1}) \le G(W_t, r_{t+1}) \le G(W_t, r_t) = F(r_t) . $$

*Mức giảm của một bước.* Cho $r^*$ là một phân phối tốt nhất và đặt $Z^* = Z_{r^*}$. Với một câu trả lời có $r^*(\hat x) > 0$, các số $\pi(x \mid \hat x) = p(x) \, 2^{-s d(x, \hat x)} / Z^*(x)$ có tổng $c_{r^*}(\hat x) = 1$. Vậy các số này tạo thành một phân phối trên $\mathcal{X}$, và $\sum_{\hat x} r^*(\hat x) \, \pi(x \mid \hat x) = p(x)$. Đặt $Z_t = Z_{r_t}$ và dùng bất đẳng thức Jensen cho mỗi phân phối $\pi(\cdot \mid \hat x)$, ta được
$$ F(r_t) - A(s) = \sum_{\hat x} r^*(\hat x) \sum_x \pi(x \mid \hat x) \log \frac{Z^*(x)}{Z_t(x)} \le \sum_{\hat x} r^*(\hat x) \log \sum_x \frac{p(x) \, 2^{-s d(x, \hat x)}}{Z_t(x)} . $$
Tổng cuối cùng theo $x$ là $c_{r_t}(\hat x) = \frac{r_{t+1}(\hat x)}{r_t(\hat x)}$.

*Tổng trên các bước.* Cộng bất đẳng thức này với $t = 1, \ldots, T$. Các lôgarit triệt tiêu dần:
$$ \sum_{t=1}^T \big( F(r_t) - A(s) \big) \le \sum_{\hat x} r^*(\hat x) \log \frac{r_{T+1}(\hat x)}{r_1(\hat x)} \le \log \lvert \hat{\mathcal{X}} \rvert , $$
vì $r_{T+1}(\hat x) \le 1$ và $r_1(\hat x) = \frac1{\lvert \hat{\mathcal{X}} \rvert}$. Các khe hở không tăng, nên khe hở cuối cùng không vượt quá trung bình của chúng.
:::

Định lý nói về giá trị $F(r_t)$. Định lý không khẳng định gì về các phân phối $r_t$. Cận @eq:ratd-stop cho ta biết khi nào nên dừng, như trong @sec:cpty-blahut: sau mỗi bước, ta biết một khoảng chứa $A(s)$.

::: example ex:ratd-iteration (Trở lại với đồng xu)
Cho $p = 0.2$ và $s = \log 9$. Điểm xuất phát cân đối $r_1 = (0.5, 0.5)$ có $Z_{r_1}(x) = \frac12 (1 + \frac19) = \frac59$ với cả hai $x$. Các thừa số là $\frac95 (0.8 + \frac{0.2}9) = 1.48$ và $\frac95 (\frac{0.8}9 + 0.2) = 0.52$, nên $r_2 = (0.74, 0.26)$.

| $t$ | 1 | 2 | 3 | 5 | 10 | 20 |
| --- | --- | --- | --- | --- | --- | --- |
| $r_t(1)$ | 0.5 | 0.26 | 0.1820 | 0.1394 | 0.1257 | 0.1250 |
| $F(r_t)$ | 0.84800 | 0.61272 | 0.57840 | 0.57051 | 0.56993 | 0.56993 |
| cận dưới | 0.28240 | 0.46816 | 0.52760 | 0.55942 | 0.56939 | 0.56992 |

Giới hạn là $A(s) = 0.56993$. Với $D = 0.1$, ta được $R(0.1) = A(s) - 0.1 \, s = 0.56993 - 0.31699 = 0.2529$, tức là giá trị của @ex:ratd-coin.
:::

Để vẽ cả đường cong, hãy chạy phép lặp với nhiều độ dốc $s$. Mỗi lần chạy cho một phân phối $r$, và $W^r$ cho một điểm gần đường cong.

::: check chk:ratd-computing
1. Với đồng xu có $p = 0.2$ và với $s = \log 9$, hãy dùng @thm:ratd-kkt để kiểm tra rằng $r = (0.875, 0.125)$ là tốt nhất.
2. Một lần chạy kết thúc với $F(r) = 0.8132$ và $\max c_r = 1.0007$. Số $A(s)$ nằm giữa hai số nào?
3. Cận @eq:ratd-blahut đòi hỏi bao nhiêu bước nếu có 256 câu trả lời và khe hở không được vượt quá 0.01?
4. Trong @ex:ratd-unknown, giả sử một bit sai tốn 2 thay vì 3. Khi nào “?” được dùng?
:::
