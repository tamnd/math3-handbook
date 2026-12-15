---
title: Hội tụ đều trên các khoảng nhỏ hơn
source: content/N1-calculus/15-power-series/02-ps-uniform.md
source_hash: "1f9b4963"
translator: agent
reviewed_by: ""
---

Với chuỗi hình học, sai số của tổng riêng $s_n(x) = 1 + x + \dots + x^n$ là
$$ \frac{1}{1 - x} - s_n(x) = \frac{x^{n+1}}{1 - x} \qquad\text{với } |x| < 1 . $$
Trên $[-\tfrac12, \tfrac12]$, sai số không quá $(\tfrac12)^{n+1}/(1 - \tfrac12) = 2^{-n}$ tại mọi điểm, nên một $n$ dùng được cho cả khoảng. Trên $(-1, 1)$ thì không có $n$ nào dùng được: khi $x \to 1$, sai số dần tới $\infty$ với mỗi $n$ cố định. Theo ngôn ngữ của Chương 14, các tổng riêng hội tụ đều trên $[-\tfrac12, \tfrac12]$ nhưng không hội tụ đều trên $(-1, 1)$.

Điều tương tự đúng với mọi chuỗi lũy thừa: hội tụ đều trên mỗi khoảng đóng $[-r, r]$ với $r < R$.

::: theorem thm:ps-uniform (Hội tụ đều bên trong bán kính)
Cho $\sum c_n x^n$ có bán kính hội tụ $R > 0$ và tổng $f$ trên $(-R, R)$, và cho $0 < r < R$.

1. Các tổng riêng $s_n(x) = \sum_{k=0}^n c_k x^k$ hội tụ đều về $f$ trên $[-r, r]$, và
$$ |f(x) - s_n(x)| \le \sum_{k=n+1}^\infty |c_k| r^k \qquad\text{với } |x| \le r . $$ {#eq:ps-tail-bound}
2. Hàm $f$ liên tục trên $(-R, R)$.
:::

::: proof
Với phần 1, đặt $M_k = |c_k| r^k$. Với $|x| \le r$, ta có $|c_k x^k| \le M_k$. Chuỗi $\sum M_k$ hội tụ, vì $r < R$ và chuỗi hội tụ tuyệt đối tại $x = r$ theo @prop:ps-radius. Tiêu chuẩn M Weierstrass (@thm:weierstrass-m-test) cho hội tụ đều trên $[-r, r]$. Chặn @eq:ps-tail-bound suy ra từ $|f(x) - s_n(x)| = \bigl|\sum_{k > n} c_k x^k\bigr| \le \sum_{k > n} M_k$.

Với phần 2, cho $|x_0| < R$ và chọn $r$ với $|x_0| < r < R$. Mỗi $s_n$ là một đa thức, nên nó liên tục. Theo phần 1 và @thm:uniform-limit-continuous, $f$ liên tục trên $[-r, r]$. Vì $x_0$ nằm bên trong $(-r, r)$, hàm $f$ liên tục tại $x_0$ khi xem như một hàm trên $(-R, R)$.
:::

::: lean thm:ps-uniform
:::

Tính liên tục được xét tại từng điểm một, nên hội tụ đều ở gần mỗi điểm là đủ.

::: example ex:ps-uniform-examples (Hội tụ đều và khi nó không xảy ra)
1. $\sum x^n/n^2$ có $R = 1$, và $|x^n/n^2| \le 1/n^2$ trên $[-1, 1]$. Tiêu chuẩn M cho hội tụ đều trên $[-1, 1]$, nên tổng liên tục trên đó.
2. $\sum x^n$ có $R = 1$, và nó không hội tụ đều trên $(-1, 1)$: với mỗi $n$, sai số $x^{n+1}/(1 - x)$ lớn hơn 1 tại các điểm gần 1.
:::

Chặn @eq:ps-tail-bound là một quy tắc dừng: nếu phần đuôi của $\sum |c_k| r^k$ nhỏ hơn dung sai thì $s_n$ cách $f$ không quá dung sai trên toàn bộ $[-r, r]$.

::: example ex:ps-exp-terms (Cần bao nhiêu số hạng trên một khoảng)
Cần bao nhiêu số hạng của $E(x) = \sum_{k=0}^\infty x^k/k!$ để sai số không quá $10^{-6}$ với mọi $x \in [-1, 1]$? Chương 16 chứng minh rằng $E(x) = e^x$.

Lấy $r = 1$ trong @eq:ps-tail-bound. Với $k \ge n + 1$, ta có $k! \ge (n + 1)! \, (n + 2)^{k - n - 1}$, nên phần đuôi không vượt quá một chuỗi hình học:
$$ \sum_{k=n+1}^\infty \frac{1}{k!} \le \frac{1}{(n + 1)!} \Bigl(1 + \frac{1}{n + 2} + \frac{1}{(n + 2)^2} + \cdots\Bigr) = \frac{1}{(n + 1)!} \cdot \frac{n + 2}{n + 1} . $$
Với $n = 8$, chặn là $3.06 \times 10^{-6}$, quá lớn, và với $n = 9$ nó là $3.03 \times 10^{-7}$. Vậy $s_9$, một đa thức bậc 9, cách $E$ không quá $10^{-6}$ trên toàn bộ $[-1, 1]$. Chuỗi hình học cần $n = 20$ trên $[-\tfrac12, \tfrac12]$, nhưng cần $n = 152$ trên $[-0.9, 0.9]$.
:::

::: pitfall pit:ps-uniform-closed
Hội tụ đều trên $[-r, r]$ với mọi $r < R$ yếu hơn hội tụ đều trên $(-R, R)$. Nó cho tính liên tục, nhưng số số hạng cần cho một dung sai có thể tăng không bị chặn khi $r \to R$.
:::

::: check chk:ps-uniform
1. Đưa ra một chặn của $\bigl|\frac{1}{1 - x} - (1 + x + x^2 + x^3)\bigr|$ trên $[-0.2, 0.2]$.
2. $\sum x^n/n$ có hội tụ đều trên $[-\tfrac12, \tfrac12]$ không? Trên $[-1, 0]$ thì sao? Dùng tiêu chuẩn M cho câu thứ nhất; với câu thứ hai, dùng chặn @eq:ser-alternating-bound của tiêu chuẩn Leibniz.
3. Vì sao @thm:ps-uniform không chứng minh được rằng tổng của $\sum x^n/n$ liên tục tại $x = -1$?
:::
