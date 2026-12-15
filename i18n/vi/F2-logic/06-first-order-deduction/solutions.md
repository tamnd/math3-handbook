---
title: Lời giải
source: content/F2-logic/06-first-order-deduction/solutions.md
source_hash: "9dac2de4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fnd-forall
1. Giả sử $[\forall x \, P(x)]^1$. ${\forall}\mathrm{E}$ với hạng thức $f(c)$ cho $P(f(c))$, và ${\to}\mathrm{I}^1$ cho khẳng định. Hạng thức $f(c)$ không có biến nào, nên nó thế được.
2. Có, một phép suy dẫn từ $\forall x \, R(x, x)$. ${\forall}\mathrm{E}$ dùng hạng thức $y$, và $y$ không tự do trong giả thiết mở, nên ${\forall}\mathrm{I}$ trên $y$ được phép.
3. Hạng thức $y$ không thế được cho $x$ trong $\exists y \, R(x, y)$. Trong $\mathbb{N}$ với $R$ được đọc là $<$, giả thiết đúng còn $\exists y \, (y < y)$ sai.
:::

::: answer chk:fnd-exists
1. Với $\exists x \, R(x, c)$: $\varphi = R(x, c)$ và $t = c$. Với $\exists x \, R(x, x)$: $\varphi = R(x, x)$ và $t = c$. Trong cả hai, $\varphi[c/x] = R(c, c)$.
2. Dùng ${\exists}\mathrm{E}$ với giả thiết $[\forall y \, R(x, y)]^1$. ${\forall}\mathrm{E}$ với hạng thức $x$ cho $R(x, x)$, và ${\exists}\mathrm{I}$ với $\varphi = R(x, x)$ và $t = x$ cho $\exists x \, R(x, x)$. Trong đó $x$ bị ràng buộc, và phép suy dẫn phụ không có giả thiết mở nào khác.
3. Không. Giả thiết mà ${\exists}\mathrm{E}$ rút bỏ là chính $\varphi$, ở đây là $P(x) \wedge Q(x)$, chứ không phải $P(z) \wedge Q(z)$. Để dùng $z$, trước hết hãy suy dẫn $\exists z \, (P(z) \wedge Q(z))$ bằng @prop:fnd-renaming.
:::

::: answer chk:fnd-equality
1. ${=}\mathrm{I}$ cho $f(f(x)) = f(f(x))$. ${=}\mathrm{E}$ với $x = y$ và công thức $f(f(x)) = f(f(z))$, với dấu đánh dấu $z$, cho $f(f(x)) = f(f(y))$. Với khẳng định thứ hai, phần 2 của @prop:fnd-equality-derived cho $t = v$, và phần 1 cho $v = t$.
2. Với dấu đánh dấu $z$: $R(x, z)$ cho $R(x, y)$, và $R(z, z)$ cho $R(y, y)$. Công thức $R(z, x)$ thì lại cho $R(y, x)$.
3. ${=}\mathrm{I}$ cho $x = x$. ${\exists}\mathrm{I}$ với $\varphi = (x = y)$ và hạng thức $x$ cho $y$ cho $\exists y \, (x = y)$, và ${\forall}\mathrm{I}$ trên $x$ cho khẳng định, không có giả thiết mở nào.
:::

::: answer chk:fnd-practice
1. ${\forall}\mathrm{E}$ với hạng thức $x$ hai lần cho $R(x, x)$, và ${\forall}\mathrm{I}$ cho $\forall x \, R(x, x)$. Với khẳng định thứ hai, ${\exists}\mathrm{E}$ với $[R(x, x)]^1$: ${\exists}\mathrm{I}$ với $\varphi = R(x, y)$ và hạng thức $x$ cho $y$ cho $\exists y \, R(x, y)$, và ${\exists}\mathrm{I}$ với hạng thức $x$ cho $\exists x \, \exists y \, R(x, y)$.
2. $\mathrm{RAA}^1$ nằm phía trên ${\forall}\mathrm{I}$ và rút bỏ $\neg \varphi$. Vậy $\neg \varphi$ không mở trong tiền đề của ${\forall}\mathrm{I}$, và giả thiết mở duy nhất ở đó là $\neg \exists x \, \neg \varphi$, trong đó $x$ bị ràng buộc.
3. Tiên đề mới cho $y \cdot e = y$ bằng một bước ${\forall}\mathrm{E}$, và bước ${\wedge}\mathrm{E}$ biến mất. Phần còn lại giữ nguyên.
:::

::: answer chk:fnd-soundness
1. Bước cuối: giả thiết quy nạp cho $P(x)$ dưới $s(x \mid a)$ với nhân chứng $a$, và vì $x$ tự do trong $P(x)$, bổ đề trùng khớp không chuyển được điều này sang $s$. Với $P = \{0\}$ và $s(x) = 1$, giả thiết $\exists x \, P(x)$ đúng còn $P(x)$ sai.
2. Miền $\{0, 1\}$, $P = \{0\}$ và $s(x) = 1$.
3. Bổ đề thế cần các hạng thức thế được. Không có điều kiện này, ví dụ trong @sec:fnd-equality cho các tiền đề đúng và kết luận sai $\forall y \, P(y)$.
:::

::: answer chk:fnd-theories
1. ${\exists}\mathrm{E}$ trên $\exists x \, \neg P(x)$ với $[\neg P(x)]^1$: ${\forall}\mathrm{E}$ cho $P(x)$, và ${\to}\mathrm{E}$ cho $\bot$. Rồi ${\exists}\mathrm{E}^1$ kết luận $\bot$, trong đó $x$ không tự do.
2. Nó phi mâu thuẫn, vì mỗi cấu trúc có hai phần tử là một mô hình (@cor:fnd-consistent-if-model). Nó không suy dẫn ra $\forall x \, \forall y \, (x = y)$, vì câu đó sai trong cùng mô hình ấy.
3. Nếu $T \vdash \sigma$, thì ${\to}\mathrm{E}$ với $\neg \sigma$ cho $T \cup \{\neg \sigma\} \vdash \bot$. Ngược lại, @thm:fnd-deduction cho câu $\neg \sigma$ cho $T \vdash \neg \sigma \to \bot$, và RAA cho $T \vdash \sigma$.
:::

::: answer chk:fnd-checking
1. `(allI {∀y ∃x R(x, y)} (exE 1 {∃x R(x, y)} (hyp 0 {∃x ∀y R(x, y)}) (exI {∃x R(x, y)} (allE {R(x, y)} (hyp 1 {∀y R(x, y)})))))`
2. Tại gốc, trước khi nó thăm một lá nào: `nd: exE on x breaks the eigenvariable condition: x is free in the conclusion P(x)`.
3. Với $P(x)$ và $P(y)$, hạng thức $y$. Với $R(x, x)$ và $R(c, y)$, không có hạng thức nào: hai chỗ của $x$ sẽ cần $c$ và $y$.
:::

## Bài tập

::: solution exr:fnd-derive-basic
1. Từ giả thiết, ${\forall}\mathrm{E}$ với hạng thức $x$ và ${\wedge}\mathrm{E}$ cho $P(x)$, và ${\forall}\mathrm{I}$ cho $\forall x \, P(x)$; tương tự với $Q$, và ${\wedge}\mathrm{I}$ nối chúng lại. Giả thiết mở là một câu.
2. ${\wedge}\mathrm{E}$ và ${\forall}\mathrm{E}$ cho $P(x)$ và $Q(x)$, ${\wedge}\mathrm{I}$ cho $P(x) \wedge Q(x)$, và ${\forall}\mathrm{I}$ áp dụng được, vì giả thiết là một câu.
3. ${\vee}\mathrm{E}$ trên giả thiết. Trong trường hợp thứ nhất, ${\exists}\mathrm{E}$ với $[P(x)]^2$: ${\vee}\mathrm{I}$ cho $P(x) \vee Q(x)$, và ${\exists}\mathrm{I}$ với hạng thức $x$ cho $\exists x \, (P(x) \vee Q(x))$, trong đó $x$ bị ràng buộc. Trường hợp thứ hai cũng vậy.
4. Giả sử $[\exists x \, P(x)]^1$ và dùng ${\exists}\mathrm{E}$ với $[P(x)]^2$: ${\forall}\mathrm{E}$ cho $P(x) \to Q(c)$, và ${\to}\mathrm{E}$ cho $Q(c)$. Biến $x$ không tự do trong $Q(c)$ hay trong giả thiết mở còn lại $\forall x \, (P(x) \to Q(c))$. Rồi ${\to}\mathrm{I}^1$.
:::

::: solution exr:fnd-find-fault
1. Hạng thức $y$ không thế được cho $x$ trong $\exists y \, R(x, y)$. Phản mô hình: $\mathbb{N}$ với $R$ được đọc là $<$.
2. Bước ${\forall}\mathrm{I}$ thứ nhất: $x = c$ còn mở và $x$ tự do trong nó. Kết luận là một câu; nó sai trong $\{0, 1\}$ với $c = 0$, tại $x = 0$.
3. Bước ${\forall}\mathrm{I}$ trong trường hợp thứ nhất: $P(x)$ còn mở ở đó. Phản mô hình: $\{0, 1\}$ với $P = \{0\}$ và $Q = \{1\}$.
:::

::: solution exr:fnd-exists-forall
${=}\mathrm{I}$ cho $x = x$, và ${\exists}\mathrm{I}$ với hạng thức $x$ cho $\exists x \, (x = x)$. Với khẳng định thứ hai, ${\forall}\mathrm{E}$ với hạng thức $z$ hai lần cho $R(z, z)$. ${\exists}\mathrm{I}$ với $\varphi = R(y, z)$ và hạng thức $z$ cho $y$ cho $\exists y \, R(y, z)$, và ${\exists}\mathrm{I}$ với $\varphi = \exists y \, R(y, x)$ và hạng thức $z$ cho $x$ cho khẳng định. Ở đây $y$ không thể là hạng thức thứ nhất, vì nó không thế được cho $x$ trong $\forall y \, R(x, y)$. Trong cả hai khẳng định, bước ${\exists}\mathrm{I}$ dùng một biến như một phần tử. Trong một miền rỗng, mỗi câu $\exists$ đều sai và mỗi câu $\forall$ đều đúng.
:::

::: solution exr:fnd-equality-basic
1. ${\forall}\mathrm{E}$ với các hạng thức $f(c)$ và $c$ cho $f(f(c)) = f(c)$ và $f(c) = c$. ${=}\mathrm{E}$ với $f(c) = c$ và $\varphi = (f(f(c)) = x)$ cho $f(f(c)) = c$.
2. ${\forall}\mathrm{E}$ với hạng thức $c$ và ${\to}\mathrm{E}$ với $P(c)$ cho $c = e$. Không cần bước ${=}\mathrm{E}$ nào.
3. Giả sử $[x = y]^1$; phần 1 của @prop:fnd-equality-derived cho $y = x$, với $\varphi = (z = x)$. Rồi ${\to}\mathrm{I}^1$ và ${\forall}\mathrm{I}$ trên $y$ và trên $x$, không có giả thiết mở nào.
:::

::: solution exr:fnd-negation-laws
Phần 2: giả sử $[\forall x \, \varphi]^1$, và dùng ${\exists}\mathrm{E}$ trên $\exists x \, \neg \varphi$ với $[\neg \varphi]^2$; ${\forall}\mathrm{E}$ cho $\varphi$, và ${\to}\mathrm{E}$ cho $\bot$. Rồi ${\to}\mathrm{I}^1$. Phần 4: giả sử $[\exists x \, \varphi]^1$, dùng ${\exists}\mathrm{E}$ với $[\varphi]^2$; ${\forall}\mathrm{E}$ cho $\neg \varphi$, ${\to}\mathrm{E}$ cho $\bot$, rồi ${\to}\mathrm{I}^1$. Trong cả hai, $\bot$ không có biến tự do và giả thiết mở còn lại là một công thức có $x$ bị ràng buộc. $\forall x \, \varphi \vdash \neg \exists x \, \neg \varphi$ là phần 2 với các giả thiết đổi chỗ cho nhau. Với khẳng định cuối, RAA trên $[\neg \varphi]^1$ cho $\varphi$ từ $\neg \exists x \, \neg \varphi$ như trong phần 1 của @prop:fnd-quantifier-negation, và tiếp theo là ${\forall}\mathrm{I}$.
:::

::: solution exr:fnd-exists-monotone
Giả sử $[\forall x \, (\varphi \to \psi)]^1$ và $[\forall x \, \varphi]^2$; ${\forall}\mathrm{E}$ hai lần và ${\to}\mathrm{E}$ cho $\psi$, ${\forall}\mathrm{I}$ cho $\forall x \, \psi$, vì $x$ bị ràng buộc trong cả hai giả thiết; rồi ${\to}\mathrm{I}^2$ và ${\to}\mathrm{I}^1$. Với khẳng định thứ hai, giả sử $[\forall x \, (\varphi \to \psi)]^1$ và $[\exists x \, \varphi]^2$, và dùng ${\exists}\mathrm{E}$ với $[\varphi]^3$: ${\forall}\mathrm{E}$, ${\to}\mathrm{E}$ và ${\exists}\mathrm{I}$ cho $\exists x \, \psi$, và $x$ bị ràng buộc trong nó và trong giả thiết 1. Phản mô hình: $\{0, 1\}$ với $P = \{0, 1\}$ và $Q = \{0\}$. Khi đó $\exists x \, Q(x)$ đúng, nên tiền đề đúng, còn $P(1) \to Q(1)$ sai.
:::

::: solution exr:fnd-equality-rules
1. Với giả thiết $[\varphi[t/x]]^1$, ${=}\mathrm{E}$ cho $\varphi[u/x]$, và ${\to}\mathrm{I}^1$. Với chiều ngược lại, phần 1 của @prop:fnd-equality-derived cho $u = t$, và ${=}\mathrm{E}$ làm việc theo cùng cách. Rồi ${\wedge}\mathrm{I}$.
2. ${\exists}\mathrm{E}$ với $[\forall y \, (y = x)]^1$. ${\forall}\mathrm{E}$ với các hạng thức $u$ và $v$ cho $u = x$ và $v = x$, và @prop:fnd-equality-derived cho $u = v$. ${\forall}\mathrm{I}$ trên $v$ và $u$ được phép, vì không biến nào tự do trong giả thiết, và cho $\forall u \, \forall v \, (u = v)$, trong đó $x$ không tự do. Sau ${\exists}\mathrm{E}^1$, phép đổi tên (@prop:fnd-renaming, hai lần) cho $\forall x \, \forall y \, (x = y)$. ${\forall}\mathrm{I}$ trên $x$ bên trong ${\exists}\mathrm{E}$ sẽ vi phạm điều kiện.
3. ${\forall}\mathrm{E}$ với các hạng thức $c$ và $e$ cho $f(c) = f(e) \to c = e$, và ${\to}\mathrm{E}$.
:::

::: solution exr:fnd-countermodel
1. $\mathbb{N}$ với $R(x, y)$ được đọc là $x > y$: mỗi $y$ có $y + 1 > y$, và không $x$ nào có $x > x$.
2. $\{0, 1\}$ với $P = \{0\}$ và $Q = \{1\}$.
3. $\{0, 1\}$ với $P = \{0\}$.
4. $\mathbb{N}$ với $f(0) = 0$ và $f(n) = n - 1$ với $n \geq 1$: mỗi $x$ là $f(x + 1)$, và $f(0) = f(1)$ với $0 \neq 1$. Trên một miền hữu hạn, mỗi hàm từ miền lên toàn bộ miền đều là đơn ánh, nên phản mô hình phải vô hạn.
:::

::: solution exr:fnd-inverse-unique
Giả sử $[y \cdot x = e \wedge x \cdot z = e]^1$. G2 và ${\forall}\mathrm{E}$ cho $y \cdot e = y$ và $e \cdot z = z$, và G1 cho $(y \cdot x) \cdot z = y \cdot (x \cdot z)$. Với dấu đánh dấu $w$, các bước ${=}\mathrm{E}$ là: $x \cdot z = e$ trong $(y \cdot x) \cdot z = y \cdot w$, cho $(y \cdot x) \cdot z = y \cdot e$; $y \cdot x = e$ trong $w \cdot z = y \cdot e$, cho $e \cdot z = y \cdot e$; $y \cdot e = y$ trong $e \cdot z = w$, cho $e \cdot z = y$; và $e \cdot z = z$ trong $w = y$, cho $z = y$. Tính đối xứng cho $y = z$. Rồi ${\to}\mathrm{I}^1$ và ${\forall}\mathrm{I}$ ba lần; các giả thiết mở G1 và G2 là các câu. G3 không được dùng.
:::

::: solution exr:fnd-prenex-derive
1. Từ trái sang phải: ${\wedge}\mathrm{E}$, ${\forall}\mathrm{E}$, ${\wedge}\mathrm{I}$ và ${\forall}\mathrm{I}$, bước này được phép vì giả thiết không có $x$ tự do. Từ phải sang trái: ${\forall}\mathrm{E}$ và ${\wedge}\mathrm{E}$ cho $\varphi$ và $\psi$, rồi ${\forall}\mathrm{I}$ trên $\varphi$. Không dùng RAA.
2. Từ trái sang phải: giả sử $[\varphi]^1$, ${\exists}\mathrm{I}$ và ${\to}\mathrm{E}$ cho $\psi$, ${\to}\mathrm{I}^1$, và ${\forall}\mathrm{I}$, vì $x$ không tự do trong $\exists x \, \varphi \to \psi$. Từ phải sang trái là phần 4 của @exr:fnd-derive-basic ở dạng tổng quát. Không dùng RAA.
3. Từ trái sang phải cần RAA. Dùng luật bài trung cho $\psi$. Nếu $\psi$, thì $\exists x \, \varphi$, và ${\exists}\mathrm{E}$ với $[\varphi]$ cho $\psi \to \varphi$ bằng ${\to}\mathrm{I}$ không rút bỏ gì, rồi ${\exists}\mathrm{I}$. Nếu $\neg \psi$, thì $[\psi]$ cho $\bot$ và $\varphi$, nên có $\psi \to \varphi$ và ${\exists}\mathrm{I}$ với hạng thức $x$, bước này dùng việc miền không rỗng. Từ phải sang trái: ${\exists}\mathrm{E}$ với $[\psi \to \varphi]$, rồi với $[\psi]$, ${\to}\mathrm{E}$ và ${\exists}\mathrm{I}$. Không dùng RAA.

Đây là các bước của @lem:fol-prenex-rules dưới dạng các phép suy dẫn.
:::

::: solution exr:fnd-compute
Phần 3 là `(allI {∀x ¬P(x)} (impI 1 {¬P(x)} (impE {⊥} (hyp 0 {¬∃x P(x)}) (exI {∃x P(x)} (hyp 1 {P(x)})))))`; hai phép suy dẫn kia nằm trong tệp kiểm thử của gói. Hàm $q$ là một phép đệ quy: $q(D)$ là $q$ lớn nhất của các tiền đề, cộng $1$ tại một bước `allI` hoặc `exE`. Các giá trị là $1$, $2$ và $1$. Để vi phạm một điều kiện, bỏ bước `impI` của phần 3: trong `(allI {∀x ⊥} (impE {⊥} (hyp 0 {¬∃x P(x)}) (exI {∃x P(x)} (hyp 1 {P(x)}))))` lá $P(x)$ còn mở, và bộ kiểm tra báo `nd: allI on x breaks the eigenvariable condition: x is free in the open assumption P(x)`.
:::

::: solution exr:fnd-soundness-rules
1. Đúng đắn. Nếu $\mathfrak{A} \models \forall x \, \varphi [s]$ và $a \in A$, thì $\mathfrak{A} \models \varphi [s(x \mid a)]$, và theo @thm:fol-substitution với hạng thức $y$ và phép gán $s(y \mid a)$, phép gán này trùng với $s(x \mid a)$ trên các biến tự do của $\varphi$, ta có $\mathfrak{A} \models \varphi[y/x] [s(y \mid a)]$.
2. Đúng đắn. Chứng minh của trường hợp ${\exists}\mathrm{E}$ dùng được với nhân chứng $a$ và phép gán $s(y \mid a)$, và @thm:fol-substitution biến $\varphi [s(x \mid a)]$ thành $\varphi[y/x] [s(y \mid a)]$, vì $y$ không tự do trong $\exists x \, \varphi$.
3. Không đúng đắn: @ex:fnd-exists-faulty.
:::

::: solution exr:fnd-deduction-free
1. $\{P(x)\}^{\forall} = \{\forall x \, P(x)\}$, tập này suy dẫn ra chính phần tử của nó. Tập rỗng có $\varnothing^{\forall}$ là chính nó, và $P(x) \to \forall x \, P(x)$ sai trong $\{0, 1\}$ với $P = \{0\}$ và $s(x) = 0$, nên nó không có phép suy dẫn nào.
2. Bao đóng của một câu là chính câu đó, nên $(\Gamma \cup \{\sigma\})^{\forall} = \Gamma^{\forall} \cup \{\sigma\}$, và @thm:fnd-deduction áp dụng được.
3. Một cấu trúc thỏa $\gamma$ dưới mọi phép gán thì thỏa bao đóng của nó. Vậy nó là một mô hình của $\Gamma^{\forall}$, và @thm:fnd-soundness cho $\varphi$ dưới mỗi phép gán.
:::

::: solution exr:fnd-renaming
1. ${\forall}\mathrm{E}$ với hạng thức $y$, thế được vì $y$ không xuất hiện trong $\varphi$, cho $\varphi[y/x]$, và ${\forall}\mathrm{I}$ trên $y$ cho $\forall y \, \varphi[y/x]$; $y$ không tự do trong $\forall x \, \varphi$. Chiều về: ${\forall}\mathrm{E}$ với hạng thức $x$ cho $\varphi[y/x][x/y] = \varphi$, và ${\forall}\mathrm{I}$ trên $x$. Với $\exists$, ${\exists}\mathrm{E}$ trên $x$ với $[\varphi]$ và ${\exists}\mathrm{I}$ với hạng thức $x$; chiều về, ${\exists}\mathrm{E}$ trên $y$ với $[\varphi[y/x]]$ và ${\exists}\mathrm{I}$ với hạng thức $y$.
2. Từ $\vdash \varphi \to \psi$ và giả thiết $\forall x \, \varphi$, ${\forall}\mathrm{E}$, ${\to}\mathrm{E}$ và ${\forall}\mathrm{I}$ cho $\forall x \, \psi$. Với $\exists$, dùng ${\exists}\mathrm{E}$ và ${\exists}\mathrm{I}$. Phép suy dẫn của $\varphi \to \psi$ không có giả thiết mở nào, nên không điều kiện nào bị vi phạm.
3. Bằng quy nạp theo $\varphi$: các trường hợp phép nối dùng phép thay thế mệnh đề, và các trường hợp lượng từ dùng phần 1 và phần 2.
:::

::: solution exr:fnd-drinker-intuitionistic
Tại $w_0$ phần tử duy nhất là $a$, nên $w_0$ cưỡng bức công thức người uống rượu chỉ khi nó cưỡng bức $D(a) \to \forall y \, D(y)$. Nó cưỡng bức $D(a)$, nhưng không cưỡng bức $\forall y \, D(y)$, vì $b$ nằm trong miền của $w_1$ và $D(b)$ không phải là một sự kiện ở đó. Vậy $w_0$ không cưỡng bức công thức, và theo định lý đúng đắn cho các mô hình Kripke, công thức không có suy diễn trực giác nào. Phủ định kép được cưỡng bức tại $w_0$: $w_1$ cưỡng bức $D(b) \to \forall y \, D(y)$, vì không thế giới nào phía trên $w_1$ cưỡng bức $D(b)$. Vậy mỗi thế giới phía trên $w_0$ có một thế giới phía trên nó cưỡng bức công thức người uống rượu, và không thế giới nào cưỡng bức phủ định của nó.
:::

::: solution exr:fnd-hilbert
1. H1 tới H3 như trong Chương 3. Q1 bằng ${\forall}\mathrm{E}$ và ${\to}\mathrm{I}$. Q2: giả sử $\forall x \, (\psi \to \varphi)$ và $\psi$; ${\forall}\mathrm{E}$ và ${\to}\mathrm{E}$ cho $\varphi$, và ${\forall}\mathrm{I}$ được phép vì $x$ không tự do trong giả thiết nào. E1 bằng ${=}\mathrm{I}$, E2 bằng ${=}\mathrm{E}$ với $\varphi$ và dấu đánh dấu $z$.
2. Bằng quy nạp trên phép suy dẫn Hilbert, với ${\to}\mathrm{E}$ cho modus ponens và ${\forall}\mathrm{I}$ cho tổng quát hóa, bước này không có giả thiết mở nào chặn nó.
3. Tổng quát hóa cho $\forall x \, P(x)$ từ $P(x)$. Trong suy diễn tự nhiên, dùng @cor:fnd-countermodel với $P = \{0\}$ trong $\{0, 1\}$ và $s(x) = 0$.
4. Bằng quy nạp trên phép suy dẫn, như trong @thm:pnd-deduction. Tại một bước tổng quát hóa từ $\varphi$ tới $\forall x \, \varphi$, giả thiết quy nạp cho $\sigma \to \varphi$, tổng quát hóa cho $\forall x \, (\sigma \to \varphi)$, và Q2, áp dụng được vì $x$ không tự do trong $\sigma$, cho $\sigma \to \forall x \, \varphi$.
:::

::: solution exr:fnd-gentzen
1. Một bước của biến thể từ $\varphi$ tới $\forall x \, \varphi[x/a]$ trở thành ${\forall}\mathrm{I}$ trên $a$, cho $\forall a \, \varphi$, theo sau là phép đổi tên của @prop:fnd-renaming; điều kiện trên $a$ giữ nguyên. Một bước ${\exists}\mathrm{E}$ của biến thể trở thành một phép đổi tên $\exists x \, \varphi[x/a]$ thành $\exists a \, \varphi$ và bước ${\exists}\mathrm{E}$ của ta trên $a$.
2. Đổi tên mỗi lần xuất hiện ràng buộc thành một biến trong danh sách $x, y, \dots$ không xuất hiện ở đâu khác, và mỗi biến tự do thành một biến trong danh sách $a, b, \dots$. Rồi thêm các bước đổi tên ở những chỗ một quy tắc lượng từ cần chúng. Các điều kiện của các quy tắc của ta cho các điều kiện của biến thể, vì phép đổi tên giữ nguyên tính chất “tự do trong một giả thiết mở”.
3. Trong phép suy dẫn đổi chỗ, các công thức là $\exists x \, \forall y \, \varphi$, $\forall y \, \varphi$, $\varphi$, $\exists x \, \varphi$ và $\forall y \, \exists x \, \varphi$, mỗi công thức là một công thức con của giả thiết hoặc của kết luận. Phép suy dẫn người uống rượu chứa $\forall y \, D(y) \vee \neg \forall y \, D(y)$ và $\neg \exists y \, \neg D(y)$, chúng không phải là thể hiện của các công thức con của $\exists x \, (D(x) \to \forall y \, D(y))$.
:::

::: solution exr:fnd-vandalen
Quy nạp theo $\varphi$, cho mọi $t$ và $u$ cùng lúc. Trường hợp nguyên tử là quy tắc. Với $\varphi = \neg \chi$, từ $t = u$ và $\neg \chi[t/x]$ giả sử $\chi[u/x]$, có $\chi[t/x]$ theo giả thiết quy nạp với $u = t$ (theo tính đối xứng, dùng ${=}\mathrm{E}_{\mathrm{at}}$ như trong @prop:fnd-equality-derived), và $\bot$. Các phép nối khác tương tự. Với $\varphi = \forall y \, \chi$ với $y$ không nằm trong $t$ hay $u$, điều mà phép đổi tên cho phép, ${\forall}\mathrm{E}$ với hạng thức $y$ cho $\chi[t/x]$ và giả thiết quy nạp cho $\chi[u/x]$. Khi đó ${\forall}\mathrm{I}$ trên $y$ được phép, vì $y$ không tự do trong $t = u$ hay trong $\forall y \, \chi[t/x]$. Trường hợp $\exists$ dùng ${\exists}\mathrm{E}$ trên $y$ và ${\exists}\mathrm{I}$.
:::
