---
title: "Thang và khai triển"
source: content/N23-special-functions-asymptotics-approximation/05-asymptotic-expansions/02-asxp-definition.md
source_hash: "24f3453c"
translator: agent
reviewed_by: ""
---

## Các ký hiệu O, o và thang tiệm cận

Ta so sánh các hàm ở gần một điểm. Cho $D$ là một tập số thực hoặc số phức, và $z_0$ là một điểm giới hạn của $D$. Nếu $D$ không bị chặn thì $z_0 = \infty$ cũng được phép, và “gần $\infty$” nghĩa là $|z| > r$ với một $r$ nào đó. Cho $f$ và $g$ là các hàm nhận giá trị phức trên $D$. Khi $z \to z_0$ trong $D$, ta viết

- $f = O(g)$ nếu có hằng số $C$ sao cho $|f(z)| \le C |g(z)|$ với mọi $z \in D$ gần $z_0$, $z \ne z_0$;
- $f = o(g)$ nếu với mỗi $\varepsilon > 0$ ta có $|f(z)| \le \varepsilon |g(z)|$ với mọi $z \in D$ gần $z_0$, $z \ne z_0$. Gần đến mức nào có thể phụ thuộc vào $\varepsilon$.

Nếu $g$ không có không điểm ở gần $z_0$, phát biểu thứ nhất nói rằng $\frac fg$ bị chặn ở đó, và phát biểu thứ hai nói rằng $\frac fg \to 0$.

::: definition def:asxp-scale (Thang tiệm cận) {lean="none: Mathlib có các ký hiệu O và o nhưng không có thang tiệm cận"}
Một **thang tiệm cận** khi $z \to z_0$ trong $D$ là một dãy $\varphi_0, \varphi_1, \varphi_2, \dots$ các hàm trên $D$ có hai tính chất:

1. với mỗi $n$, ta có $\varphi_n(z) \ne 0$ với mọi $z \in D$ gần $z_0$, $z \ne z_0$;
2. với mỗi $n \ge 0$, ta có $\varphi_{n+1} = o(\varphi_n)$ khi $z \to z_0$ trong $D$.
:::

Các lũy thừa $1, x, x^2, \dots$ là một thang khi $x \to 0$, và các lũy thừa $1, \frac1x, \frac1{x^2}, \dots$ là một thang khi $x \to \infty$. Tổng quát hơn, các lũy thừa $x^{-\lambda_n}$ là một thang khi $x \to \infty$ nếu các số $\lambda_0 < \lambda_1 < \cdots$ là thực. Nếu $\varphi_n$ là một thang và $g$ không có không điểm ở gần $z_0$ thì $g \varphi_n$ là một thang. @fig:asxp-scale so sánh ba thang ở vô cùng.

::: figure fig:asxp-scale {fig=n23-asxp-scale width=1}
Ba thang tiệm cận khi $x \to \infty$. Mỗi đường cong là đồ thị của $\ln \varphi_n$ theo $\ln x$, với $e \le x \le e^5$. Bên trái: $\varphi_n = (\ln x)^{-n}$ với $n = 0, \dots, 4$. Ở giữa: $\varphi_n = x^{-n}$ với $n = 0, \dots, 4$. Bên phải: $\varphi_n = e^{-n \sqrt x}$ với $n = 0, 1, 2$. Trong mỗi thang, khoảng cách giữa hai đường kề nhau tiến tới vô cùng, nhưng trong thang bên trái, khoảng cách này vẫn chỉ là $1.6$ tại $x = 148$.
:::

## Khai triển

::: definition def:asxp-expansion (Khai triển tiệm cận) {lean="none: Mathlib có các ký hiệu O và o nhưng không có khai triển tiệm cận"}
Cho $(\varphi_n)$ là một thang tiệm cận khi $z \to z_0$ trong $D$, cho $f$ là một hàm trên $D$, và cho $a_0, a_1, \dots$ là các số phức. Chuỗi $\sum a_n \varphi_n$ là một **khai triển tiệm cận** của $f$ khi $z \to z_0$ trong $D$, viết là
$$ f \sim \sum_{n=0}^{\infty} a_n \varphi_n \qquad (z \to z_0 \text{ trong } D) , $$
nếu với mỗi số nguyên $N \ge 0$
$$ f - \sum_{n=0}^{N-1} a_n \varphi_n = O(\varphi_N) \qquad (z \to z_0 \text{ trong } D) . $$ {#eq:asxp-expansion}
:::

Hằng số trong @eq:asxp-expansion có thể phụ thuộc vào $N$, và độ lớn của lân cận của $z_0$ cũng vậy. Định nghĩa không đòi hỏi gì về sự hội tụ. Với $N = 0$, tổng là tổng rỗng, và điều kiện là $f = O(\varphi_0)$.

Nhiều sách viết điều kiện này với $o$. Hai dạng là tương đương. Chuỗi là một khai triển của $f$ khi và chỉ khi
$$ f - \sum_{n=0}^{N-1} a_n \varphi_n = o(\varphi_{N-1}) \qquad \text{với mỗi } N \ge 1 . $$ {#eq:asxp-little-o}
Một chiều là rõ ràng, vì $O(\varphi_N)$ là $o(\varphi_{N-1})$ đối với một thang. Để có chiều kia, ta lấy @eq:asxp-little-o với $N + 1$ thay cho $N$. Hệ thức này nói rằng $f - \sum_{n<N} a_n \varphi_n = a_N \varphi_N + o(\varphi_N)$, và vế phải là $O(\varphi_N)$. Vậy sai số sau $N$ số hạng không chỉ có cỡ của số hạng tiếp theo. Sai số này bằng số hạng tiếp theo, sai khác một lượng $o(\varphi_N)$.

Từ *đều* cần được hiểu cẩn thận khi $D$ là một hình quạt. Nếu khai triển đúng “đều với $\alpha < \arg z < \beta$” thì với mỗi $N$, một hằng số và một lân cận dùng được cho mọi hướng của hình quạt. Đây là @def:asxp-expansion với $D$ là chính hình quạt đó. Nếu khai triển đúng “đều trong mỗi hình quạt đóng nhỏ hơn” thì mỗi hình quạt đóng $\alpha' \le \arg z \le \beta'$ với $\alpha < \alpha' \le \beta' < \beta$ có các hằng số riêng. Các hằng số này có thể tăng khi $\alpha' \to \alpha$ hoặc $\beta' \to \beta$.

::: example ex:asxp-integral (Tích phân S)
Theo @eq:asxp-euler-remainder, $S(x) \sim \sum_{n \ge 0} (-1)^n n! \, x^n$ khi $x \to 0$ trong $[0, \infty)$. Ở đây hằng số đối với sai số sau $N$ số hạng là $N!$, và cận đúng với mọi $x \ge 0$. Với $y = \frac1x$, phát biểu trở thành $S(1/y) \sim \sum_{n \ge 0} (-1)^n n! \, y^{-n}$ khi $y \to \infty$. Ta có thể chuyển qua lại giữa 0 và $\infty$ theo cách này bất cứ khi nào ta muốn.
:::

Chuỗi Taylor cũng là một khai triển. Nếu $f$ có đạo hàm mọi cấp trên một khoảng quanh 0, công thức Taylor cho $f(x) \sim \sum \frac{f^{(n)}(0)}{n!} x^n$ khi $x \to 0$, ngay cả khi chuỗi Taylor phân kỳ với mỗi $x \ne 0$, và cả khi chuỗi hội tụ tới một hàm khác.

Nếu $g$ không có không điểm ở gần $z_0$, ta viết $f \sim g \sum a_n \varphi_n$ thay cho $f \sim \sum a_n \, (g \varphi_n)$. Cách viết này có cùng nghĩa với $\frac fg \sim \sum a_n \varphi_n$. Chẳng hạn $E(x) = \int_x^\infty \frac{e^{-u}}{u} \, du$ thỏa mãn $E(x) = \frac{e^{-x}}{x} S \big( \frac1x \big)$ với $x > 0$, nhờ phép thế $u = x + t$. Vậy
$$ \int_x^\infty \frac{e^{-u}}{u} \, du \sim \frac{e^{-x}}{x} \Big( 1 - \frac1x + \frac{2!}{x^2} - \frac{3!}{x^3} + \cdots \Big) , \qquad x \to \infty . $$ {#eq:asxp-e-one}

## Cái gì duy nhất, cái gì không

::: proposition prop:asxp-unique (Tính duy nhất của các hệ số) {lean="none: Mathlib không có khai triển tiệm cận"}
Cho $(\varphi_n)$ là một thang tiệm cận khi $z \to z_0$ trong $D$. Nếu $f \sim \sum a_n \varphi_n$ thì với mỗi $N \ge 0$
$$ a_N = \lim_{z \to z_0} \frac{f(z) - \sum_{n=0}^{N-1} a_n \varphi_n(z)}{\varphi_N(z)} \qquad (z \to z_0 \text{ trong } D) . $$ {#eq:asxp-coefficients}
Vậy một hàm có nhiều nhất một khai triển tiệm cận theo một thang cho trước.
:::

::: proof
Theo @eq:asxp-little-o với $N + 1$ thay cho $N$, tử số là $a_N \varphi_N + o(\varphi_N)$. Ta chia cho $\varphi_N$, hàm này không có không điểm ở gần $z_0$, và được @eq:asxp-coefficients. Số $a_0$ là một giới hạn chỉ chứa $f$ và $\varphi_0$. Nếu đã biết $a_0, \dots, a_{N-1}$ thì @eq:asxp-coefficients cho $a_N$. Vậy $f$ và thang xác định mọi hệ số.
:::

Thang là một phần của phát biểu. Khi $x \to \infty$, ta có
$$ \frac{1}{1 + x} \sim \sum_{n=1}^{\infty} (-1)^{n-1} x^{-n} \qquad \text{và} \qquad \frac{1}{1 + x} \sim \sum_{n=1}^{\infty} (x - 1) \, x^{-2n} , $$
vì $\frac{1}{1 + x} = \frac{x - 1}{x^2 - 1}$. Các thang là $x^{-n}$ và $(x - 1) x^{-2n}$, và cả hai chuỗi thậm chí còn hội tụ với $x > 1$.

Hàm thì *không* duy nhất. Khi $x \to \infty$, ta có $x^N e^{-x} \to 0$ với mỗi $N$. Vậy $e^{-x} = O(x^{-N})$ với mỗi $N$, và mọi hệ số của hàm này theo thang $x^{-n}$ đều bằng 0. Nếu $f \sim \sum a_n x^{-n}$ thì cũng có $f + e^{-x} \sim \sum a_n x^{-n}$. Khai triển không nhìn thấy một số hạng nhỏ hơn mọi $\varphi_N$. Ta nói rằng $e^{-x}$ *nhỏ hơn mọi bậc* của thang $x^{-n}$.

::: pitfall pit:asxp-equal (Dấu này không phải là dấu bằng)
Công thức $f \sim \sum a_n \varphi_n$ không nói rằng $f$ là tổng của chuỗi. Chuỗi có thể phân kỳ. Chuỗi cũng có thể hội tụ tới một hàm khác $f$, như với $f = e^{-x}$, khi đó tổng bằng 0. Và đừng lẫn lộn hai cách dùng của dấu $\sim$. Phát biểu $f \sim \sum 0 \cdot \varphi_n$ là được phép, nhưng không thương $\frac f0$ nào tiến tới 1.
:::

::: check chk:asxp-definition
1. Dãy $\varphi_n(x) = x^{-n} (2 + \sin x)$ có phải là một thang khi $x \to \infty$ không? Còn $x^{-n} (1 + \sin x)$ thì sao?
2. Tìm khai triển của $\frac{1}{x - 2} + e^{-\sqrt x}$ theo các lũy thừa của $\frac1x$ khi $x \to \infty$.
3. Cho $f(x) \sim \sum a_n x^n$ khi $x \to 0$ trong $(0, \infty)$, và giả sử $f$ thực. Vì sao mọi $a_n$ đều thực?
:::
