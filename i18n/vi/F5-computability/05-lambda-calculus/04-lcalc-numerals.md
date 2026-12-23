---
title: "Số, giá trị chân lý và cặp"
source: content/F5-computability/05-lambda-calculus/04-lcalc-numerals.md
source_hash: "902cb90a"
translator: agent
reviewed_by: ""
---

Church mã hóa số $n$ thành hành động làm một việc gì đó $n$ lần.

::: definition def:lcalc-church-numeral (Số Church)
Với $n \in \mathbb{N}$, **số Church** của $n$ là
$$ c_n = \lambda f x.\, f^n x, $$ {#eq:lcalc-numeral}
trong đó $f^0 x = x$ và $f^{n + 1} x = f (f^n x)$. Vậy $c_0 = \lambda f x.\, x$, $c_1 = \lambda f x.\, f x$ và $c_2 = \lambda f x.\, f (f x)$.
:::

::: lean def:lcalc-church-numeral
:::

Các số Church là dạng chuẩn, nên theo @thm:lcalc-unique-normal-form, hai số Church khác nhau thì không bằng nhau theo β. Vì $c_n F A \twoheadrightarrow_\beta F^n A$, các phép toán là
$$ \begin{aligned} \mathsf{succ} &= \lambda n f x.\, f (n f x), & \mathsf{add} &= \lambda m n f x.\, m f (n f x), \\ \mathsf{mult} &= \lambda m n f.\, m (n f), & \mathsf{exp} &= \lambda m n.\, n m. \end{aligned} $$ {#eq:lcalc-arith}

::: proposition prop:lcalc-arithmetic (Số học trên các số Church) {lean="none: chứng minh theo dõi các phép rút gọn của các số hạng cho mọi số Church, và chứng minh này dài"}
Với mọi $m, n \in \mathbb{N}$: $\mathsf{succ}\, c_n \twoheadrightarrow_\beta c_{n + 1}$, $\mathsf{add}\, c_m c_n \twoheadrightarrow_\beta c_{m + n}$, $\mathsf{mult}\, c_m c_n \twoheadrightarrow_\beta c_{m n}$, và $\mathsf{exp}\, c_m c_n \twoheadrightarrow_\beta c_{m^n}$ với $n \ge 1$.
:::

::: proof
$\mathsf{succ}\, c_n \twoheadrightarrow_\beta \lambda f x.\, f (c_n f x) \twoheadrightarrow_\beta \lambda f x.\, f (f^n x)$, và đây là $c_{n + 1}$. $\mathsf{add}\, c_m c_n \twoheadrightarrow_\beta \lambda f x.\, c_m f (c_n f x) \twoheadrightarrow_\beta \lambda f x.\, f^m (f^n x)$, và đây là $c_{m + n}$. $\mathsf{mult}\, c_m c_n \twoheadrightarrow_\beta \lambda f.\, c_m (c_n f)$, và $c_n f \twoheadrightarrow_\beta \lambda y.\, f^n y$. Áp dụng hạng thức này $m$ lần cho $x$ ta được $f^{m n} x$, nên $\mathsf{mult}\, c_m c_n \twoheadrightarrow_\beta c_{m n}$.

Với phép lũy thừa, $\mathsf{exp}\, c_m c_n \twoheadrightarrow_\beta \lambda f.\, c_m (c_m (\cdots (c_m f)))$, với $n$ bản sao của $c_m$, và quy nạp theo $k \ge 1$ cho thấy $k$ bản sao áp dụng cho $f$ rút gọn về $\lambda y.\, f^{m^k} y$, như với $\mathsf{mult}$.
:::

Với $n = 0$, phép lũy thừa cho $\lambda x.\, x$, chứ không phải $c_1$ (@exr:lcalc-exp-zero). Theo thứ tự chuẩn, $\mathsf{succ}\, c_2$ cần $3$ bước, $\mathsf{add}\, c_2 c_3$ cần $6$, $\mathsf{mult}\, c_2 c_3$ cần $7$, và $\mathsf{exp}\, c_2 c_3$ cần $16$, trong khi thứ tự áp dụng cần $10$. @fig:lcalc-numerals lần theo $c_2 c_2$.

::: figure fig:lcalc-numerals {fig=f5-lcalc-numerals width=1.0}
Phép rút gọn theo thứ tự chuẩn của $c_2 c_2$, lũy thừa $2^2$, trong $6$ bước. Redex được co ở mỗi bước được gạch dưới. Các biến ràng buộc được đổi tên bằng dấu phẩy trên ở những chỗ hai biến sẽ có cùng tên.
:::

::: algorithm alg:lcalc-church (Đưa số vào và đọc số ra)
Đầu vào: $n \in \mathbb{N}$, hoặc một hạng thức $t$. Đầu ra: $c_n$, hoặc số $n$ với $t = c_n$, hoặc “không phải số Church”.

1. để dựng $c_n$, áp dụng $f$ cho $x$ $n$ lần, và đặt $\lambda f x$ ở phía trước
2. để đọc $t = \lambda f x.\, B$, bóc và đếm các phép áp dụng $f (\cdot)$ trong $B$, và kiểm tra rằng còn lại $x$
:::

`Numeral` và `Int` trong `church.go` làm việc này.

## Giá trị chân lý và cặp

Một giá trị chân lý được mã hóa thành một sự lựa chọn giữa hai đối số:
$$ \mathsf{true} = \lambda x y.\, x, \quad \mathsf{false} = \lambda x y.\, y, \quad \mathsf{if} = \lambda b x y.\, b x y, \quad \mathsf{iszero} = \lambda n.\, n (\lambda z.\, \mathsf{false})\, \mathsf{true}. $$ {#eq:lcalc-bool}
Khi đó $\mathsf{if}\, \mathsf{true}\, M N \twoheadrightarrow_\beta M$ và $\mathsf{if}\, \mathsf{false}\, M N \twoheadrightarrow_\beta N$. Phép thử $\mathsf{iszero}\, c_0$ rút gọn về $\mathsf{true}$, và $\mathsf{iszero}\, c_{n + 1}$ rút gọn về $\mathsf{false}$.

Một cặp là một hạng thức chờ một bộ chọn:
$$ \mathsf{pair} = \lambda x y p.\, p x y, \quad \mathsf{fst} = \lambda p.\, p\, \mathsf{true}, \quad \mathsf{snd} = \lambda p.\, p\, \mathsf{false}. $$ {#eq:lcalc-pair}
Vậy $\mathsf{fst}\, (\mathsf{pair}\, a b) \twoheadrightarrow_\beta a$ và $\mathsf{snd}\, (\mathsf{pair}\, a b) \twoheadrightarrow_\beta b$.

## Hàm đứng trước

Cộng một vào một số Church thì dễ, nhưng một số Church không thể áp dụng $f$ ít đi một lần. Kleene tìm ra cách vào năm 1932: lặp trên các cặp, và giữ lại giá trị trước đó. Đặt
$$ \mathsf{next} = \lambda p.\, \mathsf{pair}\, (\mathsf{snd}\, p)\, (\mathsf{succ}\, (\mathsf{snd}\, p)), \qquad \mathsf{pred} = \lambda n.\, \mathsf{fst}\, (n\, \mathsf{next}\, (\mathsf{pair}\, c_0 c_0)). $$ {#eq:lcalc-pred}

::: proposition prop:lcalc-predecessor (Hàm đứng trước) {lean="none: chứng minh theo dõi các phép rút gọn của các số hạng cho mọi số Church, và chứng minh này dài"}
$\mathsf{pred}\, c_0 \twoheadrightarrow_\beta c_0$, và $\mathsf{pred}\, c_{n + 1} \twoheadrightarrow_\beta c_n$ với mọi $n$.
:::

::: proof
Đặt $P_0 = \mathsf{pair}\, c_0 c_0$. Quy nạp theo $k \ge 1$ cho $\mathsf{next}^k P_0 =_\beta \mathsf{pair}\, c_{k - 1} c_k$, vì $\mathsf{next}\, (\mathsf{pair}\, a\, c_k) =_\beta \mathsf{pair}\, c_k c_{k + 1}$. Vì $c_{n + 1}\, \mathsf{next}\, P_0 \twoheadrightarrow_\beta \mathsf{next}^{n + 1} P_0$, ta được $\mathsf{pred}\, c_{n + 1} =_\beta \mathsf{fst}\, (\mathsf{pair}\, c_n c_{n + 1}) =_\beta c_n$, và $\mathsf{pred}\, c_0 =_\beta \mathsf{fst}\, P_0 =_\beta c_0$. Một số Church là một dạng chuẩn, nên phần 3 của @thm:lcalc-unique-normal-form biến mỗi $=_\beta$ thành $\twoheadrightarrow_\beta$.
:::

$\mathsf{pred}\, c_3$ cần $36$ bước theo thứ tự chuẩn và $43$ bước theo thứ tự áp dụng, vì thứ tự áp dụng rút gọn cả các giá trị không dùng đến trong các cặp.

::: check chk:lcalc-numerals
1. Hãy rút gọn $\mathsf{succ}\, c_1$ về dạng chuẩn, viết ra từng bước.
2. Chứng minh rằng $\mathsf{if}\, (\mathsf{iszero}\, c_2)\, M N \twoheadrightarrow_\beta N$.
:::
