---
title: "Vành định giá"
source: content/A7-commutative-algebra/10-valuations-dedekind/02-dede-valuation.md
source_hash: "a86cf602"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{Q}$, cố định một số nguyên tố $p$. Mỗi phân số khác không viết được thành $p^n a/b$ với $p \nmid a$ và $p \nmid b$. Với $n \ge 0$, nó nằm trong $\mathbb{Z}_{(p)}$, còn với $n \le 0$ thì nghịch đảo của nó nằm trong đó. Tính chất này xác định một lớp vành.

::: definition def:dede-valuation-ring (Vành định giá)
Cho $K$ là một trường. Một vành con $V$ của $K$ là một **vành định giá** của $K$ khi với mỗi $\alpha \in K$ khác không, ít nhất một trong hai phần tử $\alpha$, $\alpha^{-1}$ nằm trong $V$.
:::

::: lean def:dede-valuation-ring
:::

Khi đó $K$ là trường các thương của $V$, vì $\alpha = \alpha/1$ hoặc $\alpha = 1/\alpha^{-1}$. Vì vậy ta nói một miền nguyên là vành định giá khi nó là một vành định giá của trường các thương của nó. Trường $K$ là một vành định giá của chính nó. Vành $\mathbb{Z}$ thì không phải, vì nó không chứa $2/3$ và cũng không chứa $3/2$.

::: proposition prop:dede-valuation-local (Các tính chất đầu tiên)
Cho $V$ là một vành định giá của $K$.

1. Với các iđêan $I$ và $J$ của $V$, ta có $I \subseteq J$ hoặc $J \subseteq I$.
2. Vành $V$ là một vành địa phương.
3. Mọi iđêan hữu hạn sinh của $V$ là iđêan chính.
4. Vành $V$ đóng nguyên.
:::

::: proof
1. Giả sử $I \not\subseteq J$, và lấy $a \in I$ với $a \notin J$. Cho $b \in J$ khác không. Nếu $a/b \in V$, thì $a = (a/b)b \in J$, điều này sai. Vậy $b/a \in V$, và $b = (b/a)a \in I$. Do đó $J \subseteq I$.
2. Vành $V$ khác vành không, nên nó có một iđêan tối đại. Trong hai iđêan tối đại, theo phần 1, có một iđêan chứa iđêan kia, nên chúng bằng nhau.
3. Theo phần 1, trong các iđêan sinh bởi từng phần tử sinh đã cho có một iđêan lớn nhất. Nó chứa mọi phần tử sinh.
4. Cho $\alpha \in K$ thỏa $\alpha^n + c_1\alpha^{n-1} + \dots + c_n = 0$ với $c_i \in V$ và $n \ge 1$. Nếu $\alpha \notin V$, thì $\alpha^{-1} \in V$. Nhân đẳng thức với $\alpha^{-(n-1)}$, ta được $\alpha = -(c_1 + c_2\alpha^{-1} + \dots + c_n\alpha^{-(n-1)}) \in V$, mâu thuẫn.
:::

::: lean prop:dede-valuation-local
:::

## Định giá

Trong trường hợp tổng quát, số mũ $n$ của $p^n a/b$ trở thành một phần tử của một nhóm có thứ tự. Một *nhóm abel sắp thứ tự* là một nhóm abel $\Gamma$ cùng một thứ tự toàn phần sao cho $\gamma \le \delta$ kéo theo $\gamma + \varepsilon \le \delta + \varepsilon$. Các ví dụ là $\mathbb{Z}$, $\mathbb{Q}$ và $\mathbb{R}$, cùng $\mathbb{Z}^2$ với thứ tự từ điển: $(i, j) < (i', j')$ khi $i < i'$, hoặc khi $i = i'$ và $j < j'$. Trong một nhóm như vậy, $n\gamma = 0$ với $n \ge 1$ buộc $\gamma = 0$, vì $\gamma > 0$ cho $n\gamma > 0$.

::: definition def:dede-valuation (Định giá, nhóm giá trị)
Cho $K$ là một trường và $\Gamma$ là một nhóm abel sắp thứ tự. Một định giá trên $K$ nhận giá trị trong $\Gamma$ là một ánh xạ $v \colon K^\times \to \Gamma$ sao cho với mọi $\alpha, \beta \in K^\times$

1. $v(\alpha\beta) = v(\alpha) + v(\beta)$;
2. $v(\alpha + \beta) \ge \min(v(\alpha), v(\beta))$ nếu $\alpha + \beta \ne 0$.

Nhóm con $v(K^\times)$ của $\Gamma$ là **nhóm giá trị** của $v$. Một **định giá rời rạc** là một định giá có nhóm giá trị $\mathbb{Z}$. Ta đặt $v(0) = \infty$, lớn hơn mọi phần tử của $\Gamma$.
:::

::: lean def:dede-valuation
:::

Ta có $v(1) = 0$ và $2v(-1) = v(1) = 0$, nên $v(-1) = 0$ và $v(-\alpha) = v(\alpha)$. Trong quy tắc 2, đẳng thức xảy ra khi hai giá trị khác nhau:
$$ v(\alpha) < v(\beta) \implies v(\alpha + \beta) = v(\alpha) . $$ {#eq:dede-min}
Thật vậy, $\alpha = (\alpha + \beta) - \beta$ cho $v(\alpha) \ge \min(v(\alpha + \beta), v(\beta))$. Vì $v(\beta) > v(\alpha)$, giá trị nhỏ nhất này là $v(\alpha + \beta)$, nên $v(\alpha) \ge v(\alpha + \beta) \ge v(\alpha)$.

Sau đây là ba ví dụ. Định giá $p$-adic $v_p(p^n a/b) = n$ trên $\mathbb{Q}$ là rời rạc. Trên $k(x)$, cấp triệt tiêu tại $0$ là rời rạc, với $v(x^n f/g) = n$ khi $f(0) \ne 0$ và $g(0) \ne 0$. Trên mọi trường, *định giá tầm thường* có $v(\alpha) = 0$ với mọi $\alpha \ne 0$, và có nhóm giá trị $0$.

Mệnh đề tiếp theo nói rằng vành định giá và định giá là cùng một thứ. @fig:dede-valuation cho thấy điều này với $\mathbb{Z}_{(p)}$.

::: figure fig:dede-valuation {fig=a7-dede-valuation width=0.85}
Định giá $2$-adic trên $\mathbb{Q}$. Mỗi số đứng trên giá trị của nó trong nhóm giá trị $\mathbb{Z}$. Các điểm tô đặc, có giá trị ít nhất là $0$, thuộc về vành định giá $\mathbb{Z}_{(2)}$. Điểm $0$ được khoanh mang các phần tử khả nghịch, và các điểm rỗng thuộc về các số nằm ngoài vành.
:::

::: proposition prop:dede-value-group (Vành định giá đến từ định giá)
1. Cho $v$ là một định giá trên $K$. Khi đó $V = \{\alpha \in K : v(\alpha) \ge 0\}$ là một vành định giá của $K$. Các phần tử khả nghịch của nó là các $\alpha$ với $v(\alpha) = 0$, và iđêan tối đại của nó là $\{\alpha : v(\alpha) > 0\}$.
2. Cho $V$ là một vành định giá của $K$. Sắp thứ tự nhóm $K^\times/V^\times$ bằng cách đặt $\alpha V^\times \le \beta V^\times$ khi $\beta/\alpha \in V$. Đây là một nhóm abel sắp thứ tự, và $K^\times \to K^\times/V^\times$ là một định giá có vành định giá $V$.
3. Cho $v$ và $v'$ là các định giá trên $K$ có cùng vành định giá. Khi đó có một đẳng cấu các nhóm sắp thứ tự $\varphi \colon v(K^\times) \to v'(K^\times)$ với $v' = \varphi \circ v$ trên $K^\times$.
:::

::: proof
1. Hai quy tắc và $v(-1) = 0$ chỉ ra rằng $V$ là một vành con. Vì $v(\alpha^{-1}) = -v(\alpha)$, một trong hai phần tử $\alpha$, $\alpha^{-1}$ nằm trong $V$, và cả hai cùng nằm trong đó đúng khi $v(\alpha) = 0$. Iđêan tối đại của một vành địa phương là tập các phần tử không khả nghịch của nó.
2. Quan hệ này không phụ thuộc vào các phần tử đại diện. Nó bắc cầu vì $V$ đóng với phép nhân, và phản đối xứng vì nếu $\beta/\alpha$ và $\alpha/\beta$ nằm trong $V$ thì chúng khả nghịch. Nó là toàn phần vì $V$ là một vành định giá, và nó tương thích với phép nhân. Với quy tắc 2, cho $v(\alpha) \le v(\beta)$. Khi đó $(\alpha + \beta)/\alpha = 1 + \beta/\alpha \in V$, nên $v(\alpha + \beta) \ge v(\alpha)$. Các phần tử có giá trị ít nhất là $v(1)$ là các phần tử của $V$.
3. Theo phần 1, cả hai ánh xạ đều có hạt nhân $V^\times$, nên cả hai nhóm giá trị đều là $K^\times/V^\times$ khi xét như nhóm. Trong cả hai, $v(\alpha) \le v(\beta)$ nghĩa là $\beta/\alpha \in V$.
:::

::: lean prop:dede-value-group
:::

Vì vậy ta có thể nói đến nhóm giá trị của $V$. Nó là $0$ đúng khi $V = K$. Ví dụ tiếp theo có một nhóm giá trị không phải là nhóm con của $\mathbb{R}$.

::: example ex:dede-lex (Một định giá có nhóm giá trị $\mathbb{Z}^2$)
Cho $K = k(x, y)$. Với một đa thức khác không $f = \sum c_{ij}x^iy^j$, cho $v(f)$ là cặp $(i, j)$ nhỏ nhất với $c_{ij} \ne 0$ theo thứ tự từ điển trên $\mathbb{Z}^2$. Tích các hạng tử nhỏ nhất của $f$ và $g$ là hạng tử nhỏ nhất của $fg$, nên $v(fg) = v(f) + v(g)$. Một hạng tử của $f + g$ xuất hiện trong $f$ hoặc trong $g$, nên quy tắc 2 đúng. Đặt $v(f/g) = v(f) - v(g)$. Giá trị này không phụ thuộc vào cách viết phân số, và sau khi quy đồng mẫu số hai phân số, quy tắc 2 suy ra từ trường hợp đa thức. Ta có $v(x) = (1, 0)$ và $v(y) = (0, 1)$, nên nhóm giá trị là $\mathbb{Z}^2$.

Cho $V$ là vành định giá này. Mọi giá trị dương đều ít nhất là $(0, 1)$, nên iđêan tối đại là $(y)$. Nhưng $v(x) > nv(y)$ với mọi $n$, nên $x$ chia hết cho mọi lũy thừa của $y$ (@fig:dede-lex). Trong
$$ (x) \subset (x/y) \subset (x/y^2) \subset \cdots $$
mỗi bước đều ngặt, nên $V$ không phải là vành Noether. Cùng với $0$, các phần tử mà giá trị có tọa độ thứ nhất dương tạo thành một iđêan nguyên tố $\mathfrak{p}$, là hợp của xích này, và $0 \subset \mathfrak{p} \subset (y)$. Vậy $\dim V \ge 2$. @exr:dede-lex mô tả $V$ bằng phép thế.
:::

::: figure fig:dede-lex {fig=a7-dede-lex width=0.6}
Nhóm giá trị $\mathbb{Z}^2$ với thứ tự từ điển, trong đó $x$ có giá trị $(1, 0)$ và $y$ có giá trị $(0, 1)$. Các điểm tô đặc trong miền tô bóng là các giá trị ít nhất là $0$: gốc tọa độ, các điểm phía trên nó, và mọi điểm ở bên phải nó. Các điểm rỗng là các giá trị âm. Giá trị của $x$ lớn hơn mọi giá trị của $y, y^2, y^3$ và cứ thế tiếp tục.
:::

## Mọi vành địa phương đều nằm dưới một vành định giá

Cho $B \subseteq C$ là các vành địa phương có iđêan tối đại $\mathfrak{m}_B$ và $\mathfrak{m}_C$. Ta nói rằng $C$ *trội hơn* $B$ khi $\mathfrak{m}_C \cap B = \mathfrak{m}_B$. Để có điều này, chỉ cần $\mathfrak{m}_B \subseteq \mathfrak{m}_C$, vì khi đó $\mathfrak{m}_C \cap B$ là một iđêan thực sự của $B$ chứa $\mathfrak{m}_B$. Chẳng hạn, $\mathbb{Z}_{(p)}$ trội hơn $\mathbb{Z}_{(p)}$, còn $\mathbb{Q}$ thì không.

::: theorem thm:dede-existence (Sự tồn tại của vành định giá)
Cho $K$ là một trường và $A$ là một vành con địa phương của $K$. Khi đó có một vành định giá $V$ của $K$ chứa $A$ và trội hơn nó.
:::

::: proof
Kế hoạch là lấy một vành con địa phương lớn nhất có thể theo quan hệ trội hơn, rồi chỉ ra rằng nó là một vành định giá.

*Một vành tối đại tồn tại.* Cho $S$ là tập các vành con địa phương của $K$ trội hơn $A$, sắp thứ tự theo quan hệ trội hơn. Tập này chứa $A$. Cho $(B_i)$ là một xích khác rỗng trong $S$ với các iđêan tối đại $\mathfrak{m}_i$, và đặt $C = \bigcup B_i$ và $\mathfrak{n} = \bigcup \mathfrak{m}_i$. Khi đó $C$ là một vành con và $\mathfrak{n}$ là một iđêan của $C$, vì hữu hạn phần tử luôn nằm trong một $B_i$ nào đó. Nếu $c \in B_i$ không nằm trong $\mathfrak{n}$, thì $c \notin \mathfrak{m}_i$, nên $c$ khả nghịch trong $B_i$ và trong $C$. Ngoài ra $1 \notin \mathfrak{n}$. Vậy $C$ là vành địa phương có iđêan tối đại $\mathfrak{n}$, và nó trội hơn mọi $B_i$ vì $\mathfrak{m}_i \subseteq \mathfrak{n}$. Theo [[zorns-lemma|bổ đề Zorn]], tập $S$ có một phần tử tối đại $V$, với iđêan tối đại $\mathfrak{m}$.

*Một trong hai iđêan là thực sự.* Cho $\alpha \in K$ khác không. Ta khẳng định rằng $\mathfrak{m}V[\alpha] \ne V[\alpha]$ hoặc $\mathfrak{m}V[\alpha^{-1}] \ne V[\alpha^{-1}]$. Giả sử ngược lại. Khi đó có các đẳng thức
$$ 1 = a_0 + a_1\alpha + \dots + a_r\alpha^r, \qquad 1 = b_0 + b_1\alpha^{-1} + \dots + b_s\alpha^{-s} $$ {#eq:dede-two-equations}
với mọi $a_i, b_j \in \mathfrak{m}$. Lấy $r$ và $s$ nhỏ nhất có thể. Cả hai đều ít nhất là $1$, vì $1 \notin \mathfrak{m}$. Đổi chỗ $\alpha$ và $\alpha^{-1}$ nếu cần, ta có thể giả sử $r \ge s$. Phần tử $1 - b_0$ khả nghịch trong $V$. Vậy đẳng thức thứ hai, nhân với $\alpha^r(1 - b_0)^{-1}$, cho
$$ \alpha^r = c_1\alpha^{r-1} + \dots + c_s\alpha^{r-s}, \qquad c_j = (1 - b_0)^{-1}b_j \in \mathfrak{m} . $$
Thế điều này vào hạng tử $a_r\alpha^r$ của đẳng thức thứ nhất. Kết quả là một đẳng thức cùng dạng với $r$ nhỏ hơn, mâu thuẫn.

*Vành tối đại là một vành định giá.* Đổi chỗ $\alpha$ và $\alpha^{-1}$ nếu cần, cho $\mathfrak{m}V[\alpha] \ne V[\alpha]$. Chọn một iđêan tối đại $\mathfrak{n}$ của $V[\alpha]$ chứa $\mathfrak{m}V[\alpha]$. Khi đó địa phương hóa $V[\alpha]_{\mathfrak{n}} \subseteq K$ là một vành địa phương mà iđêan tối đại chứa $\mathfrak{m}$, nên nó trội hơn $V$. Do tính tối đại, nó bằng $V$. Vậy $\alpha \in V$.
:::

::: lean thm:dede-existence
:::

Nếu $\mathfrak{p}$ là một iđêan nguyên tố của một vành con $A$ bất kỳ của $K$, định lý cho $A_{\mathfrak{p}}$ cho một vành định giá $V \supseteq A$ của $K$ mà iđêan tối đại giao với $A$ theo $\mathfrak{p}$.

::: corollary cor:dede-intersection (Bao đóng nguyên dưới dạng một giao)
Cho $A$ là một vành con của một trường $K$. Bao đóng nguyên của $A$ trong $K$ là giao của tất cả các vành định giá của $K$ chứa $A$.
:::

::: proof
Nếu $\alpha \in K$ nguyên trên $A$ và $V \supseteq A$ là một vành định giá của $K$, thì $\alpha$ nguyên trên $V$, nên $\alpha \in V$ theo @prop:dede-valuation-local. Với chiều ngược lại, cho $\alpha$ không nguyên trên $A$. @exr:dede-intersection tìm được một vành định giá của $K$ chứa $A[\alpha^{-1}]$ và có $\alpha^{-1}$ trong iđêan tối đại của nó. Vành này không chứa $\alpha$.
:::

::: lean cor:dede-intersection
:::

Với $A = \mathbb{Z}$ và $K = \mathbb{Q}$, các vành định giá là $\mathbb{Q}$ và các vành $\mathbb{Z}_{(p)}$. Để thấy điều này, cho $V \ne \mathbb{Q}$ có iđêan tối đại $\mathfrak{m}$. Vành này chứa $\mathbb{Z}$, và $\mathfrak{m} \cap \mathbb{Z}$ là một iđêan nguyên tố. Nó khác $0$, vì nếu không thì mọi số nguyên khác không sẽ khả nghịch trong $V$. Vậy nó là $(p)$ với một số nguyên tố $p$, và $\mathbb{Z}_{(p)} \subseteq V$. Nếu $V$ lớn hơn, nó sẽ chứa một $p^{-n}u$ nào đó với $n \ge 1$ và $u$ khả nghịch trong $\mathbb{Z}_{(p)}$. Khi đó $p^{-1} \in V$, trái với $p \in \mathfrak{m}$. Hệ quả trên khi ấy nói rằng một phân số mà mẫu số không chia hết cho số nguyên tố nào là một số nguyên.

::: check chk:dede-valuation
1. Trong vành định giá của @ex:dede-lex, những phần tử nào trong $y/x$, $x/y$ và $(x + y)/y$ thuộc vành, và những phần tử nào khả nghịch?
2. Tìm $v_2(12/5 + 3/4)$ bằng @eq:dede-min.
3. Vành $\mathbb{Z}_{(2)} \cap \mathbb{Z}_{(3)}$ có phải là một vành định giá của $\mathbb{Q}$ không?
:::
