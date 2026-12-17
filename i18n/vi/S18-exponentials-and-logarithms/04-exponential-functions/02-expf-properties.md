---
title: "Hình dạng của đồ thị"
source: content/S18-exponentials-and-logarithms/04-exponential-functions/02-expf-properties.md
source_hash: "e3525294"
translator: agent
reviewed_by: ""
---

Mọi đồ thị trong @fig:expf-family đều đi lên từ trái sang phải, nằm phía trên trục $x$, và ở bên trái thì càng lúc càng gần trục. Trong mục này ta chứng minh các sự kiện đó với mọi cơ số $b > 1$. Các cơ số giữa 0 và 1 suy ra bằng một phép đối xứng.

## Bốn tính chất

::: theorem thm:expf-shape (Đồ thị của $b^x$ với $b > 1$)
Cho $b > 1$ và $f(x) = b^x$. Khi đó:

1. $f(x) > 0$ với mọi số thực $x$;
2. $f$ [[increasing-function|đồng biến]]: nếu $x < y$ thì $b^x < b^y$;
3. $f$ là [[one-to-one-function|đơn ánh]]: nếu $b^x = b^y$ thì $x = y$;
4. $f(0) = 1$, $f(x) > 1$ với $x > 0$, và $0 < f(x) < 1$ với $x < 0$.
:::

::: proof
Phần 1 là khẳng định cuối của @sec:rexp-bases. Phần 2 là quy tắc thứ tự cho số mũ thực, @prop:rexp-order-real. Với phần 3, cho $x \ne y$, chẳng hạn $x < y$. Khi đó $b^x < b^y$ theo phần 2, nên $b^x \ne b^y$. Với phần 4, $b^0 = 1$, và phần 2 so sánh $b^x$ với $b^0$.
:::

Một hàm số đồng biến là một đơn ánh, như trong S17 (@prop:finv-monotone). Vậy mỗi đường thẳng nằm ngang cắt đồ thị nhiều nhất một lần. @fig:expf-hline cho thấy một đường thẳng $y = c$ với $c > 0$ cắt đồ thị đúng một lần, và một đường thẳng với $c \le 0$ không bao giờ cắt nó. Hai kết quả tiếp theo chứng minh điều này.

::: figure fig:expf-hline {fig=s18-expf-hline width=0.7}
Các đường thẳng nằm ngang và đồ thị của $y = 2^x$. Các đường thẳng $y = \frac{1}{2}$, $y = 3$ và $y = 6$ cắt đồ thị đúng một lần. Đường thẳng $y = -1$ không cắt nó.
:::

## Gần trục, nhưng không bao giờ nằm trên trục

::: proposition prop:expf-left (Nhỏ ở bên trái, lớn ở bên phải)
Cho $b > 1$, và cho $n \ge 1$ là một số tự nhiên. Khi đó
$$ b^{n} > n(b - 1) \qquad \text{và} \qquad 0 < b^{-n} < \frac{1}{n(b - 1)}. $$
:::

::: proof
Đặt $b = 1 + r$ với $r = b - 1 > 0$. Bất đẳng thức Bernoulli, @prop:dbl-bernoulli, cho $b^n \ge 1 + nr > nr = n(b - 1)$. Khi đó $b^{-n} = \frac{1}{b^n} < \frac{1}{n(b - 1)}$, và $b^{-n} > 0$ theo @thm:expf-shape.
:::

Vậy ở bên phải, $b^x$ tăng vượt qua mọi số. Ở bên trái nó giảm xuống dưới mọi số dương, và nó vẫn dương. Theo ngôn ngữ của S17, trục $x$ là một [[horizontal-asymptote|tiệm cận ngang]] của đồ thị ở đầu bên trái (@def:rfn-horizontal).

::: example ex:expf-gap
Ta phải đi sang trái bao xa để có $2^x < 0.01$? Theo @prop:expf-left với $b = 2$, ta được $2^{-n} < \frac{1}{n}$, nên $n = 100$ là đủ: $2^x \le 2^{-100} < 0.01$ với mọi $x \le -100$. Chặn này còn rộng rãi. Vì $2^7 = 128 > 100$, nên đã có $2^{-7} < 0.01$, và do đó $2^x < 0.01$ với mọi $x \le -7$. @fig:expf-asymptote cho thấy đồ thị nằm trong một dải có chiều cao $0.01$.
:::

::: figure fig:expf-asymptote {fig=s18-expf-asymptote width=0.85}
Đầu bên trái của $y = 2^x$. (a) Từ $x = -8$ đến $x = 1$ đường cong càng lúc càng gần trục $x$. (b) Các chiều cao gần 0, với $-10 \le x \le -5$. Với $x \le -7$ đường cong nằm trong dải tô đậm $0 < y < 0.01$, nhưng nó không bao giờ chạm trục.
:::

Với một khoảng cách tổng quát $\varepsilon > 0$, chọn một số tự nhiên $n$ với $n > \frac{1}{\varepsilon(b - 1)}$. Khi đó $b^x \le b^{-n} < \varepsilon$ với mọi $x \le -n$. Đây là điều kiện của định nghĩa với $M = n$.

::: pitfall pit:expf-zero (Máy tính nói 0)
Kim tính $2^{-2000}$ trên máy tính và được 0. Bạn ấy kết luận rằng đồ thị của $2^x$ chạm trục $x$ ở đâu đó. Nhưng $2^{-2000} = \frac{1}{2^{2000}}$, một số dương có khoảng 600 chữ số 0 sau dấu thập phân. Máy tính làm tròn nó thành 0, vì số dương nhỏ nhất của máy lớn hơn nhiều. Giá trị chính xác không bao giờ bằng 0, theo @thm:expf-shape.
:::

## Mọi chiều cao dương

::: theorem thm:expf-range (Tập giá trị của $b^x$)
Cho $b > 0$ với $b \ne 1$. Với mọi số $c > 0$ có đúng một số thực $x$ với $b^x = c$. Vậy [[function-range|tập giá trị]] của $x \mapsto b^x$ là tập tất cả các số dương.
:::

::: proof
Có nhiều nhất một số $x$ như vậy, vì hàm số là đơn ánh. Ta chứng minh rằng có một số như vậy khi $b > 1$. Với $0 < b < 1$, áp dụng kết quả cho cơ số $\frac{1}{b}$ và số mũ $-x$.

Theo @prop:expf-left có các số nguyên $m < n$ với $b^m \le c \le b^n$. Bây giờ ta chia đôi khoảng số mũ lần này đến lần khác. Bắt đầu với $r_0 = m$ và $s_0 = n$. Nếu đã biết $r_k$ và $s_k$, gọi $u$ là trung điểm của chúng. Nếu $b^u \le c$, đặt $r_{k+1} = u$ và $s_{k+1} = s_k$; nếu không, đặt $r_{k+1} = r_k$ và $s_{k+1} = u$. Ở mỗi bước $b^{r_k} \le c \le b^{s_k}$, và độ dài của khoảng số mũ là $\frac{n - m}{2^k}$.

Các đoạn $[r_k, s_k]$ nằm lồng vào nhau, và độ dài của chúng giảm về 0. Theo tính đầy đủ của tập số thực (@rem:rexp-complete), có một số $x$ nằm trong tất cả các đoạn đó. Cả $b^x$ và $c$ đều nằm giữa $b^{r_k}$ và $b^{s_k}$, theo quy tắc thứ tự. Đặt $B = b^{n - m}$. Khi đó $b^{s_k - r_k} = B^{1/2^k}$, và @prop:rexp-root-bound cho
$$ b^{s_k} - b^{r_k} = b^{r_k}\left(B^{1/2^k} - 1\right) \le b^{n} \cdot \frac{B - 1}{2^k}. $$
Độ dài này trở nên nhỏ hơn mọi số dương, và hai số cùng nằm trong những khoảng có độ dài nhỏ tùy ý thì bằng nhau. Vậy $b^x = c$.
:::

@fig:expf-bisection cho thấy các bước đầu của chứng minh cho $2^x = 5$. Việc tìm kiếm bắt đầu với $2^2 = 4 \le 5 \le 8 = 2^3$, và các trung điểm kẹp $x$ giữa $2.3125$ và $2.375$ sau bốn bước. Chương 7 đặt tên cho số này: đó là lôgarit $\log_2 5 \approx 2.3219$.

::: figure fig:expf-bisection {fig=s18-expf-bisection width=0.85}
Chứng minh của @thm:expf-range cho $2^x = 5$. (a) Đường thẳng nằm ngang $y = 5$ cắt đường cong tại một điểm có hoành độ giữa 2 và 3. (b) Chia đôi đoạn bốn lần cho $[2, 3]$, $[2, 2.5]$, $[2.25, 2.5]$, $[2.25, 2.375]$ và $[2.3125, 2.375]$, mỗi đoạn được vẽ dưới đoạn trước. Đường chấm chấm đánh dấu nghiệm, khoảng $2.3219$.
:::

## Các cơ số giữa 0 và 1

Với $0 < b < 1$, hàm số $b^x = \left(\frac{1}{b}\right)^{-x}$ là ảnh qua phép đối xứng trục $y$ của một hàm số mũ có cơ số lớn hơn 1 (@def:rexp-small-base). Vậy nó [[decreasing-function|nghịch biến]], nó là đơn ánh, và tập giá trị của nó vẫn là tập tất cả các số dương. Tiệm cận ngang của nó, trục $x$, nằm ở đầu bên phải.

::: proposition prop:expf-summary (Bảng các tính chất)
Cho $b > 0$ với $b \ne 1$, và cho $f(x) = b^x$.

| | $b > 1$ | $0 < b < 1$ |
|---|---|---|
| tập xác định | mọi số thực | mọi số thực |
| tập giá trị | mọi $y > 0$ | mọi $y > 0$ |
| điểm trên trục $y$ | $(0, 1)$ | $(0, 1)$ |
| thứ tự | đồng biến | nghịch biến |
| tiệm cận $y = 0$ | ở đầu bên trái | ở đầu bên phải |
:::

::: proof
Cột $b > 1$ là @thm:expf-shape, @prop:expf-left và @thm:expf-range. Cột $0 < b < 1$ suy ra bằng phép đối xứng trục $y$, phép này giữ nguyên các chiều cao và đổi bên trái thành bên phải.
:::

::: check chk:expf-properties
1. Tìm một số tự nhiên $n$ sao cho $3^x < 0.001$ với mọi $x \le -n$. Dùng @prop:expf-left, rồi tìm một $n$ nhỏ hơn bằng một bảng các lũy thừa của 3.
2. Giải thích vì sao phương trình $5^x = -2$ vô nghiệm, và vì sao $5^x = 2$ có đúng một nghiệm.
3. Nghiệm của $3^x = 20$ nằm giữa hai số tự nhiên nào? Làm một bước chia đôi.
4. Với $b = 0.8$, hàm số $f(x) = b^x$ đồng biến hay nghịch biến? Tiệm cận của nó ở phía nào?
:::
