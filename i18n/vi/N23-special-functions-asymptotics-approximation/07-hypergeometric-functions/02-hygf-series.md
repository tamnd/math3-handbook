---
title: "Chuỗi, một tích phân, và giá trị tại 1"
source: content/N23-special-functions-asymptotics-approximation/07-hypergeometric-functions/02-hygf-series.md
source_hash: "f4ebf642"
translator: agent
reviewed_by: ""
---

## Định nghĩa

::: definition def:hygf-gauss (Hàm siêu bội) {lean="none: Mathlib có hàm này; mối liên kết sẽ có cùng với tệp Lean của tập này"}
Cho $a, b, c \in \mathbb{C}$, trong đó $c$ không thuộc $\{0, -1, -2, \dots\}$. Với $|z| < 1$, **hàm siêu bội** với các tham số $a$, $b$, $c$ là
$$ F(a, b; c; z) = \sum_{n=0}^{\infty} \frac{(a)_n (b)_n}{(c)_n \, n!} \, z^n = 1 + \frac{ab}{c} \, z + \frac{a (a + 1) \, b (b + 1)}{c (c + 1) \cdot 2} \, z^2 + \cdots . $$ {#eq:hygf-gauss}
:::

Điều kiện về $c$ nói rằng không mẫu số nào bằng 0. Nhiều cuốn sách viết ${}_2F_1$ thay cho $F$, vì có hai tham số ở trên và một tham số ở dưới. Gọi $u_n$ là hệ số của $z^n$. Tỉ số $\frac{u_{n+1}}{u_n} = \frac{(n + a)(n + b)}{(n + c)(n + 1)}$ tiến tới 1. Vậy bán kính hội tụ bằng 1, trừ một ngoại lệ. Nếu $a$ hoặc $b$ là một trong các số $0, -1, -2, \dots$ thì $u_n = 0$ kể từ một $n$ nào đó, và $F$ là một đa thức của $z$. Chẳng hạn,
$$ F(-2, b; c; z) = 1 - \frac{2b}{c} \, z + \frac{b (b + 1)}{c (c + 1)} \, z^2 . $$

Độ lớn của $u_n$ suy ra từ $(a)_n = \Gamma(a + n)/\Gamma(a)$ và @cor:eums-ratio: nếu cả $a$ và $b$ đều không thuộc $\{0, -1, -2, \dots\}$ thì
$$ u_n = \frac{\Gamma(c)}{\Gamma(a) \Gamma(b)} \cdot \frac{\Gamma(a + n) \, \Gamma(b + n)}{\Gamma(c + n) \, \Gamma(1 + n)} = \frac{\Gamma(c)}{\Gamma(a) \Gamma(b)} \, n^{a + b - c - 1} \Big( 1 + O \Big( \frac1n \Big) \Big) . $$ {#eq:hygf-coefficient-size}

Các hàm của @sec:hygf-opening là
$$ \begin{aligned} \operatorname{Log}(1 + z) &= z \, F(1, 1; 2; -z) , & \arcsin z &= z \, F \big( \tfrac12, \tfrac12; \tfrac32; z^2 \big) , \\ (1 - z)^{-a} &= F(a, b; b; z) , & K(k) &= \tfrac\pi2 \, F \big( \tfrac12, \tfrac12; 1; k^2 \big) . \end{aligned} $$ {#eq:hygf-members}
Các hàm này, với $a = 1$ và $a = -\frac12$ cho các lũy thừa, cùng với một đa thức là sáu đường cong của @fig:hygf-members.

::: example ex:hygf-arcsin (Một giá trị của arcsin)
Từ @eq:hygf-members với $z = \frac12$, ta được $F(\frac12, \frac12; \frac32; \frac14) = 2 \arcsin \frac12 = \frac\pi3$. Chuỗi là
$$ \frac\pi3 = 1 + \frac{1}{24} + \frac{3}{640} + \frac{5}{7168} + \cdots . $$
Bốn số hạng này cho $1.0470517$, còn $\frac\pi3 = 1.0471976$.
:::

## Tích phân Euler

::: theorem thm:hygf-euler-integral (Tích phân Euler) {lean="none: Mathlib có tích phân Beta nhưng không có tích phân này"}
Cho $\operatorname{Re} c > \operatorname{Re} b > 0$ và $a \in \mathbb{C}$. Hàm
$$ E(z) = \frac{\Gamma(c)}{\Gamma(b) \, \Gamma(c - b)} \int_0^1 t^{b-1} (1 - t)^{c-b-1} (1 - zt)^{-a} \, dt $$ {#eq:hygf-euler-integral}
chỉnh hình trên $\mathbb{C} \setminus [1, \infty)$, và $E(z) = F(a, b; c; z)$ với $|z| < 1$.
:::

::: proof
*Hàm dưới dấu tích phân.* Lũy thừa của $1 - zt$ lấy theo giá trị chính. Ta cần biết rằng $1 - zt$ không bao giờ thuộc $(-\infty, 0]$. Nếu $1 - zt = -r$ với $r \ge 0$ và $0 \le t \le 1$ thì $t > 0$ và $z = \frac{1 + r}{t} \ge 1$, và các $z$ này đã bị loại.

*Tích phân là hàm chỉnh hình.* Cho $K$ là một tập con compact của $\mathbb{C} \setminus [1, \infty)$. Tập mọi $1 - zt$ với $z \in K$ và $0 \le t \le 1$ là một tập con compact của mặt phẳng có vết cắt. Vậy $|(1 - zt)^{-a}| \le C_K$ với một hằng số $C_K$. Giá trị tuyệt đối của hàm dưới dấu tích phân không vượt quá $C_K \, t^{\operatorname{Re} b - 1} (1 - t)^{\operatorname{Re}(c - b) - 1}$, và hàm này khả tích. Theo @lem:gmfn-parameter, $E$ chỉnh hình.

*Chuỗi.* Cho $|z| < 1$. Theo @prop:cps-binomial, $(1 - zt)^{-a} = \sum_n \frac{(a)_n}{n!} z^n t^n$, và chuỗi hội tụ đều với $0 \le t \le 1$. Ta nhân chuỗi với hàm khả tích $t^{b-1} (1 - t)^{c-b-1}$ rồi lấy tích phân từng số hạng. Theo @prop:gz-beta-gamma,
$$ \frac{\Gamma(c)}{\Gamma(b) \Gamma(c - b)} \int_0^1 t^{b + n - 1} (1 - t)^{c - b - 1} \, dt = \frac{\Gamma(c)}{\Gamma(b)} \cdot \frac{\Gamma(b + n)}{\Gamma(c + n)} = \frac{(b)_n}{(c)_n} . $$
Vậy hệ số của $z^n$ là $\frac{(a)_n (b)_n}{(c)_n \, n!}$.
:::

Tích phân này có nghĩa cả ở rất xa ngoài đĩa hội tụ. Chẳng hạn,
$$ F(1, 1; 2; z) = \int_0^1 \frac{dt}{1 - zt} = -\frac{\operatorname{Log}(1 - z)}{z} , \qquad F(1, 1; 2; -9) = \frac{\ln 10}{9} . $$
Ở đây nửa đường thẳng $[1, \infty)$ là một trở ngại thật sự. Ở phía trên và ở phía dưới một điểm $x > 1$, các giá trị của $\operatorname{Log}(1 - z)$ có hai giới hạn khác nhau một lượng $2 \pi i$.

## Thác triển

Giả thiết $\operatorname{Re} c > \operatorname{Re} b > 0$ là của tích phân, không phải của hàm. Hai hệ thức giữa các tham số lân cận cho phép bỏ giả thiết này.

::: theorem thm:hygf-continuation (Thác triển lên mặt phẳng bỏ đi một vết cắt) {lean="none: Mathlib chỉ có hàm này dưới dạng tổng của chuỗi"}
Cho $a, b, c \in \mathbb{C}$ với $c \notin \{0, -1, -2, \dots\}$.

1. Hàm $F(a, b; c; z)$ có đúng một thác triển chỉnh hình từ đĩa $|z| < 1$ lên $\mathbb{C} \setminus [1, \infty)$. Ta cũng viết $F(a, b; c; z)$ cho thác triển này.
2. Cố định $z \in \mathbb{C} \setminus [1, \infty)$, và cho các tham số là các hàm chỉnh hình $a(s)$, $b(s)$, $c(s)$ của $s$ trong một tập mở, với $c(s) \notin \{0, -1, -2, \dots\}$. Khi đó $F(a(s), b(s); c(s); z)$ là một hàm chỉnh hình của $s$. Nói riêng, $F(a, b; c; z)$ chỉnh hình theo từng tham số.
:::

::: proof
Có nhiều nhất một thác triển, theo định lý đồng nhất (@thm:cif-identity), vì miền là liên thông. Để chứng minh sự tồn tại, ta bắt đầu từ tích phân Euler và mở rộng tập các tham số trong hai bước.

*Hai hệ thức.* Với $|z| < 1$,
$$ F(a, b; c; z) = F(a, b; c + 1; z) + \frac{ab}{c (c + 1)} \, z \, F(a + 1, b + 1; c + 2; z) , $$ {#eq:hygf-raise-c}
$$ F(a, b; c; z) = F(a, b + 1; c + 1; z) - \frac{a (c - b)}{c (c + 1)} \, z \, F(a + 1, b + 1; c + 2; z) . $$ {#eq:hygf-raise-b}
Ta so sánh các hệ số của $z^n$. Với $n = 0$, cả hai vế bằng 1. Cho $n \ge 1$. Số hạng cuối của @eq:hygf-raise-c có hệ số $\frac{(a)_n (b)_n}{(n - 1)! \, (c)_{n+1}}$. Hiệu của hai số hạng đầu có cùng hệ số này, vì
$$ \frac{1}{(c)_n} - \frac{1}{(c + 1)_n} = \frac{(c + n) - c}{(c)_{n+1}} = \frac{n}{(c)_{n+1}} . $$
Đối với @eq:hygf-raise-b, ta dùng
$$ \frac{(b)_n}{(c)_n} - \frac{(b + 1)_n}{(c + 1)_n} = \frac{(b + 1)_{n-1}}{(c + 1)_{n-1}} \Big( \frac bc - \frac{b + n}{c + n} \Big) = -\frac{(c - b) \, n}{c} \cdot \frac{(b + 1)_{n-1}}{(c + 1)_n} , $$
rồi nhân với $\frac{(a)_n}{n!}$.

*Khởi đầu.* Cho $\operatorname{Re} b > 0$ và $\operatorname{Re}(c - b) > 0$. Khi đó $E(z)$ là thác triển cần tìm. Với $z$ cố định và các tham số phụ thuộc vào $s$, tích phân trong @eq:hygf-euler-integral chỉnh hình theo $s$, theo @lem:gmfn-parameter. Các thừa số gamma cũng chỉnh hình, vì $1/\Gamma$ là hàm nguyên.

*Bước thứ nhất: phần thực của $c$ nhỏ.* Ta chứng minh cả hai khẳng định với $\operatorname{Re} b > 0$ và $\operatorname{Re}(c - b) > -n$, bằng quy nạp theo $n$. Trường hợp $n = 0$ là phần khởi đầu. Trong bước từ $n$ đến $n + 1$, ta xét hai hàm ở vế phải của @eq:hygf-raise-c. Các tham số thứ hai của hai hàm này là $b$ và $b + 1$, có phần thực dương, và trong cả hai hàm, $c - b + 1$ thay cho $c - b$. Hơn nữa, $c + 1$ và $c + 2$ không thuộc $\{0, -1, -2, \dots\}$. Vậy vế phải có một thác triển, và thác triển này chỉnh hình theo $s$. Hệ thức chuyển các tính chất này sang vế trái.

*Bước thứ hai: phần thực của $b$ nhỏ.* Bây giờ ta đã biết các khẳng định với $\operatorname{Re} b > 0$ và mọi $c$. Ta chứng minh các khẳng định với $\operatorname{Re} b > -m$ và mọi $c$, bằng quy nạp theo $m$. Cả hai hàm ở vế phải của @eq:hygf-raise-b có $b + 1$ thay cho $b$. Vậy bước quy nạp tiến hành theo cùng một cách.
:::

@fig:hygf-cut cho thấy đĩa và miền lớn hơn. Theo định lý đồng nhất, hai hệ thức trên đúng đối với các thác triển, và $F(a, b; c; z) = F(b, a; c; z)$ cũng đúng trên miền này. Phần 2 cho một phương pháp mà ta dùng nhiều lần. Giả sử một đồng nhất thức giữa các giá trị của $F$ đúng với mọi tham số trong một tập mở nào đó. Khi đó đồng nhất thức đúng với mọi tham số mà tại đó cả hai vế đều xác định. Để chứng minh, ta áp dụng định lý đồng nhất lần lượt cho từng tham số.

::: figure fig:hygf-cut {fig=n23-hygf-cut width=0.7}
Chuỗi hội tụ trong đĩa $|z| < 1$. Thác triển chỉnh hình trong mặt phẳng bỏ đi vết cắt $[1, \infty)$ (đường đậm). Với $z$ ở ngoài đĩa, các điểm $zt$ với $0 \le t \le 1$ tạo thành đoạn thẳng từ 0 đến $z$. Đoạn này không gặp vết cắt, nên $1 - zt$ không bao giờ thuộc $(-\infty, 0]$.
:::

## Giá trị tại 1

::: theorem thm:hygf-gauss (Định lý Gauss) {lean="none: Mathlib không có tổng này"}
Cho $c \notin \{0, -1, -2, \dots\}$ và $\operatorname{Re}(c - a - b) > 0$. Khi đó chuỗi @eq:hygf-gauss hội tụ tuyệt đối với $|z| \le 1$, tổng của chuỗi liên tục trên đĩa đóng này, và
$$ F(a, b; c; 1) = \frac{\Gamma(c) \, \Gamma(c - a - b)}{\Gamma(c - a) \, \Gamma(c - b)} . $$ {#eq:hygf-value-one}
:::

Nếu $c - a$ hoặc $c - b$ là một cực điểm của $\Gamma$ thì vế phải bằng 0.

::: proof
Ta so sánh tổng ứng với $c$ với tổng ứng với $c + 1$. Sau đó ta lặp lại bước này, và ta đã biết tích vô hạn xuất hiện ở đây.

*Sự hội tụ.* Nếu $a$ hoặc $b$ thuộc $\{0, -1, -2, \dots\}$ thì tổng là hữu hạn. Trong trường hợp còn lại, $|u_n| \le C n^{-1 - \operatorname{Re}(c - a - b)}$ theo @eq:hygf-coefficient-size. Vậy $\sum |u_n|$ hội tụ. Theo @thm:weierstrass-m-test, chuỗi hội tụ đều với $|z| \le 1$, và tổng của chuỗi liên tục trên đĩa đóng này. Trong mọi trường hợp, $n u_n \to 0$.

*Một bước.* Ta cố định $a$ và $b$, và viết $u_n(c)$ và $S(c) = \sum_n u_n(c)$. Từ tỉ số của hai số hạng, ta được
$$ n u_n - (n + 1) u_{n+1} = u_n \, \frac{n (c + n) - (a + n)(b + n)}{c + n} = u_n \, \frac{(c - a - b) n - ab}{c + n} . $$
Tổng của vế trái trên mọi $n \ge 0$ bằng $0$, vì $n u_n \to 0$. Ở vế phải, ta dùng
$$ (c - a - b) \, n - ab = (c - a - b)(c + n) - (c - a)(c - b) , \qquad \frac{u_n(c)}{c + n} = \frac{u_n(c + 1)}{c} . $$
Công thức thứ hai chính là $(c)_n (c + n) = c \, (c + 1)_n$. Vậy $0 = (c - a - b) \, S(c) - \frac{(c - a)(c - b)}{c} \, S(c + 1)$, tức là
$$ S(c) = \frac{(c - a)(c - b)}{c \, (c - a - b)} \, S(c + 1) . $$ {#eq:hygf-gauss-step}

*Nhiều bước.* Ta lặp lại @eq:hygf-gauss-step $N$ lần:
$$ S(c) = S(c + N) \prod_{n=0}^{N-1} \frac{(n + c - a)(n + c - b)}{(n + c)(n + c - a - b)} . $$
Hai tổng $(c - a) + (c - b)$ và $c + (c - a - b)$ bằng nhau, và cả $c$ lẫn $c - a - b$ đều không thuộc $\{0, -1, -2, \dots\}$. Theo @thm:gmfn-rational-product, tích này tiến tới vế phải của @eq:hygf-value-one.

*Giới hạn của $S(c + N)$ bằng 1.* Đặt $\gamma = |a| + |b| + 1$, và cho $N$ lớn đến mức $\operatorname{Re} c + N \ge \gamma$. Khi đó $|(c + N)_n| \ge (\gamma)_n$, và do đó
$$ |u_n(c + N)| \le \frac{(|a|)_n (|b|)_n}{(\gamma)_n \, n!} . $$
Tổng của các cận này theo $n$ hội tụ theo phần thứ nhất, vì $\gamma - |a| - |b| = 1 > 0$. Với mỗi $n \ge 1$, ta có $u_n(c + N) \to 0$ khi $N \to \infty$, và $u_0 = 1$. Các cận không phụ thuộc vào $N$, nên ta có thể lấy giới hạn trong từng số hạng, và $S(c + N) \to 1$.
:::

Đây là cách làm của Gauss [@gauss1813b, Mục 17 đến 23]. Nếu $\operatorname{Re} c > \operatorname{Re} b > 0$ thì có một cách ngắn hơn: tích phân Euler tại $z = 1$ là một tích phân Beta.

::: example ex:hygf-gauss-values (Ba giá trị tại 1)
1. Đối với $F(\frac12, \frac12; \frac32; 1)$, định lý cho $\frac{\Gamma(3/2) \, \Gamma(1/2)}{\Gamma(1)^2} = \frac\pi2$. Đây là $\arcsin 1$.
2. Đối với $F(1, 1; 3; 1)$, định lý cho $\frac{\Gamma(3) \, \Gamma(1)}{\Gamma(2)^2} = 2$. Các số hạng là $\frac{2}{(n + 1)(n + 2)} = \frac{2}{n + 1} - \frac{2}{n + 2}$, và tổng của chúng bằng 2.
3. Đối với $F(-\frac12, -\frac12; 1; 1)$, định lý cho $\frac{\Gamma(1) \, \Gamma(2)}{\Gamma(3/2)^2} = \frac4\pi$. Ta sẽ gặp số này trong @exr:hygf-ellipse.
:::

::: check chk:hygf-series
1. Tính $F(2, 1; 4; 1)$.
2. Với những $c$ nào thì chuỗi $F(1, 2; c; z)$ hội tụ tuyệt đối tại $z = -1$?
3. Tích phân Euler không hội tụ với $b = -\frac12$. Hệ thức nào, chỉ dùng một lần, viết được $F(a, -\frac12; 1; z)$ qua các hàm mà đối với chúng tích phân này hội tụ?
:::
