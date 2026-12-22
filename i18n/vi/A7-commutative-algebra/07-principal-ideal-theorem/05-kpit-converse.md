---
title: "Định lý đảo"
source: content/A7-commutative-algebra/07-principal-ideal-theorem/05-kpit-converse.md
source_hash: "95f2f0dd"
translator: agent
reviewed_by: ""
---

Định lý độ cao chặn độ cao của một iđêan nguyên tố bởi số phần tử sinh của một iđêan mà nó tối tiểu trên đó. Chặn này đạt được với một iđêan nào đó.

::: theorem thm:kpit-converse (Định lý đảo của định lý độ cao)
Cho $A$ là một vành Noether và $\mathfrak{p}$ là một iđêan nguyên tố có độ cao $n$.

1. Có $x_1, \dots, x_n \in \mathfrak{p}$ sao cho $\mathfrak{p}$ là tối tiểu trên $(x_1, \dots, x_n)$. Có thể chọn chúng sao cho với mỗi $i \le n$, mọi iđêan nguyên tố tối tiểu trên $(x_1, \dots, x_i)$ đều có độ cao $i$.
2. Nếu $(A, \mathfrak{m})$ là vành địa phương có chiều $d$, thì có $x_1, \dots, x_d \in \mathfrak{m}$ với $\operatorname{rad}(x_1, \dots, x_d) = \mathfrak{m}$.
:::

::: proof
1. Đặt $I_i = (x_1, \dots, x_i)$, với $I_0 = (0)$. Ta lần lượt chọn $x_1, \dots, x_n$ sao cho mọi iđêan nguyên tố tối tiểu trên $I_i$ đều có độ cao $i$. Với $i = 0$, đó là các iđêan nguyên tố tối tiểu của $A$, có độ cao $0$. Cho $1 \le i \le n$, và cho $\mathfrak{q}_1, \dots, \mathfrak{q}_s$ là các iđêan nguyên tố tối tiểu trên $I_{i - 1}$. Theo @thm:prsp-components chúng chỉ có hữu hạn. Mỗi iđêan có độ cao $i - 1 < n$, nên $\mathfrak{p} \not\subseteq \mathfrak{q}_j$. Theo @prop:kpit-avoidance có $x_i \in \mathfrak{p}$ nằm ngoài mọi $\mathfrak{q}_j$.

Cho $\mathfrak{q}$ là tối tiểu trên $I_i$. Nó chứa $I_{i - 1}$, nên theo @prop:prsp-minimal-exist nó chứa một $\mathfrak{q}_j$ nào đó. Nó cũng chứa $x_i$, nên $\mathfrak{q} \neq \mathfrak{q}_j$ và $\operatorname{ht}(\mathfrak{q}) \ge \operatorname{ht}(\mathfrak{q}_j) + 1 = i$. Theo @thm:kpit-height, $\operatorname{ht}(\mathfrak{q}) \le i$.

Cuối cùng $I_n \subseteq \mathfrak{p}$, nên $\mathfrak{p}$ chứa một iđêan nguyên tố $\mathfrak{q}$ tối tiểu trên $I_n$, có độ cao $n$. Nếu $\mathfrak{q} \neq \mathfrak{p}$ thì $\operatorname{ht}(\mathfrak{p}) \ge n + 1$. Vậy $\mathfrak{p} = \mathfrak{q}$ là tối tiểu trên $I_n$.
2. Theo @cor:kpit-local-finite, $d = \operatorname{ht}(\mathfrak{m})$ hữu hạn. Áp dụng phần 1 cho $\mathfrak{m}$. Mọi iđêan nguyên tố đều nằm trong $\mathfrak{m}$, nên $\mathfrak{m}$ là iđêan nguyên tố duy nhất chứa $(x_1, \dots, x_d)$, và căn của iđêan đó là $\mathfrak{m}$.
:::

::: lean thm:kpit-converse
:::

Chứng minh chọn từng $x_i$ bằng tính tránh nguyên tố, như @fig:kpit-converse minh họa. Phần 1 không nói rằng $\mathfrak{p}$ là căn của $(x_1, \dots, x_n)$. Có thể còn những iđêan nguyên tố khác cũng tối tiểu trên iđêan đó, như với đường bậc ba xoắn trong @sec:kpit-examples. Các phần tử của phần 2 lập thành một hệ tham số, một khái niệm mà Chương 9 nghiên cứu.

::: figure fig:kpit-converse {fig=a7-kpit-converse width=0.9}
Chọn từng phần tử sinh một trong $k[x, y, z]$ cho $\mathfrak{p} = (x, y, z)$, có độ cao $3$. Phần tử thứ nhất $x_1 = x$ xác định một mặt phẳng. Phần tử thứ hai, $x_2 = y$, tránh iđêan nguyên tố tối tiểu $(x)$ và xác định một đường thẳng. Phần tử thứ ba, $x_3 = z$, tránh $(x, y)$ và chỉ còn lại gốc tọa độ.
:::

Cùng với @thm:kpit-height, định lý này mô tả độ cao mà không cần đến xích. Trong một vành Noether, độ cao của một iđêan nguyên tố $\mathfrak{p}$ là số $n$ nhỏ nhất sao cho $\mathfrak{p}$ là tối tiểu trên một iđêan có $n$ phần tử sinh.

::: check chk:kpit-converse
1. Trong $k[x, y]$, iđêan nguyên tố $(x, y)$ có độ cao $2$. Cách chọn $x_1 = x$, $x_2 = x + y^2$ có hợp lệ trong chứng minh không?
2. Có thể chọn $x_2 = x^2$ sau $x_1 = x$ trong chứng minh cho $\mathfrak{p} = (x, y)$ không? Vì sao không?
:::
