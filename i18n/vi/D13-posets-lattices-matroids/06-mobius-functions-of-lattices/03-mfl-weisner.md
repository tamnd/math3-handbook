---
title: "Định lý Weisner"
source: content/D13-posets-lattices-matroids/06-mobius-functions-of-lattices/03-mfl-weisner.md
source_hash: "0a65fb85"
translator: agent
reviewed_by: ""
---

Tổng có năm hạng tử trong @sec:mfl-opening là một trường hợp của một quy tắc đúng trong mọi dàn hữu hạn. Ta phát biểu quy tắc này cho mọi đích $z$ chứ không chỉ cho $\hat{1}$, vì chứng minh cho ra dạng này mà không tốn thêm công sức nào, và @sec:mfl-crapo cần đến nó.

## Định lý và chứng minh

::: theorem thm:mfl-weisner (Định lý Weisner) {lean="none: Mathlib has `IncidenceAlgebra.mu` and `IncidenceAlgebra.mu_toDual`, but not this theorem; planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Cho $L$ là một dàn hữu hạn.

1. Cho $a \in L$ với $a > \hat{0}$. Khi đó với mỗi $z \in L$,

    $$ \sum_{x \,:\, x \vee a = z} \mu(\hat{0}, x) = 0 . $$ {#eq:mfl-weisner}

2. Cho $a \in L$ với $a < \hat{1}$. Khi đó với mỗi $w \in L$,

    $$ \sum_{x \,:\, x \wedge a = w} \mu(x, \hat{1}) = 0 . $$ {#eq:mfl-weisner-dual}
:::

Trường hợp $z = \hat{1}$ của phần 1 là dạng mà người ta thường gọi là **định lý Weisner**: tổng các giá trị $\mu(\hat{0}, x)$ trên các phần tử $x$ thỏa mãn $x \vee a = \hat{1}$ bằng $0$. Khi $z \not\ge a$, không có $x$ nào thỏa mãn $x \vee a = z$, và tổng trong @eq:mfl-weisner là tổng rỗng. Dàn chỉ gồm một phần tử thì không chứa phần tử $a > \hat{0}$ nào, nên phần 1 không nói gì về nó. Điều kiện $a > \hat{0}$ là cần thiết. Với $a = \hat{0}$ và $z = \hat{0}$, phần tử $x$ duy nhất có $x \vee \hat{0} = \hat{0}$ là $\hat{0}$, và tổng bằng $\mu(\hat{0}, \hat{0}) = 1$.

::: proof
Phần 1. Ta tính trong đại số Möbius đối ngẫu $A^{\vee}(L)$ của @def:mfl-mobius-algebra, nơi tích của hai phần tử của $L$ là hội của chúng. Lấy lũy đẳng của @eq:mfl-idempotent-join với $x = \hat{0}$:

$$ f_{\hat{0}} = \sum_{x \in L} \mu(\hat{0}, x) \, x . $$

Ta tính tích $a \cdot f_{\hat{0}}$ theo hai cách. Cách thứ nhất, theo định nghĩa của phép nhân,

$$ a \cdot f_{\hat{0}} = \sum_{x \in L} \mu(\hat{0}, x) \, (a \vee x) = \sum_{z \in L} \Bigl( \sum_{x \,:\, x \vee a = z} \mu(\hat{0}, x) \Bigr) z . $$

Cách thứ hai, $a = \sum_{y \ge a} f_y$ theo dạng đối ngẫu của phần 2 của @prop:mfl-idempotents. Vậy $a \cdot f_{\hat{0}} = \sum_{y \ge a} f_y \cdot f_{\hat{0}}$. Mỗi $y \ge a$ đều khác $\hat{0}$, vì $a > \hat{0}$. Vậy mỗi hạng tử $f_y \cdot f_{\hat{0}}$ bằng $0$ theo tính trực giao, và $a \cdot f_{\hat{0}} = 0$. Các phần tử của $L$ lập thành một cơ sở của $A^{\vee}(L)$. Vậy mỗi hệ số trong biểu thức thứ nhất bằng $0$, và đó là @eq:mfl-weisner.

Phần 2. Áp dụng phần 1 cho dàn đối ngẫu $L^{*}$. Phần tử nhỏ nhất của nó là $\hat{1}$, nên điều kiện $a > \hat{0}$ trong $L^{*}$ nói rằng $a < \hat{1}$ trong $L$. Phép hội trong $L^{*}$ là phép giao trong $L$. Theo @eq:mfl-dual-mu, $\mu_{L^{*}}(\hat{1}, x) = \mu_L(x, \hat{1})$. Vậy @eq:mfl-weisner cho $L^{*}$ và $z = w$ chính là @eq:mfl-weisner-dual.
:::

Chứng minh cho thấy điều gì xảy ra. Trong các tọa độ của dạng đối ngẫu của @prop:mfl-idempotents, cho $A^{\vee}(L)$, phần tử $f_{\hat{0}}$ chỉ khác $0$ tại tọa độ $\hat{0}$, còn mỗi $a \ne \hat{0}$ bằng $0$ tại đó. Vậy tích của chúng bằng $0$, và tích đó là tổng trong @eq:mfl-weisner.

## Tính toán bằng định lý

Để tính $\mu(\hat{0}, z)$ với $z > \hat{0}$, chọn một nguyên tử $a \le z$. Trong @eq:mfl-weisner có hạng tử $x = z$, vì $z \vee a = z$, và mọi $x$ khác có $x \vee a = z$ đều nằm ngặt dưới $z$. Vậy

$$ \mu(\hat{0}, z) = - \sum_{x < z \,:\, x \vee a = z} \mu(\hat{0}, x) . $$ {#eq:mfl-weisner-recursion}

Đây là một hệ thức truy hồi giống @eq:mob-recursion, nhưng có ít hạng tử hơn. Hàm `MuWeisner` của `examples/D13/mobiuslat` dùng nó. Hàm này đi qua các phần tử $z$ theo một mở rộng tuyến tính, chọn một nguyên tử $a$ nằm dưới $z$, rồi tính tổng:

```go file=examples/D13/mobiuslat/mobiuslat.go region=weisner
var sum int64
for y := range L.N {
    if y != x && L.Leq[y][x] && L.Join[y][a] == x {
        sum += m[y]
    }
}
m[x] = -sum
```

Ở đây `x` là phần tử $z$ của @eq:mfl-weisner-recursion, và `m[y]` chứa $\mu(\hat{0}, y)$. Các phép thử kiểm tra phần 1 của @thm:mfl-weisner với mỗi $a > \hat{0}$ và mỗi $z$, và phần 2 với mỗi $a < \hat{1}$ và mỗi $w$, trên mọi dàn có nhiều nhất 7 phần tử.

::: example ex:mfl-boolean-weisner (Các tập con)
Cho $n \ge 1$, và lấy dàn Boole $B_n$ gồm các tập con của $[n]$, với nguyên tử $a = \{n\}$. Một tập $x$ thỏa mãn $x \cup \{n\} = [n]$ khi và chỉ khi $x = [n]$ hoặc $x = [n - 1]$. Vậy @eq:mfl-weisner-recursion có một hạng tử:

$$ \mu(\varnothing, [n]) = -\mu(\varnothing, [n - 1]) . $$

Đoạn $[\varnothing, [n - 1]]$ là dàn $B_{n-1}$, và $\mu(\varnothing, \varnothing) = 1$. Bằng quy nạp, $\mu(\varnothing, [n]) = (-1)^n$, như trong @thm:mob-boolean.
:::

::: example ex:mfl-divisor-weisner (Các ước)
Cho $m > 1$, lấy dàn ước $D_m$, và chọn một số nguyên tố $p$ chia hết $m$. Hội là bội chung nhỏ nhất, và điều kiện $x \vee p = m$ trở thành $\operatorname{lcm}(x, p) = m$. Nếu $p^2$ chia hết $m$, thì điều này buộc mỗi số nguyên tố có cùng số mũ trong $x$ và trong $m$, nên $x = m$. Khi đó @eq:mfl-weisner-recursion không có hạng tử nào, và $\mu(1, m) = 0$. Nếu $p^2$ không chia hết $m$, thì $x = m$ hoặc $x = m/p$, và $\mu(1, m) = -\mu(1, m/p)$. Bằng quy nạp, $\mu(1, m) = (-1)^r$ khi $m$ là tích của $r$ số nguyên tố khác nhau, như trong @thm:mob-divisor.
:::

Với dàn phân hoạch $\Pi_4$ và $a = 12$, @eq:mfl-weisner-recursion là tổng có năm hạng tử của @sec:mfl-opening. @exr:mfl-partitions và @exr:mfl-subspaces tìm $\mu$ của $\Pi_n$ và của các không gian con của $\mathbb{F}_p^n$ theo cùng cách đó.

Phần 2 đi từ trên xuống. Trong $N_5$, với các tên của @ex:mfl-pentagon-algebra, lấy $a = b$ và $w = \hat{0}$. Các phần tử $x$ có $x \wedge b = \hat{0}$ là $\hat{0}$, $a$ và $c$, nên @eq:mfl-weisner-dual nói rằng $\mu(\hat{0}, \hat{1}) + \mu(a, \hat{1}) + \mu(c, \hat{1}) = 1 + 0 - 1 = 0$.

::: check chk:mfl-weisner

1. Dùng phần 1 của @thm:mfl-weisner trong $N_5$ với nguyên tử $b$ để tìm $\mu(\hat{0}, \hat{1})$.
2. Dùng @eq:mfl-weisner-recursion trong dàn ước $D_{12}$, lần lượt cho nguyên tử $2$ và cho nguyên tử $3$. Hai cách chọn có cho cùng một giá trị không?
3. Kiểm tra phần 2 của @thm:mfl-weisner trong $N_5$ với $a = c$ và $w = \hat{0}$.
:::
