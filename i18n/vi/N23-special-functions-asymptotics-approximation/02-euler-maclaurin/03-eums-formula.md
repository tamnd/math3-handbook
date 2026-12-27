---
title: "Công thức"
source: content/N23-special-functions-asymptotics-approximation/02-euler-maclaurin/03-eums-formula.md
source_hash: "f78260db"
translator: agent
reviewed_by: ""
---

## Định lý

Trên một khoảng $[k - 1, k]$, ta lấy tích phân từng phần với hàm $x - k + \frac12$, hàm này trùng với $\tilde B_1(x)$ trừ tại $x = k$. Các số hạng biên là các giá trị của $f$ tại hai đầu mút, mỗi giá trị có trọng số $\frac12$. Mọi bước sau đó là tích phân từng phần với $\tilde B_2, \tilde B_3, \dots$

::: theorem thm:eums-euler-maclaurin (Phép lấy tổng Euler-Maclaurin) {lean="none: Mathlib không có công thức Euler-Maclaurin với số hạng dư cấp m"}
Cho $a < b$ là các số nguyên, cho $m \ge 1$, và giả sử $f \colon [a, b] \to \mathbb{C}$ có $m$ đạo hàm liên tục. Khi đó
$$ \sum_{k=a+1}^{b} f(k) = \int_a^b f(x) \, dx + \sum_{j=1}^{m} \frac{(-1)^j B_j}{j!} \Big( f^{(j-1)}(b) - f^{(j-1)}(a) \Big) + \frac{(-1)^{m+1}}{m!} \int_a^b \tilde B_m(x) f^{(m)}(x) \, dx . $$ {#eq:eums-euler-maclaurin}
:::

::: proof
Ta chứng minh trường hợp $m = 1$ trên mỗi khoảng giữa hai số nguyên liên tiếp. Sau đó ta đi từ $m$ đến $m + 1$ bằng một lần tích phân từng phần trên $[a, b]$.

*Trường hợp $m = 1$.* Cho $a < k \le b$. Tích phân từng phần cho
$$ \int_{k-1}^{k} \Big( x - k + \frac12 \Big) f'(x) \, dx = \frac{f(k) + f(k - 1)}{2} - \int_{k-1}^{k} f(x) \, dx . $$
Thừa số trong ngoặc là $\tilde B_1(x)$ với $k - 1 \le x < k$, và một điểm riêng lẻ $x = k$ không làm thay đổi tích phân. Ta giải ra $f(k)$, nhờ $\frac{f(k) + f(k-1)}{2} = f(k) - \frac{f(k) - f(k-1)}{2}$, và cộng trên $k = a + 1, \dots, b$:
$$ \sum_{k=a+1}^{b} f(k) = \int_a^b f(x) \, dx + \frac{f(b) - f(a)}{2} + \int_a^b \tilde B_1(x) f'(x) \, dx . $$
Vì $(-1)^1 B_1 = \frac12$, đây là công thức với $m = 1$.

*Từ $m$ đến $m + 1$.* Giả sử $f$ có $m + 1$ đạo hàm liên tục, và giả sử công thức đúng với $m$. Hàm $\frac{1}{m+1} \tilde B_{m+1}$ liên tục, vì $m + 1 \ge 2$. Theo @eq:eums-periodic-derivative, đạo hàm của nó là $\tilde B_m$ trừ tại các số nguyên. Vậy ta có thể lấy tích phân từng phần trên mỗi khoảng $[k - 1, k]$, và các số hạng biên tại những số nguyên bên trong $(a, b)$ triệt tiêu lẫn nhau:
$$ \int_a^b \tilde B_m f^{(m)} \, dx = \frac{B_{m+1}}{m + 1} \Big( f^{(m)}(b) - f^{(m)}(a) \Big) - \frac{1}{m + 1} \int_a^b \tilde B_{m+1} f^{(m+1)} \, dx . $$
Ở đây ta đã dùng sự kiện $\tilde B_{m+1}$ có giá trị $B_{m+1}$ tại mỗi số nguyên. Sau khi nhân với $\frac{(-1)^{m+1}}{m!}$, phần thứ nhất là số hạng $j = m + 1$, và phần thứ hai là số hạng dư mới.
:::

Phương pháp thay một tổng bằng vế phải của @eq:eums-euler-maclaurin là **phép lấy tổng Euler-Maclaurin**. Thừa số $(-1)^j$ chỉ có tác dụng với $j = 1$, vì các $B_j$ khác có $j$ lẻ đều bằng 0. Nếu ta cộng $f(a)$ vào cả hai vế và lấy cấp chẵn $2m$ thì công thức có dạng mà ta dùng nhiều nhất:
$$ \sum_{k=a}^{b} f(k) = \int_a^b f(x) \, dx + \frac{f(a) + f(b)}{2} + \sum_{j=1}^{m} T_j - \frac{1}{(2m)!} \int_a^b \tilde B_{2m}(x) f^{(2m)}(x) \, dx , $$ {#eq:eums-even-form}
với các *số hạng hiệu chỉnh*
$$ T_j = \frac{B_{2j}}{(2j)!} \Big( f^{(2j-1)}(b) - f^{(2j-1)}(a) \Big) . $$ {#eq:eums-correction}

::: example ex:eums-exponential (Một trường hợp mà chuỗi các số hạng hiệu chỉnh hội tụ)
Đặt $f(x) = e^{cx}$ với $0 < |c| < 2\pi$, và đặt $a = 0$. Đạo hàm $f^{(j-1)}$ là $c^{j-1} e^{cx}$. Vậy tích phân và tất cả các số hạng hiệu chỉnh trong @eq:eums-euler-maclaurin có tổng là
$$ (e^{cb} - 1) \Big( \frac1c + \sum_{j=1}^{\infty} \frac{(-1)^j B_j}{j!} c^{j-1} \Big) = \frac{e^{cb} - 1}{c} \cdot \frac{-c}{e^{-c} - 1} = \frac{e^c (e^{cb} - 1)}{e^c - 1} , $$
theo @eq:laur-bernoulli tại $t = -c$. Đây là $e^c + e^{2c} + \dots + e^{bc}$, tổng của cấp số nhân. Số hạng dư tiến tới 0 khi $m \to \infty$. Với $c > 2\pi$ thực, các số hạng hiệu chỉnh không tiến tới 0, và tổng của chuỗi không tồn tại.

Ví dụ này cho thấy vì sao các số phải là những số trong chuỗi của $\frac{t}{e^t - 1}$. Một công thức có dạng này mà đúng với các hàm $e^{cx}$ thì không có lựa chọn nào khác.
:::

Thông thường các nút không phải là số nguyên. Cho $[a, b]$ là một khoảng bất kỳ, $n \ge 1$ và $h = \frac{b - a}{n}$. Tổng hình thang của $f$ là
$$ Q_n(f) = h \Big( \frac{f(a)}{2} + f(a + h) + \dots + f(b - h) + \frac{f(b)}{2} \Big) . $$
Ta áp dụng @eq:eums-even-form cho $g(u) = f(a + hu)$ trên $[0, n]$ và nhân với $h$. Vì $g^{(j)} = h^j f^{(j)}$, ta được, với $T_j$ lấy từ @eq:eums-correction cho hai đầu mút $a$ và $b$,
$$ Q_n(f) = \int_a^b f \, dx + \sum_{j=1}^{m} h^{2j} \, T_j - \frac{h^{2m}}{(2m)!} \int_a^b \tilde B_{2m} \Big( \frac{x - a}{h} \Big) f^{(2m)}(x) \, dx . $$ {#eq:eums-step}
Vậy sai số của [[trapezoidal-rule|quy tắc hình thang]] có một khai triển theo các lũy thừa chẵn của bước $h$. Đó là lý do phép ngoại suy của N1 tăng được hai bậc sau mỗi vòng.

## Độ lớn và dấu của sai số

Ta cần sai số sau số hạng hiệu chỉnh $T_m$, với $f$ có $2m + 2$ đạo hàm. Với $m = 0$, không có số hạng hiệu chỉnh nào, và ta chỉ dùng tích phân và một nửa tổng các giá trị tại hai đầu mút. Đặt
$$ E_m = \sum_{k=a}^{b} f(k) - \int_a^b f(x) \, dx - \frac{f(a) + f(b)}{2} - \sum_{j=1}^{m} T_j , \qquad m \ge 0 . $$ {#eq:eums-error}
*Số hạng bị bỏ đầu tiên* là $T_{m+1}$.

::: corollary cor:eums-remainder (Số hạng dư) {lean="none: Mathlib không có công thức Euler-Maclaurin với số hạng dư cấp m"}
Cho $a < b$ là các số nguyên, cho $m \ge 0$, và giả sử $f \colon [a, b] \to \mathbb{C}$ có $2m + 2$ đạo hàm liên tục. Khi đó
$$ E_m = \frac{1}{(2m + 2)!} \int_a^b \big( B_{2m+2} - \tilde B_{2m+2}(x) \big) f^{(2m+2)}(x) \, dx , $$ {#eq:eums-remainder}
và
$$ |E_m| \le \frac{2 |B_{2m+2}|}{(2m + 2)!} \int_a^b |f^{(2m+2)}(x)| \, dx \le \frac{8}{(2\pi)^{2m+2}} \int_a^b |f^{(2m+2)}(x)| \, dx . $$ {#eq:eums-remainder-bound}
:::

::: proof
Dùng @eq:eums-even-form với $m + 1$ thay cho $m$. Công thức đó nói rằng $E_m$ bằng $T_{m+1}$ trừ đi tích phân của $\tilde B_{2m+2} f^{(2m+2)} / (2m + 2)!$. Hiệu của $f^{(2m+1)}$ tại $b$ và tại $a$ là tích phân của $f^{(2m+2)}$, nên $T_{m+1} = \frac{B_{2m+2}}{(2m + 2)!} \int_a^b f^{(2m+2)} \, dx$. Từ đó có @eq:eums-remainder. Cận suy ra từ @eq:eums-bernoulli-size, trong đó $\zeta(2m + 2) < 2$.
:::

Với $m = 1$ và bước $h$, số hạng dư là $\frac{h^4}{24} \int_a^b (B_4 - \tilde B_4) f^{(4)} \, dx$. Theo @exr:eums-b4, $B_4 - B_4(x) = -x^2 (1 - x)^2$, và biểu thức này có giá trị tuyệt đối không vượt quá $\frac1{16}$ trên $[0, 1]$. Vậy sai số không vượt quá $\frac{(b - a) h^4}{384} \max |f^{(4)}|$. Cận này tốt hơn một chút so với cận có hệ số $\frac{1}{288}$ trong @prop:num-trapezoid-expansion. Nhưng N1 không cần giả thiết $f^{(4)}$ liên tục.

Hàm $B_{2m+2} - \tilde B_{2m+2}$ không đổi dấu, theo @lem:eums-sign. Nếu $f^{(2m+2)}$ cũng không đổi dấu thì trong @eq:eums-remainder không có sự triệt tiêu, và ta được một khẳng định về dấu của sai số.

::: theorem thm:eums-sign-of-error (Dấu của sai số) {lean="none: Mathlib không có công thức Euler-Maclaurin với số hạng dư cấp m"}
Cho $a < b$ là các số nguyên, cho $m \ge 0$, và cho $f \colon [a, b] \to \mathbb{R}$.

1. Giả sử $f$ có $2m + 2$ đạo hàm liên tục, với $f^{(2m+2)} \ge 0$ trên $[a, b]$ hoặc $f^{(2m+2)} \le 0$ trên $[a, b]$. Khi đó $E_m T_{m+1} \ge 0$ và $|E_m| \le 2 |T_{m+1}|$. Vậy sai số bằng 0 hoặc cùng dấu với số hạng bị bỏ đầu tiên.
2. Giả sử $f$ có $2m + 4$ đạo hàm liên tục. Giả sử $f^{(2m+2)}$ và $f^{(2m+4)}$ cùng $\ge 0$ trên $[a, b]$, hoặc cùng $\le 0$ trên $[a, b]$. Khi đó $E_m = \theta \, T_{m+1}$ với một số $0 \le \theta \le 1$. Vậy sai số nằm giữa 0 và số hạng bị bỏ đầu tiên, có thể bằng một trong hai số đó.
:::

::: proof
*Phần 1.* Giả sử $f^{(2m+2)} \ge 0$. Trường hợp kia suy ra bằng cách xét $-f$. @lem:eums-sign với $m + 1$ nói rằng $(-1)^m (B_{2m+2} - \tilde B_{2m+2}) \ge 0$ và $(-1)^m B_{2m+2} > 0$. Vậy cả $(-1)^m E_m$ và
$$ (-1)^m T_{m+1} = \frac{(-1)^m B_{2m+2}}{(2m + 2)!} \int_a^b f^{(2m+2)}(x) \, dx $$
đều $\ge 0$. Theo @eq:eums-bernoulli-size, $|B_{2m+2} - \tilde B_{2m+2}| \le 2 |B_{2m+2}|$. Từ đó $|E_m| \le 2 |T_{m+1}|$.

*Phần 2.* Ta dùng phần 1 cho $m$ và cho $m + 1$. Theo bước thứ nhất, $(-1)^m T_{m+1}$ và $(-1)^{m+1} T_{m+2}$ cùng dấu, hoặc một trong hai số đó bằng 0. Vậy $T_{m+1} T_{m+2} \le 0$. Định nghĩa @eq:eums-error cho $E_m = T_{m+1} + E_{m+1}$. Số $E_{m+1}$ bằng 0 hoặc cùng dấu với $T_{m+2}$, và nó bằng 0 nếu $T_{m+2} = 0$. Do đó $E_{m+1} T_{m+1} \le 0$, và
$$ 0 \le E_m T_{m+1} = T_{m+1}^2 + E_{m+1} T_{m+1} \le T_{m+1}^2 . $$
Nếu $T_{m+1} \ne 0$, ta chia cho $T_{m+1}^2$ và được $\theta = E_m / T_{m+1} \in [0, 1]$. Nếu $T_{m+1} = 0$ thì $E_m = 0$ theo phần 1, và có thể lấy $\theta$ tùy ý.
:::

Phần thứ hai áp dụng được cho nhiều hàm. Với $f(x) = x^{-s}$, trong đó $s > 0$, và với $f(x) = e^{-x}$, mọi đạo hàm cấp chẵn đều dương trên $(0, \infty)$. Với $f(x) = \ln x$, chúng đều âm. Đối với các hàm như vậy, các tổng riêng của các số hạng hiệu chỉnh luân phiên cho cận dưới và cận trên. Điều này giải thích các dấu trong bảng của @ex:eums-basel.

::: pitfall pit:eums-sign (Số hạng bị bỏ không phải lúc nào cũng là một cận)
Nếu không có điều kiện về dấu thì số hạng bị bỏ đầu tiên không cho biết gì. Lấy $f(x) = \cos 2\pi x$ và $a = 0$. Mọi đạo hàm cấp lẻ đều bằng 0 tại các số nguyên, nên mọi số hạng hiệu chỉnh đều bằng 0. Tích phân cũng bằng 0. Nhưng tổng $f(0) + \dots + f(b)$ là $b + 1$, một nửa tổng các giá trị tại hai đầu mút là 1, và sai số là $b$ với mọi $m$. Các đạo hàm cấp chẵn của hàm này đổi dấu.
:::

::: check chk:eums-formula
1. Viết @eq:eums-euler-maclaurin cho $f(x) = x$ và $m = 2$. Kiểm tra công thức với $a = 0$ và $b = 3$.
2. Cho $f(x) = 1/x$, $a = 1$ và $b = 2$. Tính $E_0$ và $T_1$, rồi tìm $\theta$.
3. Với $f(x) = x^4$, cần bao nhiêu số hạng hiệu chỉnh thì sai số bằng 0 với mọi $a < b$?
:::
