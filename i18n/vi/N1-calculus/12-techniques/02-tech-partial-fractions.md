---
title: Phân thức đơn giản
source: content/N1-calculus/12-techniques/02-tech-partial-fractions.md
source_hash: "acf9359f"
translator: agent
reviewed_by: ""
---

Một hàm hữu tỉ là một thương $P/Q$ của hai đa thức. Ở phổ thông, bạn cộng các phân thức: $\frac{4/3}{x - 1} + \frac{5/3}{x + 2} = \frac{3x + 1}{(x - 1)(x + 2)}$. Phân tích thành phân thức đơn giản đi theo chiều ngược lại. Nó tách một hàm hữu tỉ thành các phần đơn giản, và mỗi phần đơn giản có một nguyên hàm trong bảng. @fig:tech-partial-fractions cho thấy cách tách cho ví dụ này.

::: figure fig:tech-partial-fractions {fig=n1-partial-fractions width=1}
Hàm hữu tỉ $f(x) = \frac{3x + 1}{(x - 1)(x + 2)}$ (đậm) và hai phần đơn giản $\frac{4/3}{x - 1}$ và $\frac{5/3}{x + 2}$ của nó (nhạt và nét đứt). Mỗi phần có một cực, và $f$ có cả hai cực. Tại mỗi $x$, độ cao của $f$ là tổng của hai độ cao; tại $x = 3$ nó bằng $\frac23 + \frac13 = 1$.
:::

## Phương pháp trên một ví dụ

Để tách $f(x) = \frac{3x + 1}{(x - 1)(x + 2)}$, ta tìm các số $A$ và $B$ sao cho
$$ \frac{3x + 1}{(x - 1)(x + 2)} = \frac{A}{x - 1} + \frac{B}{x + 2} \quad\text{với mọi } x \ne 1, -2 . $$
Nhân với $(x - 1)(x + 2)$, ta được $3x + 1 = A(x + 2) + B(x - 1)$ với $x \ne 1, -2$. Cả hai vế là đa thức, nên chúng bằng nhau tại mọi $x$, vì hai đa thức trùng nhau tại vô hạn điểm thì bằng nhau. Tại $x = 1$ ta được $4 = 3A$, và tại $x = -2$ ta được $-5 = -3B$. Vậy $A = \tfrac43$ và $B = \tfrac53$. Mẹo này có một cái tên, quy tắc che: $A$ là giá trị tại 1 của $f$ khi che đi thừa số $(x - 1)$. Bây giờ bảng cho, chẳng hạn,
$$ \int_2^4 \frac{3x + 1}{(x - 1)(x + 2)} \, dx = \Big[ \tfrac43 \ln(x - 1) + \tfrac53 \ln(x + 2) \Big]_2^4 = \tfrac43 \ln 3 + \tfrac53 \ln \tfrac32 \approx 2.1406 . $$

## Định lý

Một tam thức bậc hai thực $x^2 + px + q$ là bất khả quy khi nó không có nghiệm thực, tức là khi $p^2 < 4q$. Đưa về dạng bình phương đủ cho $x^2 + px + q = (x + p/2)^2 + d^2$ với $d = \sqrt{q - p^2/4} > 0$. Tam thức này có hai nghiệm phức $z = -p/2 \pm i d$, không phải là số thực.

::: theorem thm:partial-fractions (Phân thức đơn giản)
Cho $P$ và $Q$ là các đa thức thực, với $\deg P < \deg Q$ và hệ số cao nhất của $Q$ bằng 1. Giả sử
$$ Q(x) = (x - a_1)^{m_1} \cdots (x - a_r)^{m_r} \, (x^2 + p_1 x + q_1)^{n_1} \cdots (x^2 + p_s x + q_s)^{n_s} , $$
với các số thực $a_i$ phân biệt và các tam thức bậc hai bất khả quy $x^2 + p_j x + q_j$ phân biệt. Khi đó có các số thực $A_{ik}$, $B_{jk}$ và $C_{jk}$ sao cho
$$ \frac{P(x)}{Q(x)} = \sum_{i=1}^{r} \sum_{k=1}^{m_i} \frac{A_{ik}}{(x - a_i)^k} + \sum_{j=1}^{s} \sum_{k=1}^{n_j} \frac{B_{jk} x + C_{jk}}{(x^2 + p_j x + q_j)^k} $$ {#eq:tech-partial-fractions}
với mọi $x$ có $Q(x) \ne 0$.
:::

::: lean thm:partial-fractions
:::

Chứng minh tách ra từng phần đơn giản một. Mỗi bước là quy tắc che.

::: proof
Ta quy nạp theo bậc của $Q$. Nếu $\deg Q = 0$ thì $Q = 1$ và $P = 0$, và tổng rỗng thỏa mãn. Cho $\deg Q \ge 1$, và giả sử khẳng định đúng với mọi mẫu số có bậc nhỏ hơn.

Trường hợp 1: $Q$ có một thừa số thực. Viết $Q = (x - a)^m R$, trong đó $a = a_1$, $m = m_1$ và $R$ là tích của các thừa số còn lại, nên $R(a) \ne 0$. Đặt $A = P(a)/R(a)$. Khi đó đa thức $P - AR$ có một nghiệm tại $a$, nên $P - AR = (x - a) P_1$ với một đa thức $P_1$ nào đó, theo phép chia đa thức. Do đó
$$ \frac{P}{Q} = \frac{A R}{(x - a)^m R} + \frac{P - A R}{(x - a)^m R} = \frac{A}{(x - a)^m} + \frac{P_1}{(x - a)^{m-1} R} . $$
Ở đây $\deg(P - AR) \le \max(\deg P, \deg R) < \deg Q$, nên $\deg P_1 < \deg Q - 1$, là bậc của mẫu số mới $(x - a)^{m-1} R$. Theo giả thiết quy nạp, phân thức cuối có dạng @eq:tech-partial-fractions.

Trường hợp 2: $Q$ chỉ có các thừa số bậc hai. Viết $Q = S^n R$, trong đó $S = x^2 + p_1 x + q_1$, $n = n_1$, và $R$ là tích của các thừa số còn lại. Gọi $z = -p_1/2 + i d$ là một nghiệm phức của $S$, với $d > 0$. Trước hết, một đa thức thực $T$ với $T(z) = 0$ là một bội của $S$. Thật vậy, chia $T$ cho $S$: $T = S U + \alpha x + \beta$ với $\alpha$ và $\beta$ thực. Khi đó $\alpha z + \beta = 0$. Phần ảo cho $\alpha d = 0$, nên $\alpha = 0$, và khi đó $\beta = 0$. Tiếp theo, $R(z) \ne 0$. Thật vậy, $R(z)$ là tích của các giá trị $S_j(z)$ của các thừa số bậc hai $S_j$ còn lại. Nếu $S_j(z) = 0$ thì $S_j$ là một bội của $S$. Cả hai đều có bậc 2 và hệ số cao nhất bằng 1, nên $S_j = S$, điều này sai. Đặt $w = P(z)/R(z)$, một số phức. Vì phần ảo của $z$ là $d \ne 0$, có các số thực $B$ và $C$ với $B z + C = w$: lấy $B = \operatorname{Im} w / d$ và $C = \operatorname{Re} w - B \operatorname{Re} z$. Khi đó đa thức thực $P - (Bx + C) R$ có một nghiệm tại $z$, nên nó bằng $S P_1$ với một đa thức thực $P_1$ nào đó. Như trong trường hợp 1,
$$ \frac{P}{Q} = \frac{B x + C}{S^n} + \frac{P_1}{S^{n-1} R} , $$
và $\deg P_1 < \deg Q - 2$, là bậc của $S^{n-1} R$. Giả thiết quy nạp kết thúc chứng minh.
:::

Các số $A_{ik}$, $B_{jk}$ và $C_{jk}$ là duy nhất, nhưng ta không cần điều này. Trong thực hành, bạn tìm chúng bằng quy tắc che, hoặc bằng cách đồng nhất hệ số, hoặc bằng cách thay các giá trị của $x$. Nếu $\deg P \ge \deg Q$, trước hết hãy chia: $P = Q U + P_0$ với $\deg P_0 < \deg Q$, nên $P/Q = U + P_0/Q$, và đa thức $U$ có một nguyên hàm theo quy tắc lũy thừa. Định lý giả thiết rằng $Q$ là tích của các thừa số thực bậc nhất và các thừa số bậc hai bất khả quy. Mọi đa thức thực đều có một phân tích như vậy. Điều này suy ra từ định lý cơ bản của đại số, nói rằng mọi đa thức khác hằng đều có một nghiệm phức. Tập sách về giải tích phức chứng minh định lý đó.

## Lấy tích phân các phần đơn giản

Có hai loại phần đơn giản. Với loại thứ nhất, bảng cho, trên mỗi khoảng không chứa $a$,
$$ \int \frac{dx}{x - a} = \ln \lvert x - a \rvert , \qquad \int \frac{dx}{(x - a)^k} = -\frac{1}{(k - 1)(x - a)^{k-1}} \quad (k \ge 2) . $$
Ở đây $\int f$ không có cận nghĩa là một nguyên hàm của $f$, như ở phổ thông. Với loại thứ hai, viết $S = x^2 + px + q = (x + p/2)^2 + d^2$, và tách tử số thành $Bx + C = \tfrac B2 (2x + p) + (C - \tfrac{Bp}{2})$. Vì $S' = 2x + p$, mảnh thứ nhất là $\tfrac B2 S'/S^k$, và các quy tắc 2 và 3 của @sec:tech-table lấy tích phân nó: được $\tfrac B2 \ln S$ khi $k = 1$, và $\tfrac B2 S^{1-k}/(1 - k)$ khi $k \ge 2$. Với mảnh thứ hai, phép đổi biến $u = (x + p/2)/d$ cho
$$ \int \frac{dx}{S^k} = \frac{1}{d^{2k-1}} \int \frac{du}{(1 + u^2)^k} . $$
Khi $k = 1$, đây là $\frac1d \arctan \frac{x + p/2}{d}$. Khi $k \ge 2$, tích phân từng phần hạ $k$ đi một (@exr:tech-quadratic-recursion). Kết quả này đáng được đặt tên.

::: corollary cor:tech-rational-antiderivative (Nguyên hàm của hàm hữu tỉ)
Cho $P/Q$ là một hàm hữu tỉ, với $Q$ như trong @thm:partial-fractions. Trên mỗi khoảng không chứa nghiệm của $Q$, nó có một nguyên hàm là tổng của một hàm hữu tỉ, các bội của $\ln \lvert x - a \rvert$ và $\ln(x^2 + px + q)$, và các bội của $\arctan$ của các hàm bậc nhất.
:::

::: example ex:tech-repeated-factor (Một thừa số lặp)
Tách $\frac{1}{x(x + 1)^2} = \frac{A}{x} + \frac{B}{x + 1} + \frac{C}{(x + 1)^2}$. Quy tắc che tại 0 cho $A = 1/(0 + 1)^2 = 1$. Tại $-1$, che $(x + 1)^2$ và được $C = 1/(-1) = -1$. Để tìm $B$, đồng nhất các hệ số của $x^2$ sau khi nhân với $x(x + 1)^2$: $0 = A + B$, nên $B = -1$. Kiểm tra tại $x = 1$: $1 - \tfrac12 - \tfrac14 = \tfrac14 = \frac{1}{1 \cdot 4}$. Vậy
$$ \int_1^2 \frac{dx}{x (x + 1)^2} = \Big[ \ln x - \ln(x + 1) + \frac{1}{x + 1} \Big]_1^2 = \ln \tfrac43 - \tfrac16 \approx 0.1210 . $$
:::

::: example ex:tech-quadratic-factor (Một tam thức bậc hai bất khả quy)
Tam thức $x^2 + 2x + 5 = (x + 1)^2 + 4$ không có nghiệm thực. Tách tử số: $x + 3 = \tfrac12 (2x + 2) + 2$. Khi đó
$$ \int_0^1 \frac{x + 3}{x^2 + 2x + 5} \, dx = \tfrac12 \big[ \ln(x^2 + 2x + 5) \big]_0^1 + 2 \Big[ \tfrac12 \arctan \frac{x + 1}{2} \Big]_0^1 = \tfrac12 \ln \tfrac85 + \frac\pi4 - \arctan \tfrac12 \approx 0.5568 . $$
Ở đây $d = 2$, và phép đổi biến $u = (x + 1)/2$ cho thừa số $\tfrac12$. Giá trị $\arctan \tfrac12 \approx 0.4636$ lấy từ Chương 16.
:::

Một số tích phân trở thành hữu tỉ sau một phép đổi biến. Với $\int_0^4 \frac{dx}{1 + \sqrt x}$, đặt $x = u^2$ với $u \in [0, 2]$, nên $dx = 2u \, du$ theo @thm:substitution. Tích phân trở thành
$$ \int_0^2 \frac{2u}{1 + u} \, du = \int_0^2 \Big( 2 - \frac{2}{1 + u} \Big) du = 4 - 2 \ln 3 \approx 1.8028 . $$

::: pitfall pit:tech-improper-fraction
Định lý cần $\deg P < \deg Q$. Với $\frac{x^2}{x^2 - 1}$, cách thử $\frac{A}{x - 1} + \frac{B}{x + 1}$ thất bại, vì tổng đó dần tới 0 khi $x \to \infty$ trong khi $\frac{x^2}{x^2 - 1}$ dần tới 1. Trước hết hãy chia: $\frac{x^2}{x^2 - 1} = 1 + \frac{1}{x^2 - 1} = 1 + \frac{1/2}{x - 1} - \frac{1/2}{x + 1}$.
:::

::: check chk:tech-partial-fractions
1. Tách $\frac{1}{x^2 - 4}$ thành các phân thức đơn giản.
2. Tính $\int_3^5 \frac{dx}{x^2 - 4}$.
3. @thm:partial-fractions cho dạng nào với $\frac{x}{(x^2 + 1)^2}$, và một nguyên hàm của nó là gì?
:::
