---
title: Phần dư
source: content/N1-calculus/09-taylor/02-tay-remainder.md
source_hash: "2106c596"
translator: agent
reviewed_by: ""
---

Với $n = 0$, đa thức $T_0$ là hằng số $f(a)$, và định lý giá trị trung bình cho $R_0(x) = f(x) - f(a) = f'(\xi)(x - a)$ với một $\xi$ nào đó giữa $a$ và $x$. Định lý Taylor mở rộng điều này cho mọi $n$: phần dư trông giống số hạng tiếp theo của đa thức, với đạo hàm lấy tại một điểm chưa biết $\xi$.

::: theorem thm:taylor-lagrange (Định lý Taylor với phần dư dạng Lagrange)
Cho $f$ khả vi $n + 1$ lần trên một khoảng mở $I$, và cho $a, x \in I$ với $x \ne a$. Khi đó tồn tại $\xi$ nằm thực sự giữa $a$ và $x$ sao cho
$$ f(x) = T_n(x) + \frac{f^{(n+1)}(\xi)}{(n+1)!} (x - a)^{n+1} . $$ {#eq:tay-lagrange}
:::

::: lean thm:taylor-lagrange
:::

::: theorem thm:taylor-cauchy (Định lý Taylor với phần dư dạng Cauchy)
Với các giả thiết của @thm:taylor-lagrange, tồn tại $\xi$ nằm thực sự giữa $a$ và $x$ sao cho
$$ R_n(x) = \frac{f^{(n+1)}(\xi)}{n!} (x - \xi)^n (x - a) . $$ {#eq:tay-cauchy}
:::

::: proof
Cố định $x$, và gọi $J$ là khoảng đóng có hai đầu mút $a$ và $x$. Với $t \in J$, đặt
$$ F(t) = f(x) - \sum_{k=0}^{n} \frac{f^{(k)}(t)}{k!} (x - t)^k . $$
Đây là phần dư tại $x$ của đa thức Taylor tại điểm di động $t$. Vậy $F(a) = R_n(x)$, và $F(x) = f(x) - f(x) = 0$. Mỗi $f^{(k)}$ với $k \le n$ khả vi trên $I$. Theo quy tắc tích và quy tắc dây chuyền, số hạng với $k \ge 1$ có đạo hàm
$$ \frac{f^{(k+1)}(t)}{k!} (x - t)^k - \frac{f^{(k)}(t)}{(k-1)!} (x - t)^{k-1} , $$
và số hạng với $k = 0$ có đạo hàm $f'(t)$. Trong tổng theo $k$, phần thứ hai của mỗi số hạng triệt tiêu phần thứ nhất của số hạng đứng trước nó. Chỉ còn lại phần thứ nhất của số hạng cuối cùng, và
$$ F'(t) = -\frac{f^{(n+1)}(t)}{n!} (x - t)^n . $$ {#eq:tay-f-prime}
Bây giờ cho $G$ liên tục trên $J$ và khả vi tại các điểm trong, với $G' \ne 0$ tại đó. Theo @thm:cauchy-mean-value trên $J$, tồn tại một điểm trong $\xi$ của $J$ sao cho $\big(F(x) - F(a)\big) G'(\xi) = \big(G(x) - G(a)\big) F'(\xi)$, tức là
$$ R_n(x)\, G'(\xi) = \big(G(x) - G(a)\big) \frac{f^{(n+1)}(\xi)}{n!} (x - \xi)^n . $$
Với @thm:taylor-lagrange, lấy $G(t) = (x - t)^{n+1}$. Khi đó $G'(\xi) = -(n + 1)(x - \xi)^n \ne 0$ và $G(x) - G(a) = -(x - a)^{n+1}$. Chia cho $G'(\xi)$ ta được @eq:tay-lagrange. Với @thm:taylor-cauchy, lấy $G(t) = t$. Khi đó $G' = 1$ và $G(x) - G(a) = x - a$, và ta được @eq:tay-cauchy.
:::

::: lean thm:taylor-cauchy
:::

Hai dạng này là hai cách viết cùng một số $R_n(x)$, với các điểm $\xi$ khác nhau. Dạng Lagrange được dùng nhiều nhất. Dạng Cauchy cho cận tốt hơn trong một số trường hợp, như trong @exr:tay-log-series. Với $n = 0$, cả hai đều là định lý giá trị trung bình.

Định lý không cho biết $\xi$ ở đâu, nên trong thực hành ta dùng một cận của $f^{(n+1)}$ giữa $a$ và $x$.

::: corollary cor:tay-bound (Cận sai số)
Với các giả thiết của @thm:taylor-lagrange, giả sử $|f^{(n+1)}(t)| \le M$ với mọi $t$ giữa $a$ và $x$. Khi đó
$$ |f(x) - T_n(x)| \le \frac{M}{(n+1)!} |x - a|^{n+1} . $$ {#eq:tay-bound}
:::

::: lean cor:tay-bound
:::

Cận này có hai thừa số làm cho nó nhỏ: lũy thừa $|x - a|^{n+1}$ khi $x$ gần $a$, và giai thừa $(n+1)!$ khi $n$ lớn. Cận $M$ có thể tăng theo $n$, và khi đó giai thừa phải thắng.

::: example ex:tay-exp-remainder (Phần dư của hàm mũ)
Với $\exp$ tại 0, @thm:taylor-lagrange cho
$$ \exp(x) = 1 + x + \frac{x^2}{2!} + \dots + \frac{x^n}{n!} + \frac{\exp(\xi)}{(n+1)!} x^{n+1} $$
với $\xi$ giữa 0 và $x$. Vì $\exp > 0$, phần dư dương khi $x > 0$. Vậy $\exp(x) > 1 + x + \dots + x^n/n!$ với mọi $x > 0$ và mọi $n$, và nói riêng $\exp(x) > x^n/n!$. @sec:tay-flat dùng điều này. Với mỗi $x$ cố định, ta có $|\exp(\xi)| \le \exp(|x|)$ theo tính đơn điệu của $\exp$, và $|x|^{n+1}/(n+1)! \to 0$ như trong @ex:ser-ratio. Vậy phần dư dần tới 0 khi $n \to \infty$, và
$$ \exp(x) = \sum_{k=0}^{\infty} \frac{x^k}{k!} \quad \text{với mọi số thực } x . $$
Với $x = 1$, điều này cho $e = \sum_{k \ge 0} 1/k!$, chuỗi của Chương 4. Chương 16 chứng minh các sự kiện về $\exp$ mà lập luận này dùng.
:::

Tương tự, mọi đạo hàm của $\sin$ và $\cos$ đều bị chặn bởi 1, nên các phần dư của chúng tại 0 không quá $|x|^{n+1}/(n+1)!$. Vậy các đa thức Taylor của @ex:tay-exp-sin hội tụ về $\sin x$ và $\cos x$ với mọi $x$.

::: check chk:tay-remainder
1. Viết @eq:tay-lagrange cho $f(x) = 1/(1 - x)$ tại $a = 0$ với $n = 1$, và so sánh với phần dư chính xác của @ex:tay-polynomials.
2. Chặn sai số của $T_3$ của $\sin$ tại 0 trên $[-1, 1]$. Dùng điều $T_3 = T_4$.
3. @thm:taylor-lagrange nói gì với một đa thức $f$ bậc $n$?
:::
