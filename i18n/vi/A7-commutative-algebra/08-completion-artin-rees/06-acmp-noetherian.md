---
title: "Đầy đủ hóa là Noether"
source: content/A7-commutative-algebra/08-completion-artin-rees/06-acmp-noetherian.md
source_hash: "5e46f3f3"
translator: agent
reviewed_by: ""
---

Vành $\hat{A}$ có thể lớn hơn $A$ rất nhiều: $\mathbb{Z}_p$ và $k[[x]]$ là không đếm được, ngay cả khi $k$ hữu hạn. Dù vậy, các iđêan của nó vẫn hữu hạn sinh khi $A$ là Noether. Chứng minh xét các hạng tử bậc thấp nhất của các phần tử, giống như chứng minh định lý cơ sở trong A4 xét các hạng tử cao nhất.

## Vành phân bậc liên kết

Với một iđêan $\mathfrak{a}$ của một vành $R$, các thương của các lũy thừa liên tiếp tạo thành vành phân bậc
$$ \operatorname{gr}_{\mathfrak{a}}(R) = \bigoplus_{n \ge 0} \mathfrak{a}^n/\mathfrak{a}^{n+1} . $$ {#eq:acmp-graded}
Tích của các lớp của $a \in \mathfrak{a}^m$ và $b \in \mathfrak{a}^n$ là lớp của $ab$ trong $\mathfrak{a}^{m+n}/\mathfrak{a}^{m+n+1}$. Nó không phụ thuộc vào cách chọn $a$ và $b$. Một phần tử $f \in \mathfrak{a}^d$ với $f \notin \mathfrak{a}^{d+1}$ có dạng đầu $\operatorname{in}(f)$, tức lớp của nó ở bậc $d$. Với $R = k[x, y]$ và $\mathfrak{a} = (x, y)$, vành này lại là $k[x, y]$, và $\operatorname{in}(f)$ gồm các hạng tử bậc thấp nhất. Chương 9 nghiên cứu vành này.

::: lemma lem:acmp-graded (Từ vành phân bậc đến vành)
Cho $\mathfrak{a}$ là một iđêan của một vành $R$ sao cho $R$ đầy đủ $\mathfrak{a}$-adic. Nếu $\operatorname{gr}_{\mathfrak{a}}(R)$ là Noether, thì $R$ là Noether.
:::

::: proof
Cho $J \neq 0$ là một iđêan của $R$. Do tính đầy đủ, $\bigcap \mathfrak{a}^n = 0$, nên mỗi $f \in J$ khác không có một dạng đầu. Vì $\operatorname{gr}_{\mathfrak{a}}(R)$ là Noether, iđêan sinh bởi tất cả các dạng này được sinh bởi hữu hạn dạng trong số đó, $\operatorname{in}(f_1), \dots, \operatorname{in}(f_s)$ với $f_i \in J$. Gọi $d_i$ là bậc của $\operatorname{in}(f_i)$, và đặt $\mathfrak{a}^j = R$ với $j < 0$. Ta chứng minh rằng $J = (f_1, \dots, f_s)$.

Trước hết, cho $g \in J \cap \mathfrak{a}^n$. Lớp của $g$ ở bậc $n$ là $0$ hoặc $\operatorname{in}(g)$. Vậy nó là một tổng $\sum c_i \operatorname{in}(f_i)$, trong đó ta có thể lấy $c_i$ có bậc $n - d_i$, với $c_i = 0$ nếu $n < d_i$. Nâng $c_i$ thành $u_i \in \mathfrak{a}^{n - d_i}$, với $u_i = 0$ nếu $n < d_i$, ta được
$$ g - \sum_i u_i f_i \in J \cap \mathfrak{a}^{n+1} . $$ {#eq:acmp-correct}

Bây giờ cho $f \in J$. Bắt đầu với $g_0 = f \in \mathfrak{a}^0$, và áp dụng @eq:acmp-correct cho $n = 0, 1, 2, \dots$. Ta được các $u_{i,n} \in \mathfrak{a}^{n - d_i}$ với $g_{n+1} = g_n - \sum_i u_{i,n} f_i \in \mathfrak{a}^{n+1}$. Vì $R$ đầy đủ, tổng $h_i = \sum_n u_{i,n}$ hội tụ: $h_i$ là phần tử của $R$ thỏa mãn
$$ h_i \equiv \sum_{n < m + d_i} u_{i,n} \pmod{\mathfrak{a}^m} \qquad \text{với mọi } m \ge 0 . $$
Với mỗi $m$, theo modulo $\mathfrak{a}^m$ phần tử $f - \sum_i h_i f_i$ bằng $g_n$ với mọi $n$ đủ lớn, nên nó nằm trong $\mathfrak{a}^m$. Do đó $f - \sum_i h_i f_i \in \bigcap \mathfrak{a}^m = 0$.
:::

::: lean lem:acmp-graded
:::

::: theorem thm:acmp-noetherian (Đầy đủ hóa là Noether)
Cho $A$ là một vành Noether và $I$ là một iđêan của $A$. Khi đó đầy đủ hóa $I$-adic $\hat{A}$ là một vành Noether.
:::

::: proof
Đặt $\mathfrak{a} = I\hat{A}$. Theo @prop:acmp-complete, $\hat{A}$ đầy đủ $\mathfrak{a}$-adic, và $\hat{A}/\mathfrak{a}^n \cong A/I^n$ với mọi $n$. Các đẳng cấu này tương thích, nên $\mathfrak{a}^n/\mathfrak{a}^{n+1} \cong I^n/I^{n+1}$, và $\operatorname{gr}_{\mathfrak{a}}(\hat{A}) \cong \operatorname{gr}_I(A)$. Giả sử $I = (a_1, \dots, a_s)$. Các lớp của các $a_i$ trong $I/I^2$ sinh ra $\operatorname{gr}_I(A)$ như một đại số trên $A/I$. Vậy $\operatorname{gr}_I(A)$ là một thương của $(A/I)[x_1, \dots, x_s]$. Vành này là Noether theo định lý cơ sở Hilbert (A4, @thm:noeth-hilbert-basis, @cor:noeth-polynomials). Bây giờ áp dụng @lem:acmp-graded cho $R = \hat{A}$.
:::

::: lean thm:acmp-noetherian
:::

::: corollary cor:acmp-power-series (Vành chuỗi lũy thừa là Noether)
Nếu $A$ là một vành Noether, thì $A[[x_1, \dots, x_n]]$ là Noether. Đặc biệt, $k[[x_1, \dots, x_n]]$ là Noether với mọi trường $k$, và vành $\mathbb{Z}_p$ các số nguyên $p$-adic là Noether.
:::

::: proof
Theo @prop:acmp-power-series, vành $A[[x_1, \dots, x_n]]$ là một đầy đủ hóa của $A[x_1, \dots, x_n]$, vốn là Noether theo A4, @cor:noeth-polynomials. Vành $\mathbb{Z}_p$ là đầy đủ hóa của $\mathbb{Z}$ theo $(p)$.
:::

::: lean cor:acmp-power-series
:::

Mọi đầy đủ hóa của một vành Noether là một thương của một vành chuỗi lũy thừa. Giả sử $I = (a_1, \dots, a_s)$. Ánh xạ $A[x_1, \dots, x_s] \to A$ với $x_i \mapsto a_i$ là toàn ánh. Nó biến $A$ thành một môđun hữu hạn sinh trên $A[x_1, \dots, x_s]$, và $(x_1, \dots, x_s)^n A = I^n$. Theo phần 1 của @thm:acmp-exact, ánh xạ đầy đủ hóa $A[[x_1, \dots, x_s]] \to \hat{A}$ là toàn ánh. Vậy các phần tử của $\hat{A}$ là các chuỗi lũy thừa theo $a_1, \dots, a_s$ với hệ số trong $A$. Với $A = \mathbb{Z}$ và $I = (p)$, điều này cho $\mathbb{Z}_p \cong \mathbb{Z}[[x]]/(x - p)$ (@exr:acmp-zp-power-series).

::: example ex:acmp-graded-z5 (Hai vành có vành phân bậc giống nhau)
Với $R = \mathbb{Z}_5$ và $\mathfrak{a} = (5)$, vành $\operatorname{gr}_{\mathfrak{a}}(R)$ là $\mathbb{F}_5[x]$, trong đó $x$ là lớp của $5$ trong $\mathfrak{a}/\mathfrak{a}^2$. Vành $\mathbb{F}_5[[x]]$ với $\mathfrak{a} = (x)$ có cùng vành phân bậc. Trong cả hai vành, mỗi phần tử là một dãy chữ số lấy từ $\mathbb{F}_5$, và chỉ có các số nhớ trong $\mathbb{Z}_5$ phân biệt chúng. Trong $\mathbb{Z}_5$ ta có $5 \cdot 1 \neq 0$, còn $5 \cdot 1 = 0$ trong $\mathbb{F}_5[[x]]$. Một iđêan của $\mathbb{F}_5[x]$ sinh bởi các phần tử thuần nhất là $0$ hoặc $(x^d)$. Theo chứng minh của @lem:acmp-graded, một iđêan khác không của $\mathbb{Z}_5$ có dạng $(f)$, trong đó $\operatorname{in}(f)$ có bậc $d$ nào đó. Khi đó $f = 5^du$ với $5 \nmid u$, nên $u$ khả nghịch và iđêan đó là $(5^d)$. Tương tự, mọi iđêan khác không của $\mathbb{F}_5[[x]]$ đều là $(x^d)$.
:::

::: check chk:acmp-noetherian
1. Tìm $\operatorname{in}(f)$ với $f = 50$ trong $\mathbb{Z}$ và $\mathfrak{a} = (5)$, và với $f = y^2 - x^2 - x^3$ trong $k[x, y]$ và $\mathfrak{a} = (x, y)$.
2. Chứng minh rằng $\operatorname{in}(f)\operatorname{in}(g)$ có thể bằng $0$ với $f$ và $g$ khác không. Dùng $A = k[x]/(x^2)$ và $\mathfrak{a} = (x)$.
3. Đầy đủ hóa của $k[x, y]/(xy)$ theo $(x, y)$ có là Noether không? Nó có là miền nguyên không?
:::
