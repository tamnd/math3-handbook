---
title: "Bức tranh tiệm cận"
source: content/D5-coding-theory/04-bounds/06-cbd-asymptotic.md
source_hash: "17a84c33"
translator: agent
reviewed_by: ""
---

Với độ dài 100, mỗi cận là một con số. Với các mã dài, ta so sánh các tốc độ, và mỗi cận trở thành một đường cong. Cố định $q$ và một khoảng cách tương đối $\delta$ với $0 < \delta < 1$, và đặt
$$ \alpha_q(\delta) = \limsup_{n \to \infty} \frac{1}{n} \log_q A_q(n, \lceil \delta n \rceil) . $$ {#eq:cbd-alpha}
Đây là tốc độ tốt nhất mà các mã dài tùy ý với khoảng cách tương đối ít nhất $\delta$ có thể tiến gần tới. Như trước, $\theta = 1 - 1/q$, và $h_q$ là hàm entropy $q$-phân (@def:chan-entropy).

::: theorem thm:cbd-asymptotic (Các cận cho mã dài) {lean="none: dựa trên thm:chan-ball-entropy"}
Cho $q \ge 2$ và $0 < \delta < \theta$.

1. Với mọi $n \ge 1$, ta có $A_q(n, \lceil \delta n \rceil) \ge q^{(1 - h_q(\delta)) n}$. Nếu $q$ là một lũy thừa của số nguyên tố và $\delta n > 1$ thì có một mã tuyến tính độ dài $n$ trên $\mathbb{F}_q$ có khoảng cách tương đối ít nhất $\delta$. Mã này có tốc độ ít nhất $1 - h_q(\delta)$.
2. Các cận trên của chương này cho
$$ \alpha_q(\delta) \le \min \Bigl\{ 1 - \delta , \; 1 - h_q\Bigl( \frac{\delta}{2} \Bigr) , \; 1 - \frac{\delta}{\theta} \Bigr\} . $$ {#eq:cbd-asymptotic-upper}

Vậy $1 - h_q(\delta) \le \alpha_q(\delta)$, và $\alpha_q(\delta)$ không vượt quá mỗi số trong ba số trong ngoặc.
:::

::: proof
Đặt $d = \lceil \delta n \rceil$, khi đó $1 \le d \le n$ và $d - 1 < \delta n \le d$.

*Cận dưới.* Đặt $x = (d - 1)/n$. Khi đó $0 \le x < \delta < \theta$. Theo @thm:chan-ball-entropy và vì $h_q$ tăng trên $[0, \theta]$ (@prop:chan-entropy-increasing),
$$ V_q(n, d - 1) \le q^{h_q(x) n} \le q^{h_q(\delta) n} . $$ {#eq:cbd-ball-upper}
Bây giờ @thm:cbd-gv cho khẳng định thứ nhất.

Với mã tuyến tính, $\delta n > 1$ cho $d \ge 2$. Điều kiện của @thm:cbd-varshamov thỏa mãn với $k = 1$, vì $d - 2 < n - 1$ và một quả cầu bán kính nhỏ hơn $n - 1$ không phải là toàn bộ không gian các từ độ dài $n - 1$. Cho $k \le n - 1$ là số chiều lớn nhất mà điều kiện còn thỏa mãn. Khi đó $V_q(n - 1, d - 2) \ge q^{n - k - 1}$. Với $k < n - 1$, điều này đúng vì điều kiện không thỏa mãn với $k + 1$, còn với $k = n - 1$ thì vế phải bằng 1. Tiếp theo, phân loại các từ của quả cầu bán kính $d - 1$ quanh 0 theo chữ cái cuối của chúng. Nếu chữ cái này là một trong $q - 1$ chữ cái khác không thì phần còn lại có trọng số nhiều nhất $d - 2$. Nếu nó là 0 thì phần còn lại có trọng số nhiều nhất $d - 1$. Vậy
$$ V_q(n, d - 1) = V_q(n - 1, d - 1) + (q - 1) V_q(n - 1, d - 2) \ge q \, V_q(n - 1, d - 2) \ge q^{n - k} . $$ {#eq:cbd-ball-split}
Cùng với @eq:cbd-ball-upper, ta được $q^k \ge q^n / V_q(n, d - 1) \ge q^{(1 - h_q(\delta)) n}$.

*Singleton.* Theo @thm:cbd-singleton, $\frac{1}{n} \log_q A_q(n, d) \le 1 - \delta + 1/n$, và $1/n \to 0$.

*Hamming.* Đặt $t = \lfloor (d - 1)/2 \rfloor$. Khi đó $t \ge (d - 2)/2 \ge \delta n/2 - 1$ và $t < n/2 \le \theta n$. Với $n \ge 2/\delta$, ta có $0 \le \delta/2 - 1/n \le t/n \le \theta$. Ước lượng dưới trong @thm:chan-ball-entropy và tính đơn điệu của $h_q$ cho
$$ V_q(n, t) \ge \frac{1}{n + 1} \, q^{h_q(t/n) n} \ge \frac{1}{n + 1} \, q^{h_q(\delta/2 - 1/n) n} . $$
Vậy theo @thm:cbd-hamming,
$$ \frac{1}{n} \log_q A_q(n, d) \le 1 - h_q\Bigl( \frac{\delta}{2} - \frac{1}{n} \Bigr) + \frac{\log_q (n + 1)}{n} . $$ {#eq:cbd-hamming-rate}
Khi $n \to \infty$, số hạng cuối dần tới 0, và $h_q$ liên tục, nên vế phải dần tới $1 - h_q(\delta/2)$.

*Plotkin.* Ta có $(d - 1)/\theta < \delta n/\theta < n$, nên @eq:cbd-plotkin-short đúng với $m > (d - 1)/\theta - 1 \ge \delta n/\theta - 3$, vì $d \ge \delta n$ và $1/\theta \le 2$. Vậy $\frac{1}{n} \log_q A_q(n, d) \le 1 - \delta/\theta + (\log_q n + 3)/n$, và số hạng cuối dần tới 0.
:::

@fig:cbd-asymptotic vẽ các cận với $q = 2$. Cận dưới đúng với mọi độ dài, không có số hạng sai số. Các cận trên có số hạng sai số, vì tốc độ của một mã ngắn có thể nằm trên đường cong giới hạn. Mã $[7, 4, 3]$ có $\delta = 3/7$ và $R = 4/7 \approx 0.571$, trong khi $1 - 2\delta = 1/7$.

::: figure fig:cbd-asymptotic {fig=d5-cbd-asymptotic width=1}
Các cận cho mã nhị phân dài. Đường cong của $\alpha_2$ nằm giữa đường cong đậm và đường thấp nhất trong các đường cong còn lại. Có mã trong miền tô bóng. Đường nét đứt và đường chấm gạch được phát biểu ở dưới, không chứng minh.
:::

Với $q = 2$, cận Hamming tốt hơn cận Plotkin khi $\delta$ nhỏ, và hai đường cong cắt nhau tại $\delta \approx 0.313$. Cận Singleton nằm trên đường thẳng Plotkin với mọi $q$, vì $\theta < 1$. Khi $q$ lớn, độ chênh lệch này nhỏ.

## Các cận trên tốt hơn

Hình vẽ còn có hai cận trên nữa. Cận thứ nhất cải thiện cận Hamming với mọi $\delta$. P. Elias và L. A. Bassalygo đã tìm ra nó một cách độc lập.

::: proposition prop:cbd-elias (Cận Elias-Bassalygo, chỉ phát biểu) {lean="none: dựa trên prop:ldec-elias-bassalygo"}
Cho $q \ge 2$ và $0 < \delta < \theta$. Khi đó
$$ \alpha_q(\delta) \le 1 - h_q\bigl( \theta - \sqrt{\theta (\theta - \delta)} \bigr) . $$ {#eq:cbd-elias}
Với $q = 2$, số trong ngoặc là $\frac{1}{2} (1 - \sqrt{1 - 2\delta})$.
:::

Chương 13 chứng minh cận này từ một cận cho số từ mã trong một quả cầu, cận đó cũng giới hạn khả năng giải mã danh sách.

::: proposition prop:cbd-mrrw (Cận của McEliece, Rodemich, Rumsey và Welch, chỉ phát biểu) {lean="none: chứng minh cần dáng điệu tiệm cận của các nghiệm của đa thức Krawtchouk, mà Mathlib không có"}
Với $0 < \delta < 1/2$,
$$ \alpha_2(\delta) \le h\Bigl( \frac{1}{2} - \sqrt{\delta (1 - \delta)} \Bigr) . $$ {#eq:cbd-mrrw}
:::

Cận này, từ năm 1977, đến từ quy hoạch tuyến tính, với các đa thức của Chương 10 [@mceliece1977]. Nó nằm dưới cận Elias-Bassalygo khi $\delta > 0.150$, và nằm trên khi $\delta$ nhỏ hơn. Bảng sau so sánh các giá trị với mã nhị phân.

| $\delta$ | Gilbert-Varshamov | Singleton | Plotkin | Hamming | Elias-Bassalygo | @eq:cbd-mrrw |
|:--|:--|:--|:--|:--|:--|:--|
| $0.1$ | $0.531$ | $0.900$ | $0.800$ | $0.714$ | $0.702$ | $0.722$ |
| $0.2$ | $0.278$ | $0.800$ | $0.600$ | $0.531$ | $0.492$ | $0.469$ |
| $0.3$ | $0.119$ | $0.700$ | $0.400$ | $0.390$ | $0.312$ | $0.250$ |
| $0.4$ | $0.029$ | $0.600$ | $0.200$ | $0.278$ | $0.150$ | $0.081$ |

Thuật toán sau tính các số này.

::: algorithm alg:cbd-curves (Các đường cong của các cận)
Đầu vào: $q \ge 2$ và $0 < \delta < \theta$. Đầu ra: cận dưới và các cận trên của $\alpha_q(\delta)$.

1. Tính $h_q(x)$ theo @def:chan-entropy, với giá trị 0 cho các số hạng $0 \log_q 0$.
2. Trả về $1 - h_q(\delta)$ làm cận dưới.
3. Trả về $1 - \delta$, $1 - h_q(\delta/2)$, $1 - \delta/\theta$, vế phải của @eq:cbd-elias và, khi $q = 2$, vế phải của @eq:cbd-mrrw làm các cận trên.
:::

::: lean alg:cbd-curves
:::

```go file=examples/D5/bounds/bounds.go region=curves
theta := 1 - 1/float64(q)
c := Curves{
    GV:        1 - Entropy(q, delta),
    Singleton: 1 - delta,
    Hamming:   1 - Entropy(q, delta/2),
    Plotkin:   1 - delta/theta,
    Elias:     1 - Entropy(q, theta-math.Sqrt(theta*(theta-delta))),
    MRRW:      math.NaN(),
}
if q == 2 {
    c.MRRW = Entropy(2, 0.5-math.Sqrt(delta*(1-delta)))
}
return c
```

## Các mã tốt tiệm cận

::: definition def:cbd-asymptotically-good (Họ mã tốt tiệm cận)
Cho $C_1, C_2, \dots$ là các mã trên cùng một bảng chữ cái cố định, có độ dài dần tới vô cùng. Chúng tạo thành một **họ mã tốt tiệm cận** nếu có các số $R_0 > 0$ và $\delta_0 > 0$ sao cho mọi $C_i$ đều có tốc độ ít nhất $R_0$ và khoảng cách tương đối ít nhất $\delta_0$.
:::

::: lean def:cbd-asymptotically-good
:::

Các mã như vậy gửi một tỉ lệ cố định các ký hiệu thông điệp và sửa một tỉ lệ cố định các lỗi ở mọi độ dài. Theo @thm:cbd-asymptotic, chúng tồn tại với mọi $q$. Ta còn có thể nói hơn thế: phần lớn các mã tuyến tính tạo thành những họ như vậy.

::: proposition prop:cbd-random-good (Các mã tuyến tính ngẫu nhiên là tốt) {lean="none: dựa trên prop:cbd-random-linear"}
Cho $q$ là một lũy thừa của số nguyên tố, $0 < \delta < \theta$ và $0 < \varepsilon < 1 - h_q(\delta)$. Cho $n$ đủ lớn để $k = \lfloor (1 - h_q(\delta) - \varepsilon) n \rfloor \ge 1$. Khi đó một mã $[n, k]_q$ ngẫu nhiên phân phối đều có khoảng cách tương đối ít nhất $\delta$ với xác suất ít nhất $1 - q^{-\varepsilon n}$.
:::

::: proof
Đặt $d_0 = \lceil \delta n \rceil$. Khoảng cách là một số nguyên, nên nó ít nhất là $\delta n$ khi và chỉ khi nó ít nhất là $d_0$. Vì $k \le n$ nên $(q^k - 1)/(q^n - 1) \le q^{k - n}$. Theo @prop:cbd-random-linear và @eq:cbd-ball-upper, xác suất để khoảng cách nhỏ hơn nhiều nhất là
$$ q^{k - n} \, V_q(n, d_0 - 1) \le q^{k - n + h_q(\delta) n} \le q^{-\varepsilon n} . $$
:::

Khi $n$ lớn, tốc độ $k/n$ gần $1 - h_q(\delta) - \varepsilon$ bao nhiêu tùy ý, nên các mã này đến gần đường cong Gilbert-Varshamov. Với $q = 2$, $\delta = 0.11$ và $\varepsilon = 0.05$, tốc độ vào khoảng $0.45$. Với $n = 1000$, một mã ngẫu nhiên không đạt khoảng cách 110 với xác suất nhiều nhất là $2^{-50}$.

Nhưng một mã ngẫu nhiên không cho một bộ giải mã nhanh, và Chương 2 đã cho thấy việc giải mã một mã tuyến tính tổng quát là khó. Việc kiểm tra rằng mã ta đã rút ra có khoảng cách như đã hứa cũng khó.

## Bảng chữ cái lớn

Khi $q$ lớn, các cận tiến lại gần nhau. Vì $x \log_q (q - 1) \le x$ và phần còn lại của $h_q(x)$ là $h(x)/\log_2 q$, ta có
$$ 1 - \delta - \frac{1}{\log_2 q} \le 1 - h_q(\delta) \le \alpha_q(\delta) \le 1 - \delta . $$ {#eq:cbd-large-q}
Vậy với mọi $\delta$ cố định, đường thẳng Singleton là giới hạn của $\alpha_q(\delta)$ khi $q \to \infty$ (@fig:cbd-qary). Khoảng cách đến đường thẳng này giảm chậm. Với $q = 256$ và $\delta = 1/2$, cận dưới là $0.375$ còn đường thẳng ở mức $0.5$.

::: figure fig:cbd-qary {fig=d5-cbd-qary width=1}
Các đường cong Gilbert-Varshamov $1 - h_q(\delta)$ cho bốn bảng chữ cái, và đường thẳng Singleton. Các đường cong dâng lên tới đường thẳng khi $q$ tăng.
:::

::: check chk:cbd-asymptotic
1. Có các mã độ dài 1000 trên $\mathbb{F}_2$ với $d = 200$ và tốc độ $0.25$ không? Với tốc độ $0.55$, có các mã dài tùy ý với $\delta = 0.2$ không?
2. Các mã lặp độ dài $1, 2, 3, \dots$ có tạo thành một họ mã tốt tiệm cận không?
3. Vì sao cận dưới của @thm:cbd-asymptotic cần $\delta < \theta$?
:::
