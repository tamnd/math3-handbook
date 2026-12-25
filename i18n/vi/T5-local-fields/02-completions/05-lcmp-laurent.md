---
title: "Chuỗi Laurent hình thức"
source: content/T5-local-fields/02-completions/05-lcmp-laurent.md
source_hash: "6a222974"
translator: agent
reviewed_by: ""
---

## Một trường không có số nhớ

Cho $k$ là một trường bất kỳ. Một **chuỗi Laurent hình thức** trên $k$ là một tổng
$$ x = \sum_{i \geq m} a_it^i , \qquad m \in \mathbb{Z}, \; a_i \in k , $$
được cho bởi các hệ số của nó. Ta không đòi hỏi sự hội tụ nào trong $k$. Ta cộng hai chuỗi theo các hệ số, và tích có các hệ số $\sum_{i + j = n} a_ib_j$, đó là các tổng hữu hạn. Tập các chuỗi này là vành $k((t))$, và $k[[t]]$ là vành các chuỗi có $m = 0$ (@prop:acmp-power-series). Với $x \neq 0$, gọi $v(x)$ là $i$ nhỏ nhất có $a_i \neq 0$. Khi đó $v(xy) = v(x) + v(y)$, vì tích của hai hệ số thấp nhất là một phần tử khác 0. Ngoài ra, $v(x + y) \geq \min(v(x), v(y))$. Ta cố định một số $c > 1$ và đặt $\lvert x \rvert = c^{-v(x)}$ và $\lvert 0 \rvert = 0$.

::: proposition prop:lcmp-laurent-field (Trường các chuỗi Laurent hình thức)
$k((t))$ là một trường đầy đủ có định giá rời rạc. Vành các số nguyên của nó là $k[[t]]$, trường thặng dư của nó là $k$, và $t$ là một phần tử đơn trị hóa. Nó là bổ sung đầy đủ của trường các hàm hữu tỉ $k(t)$ tại chỗ của $t$.
:::

::: proof
*Tính đầy đủ.* Cho $(x_n)$ là một dãy Cauchy trong $k((t))$. Với mỗi $i$, hệ số của $t^i$ trong $x_n$ không đổi khi $n$ đủ lớn, vì $\lvert x_n - x_m \rvert < c^{-i}$ nói rằng các hệ số cho tới $t^i$ trùng nhau. Gọi $a_i$ là hằng số này. Các giá trị $\lvert x_n \rvert$ bị chặn, nên có một $m$ sao cho mọi hệ số của các lũy thừa thấp hơn $t^m$ bằng 0. Khi đó $x_n \to \sum_{i \geq m} a_it^i$.

*Nghịch đảo.* Vậy $k[[t]]$ là đầy đủ, và @prop:lcmp-series cùng với công thức @eq:lcmp-geometric đúng trong vành này, vì các chứng minh của chúng chỉ dùng các quy tắc của $\lvert x \rvert$. Lấy $x \neq 0$. Khi đó $x = at^m(1 - h)$ với $a \in k^\times$ và $\lvert h \rvert < 1$, và $x^{-1} = a^{-1}t^{-m}\sum_{n \geq 0} h^n$. Vậy $k((t))$ là một trường. Các khẳng định về $k[[t]]$, $k$ và $t$ suy ra từ định nghĩa của $v$.

*Bổ sung đầy đủ.* Một đa thức $g \neq 0$ trong $k[t]$ có cùng cấp tại 0 khi xem như một đa thức và khi xem như một chuỗi. Vậy phép bao hàm $k[t] \to k((t))$ thác triển thành một phép nhúng của $k(t)$ bảo toàn giá trị tuyệt đối của chỗ $t$. Các tổng $\sum_{m \leq i \leq n} a_it^i$ thuộc $k(t)$ và hội tụ tới $\sum_{i \geq m} a_it^i$. Vậy $k(t)$ trù mật, và @cor:lcmp-recognize cho ta khẳng định cần chứng minh.
:::

::: lean prop:lcmp-laurent-field
:::

Ở đây $S = k$ là một hệ đại diện mà bản thân nó là một trường. Khai triển của @thm:lcmp-expansion theo $\pi = t$ chính là chuỗi đó, và các chữ số được cộng và nhân mà không có số nhớ.

## Các chỗ khác

Với $a \in k$, phép thế $t \mapsto t - a$ là một tự đẳng cấu của $k(t)$ trên $k$. Nó chuyển chỗ của $t$ thành chỗ của $t - a$. Vậy bổ sung đầy đủ tại $t - a$ là $k((t - a))$, trường các chuỗi theo biến $t - a$. Tương tự, $t \mapsto \frac1t$ chuyển chỗ của $t$ thành chỗ ở vô cực, và bổ sung đầy đủ ở đó là $k((\frac1t))$.

::: example ex:lcmp-three-places (Một hàm tại ba chỗ)
Lấy $x = \frac{1}{1 - t}$ trong $k(t)$. Tại $t = 0$, nó là $1 + t + t^2 + \cdots$ Tại $t = 1$, nó là $-(t - 1)^{-1}$, một chuỗi có một số hạng, và $v = -1$. Tại vô cực, đặt $u = \frac1t$. Khi đó $x = \frac{u}{u - 1} = -(u + u^2 + u^3 + \cdots)$, và $v = 1$. Các cấp 0, $-1$, 1 có tổng 0, đúng như [[product-formula|công thức tích]] đòi hỏi (@prop:labs-product-formula).
:::

Tại chỗ của một đa thức bất khả quy $P$ có hệ số cao nhất 1 và bậc $d > 1$, các chữ số là các đa thức có bậc nhỏ hơn $d$, và chúng có số nhớ, như trong @ex:lcmp-f9. Trong ví dụ đó, ta có thể chọn các chữ số tốt hơn.

::: example ex:lcmp-better-digits (Trường $\mathbb{F}_9$ bên trong một bổ sung đầy đủ)
Gọi $K$ là bổ sung đầy đủ của $\mathbb{F}_3(t)$ tại $P = t^2 + 1$. Quy tắc của @sec:lcmp-opening tìm được một căn bậc hai $w \in \mathbb{F}_3[[P]]$ của $1 - P$ có hạng tử tự do 1, vì 2 khả nghịch trong $\mathbb{F}_3$. Các số hạng đầu của nó là $w = 1 + P + P^2 + 2P^3 + \cdots$. Đặt $\iota = \frac tw$. Khi đó
$$ \iota^2 = \frac{t^2}{w^2} = \frac{P - 1}{1 - P} = -1 . $$
Vậy $K$ chứa trường $\mathbb{F}_3(\iota) = \mathbb{F}_9$. Chín phần tử $a + b\iota$ của trường này là một hệ đại diện, vì $\iota \equiv t \pmod P$. Với các chữ số này không có số nhớ, và $K = \mathbb{F}_9((P))$. Chương 4 chứng minh rằng với mỗi trường đầy đủ có đặc số $p$, định giá rời rạc và trường thặng dư hữu hạn, luôn có một cách chọn như vậy.
:::

## Những chuỗi nào là hàm hữu tỉ

Các chữ số của một số hữu tỉ là tuần hoàn kể từ một vị trí nào đó (@prop:padl-periodic). Với các chuỗi trên một trường hữu hạn, điều tương tự cũng đúng, và chứng minh ngắn hơn.

::: proposition prop:lcmp-rational (Các chuỗi hữu tỉ) {lean="none: Mathlib không có tiêu chuẩn cho chuỗi lũy thừa hữu tỉ qua các hệ thức truy hồi tuyến tính"}
Cho $k$ là một trường và $x = \sum_{i \geq 0} a_it^i \in k[[t]]$.

1. $x \in k(t)$ khi và chỉ khi có $d \geq 1$, $c_1, \ldots, c_d \in k$ và $N \geq d$ với
$$ a_n = c_1a_{n - 1} + c_2a_{n - 2} + \cdots + c_da_{n - d} \qquad \text{với mọi } n \geq N . $$ {#eq:lcmp-recursion}
2. Nếu $k$ hữu hạn thì $x \in k(t)$ khi và chỉ khi dãy $(a_i)$ tuần hoàn kể từ một vị trí nào đó.
:::

::: proof
1. Giả sử có @eq:lcmp-recursion, và đặt $h = 1 - c_1t - \cdots - c_dt^d$. Với $n \geq N$, hệ số của $t^n$ trong $hx$ là $a_n - c_1a_{n - 1} - \cdots - c_da_{n - d} = 0$. Vậy $hx$ là một đa thức, và $x \in k(t)$.

Ngược lại, giả sử $x = \frac gh$ với các đa thức $g$ và $h$ không có nhân tử chung. Nếu $t$ chia hết $h$ thì nó không chia hết $g$, và $v(x) < 0$. Vậy $h(0) \neq 0$. Ta chia $g$ và $h$ cho $h(0)$. Khi đó $h = 1 - c_1t - \cdots - c_dt^d$, trong đó $d \geq 1$ và một số $c_i$ có thể bằng 0. Với $n > \deg g$ và $n \geq d$, hệ số của $t^n$ trong $hx = g$ bằng 0, và đây là @eq:lcmp-recursion.

2. Nếu $a_{n + m} = a_n$ với mọi $n \geq N$ thì @eq:lcmp-recursion đúng với $d = m$, $c_m = 1$ và các $c_i$ khác bằng 0. Ngược lại, giả sử có @eq:lcmp-recursion. Khi đó $d$ phần tử $(a_{n - d}, \ldots, a_{n - 1})$ xác định $a_n$, và do đó xác định mọi hệ số sau. Chỉ có hữu hạn bộ gồm $d$ phần tử của $k$. Vậy có cùng một bộ xuất hiện với hai số $n$ khác nhau, và từ đó trở đi dãy là tuần hoàn.
:::

Với $k$ vô hạn, phần 2 có thể không đúng: $\frac{1}{1 - 2t} = \sum 2^nt^n$ trên $\mathbb{Q}$ không tuần hoàn.

::: example ex:lcmp-fibonacci (Các số Fibonacci modulo $p$)
Các hệ số của $x = \frac{1}{1 - t - t^2}$ thỏa mãn $a_n = a_{n - 1} + a_{n - 2}$ với $a_0 = a_1 = 1$. Chúng là các số Fibonacci trong $k$. Trên $\mathbb{F}_2$, chúng là $1, 1, 0, 1, 1, 0, \ldots$ với chu kỳ 3. Vậy
$$ \frac{1}{1 - t - t^2} = (1 + t)(1 + t^3 + t^6 + \cdots) = \frac{1 + t}{1 + t^3} , $$
và quả thật $1 + t^3 = (1 + t)(1 + t + t^2)$ trong $\mathbb{F}_2[t]$. Trên $\mathbb{F}_3$, chu kỳ là 8, và trên $\mathbb{F}_5$, chu kỳ là 20 (@fig:lcmp-laurent).

Ngược lại, giả sử $x$ có các hệ số $1, 0, 1, 1, 0, 1, 1, \ldots$ trong $\mathbb{F}_2$, trong đó $0, 1, 1$ lặp lại. Phần sau số 1 đầu tiên là $t(t + t^2)(1 + t^3 + \cdots)$. Vậy
$$ x = 1 + \frac{t^2(1 + t)}{1 + t^3} = 1 + \frac{t^2}{1 + t + t^2} = \frac{1 + t}{1 + t + t^2} . $$
:::

::: figure fig:lcmp-laurent {fig=t5-lcmp-laurent width=0.95}
Hai mươi bốn hệ số đầu của $\frac{1}{1 - t - t^2}$ trên $\mathbb{F}_2$, $\mathbb{F}_3$ và $\mathbb{F}_5$. Độ đậm của một ô cho biết chữ số của nó, và một dấu ngoặc đánh dấu một chu kỳ. Các chu kỳ là 3, 8 và 20.
:::

## Hai không gian trông giống nhau

::: example ex:lcmp-homeomorphic ($\mathbb{Z}_2$ và $\mathbb{F}_2[[t]]$)
Trong cả hai vành, các chữ số là 0 và 1. Ánh xạ
$$ \mathbb{Z}_2 \to \mathbb{F}_2[[t]] , \qquad \sum s_i2^i \mapsto \sum s_it^i $$
là một song ánh theo @thm:lcmp-expansion. Theo phần 3 của định lý, nó chuyển các lớp modulo $2^n$ thành các lớp modulo $t^n$, nên nó là một phép đồng phôi. Với $c = 2$ cho vành thứ hai, nó còn bảo toàn khoảng cách. T2 đã chứng tỏ rằng $\mathbb{Z}_2$ đồng phôi với tập Cantor (@prop:padl-cantor), nên $\mathbb{F}_2[[t]]$ cũng vậy.

Nhưng không có đẳng cấu vành nào giữa chúng. Trong $\mathbb{F}_2[[t]]$, ta có $1 + 1 = 0$, còn trong $\mathbb{Z}_2$, ta có $1 + 1 = 2 \neq 0$. Các nhóm cộng cũng không đẳng cấu, vì $x + x = 0$ với mọi phần tử chỉ đúng ở một trong hai nhóm.
:::

Vậy tôpô của $\mathcal{O}_K$ nói rất ít về $K$. Chương 9 cho thấy một công thức cho các số nhớ dựng $\mathbb{Z}_p$ từ $\mathbb{F}_p$ như thế nào.

::: check chk:lcmp-laurent
1. Tìm khai triển của $\frac{1}{t^2 - t}$ trên $k$ tại 0 và tại vô cực.
2. Chuỗi $1 + t + t^4 + t^9 + t^{16} + \cdots$ có thuộc $\mathbb{F}_2(t)$ không?
3. Phần tử nào của $\mathbb{F}_3(t)$ có các hệ số $1, 2, 1, 2, 1, 2, \ldots$?
:::
