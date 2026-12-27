---
title: "Một cận cho một lần dùng, và tốc độ hội tụ"
source: content/P5-information-theory/09-channel-coding/04-ccth-one-shot.md
source_hash: "86093cca"
translator: agent
reviewed_by: ""
---

Bộ giải mã điển hình thực hiện ba phép thử, và mỗi phép thử đều lãng phí một phần nào đó. Một phép thử là đủ. Phép thử này so sánh xác suất của đầu ra khi biết từ đã gửi với xác suất của đầu ra khi không biết gì về từ đó.

::: definition def:ccth-density (Mật độ thông tin) {lean="none: chưa có trong Mathlib"}
Cho $W$ là một kênh từ $\mathcal{X}$ đến $\mathcal{Y}$, cho $p$ là một phân phối trên $\mathcal{X}$ và $q = pW$ là phân phối đầu ra tương ứng. Với $q(y) > 0$, **mật độ thông tin** (information density) của $x$ và $y$ là
$$ i(x; y) = \log \frac{W(y \mid x)}{q(y)} . $$ {#eq:ccth-density}
Mật độ này bằng $-\infty$ nếu $W(y \mid x) = 0$. Với $q(y) = 0$ ta cũng đặt $i(x; y) = -\infty$.
:::

Cho $(X, Y)$ có phân phối đồng thời $p(x) W(y \mid x)$. Khi đó $W(Y \mid X) > 0$ và $q(Y) > 0$ với xác suất một, nên $i(X; Y)$ hữu hạn, và $\mathbb{E} \, i(X; Y) = I(p, W)$ theo @prop:mutu-forms. Trong Chương 8 ta đã dùng mật độ này cho một phân phối đầu vào tốt nhất. Ở đây $p$ là một phân phối bất kỳ, và $W$ có thể là một kênh cho một lần dùng hoặc cho cả một khối.

::: theorem thm:ccth-one-shot (Cận kiểm định sự phụ thuộc) {lean="none: chưa có trong Mathlib"}
Cho $W$ là một kênh, $p$ là một phân phối trên $\mathcal{X}$ và $M \ge 2$. Đặt $t = \log \frac{M - 1}2$. Tồn tại một mã với $M$ thông điệp cho một lần dùng $W$ có sai số trung bình không vượt quá
$$ \mathbb{E} \, 2^{- \max(0, \, i(X; Y) - t)} , $$ {#eq:ccth-one-shot}
trong đó $(X, Y)$ có phân phối $p(x) W(y \mid x)$.
:::

Số $t$ bằng $-1$ khi $M = 2$, nên $t$ có thể âm. Cận này lấy từ @polyanskiy2010, và tên gọi (dependence testing bound) nói lên việc mà bộ giải mã làm: bộ giải mã kiểm định xem $x$ và $y$ có phụ thuộc vào nhau hay không.

::: proof
*Các mã.* Lấy ngẫu nhiên các từ mã $X(1), \ldots, X(M)$, mỗi từ có phân phối $p$, sao cho cứ hai từ bất kỳ trong số đó là độc lập.

*Bộ giải mã.* Bộ giải mã lấy $m$ nhỏ nhất với $i(x(m); y) > t$. Nếu không có $m$ nào như vậy, bộ giải mã trả lời 0. Bản thân giá trị $t$ không vượt qua phép thử.

*Sai số của thông điệp $m$.* Để có sai số, phải xảy ra một trong hai biến cố. Biến cố thứ nhất: từ đúng không vượt qua phép thử, tức là $i(X(m); Y) \le t$. Biến cố thứ hai: một từ đứng trước vượt qua phép thử, tức là $i(X(m'); Y) > t$ với một $m' < m$ nào đó. Đối với biến cố thứ nhất, cặp $(X(m), Y)$ có phân phối $p(x) W(y \mid x)$. Đối với biến cố thứ hai, $X(m')$ độc lập với $X(m)$, và $Y$ chỉ phụ thuộc vào $X(m)$ và nhiễu. Vậy $X(m')$ và $Y$ độc lập, với các phân phối $p$ và $q$. Theo cận hợp, trung bình của $\lambda_m$ trên mọi mã không vượt quá
$$ \mathbb{P}\big( i(X; Y) \le t \big) + (m - 1) \, \mathbb{P}\big( i(\tilde X; Y) > t \big) , $$
trong đó $\tilde X$ có phân phối $p$ và độc lập với $Y$. Trung bình của $m - 1$ trên các thông điệp $1, \ldots, M$ là $\frac{M - 1}2 = 2^t$.

*Đổi phân phối.* Nếu $p(x) > 0$ và $i(x; y) > t$ thì $W(y \mid x) > 0$ và $q(y) = W(y \mid x) \, 2^{-i(x; y)}$. Do đó
$$ \mathbb{P}\big( i(\tilde X; Y) > t \big) = \sum_{x, y \, : \, i(x; y) > t} p(x) \, q(y) = \sum_{x, y \, : \, i(x; y) > t} p(x) \, W(y \mid x) \, 2^{-i(x; y)} . $$ {#eq:ccth-change}

*Tổng.* Vậy trung bình trên các mã của sai số trung bình không vượt quá
$$ \sum_{x, y \, : \, i(x; y) \le t} p(x) W(y \mid x) + \sum_{x, y \, : \, i(x; y) > t} p(x) W(y \mid x) \, 2^{t - i(x; y)} . $$
Đây là trung bình của một biến bằng 1 khi $i(X; Y) \le t$, và bằng $2^{-(i(X; Y) - t)}$ khi $i(X; Y) > t$. Vậy tổng này chính là @eq:ccth-one-shot. Ít nhất một mã không tệ hơn trung bình.
:::

Chứng minh chỉ dùng việc cứ *hai* từ mã bất kỳ là độc lập. @sec:ccth-linear dựa vào điều này.

::: corollary cor:ccth-simple (Một dạng đơn giản) {lean="none: chưa có trong Mathlib"}
Với mỗi $\gamma > 0$, mã của @thm:ccth-one-shot có sai số trung bình không vượt quá
$$ \mathbb{P}\big( i(X; Y) \le \log M + \gamma \big) + 2^{-\gamma} . $$ {#eq:ccth-simple}
:::

::: proof
Nếu $i(X; Y) > \log M + \gamma$ thì $i(X; Y) - t > \log M - \log \frac{M - 1}2 + \gamma > \gamma$, và biến trong @eq:ccth-one-shot nhỏ hơn $2^{-\gamma}$. Trong trường hợp ngược lại, biến này không vượt quá 1.
:::

Chương 10 có các đầu ra là số thực. Cho bảng chữ cái đầu vào hữu hạn. Với mỗi đầu vào $x$, cho đầu ra có một mật độ xác suất liên tục từng khúc $W(y \mid x) > 0$ trên $\mathbb{R}$. Khi đó $q(y) = \sum_x p(x) W(y \mid x)$ là một mật độ xác suất dương, và $i(x; y)$ được định nghĩa như trước. Khi biết từ $x^n$, các đầu ra $Y_1, \ldots, Y_n$ là độc lập với các mật độ xác suất $W(y \mid x_j)$. Chứng minh tiếp theo chỉ cần các tích phân theo một biến.

::: corollary cor:ccth-real-output (Đầu ra có mật độ xác suất) {lean="none: chưa có trong Mathlib"}
Lấy một kênh như vậy, một phân phối $p$ trên bảng chữ cái đầu vào của kênh, và $n, M \ge 1$ và $\gamma > 0$. Lấy ngẫu nhiên $M$ từ độc lập, mỗi từ gồm $n$ chữ cái độc lập với phân phối $p$. Với mỗi bảng các từ, có một bộ giải mã sao cho với mỗi thông điệp $m$, trung bình của sai số $\lambda_m$ trên các bảng không vượt quá
$$ \mathbb{P}\Big( \sum_{j=1}^n i(X_j; Y_j) \le \log M + \gamma \Big) + 2^{-\gamma} , $$ {#eq:ccth-real-output}
trong đó các cặp $(X_j, Y_j)$ độc lập với phân phối $p(x) W(y \mid x)$. Vậy ít nhất một bảng có sai số trung bình không vượt quá số này.
:::

::: proof
Đặt $s = \log M + \gamma$. Bộ giải mã lấy $m$ nhỏ nhất với $\sum_j i(x_j(m); y_j) > s$. Như trong chứng minh của @thm:ccth-one-shot, trung bình của $\lambda_m$ không vượt quá
$$ \mathbb{P}\Big( \sum_j i(X_j; Y_j) \le s \Big) + (M - 1) \, \mathbb{P}\Big( \sum_j i(\tilde X_j; Y_j) > s \Big) , $$
trong đó từ $\tilde X^n$ có cùng phân phối với $X^n$ và độc lập với $Y^n$. Theo @thm:markov-inequality, xác suất cuối cùng không vượt quá $2^{-s}$ nhân với trung bình của tích $\prod_j 2^{i(\tilde X_j; Y_j)}$. Tích này có $n$ thừa số độc lập, nên trung bình của tích là tích của $n$ trung bình. Mỗi trung bình đó là
$$ \sum_x p(x) \int q(y) \, \frac{W(y \mid x)}{q(y)} \, dy = \sum_x p(x) \int W(y \mid x) \, dy = 1 . $$
Vậy số hạng thứ hai không vượt quá $(M - 1) \, 2^{-s} < 2^{-\gamma}$. Có hữu hạn bảng, và ít nhất một bảng không tệ hơn trung bình.
:::

Bây giờ áp dụng @cor:ccth-simple cho $n$ lần dùng, tức là cho kênh $W^n$ với các chữ cái độc lập. Mật độ của hai từ là một tổng, $i(x^n; y^n) = \sum_i i(x_i; y_i)$. Các số hạng của tổng độc lập với trung bình $I(p, W)$. Vậy với $R < C$ và một phân phối tốt nhất, luật yếu số lớn chứng minh định lý mã hóa lần thứ hai, không cần các tập điển hình. Chứng minh mới nói lên nhiều hơn, như @fig:ccth-density cho thấy. Sai số đến từ một số ít đầu ra có mật độ trên mỗi chữ cái thấp hơn tốc độ.

::: figure fig:ccth-density {fig=p5-ccth-density width=1.0 panels=2}
Phân phối của $\frac1n i(X^n; Y^n)$ với nhiễu 0.11, hình bên trái với $n = 100$ và hình bên phải với $n = 1000$. Chiều cao của các cột là các xác suất. Đường nét đứt là tốc độ 0.404, và $C = 0.5$. Phần thấp hơn tốc độ được tô màu. Với $n = 100$, tỉ lệ 0.133 của phân phối nằm dưới tốc độ. Với $n = 1000$, tỉ lệ này là 0.0010.
:::

## Tổng chính xác cho kênh đối xứng

Lấy kênh nhị phân đối xứng với nhiễu $p$, trong đó $0 < p < \frac12$, và các bit đầu vào cân đối. Nếu nhiễu lật $t$ trong số $n$ bit thì $i(x^n; y^n) = n + \log \big( p^t (1 - p)^{n - t} \big)$. Vậy @eq:ccth-one-shot trở thành một tổng theo $t$:
$$ \sum_{t=0}^n \binom nt \min\Big( p^t (1 - p)^{n - t} , \; (M - 1) \, 2^{-n-1} \Big) . $$ {#eq:ccth-bsc-sum}
Một máy tính cộng $n + 1$ số hạng này rất nhanh. Chương trình trong `examples/P5/coding2/` làm việc này với các lôgarit, vì các thừa số quá lớn và quá nhỏ đối với các số mà chương trình dùng được.

```go file=examples/P5/coding2/coding2.go region=dtbound
// DTBound returns the sum of the dependence testing bound for a code of the
// length n on the binary symmetric channel with the noise p. The number of
// the messages is M, and logM1 is the logarithm of M - 1.
func DTBound(n int, logM1, p float64) float64 {
    wrong := logM1 - float64(n) - 1
    sum := 0.0
    for t := 0; t <= n; t++ {
        right := logNoise(n, t, p)
        sum += math.Exp2(logBinomial(n, t) + min(right, wrong))
    }
    return sum
}
```

Với nhiễu 0.1, $n = 10000$ và $M = 2^{5000}$, tổng này là 0.000656. Đây là mã cho trang của @sec:ccth-opening. Với tốc độ 0.5 và sai số 0.01, độ dài $n = 5300$ là đủ.

## Cái giá của độ dài hữu hạn

Với $n$ và sai số cho trước, tốc độ có thể gần $C$ đến mức nào? Câu trả lời cần thêm một số nữa của kênh, đó là độ phân tán của mật độ thông tin.

::: definition def:ccth-dispersion (Độ phân tán) {lean="none: chưa có trong Mathlib"}
Cho $p$ là một phân phối trên $\mathcal{X}$ và đặt $V(p, W) = \operatorname{Var} i(X; Y)$, trong đó $(X, Y)$ có phân phối $p(x) W(y \mid x)$. Số $V$, gọi là **độ phân tán của kênh** $W$ (channel dispersion), là giá trị nhỏ nhất của $V(p, W)$ trên mọi phân phối đầu vào tốt nhất $p$.
:::

Giá trị nhỏ nhất tồn tại, vì tập các phân phối tốt nhất là tập đóng (@thm:cpty-exists) và $V(p, W)$ liên tục theo $p$. Để thấy tính liên tục, ta cần xem xét các $p(x)$ nhỏ. Ta có $p(x) W(y \mid x) \le q(y) \le 1$, nên $|i(x; y)|$ không vượt quá số lớn hơn trong hai số $\log \frac1{p(x)}$ và $\log \frac1{W(y \mid x)}$. Vậy số hạng $p(x) W(y \mid x) \, i(x; y)^2$ dần tới 0 cùng với $p(x)$.

Với kênh nhị phân đối xứng, ta có $V = p (1 - p) \log^2 \frac{1 - p}p$. Như trong Chương 4, $Q^{-1}(\delta)$ là số mà một biến chuẩn tắc vượt quá với xác suất $\delta$.

::: corollary cor:ccth-dispersion (Các tốc độ gần dung lượng) {lean="none: chưa có trong Mathlib"}
Cho $0 < \delta < 1$, cho $p$ là một phân phối đầu vào tốt nhất bất kỳ, và đặt $V = V(p, W)$.

1. Nếu $V > 0$ thì với mỗi $a > 0$, tồn tại một số $n_0$ sao cho với mỗi $n \ge n_0$ có một mã $(n, M)$ với sai số trung bình không vượt quá $\delta$ và
$$ \log M \ge n C - \sqrt{n V} \, Q^{-1}(\delta) - a \sqrt n . $$ {#eq:ccth-dispersion}
2. Nếu $V = 0$ thì với mỗi $n \ge 1$ có một mã $(n, M)$ với sai số trung bình không vượt quá $\delta$ và $\log M \ge n C - \log \frac1{2 \delta}$.
:::

::: proof
Gọi $S_n = i(X^n; Y^n)$ là tổng của $n$ mật độ. Các số hạng của tổng độc lập, nhận hữu hạn giá trị, và có trung bình $C$ và phương sai $V$.

*Phần 1.* Đặt $z = Q^{-1}(\delta)$, đặt $L = nC - z \sqrt{nV} - a \sqrt n$ và $M = \lceil 2^L \rceil$. Vì $V > 0$ kéo theo $C > 0$, ta có $L \ge 1$ khi $n$ lớn. Vậy $M \ge 2$ và $\log M \le L + 1$. Dùng @cor:ccth-simple với $\gamma = \frac a2 \sqrt n$. Sai số không vượt quá
$$ \mathbb{P}\Big( \frac{S_n - nC}{\sqrt{nV}} \le - z - \frac{a}{2 \sqrt V} + \frac1{\sqrt{nV}} \Big) + 2^{- \frac a2 \sqrt n} . $$
Khi $n$ lớn, ta có $\frac1{\sqrt{nV}} \le \frac a{4 \sqrt V}$. Khi đó số hạng thứ nhất không vượt quá xác suất để có một giá trị nhỏ hơn hoặc bằng $-z - \frac a{4 \sqrt V}$. Theo @thm:clt-mgf, xác suất này dần tới $\Phi(-z - \frac a{4 \sqrt V})$, trong đó $\Phi$ là hàm phân phối của phân phối chuẩn tắc. Số này nhỏ hơn $\Phi(-z) = \delta$. Số hạng thứ hai dần tới 0. Vậy tổng không vượt quá $\delta$ với mọi $n$ lớn.

*Phần 2.* Bây giờ $S_n = nC$ với xác suất một. Đặt $M = 1 + \lfloor 2 \delta \, 2^{nC} \rfloor$. Khi đó $M \ge 2 \delta \, 2^{nC}$, và đây là cận cho $\log M$. Nếu $M = 1$ thì mã không có sai số. Nếu $M \ge 2$ thì $t = \log \frac{M - 1}2 \le nC + \log \delta$. Vậy @eq:ccth-one-shot không vượt quá $2^{-(nC - t)} \le \delta$.
:::

Với $\delta < \frac12$, số $Q^{-1}(\delta)$ dương. Vậy $V$ nhỏ nhất cho cận tốt nhất, và đó là lý do độ phân tán được định nghĩa bằng giá trị nhỏ nhất.

Hệ quả này là một nửa của sự thật. Nửa kia là một định lý của @polyanskiy2010 mà chúng tôi chỉ phát biểu. Gọi $M^*(n, \delta)$ là số $M$ lớn nhất của một mã $(n, M)$ có sai số trung bình không vượt quá $\delta$. Với mỗi kênh rời rạc không nhớ và $0 < \delta \le \frac12$, ta có
$$ \log M^*(n, \delta) = n C - \sqrt{n V} \, Q^{-1}(\delta) + O(\log n) . $$ {#eq:ccth-second-order}
Với $\frac12 < \delta < 1$, giá trị lớn nhất của $V(p, W)$ trên các phân phối tốt nhất thay cho $V$. Có một loại ngoại lệ, được bài báo gọi là các kênh “kỳ lạ” (exotic). Đối với các kênh đó, giá trị lớn nhất này bằng 0, nhưng một đầu vào mà không phân phối tốt nhất nào dùng lại có độ phân kỳ $C$ và một mật độ không phải là hằng số. Vì vậy, với $\delta > \frac12$, bài báo chỉ chứng minh cho các kênh này một cận trên $nC + G n^{1/3}$ với một hằng số $G$.

Với nhiễu $p$ mà $0 < p < 1$ và $p \ne \frac12$, bài báo còn tìm ra số hạng tiếp theo: đó là $\frac12 \log n$, sai khác một lượng bị chặn. Công thức này cũng giải quyết trường hợp ranh giới. Nếu $V > 0$ thì một mã với $M \ge 2^{nC}$ thông điệp, khi $n$ lớn, có sai số lớn hơn mỗi số $\delta < \frac12$. Vậy tốc độ $C$ không đạt được.

::: example ex:ccth-speed (Các từ ngắn với nhiễu 0.11)
Cho $p = 0.11$. Khi đó $C = 0.500$ và $V = 0.891$. Sai số cho phép là $\delta = 0.001$, với $Q^{-1}(0.001) = 3.090$. Với mỗi $n$, chương trình tìm $M$ lớn nhất mà tổng @eq:ccth-bsc-sum không vượt quá $\delta$. Bảng so sánh tốc độ $\frac1n \log M$ với $C - \sqrt{V/n} \, Q^{-1}(\delta)$, và với cùng số đó cộng thêm $\frac{\log n}{2n}$.

| $n$ | tốc độ được chứng minh | $C - \sqrt{V/n} \, Q^{-1}(\delta)$ | cộng thêm $\frac{\log n}{2n}$ |
| --- | --- | --- | --- |
| 128 | 0.214 | 0.242 | 0.270 |
| 500 | 0.362 | 0.370 | 0.379 |
| 1000 | 0.404 | 0.408 | 0.413 |
| 2000 | 0.433 | 0.435 | 0.438 |

Tại $n = 1000$, một mã đạt 81 phần trăm của dung lượng. Khoảng cách đến $C$ giảm như $\frac1{\sqrt n}$, nên muốn khoảng cách còn một nửa thì các từ phải dài gấp khoảng bốn lần.
:::

@fig:ccth-speed cho thấy cùng các số này với nhiều độ dài hơn.

::: figure fig:ccth-speed {fig=p5-ccth-speed width=1.0}
Các tốc độ với nhiễu 0.11 và sai số 0.001 theo độ dài $n$, trên trục lôgarit. Các điểm: tốc độ mà @thm:ccth-one-shot chứng minh. Đường cong: xấp xỉ $C - \sqrt{V/n} \, Q^{-1}(\delta)$. Đường nét đứt: dung lượng.
:::

::: check chk:ccth-one-shot
1. Tính cận của @thm:ccth-one-shot cho một lần dùng kênh không có nhiễu trên $k$ chữ cái, với đầu vào có phân phối đều và $M = k$. Sai số trung bình tốt nhất là bao nhiêu?
2. Tính $V$ cho kênh xóa với xác suất bị mất $\alpha$.
3. Máy chữ của Chương 7 có $V = 0$ đối với phân phối đều. Phần 2 của @cor:ccth-dispersion bảo đảm điều gì khi $\delta = 0.01$? Nếu một mã chỉ dùng các chữ cái được chọn theo cách cứ hai chữ cái lấy một chữ cái, thì mã đó tốt đến mức nào?
4. Một cuộc gọi điện thoại cần các từ với không quá $n = 128$ lần dùng kênh. Với sai số 0.001, ta nhận được bao nhiêu phần của dung lượng 0.5?
:::
