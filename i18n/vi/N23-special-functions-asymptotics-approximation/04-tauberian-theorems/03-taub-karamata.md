---
title: "Phương pháp Karamata"
source: content/N23-special-functions-asymptotics-approximation/04-tauberian-theorems/03-taub-karamata.md
source_hash: "72bb56d9"
translator: agent
reviewed_by: ""
---

## Từ một chuỗi lũy thừa đến các tổng

Năm 1914, Hardy và Littlewood chứng minh rằng điều kiện $n a_n \ge -C$ là đủ để đi từ các trung bình Abel trở về sự hội tụ. Năm 1930, Jovan Karamata tìm ra một chứng minh dài hai trang [@karamata1930]. Ý tưởng của chứng minh này là xét một tổng với các số hạng $d_n \ge 0$ và đổi các trọng $x^n$ thành những trọng khác.

::: theorem thm:taub-karamata (Định lý Karamata cho chuỗi lũy thừa) {lean="none: Mathlib không có định lý Tauber cho chuỗi lũy thừa với các số hạng không âm"}
Cho $d_n \ge 0$ với mọi $n \ge 0$. Giả sử $D(x) = \sum_{n \ge 0} d_n x^n$ hội tụ với $0 \le x < 1$, và $(1 - x) D(x) \to A$ khi $x \to 1-$. Khi đó
$$ \frac1N \sum_{n=0}^{N} d_n \to A \qquad (N \to \infty) . $$
:::

Giả thiết nói về các trọng $x^n$, còn kết luận nói về các trọng bằng 1 với $n \le N$ và bằng 0 với $n > N$. Đặt $x = e^{-1/N}$. Khi đó $n \le N$ khi và chỉ khi $x^n \ge \frac1e$. Vậy phép cắt đột ngột là một hàm của $x^n$: ta có
$$ \sum_{n=0}^{N} d_n = \sum_{n=0}^{\infty} d_n x^n g(x^n) , \qquad g(t) = \begin{cases} 1/t & \text{với } \frac1e \le t \le 1 , \\ 0 & \text{với } 0 \le t < \frac1e . \end{cases} $$ {#eq:taub-cut}
Nếu $g$ là một đa thức thì định lý suy ra ngay từ giả thiết. Hàm $g$ có một bước nhảy, nên không dãy đa thức nào hội tụ đều đến $g$. Nhưng ta chỉ cần các cận một phía, và một tích phân gần với tích phân của $g$. @fig:taub-karamata cho thấy hai đa thức như vậy.

::: figure fig:taub-karamata {fig=n23-taub-karamata width=0.85}
Hàm $g$ (nét đậm) nhảy từ 0 lên $e$ tại $t = \frac1e$. Các đa thức $p \le g \le P$ có bậc 10. Tích phân của chúng trên $[0, 1]$ lần lượt là $0.710$ và $1.340$, còn tích phân của $g$ là 1.
:::

::: proof
Chứng minh gồm hai bước. Trước hết ta tìm các đa thức ở dưới và ở trên $g$ có các tích phân gần nhau. Sau đó ta dùng giả thiết cho từng lũy thừa $t^m$, và điều kiện $d_n \ge 0$ chuyển các bất đẳng thức sang các tổng.

*Bước 1. Với mỗi $\varepsilon > 0$ có các đa thức $p$ và $P$ sao cho $p \le g \le P$ trên $[0, 1]$ và $\int_0^1 (P - p) \, dt \le \varepsilon$.* Cho $0 < \eta \le \frac14$. Hàm $G_+$ bằng $g$ ở ngoài đoạn $[\frac1e - \eta, \frac1e]$, và trên đoạn này $G_+$ đi tuyến tính từ 0 đến $e$. Hàm $G_-$ bằng $g$ ở ngoài $[\frac1e, \frac1e + \eta]$, và trên đoạn này $G_-$ đi tuyến tính từ 0 đến $g(\frac1e + \eta)$. Cả hai hàm đều liên tục, và $G_- \le g \le G_+$, vì $g$ giảm trên $[\frac1e, 1]$. Các diện tích là
$$ \int_0^1 (G_+ - g) \, dt = \frac{e \eta}{2} , \qquad \int_0^1 (g - G_-) \, dt \le e \eta . $$
Theo @thm:weierstrass-approximation, có các đa thức $P$ và $p$ với $|P - (G_+ + \eta)| \le \eta$ và $|p - (G_- - \eta)| \le \eta$ trên $[0, 1]$. Khi đó $p \le G_- \le g \le G_+ \le P$. Ngoài ra $P - G_+ \le 2\eta$ và $G_- - p \le 2\eta$. Tích phân của $P - p$ không vượt quá $\frac{e\eta}{2} + e\eta + 4\eta \le 9 \eta$, và ta lấy $\eta \le \frac\varepsilon9$.

*Bước 2.* Với $m \ge 0$, phép thế $y = x^{m+1}$ cho
$$ (1 - x) \sum_{n=0}^{\infty} d_n x^n (x^n)^m = \frac{1 - x}{1 - x^{m+1}} \cdot (1 - y) D(y) \to \frac{A}{m + 1} = A \int_0^1 t^m \, dt \qquad (x \to 1-) . $$
Vậy $(1 - x) \sum d_n x^n q(x^n) \to A \int_0^1 q(t) \, dt$ với mỗi đa thức $q$. Bây giờ lấy $p$ và $P$ như trong bước 1, và đặt $x = e^{-1/N}$. Vì $d_n x^n \ge 0$, @eq:taub-cut cho
$$ (1 - x) \sum_{n=0}^{\infty} d_n x^n p(x^n) \le \big( 1 - e^{-1/N} \big) \sum_{n=0}^{N} d_n \le (1 - x) \sum_{n=0}^{\infty} d_n x^n P(x^n) . $$
Khi $N \to \infty$, vế trái tiến tới $A \int_0^1 p \, dt$ và vế phải tiến tới $A \int_0^1 P \, dt$. Cả hai giới hạn cách $A \int_0^1 g \, dt = A$ không quá $A \varepsilon$. Vì $\varepsilon$ tùy ý, biểu thức ở giữa tiến tới $A$. Cuối cùng, $N (1 - e^{-1/N}) \to 1$.
:::

Giả thiết $d_n \ge 0$ chỉ được dùng một lần, nhưng không thể bỏ. Với $d_n = (-1)^n n$ ta có $(1 - x) D(x) = -\frac{(1 - x) x}{(1 + x)^2} \to 0$, nhưng các tổng đến $N$ chia cho $N$ lần lượt gần $\frac12$ và $-\frac12$, luân phiên nhau.

::: example ex:taub-one-sided (Các đa thức ở hai phía của một bước nhảy)
Với các bậc nhỏ, ta tìm được các đa thức bằng tay. Đặt
$$ p(t) = \frac{t (e t - 1)}{e - 1} , \qquad P(t) = t \big( 1 + e + e^2 - e (e + 1) t \big) . $$
Trên $[0, \frac1e]$ ta có $p \le 0 \le g$. Trên $[\frac1e, 1]$, hàm $t \, p(t)$ tăng đến $1$, nên $p(t) \le \frac1t$. Trên $[0, \frac1e]$ ta có $P \ge 0$. Trên $[\frac1e, 1]$, hàm $t P(t)$ lúc đầu tăng rồi giảm, và bằng 1 tại cả hai đầu mút, nên $P(t) \ge \frac1t$. Các tích phân là
$$ \int_0^1 p \, dt = \frac{1}{e - 1} \Big( \frac e3 - \frac12 \Big) = 0.2363 , \qquad \int_0^1 P \, dt = \frac{1 + e + e^2}{2} - \frac{e (e + 1)}{3} = 2.1846 . $$
Vậy dưới các giả thiết của @thm:taub-karamata, các số $\frac1N \sum_{n \le N} d_n$ trong giới hạn nằm giữa $0.236 A$ và $2.185 A$. Hai cận này đã cho đúng cấp tăng. Các bậc cao hơn cải thiện các thừa số này. Bảng sau ghi các tích phân tốt nhất với mỗi bậc, tìm bằng một phép tối ưu số.

| Bậc | $\int p$ lớn nhất | $\int P$ nhỏ nhất |
| --- | --- | --- |
| $2$ | $0.236$ | $2.185$ |
| $4$ | $0.435$ | $1.801$ |
| $6$ | $0.584$ | $1.538$ |
| $8$ | $0.656$ | $1.422$ |
| $10$ | $0.710$ | $1.340$ |
| $12$ | $0.741$ | $1.298$ |

Các tích phân tiến tới 1, nhưng chậm. Phương pháp này chứng minh được giới hạn, nhưng nói rất ít về tốc độ.
:::

## Định lý của Hardy và Littlewood

::: theorem thm:taub-hardy-littlewood (Định lý Tauber của Hardy-Littlewood) {lean="none: Mathlib có định lý Abel về chuỗi lũy thừa và không có định lý đảo nào của định lý này"}
Cho $a_0, a_1, \dots$ là các số thực sao cho $f(x) = \sum_{n \ge 0} a_n x^n$ hội tụ với $0 \le x < 1$ và $f(x) \to s$ khi $x \to 1-$. Cho $C$ là một hằng số thỏa mãn $n a_n \ge -C$ với mọi $n \ge 1$. Khi đó $\sum_{n \ge 0} a_n$ hội tụ và có tổng $s$.
:::

::: proof
Ta có thể lấy $C \ge 0$. Theo @thm:taub-tauber-second, chỉ cần chỉ ra rằng các trung bình của các số $n a_n$ tiến tới 0. Các số $d_n = n a_n + C$ không âm, nên @thm:taub-karamata cho các trung bình của chúng, nếu ta biết giới hạn của $(1 - x) \sum d_n x^n$. Muốn vậy ta cần $(1 - x) f'(x)$, và ta tìm giới hạn của biểu thức này trước.

*Bước 1. Ta có $(1 - x) f'(x) \to 0$ khi $x \to 1-$.* Với $0 \le x < 1$,
$$ f''(x) = \sum_{n=2}^{\infty} (n - 1) \, n a_n \, x^{n-2} \ge -C \sum_{n=2}^{\infty} (n - 1) x^{n-2} = - \frac{C}{(1 - x)^2} . $$ {#eq:taub-second-derivative}
Cho $0 < \eta < 1$. Ta áp dụng công thức Taylor (@thm:taylor-lagrange) tại $x$ với các bước $\eta (1 - x)$ và $-\eta (1 - x)$.

Với $x' = x + \eta (1 - x)$, có $\xi$ giữa $x$ và $x'$ sao cho
$$ f(x') = f(x) + \eta (1 - x) f'(x) + \tfrac12 \eta^2 (1 - x)^2 f''(\xi) . $$
Vì $1 - \xi \ge (1 - \eta) (1 - x)$, @eq:taub-second-derivative cho $(1 - x)^2 f''(\xi) \ge - \frac{C}{(1 - \eta)^2}$. Vậy
$$ (1 - x) f'(x) \le \frac{f(x') - f(x)}{\eta} + \frac{C \eta}{2 (1 - \eta)^2} . $$
Đặt $x'' = x - \eta (1 - x)$. Số này dương khi $x$ đủ gần 1, và khi đó có $\xi$ giữa $x''$ và $x$ sao cho
$$ f(x'') = f(x) - \eta (1 - x) f'(x) + \tfrac12 \eta^2 (1 - x)^2 f''(\xi) . $$
Lần này $1 - \xi \ge 1 - x$, nên $(1 - x)^2 f''(\xi) \ge -C$ và
$$ (1 - x) f'(x) \ge \frac{f(x) - f(x'')}{\eta} - \frac{C \eta}{2} . $$
Khi $x \to 1-$ với $\eta$ cố định, ta cũng có $x', x'' \to 1-$, và hai thương tiến tới 0. Vậy giới hạn trên của $(1 - x) f'(x)$ không vượt quá $\frac{C \eta}{2 (1 - \eta)^2}$, và giới hạn dưới ít nhất là $-\frac{C\eta}{2}$. Vì $\eta$ tùy ý, giới hạn bằng 0.

*Bước 2. Các trung bình của $n a_n$ tiến tới 0.* Đặt $d_n = n a_n + C$ với $n \ge 0$, nên $d_0 = C$. Khi đó $d_n \ge 0$, và
$$ (1 - x) \sum_{n=0}^{\infty} d_n x^n = (1 - x) x f'(x) + C \to C \qquad (x \to 1-) . $$
Theo @thm:taub-karamata, $\frac1n \sum_{k=0}^{n} d_k \to C$. Do đó
$$ \frac1n \sum_{k=1}^{n} k a_k = \frac1n \sum_{k=0}^{n} d_k - C \, \frac{n + 1}{n} \to 0 . $$

*Bước 3.* Theo @thm:taub-tauber-second, chuỗi $\sum a_n$ hội tụ đến $s$.
:::

Đây là **định lý Tauber của Hardy-Littlewood**. Định lý không có giả thiết nào về việc $f(x)$ tiến tới $s$ nhanh đến mức nào, và cũng không cho tốc độ nào của $s_n \to s$. Điều kiện của định lý là điều kiện một phía. Với $C = 0$, khi mọi $a_n$ với $n \ge 1$ đều không âm, định lý rất dễ: các tổng riêng không giảm, và $\sum_{n \le N} a_n x^n \le f(x)$ cho thấy chúng bị chặn trên. Sức mạnh của định lý là ở chỗ các số hạng được phép có cả hai dấu, miễn là các số hạng âm có độ lớn không vượt quá $\frac Cn$.

Ba năm trước đó, Littlewood đã chứng minh định lý với một điều kiện hai phía, và cho các số hạng phức.

::: corollary cor:taub-littlewood (Định lý Littlewood) {lean="none: Mathlib có định lý Abel về chuỗi lũy thừa và không có định lý đảo nào của định lý này"}
Cho $a_0, a_1, \dots$ là các số phức sao cho $f(x) = \sum_{n \ge 0} a_n x^n$ hội tụ với $0 \le x < 1$ và $f(x) \to s$ khi $x \to 1-$. Cho $C$ là một hằng số thỏa mãn $n |a_n| \le C$ với mọi $n \ge 1$. Khi đó $\sum_{n \ge 0} a_n$ hội tụ và có tổng $s$.
:::

::: proof
Với $x$ thực, phần thực của $f(x)$ là $\sum (\operatorname{Re} a_n) x^n$, và phần này tiến tới $\operatorname{Re} s$. Vì $n \operatorname{Re} a_n \ge -C$, @thm:taub-hardy-littlewood cho $\sum \operatorname{Re} a_n = \operatorname{Re} s$. Chứng minh cho các phần ảo cũng như vậy.
:::

Có cận nào yếu hơn $\frac Cn$ mà vẫn đủ không? Littlewood chỉ ra rằng không có: nếu $\varphi(n) \to \infty$, dù chậm đến đâu, thì điều kiện $n |a_n| \le \varphi(n)$ là không đủ. Trong @exr:taub-littlewood-best, bạn được dẫn đến chứng minh.

::: check chk:taub-karamata
1. Đặt $d_n = 1 + (-1)^n$. Tìm giới hạn $A$ trong @thm:taub-karamata, và kiểm tra kết luận.
2. Với một đa thức $p \le g$ trên $[0, 1]$, số $p(0)$ phải có dấu gì? Giá trị $P(1)$ không thể nhỏ hơn số nào?
3. Có áp dụng được @thm:taub-hardy-littlewood cho chuỗi với $a_n = \frac{(-1)^n}{\sqrt n}$, $n \ge 1$, không? Chuỗi này có hội tụ không?
:::
