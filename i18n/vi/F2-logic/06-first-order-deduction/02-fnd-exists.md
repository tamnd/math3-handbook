---
title: Các quy tắc cho lượng từ tồn tại
source: content/F2-logic/06-first-order-deduction/02-fnd-exists.md
source_hash: "d513cfac"
translator: agent
reviewed_by: ""
---

Để chứng minh “có một $x$ với $P(x)$”, F1 đưa ra một đối tượng và chỉ ra rằng nó có tính chất đó. Để dùng một mệnh đề như vậy, F1 nói “gọi $c$ là một phần tử với $P(c)$”, lập luận về $c$, và rút ra một kết luận không nhắc tới $c$. Quy tắc ${\exists}\mathrm{I}$ là bước thứ nhất, và ${\exists}\mathrm{E}$ là bước thứ hai.

::: definition def:fnd-exists-rules (Các quy tắc cho lượng từ tồn tại)
Cho $\varphi$ và $\psi$ là các công thức, $x$ là một biến và $t$ là một hạng thức.

1. Quy tắc ${\exists}\mathrm{I}$ suy ra $\exists x \, \varphi$ từ $\varphi[t/x]$, với mỗi hạng thức $t$ thế được cho $x$ trong $\varphi$.
2. Quy tắc ${\exists}\mathrm{E}$ có hai tiền đề, $\exists x \, \varphi$ và $\psi$, và kết luận $\psi$. Nó rút bỏ các giả thiết mở $\varphi$ mang nhãn $n$ của nó trong phép suy dẫn của tiền đề thứ hai. Biến riêng của nó là $x$, và điều kiện biến riêng của nó nói rằng $x$ không tự do trong $\psi$ và không tự do trong giả thiết mở nào khác của phép suy dẫn của $\psi$.

$$ \dfrac{\varphi[t/x]}{\exists x \, \varphi}\ {\exists}\mathrm{I} \qquad \dfrac{\exists x \, \varphi \quad \begin{matrix} [\varphi]^{n} \\ \vdots \\ \psi \end{matrix}}{\psi}\ {\exists}\mathrm{E}^{n} $$
:::

::: lean def:fnd-exists-rules
:::

Quy tắc ${\exists}\mathrm{I}$ là phần thứ hai của @cor:fol-instance được đọc như một quy tắc. Hạng thức $t$ là nhân chứng. Trong ${\exists}\mathrm{E}$, biến riêng $x$ đóng vai trò của cái tên $c$ trong F1. Giả thiết $\varphi$ nói rằng $x$ là một nhân chứng, và điều kiện nói rằng cái tên đó là mới: không có giả thiết mở nào khác nói về $x$, và kết luận $\psi$ không nhắc tới nó. Tiền đề thứ nhất $\exists x \, \varphi$ là tiền đề chính, và phép suy dẫn của nó có thể có các giả thiết mở trong đó $x$ tự do; điều kiện không xét các giả thiết này.

@fig:fnd-exists-elim vẽ quy tắc với một hộp bao quanh phép suy dẫn của tiền đề thứ hai. Bên trong hộp, $x$ là nhân chứng, và ta có thể dùng $\varphi$ bao nhiêu lần tùy ý. Bên ngoài hộp, không gì được phụ thuộc vào cách chọn $x$. Đây chính là hộp của cách trình bày theo các dòng trong @sec:pnd-checking, với biến riêng được viết ở đầu hộp.

::: figure fig:fnd-exists-elim {fig=f2-fnd-exists-elim width=0.95}
Quy tắc ${\exists}\mathrm{E}$ như “gọi $x$ là một nhân chứng”. Phía trên: phép suy dẫn của @ex:fnd-exists-and, với một hộp bao quanh phép suy dẫn của tiền đề thứ hai; biến riêng $x$ chỉ được tự do bên trong hộp, nơi giả thiết $[P(x) \wedge Q(x)]^1$ còn hiệu lực. Phía dưới: cùng chứng minh đó theo các dòng, với hộp được mở bằng “gọi $x$ sao cho” và được đóng trước dòng 6.
:::

::: example ex:fnd-exists-and (Một nhân chứng được dùng hai lần)
$\exists x \, (P(x) \wedge Q(x)) \vdash \exists x \, P(x) \wedge \exists x \, Q(x)$:
$$ \dfrac{\exists x \, (P(x) \wedge Q(x)) \qquad \dfrac{\dfrac{\dfrac{[P(x) \wedge Q(x)]^1}{P(x)}\ {\wedge}\mathrm{E}}{\exists x \, P(x)}\ {\exists}\mathrm{I} \quad \dfrac{\dfrac{[P(x) \wedge Q(x)]^1}{Q(x)}\ {\wedge}\mathrm{E}}{\exists x \, Q(x)}\ {\exists}\mathrm{I}}{\exists x \, P(x) \wedge \exists x \, Q(x)}\ {\wedge}\mathrm{I}}{\exists x \, P(x) \wedge \exists x \, Q(x)}\ {\exists}\mathrm{E}^1 $$
Cả hai bước ${\exists}\mathrm{I}$ đều dùng nhân chứng $x$. Điều kiện của ${\exists}\mathrm{E}$ được thỏa: $x$ bị ràng buộc trong kết luận, và hai lá $P(x) \wedge Q(x)$ là các giả thiết mà quy tắc rút bỏ.
:::

Chiều ngược lại không đúng. Từ $\exists x \, P(x)$ và $\exists x \, Q(x)$ ta có thể lấy một nhân chứng cho mỗi công thức, nhưng hai nhân chứng phải có tên khác nhau. Nếu ta dùng ${\exists}\mathrm{E}$ trên $x$ cho cả hai, thì bước bên trong có giả thiết mở $P(x)$ của bước bên ngoài trong phép suy dẫn của nó, và điều kiện của nó không được thỏa. Cấu trúc có miền $\{0, 1\}$, $P = \{0\}$ và $Q = \{1\}$ cho thấy không thể có phép suy dẫn nào: nó thỏa $\exists x \, P(x) \wedge \exists x \, Q(x)$ và không thỏa $\exists x \, (P(x) \wedge Q(x))$.

::: example ex:fnd-exists-faulty (Nhân chứng không được thoát ra ngoài)
Cây
$$ \dfrac{\exists x \, P(x) \qquad [P(x)]^1}{P(x)}\ {\exists}\mathrm{E}^1 $$
không phải là một phép suy dẫn, vì $x$ tự do trong kết luận. Nếu nó là một phép suy dẫn, thì ${\forall}\mathrm{I}$ sẽ cho $\exists x \, P(x) \vdash \forall x \, P(x)$, vì $x$ không tự do trong giả thiết mở $\exists x \, P(x)$. Trong cấu trúc với $\{0, 1\}$ và $P = \{0\}$, điều này sẽ suy ra một câu sai từ một câu đúng.
:::

Miền của một cấu trúc không rỗng, và các quy tắc phù hợp với điều này. Từ $\forall x \, P(x)$, quy tắc ${\forall}\mathrm{E}$ với hạng thức $x$ cho $P(x)$, và ${\exists}\mathrm{I}$ với hạng thức $x$ cho $\exists x \, P(x)$. Vậy $\forall x \, P(x) \vdash \exists x \, P(x)$, và phép suy dẫn dùng biến $x$ như một phần tử. Trong miền rỗng, điều mà Chương 5 loại trừ, giả thiết sẽ đúng còn kết luận sẽ sai.

::: check chk:fnd-exists
1. Suy dẫn $R(c, c) \vdash \exists x \, R(x, c)$ và $R(c, c) \vdash \exists x \, R(x, x)$. Cho biết công thức $\varphi$ và hạng thức $t$ của mỗi bước ${\exists}\mathrm{I}$.
2. Suy dẫn $\exists x \, \forall y \, R(x, y) \vdash \exists x \, R(x, x)$, và kiểm tra điều kiện của ${\exists}\mathrm{E}$.
3. Trong @ex:fnd-exists-and, viết $z$ thay cho $x$ trong hai giả thiết được rút bỏ và trong các công thức phía trên các bước ${\exists}\mathrm{I}$. Kết quả có phải là một phép suy dẫn không?
:::
