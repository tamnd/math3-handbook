---
title: Các ước lượng Cauchy và định lý Liouville
source: content/N5-complex-analysis/04-integral-formula/03-cif-liouville.md
source_hash: "c88a650c"
translator: agent
reviewed_by: ""
---

Công thức hệ số @eq:cif-coefficients, cùng với ước lượng theo độ dài của Chương 3, chặn các đạo hàm của một hàm chỉnh hình tại một điểm bằng độ lớn của nó trên một đường tròn. Cận này đủ mạnh để chứng tỏ rằng một hàm nguyên không thể bị chặn trừ khi nó là hằng.

## Các ước lượng

::: theorem thm:cif-estimates (Các ước lượng Cauchy)
Cho $f$ chỉnh hình trên một tập mở chứa $\bar D(a, r)$, và cho $M_r$ là giá trị lớn nhất của $|f|$ trên $C(a, r)$. Khi đó với mỗi $n \ge 0$,
$$ |f^{(n)}(a)| \le \frac{n! \, M_r}{r^n} , \qquad |a_n| \le \frac{M_r}{r^n} . $$ {#eq:cif-estimates}
:::

::: proof
Trên đường tròn, $|f(\zeta)/(\zeta - a)^{n + 1}| \le M_r / r^{n + 1}$, và đường tròn có độ dài $2\pi r$. Ước lượng theo độ dài @eq:cint-estimate áp dụng cho @eq:cif-coefficients cho $|a_n| \le \frac{1}{2\pi} \cdot 2\pi r \cdot M_r / r^{n + 1} = M_r / r^n$. Nhân với $n!$.
:::

::: lean thm:cif-estimates
:::

Các cận này là **các ước lượng Cauchy**. Chúng nói rằng các hệ số Taylor của một hàm bị chặn bởi $M$ trên một đĩa bán kính $r$ giảm ít nhất nhanh bằng $M r^{-n}$. Một hàm thực có thể nhỏ trên một khoảng mà vẫn có đạo hàm khổng lồ: $\varepsilon \sin(x/\varepsilon^2)$ có độ lớn không quá $\varepsilon$, nhưng đạo hàm của nó tại $0$ là $1/\varepsilon$. Với hàm chỉnh hình, điều này không thể xảy ra.

::: example ex:cif-estimates (Các ước lượng cho $e^z$)
Với $f = e^z$ và $a = 0$, cực đại của $|e^z| = e^{\operatorname{Re} z}$ trên $C(0, r)$ là $e^r$. Vậy @eq:cif-estimates cho $1/n! = |a_n| \le e^r / r^n$ với mỗi $r > 0$. Vế phải nhỏ nhất tại $r = n$, ở đó nó bằng $e^n / n^n$. Đây là một cận dưới $n! \ge n^n e^{-n}$, một dạng yếu của công thức Stirling, đúng tới một thừa số cỡ $\sqrt n$.
:::

## Định lý Liouville

Áp dụng ước lượng với $n = 1$ cho một hàm nguyên bị chặn. Cận $M$ như nhau trên mọi đường tròn, và bán kính có thể lớn tùy ý. @fig:cif-liouville vẽ cận $M/R$ trên ba đường tròn.

::: figure fig:cif-liouville {fig=n5-cif-liouville width=1}
(a) Các đường tròn bán kính $1$, $2$ và $3$ tâm $a$. (b) Nếu $|f| \le M$ trên $\mathbb{C}$, thì đường tròn bán kính $R$ cho $|f'(a)| \le M/R$. Đồ thị vẽ cận này với $M = 1$, có đánh dấu các giá trị $1$, $1/2$ và $1/3$. Cận dần tới $0$ khi $R$ tăng, nên $f'(a) = 0$.
:::

::: theorem thm:cif-liouville (Định lý Liouville)
Một hàm nguyên bị chặn là hằng.
:::

::: proof
Cho $|f(z)| \le M$ với mọi $z$. Với mỗi $a$ và mỗi $R > 0$, @eq:cif-estimates với $n = 1$ cho $|f'(a)| \le M/R$. Cho $R \to \infty$: khi đó $f'(a) = 0$. Vậy $f' = 0$ trên $\mathbb{C}$, và $f$ là hằng theo @thm:hol-zero-derivative.
:::

::: lean thm:cif-liouville
:::

Đây là **định lý Liouville**. Nó sai với hàm thực: $\sin x$ và $1/(1 + x^2)$ bị chặn trên $\mathbb{R}$ và có đạo hàm mọi cấp. Trong mặt phẳng phức, $|\sin(iy)| = \sinh |y|$ không bị chặn, và $1/(1 + z^2)$ không phải hàm nguyên. Một hàm bị chặn khác hằng trên $\mathbb{R}$ không thể có một mở rộng chỉnh hình lên toàn $\mathbb{C}$.

Cùng chứng minh đó với $n$ lớn hơn chứng tỏ rằng một hàm nguyên có tăng trưởng đa thức là một đa thức.

::: proposition prop:cif-polynomial-growth (Hàm nguyên có tăng trưởng đa thức)
Cho $f$ là hàm nguyên, và giả sử có các hằng số $A$, $B$ và một số nguyên $N \ge 0$ với $|f(z)| \le A + B |z|^N$ với mọi $z$. Khi đó $f$ là một đa thức bậc không quá $N$.
:::

::: proof
Theo @thm:cif-analytic, $f(z) = \sum_n a_n z^n$ trên toàn $\mathbb{C}$. Với $n > N$, ước lượng trên $C(0, R)$ cho $|a_n| \le (A + B R^N)/R^n$, dần tới $0$ khi $R \to \infty$. Vậy $a_n = 0$ với $n > N$.
:::

::: lean prop:cif-polynomial-growth
:::

## Định lý cơ bản của đại số

S23 phát biểu rằng mọi đa thức bậc ít nhất $1$ có một nghiệm phức, đó là định lý cơ bản của đại số. Định lý Liouville cho một chứng minh ngắn, mà ta gọi là chứng minh **định lý cơ bản của đại số qua định lý Liouville** để phân biệt nó với phát biểu.

::: theorem thm:cif-fta (Định lý cơ bản của đại số)
Mỗi đa thức $p(z) = c_n z^n + \dots + c_1 z + c_0$ với hệ số phức, $n \ge 1$ và $c_n \neq 0$ có một nghiệm trong $\mathbb{C}$. Vậy $p(z) = c_n (z - z_1) \cdots (z - z_n)$ với các $z_1, \dots, z_n \in \mathbb{C}$ nào đó.
:::

::: proof
Giả sử $p$ không có nghiệm. Khi đó $f = 1/p$ là hàm nguyên. Với $|z| \ge 1$,
$$ |p(z)| \ge |c_n| |z|^n - \big( |c_{n-1}| + \dots + |c_0| \big) |z|^{n-1} = |z|^{n-1} \big( |c_n| |z| - S \big) , $$
với $S = |c_{n-1}| + \dots + |c_0|$. Vậy $|p(z)| \ge |c_n| |z|^n / 2$ khi $|z| \ge R = \max(1, 2S/|c_n|)$, và ở đó $|f(z)| \le 2/|c_n|$. Trên đĩa compact $\bar D(0, R)$, hàm liên tục $f$ cũng bị chặn (@thm:mcont-extreme-value). Vậy $f$ là một hàm nguyên bị chặn, và nó là hằng theo @thm:cif-liouville. Khi đó $p$ là hằng, mâu thuẫn với $n \ge 1$ và $c_n \neq 0$.

Để có phân tích nhân tử, cho $z_1$ là một nghiệm. Chia cho $z - z_1$ cho $p(z) = (z - z_1) q(z)$ với $q$ bậc $n - 1$ và cùng hệ số cao nhất. Quy nạp theo $n$ hoàn tất chứng minh.
:::

::: lean thm:cif-fta
:::

Chứng minh cho thấy độ lớn của $p$ ở vô cùng và không nói gì về vị trí của các nghiệm. Chương 7 đếm các nghiệm bên trong một đường cong bằng nguyên lý acgumen và tìm chúng bằng định lý Rouché.

::: check chk:cif-liouville
1. Cho $f$ chỉnh hình trên một lân cận của $\bar D(0, 2)$ với $|f| \le 5$ trên $C(0, 2)$. Chặn $|f'(0)|$, $|f''(0)|$ và $|f^{(10)}(0)|$.
2. Cho $f$ là hàm nguyên với $|f(z)| \le 3 + |z|^2$. $f$ có thể là gì? Cho hai ví dụ.
3. Cho $f$ là hàm nguyên với $|f(z)| \ge 1$ với mọi $z$. Chứng tỏ rằng $f$ là hằng.
:::
