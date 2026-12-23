---
title: "Sai số lớn nhất nhỏ nhất"
source: content/C6-signal-processing/04-filters/06-fltr-equiripple.md
source_hash: "0ae6b20e"
translator: agent
reviewed_by: ""
---

Biên độ của một bộ lọc loại I là một đa thức theo $x = \cos \omega$. Một đa thức bậc $K$ có thể đến gần $1$ trên một khoảng và gần $0$ trên một khoảng khác đến mức nào?

## Luân phiên trên một tập compact

C1 đã chứng minh cho một khoảng rằng đa thức tốt nhất có sai số với các dấu luân phiên (@thm:bap-equioscillation). Điều này đúng với mọi tập compact và với một trọng số.

Cho $r \ge 1$, và cho $X \subset \mathbb{R}$ là một tập compact có ít nhất $r + 1$ điểm. Cho $f$ và $W$ là các hàm thực liên tục trên $X$ với $W > 0$. Với một đa thức $p$ bậc không quá $r - 1$, tức là có $r$ hệ số, đặt
$$ e(x) = W(x) \big( f(x) - p(x) \big), \qquad \lVert e \rVert = \max_{x \in X} \lvert e(x) \rvert , \qquad E = \min_p \lVert e \rVert . $$ {#eq:fltr-error}
Giá trị nhỏ nhất tồn tại theo @thm:bap-existence, áp dụng cho các hàm liên tục trên $X$ với chuẩn $\max_X W \lvert g \rvert$. Ta nói rằng $e$ *luân phiên* tại các điểm $x_0 < x_1 < \dots < x_r$ của $X$ nếu $e(x_0), \dots, e(x_r)$ có độ lớn $\lVert e \rVert$ và có dấu luân phiên. Nếu $e = 0$ trên $X$, mọi tập gồm $r + 1$ điểm đều được tính.

::: proposition prop:fltr-lower-bound (Cận dưới) {lean="none: Mathlib has no de la Vallee Poussin bound for the error of a best polynomial approximation with alternating signs on a compact set"}
Cho $p$ có bậc không quá $r - 1$, và cho $e(x_0), \dots, e(x_r)$ khác không với dấu luân phiên tại các điểm $x_0 < \dots < x_r$ của $X$. Khi đó $\min_i \lvert e(x_i) \rvert \le E$.
:::

Mệnh đề này mở rộng @prop:bap-de-la-vallee-poussin, và bạn chứng minh nó trong @exr:fltr-lower-bound. Các điểm có thể nằm trong những khoảng khác nhau của $X$, vì một đa thức cũng xác định trong các khe.

::: theorem thm:fltr-alternation (Định lý luân phiên trên một tập compact) {lean="none: Mathlib has no Chebyshev alternation theorem for best uniform approximation by polynomials on a compact set with a weight"}
Cho $r$, $X$, $f$ và $W$ như trên. Một đa thức $p$ bậc không quá $r - 1$ có sai số nhỏ nhất $\lVert e \rVert = E$ khi và chỉ khi $e$ luân phiên tại $r + 1$ điểm của $X$. Có đúng một đa thức như vậy.
:::

Đây là **định lý luân phiên trên tập compact**.

::: proof
*Luân phiên là đủ.* Nếu $e = 0$ thì $E = 0$ và $p$ là tốt nhất. Ngược lại, @prop:fltr-lower-bound cho $\lVert e \rVert = \min_i \lvert e(x_i) \rvert \le E$, và $E \le \lVert e \rVert$ theo định nghĩa.

*Luân phiên là cần.* Cho $p$ là tốt nhất. Nếu $E = 0$ thì không có gì phải chứng minh, nên cho $E > 0$. Các tập $X_+ = \{ e = E \}$ và $X_- = \{ e = -E \}$ compact và rời nhau, và ít nhất một trong hai tập khác rỗng. Hãy đi qua $X_+ \cup X_-$ từ trái sang phải và cắt nó thành các đoạn, sao cho một đoạn mới bắt đầu tại nơi dấu thay đổi. Hai tập có khoảng cách dương, nên số $k$ các đoạn là hữu hạn. Nếu $k \ge r + 1$, lấy một điểm từ mỗi đoạn trong $r + 1$ đoạn liên tiếp, ta được sự luân phiên.

Giả sử $k \le r$. Chọn các số $z_1 < \dots < z_{k-1}$, mỗi số nằm hẳn giữa hai đoạn kề nhau. Đa thức
$$ q(x) = \pm (z_1 - x)(z_2 - x) \cdots (z_{k-1} - x) $$
có bậc $k - 1 \le r - 1$. Nó đổi dấu đúng ở giữa các đoạn, nên với dấu thích hợp ở phía trước, ta có $e(x)\, q(x) > 0$ trên $X_+ \cup X_-$. Ta chỉ ra rằng $p + \varepsilon q$ tốt hơn $p$ khi $\varepsilon > 0$ nhỏ. Sai số của nó là $e - \varepsilon W q$.

Tập $X_0 = \{ x \in X : e(x)\, q(x) \le 0 \}$ compact, và $\lvert e \rvert < E$ trên đó. Vậy $\lvert e \rvert \le E'$ trên $X_0$ với một $E' < E$ nào đó. Chọn $\varepsilon$ nhỏ đến mức $\varepsilon W \lvert q \rvert < E - E'$ trên $X$. Khi đó $\lvert e - \varepsilon W q \rvert < E$ trên $X_0$. Tại các điểm khác của $X$, các số $e$ và $\varepsilon W q$ có cùng dấu và khác $0$. Vậy
$$ \lvert e - \varepsilon W q \rvert < \max( \lvert e \rvert, \varepsilon W \lvert q \rvert ) \le E . $$
Do đó $\lvert e - \varepsilon Wq \rvert < E$ tại mọi điểm của tập compact $X$, và giá trị lớn nhất của nó nhỏ hơn $E$. Điều này mâu thuẫn với cách chọn $p$.

*Tính duy nhất.* Cho $p_1$ và $p_2$ là tốt nhất, với các sai số $e_1$ và $e_2$. Trung bình $\frac12 (p_1 + p_2)$ có sai số $\frac12 (e_1 + e_2)$, nên nó cũng là tốt nhất. Tại $r + 1$ điểm luân phiên của nó, $\frac12 (e_1 + e_2) = \pm E$. Vì $\lvert e_1 \rvert, \lvert e_2 \rvert \le E$, cả hai đều bằng $\pm E$ với cùng dấu, và $p_1 = p_2$ tại $r + 1$ điểm. Một đa thức khác không bậc không quá $r - 1$ có không quá $r - 1$ không điểm, nên $p_1 = p_2$. Nếu $E = 0$ thì $p_1 = f = p_2$ trên $X$, và cách đếm đó vẫn dùng được.
:::

::: example ex:fltr-two-intervals (Bộ lọc với ba hệ số)
Lấy các dải $[0, \frac{\pi}{3}]$ và $[\frac{2\pi}{3}, \pi]$ với $W = 1$. Theo biến $x$ ta có $X = [-1, -\frac12] \cup [\frac12, 1]$, với $f = 0$ ở bên trái và $f = 1$ ở bên phải. Với $p(x) = \frac12 + ax$, các sai số tại $1$ và $\frac12$ là $\frac12 - a$ và $\frac12 - \frac a2$. Chúng có độ lớn bằng nhau và dấu ngược nhau khi $a = \frac23$. Sai số $e = f - p$ là hàm afin trên mỗi khoảng, nên nó lớn nhất ở các đầu mút:

| $x$ | $-1$ | $-\frac12$ | $\frac12$ | $1$ |
| --- | --- | --- | --- | --- |
| $f(x)$ | $0$ | $0$ | $1$ | $1$ |
| $p(x)$ | $-\frac16$ | $\frac16$ | $\frac56$ | $\frac76$ |
| $e(x)$ | $\frac16$ | $-\frac16$ | $\frac16$ | $-\frac16$ |

Sai số luân phiên tại bốn điểm. Bậc 1 nghĩa là $r = 2$, và ba điểm là đủ. Vậy $p$ là đa thức tốt nhất bậc 1, và cũng là đa thức tốt nhất bậc 2. Theo @eq:fltr-type-one, các hệ số của bộ lọc là $(\frac13, \frac12, \frac13)$. Bộ lọc lý tưởng bị cắt $(\frac1\pi, \frac12, \frac1\pi)$ có sai số lớn hơn, $\frac12 - \frac1\pi = 0.182$.
:::

Với một bộ lọc thông thấp, $X = [-1, \cos \omega_s] \cup [\cos \omega_p, 1]$ và $r = K + 1$. Sai số tốt nhất có ít nhất $K + 2$ điểm cực trị cùng độ cao. Một bộ lọc như vậy là một **bộ lọc gợn sóng đều**. Một trọng số hằng trên mỗi dải quy định tỉ số của hai sai số: với $W = 1$ trên dải thông và $W = \frac{\delta_p}{\delta_s}$ trên dải chắn, các sai số lớn nhất có tỉ số $\delta_p : \delta_s$.

## Phương pháp trao đổi

[[remez-algorithm|Thuật toán Remez]] của C1 tìm các điểm luân phiên. Ta chạy nó trên một tập hữu hạn $X$ gồm nhiều tần số trong các dải. Tập này compact, nên @thm:fltr-alternation áp dụng được.

::: algorithm alg:fltr-exchange (Phương pháp trao đổi)
**Đầu vào:** một tập hữu hạn $X$ với các giá trị $f(x)$ và $W(x)$, và số $r$ các hệ số.

1. chọn $r + 1$ điểm $x_0 < \dots < x_r$ của $X$, gọi là tập tham chiếu
2. tìm $p$ bậc không quá $r - 1$ và một số $\delta$ với $W(x_i) \big( f(x_i) - p(x_i) \big) = (-1)^i \delta$ với $i = 0, \dots, r$
3. tính $e = W(f - p)$ trên $X$; dừng nếu $\lVert e \rVert = \lvert \delta \rvert$ trong phạm vi một dung sai
4. giữ lại các điểm của $X$ có $\lvert e \rvert \ge \lvert \delta \rvert$. Gộp các điểm kề nhau có cùng dấu của $e$ thành các đoạn, và lấy từ mỗi đoạn điểm có $\lvert e \rvert$ lớn nhất
5. trong khi còn nhiều hơn $r + 1$ điểm, bỏ điểm đầu hoặc điểm cuối, tùy điểm nào có $\lvert e \rvert$ nhỏ hơn; quay lại bước 2 với các điểm còn lại

**Đầu ra:** $p$ và mức $\lvert \delta \rvert$ của sai số.
:::

Ở bước 2, đặt $\mu_i = \prod_{j \ne i} \frac{1}{x_i - x_j}$. Công thức Lagrange cho phép nội suy tại $x_0, \dots, x_r$ cho thấy $\sum_i \mu_i\, p(x_i)$ là hệ số của $x^r$, nên nó bằng $0$ với một đa thức bậc không quá $r - 1$. Điều này loại $p$ khỏi các phương trình:
$$ \delta = \frac{\sum_i \mu_i\, f(x_i)}{\sum_i (-1)^i \mu_i / W(x_i)} . $$ {#eq:fltr-level}
Dấu của các $\mu_i$ luân phiên, nên mọi số hạng của mẫu số có cùng dấu và mẫu số khác $0$. Sau đó ta tìm $p$ bằng phép nội suy.

```go file=examples/C6/filters/exchange.go region=level
m := len(idx)
mu, y := make([]float64, m), make([]float64, m)
num, den, s := 0.0, 0.0, 1.0
for i, a := range idx {
    mu[i] = 1
    for j, b := range idx {
        if j != i {
            mu[i] /= 2 * (x[a] - x[b])
        }
    }
    num += mu[i] * f[a]
    den += mu[i] * s / v[a]
    s = -s
}
d = num / den
```

Thừa số $2$ giữ các $\mu_i$ trong một phạm vi tốt và bị khử trong $\delta$. Lát cắt `v` chứa các trọng số.

**Vì sao phương pháp dừng.** Cho $\delta \ne 0$, và giả sử bước 3 không dừng. Các điểm tham chiếu cũ có $\lvert e \rvert = \lvert \delta \rvert$ và dấu luân phiên. Vậy có ít nhất $r + 1$ đoạn, và bước 5 kết thúc với $r + 1$ điểm $x_i'$ có dấu luân phiên. Một trong số đó có $\lvert e(x_i') \rvert = \lVert e \rVert > \lvert \delta \rvert$, vì một giá trị lớn nhất không bao giờ bị bỏ khi còn một đầu nhỏ hơn. Cho $\delta'$ là mức tiếp theo và $\mu_i'$ là các tích mới. Trong @eq:fltr-level ta có thể thay $f$ bằng $f - p$, điều này không làm thay đổi tổng ở tử số. Vậy
$$ \lvert \delta' \rvert = \frac{\sum_i \lvert \mu_i' \rvert\, \lvert e(x_i') \rvert / W(x_i')}{\sum_i \lvert \mu_i' \rvert / W(x_i')} . $$ {#eq:fltr-level-grows}
Đây là một trung bình có trọng số của các số không nhỏ hơn $\lvert \delta \rvert$, và một số trong đó lớn hơn. Mức tăng ở mỗi bước, nên không tập tham chiếu nào quay lại. Một tập hữu hạn chỉ có hữu hạn tập tham chiếu, và phương pháp dừng. Khi kết thúc, $e$ luân phiên tại tập tham chiếu, và $p$ là đa thức tốt nhất trên $X$ theo @thm:fltr-alternation. Nếu tập tham chiếu đầu tiên cho $\delta = 0$, hãy chọn một tập khác.

Tập $X$ là một phần của các dải. Vậy $\lvert \delta \rvert$ là một cận dưới của sai số nhỏ nhất trên toàn bộ các dải, và sai số lớn nhất của $p$ trên toàn bộ các dải là một cận trên.

::: example ex:fltr-equiripple (33 và 67 hệ số)
Với các dải của @ex:fltr-kaiser và 33 hệ số, ta có $K = 16$ và $r = 17$. Sau vài bước, mức là $0.02128$, tức là $-33.44$ dB. Sai số có 18 cực trị luân phiên (@fig:fltr-equiripple). Bốn trong số đó là các đầu mút của các dải.

Các dải nằm đối xứng qua $\frac{\pi}{2}$. Vậy cùng với $p(x)$, $1 - p(-x)$ cũng là một đa thức tốt nhất, và tính duy nhất cho $p(x) + p(-x) = 1$. Mọi lũy thừa chẵn của $p$ trừ hằng số $\frac12$ đều triệt tiêu, và hệ số $a_{16}$ cũng vậy. Hai hệ số ở hai đầu bằng $0$, và 31 hệ số cho cùng kết quả.

Với 67 hệ số, mức là $-60.99$ dB, đủ cho yêu cầu của ta. Các số lẻ 65 và 63 cho $-58.01$ dB.
:::

::: figure fig:fltr-equiripple {fig=c6-fltr-equiripple width=1}
Bộ lọc tốt nhất với 33 hệ số cho các dải đến $0.45\pi$ và từ $0.55\pi$. (a) Biên độ. (b) Sai số $1 - A$ trên dải thông và $-A$ trên dải chắn. Tất cả 18 cực trị có độ cao $0.0213$.
:::

::: example ex:fltr-three-methods (Ba phương pháp, một yêu cầu)
Ta chỉ đếm các số lẻ hệ số. Để có 60 dB, phương pháp trao đổi cần 67 hệ số, cửa sổ cần 75 và bình phương tối thiểu cần 83 (@fig:fltr-lengths). Theo @thm:fltr-alternation, không bộ lọc loại I nào với 65 hệ số làm được điều này.

Với cuộc điện thoại, quy tắc của Kaiser cho 99 hệ số để có 40 dB, còn phương pháp trao đổi cần 87. Độ trễ của nó là $43$ mẫu, tức là $5.4$ miligiây.
:::

::: figure fig:fltr-lengths {fig=c6-fltr-lengths width=0.72}
Độ suy giảm của ba thiết kế cho các dải đến $0.45\pi$ và từ $0.55\pi$, theo số hệ số. Hình dạng của mỗi cửa sổ lấy từ quy tắc của Kaiser cho độ dài của nó. Đường mảnh nằm ở 60 dB.
:::

::: check chk:fltr-equiripple
1. Tìm hằng số tốt nhất cho $f(x) = x$ trên $X = [0, 1] \cup [2, 3]$ với $W = 1$. Sai số luân phiên ở đâu?
2. Một sai số có trọng số của một bộ lọc với $K = 3$ có các giá trị $0.2, -0.1, 0.3, -0.2, 0.15$ tại năm điểm tăng dần của $X$. Từ đó suy ra điều gì về sai số nhỏ nhất $E$?
3. Vì sao @thm:fltr-alternation cần điều kiện $X$ có ít nhất $r + 1$ điểm?
:::
