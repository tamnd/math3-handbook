---
title: Đẳng thức
source: content/F2-logic/06-first-order-deduction/03-fnd-equality.md
source_hash: "68c6c179"
translator: agent
reviewed_by: ""
---

Ký hiệu $=$ thuộc về mỗi ngôn ngữ bậc nhất, và mỗi cấu trúc đọc nó là quan hệ đồng nhất (@def:fol-satisfaction). Vì vậy các quy tắc của nó thuộc về logic, như các quy tắc cho các phép nối. Hai quy tắc là đủ: mỗi hạng thức bằng chính nó, và các thứ bằng nhau có thể thay cho nhau.

::: definition def:fnd-equality-rules (Các quy tắc cho đẳng thức)
Cho $t$ và $u$ là các hạng thức, $x$ là một biến và $\varphi$ là một công thức trong đó $t$ và $u$ thế được cho $x$.

1. Quy tắc ${=}\mathrm{I}$ không có tiền đề nào và có kết luận $t = t$.
2. Quy tắc ${=}\mathrm{E}$ suy ra $\varphi[u/x]$ từ $t = u$ và $\varphi[t/x]$.

$$ \dfrac{\phantom{t}}{t = t}\ {=}\mathrm{I} \qquad \dfrac{t = u \quad \varphi[t/x]}{\varphi[u/x]}\ {=}\mathrm{E} $$
Hai quy tắc này là **các quy tắc cho đẳng thức**.
:::

::: lean def:fnd-equality-rules
:::

Trong ${=}\mathrm{E}$, công thức $\varphi$ dùng $x$ để đánh dấu những chỗ mà $u$ thay cho $t$. Các lần xuất hiện khác của $t$ có thể giữ nguyên. @fig:fnd-equality cho thấy một bước: từ $y = z$ và $f(y) \cdot y = e$, với $\varphi$ là công thức $f(x) \cdot y = e$, quy tắc cho $f(z) \cdot y = e$. Chỉ có lá $y$ bên dưới $f$ thay đổi.

::: figure fig:fnd-equality {fig=f2-fnd-equality width=0.95}
Quy tắc ${=}\mathrm{E}$ như việc thay một lá của một cây hạng thức. Công thức $\varphi$, ở đây là $f(x) \cdot y = e$, có $x$ ở lá cần thay. Hai thể hiện của nó là $\varphi[y/x]$, tiền đề, và $\varphi[z/x]$, kết luận. Lá $y$ thứ hai không được đánh dấu trong $\varphi$, nên nó giữ nguyên.
:::

Điều kiện trên $\varphi$ loại trừ việc bắt biến, như trong ${\forall}\mathrm{E}$. Từ $x = y$ và $\forall y \, P(x)$, công thức $\varphi = \forall y \, P(z)$ với dấu đánh dấu $z$ sẽ cho $\forall y \, P(y)$. Hạng thức $y$ không thế được cho $z$ trong $\varphi$, nên bước này không được phép. Điều đó là đúng: trong cấu trúc với $\{0, 1\}$ và $P = \{0\}$, dưới $x = y = 0$, cả hai tiền đề đều đúng còn $\forall y \, P(y)$ sai.

::: proposition prop:fnd-equality-derived (Tính đối xứng, tính bắc cầu và tính tương đẳng)
Với mọi hạng thức $t$, $u$, $v$, $t_1, \dots, t_n$ và $u_1, \dots, u_n$, mỗi ký hiệu hàm $f$ và mỗi ký hiệu quan hệ $R$ có số ngôi $n$:

1. $t = u \vdash u = t$;
2. $t = u, u = v \vdash t = v$;
3. $t_1 = u_1, \dots, t_n = u_n \vdash f(t_1, \dots, t_n) = f(u_1, \dots, u_n)$;
4. $t_1 = u_1, \dots, t_n = u_n, R(t_1, \dots, t_n) \vdash R(u_1, \dots, u_n)$.
:::

::: proof
Cho $x$ là một biến không xuất hiện trong các hạng thức. Với phần 1, cho $\varphi$ là $x = t$. Khi đó $\varphi[t/x]$ là $t = t$, công thức mà ${=}\mathrm{I}$ cho, và $\varphi[u/x]$ là $u = t$:
$$ \dfrac{t = u \qquad \dfrac{\phantom{t}}{t = t}\ {=}\mathrm{I}}{u = t}\ {=}\mathrm{E} $$
Với phần 2, cho $\varphi$ là $t = x$. Từ $u = v$ và $\varphi[u/x]$, tức là $t = u$, quy tắc cho $\varphi[v/x]$, tức là $t = v$. Với phần 3, bắt đầu với $f(t_1, \dots, t_n) = f(t_1, \dots, t_n)$ theo ${=}\mathrm{I}$ và ở mỗi bước thay một đối số ở vế phải. Bước $i$ dùng $t_i = u_i$ và công thức $f(t_1, \dots, t_n) = f(u_1, \dots, u_{i-1}, x, t_{i+1}, \dots, t_n)$. Sau $n$ bước vế phải là $f(u_1, \dots, u_n)$. Phần 4 làm tương tự với $R(u_1, \dots, u_{i-1}, x, t_{i+1}, \dots, t_n)$ và tiền đề $R(t_1, \dots, t_n)$. Không công thức nào ở đây có lượng từ, nên mỗi hạng thức đều thế được.
:::

::: lean prop:fnd-equality-derived
:::

Vậy $=$ là một quan hệ tương đương được các ký hiệu hàm và ký hiệu quan hệ tôn trọng, và đó là tất cả những gì các quy tắc có thể nói về nó. Chương 7 dùng điều này: nó dựng các cấu trúc trong đó $=$ trước hết được đọc là một quan hệ tương đương loại này rồi sau đó được biến thành quan hệ đồng nhất.

## Suy diễn bậc nhất

Bây giờ ta có thể gom các quy tắc lại.

::: definition def:fnd-derivable (Suy diễn bậc nhất)
Cho $\mathcal{L}$ là một ngôn ngữ bậc nhất. Một **suy diễn bậc nhất** là một phép suy dẫn theo @def:pnd-derivation mà các công thức của nó là các công thức của $\mathcal{L}$ và các bước của nó là các thể hiện của các quy tắc của @fig:pnd-rule-chart, của @def:fnd-forall-rules, của @def:fnd-exists-rules hoặc của @def:fnd-equality-rules, cùng với các điều kiện của chúng. Các giả thiết mở của nó là các giả thiết mở theo @def:pnd-open-assumption. Với một tập $\Gamma$ các công thức và một công thức $\varphi$ của $\mathcal{L}$, $\Gamma \vdash \varphi$ có nghĩa là có một suy diễn bậc nhất có kết luận $\varphi$ và mọi giả thiết mở của nó nằm trong $\Gamma$.
:::

::: lean def:fnd-derivable
:::

@fig:fnd-quantifier-rules cho thấy sáu quy tắc mới. Quy nạp trên phép suy dẫn (@lem:pnd-induction-derivations) dùng được cho các suy diễn bậc nhất, với thêm một trường hợp cho mỗi quy tắc mới. Phép làm yếu (@prop:pnd-weakening) vẫn đúng với cùng chứng minh, vì một phép suy dẫn từ $\Gamma$ là một phép suy dẫn từ mỗi tập lớn hơn. Chứng minh của @prop:pnd-move-assumption chỉ dùng ${\to}\mathrm{I}$ và ${\to}\mathrm{E}$, hai quy tắc không có điều kiện nào, nên $\Gamma \cup \{\varphi\} \vdash \psi$ khi và chỉ khi $\Gamma \vdash \varphi \to \psi$. Phép cắt được suy ra: từ $\Gamma \vdash \varphi$ và $\Delta \cup \{\varphi\} \vdash \psi$ ta có $\Delta \vdash \varphi \to \psi$, và ${\to}\mathrm{E}$ cho $\Gamma \cup \Delta \vdash \psi$. Ghép phép suy dẫn của $\varphi$ vào các lá $\varphi$ cũng được, nhưng việc đó có thể phá một điều kiện phía trên các lá đó, và con đường này tránh được vấn đề. Các quy tắc dẫn xuất của Chương 3, như luật bài trung (@prop:pnd-excluded-middle), đúng cho mọi công thức bậc nhất.

::: figure fig:fnd-quantifier-rules {fig=f2-fnd-quantifier-rules width=0.95}
Các quy tắc cho $\forall$, $\exists$ và $=$, theo cách trình bày của @fig:pnd-rule-chart, với điều kiện của mỗi quy tắc ở bên dưới nó. Hai điều kiện biến riêng được tô màu.
:::

::: check chk:fnd-equality
1. Suy dẫn $x = y \vdash f(f(x)) = f(f(y))$ và $t = u, u = v \vdash v = t$.
2. Những công thức $\varphi$ nào cho bước từ $x = y$ và $R(x, x)$ tới $R(x, y)$, và những công thức nào cho $R(y, y)$?
3. Suy dẫn $\vdash \forall x \, \exists y \, (x = y)$.
:::
