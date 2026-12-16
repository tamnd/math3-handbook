---
title: "Cộng hay nhân"
source: content/S18-exponentials-and-logarithms/01-doubling/04-dbl-linear.md
source_hash: "f3576e73"
translator: agent
reviewed_by: ""
---

Một cửa hàng đưa cho một người thợ trẻ hai cách trả lương trong năm đầu. Cách A trả 100 đồng xu vào cuối tháng 1, 200 vào cuối tháng 2, và mỗi tháng thêm 100. Cách B trả 1 đồng xu vào cuối tháng 1, 2 vào cuối tháng 2, và mỗi tháng gấp đôi. Cách A trông tốt hơn hẳn. Có đúng vậy không?

## Cuộc đua giữa hai quy tắc

Trong tháng $n$, cách A trả $100n$ đồng xu và cách B trả $2^{n-1}$ đồng xu. Bảng sau so sánh chúng.

| tháng $n$ | 1 | 4 | 7 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|
| cách A: $100n$ | 100 | 400 | 700 | 1000 | 1100 | 1200 |
| cách B: $2^{n-1}$ | 1 | 8 | 64 | 512 | 1024 | 2048 |

Trong mười một tháng, cách A trả nhiều hơn. Đến tháng 12, cách B vượt qua nó, và sau đó cách B bỏ xa rất nhanh (@fig:dbl-race). Trong tháng 20, cách B trả $2^{19} = 524\,288$ đồng xu, còn cách A trả 2000.

::: figure fig:dbl-race {fig=s18-dbl-race width=0.85}
Hai cách trả lương theo từng tháng. Cách A, $100n$, nằm trên một đường thẳng. Cách B, $2^{n-1}$, bắt đầu gần 0 rồi cong lên. Nó vượt qua cách A trong khoảng giữa tháng 11 và tháng 12.
:::

Cách A cộng thêm một lượng cố định ở mỗi bước, nên các giá trị của nó nằm trên một đường thẳng, đồ thị của một [[linear-function]]. Cách B nhân với một hệ số cố định. Lúc đầu, hệ số 2 áp dụng cho 1 chỉ thêm được 1, ít hơn 100 rất nhiều. Nhưng lượng mà cách B thêm vào tăng lên cùng với chính nó, còn lượng mà cách A thêm vào thì vẫn là 100.

## Bất đẳng thức Bernoulli

Cách B thắng mọi cuộc đua kiểu này. Để chứng minh điều đó, ta so sánh sự tăng theo hệ số $1 + r$ với sự tăng thêm một lượng cố định $r$.

::: proposition prop:dbl-bernoulli (Bất đẳng thức Bernoulli)
Cho $r \ge -1$. Với mọi số tự nhiên $n \ge 0$,
$$ (1 + r)^n \ge 1 + nr. $$
:::

::: proof
Với $n = 0$ cả hai vế đều bằng 1. Bây giờ giả sử bất đẳng thức đúng với một $n$ nào đó, tức là $(1 + r)^n \ge 1 + nr$. Nhân cả hai vế với $1 + r$. Số này không âm, nên bất đẳng thức giữ nguyên chiều:
$$ (1 + r)^{n+1} \ge (1 + nr)(1 + r) = 1 + (n + 1)r + nr^2 \ge 1 + (n + 1)r. $$
Bước cuối đúng vì $nr^2 \ge 0$. Vậy bất đẳng thức với $n$ cho bất đẳng thức với $n + 1$. Nó đúng với $n = 0$, nên nó đúng với $n = 1$, rồi với $n = 2$, và cứ thế với mọi số tự nhiên $n$.
:::

Chứng minh leo từ mỗi $n$ lên số kế tiếp, như leo một cái thang. S20 Dãy số và chuỗi nghiên cứu kiểu chứng minh này, chứng minh quy nạp. @fig:dbl-bernoulli cho thấy bất đẳng thức với $r = 0.2$: các điểm $(n, 1.2^n)$ nằm phía trên đường thẳng $y = 1 + 0.2n$, và chạm nó tại $n = 0$ và $n = 1$.

::: figure fig:dbl-bernoulli {fig=s18-dbl-bernoulli width=0.8}
Bất đẳng thức Bernoulli với $r = 0.2$. Các điểm $(n, 1.2^n)$ với $n = 0, \dots, 10$ và đường thẳng $y = 1 + 0.2n$. Các điểm nằm trên đường thẳng tại $n = 0$ và $n = 1$, và nằm phía trên nó từ đó về sau. Khoảng cách tăng dần theo $n$.
:::

Bất đẳng thức có ngay một ứng dụng đầu tiên. Nó chứng minh rằng mọi sự suy giảm, chứ không chỉ phép chia đôi, đều xuống dưới mọi mức.

::: proposition prop:dbl-decay-small (Mọi sự suy giảm đều xuống dưới mọi mức)
Cho $0 < b < 1$ và $\varepsilon > 0$. Có một số tự nhiên $n$ mà $b^n < \varepsilon$.
:::

::: proof
Viết $\frac{1}{b} = 1 + r$. Khi đó $r > 0$, vì $\frac1b > 1$. Theo @prop:dbl-bernoulli, $\left(\frac1b\right)^n \ge 1 + nr > nr$. Chọn $n$ với $nr > \frac{1}{\varepsilon}$, tức là $n > \frac{1}{r\varepsilon}$. Khi đó $\frac{1}{b^n} > \frac{1}{\varepsilon}$, nên $b^n < \varepsilon$.
:::

## Nhân thắng cộng

Bất đẳng thức Bernoulli nói rằng $(1 + r)^n$ ít nhất bằng $1 + nr$, một quy tắc bậc nhất. Để thắng mọi quy tắc bậc nhất, ta cần thêm một chút. Cùng cái thang ấy chứng minh một cận mạnh hơn (@exr:dbl-bernoulli-two): với $r \ge 0$ và mọi số tự nhiên $n \ge 0$,
$$ (1 + r)^n \ge 1 + nr + \frac{n(n - 1)}{2} r^2. $$

::: proposition prop:dbl-wins (Tăng theo một hệ số thắng tăng thêm một lượng)
Cho $b > 1$, và cho $c \ge 0$ và $d \ge 0$. Khi đó $b^n > c + dn$ với mọi số tự nhiên $n$ mà $n \ge 1 + \frac{2(c + d)}{(b - 1)^2}$.
:::

::: proof
Đặt $r = b - 1 > 0$. Cho $n$ như trong phát biểu, nên $n \ge 1$ và $\frac{(n - 1)r^2}{2} \ge c + d$. Theo cận mạnh hơn,
$$ b^n \ge 1 + nr + n \cdot \frac{(n - 1) r^2}{2} \ge 1 + nr + n(c + d). $$
Ta có $n(c + d) = nc + nd \ge c + dn$, vì $n \ge 1$ và $c \ge 0$. Và $1 + nr > 0$. Vậy $b^n > c + dn$.
:::

Cận trong chứng minh khá rộng rãi. Với cách A và cách B ta cần $2^n > 200n$, và chứng minh cho điều này từ $n = 401$ trở đi, trong khi bảng cho thấy nó đúng từ $n = 12$. Một chứng minh rằng có một cận như vậy vẫn hữu ích: nó cho ta biết cuộc đua luôn kết thúc theo cùng một cách, dù các con số là gì.

::: check chk:dbl-linear
1. Một dãy bắt đầu từ 1000 và cộng thêm 50 ở mỗi bước. Một dãy thứ hai bắt đầu từ 1 và nhân với 3 ở mỗi bước. Ở bước nào dãy thứ hai vượt qua dãy thứ nhất?
2. Hãy kiểm tra bất đẳng thức Bernoulli với $r = 0.5$ và $n = 4$. Khoảng cách giữa hai vế lớn bao nhiêu?
3. Bất đẳng thức Bernoulli cần $r \ge -1$. Hãy tính cả hai vế với $r = -4$ và $n = 3$.
4. Có $n$ nào mà $0.9^n$ nhỏ hơn $0.001$ không? Hãy dùng @prop:dbl-decay-small để đưa ra một $n$ như vậy.
:::
