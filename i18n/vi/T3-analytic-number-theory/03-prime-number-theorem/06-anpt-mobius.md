---
title: "Hàm Möbius"
source: content/T3-analytic-number-theory/03-prime-number-theorem/06-anpt-mobius.md
source_hash: "03ef048e"
translator: agent
reviewed_by: ""
---

Các giá trị $\mu(n)$ là $1$, $-1$ và 0. Tới $10^6$ có 607 926 số với $\mu(n) \ne 0$. Hai dấu gần như khử nhau: tổng là 212.

::: definition def:anpt-mertens-function (Hàm Mertens)
**Hàm Mertens** là $M(x) = \sum_{n \le x} \mu(n)$ với $x \ge 1$ thực.
:::

| $x$ | $M(x)$ | giá trị lớn nhất của $\lvert M(y) \rvert$ với $y \le x$ | $\sum_{n \le x} \frac{\mu(n)}{n}$ | $\sum_{n \le x} \frac{\Lambda(n) - 1}{n}$ |
| --- | --- | --- | --- | --- |
| $10$ | $-1$ | 2 | $0.090476$ | $-1.234318$ |
| $10^2$ | $1$ | 4 | $0.031132$ | $-1.201753$ |
| $10^3$ | $2$ | 12 | $0.004412$ | $-1.156719$ |
| $10^4$ | $-23$ | 43 | $-0.002083$ | $-1.152967$ |
| $10^5$ | $-48$ | 132 | $-0.000487$ | $-1.153884$ |
| $10^6$ | $212$ | 368 | $0.000201$ | $-1.154834$ |

Cột thứ tư có vẻ tiến tới 0, còn cột cuối tiến tới một số ở gần $-1.1544$. Hãy so sánh số này với $2\gamma = 1.154431\ldots$

::: theorem thm:anpt-mobius (Ba tổng với $\mu$ và $\Lambda$)
(a) $M(x) = o(x)$ khi $x \to \infty$.

(b) Chuỗi $\sum_{n = 1}^\infty \frac{\mu(n)}{n}$ hội tụ, và tổng của nó là 0.

(c) Chuỗi $\sum_{n = 1}^\infty \frac{\Lambda(n) - 1}{n}$ hội tụ, và tổng của nó là $-2\gamma$.
:::

::: proof
(a) Các số $a_n = 1 + \mu(n)$ là 0, 1 hoặc 2, nên $a_n \ge 0$ và $A(x) = \lfloor x \rfloor + M(x) = O(x)$. Chuỗi Dirichlet của chúng là $F(s) = \zeta(s) + \frac{1}{\zeta(s)}$ theo @prop:ands-first-series. Trong chứng minh của @lem:anpt-log-derivative ta đã thấy $g(s) = (s - 1)\, \zeta(s)$ không có không điểm trên một tập mở $U$ chứa mọi $s$ với $\sigma \ge 1$. Vậy $\frac{1}{\zeta(s)} = \frac{s - 1}{g(s)}$ chỉnh hình trên $U$, và $F(s) - \frac{1}{s - 1}$ cũng vậy. Theo @thm:anpt-tauberian, $\lfloor x \rfloor + M(x) \sim x$. Vậy $\frac{M(x)}{x} \to 0$.

(b) Trước hết ta chứng tỏ chuỗi hội tụ. Phép lấy tổng từng phần với các số hạng $\mu(n)$ và hàm $\frac1t$ cho ta $\sum_{n \le x} \frac{\mu(n)}{n} = \frac{M(x)}{x} + \int_1^x \frac{M(t)}{t^2}\, dt$. Số hạng thứ nhất tiến tới 0 theo (a). Tích phân hội tụ theo phần (a) của @thm:anpt-tauberian với $a_n = \mu(n)$ và $c = 0$: phần này không cần điều kiện về dấu, và $\frac{1}{\zeta(s)}$ chỉnh hình trên $U$.

Bây giờ ta tìm giá trị. Ta biết chuỗi $\sum \mu(n) n^{-s}$ hội tụ tại $s = 1$. Theo @thm:ands-convergence, chuỗi hội tụ đều với $s$ thực trong $[1, 2]$, nên tổng của nó liên tục ở đó. Với $s > 1$ tổng là $\frac{1}{\zeta(s)}$. Vậy $\sum \frac{\mu(n)}{n} = \lim_{s \to 1} \frac{1}{\zeta(s)} = 0$.

(c) Đặt $a_n = \Lambda(n) - 1$. Khi đó $A(x) = \psi(x) - \lfloor x \rfloor = O(x)$, và chuỗi Dirichlet là $-\frac{\zeta'(s)}{\zeta(s)} - \zeta(s)$. Theo @lem:anpt-log-derivative, hàm này chỉnh hình trên một tập mở chứa mọi $s$ với $\sigma \ge 1$, và giá trị của nó tại 1 là $-2\gamma$. Vậy phần (a) của @thm:anpt-tauberian áp dụng được với $c = 0$, và $\int_1^\infty \frac{A(t)}{t^2}\, dt$ hội tụ. Ngoài ra $\frac{A(x)}{x} \to 0$ theo định lý số nguyên tố. Như trong (b), phép lấy tổng từng phần cho thấy chuỗi hội tụ, và @thm:ands-convergence cho thấy tổng của nó là giới hạn $-2\gamma$ của hàm khi $s \to 1$.
:::

::: pitfall pit:anpt-abel
Trong (b) và (c), thứ tự là quan trọng. Từ giới hạn $\frac{1}{\zeta(s)} \to 0$ khi $s \to 1$ ta chưa suy ra được $\sum \frac{\mu(n)}{n}$ hội tụ. Với $a_n = (-1)^{n + 1}$, hàm $\sum a_n n^{-s}$ tiến tới $\frac12$ khi $s \to 0$, nhưng chuỗi $1 - 1 + 1 - \cdots$ phân kỳ. Giá trị của hàm chỉ cho tổng sau khi bạn đã biết chuỗi hội tụ.
:::

## Đường quay lại

Từ mỗi phần của định lý ta lấy lại được định lý số nguyên tố, nên tất cả các phát biểu này đều mạnh như nhau.

Giả sử (c), và đặt $L(x) = \sum_{n \le x} \frac{\Lambda(n) - 1}{n}$ với giới hạn $\ell$. Phép lấy tổng từng phần với hàm $t$ cho ta $\psi(x) - \lfloor x \rfloor = x L(x) - \int_1^x L(t)\, dt$. Cả hai số hạng ở vế phải đều là $\ell x + o(x)$. Vậy $\psi(x) \sim x$. Giá trị của $\ell$ không có vai trò gì. Cũng như vậy, $M(x) = x\, m(x) - \int_1^x m(t)\, dt$ với $m(x) = \sum_{n \le x} \frac{\mu(n)}{n}$, nên từ (b) ta được (a).

Bước từ (a) đến $\psi(x) \sim x$ dài hơn, vì $\mu$ và $\Lambda$ là hai hàm khác nhau. Cầu nối là đồng nhất thức
$$ \Lambda(n) - 1 = \sum_{ab = n} \mu(a)\, f(b) - 2\gamma\, \varepsilon(n) , \qquad f = \log - \tau + 2\gamma , $$ {#eq:anpt-mobius-bridge}
trong đó $\varepsilon(1) = 1$ và $\varepsilon(n) = 0$ với $n > 1$. Đồng nhất thức này đúng vì $\mu * \log = \Lambda$, $\mu * \tau = \mathbf{1}$ và $\mu * \mathbf{1} = \varepsilon$. Theo @eq:ands-log-factorial và @thm:ands-divisor, tổng của $f(b)$ tới $x$ chỉ là $O(\sqrt x)$. Vậy phương pháp hyperbol (@lem:ands-hyperbola) có thể dùng cả các tổng nhỏ của $\mu$ lẫn các tổng nhỏ của $f$. Bạn làm điều này trong @exr:anpt-mobius-to-psi.

## M(x) nhỏ đến đâu?

Bảng có sáu giá trị của $M(x)$, còn @fig:anpt-mobius có mọi giá trị tới $10^6$.

::: figure fig:anpt-mobius {fig=t3-anpt-mobius width=0.95}
Hàm Mertens $M(x)$ với $x \le 10^6$, và các đường cong $\sqrt x$ và $-\sqrt x$ (nét đứt). Trong phạm vi này, $\lvert M(x) \rvert < \sqrt x$ với mọi $x > 1$.
:::

Hình vẽ cho thấy nhiều hơn hẳn $M(x) = o(x)$. Ta có thể kết luận gì? Một cận $M(x) = O_\varepsilon(x^{1/2 + \varepsilon})$ với mọi $\varepsilon > 0$ sẽ chứng tỏ rằng tích phân $\frac{1}{\zeta(s)} = s \int_1^\infty M(x)\, x^{-s - 1}\, dx$ hội tụ với $\sigma > \frac12$. Khi đó $\zeta(s)$ sẽ không có không điểm nào ở đó. Đây là giả thuyết Riemann, và tính đến tháng 12 năm 2026 nó chưa có chứng minh nào đã được bình duyệt. Một bản thảo của OpenAI, đề ngày 11 tháng 12 năm 2026, tuyên bố một chứng minh [@openai2026da]. Vào lúc viết sách, bản này chưa được bình duyệt, và chương này không dùng đến nó. Chương 12 trở lại với $M(x)$, và cho thấy một bảng tới $10^6$ là bằng chứng yếu.

::: check chk:anpt-mobius
1. Tính $M(10)$ và $\sum_{n \le 10} \frac{\mu(n)}{n}$ bằng tay.
2. Giá trị trung bình của $\mu(n)$ là 0. Điều này nói gì về các số không có ước chính phương có số thừa số nguyên tố chẵn, và về các số như vậy có số thừa số nguyên tố lẻ?
3. Trong (c), bạn được hằng số nào nếu thay $\Lambda(n) - 1$ bằng $\Lambda(n) - 1 - \mu(n)$?
:::
