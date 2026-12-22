---
title: "Định lý độ cao"
source: content/A7-commutative-algebra/07-principal-ideal-theorem/04-kpit-height.md
source_hash: "df093d96"
translator: agent
reviewed_by: ""
---

Mỗi phương trình thêm vào hạ số chiều xuống thêm nhiều nhất là một. **Định lý độ cao Krull** phát biểu chính xác điều này.

::: theorem thm:kpit-height (Định lý độ cao Krull)
Cho $A$ là một vành Noether, $I = (x_1, \dots, x_n)$, và $\mathfrak{p}$ là một iđêan nguyên tố tối tiểu trên $I$. Khi đó $\operatorname{ht}(\mathfrak{p}) \le n$. Đặc biệt $\operatorname{ht}(I) \le n$ khi $I \neq A$.
:::

::: proof
Quy nạp theo $n$. Với $n = 0$, iđêan nguyên tố $\mathfrak{p}$ là tối tiểu, có độ cao $0$, và trường hợp $n = 1$ là @thm:kpit-principal. Cho $n \ge 2$. Như trong chứng minh đó, ta có thể thay $A$ bởi $A_{\mathfrak{p}}$ và giả sử $A$ là vành địa phương với iđêan tối đại $\mathfrak{p}$. Khi đó $\mathfrak{p}$ là iđêan nguyên tố duy nhất chứa $I$.

*Một iđêan nguyên tố ngay dưới $\mathfrak{p}$.* Cho $\mathfrak{q} \subsetneq \mathfrak{p}$ là một iđêan nguyên tố sao cho không có iđêan nguyên tố nào nằm ngặt giữa chúng. Ta chứng tỏ $\operatorname{ht}(\mathfrak{q}) \le n - 1$. Như vậy là đủ. Thật vậy, cho $\mathfrak{p}_0 \subsetneq \dots \subsetneq \mathfrak{p}_s = \mathfrak{p}$ là một xích với $s \ge 1$. Các iđêan nguyên tố $\mathfrak{q}$ với $\mathfrak{p}_{s - 1} \subseteq \mathfrak{q} \subsetneq \mathfrak{p}$ lập thành một tập khác rỗng, và tập này có phần tử tối đại vì $A$ là Noether. Không có gì nằm ngặt giữa phần tử đó và $\mathfrak{p}$, và độ cao của nó ít nhất là $s - 1$. Vậy $s - 1 \le n - 1$.

*Đổi phần tử sinh.* Vì $\mathfrak{p}$ là tối tiểu trên $I$, có một phần tử sinh nằm ngoài $\mathfrak{q}$, chẳng hạn $x_n$. Iđêan nguyên tố duy nhất chứa $\mathfrak{q} + (x_n)$ là $\mathfrak{p}$, nên $\operatorname{rad}(\mathfrak{q} + (x_n)) = \mathfrak{p}$. Theo @prop:nart-radical-power, có $r \ge 1$ với $\mathfrak{p}^r \subseteq \mathfrak{q} + (x_n)$. Vậy với $i < n$,
$$ x_i^r = y_i + a_i x_n , \qquad y_i \in \mathfrak{q} , \ a_i \in A . $$ {#eq:kpit-change}
Đặt $J = (y_1, \dots, y_{n - 1}) \subseteq \mathfrak{q}$. Một iđêan nguyên tố chứa $J$ và $x_n$ thì chứa mọi $x_i^r$, do đó chứa $I$, do đó bằng $\mathfrak{p}$.

*Quy nạp.* Vì thế trong $A/J$, iđêan nguyên tố $\mathfrak{p}/J$ là tối tiểu trên iđêan chính sinh bởi lớp của $x_n$. Theo @thm:kpit-principal nó có độ cao không quá $1$. Nó chứa ngặt $\mathfrak{q}/J$, nên $\mathfrak{q}/J$ có độ cao $0$, nghĩa là $\mathfrak{q}$ là tối tiểu trên $J$. Vì $J$ có $n - 1$ phần tử sinh, giả thiết quy nạp cho $\operatorname{ht}(\mathfrak{q}) \le n - 1$.
:::

::: lean thm:kpit-height
:::

Mẹo của @eq:kpit-change đổi $x_1, \dots, x_{n - 1}$ lấy các phần tử $y_i$ của $\mathfrak{q}$, trong khi $\mathfrak{p}$ vẫn là iđêan nguyên tố duy nhất chứa $(y_1, \dots, y_{n - 1}, x_n)$. Chẳng hạn, cho $A = k[x, y]_{(x, y)}$, $\mathfrak{p} = (x, y)$ và $\mathfrak{q} = (y^2 - x^3)$, một iđêan nguyên tố ngay dưới $\mathfrak{p}$, với các phần tử sinh $x_1 = y$ và $x_2 = x$. Khi đó $x \notin \mathfrak{q}$, và $y^2 = (y^2 - x^3) + x^2 \cdot x$ chính là @eq:kpit-change với $r = 2$. Vậy $y_1 = y^2 - x^3$, và $\mathfrak{q}$ là tối tiểu trên phần tử duy nhất này. Do đó $\operatorname{ht}(\mathfrak{q}) \le 1$ và $\operatorname{ht}(\mathfrak{p}) \le 2$.

@fig:kpit-cutting minh họa ý nghĩa hình học. Trên một trường đóng đại số, mỗi phương trình hạ chiều của một thành phần xuống nhiều nhất là một.

::: figure fig:kpit-cutting {fig=a7-kpit-cutting width=0.9}
Cắt một vật thể bằng các phương trình. Trong (a) là một khối đặc trong $\mathbb{R}^3$, có chiều $3$. Trong (b), phương trình $z = x^2 + y^2$ cắt nó thành một mặt, và trong (c), phương trình thứ hai $z = 1$ cắt mặt đó thành một đường tròn. Theo @thm:kpit-height, mọi iđêan nguyên tố tối tiểu trên $n$ phần tử có độ cao không quá $n$.
:::

## Vành địa phương có chiều hữu hạn

Cho $(A, \mathfrak{m}, k)$ là một vành địa phương Noether. Mọi xích iđêan nguyên tố đều kéo dài được để kết thúc tại $\mathfrak{m}$, nên $\dim A = \operatorname{ht}(\mathfrak{m})$. Theo A6, @prop:jrad-minimal-generators, số phần tử sinh ít nhất của $\mathfrak{m}$ là $\dim_k \mathfrak{m}/\mathfrak{m}^2$.

::: corollary cor:kpit-local-finite (Vành địa phương có chiều hữu hạn)
1. Một vành địa phương Noether $(A, \mathfrak{m}, k)$ thỏa mãn
$$ \dim A \le \dim_k \mathfrak{m}/\mathfrak{m}^2 < \infty . $$ {#eq:kpit-embedding-bound}
2. Mọi iđêan nguyên tố $\mathfrak{p}$ của một vành Noether có độ cao hữu hạn, không quá số phần tử sinh của $\mathfrak{p}$.
:::

::: lean cor:kpit-local-finite
:::

Chứng minh là @exr:kpit-local-finite. Điều này thực hiện một lời hứa của Chương 1. Bản thân chiều của một vành Noether vẫn có thể vô hạn, như ví dụ của Nagata trong @sec:kpit-examples cho thấy. Với $k[x, y]$ địa phương hóa tại $(x, y)$, cả hai vế của @eq:kpit-embedding-bound đều bằng $2$. Với điểm lùi $A = k[x, y]_{(x, y)}/(y^2 - x^3)$, vế trái bằng $1$ còn vế phải bằng $2$, vì $y^2 - x^3 \in \mathfrak{m}^2$. Chương 11 nghiên cứu các vành địa phương có đẳng thức, tức các vành địa phương chính quy.

::: check chk:kpit-height
1. Cho $\mathfrak{p}$ là một iđêan nguyên tố của $k[x_1, \dots, x_5]$ tối tiểu trên $(f, g)$. Độ cao của $\mathfrak{p}$ có thể là những giá trị nào?
2. Trong chứng minh, vì sao có một phần tử sinh $x_i$ nằm ngoài $\mathfrak{q}$?
:::
