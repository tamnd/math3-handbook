---
title: Các quy tắc cho lượng từ phổ dụng
source: content/F2-logic/06-first-order-deduction/01-fnd-forall.md
source_hash: "f4f8ddd0"
translator: agent
reviewed_by: ""
---

Trong F1 ta dùng một mệnh đề “với mọi $x$, $P(x)$” bằng cách áp dụng nó cho một đối tượng: nếu mọi số đều có một tính chất, thì $7$ có tính chất đó. Ta chứng minh một mệnh đề như vậy bằng cách lấy một $x$ tùy ý và chứng minh $P(x)$ cho nó. Mục này biến hai bước đó thành các quy tắc. Các công thức trong các quy tắc là các công thức của một ngôn ngữ bậc nhất $\mathcal{L}$, như trong Chương 5, và các quy tắc của Chương 3 được giữ nguyên.

::: definition def:fnd-forall-rules (Các quy tắc cho lượng từ phổ dụng)
Cho $\varphi$ là một công thức, $x$ là một biến và $t$ là một hạng thức.

1. Quy tắc ${\forall}\mathrm{E}$ suy ra $\varphi[t/x]$ từ $\forall x \, \varphi$, với mỗi hạng thức $t$ thế được cho $x$ trong $\varphi$.
2. Quy tắc ${\forall}\mathrm{I}$ suy ra $\forall x \, \varphi$ từ $\varphi$, nếu $x$ không tự do trong giả thiết mở nào của phép suy dẫn của tiền đề $\varphi$.

$$ \dfrac{\forall x \, \varphi}{\varphi[t/x]}\ {\forall}\mathrm{E} \qquad \dfrac{\varphi}{\forall x \, \varphi}\ {\forall}\mathrm{I} $$
Không quy tắc nào trong hai quy tắc này rút bỏ một giả thiết.
:::

::: lean def:fnd-forall-rules
:::

Quy tắc ${\forall}\mathrm{E}$ là phần đầu của @cor:fol-instance được đọc như một quy tắc. Điều kiện của nó là cần thiết. Trong ngôn ngữ $\{<\}$, hạng thức $y$ không thế được cho $x$ trong $\exists y \, (x < y)$, và công thức $(\exists y \, (x < y))[y/x]$ của một phép thay ẩu sẽ là $\exists y \, (y < y)$. Khi đó từ câu đúng $\forall x \, \exists y \, (x < y)$ về các số tự nhiên, ta sẽ suy ra câu sai $\exists y \, (y < y)$. Để dùng ${\forall}\mathrm{E}$ với một hạng thức như vậy, trước hết hãy đổi tên biến ràng buộc: $\forall x \, \exists z \, (x < z)$ suy dẫn được từ $\forall x \, \exists y \, (x < y)$ (@prop:fnd-renaming), và $y$ thế được cho $x$ trong nó.

Quy tắc ${\forall}\mathrm{I}$ cần một điều kiện thuộc loại mới, một điều kiện trên toàn bộ phép suy dẫn phía trên bước đó.

::: definition def:fnd-eigenvariable (Điều kiện biến riêng)
Trong một bước ${\forall}\mathrm{I}$ từ $\varphi$ tới $\forall x \, \varphi$, biến $x$ là *biến riêng* của bước đó. **Điều kiện biến riêng** của bước đó nói rằng $x$ không tự do trong giả thiết mở nào của phép suy dẫn của $\varphi$. Quy tắc ${\exists}\mathrm{E}$ của @sec:fnd-exists có một điều kiện cùng loại, cũng được gọi là điều kiện biến riêng.
:::

::: lean def:fnd-eigenvariable
:::

Điều kiện này là dạng hình thức của chữ “tùy ý”. Một giả thiết mở trong đó $x$ tự do nói một điều gì đó về $x$, nên $x$ không tùy ý khi giả thiết đó còn hiệu lực. Điều kiện chỉ xét các giả thiết còn mở trong phép suy dẫn của tiền đề. Một giả thiết được một quy tắc phía trên bước đó rút bỏ thì không tính, còn một giả thiết được một quy tắc phía dưới bước đó rút bỏ thì vẫn tính.

::: example ex:fnd-forall-and (Một phép hội dưới một lượng từ)
@fig:fnd-opening suy dẫn $\vdash \forall x \, (P(x) \wedge Q(x)) \to \forall x \, P(x)$. Bước ${\forall}\mathrm{E}$ dùng chính hạng thức $x$, với $\varphi[x/x] = \varphi$. Tại bước ${\forall}\mathrm{I}$, giả thiết mở duy nhất là $\forall x \, (P(x) \wedge Q(x))$, và $x$ bị ràng buộc trong nó. Vậy điều kiện được thỏa, dù quy tắc ${\to}\mathrm{I}^1$ phía dưới về sau rút bỏ giả thiết này.
:::

::: example ex:fnd-swap (Hai lượng từ phổ dụng giao hoán)
$\forall x \, \forall y \, R(x, y) \vdash \forall y \, \forall x \, R(x, y)$:
$$ \dfrac{\dfrac{\dfrac{\dfrac{\forall x \, \forall y \, R(x, y)}{\forall y \, R(x, y)}\ {\forall}\mathrm{E}}{R(x, y)}\ {\forall}\mathrm{E}}{\forall x \, R(x, y)}\ {\forall}\mathrm{I}}{\forall y \, \forall x \, R(x, y)}\ {\forall}\mathrm{I} $$
Hai bước ${\forall}\mathrm{E}$ dùng các hạng thức $x$ và $y$. Giả thiết mở là một câu, nên cả hai bước ${\forall}\mathrm{I}$ đều thỏa điều kiện của chúng.
:::

## Một phép suy dẫn sai

@fig:fnd-faulty-forall cho thấy điều gì hỏng khi không có điều kiện. Bước ${\forall}\mathrm{I}$ đầu tiên kết luận $\forall x \, P(x)$ từ $P(x)$, trong khi $P(x)$ là một giả thiết mở. Đây là lập luận “giả sử $x$ có tính chất $P$; vì $x$ tùy ý, mỗi phần tử đều có $P$”. Phần còn lại của cây là đúng, và nó kết thúc bằng câu $\forall x \, (P(x) \to \forall x \, P(x))$. Câu này sai trong cấu trúc có miền $\{0, 1\}$ và $P = \{0\}$: với $x = 0$, phần $P(0)$ đúng còn $\forall x \, P(x)$ sai.

::: figure fig:fnd-faulty-forall {fig=f2-fnd-faulty-forall width=0.95}
Bên trái: một cây vi phạm điều kiện biến riêng. Tại bước ${\forall}\mathrm{I}$ được tô màu, giả thiết $P(x)$ còn mở và $x$ tự do trong nó. Bước ${\forall}\mathrm{I}$ thứ hai, ở dưới cùng, là đúng, vì ở đó không có giả thiết nào còn mở. Bên phải: một cấu trúc có hai phần tử trong đó kết luận sai; phần tử được tô đặc nằm trong $P$.
:::

Vậy một hệ tính toán không có điều kiện này sẽ suy dẫn ra một câu mà một cấu trúc nào đó làm cho sai. Định lý đúng đắn của @sec:fnd-soundness chỉ ra rằng hệ tính toán có điều kiện này không suy dẫn ra câu nào như vậy. Một biến tự do trong một phép suy dẫn đại diện cho một phần tử cố định nhưng chưa biết, như một cái tên trong một chứng minh. Chỉ khi không có giả thiết mở nào nói về nó, ta mới được kết luận rằng khẳng định đúng với mọi phần tử.

Một bước ${\forall}\mathrm{I}$ cũng có thể lượng hóa một biến không tự do trong tiền đề. Từ $P(c)$ quy tắc cho $\forall x \, P(c)$, câu này nói cùng một điều như $P(c)$ trong mỗi cấu trúc. Điều kiện được thỏa miễn là $x$ không tự do trong các giả thiết mở, và ở đây $x$ có thể không xuất hiện trong công thức nào cả.

::: check chk:fnd-forall
1. Suy dẫn $\vdash \forall x \, P(x) \to P(f(c))$, và cho biết ${\forall}\mathrm{E}$ dùng hạng thức nào.
2. Cây này có phải là một phép suy dẫn không, và từ những giả thiết nào? $\dfrac{\dfrac{\forall x \, R(x, x)}{R(y, y)}\ {\forall}\mathrm{E}}{\forall y \, R(y, y)}\ {\forall}\mathrm{I}$
3. Vì sao ${\forall}\mathrm{E}$ không cho $\exists y \, R(y, y)$ từ $\forall x \, \exists y \, R(x, y)$?
:::
