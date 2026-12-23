---
title: "Cận O(m α(n))"
source: content/D12-algorithms/05-union-find/05-dsu-alpha.md
source_hash: "1f90128d"
translator: agent
reviewed_by: ""
---

Mục này chứng minh định lý năm 1975 của R. E. Tarjan: với hợp theo hạng và nén đường đi, $m$ thao tác tốn $O(m \, \alpha(n))$ [@tarjan1975]. Chứng minh đi theo phương pháp thế năng của Chương 1 (@def:amz-potential, @thm:amz-potential-method), theo dạng của [@cormen2022, Section 19.4]. Nó cho mỗi nút một thế năng đo hạng của nút cha nằm trên hạng của chính nút đó bao xa, trên thang của hàm Ackermann.

Phép phân tích tách mỗi lần hợp thành hai lần tìm và một phép nối, bước làm một gốc thành con của gốc kia. Khi đó các thao tác là MakeSet, Find và Link. Số $n$ các thao tác MakeSet được cố định trước, nên $\alpha(n)$ là một hằng số trong suốt cả dãy. Viết $\alpha$ thay cho $\alpha(n)$, và $\mathrm{rank}(p(x))$ cho hạng của nút cha của $x$.

## Mức và số lần lặp

::: definition def:dsu-level (Mức và số lần lặp)
Cho $x$ là một nút không phải gốc và có $\mathrm{rank}(x) \geq 1$. Mức và số lần lặp của nó là
$$ \mathrm{level}(x) = \max \{ k : A_k(\mathrm{rank}(x)) \le \mathrm{rank}(p(x)) \} , $$
$$ \mathrm{iter}(x) = \max \{ i : A_{\mathrm{level}(x)}^{(i)}(\mathrm{rank}(x)) \le \mathrm{rank}(p(x)) \} . $$
:::

::: lean def:dsu-level
:::

Mức là $k$ lớn nhất sao cho một bước của $A_k$ từ hạng của $x$ vẫn không vượt quá hạng của nút cha. Số lần lặp đếm có bao nhiêu bước của $A_k$ tại mức đó vẫn không vượt quá hạng của nút cha. @fig:dsu-level cho một ví dụ.

::: figure fig:dsu-level {fig=d12-dsu-level width=0.9}
Một nút $x$ hạng 2 và nút cha hạng 20 của nó, trên một đường thẳng các hạng. $A_0(2) = 3$ và $A_1(2) = 5$ không vượt quá 20, nhưng $A_2(2) = 23$ thì vượt, nên mức của $x$ là 1. Hai bước của $A_1$ cho 5 và 11, và bước thứ ba cho 23, nên số lần lặp của $x$ là 2. Với $\alpha = 4$, thế năng của $x$ là $(4 - 1) \cdot 2 - 2 = 4$.
:::

Cả hai giá trị lớn nhất đều tồn tại, và chúng nằm trong các khoảng cố định. Cho $r = \mathrm{rank}(x) \ge 1$ và $R = \mathrm{rank}(p(x))$.

- $0 \le \mathrm{level}(x) < \alpha$. Theo @prop:dsu-rank-properties, $R \geq r + 1 = A_0(r)$, nên $k = 0$ nằm trong tập. Theo @def:dsu-inverse-ackermann và @prop:dsu-ackermann-values, $A_{\alpha}(r) \geq A_{\alpha}(1) \geq n > R$, vì mỗi hạng đều nhỏ hơn $n$. Vì $A_k(r)$ tăng theo $k$, không $k \geq \alpha$ nào nằm trong tập.
- $1 \le \mathrm{iter}(x) \le r$. Cho $\ell = \mathrm{level}(x)$. Khi đó $i = 1$ nằm trong tập, vì $A_{\ell}(r) \le R$. Và $A_{\ell}^{(r+1)}(r) = A_{\ell+1}(r) > R$ theo cách chọn $\ell$. Các hàm lặp tăng theo $i$, nên không $i \geq r + 1$ nào nằm trong tập.

## Thế năng

Cho mỗi nút $x$ thế năng
$$ \phi(x) = \begin{cases} \alpha \cdot \mathrm{rank}(x) & \text{nếu } x \text{ là gốc hoặc } \mathrm{rank}(x) = 0, \\ (\alpha - \mathrm{level}(x)) \, \mathrm{rank}(x) - \mathrm{iter}(x) & \text{ngược lại,} \end{cases} $$
và cho $\Phi$ là tổng các $\phi(x)$ trên mọi nút. Một nút hạng 0 có $\phi(x) = 0$. Một nút $x$ thuộc loại thứ hai có $\alpha - \mathrm{level}(x) \geq 1$ và $\mathrm{iter}(x) \le \mathrm{rank}(x)$, nên
$$ 0 \le \phi(x) \le \alpha \cdot \mathrm{rank}(x) - 1 . $$
Vậy $\Phi \geq 0$. Lúc bắt đầu không có nút nào và $\Phi = 0$, nên $\Phi$ là một thế năng theo nghĩa của @def:amz-potential. Chi phí của một thao tác là 1 với một MakeSet hoặc một phép nối, và là số nút trên đường đi với một lần tìm.

::: lemma lem:dsu-potential-drop (Thế năng của một nút không phải gốc) {lean="none: phát biểu dùng thế năng của một nút dưới phép nén đường đi, mà thư viện này chưa phát biểu"}
Cho $x$ là một nút không phải gốc cả trước và sau một phép nối hoặc một lần tìm. Khi đó $\phi(x)$ không lớn lên. Nếu $\mathrm{rank}(x) \geq 1$ và thao tác làm thay đổi $\mathrm{level}(x)$ hoặc $\mathrm{iter}(x)$, thì $\phi(x)$ nhỏ đi ít nhất 1.
:::

::: proof
Hạng của $x$ giữ cố định theo @prop:dsu-rank-properties. Nếu nó bằng 0, thì $\phi(x) = 0$ cả trước và sau. Cho $r = \mathrm{rank}(x) \geq 1$. Hạng của nút cha của $x$ không nhỏ đi, nên tập trong định nghĩa của $\mathrm{level}(x)$ chỉ có thể lớn lên, và $\mathrm{level}(x)$ chỉ có thể tăng.

Nếu mức giữ nguyên, thì $\mathrm{iter}(x)$ chỉ có thể tăng theo cùng lập luận. Nếu nó tăng, $\phi(x)$ giảm ít nhất 1. Nếu mức tăng ít nhất 1, thì $(\alpha - \mathrm{level}(x)) \, r$ giảm ít nhất $r$. Số lần lặp có thể giảm, nhưng chỉ từ nhiều nhất $r$ xuống ít nhất 1, nên $-\mathrm{iter}(x)$ tăng nhiều nhất $r - 1$. Vậy $\phi(x)$ giảm ít nhất 1.
:::

## Các chi phí khấu hao

Chi phí khấu hao của một thao tác là chi phí của nó cộng với độ thay đổi của $\Phi$. Một MakeSet thêm một gốc hạng 0, nên chi phí khấu hao của nó là 1.

*Một phép nối.* Cho gốc $s$ trở thành con của gốc $r$. Thế năng chỉ có thể thay đổi tại $r$, tại $s$ và tại các con của $r$, vì không nút nào khác thay đổi hạng của nó hay hạng của nút cha của nó. Các con của $r$ thỏa @lem:dsu-potential-drop, nên thế năng của chúng không tăng. Trước phép nối, $\phi(s) = \alpha \cdot \mathrm{rank}(s)$, và sau nó $\phi(s) \le \alpha \cdot \mathrm{rank}(s)$. Hạng của $r$ tăng nhiều nhất 1, nên $\phi(r)$ tăng nhiều nhất $\alpha$. Vậy chi phí khấu hao của một phép nối nhiều nhất là $\alpha + 1$.

*Một lần tìm.* Cho đường đi là $x_0, x_1, \dots, x_{s-1}$, với gốc $x_{s-1}$, nên chi phí là $s$. Gốc giữ thế năng của nó, và các nút ngoài đường đi giữ nút cha và thế năng của chúng. Các nút trên đường đi thỏa @lem:dsu-potential-drop. Ta chỉ ra rằng thế năng của mỗi nút $x$ trên đường đi giảm ít nhất 1, với nhiều nhất $\alpha + 2$ ngoại lệ. Các ngoại lệ là:

1. gốc $x_{s-1}$;
2. nút $x_0$, nếu hạng của nó bằng 0;
3. với mỗi mức $k$ với $0 \le k < \alpha$, nút cuối cùng của đường đi bên dưới gốc có mức $k$.

Hạng tăng dọc theo đường đi, nên chỉ $x_0$ có thể có hạng 0. Lấy một nút $x$ không phải ngoại lệ. Khi đó $x$ không phải gốc, $\mathrm{rank}(x) \geq 1$, và một nút $y$ về sau trên đường đi, không phải gốc, có cùng mức $k = \mathrm{level}(x)$. Cho $i = \mathrm{iter}(x)$. Vì $y$ là $p(x)$ hoặc một tổ tiên của nó, và $A_k$ là tăng,
$$ \mathrm{rank}(p(y)) \geq A_k(\mathrm{rank}(y)) \geq A_k(\mathrm{rank}(p(x))) \geq A_k(A_k^{(i)}(\mathrm{rank}(x))) = A_k^{(i+1)}(\mathrm{rank}(x)) . $$
Sau lần tìm, nút cha của $x$ là gốc, có hạng ít nhất là $\mathrm{rank}(p(y))$. Vậy hoặc $\mathrm{iter}(x)$ tăng vượt quá $i$ tại mức $k$, hoặc $\mathrm{level}(x)$ tăng. Theo @lem:dsu-potential-drop, $\phi(x)$ giảm ít nhất 1.

Vậy $\Phi$ giảm ít nhất $s - (\alpha + 2)$ khi $s > \alpha + 2$, và không tăng trong trường hợp còn lại. Chi phí khấu hao của một lần tìm nhiều nhất là $s - (s - \alpha - 2) = \alpha + 2$.

::: theorem thm:dsu-alpha (Tarjan) {lean="none: chứng minh cần thế năng của một nút không phải gốc, mà thư viện này chưa phát biểu"}
Dùng hợp theo hạng và nén đường đi, và thực hiện $m$ thao tác MakeSet, Find và Union, trong đó có $n$ thao tác MakeSet. Tính 1 cho mỗi MakeSet và mỗi phép nối, và số nút trên đường đi cho mỗi lần tìm. Khi đó các thao tác tốn nhiều nhất $(3\alpha(n) + 5) \, m$, và vì thế chúng mất $O(m \, \alpha(n))$ bước.
:::

::: proof
Một lần hợp là hai lần tìm và nhiều nhất một phép nối, nên chi phí khấu hao của nó nhiều nhất là $2(\alpha + 2) + \alpha + 1 = 3\alpha + 5$. Một lần tìm tốn nhiều nhất $\alpha + 2$, và một MakeSet tốn 1. Theo @thm:amz-potential-method, tổng chi phí thực nhiều nhất là tổng các chi phí khấu hao, nên nhiều nhất là $(3\alpha + 5) \, m$.
:::

Phép kiểm thử `TestPotentialProof` của examples/D12/unionfind tính $\phi$ cho mỗi nút sau mỗi thao tác, trên các dãy ngẫu nhiên với $n = 300$ và $n = 2500$. Nó kiểm tra rằng $\Phi \geq 0$, rằng mỗi lần tìm có chi phí khấu hao nhiều nhất là $\alpha + 2$, và rằng mỗi phép nối làm $\Phi$ tăng nhiều nhất $\alpha$.

Cận này là một thừa số hằng nhiều nhất là 17 với mỗi $n \le 2^{2048}$, theo @prop:dsu-alpha-small. Về lý thuyết, nó không phải là một hằng số: @sec:dsu-lower-bounds phát biểu rằng không cấu trúc nào thuộc loại này đạt $O(m)$.

::: check chk:dsu-alpha
1. Một nút có hạng 3 và nút cha của nó có hạng 9. Tìm mức, số lần lặp và thế năng của nó với $\alpha = 4$.
2. Vì sao chứng minh cần các mức nằm dưới $\alpha$?
3. Một đường đi tìm có 10 nút và $\alpha = 3$. Ít nhất bao nhiêu thế năng giảm?
:::
