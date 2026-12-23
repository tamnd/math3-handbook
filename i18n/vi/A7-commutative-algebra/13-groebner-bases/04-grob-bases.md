---
title: "Cơ sở Gröbner"
source: content/A7-commutative-algebra/13-groebner-bases/04-grob-bases.md
source_hash: "c61fe8ec"
translator: agent
reviewed_by: ""
---

Phép chia cho $xy - 1$ và $y^2 - 1$ bỏ sót $x - y$, vì $x$ không phải là bội của $xy$ hay $y^2$. Ta cần các phần tử sinh không bỏ sót đơn thức cao nhất nào.

::: definition def:grob-basis (Cơ sở Gröbner)
Cố định một thứ tự đơn thức, và cho $I$ là một iđêan của $P$. Một **cơ sở Gröbner** của $I$ là một tập hữu hạn $G$ các phần tử khác không của $I$ mà các đơn thức cao nhất của chúng sinh ra $\operatorname{in}(I)$.
:::

::: lean def:grob-basis
:::

Theo A4, @lem:noeth-monomial-membership, điều kiện này nói rằng với mọi $f \in I$ khác không, có một $\mathrm{LM}(g)$ với $g \in G$ chia hết $\mathrm{LM}(f)$. Tập rỗng là cơ sở Gröbner của $(0)$, và $\{1\}$ là một cơ sở Gröbner của $P$. Một iđêan chính khác không $(g)$ có cơ sở Gröbner $\{g\}$, vì $\mathrm{LM}(hg) = \mathrm{LM}(h)\,\mathrm{LM}(g)$. Tập $\{xy - 1, y^2 - 1\}$ không phải là một cơ sở Gröbner của iđêan mà nó sinh ra. Định nghĩa này phụ thuộc vào thứ tự.

::: proposition prop:grob-exists (Mọi iđêan có một cơ sở Gröbner)
Cố định một thứ tự đơn thức, và cho $I$ là một iđêan của $P$.

1. Iđêan $I$ có một cơ sở Gröbner.
2. Mọi cơ sở Gröbner của $I$ sinh ra $I$.
:::

::: proof
*Phần 1.* Nếu $I = (0)$, lấy tập rỗng. Nếu không, áp dụng bổ đề Dickson (A4, @thm:noeth-dickson) cho tập các đơn thức $\mathrm{LM}(f)$ với $f \in I$ khác không. Hữu hạn đơn thức trong số đó, $\mathrm{LM}(g_1), \dots, \mathrm{LM}(g_s)$ với $g_i \in I$, sinh ra $\operatorname{in}(I)$.

*Phần 2.* Cho $f \in I$, và chia $f$ cho các phần tử của cơ sở Gröbner $G$, với phần dư $r$. Khi đó $r = f - \sum_i q_i g_i$ nằm trong $I$. Nếu $r \ne 0$, thì $\mathrm{LM}(r) \in \operatorname{in}(I)$ chia hết cho một $\mathrm{LM}(g_i)$ nào đó, trái với tính chất 1 của @thm:grob-division. Vậy $r = 0$, và $f$ nằm trong iđêan sinh bởi $G$.
:::

::: lean prop:grob-exists
:::

A4 dùng lập luận này với thứ tự lex để chứng minh định lý cơ sở Hilbert (@prop:noeth-leading-terms). Nó không cho phương pháp nào để tìm $G$, vì $\operatorname{in}(I)$ liên quan đến mọi phần tử của $I$.

::: proposition prop:grob-unique-remainder (Phần dư là duy nhất)
Cố định một thứ tự đơn thức. Cho $G$ là một cơ sở Gröbner của một iđêan $I$, và cho $f \in P$.

1. Có đúng một $r \in P$ sao cho $f - r \in I$ và không hạng tử nào của $r$ nằm trong $\operatorname{in}(I)$.
2. Đa thức $r$ này là phần dư của $f$ khi chia cho $G$, với các phần tử của $G$ theo thứ tự bất kỳ.
:::

::: proof
Chia $f$ cho $G$, với phần dư $r$. Khi đó $f - r \in I$ theo @eq:grob-division. Không hạng tử nào của $r$ chia hết cho một $\mathrm{LM}(g)$ với $g \in G$. Các đơn thức này sinh ra $\operatorname{in}(I)$, nên không hạng tử nào của $r$ nằm trong $\operatorname{in}(I)$. Điều này chứng minh sự tồn tại.

Giả sử $r'$ cũng có hai tính chất ấy. Khi đó $r - r' = (f - r') - (f - r)$ nằm trong $I$. Nếu nó khác $0$, đơn thức cao nhất của nó nằm trong $\operatorname{in}(I)$. Nhưng đơn thức này xuất hiện trong $r$ hoặc trong $r'$, mâu thuẫn. Vậy $r = r'$. Điều này chứng minh phần 1. Phần dư có hai tính chất ấy với mọi thứ tự của $G$, và điều đó chứng minh phần 2.
:::

::: lean prop:grob-unique-remainder
:::

Phần 1 không nhắc đến $G$. Vậy $r$ chỉ phụ thuộc vào $f$, $I$ và thứ tự đơn thức, và ta gọi nó là *phần dư của $f$ modulo $I$*.

::: corollary cor:grob-membership (Tính thuộc iđêan)
Cho $G$ là một cơ sở Gröbner của $I$, và cho $f, f' \in P$. Khi đó $f \in I$ đúng khi phần dư của nó khi chia cho $G$ bằng $0$. Tổng quát hơn, $f - f' \in I$ đúng khi $f$ và $f'$ có cùng phần dư.
:::

::: proof
Cho $r, r'$ là hai phần dư. Nếu $r = r'$, thì $f - f' = (f - r) - (f' - r')$ nằm trong $I$. Nếu $f - f' \in I$, thì $f - r'$ cũng nằm trong $I$, nên $r'$ có cả hai tính chất của phần dư của $f$, và $r' = r$. Với $f' = 0$ ta có $r' = 0$, và đó là khẳng định thứ nhất.
:::

::: lean cor:grob-membership
:::

## Một cầu thang

Cho $I = (x^3 - y^2,\ xy^2 - x)$ trong $k[x, y]$ với grlex. Đẳng thức
$$ x^2(xy^2 - x) - (y^2 - 1)(x^3 - y^2) = y^4 - y^2 $$ {#eq:grob-staircase}
cho một phần tử có đơn thức cao nhất $y^4$ không phải là bội của $x^3$ hay $xy^2$. @sec:grob-buchberger sẽ cho thấy rằng $x^3 - y^2$, $xy^2 - x$, $y^4 - y^2$ tạo thành một cơ sở Gröbner. Vậy $\operatorname{in}(I) = (x^3, xy^2, y^4)$. @fig:grob-staircase vẽ các đơn thức của $\operatorname{in}(I)$ thành một miền có biên là một cầu thang. Một phần dư modulo $I$ là một tổ hợp của tám đơn thức nằm dưới cầu thang, đó là $1, y, y^2, y^3, x, xy, x^2, x^2y$.

::: figure fig:grob-staircase {fig=a7-grob-staircase width=0.6}
Điểm $(a, b)$ ứng với $x^a y^b$. Miền tô đậm chứa các đơn thức của $\operatorname{in}(I) = (x^3, xy^2, y^4)$. Các điểm đặc ở các góc của nó là các đơn thức cao nhất của ba phần tử. Tám điểm rỗng là các đơn thức nằm ngoài $\operatorname{in}(I)$.
:::

Chẳng hạn, phép chia biến $x^4$ thành $xy^2$ rồi thành $x$, và nó biến $y^5$ thành $y^3$. Vậy phần dư của $x^4 + y^5$ là $x + y^3$, và $x^4 + y^5$ không nằm trong $I$.

::: check chk:grob-bases
1. Tập $\{x - y,\ x - z\}$ có phải là một cơ sở Gröbner của iđêan mà nó sinh ra, theo lex, hay không?
2. Cho $G$ là một cơ sở Gröbner của $I$, và cho $g \in I$ khác không. Tập $G \cup \{g\}$ có phải là một cơ sở Gröbner của $I$ hay không?
3. Dùng cầu thang để quyết định $x^3y^2 - y^2$ có nằm trong $I = (x^3 - y^2, xy^2 - x)$ hay không.
:::
