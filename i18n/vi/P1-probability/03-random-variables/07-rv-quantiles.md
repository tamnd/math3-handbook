---
title: Phân vị và mô phỏng
source: content/P1-probability/03-random-variables/07-rv-quantiles.md
source_hash: "88492196"
translator: agent
reviewed_by: ""
---

Máy tính cho ta các số hoạt động như một điểm đều trong $(0, 1)$. Trong @ex:rv-exponential-from-uniform, ánh xạ $u \mapsto -\ln u$ đã biến một số như vậy thành một thời gian chờ có phân phối mũ. Liệu ta có thể biến một số đều thành một biến ngẫu nhiên có hàm phân phối $F$ tùy ý mà ta muốn không? Nếu $F$ liên tục và tăng ngặt, câu trả lời là áp dụng hàm ngược $F^{-1}$. Một hàm $F$ tổng quát có thể có bước nhảy và đoạn nằm ngang, và khi đó nó không có hàm ngược. Mục này xây dựng một hàm thay thế luôn dùng được, và nhờ đó chứng minh chiều ngược lại của @thm:cdf-properties.

## Hàm phân vị

::: definition def:quantile-function (Hàm phân vị)
Cho $F$ là một hàm phân phối. **Hàm phân vị** của nó là hàm $F^{-1} : (0, 1) \to \mathbb{R}$ cho bởi
$$ F^{-1}(u) = \inf \{ x \in \mathbb{R} : F(x) \ge u \} . $$
Với một biến ngẫu nhiên $X$, ta viết $F_X^{-1}$. Một số $m$ với $\mathbb{P}(X \le m) \ge \frac12$ và $\mathbb{P}(X \ge m) \ge \frac12$ là một **trung vị** của $X$, và $F_X^{-1}(\frac12)$ là trung vị nhỏ nhất.
:::

::: lean def:quantile-function
:::

Ở đây [[infimum]] là một số thực. Tập $\{x : F(x) \ge u\}$ khác rỗng, vì $F(x) \to 1 > u$ khi $x \to \infty$. Nó bị chặn dưới, vì $F(x) \to 0 < u$ khi $x \to -\infty$. Ta đã dùng $0 < u < 1$, và đó là lý do $u = 0$ và $u = 1$ bị loại ra.

Nếu $F$ liên tục và tăng ngặt thì $F^{-1}(u)$ là điểm $x$ duy nhất với $F(x) = u$, nên hàm phân vị chính là hàm ngược, và ký hiệu là nhất quán. Với thời gian chờ có $F(t) = 1 - e^{-t}$, ta có $F^{-1}(u) = -\ln(1 - u)$. @fig:rv-quantile minh họa hai trường hợp còn lại. Một bước nhảy của $F$ trở thành một đoạn nằm ngang của $F^{-1}$, và một đoạn nằm ngang của $F$ trở thành một bước nhảy của $F^{-1}$.

::: figure fig:rv-quantile {fig=p1-quantile width=1.0}
Một hàm phân phối có một bước nhảy tại 1 và một đoạn nằm ngang trên $[2, 3]$, cùng với hàm phân vị của nó. Mọi $u$ trong $(0.3, 0.6]$ đều có $F^{-1}(u) = 1$, vị trí của bước nhảy. Tại $u = 0.8$, hàm phân vị nhảy từ 2 lên 3, vượt qua đoạn nằm ngang. Hàm phân vị liên tục bên trái.
:::

Lý do dùng cận dưới đúng, và dùng “$\ge u$” chứ không dùng “$> u$”, là kết quả sau. Nó nói rằng trong các bất đẳng thức, $F^{-1}$ và $F$ hoạt động như hai hàm ngược của nhau, kể cả ở những chỗ chúng không phải là hàm ngược của nhau.

::: proposition prop:rv-quantile-switch (Quy tắc đổi chỗ)
Cho $F$ là một hàm phân phối, $u \in (0, 1)$ và $x \in \mathbb{R}$. Khi đó
$$ F^{-1}(u) \le x \iff u \le F(x) . $$
:::

::: proof
Đặt $S_u = \{y : F(y) \ge u\}$, khi đó $F^{-1}(u) = \inf S_u$. Vì $F$ không giảm nên từ $y \in S_u$ và $y' > y$ suy ra $y' \in S_u$. Vậy $S_u$ là một khoảng kéo dài đến $\infty$.

Tập $S_u$ chứa cận dưới đúng $q = F^{-1}(u)$ của nó. Thật vậy, lấy $y_n \in S_u$ với $y_n \downarrow q$. Khi đó $F(y_n) \ge u$ với mọi $n$, và $F(y_n) \to F(q)$ vì $F$ liên tục bên phải. Do đó $F(q) \ge u$. Điều này chứng tỏ $S_u = [q, \infty)$.

Bây giờ $u \le F(x)$ nghĩa là $x \in S_u$, và điều đó tương đương với $x \ge q$.
:::

::: lean prop:rv-quantile-switch
:::

Hai sự kiện mà ta dùng về sau suy ra ngay. Với $x = F^{-1}(u)$, quy tắc cho $F(F^{-1}(u)) \ge u$. Ngoài ra $F^{-1}$ không giảm, vì $u \le v$ kéo theo $S_v \subseteq S_u$. @exr:rv-quantile-properties yêu cầu chứng minh thêm các tính chất khác.

## Mọi hàm phân phối đều đến từ một biến ngẫu nhiên

::: theorem thm:quantile-transform (Phép biến đổi phân vị)
Cho $F$ là một hàm có các tính chất ở phần 1 đến phần 3 của @thm:cdf-properties: không giảm, liên tục bên phải, có giới hạn 0 tại $-\infty$ và 1 tại $\infty$. Cho $U$ đều trên $(0, 1)$. Khi đó $X = F^{-1}(U)$ là một biến ngẫu nhiên có hàm phân phối $F$.
:::

::: proof
Lấy không gian xác suất $(0, 1)$ với các tập Borel và xác suất đều của @def:uniform-interval, và $U(\omega) = \omega$. Chứng minh của @prop:rv-quantile-switch chỉ dùng các tính chất của $F$ có trong giả thiết, nên nó áp dụng được ở đây. Nó cho, với mọi $x$,
$$ \{X \le x\} = \{ \omega \in (0, 1) : F^{-1}(\omega) \le x \} = \{ \omega \in (0, 1) : \omega \le F(x) \} = (0, F(x)] \cap (0, 1) . $$
Đây là một khoảng, nên là một biến cố, và theo @prop:rv-halflines, $X$ là một biến ngẫu nhiên. Xác suất của nó là độ dài $F(x)$ của khoảng, nên $F_X(x) = \mathbb{P}(X \le x) = F(x)$.
:::

::: lean thm:quantile-transform
:::

Cùng với @thm:cdf-properties, định lý này trả lời câu hỏi của @sec:rv-distribution-functions. Một hàm $F : \mathbb{R} \to \mathbb{R}$ là hàm phân phối của một biến ngẫu nhiên nào đó khi và chỉ khi nó không giảm, liên tục bên phải, và đi từ 0 đến 1. Vậy ta có thể cho một phân phối bằng bất kỳ hàm nào như thế, và không phải mỗi lần lại xây dựng một không gian xác suất. Chứng minh trên đã xây dựng một không gian như vậy từ phân phối đều của @thm:uniform-interval-exists.

Chiều ngược lại cũng có ích. Nếu $F$ liên tục và $X$ có hàm phân phối $F$ thì $F(X)$ đều trên $(0, 1)$. @exr:rv-probability-integral yêu cầu chứng minh điều này, và tìm một phản ví dụ khi $F$ có một bước nhảy.

::: example ex:rv-quantile-traffic (Ví dụ mẫu: đèn giao thông)
Thời gian chờ $W$ ở đèn giao thông của @ex:rv-traffic-light có $F(w) = \frac{1 + w}{3}$ với $0 \le w < 2$, $F = 0$ với $w < 0$ và $F = 1$ với $w \ge 2$. Tìm hàm phân vị và các trung vị, và cho biết cách mô phỏng $W$.

Với $0 < u \le \frac13$, ta đã có $F(0) = \frac13 \ge u$, còn $F(x) = 0 < u$ với $x < 0$, nên $F^{-1}(u) = 0$. Với $\frac13 < u < 1$, ta giải $\frac{1 + x}{3} = u$ và được $F^{-1}(u) = 3u - 1$. Vậy $F^{-1}(\frac12) = \frac12$, và $\frac12$ là trung vị duy nhất, vì $F$ tăng ngặt ở gần $\frac12$. Để mô phỏng $W$, hãy rút $U$, rồi xuất ra 0 nếu $U \le \frac13$ và $3U - 1$ trong trường hợp còn lại. Đây cũng chính là điều ta sẽ làm mà không cần lý thuyết nào: trong một phần ba số trường hợp, đèn xanh và ta không phải chờ, còn trong các trường hợp khác, thời gian chờ đều trên $[0, 2]$.
:::

Trung vị không nhất thiết duy nhất. Với một con xúc xắc cân đối, mỗi $m \in [3, 4]$ đều có $\mathbb{P}(X \le m) \ge \frac12$ và $\mathbb{P}(X \ge m) \ge \frac12$. Hàm phân vị chọn trung vị nhỏ nhất, $F^{-1}(\frac12) = 3$, còn nhiều sách dùng trung điểm $3.5$.

## Mô phỏng và hàm phân phối thực nghiệm

Phép biến đổi phân vị là phương pháp mô phỏng đầu tiên trong Chương 13. Chương trình dưới đây rút $n$ thời gian chờ có $F(x) = 1 - e^{-x}$ bằng công thức $X_i = F^{-1}(U_i) = -\ln(1 - U_i)$.

```go file=examples/P1/ecdf/ecdf.go region=quantile
for i := range out {
    u := rng.Float64()
    for u == 0 { // Float64 lies in [0, 1); the quantile function needs (0, 1)
        u = rng.Float64()
    }
    out[i] = Finv(u)
}
```

Làm sao ta biết các điểm có đúng phân phối? Hãy so sánh $F$ với hàm phân phối thực nghiệm của mẫu $x_1, \ldots, x_n$,
$$ F_n(x) = \frac{1}{n} \cdot \#\{ i : x_i \le x \} , $$
tức là tỉ lệ các điểm không vượt quá $x$. Đó là hàm phân phối của một điểm được chọn đều từ mẫu, và nó là một hàm bậc thang có bước nhảy $\frac1n$ tại mỗi điểm. @fig:rv-ecdf vẽ hàm này với 20 điểm. Khoảng cách
$$ D_n = \sup_{x} \lvert F_n(x) - F(x) \rvert $$
đo mức độ mẫu cách xa $F$. Ta lấy [[supremum]] trên mọi số thực $x$, nhưng với $F$ liên tục, giá trị đó đạt được sát cạnh một điểm của mẫu. Tại điểm $x_{(i)}$ của mẫu đã sắp xếp, hàm $F_n$ nhảy từ $\frac{i - 1}{n}$ lên $\frac{i}{n}$, trong khi $F$ không thay đổi. Vậy chỉ cần kiểm tra $2n$ số này. Với chỉ số $i$ bắt đầu từ 0, như trong Go, đoạn mã như sau:

```go file=examples/P1/ecdf/ecdf.go region=distance
for i, x := range xs {
    fx := F(x)
    above := float64(i+1)/n - fx // F_n jumps up to (i+1)/n at x
    below := fx - float64(i)/n   // just left of x, F_n is i/n
    d = max(d, above, below)
}
```

::: figure fig:rv-ecdf {fig=p1-ecdf width=0.8}
Hàm phân phối thực nghiệm $F_{20}$ của 20 thời gian chờ tạo bởi phép biến đổi phân vị, và hàm thật $F(x) = 1 - e^{-x}$. Đoạn thẳng màu nhấn đánh dấu khoảng cách lớn nhất $D_{20} \approx 0.17$.
:::

Các bài kiểm thử của gói chạy chương trình với các hạt giống cố định. Chúng kiểm tra khoảng cách trên một lưới mịn, và kiểm tra rằng khoảng một nửa số điểm nằm dưới trung vị $\ln 2$. Với $n$ tăng dần, chúng cho:

| $n$ | $D_n$ | $\sqrt{n} \, D_n$ |
|---:|---:|---:|
| 10 | 0.2549 | 0.806 |
| 100 | 0.0665 | 0.665 |
| 1000 | 0.0216 | 0.683 |
| 10000 | 0.0052 | 0.518 |
| 100000 | 0.0033 | 1.033 |

Khoảng cách dần tới 0, với tốc độ cỡ $\frac{1}{\sqrt n}$: cột cuối cùng không tăng lên và cũng không dần tới 0, các giá trị của nó luôn nằm giữa 0.5 và 1.1. Việc khoảng cách dần tới 0 với xác suất 1 là một định lý, và $\sqrt{n} \, D_n$ có một phân phối giới hạn đã biết. Các công cụ cho những kết quả như vậy có ở Chương 10 và Chương 11, và Chương 13 dùng $D_n$ để kiểm tra một bộ sinh mẫu. Hiện tại, bảng này là một phép kiểm tra chương trình: nếu ta dùng sai hàm phân vị, $D_n$ sẽ dừng lại gần một số dương.

::: pitfall pit:rv-quantile-inverse (Lấy ngược một hàm không có hàm ngược)
Để mô phỏng đèn giao thông, có người sẽ thử giải phương trình $F(x) = u$ để tìm $x$. Với $u = 0.2$, phương trình vô nghiệm, vì $F$ nhảy qua $0.2$ tại 0. Với một con xúc xắc và $u = \frac12$, phương trình có vô số nghiệm, là mọi điểm của $[3, 4)$. Hàm phân vị với “$\inf$” và “$\ge$” giải quyết cả hai vấn đề cùng lúc. Nếu bạn lập trình nó với “$>$” thay cho “$\ge$”, các đoạn nằm ngang sẽ đẩy đáp số về đầu mút bên phải, và quy tắc đổi chỗ không còn đúng.
:::

::: check chk:rv-quantiles
1. Tìm hàm phân vị của phân phối đều trên $[a, b]$.
2. Cho $X$ nhận các giá trị 1, 2, 4 với các xác suất $\frac12, \frac13, \frac16$. Tìm $F_X^{-1}(u)$ với mọi $u \in (0, 1)$, và tìm các trung vị của $X$.
3. Một mẫu cỡ 4 gồm $0.1, 0.5, 0.6, 0.9$. Tính $D_4$ so với phân phối đều trên $[0, 1]$.
:::
