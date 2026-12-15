---
title: Khi phần dư không dần tới 0
source: content/N1-calculus/09-taylor/06-tay-flat.md
source_hash: "57f6f45e"
translator: agent
reviewed_by: ""
---

Cho $f$ có đạo hàm mọi cấp tại $a$. Khi đó các đa thức Taylor $T_n(x)$ là các tổng riêng của chuỗi
$$ \sum_{k=0}^{\infty} \frac{f^{(k)}(a)}{k!} (x - a)^k , $$
chuỗi Taylor của $f$ tại $a$. Chương 15 nghiên cứu các chuỗi lũy thừa như vậy. Ở đây ta chỉ ghi nhận một sự kiện: chuỗi hội tụ về $f(x)$ khi và chỉ khi $R_n(x) \to 0$ khi $n \to \infty$, vì $f(x) - T_n(x) = R_n(x)$.

Với $\exp$, $\sin$ và $\cos$ tại 0, phần dư dần tới 0 với mọi số thực $x$, theo @ex:tay-exp-remainder. Với $1/(1 - x)$ tại 0, nó dần tới 0 khi $|x| < 1$, và chuỗi phân kỳ khi $|x| \ge 1$, theo @ex:tay-polynomials. Trong cả hai trường hợp, chuỗi cho lại hàm số ở nơi nó hội tụ. Ví dụ tiếp theo cho thấy điều này không phải lúc nào cũng đúng.

::: lemma lem:tay-exp-small (Hàm mũ thắng mọi lũy thừa)
Với mọi $m \ge 0$ và mọi số thực $x \ne 0$,
$$ \exp(-1/x^2) < m!\, x^{2m} . $$
:::

::: proof
Theo @ex:tay-exp-remainder, $\exp(s) > s^m/m!$ với mọi $s > 0$. Đặt $s = 1/x^2$. Khi đó $\exp(1/x^2) > 1/(m!\, x^{2m})$, và ta lấy nghịch đảo hai vế.
:::

::: lean lem:tay-exp-small
:::

Vậy $|x|^{-j} \exp(-1/x^2) < m!\, |x|^{2m - j}$, và khi $2m > j$ vế phải dần tới 0 khi $x \to 0$. Một lũy thừa âm của $|x|$ không ngăn được $\exp(-1/x^2)$ dần tới 0.

::: example ex:tay-flat (Một hàm trơn có mọi đạo hàm tại 0 bằng 0)
Cho $f(x) = \exp(-1/x^2)$ với $x \ne 0$, và $f(0) = 0$. @fig:tay-flat-function cho thấy đồ thị. Ta chứng minh rằng $f$ có đạo hàm mọi cấp trên $\mathbb{R}$, và $f^{(k)}(0) = 0$ với mọi $k$.

Với $x \ne 0$, quy tắc dây chuyền cho $f'(x) = 2x^{-3} \exp(-1/x^2)$. Bằng quy nạp, với $x \ne 0$,
$$ f^{(k)}(x) = p_k(1/x) \exp(-1/x^2) , $$
với các đa thức $p_k$ sao cho $p_0 = 1$ và $p_{k+1}(u) = 2u^3 p_k(u) - u^2 p_k'(u)$. Bước quy nạp là quy tắc tích và quy tắc dây chuyền, với đạo hàm $-1/x^2$ của $1/x$.

Tại 0, ta lại dùng quy nạp. Giả sử $f^{(k)}(0) = 0$. Khi đó
$$ \frac{f^{(k)}(x) - f^{(k)}(0)}{x} = \frac{1}{x}\, p_k(1/x) \exp(-1/x^2) . $$
Vế phải là tổng của các bội hằng của $x^{-j} \exp(-1/x^2)$, và mỗi số hạng dần tới 0 theo @lem:tay-exp-small. Vậy $f^{(k+1)}(0) = 0$.

Vậy mọi đa thức Taylor của $f$ tại 0 đều bằng 0, và chuỗi Taylor của $f$ tại 0 hội tụ về 0 với mọi $x$. Nhưng $f(x) > 0$ với $x \ne 0$. Phần dư $R_n(x) = f(x)$ không dần tới 0 với bất kỳ $x \ne 0$ nào.
:::

::: figure fig:tay-flat-function {fig=n1-flat-function width=0.9}
(a) Đồ thị của $\exp(-1/x^2)$ trên $[-4, 4]$. Nó dần tới 1 khi $|x| \to \infty$. (b) Cũng đồ thị đó trên $[-0.6, 0.6]$. Gần 0, nó dẹt hơn mọi lũy thừa $x^{2m}$, và mọi đạo hàm của nó tại 0 đều bằng 0.
:::

Hàm của @ex:tay-flat là hàm trơn, nhưng các giá trị của nó ở gần 0 không được xác định bởi các đạo hàm của nó tại 0. Cộng $f$ với $\exp$: tổng có cùng chuỗi Taylor với $\exp$ tại 0, nhưng nó là một hàm khác. Vậy định lý Taylor là một khẳng định về $T_n$ và $R_n$ với từng $n$ một. Chuỗi có hội tụ về $f$ hay không phụ thuộc vào độ lớn của $f^{(n+1)}$, như trong @cor:tay-bound, chứ không chỉ vào sự tồn tại của nó.

Các hàm như $\exp(-1/x^2)$ có ích. Với chúng, người ta xây dựng các hàm trơn bằng 0 bên ngoài một khoảng và dương bên trong, như trong @exr:tay-bump. Các hàm bướu như vậy là một công cụ cơ bản trong giải tích và hình học. Và các đạo hàm tại một điểm của một hàm trơn có thể là một dãy số thực bất kỳ, như trong @exr:tay-borel.

::: check chk:tay-flat
1. Tính $p_1$ và $p_2$ trong @ex:tay-flat.
2. $g(x) = \exp(-1/x^2) + \exp(x)$ có bằng tổng của chuỗi Taylor của nó tại 0 tại điểm $x = 1$ không?
3. Vì sao @cor:tay-bound không cho $R_n(x) \to 0$ với hàm của @ex:tay-flat?
:::
