---
title: "Con số -1/12"
source: content/N23-special-functions-asymptotics-approximation/03-summability/09-smby-cutoff.md
source_hash: "a5ae371a"
translator: agent
reviewed_by: ""
---

## Một kết thúc trơn cho một tổng phân kỳ

Cho đến giờ, chưa có phương pháp nào của chương này lấy được tổng của $1 + 2 + 3 + \cdots$. Vậy mà ở nhiều nơi người ta vẫn gắn con số $-\frac{1}{12}$ cho chuỗi này. Trong mục này, ta nói chính xác điều gì là đúng.

Tổng riêng $\sum_{n \le N} n = \frac{N^2}{2} + \frac N2$ kết thúc đột ngột tại $n = N$. Ta thay chỗ cắt đột ngột này bằng một kết thúc trơn. Cho $\eta \colon [0, \infty) \to \mathbb{C}$ là một hàm có đạo hàm liên tục (một phía tại 0), với $\eta(0) = 1$ và có *giá compact*: có một số $L$ với $\eta(x) = 0$ khi $x \ge L$. Với $N > 0$, tổng hữu hạn
$$ \sum_{n=1}^{\infty} a_n \, \eta \Big( \frac nN \Big) $$ {#eq:smby-smooth-sum}
là một **tổng với hàm cắt trơn** của chuỗi. Đây là trung bình của @sec:smby-kernel với $\varepsilon = \frac1N$. Đối với một chuỗi hội tụ, tổng này tiến tới tổng của chuỗi: ta áp dụng @thm:smby-cutoff-regular cho các hàm thực $\operatorname{Re} \eta$ và $\operatorname{Re} \eta + \operatorname{Im} \eta$. Cả hai có giá trị 1 tại 0, và có biến phân bị chặn, vì $\eta'$ bị chặn và $\eta$ có giá compact. Đối với một chuỗi phân kỳ, tổng này không nhất thiết có giới hạn, nhưng ta có thể hỏi nó tăng như thế nào.

::: theorem thm:smby-smooth-cutoff (Tổng của mọi số n với hàm cắt trơn) {lean="none: Mathlib không có công thức Euler-Maclaurin với số hạng dư cấp m"}
Cho $\eta \colon [0, \infty) \to \mathbb{C}$ có giá compact, có bốn đạo hàm liên tục (một phía tại 0) và $\eta(0) = 1$. Khi đó
$$ \sum_{n=1}^{\infty} n \, \eta \Big( \frac nN \Big) = N^2 \int_0^\infty x \, \eta(x) \, dx - \frac{1}{12} + O \Big( \frac{1}{N^2} \Big) , \qquad N \to \infty . $$ {#eq:smby-smooth-cutoff}
Số $N$ không nhất thiết là số nguyên. Hằng số trong $O$ phụ thuộc vào $\eta$. Với sai số $\rho_N$ ta có
$$ \Big| \rho_N - \frac{\eta''(0)}{240 \, N^2} \Big| \le \frac{1}{720 \, N^2} \int_0^\infty \big| 4 \eta'''(x) + x \, \eta^{(4)}(x) \big| \, dx . $$
:::

::: proof
Cho $\eta(x) = 0$ với $x \ge L$, và cho $b \ge NL$ là một số nguyên. Ta dùng công thức Euler-Maclaurin dưới dạng @eq:eums-even-form với $a = 0$, $m = 2$ và $f(x) = x \, \eta(\frac xN)$. Với $u = \frac xN$, các đạo hàm là
$$ f'(x) = \eta(u) + u \, \eta'(u) , \qquad f'''(x) = \frac{3 \eta''(u) + u \, \eta'''(u)}{N^2} , \qquad f^{(4)}(x) = \frac{4 \eta'''(u) + u \, \eta^{(4)}(u)}{N^3} . $$
Tại $x = b$, hàm này và các đạo hàm của nó đến cấp 4 đều bằng 0. Tại $x = 0$, ta có $f(0) = 0$, $f'(0) = 1$ và $f'''(0) = 3 \eta''(0) / N^2$. Tích phân là $\int_0^b f(x) \, dx = N^2 \int_0^\infty u \, \eta(u) \, du$. Hai số hạng hiệu chỉnh là
$$ T_1 = \frac{B_2}{2!} (0 - 1) = -\frac{1}{12} , \quad T_2 = \frac{B_4}{4!} \Big( 0 - \frac{3 \eta''(0)}{N^2} \Big) = \frac{\eta''(0)}{240 \, N^2} . $$
Ở đây $B_2 = \frac16$ và $B_4 = -\frac1{30}$.

Số hạng dư là $-\frac{1}{4!} \int_0^b \tilde B_4 f^{(4)} \, dx$. Theo @eq:eums-bernoulli-size, $|\tilde B_4| \le |B_4| = \frac{1}{30}$, nên số hạng dư có giá trị tuyệt đối không vượt quá
$$ \frac{1}{720} \int_0^b |f^{(4)}(x)| \, dx = \frac{1}{720 \, N^2} \int_0^\infty |4 \eta'''(u) + u \, \eta^{(4)}(u)| \, du . $$
Tích phân cuối cùng hữu hạn, vì $\eta$ có giá compact.
:::

Ba phần của @eq:smby-smooth-cutoff có những vai trò khác nhau. Phần đầu lớn, và thừa số $C_\eta = \int_0^\infty x \eta(x) \, dx$ của nó phụ thuộc vào hàm cắt. Phần cuối tiến tới 0. Hằng số $-\frac{1}{12}$ là như nhau với mọi $\eta$. Đó là $\zeta(-1)$ theo @prop:gz-zeta-bernoulli, và nó đến từ $B_2$. Tương tự, $\sum n^3 \eta(\frac nN)$ có hằng số $\zeta(-3) = \frac{1}{120}$, xem @exr:smby-zeta-3.

::: example ex:smby-cutoffs (Ba hàm cắt)
Đặt $\eta_1(x) = (1 - x)^5$, $\eta_2(x) = (1 - x^2)^5$ và $\eta_3(x) = \exp \big( 1 - \frac{1}{1 - x^2} \big)$ với $0 \le x < 1$, và cho cả ba hàm bằng 0 với $x \ge 1$. Chúng có bốn đạo hàm liên tục trên $[0, \infty)$. Các thừa số là $C_1 = \frac{1}{42}$, $C_2 = \frac{1}{12}$ và $C_3 = 0.2018263$. Bảng sau ghi các tổng trừ đi $C_\eta N^2$.

| $N$ | $\eta_1$ | $\eta_2$ | $\eta_3$ |
| --- | --- | --- | --- |
| 10 | $-0.0825024$ | $-0.0837660$ | $-0.0922356$ |
| 20 | $-0.0831251$ | $-0.0834385$ | $-0.0824962$ |
| 100 | $-0.0833250$ | $-0.0833375$ | $-0.0833342$ |

Mọi cột đều tiến tới $-\frac1{12} = -0.0833333$. Bản thân các tổng thì cách xa nhau: với $N = 100$, chúng là $238.01$, $833.25$ và $2018.18$. @fig:smby-parabola cho thấy cả hai sự kiện này.
:::

::: figure fig:smby-parabola {fig=n23-smby-parabola width=1}
(a) Các tổng với hàm cắt trơn của $1 + 2 + 3 + \cdots$ theo $N$ đối với các hàm $\eta_3$, $\eta_2$ và $\eta_1$ của @ex:smby-cutoffs, theo thứ tự từ trên xuống dưới. Các parabol nét đứt $C_\eta N^2 - \frac{1}{12}$ khác nhau, nhưng chúng cắt trục đứng tại cùng một điểm $-\frac{1}{12}$ (chấm). (b) Các tổng trừ đi $C_\eta N^2$ với $2 \le N \le 12$. Cả ba đường cong tiến gần đến mức $-\frac{1}{12}$ (nét đứt), trong đó đường cong của $\eta_3$ có các gợn sóng với độ cao giảm dần.
:::

Hàm mũ $e^{-x}$ không có giá compact, nhưng ở đây ta có thể tính trực tiếp. Vì $\sum_{n \ge 1} n x^n = \frac{x}{(1 - x)^2}$,
$$ \sum_{n=1}^{\infty} n e^{-n/N} = \frac{1}{4 \sinh^2 \frac{1}{2N}} = N^2 - \frac{1}{12} + \frac{1}{240 \, N^2} - \cdots . $$ {#eq:smby-exponential-cutoff}
Với $N = 10$ và $N = 100$, tổng trừ đi $N^2$ là $-0.0832917$ và $-0.0833329$. Vậy $\sum n x^n$ tiến tới vô cùng khi $x \to 1-$, phù hợp với @pit:smby-abel-positive, và $-\frac{1}{12}$ là số hạng hằng trong khai triển của tổng này theo các lũy thừa của $N$.

::: pitfall pit:smby-shift (Hằng số này thuộc về hàm n, chứ không thuộc về danh sách 1, 2, 3, ...)
Cho $\eta$ như trong @thm:smby-smooth-cutoff. Ta bắt đầu đánh số từ 0 và viết cũng những số ấy thành $\sum_{n \ge 0} (n + 1)$. Bây giờ giá trị của hàm cắt tại số $n + 1$ là $\eta(\frac nN)$. Theo công thức Euler-Maclaurin
$$ \sum_{n=0}^{\infty} (n + 1) \, \eta \Big( \frac nN \Big) = N^2 \int_0^\infty x \, \eta(x) \, dx + N \int_0^\infty \eta(x) \, dx + \frac{5}{12} + O \Big( \frac1N \Big) , $$
vì $\sum_{n \ge 0} \eta(\frac nN) = N \int_0^\infty \eta \, dx + \frac12 + O(\frac1N)$, và $\frac12 - \frac1{12} = \frac{5}{12}$. Với $\eta = e^{-x}$ và $N = 100$, tổng là $10100.4175$. Vậy số hạng hằng thay đổi khi ta dời chuỗi đi một vị trí. Tổng của một chuỗi hội tụ không thay đổi như vậy.
:::

## Vì sao đây không phải là một tổng

Liệu một phương pháp khéo léo hơn có thể gán cho chuỗi $1 + 2 + 3 + \cdots$ tổng $-\frac{1}{12}$ không? Ta trở lại với các yêu cầu của @sec:smby-opening, và bây giờ ta xét cả miền xác định của phương pháp.

Một phương pháp khả tổng $M$ là *tuyến tính* nếu các chuỗi mà nó lấy được tổng lập thành một không gian vectơ và tổng của nó là một hàm tuyến tính trên không gian này. Phương pháp là *ổn định* nếu, với mỗi chuỗi, $M$ gán cho $a_0 + a_1 + a_2 + \cdots$ tổng $s$ khi và chỉ khi nó gán cho $a_1 + a_2 + a_3 + \cdots$ tổng $s - a_0$. Theo định nghĩa, một phương pháp gán cho một chuỗi nhiều nhất một tổng.

::: proposition prop:smby-no-sum (Không có tổng cho 1 + 2 + 3 + ...) {lean="none: Mathlib không có phương pháp khả tổng nào cho chuỗi phân kỳ"}
Cho $M$ là một phương pháp khả tổng tuyến tính và ổn định. Khi đó $M$ không gán tổng nào cho $1 + 1 + 1 + \cdots$ và không gán tổng nào cho $1 + 2 + 3 + \cdots$.
:::

::: proof
Giả sử $1 + 1 + 1 + \cdots$ có tổng $t$. Bỏ số hạng đầu tiên, ta vẫn được chính chuỗi đó, và theo tính ổn định, tổng của nó là $t - 1$. Vậy $t = t - 1$, và điều này sai.

Giả sử $1 + 2 + 3 + \cdots$ có tổng $s$. Theo tính ổn định, $2 + 3 + 4 + \cdots$ có tổng $s - 1$. Hiệu của hai chuỗi này, lấy theo từng số hạng, là $1 + 1 + 1 + \cdots$, và theo tính tuyến tính, chuỗi hiệu có tổng $-1$. Nhưng ta đã thấy rằng chuỗi này không có tổng.
:::

Mệnh đề không cần giả thiết $M$ là chính quy. Mệnh đề áp dụng cho phương pháp Abel, các phương pháp Cesàro và Euler, và mọi phương pháp khác có hai tính chất này. Các phương pháp $(C, k)$ ổn định vì $A_{n+1}^k / A_n^k \to 1$. Vậy đẳng thức “$1 + 2 + 3 + \cdots = -\frac{1}{12}$” là sai đối với mọi khái niệm tổng như vậy. Điều đúng là hai phát biểu khác: $\zeta(-1) = -\frac{1}{12}$, trong đó $\zeta$ là một hàm chỉnh hình mà tại $s = -1$ không được cho bởi $\sum n^{-s}$, và @eq:smby-smooth-cutoff.

Có một phép tính nổi tiếng: đặt $S = 1 + 2 + 3 + \cdots$, trừ đi $4S = 0 + 4 + 0 + 8 + \cdots$, và được $1 - 2 + 3 - 4 + \cdots = -3S$, nên $S = -\frac13 \cdot \frac14 = -\frac{1}{12}$. Bước chèn các số không là không được phép, như trong @pit:smby-zeros. Đối với hàm zeta, bước này đúng, vì $2 \cdot 2^{-s} \zeta(s) = 2 \sum (2n)^{-s}$ đúng với $\operatorname{Re} s > 1$ và được thác triển lên toàn mặt phẳng. Tại $s = -1$, đẳng thức nói rằng $(1 - 4) \, \zeta(-1) = \frac14$.

::: check chk:smby-cutoff
1. Tổng $\sum_{n \ge 1} \eta(\frac nN)$ có hằng số nào, với $\eta$ như trong @thm:smby-smooth-cutoff? So sánh hằng số đó với $\zeta(0)$.
2. Phương pháp Abel có ổn định không? Hãy chứng minh.
3. Chứng minh của @prop:smby-no-sum hỏng ở chỗ nào đối với $1 - 2 + 3 - 4 + \cdots$?
:::
