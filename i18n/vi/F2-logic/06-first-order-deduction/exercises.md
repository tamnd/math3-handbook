---
title: Bài tập
source: content/F2-logic/06-first-order-deduction/exercises.md
source_hash: "cafd571f"
translator: agent
reviewed_by: ""
---

::: exercise exr:fnd-derive-basic {level=1}
Cho một phép suy dẫn của mỗi khẳng định, và kiểm tra điều kiện của mỗi bước ${\forall}\mathrm{I}$ và ${\exists}\mathrm{E}$.

1. $\forall x \, (P(x) \wedge Q(x)) \vdash \forall x \, P(x) \wedge \forall x \, Q(x)$
2. $\forall x \, P(x) \wedge \forall x \, Q(x) \vdash \forall x \, (P(x) \wedge Q(x))$
3. $\exists x \, P(x) \vee \exists x \, Q(x) \vdash \exists x \, (P(x) \vee Q(x))$
4. $\forall x \, (P(x) \to Q(c)) \vdash \exists x \, P(x) \to Q(c)$
:::

::: exercise exr:fnd-find-fault {level=1}
Mỗi cây dưới đây vi phạm một điều kiện. Tìm bước và điều kiện đó, và cho một cấu trúc và một phép gán thỏa các giả thiết mở nhưng không thỏa kết luận.

1. Từ $\forall x \, \exists y \, R(x, y)$, quy tắc ${\forall}\mathrm{E}$ với hạng thức $y$ cho $\exists y \, R(y, y)$.
2. Từ giả thiết $[x = c]^1$, quy tắc ${\forall}\mathrm{I}$ cho $\forall x \, (x = c)$, rồi ${\to}\mathrm{I}^1$ cho $x = c \to \forall x \, (x = c)$, và ${\forall}\mathrm{I}$ cho $\forall x \, (x = c \to \forall x \, (x = c))$.
3. Từ $\forall x \, (P(x) \vee Q(x))$, quy tắc ${\forall}\mathrm{E}$ cho $P(x) \vee Q(x)$. Trong trường hợp $[P(x)]^1$, ${\forall}\mathrm{I}$ và ${\vee}\mathrm{I}$ cho $\forall x \, P(x) \vee \forall x \, Q(x)$, trường hợp $[Q(x)]^2$ cũng vậy, và ${\vee}\mathrm{E}^{1,2}$ kết luận $\forall x \, P(x) \vee \forall x \, Q(x)$.
:::

::: exercise exr:fnd-exists-forall {level=1}
Suy dẫn $\vdash \exists x \, (x = x)$ và $\forall x \, \forall y \, R(x, y) \vdash \exists x \, \exists y \, R(y, x)$. Với mỗi khẳng định, chỉ ra bước dùng sự kiện rằng miền không rỗng, và nói vì sao khẳng định sai với một miền rỗng.
:::

::: exercise exr:fnd-equality-basic {level=1}
Suy dẫn mỗi khẳng định, và cho công thức $\varphi$ của mỗi bước ${=}\mathrm{E}$.

1. $\forall x \, (f(x) = x) \vdash f(f(c)) = c$
2. $P(c), \forall x \, (P(x) \to x = e) \vdash c = e$
3. $\vdash \forall x \, \forall y \, (x = y \to y = x)$
:::

::: exercise exr:fnd-negation-laws {level=2}
Suy dẫn các phần 2 và 4 của @prop:fnd-quantifier-negation mà không dùng RAA. Rồi suy dẫn $\forall x \, \varphi \vdash \neg \exists x \, \neg \varphi$ không dùng RAA, và $\neg \exists x \, \neg \varphi \vdash \forall x \, \varphi$ có dùng RAA.
:::

::: exercise exr:fnd-exists-monotone {level=2}
Suy dẫn $\vdash \forall x \, (\varphi \to \psi) \to (\forall x \, \varphi \to \forall x \, \psi)$ và $\vdash \forall x \, (\varphi \to \psi) \to (\exists x \, \varphi \to \exists x \, \psi)$. Rồi cho một phản mô hình cho $(\exists x \, P(x) \to \exists x \, Q(x)) \to \forall x \, (P(x) \to Q(x))$.
:::

::: exercise exr:fnd-equality-rules {level=2}
Cho $t$ và $u$ thế được cho $x$ trong $\varphi$.

1. Suy dẫn $t = u \vdash \varphi[t/x] \leftrightarrow \varphi[u/x]$.
2. Suy dẫn $\exists x \, \forall y \, (y = x) \vdash \forall x \, \forall y \, (x = y)$.
3. Suy dẫn $\forall x \, \forall y \, (f(x) = f(y) \to x = y), \ f(c) = f(e) \vdash c = e$.
:::

::: exercise exr:fnd-countermodel {level=2}
Chỉ ra bằng một phản mô hình rằng không có phép suy dẫn nào.

1. $\nvdash \forall y \, \exists x \, R(x, y) \to \exists x \, \forall y \, R(x, y)$, với miền là các số tự nhiên và một cấu trúc khác với cấu trúc của @fig:fnd-exchange.
2. $\nvdash \forall x \, (P(x) \vee Q(x)) \to \forall x \, P(x) \vee \forall x \, Q(x)$
3. $\nvdash \exists x \, P(x) \to \forall x \, P(x)$
4. $\nvdash \forall x \, \exists y \, (f(y) = x) \to \forall x \, \forall y \, (f(x) = f(y) \to x = y)$
:::

::: exercise exr:fnd-inverse-unique {level=2}
Suy dẫn $\mathrm{G1}, \mathrm{G2} \vdash \forall x \, \forall y \, \forall z \, ((y \cdot x = e \wedge x \cdot z = e) \to y = z)$, theo chuỗi $y = y \cdot e = y \cdot (x \cdot z) = (y \cdot x) \cdot z = e \cdot z = z$. Cho công thức $\varphi$ của mỗi bước ${=}\mathrm{E}$. Phép suy dẫn không dùng tiên đề nào trong G1, G2 và G3?
:::

::: exercise exr:fnd-prenex-derive {level=2}
Cho $x$ là một biến không tự do trong $\psi$. Suy dẫn các khẳng định theo cả hai chiều, và cho biết chiều nào cần RAA.

1. $\forall x \, \varphi \wedge \psi \vdash \forall x \, (\varphi \wedge \psi)$
2. $\exists x \, \varphi \to \psi \vdash \forall x \, (\varphi \to \psi)$
3. $\psi \to \exists x \, \varphi \vdash \exists x \, (\psi \to \varphi)$

So sánh với các bước của @lem:fol-prenex-rules.
:::

::: exercise exr:fnd-compute {level=2 compute=true}
Viết các phép suy dẫn của phần 3 của @prop:fnd-quantifier-negation, của @prop:fnd-exchange và của @prop:fnd-group-identity theo định dạng văn bản của @sec:fnd-checking, và kiểm tra chúng bằng `CheckFO` của examples/F2/nd. Rồi viết một hàm tính số $q$ của @prop:fnd-check cho một phép suy dẫn. Đổi một biến trong mỗi phép suy dẫn để một điều kiện bị vi phạm, và đọc thông báo của bộ kiểm tra.
:::

::: exercise exr:fnd-soundness-rules {level=3}
Quyết định xem quy tắc nào giữ chân lý, theo nghĩa của chứng minh của @thm:fnd-soundness. Chứng minh điều đó, hoặc cho một phản ví dụ.

1. Từ $\forall x \, \varphi$ suy ra $\forall y \, \varphi[y/x]$, với $y$ không xuất hiện trong $\varphi$.
2. ${\exists}\mathrm{E}$ với một biến mới: từ $\exists x \, \varphi$ và một phép suy dẫn của $\psi$ từ $[\varphi[y/x]]$, suy ra $\psi$. Ở đây $y$ thế được cho $x$ trong $\varphi$ và không tự do trong $\psi$, trong $\exists x \, \varphi$ hay trong một giả thiết mở khác của tiền đề thứ hai.
3. ${\exists}\mathrm{E}$ không có điều kiện trên $\psi$: $x$ không tự do trong một giả thiết mở khác của tiền đề thứ hai, và có thể tự do trong $\psi$.
:::

::: exercise exr:fnd-deduction-free {level=3}
Với một tập $\Gamma$ các công thức, cho $\Gamma^{\forall}$ là tập các bao đóng phổ dụng của các phần tử của nó, và viết $\Gamma \vdash_{\mathrm{G}} \varphi$ khi $\Gamma^{\forall} \vdash \varphi$. Cách này đọc mỗi giả thiết là bao đóng phổ dụng của nó.

1. Chỉ ra rằng $P(x) \vdash_{\mathrm{G}} \forall x \, P(x)$ và $\nvdash_{\mathrm{G}} P(x) \to \forall x \, P(x)$. Vậy định lý suy diễn không đúng với $\vdash_{\mathrm{G}}$.
2. Chứng minh rằng $\Gamma \cup \{\sigma\} \vdash_{\mathrm{G}} \varphi$ khi và chỉ khi $\Gamma \vdash_{\mathrm{G}} \sigma \to \varphi$, với mỗi câu $\sigma$.
3. Chứng minh: nếu $\Gamma \vdash_{\mathrm{G}} \varphi$, thì mỗi cấu trúc thỏa mỗi phần tử của $\Gamma$ dưới mọi phép gán đều thỏa $\varphi$ dưới mọi phép gán.
:::

::: exercise exr:fnd-renaming {level=3}
1. Chứng minh @prop:fnd-renaming.
2. Chứng minh: nếu $\vdash \varphi \leftrightarrow \psi$, thì $\vdash \forall x \, \varphi \leftrightarrow \forall x \, \psi$ và $\vdash \exists x \, \varphi \leftrightarrow \exists x \, \psi$.
3. Kết luận, bằng quy nạp theo công thức, rằng việc đổi tên một biến ràng buộc bên trong một công thức, như trong @prop:fol-renaming, cho một công thức $\varphi'$ với $\vdash \varphi \leftrightarrow \varphi'$.
:::

::: exercise exr:fnd-drinker-intuitionistic {level=3}
Một suy diễn bậc nhất trực giác không dùng RAA. Một *mô hình Kripke* cho ngôn ngữ $\{D\}$ có các thế giới $w_0 \leq w_1$, miền $\{a\}$ tại $w_0$ và $\{a, b\}$ tại $w_1$, và các sự kiện nguyên tử $D(a)$ tại $w_0$ và tại $w_1$ và không có sự kiện nào khác. Quan hệ cưỡng bức được định nghĩa như sau. Một thế giới $w$ cưỡng bức $D(d)$, viết là $w \Vdash D(d)$, khi $D(d)$ là một sự kiện tại $w$. Nó cưỡng bức $\varphi \to \psi$ khi mỗi $w' \geq w$ cưỡng bức $\varphi$ đều cưỡng bức $\psi$. Nó cưỡng bức $\forall y \, \varphi$ khi mỗi $w' \geq w$ cưỡng bức $\varphi(d)$ với mỗi $d$ trong miền của $w'$. Nó cưỡng bức $\exists x \, \varphi$ khi nó cưỡng bức $\varphi(d)$ với một $d$ nào đó trong miền của chính nó. Các sách về logic trực giác chứng minh rằng một câu có một suy diễn trực giác thì được cưỡng bức tại mỗi thế giới của mỗi mô hình Kripke; hãy coi điều này là đã biết. Chỉ ra rằng $w_0$ không cưỡng bức công thức người uống rượu, nên công thức này không có suy diễn trực giác nào. $w_0$ có cưỡng bức $\neg \neg \exists x \, (D(x) \to \forall y \, D(y))$ không?
:::

::: exercise exr:fnd-hilbert {level=3}
Một hệ Hilbert cho logic bậc nhất có các công thức được dựng bằng $\to$, $\bot$, $\forall$ và $=$. Các tiên đề của nó là H1, H2 và H3 của @def:pnd-hilbert-system cho các công thức này, và thêm bốn tiên đề nữa. (Q1) là $\forall x \, \varphi \to \varphi[t/x]$ với $t$ thế được cho $x$ trong $\varphi$. (Q2) là $\forall x \, (\psi \to \varphi) \to (\psi \to \forall x \, \varphi)$ với $x$ không tự do trong $\psi$. (E1) là $x = x$, và (E2) là $x = y \to (\varphi[x/z] \to \varphi[y/z])$ với $x$ và $y$ thế được cho $z$ trong $\varphi$. Hai quy tắc của nó là modus ponens và tổng quát hóa, quy tắc suy ra $\forall x \, \varphi$ từ $\varphi$ mà không có điều kiện nào.

1. Suy dẫn mỗi tiên đề trong suy diễn tự nhiên.
2. Chứng minh: nếu $\vdash_{\mathrm{H}} \varphi$, thì $\vdash \varphi$.
3. Chỉ ra rằng $P(x) \vdash_{\mathrm{H}} \forall x \, P(x)$ và $P(x) \nvdash \forall x \, P(x)$.
4. Chứng minh định lý suy diễn cho $\vdash_{\mathrm{H}}$ ở dạng: nếu $\Gamma \cup \{\sigma\} \vdash_{\mathrm{H}} \varphi$ với một câu $\sigma$, thì $\Gamma \vdash_{\mathrm{H}} \sigma \to \varphi$.
:::

::: exercise exr:fnd-gentzen {level=4 source=gentzen1935}
Trong hệ tính toán của [@gentzen1935], các biến tự do và các biến ràng buộc lấy từ hai danh sách rời nhau, viết là $a, b, \dots$ và $x, y, \dots$. Xét biến thể sau của hệ tính toán của ta: ${\forall}\mathrm{I}$ suy ra $\forall x \, \varphi[x/a]$ từ $\varphi$, trong đó biến riêng $a$ không xuất hiện trong $\forall x \, \varphi[x/a]$ hay trong một giả thiết mở của tiền đề, và ${\exists}\mathrm{E}$ thay đổi theo cùng cách.

1. Chỉ ra rằng mỗi bước ${\forall}\mathrm{I}$ và ${\exists}\mathrm{E}$ của biến thể có thể được thay bằng một vài bước của hệ tính toán của ta, với @prop:fnd-renaming.
2. Chỉ ra rằng $\Gamma \vdash \sigma$ trong hệ tính toán của ta cho các câu kéo theo cùng khẳng định đó trong biến thể.
3. Một phép suy dẫn có tính chất công thức con khi mỗi công thức trong nó là một thể hiện $\chi[t_1/x_1, \dots]$ của một công thức con $\chi$ của kết luận hoặc của một giả thiết mở. Kiểm tra rằng phép suy dẫn của @prop:fnd-exchange có tính chất này và phép suy dẫn của @fig:fnd-drinker thì không.
:::

::: exercise exr:fnd-vandalen {level=4 source=vandalen2013}
So sánh các quy tắc cho đẳng thức với các quy tắc của [@vandalen2013]. Cho ${=}\mathrm{E}_{\mathrm{at}}$ là ${=}\mathrm{E}$ chỉ cho các công thức nguyên tử $\varphi$. Chứng minh rằng ${=}\mathrm{I}$ và ${=}\mathrm{E}_{\mathrm{at}}$, cùng với các quy tắc khác của chương này, suy dẫn ra mỗi thể hiện của ${=}\mathrm{E}$. Dùng quy nạp theo $\varphi$, và tại một lượng từ dùng @prop:fnd-renaming để giữ $t$ và $u$ không bị bắt.
:::
