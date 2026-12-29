---
title: "Phép nối đường và các luật của nó"
source: content/F11-homotopy-type-theory/02-paths-and-groupoid-laws/02-pths-concatenation.md
source_hash: "e91b9be4"
translator: agent
reviewed_by: ""
---

F7 định nghĩa hai phép toán trên đường, $\mathrm{trans}$ và $\mathrm{sym}$, và chứng minh các luật của chúng (@prop:idty-trans, @prop:idty-symm, @thm:idty-groupoid). Mục này đặt cho chúng các tên ngắn của lý thuyết kiểu đồng luân và xét các luật ở cao hơn một tầng. Định nghĩa chính xác có ý nghĩa quan trọng, vì nó quyết định luật nào đúng theo định nghĩa.

::: definition def:pths-concatenation (Phép nối và nghịch đảo) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $A$ là một kiểu và $x, y, z : A$. Với $p : x = y$ và $q : y = z$, **phép nối đường** $p \bullet q : x = z$ là $\mathrm{trans}(p, q)$ của @prop:idty-trans. Nó được định nghĩa bằng quy nạp đường có gốc theo $q$ (@thm:mltt-based-induction), với quy tắc tính
$$p \bullet \mathrm{refl}_y \equiv p.$$
Với $p : x = y$, nghịch đảo $p^{-1} : y = x$ là $\mathrm{sym}(p)$ của @prop:idty-symm. Nó được định nghĩa bằng quy nạp đường theo $p$, với $\mathrm{refl}_x^{-1} \equiv \mathrm{refl}_x$.
:::

Ta đọc $p \bullet q$ là “trước hết $p$, rồi $q$”. Thứ tự này ngược với thứ tự trong hợp thành của các hàm.

Nói riêng, $\mathrm{refl} \bullet \mathrm{refl} \equiv \mathrm{refl}$. Nhưng $\mathrm{refl}_x \bullet q$ bị kẹt khi $q$ là một biến, vì quy tắc chỉ áp dụng được khi đường thứ hai là $\mathrm{refl}$.

::: pitfall pit:pths-book-concatenation (Cuốn sách năm 2013 dùng một phép nối khác)
Cuốn sách [@hottbook2013, Section 2.1] định nghĩa $p \bullet q$ bằng quy nạp theo cả hai đường. Khi đó chỉ có $\mathrm{refl} \bullet \mathrm{refl} \equiv \mathrm{refl}$ đúng theo định nghĩa, và cả hai luật đơn vị đều cần một đường. Ở đây luật đơn vị bên phải đúng theo định nghĩa, còn luật đơn vị bên trái cần một đường. Khi bạn chép một công thức từ cuốn sách, đường hiệu chỉnh cho luật đơn vị bên phải ở đây chính là $\mathrm{refl}$. Đường hiệu chỉnh cho luật đơn vị bên trái thì vẫn còn. Một số tài liệu định nghĩa $\bullet$ bằng quy nạp theo đường thứ nhất. Khi đó $\mathrm{refl} \bullet q \equiv q$, và hai luật đơn vị đổi vai trò cho nhau.
:::

Các luật của @thm:idty-groupoid là các đường. Ta đặt tên cho hai luật dùng nhiều nhất. Luật đơn vị bên trái là một đường
$$\mathrm{lu}_q : \mathrm{refl}_y \bullet q = q$$
với mỗi $q : y = z$. Nó được định nghĩa bằng quy nạp đường có gốc theo $q$: khi $q \equiv \mathrm{refl}_y$, vế trái là $\mathrm{refl}_y \bullet \mathrm{refl}_y \equiv \mathrm{refl}_y$, và ta đặt $\mathrm{lu}_{\mathrm{refl}_y} := \mathrm{refl}_{\mathrm{refl}_y}$. Luật kết hợp là một đường
$$\mathrm{assoc}_{p,q,r} : p \bullet (q \bullet r) = (p \bullet q) \bullet r$$
với $p : w = x$, $q : x = y$ và $r : y = z$. Nó được định nghĩa bằng quy nạp đường có gốc theo $r$. Khi $r \equiv \mathrm{refl}_y$, cả hai vế đều là $p \bullet q$ theo quy tắc tính, và ta đặt $\mathrm{assoc}_{p,q,\mathrm{refl}_y} := \mathrm{refl}_{p \bullet q}$.

Các luật khác của @thm:idty-groupoid cho các đường $p \bullet p^{-1} = \mathrm{refl}_x$, $p^{-1} \bullet p = \mathrm{refl}_y$ và $(p^{-1})^{-1} = p$. Mỗi đường được định nghĩa bằng quy nạp đường theo $p$, với giá trị $\mathrm{refl}$ tại $\mathrm{refl}$.

## Luật giữa các luật

Một luật như $\mathrm{assoc}$ là một đường giữa các đường, nên ta có thể hỏi về các luật giữa những 2-đường như thế. Với bốn đường, có năm cách đặt dấu ngoặc, và $\mathrm{assoc}$ nối chúng thành một ngũ giác. Một chuỗi hai bước $\mathrm{assoc}$ và một chuỗi ba bước cùng nối một cặp đỉnh, và kết quả tiếp theo nói rằng hai chuỗi đó bằng nhau (@fig:pths-pentagon).

Để phát biểu kết quả này, ta cần $\mathrm{ap}$ của F7 (@prop:idty-ap): một hàm $F$ chuyển một đường $e : u = u'$ thành $\mathrm{ap}_F(e) : F(u) = F(u')$, với $\mathrm{ap}_F(\mathrm{refl}_u) \equiv \mathrm{refl}_{F(u)}$.

::: proposition prop:pths-pentagon (Ngũ giác) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $p : v = w$, $q : w = x$, $r : x = y$ và $s : y = z$. Viết $L(u) := p \bullet u$ với $u : w = z$ và $R(t) := t \bullet s$ với $t : v = y$. Khi đó hợp thành của hai bước
$$\mathrm{assoc}_{p, q, r \bullet s} \bullet \mathrm{assoc}_{p \bullet q, r, s}$$
bằng hợp thành của ba bước
$$\bigl(\mathrm{ap}_L(\mathrm{assoc}_{q,r,s}) \bullet \mathrm{assoc}_{p, q \bullet r, s}\bigr) \bullet \mathrm{ap}_R(\mathrm{assoc}_{p,q,r}).$$
Cả hai đều là 2-đường từ $p \bullet (q \bullet (r \bullet s))$ tới $((p \bullet q) \bullet r) \bullet s$.
:::

::: figure fig:pths-pentagon {fig=f11-pths-pentagon width=0.95}
Ngũ giác của @prop:pths-pentagon. Hai bước ở phía trên đi qua $(p \bullet q) \bullet (r \bullet s)$. Ba bước ở phía dưới đi qua $p \bullet ((q \bullet r) \bullet s)$ và $(p \bullet (q \bullet r)) \bullet s$. Mỗi mũi tên là một bước $\mathrm{assoc}$.
:::

Chứng minh dùng quy nạp theo hai trong bốn đường. Ta quy nạp theo $s$ trước. Bốn trong năm bước $\mathrm{assoc}$ có $s$ hoặc $r \bullet s$ làm đường cuối, và $\mathrm{assoc}$ tính được khi đường cuối của nó là $\mathrm{refl}$. Bước thứ năm, $\mathrm{assoc}_{p,q,r}$, cần quy nạp theo $r$.

::: proof
Cố định $p$ và $q$. Ta chứng minh phát biểu cho mọi $y$ và $r : x = y$, và cho mọi $z$ và $s : y = z$. Với $y$ và $r$ cố định, quy nạp đường có gốc theo $s$ cho phép ta lấy $z \equiv y$ và $s \equiv \mathrm{refl}_y$.

Với $s \equiv \mathrm{refl}_y$, vế hai bước được tính như sau. Trước hết $r \bullet \mathrm{refl} \equiv r$, nên bước thứ nhất của nó là $\mathrm{assoc}_{p,q,r}$. Bước thứ hai của nó là $\mathrm{assoc}_{p \bullet q, r, \mathrm{refl}} \equiv \mathrm{refl}$. Vậy vế hai bước là $\mathrm{assoc}_{p,q,r} \bullet \mathrm{refl} \equiv \mathrm{assoc}_{p,q,r}$.

Ở vế ba bước, $\mathrm{assoc}_{q,r,\mathrm{refl}} \equiv \mathrm{refl}$, nên $\mathrm{ap}_L(\mathrm{refl}) \equiv \mathrm{refl}$. Bước ở giữa là $\mathrm{assoc}_{p, q \bullet r, \mathrm{refl}} \equiv \mathrm{refl}$. Hàm $R$ bây giờ là $\lambda t.\, t \bullet \mathrm{refl}$, và $t \bullet \mathrm{refl} \equiv t$ đúng ở bên trong dấu $\lambda$, nên $R \equiv \mathrm{id}$. Vậy vế ba bước là $(\mathrm{refl} \bullet \mathrm{refl}) \bullet \mathrm{ap}_{\mathrm{id}}(\mathrm{assoc}_{p,q,r}) \equiv \mathrm{refl} \bullet \mathrm{ap}_{\mathrm{id}}(\mathrm{assoc}_{p,q,r})$.

Hạng thức $\mathrm{refl} \bullet \mathrm{ap}_{\mathrm{id}}(e)$ không tính tiếp được khi $e$ là một biến. Vì vậy ta quy nạp lần thứ hai. Mục tiêu còn lại là một phát biểu cho mọi $y$ và $r : x = y$. Theo quy nạp đường có gốc theo $r$, ta có thể lấy $y \equiv x$ và $r \equiv \mathrm{refl}_x$. Khi đó $\mathrm{assoc}_{p,q,\mathrm{refl}} \equiv \mathrm{refl}_{p \bullet q}$. Vế hai bước là $\mathrm{refl}_{p \bullet q}$. Vế ba bước là $\mathrm{refl} \bullet \mathrm{ap}_{\mathrm{id}}(\mathrm{refl}) \equiv \mathrm{refl} \bullet \mathrm{refl} \equiv \mathrm{refl}_{p \bullet q}$. Vậy $\mathrm{refl}_{\mathrm{refl}_{p \bullet q}}$ chứng minh mục tiêu.
:::

@exr:pths-pentagon-one thay lần quy nạp thứ hai bằng các luật $\mathrm{lu}$ và $\mathrm{ap}_{\mathrm{id}}(e) = e$.

## Luật giản ước

Trong một nhóm, từ $g h = g k$ suy ra $h = k$. Các đường cũng có luật này, và để chứng minh chỉ cần một lần quy nạp đường.

::: proposition prop:pths-cancel (Luật giản ước) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $x, y, z$ là các phần tử của một kiểu $A$.

1. Với $p : x = y$ và $q, r : y = z$, mỗi $h : p \bullet q = p \bullet r$ cho một đường $q = r$.
2. Với $q, r : x = y$ và $p : y = z$, mỗi $h : q \bullet p = r \bullet p$ cho một đường $q = r$.
3. Với $p : x = y$ và $q : y = x$, mỗi $h : p \bullet q = \mathrm{refl}_x$ cho một đường $q = p^{-1}$.
:::

::: proof

1. Ta chứng minh phát biểu cho mọi $y$ và $p : x = y$, và cho mọi $q$, $r$ và $h$. Theo quy nạp đường có gốc theo $p$, ta có thể lấy $p \equiv \mathrm{refl}_x$. Khi đó $h : \mathrm{refl} \bullet q = \mathrm{refl} \bullet r$, và $(\mathrm{lu}_q^{-1} \bullet h) \bullet \mathrm{lu}_r : q = r$.
2. Ta chứng minh phát biểu cho mọi $z$ và $p : y = z$, với $q$ và $r$ cố định. Theo quy nạp đường có gốc theo $p$, ta có thể lấy $p \equiv \mathrm{refl}_y$. Khi đó $q \bullet \mathrm{refl} \equiv q$ và $r \bullet \mathrm{refl} \equiv r$, nên chính $h$ có kiểu $q = r$. Không cần đường hiệu chỉnh nào.
3. Theo @thm:idty-groupoid, có một đường $c : p \bullet p^{-1} = \mathrm{refl}_x$. Khi đó $h \bullet c^{-1} : p \bullet q = p \bullet p^{-1}$, và phần 1 cho $q = p^{-1}$.
:::

Phần 1 và phần 2 của chứng minh không phải là ảnh gương của nhau, và lý do nằm ở định nghĩa của $\bullet$. Ở phần 2, phép quy nạp làm cho đường $p$ biến mất nhờ tính toán. Ở phần 1, nó để lại $\mathrm{refl} \bullet q$, và phải dùng $\mathrm{lu}$ để bỏ phần $\mathrm{refl}$ này đi.

::: check chk:pths-concatenation

1. Với một biến đường $p : x = y$, những hạng thức nào sau đây rút gọn được thành một hạng thức ngắn hơn: $p \bullet \mathrm{refl}_y$, $\mathrm{refl}_x \bullet p$, $(p \bullet \mathrm{refl}_y)^{-1}$?
2. $\mathrm{lu}_{\mathrm{refl}_y}$ là gì, và vì sao nó đúng kiểu?
3. Với $p : x = y$ và $q : y = z$, hãy mô tả một đường $((p \bullet q) \bullet q^{-1}) \bullet p^{-1} = \mathrm{refl}_x$, và nêu tên các luật mà nó dùng.
:::
