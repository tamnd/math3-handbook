---
title: "Điểm bất động và đệ quy"
source: content/F5-computability/05-lambda-calculus/05-lcalc-fixed-points.md
source_hash: "50c6303a"
translator: agent
reviewed_by: ""
---

Một định nghĩa đệ quy gọi tên hàm mà nó định nghĩa ở vế phải, còn một λ-hạng thức thì không có tên. Lối ra là đọc định nghĩa như một phương trình: hàm giai thừa là một điểm bất động của ánh xạ gửi $f$ tới $\lambda n.\, \text{if } n = 0 \text{ then } 1 \text{ else } n \cdot f(n - 1)$.

::: theorem thm:lcalc-fixed-point (Định lý điểm bất động)
Với mọi hạng thức $F$ có một hạng thức $X$ với $F X =_\beta X$. Một hạng thức $X$ như vậy là $\mathsf{Y} F$, trong đó
$$ \mathsf{Y} = \lambda f.\, (\lambda x.\, f (x x))(\lambda x.\, f (x x)). $$ {#eq:lcalc-y}
:::

::: proof
Đặt $W = \lambda x.\, F (x x)$. Khi đó $\mathsf{Y} F \to_\beta W W \to_\beta F (W W)$, và $F (\mathsf{Y} F) \to_\beta F (W W)$. Vậy $\mathsf{Y} F$ và $F (\mathsf{Y} F)$ có chung kết quả rút gọn $F (W W)$, và $F (\mathsf{Y} F) =_\beta \mathsf{Y} F$.
:::

::: lean thm:lcalc-fixed-point
:::

Một hạng thức đóng $Z$ với $Z F =_\beta F (Z F)$ cho mọi $F$ là một **tổ hợp tử điểm bất động**. $\mathsf{Y}$ là tổ hợp tử của Curry.

::: proposition prop:lcalc-y-combinator (Hai tổ hợp tử điểm bất động)
1. $\mathsf{Y}$ là một tổ hợp tử điểm bất động, nhưng $\mathsf{Y} g$ không rút gọn về $g (\mathsf{Y} g)$ với một biến $g$.
2. Hạng thức của Turing $\Theta = A A$, với $A = \lambda x f.\, f (x x f)$, là một tổ hợp tử điểm bất động với $\Theta F \twoheadrightarrow_\beta F (\Theta F)$, trong $2$ bước.
:::

::: proof
1. Đặt $V = \lambda x.\, f (x x)$, để $\mathsf{Y} = \lambda f.\, V V$, và đặt $W = V[g/f]$. Bằng quy nạp theo độ dài của dãy rút gọn, mọi kết quả rút gọn của $\mathsf{Y} g$ là $(\lambda f.\, f^k (V V))\, g$ hoặc $g^k (W W)$ với một $k \ge 0$ nào đó. Không hạng thức nào trong số này là $g (\mathsf{Y} g)$.
2. $\Theta F = A A F \to_\beta (\lambda f.\, f (A A f)) F \to_\beta F (A A F) = F (\Theta F)$.
:::

::: lean prop:lcalc-y-combinator
:::

@fig:lcalc-y vẽ cả hai.

::: figure fig:lcalc-y {fig=f5-lcalc-y width=1.0}
Trái: $\mathsf{Y} g$ và $g (\mathsf{Y} g)$ không rút gọn về nhau, nhưng cả hai đều tới $g (W W)$, với $W = \lambda x.\, g (x x)$: trong $2$ bước và trong $1$ bước. Phải: $\Theta g$ của Turing tới $g (\Theta g)$ trong $2$ bước, nên việc khai triển là một dãy rút gọn.
:::

## Đệ quy

Giờ đây một định nghĩa đệ quy là một điểm bất động. Với hàm giai thừa, đặt
$$ \mathsf{F} = \lambda f n.\, \mathsf{if}\, (\mathsf{iszero}\, n)\, c_1\, (\mathsf{mult}\, n\, (f\, (\mathsf{pred}\, n))), \qquad \mathsf{fact} = \mathsf{Y}\, \mathsf{F}. $$ {#eq:lcalc-fact}
Khi đó $\mathsf{fact} =_\beta \mathsf{F}\, \mathsf{fact}$, nên $\mathsf{fact}\, c_0 =_\beta c_1$, và với $n \ge 1$
$$ \mathsf{fact}\, c_n =_\beta \mathsf{if}\, (\mathsf{iszero}\, c_n)\, c_1\, (\mathsf{mult}\, c_n\, (\mathsf{fact}\, (\mathsf{pred}\, c_n))) =_\beta \mathsf{mult}\, c_n\, (\mathsf{fact}\, c_{n - 1}). $$
Bằng quy nạp theo $n$, $\mathsf{fact}\, c_n =_\beta c_{n!}$, và theo @thm:lcalc-unique-normal-form, $\mathsf{fact}\, c_n \twoheadrightarrow_\beta c_{n!}$. @fig:lcalc-factorial đếm số bước.

Hàm Ackermann-Péter (@def:prec-ackermann) thậm chí có một hạng thức dựng mà không cần tổ hợp tử điểm bất động: $\mathsf{ack} = \lambda m.\, m\, (\lambda f n.\, n f (f c_1))\, \mathsf{succ}$ lặp lại chính phép lặp (@exr:lcalc-ackermann).

::: figure fig:lcalc-factorial {fig=f5-lcalc-factorial width=1.0}
Số bước theo thứ tự chuẩn từ $\mathsf{fact}\, c_n$ đến $c_{n!}$, trên thang lôgarit, với $n \le 6$, từ $12$ đến $666\,652$. Đường nét đứt là $n!$: số bước tăng nhanh hơn một chút, vì $c_{n!}$ viết ra $n!$ phép áp dụng của $f$.
:::

Ở đây cần thứ tự chuẩn: thứ tự áp dụng rút gọn bên dưới $\lambda f$ của $\mathsf{Y}$ và khai triển $V V$ của nó mãi mãi. Các ngôn ngữ tính đối số trước bọc lời gọi đệ quy trong một $\lambda$.

::: check chk:lcalc-fixed-points
1. Hãy tìm một hạng thức $X$ với $X =_\beta X\, a$, dùng $\Theta$.
2. Vì sao $\mathsf{Y}\, \mathsf{I}$, với $\mathsf{I} = \lambda x.\, x$, là một hạng thức không có dạng chuẩn?
:::
