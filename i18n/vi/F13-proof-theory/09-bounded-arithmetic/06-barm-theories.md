---
title: "Các lý thuyết của Buss"
source: content/F13-proof-theory/09-bounded-arithmetic/06-barm-theories.md
source_hash: "5a80c3cf"
translator: agent
reviewed_by: ""
---

Một phép quy nạp thông thường từ 0 đến $x$ là một dây chuyền gồm $x$ bước. Với một số có 100 chữ số, không chương trình nào đi theo được dây chuyền ấy. Bây giờ ta thay nó bằng một dây chuyền có một bước cho mỗi chữ số. Tiên đề này yếu hơn bao nhiêu? Nó không mạnh hơn quy nạp thông thường cho cùng các công thức, và khi có thêm một lượng từ thì nó không yếu hơn.

## Lý thuyết nền

Cả hai loại lý thuyết có cùng một nền, là lý thuyết $\mathsf{BFP}$ trong ngôn ngữ của @sec:barm-formulas. Mọi tiên đề của nó đều là các công thức không có lượng từ:

1. các đẳng thức định nghĩa của mọi ký hiệu: với các phép chiếu, $2x$ và $c$ là các đẳng thức quen thuộc, và với một phép hợp là $f(\vec{x}) = h(g_1(\vec{x}), \dots, g_m(\vec{x}))$. Với đệ quy bị chặn theo ký hiệu, đó là $f(\vec{x}, 0) = g(\vec{x})$ và, khi $z \ne 0$ và $v = h(\vec{x}, z, f(\vec{x}, \lfloor z / 2 \rfloor))$, hai trường hợp $f(\vec{x}, z) = v$ nếu $v \le k(\vec{x}, z)$, và $f(\vec{x}, z) = k(\vec{x}, z)$ nếu $v > k(\vec{x}, z)$. Với các hàm cơ sở còn lại, ta lấy các luật trong 2 và 3;
2. các luật của $0, S, +, \cdot, \le$ trong $\mathbb{N}$: các luật của một nửa vành được sắp với thứ tự toàn phần và phần tử nhỏ nhất $0$, cùng với $S(x) = x + 1$ và $x < S(y) \leftrightarrow x \le y$. Tiếp theo, $x + (y \mathbin{\dot{-}} x) = y$ khi $x \le y$, và $y \mathbin{\dot{-}} x = 0$ khi $y \le x$; $x = 2 \lfloor x / 2 \rfloor + (x \bmod 2)$ với $x \bmod 2 \le 1$; và $x = \mathrm{div}(x, y) \cdot y + \mathrm{rem}(x, y)$ với $\mathrm{rem}(x, y) < y$ khi $y \ne 0$;
3. cho các độ dài: $|0| = 0$, và $|z| = S(|\lfloor z / 2 \rfloor|)$ khi $z \ne 0$; $0 \mathbin{\#} 1 = 1$, và $x \mathbin{\#} 1 = 2 \cdot (\lfloor x / 2 \rfloor \mathbin{\#} 1)$ khi $x \ne 0$; $x < x \mathbin{\#} 1$; $x \mathbin{\#} 0 = 1$, và $x \mathbin{\#} y = (x \mathbin{\#} \lfloor y / 2 \rfloor) \cdot (x \mathbin{\#} 1)$ khi $y \ne 0$; $|x|$ và $x \mathbin{\#} y$ không giảm khi $x$ hoặc $y$ tăng;
4. cho việc cắt các số: $\mathrm{sh}(x, x) = 0$; với số $\mathrm{top}(x, u)$ do $u$ chữ số đầu của $x$ tạo thành, $\mathrm{top}(x, 0) = 0$, $\mathrm{top}(x, u) = x$ khi $u \ge |x|$, và $\lfloor \mathrm{top}(x, S(u)) / 2 \rfloor = \mathrm{top}(x, u)$ khi $u < |x|$;
5. cho các cặp: $\langle y, z \rangle = (y + z) \cdot (y + z) + y$ không giảm khi $y$ hoặc $z$ tăng; $\ell(\langle y, z \rangle) = y$ và $r(\langle y, z \rangle) = z$.

Mọi tiên đề đều đúng đối với các số tự nhiên. Danh sách này có những gì mà các chứng minh trong chương này dùng, và nó không phải là một danh sách tối thiểu. Từ cặp $n$, ta được $y + z$ dưới dạng căn bậc hai nguyên của $n$, nên $\ell$ và $r$ thuộc $\mathsf{FP}$.

Ở đây phép cắt giá trị có ích. Với mỗi ký hiệu $f$, lý thuyết $\mathsf{BFP}$ *chứng minh* $f(\vec{x}) \le b_f(\vec{x})$ với một hạng thức $b_f$ nào đó có các ký hiệu $0, S, +, \cdot, \#$. Ta thấy điều này bằng quy nạp theo định nghĩa của $f$. Với một phép đệ quy, các tiên đề nói rằng $f \le g + k$, nên $b_g + b_k$ dùng được. Với một phép hợp, hãy đặt các cận của những hàm bên trong vào cận của hàm bên ngoài. Các cận không giảm khi các đối số của chúng tăng.

::: lemma lem:barm-closure (Gộp các lượng từ) {lean="none: Mathlib không có các lớp công thức bị chặn cho ngôn ngữ này"}
Cho $i \ge 1$. Sai khác một phép tương đương trong $\mathsf{BFP}$, các điều sau đúng.

1. Nếu $A$ và $B$ thuộc $\Sigma^b_i$ thì $A \wedge B$, $A \vee B$ và $\exists y \le t \, A$ cũng thuộc $\Sigma^b_i$. Nếu $A$ và $B$ thuộc $\Pi^b_i$ thì $A \wedge B$, $A \vee B$ và $\forall y \le t \, A$ cũng thuộc $\Pi^b_i$.
2. Một tổ hợp của các công thức $\Sigma^b_i$ bằng $\neg$, $\wedge$, $\vee$, $\rightarrow$ thì thuộc $\Sigma^b_{i + 1}$ và thuộc $\Pi^b_{i + 1}$.
:::

::: proof

1. Ta chứng minh bằng quy nạp theo $i$. Các khẳng định cho $\Pi^b_i$ suy ra từ các khẳng định cho $\Sigma^b_i$ bằng phép phủ định. Nhờ một lượng từ không có tác dụng gì, chẳng hạn $\exists y \le 0$, mỗi công thức thuộc $\Sigma^b_i$ có được dạng $\exists y \le s \, C$ với $C$ thuộc $\Pi^b_{i - 1}$. Bây giờ ta dùng một số để chứa cả một cặp nhân chứng. Công thức $\exists y \le s \, C(y) \, \wedge \, \exists z \le t \, D(z)$ tương đương với
$$ \exists u \le \langle s, t \rangle \; \bigl( \ell(u) \le s \wedge r(u) \le t \wedge C(\ell(u)) \wedge D(r(u)) \bigr) . $$
Phần trong ngoặc thuộc $\Pi^b_{i - 1}$: khi $i = 1$, vì phần ấy không có lượng từ, và khi $i > 1$, theo giả thiết quy nạp. Với $\vee$, hãy viết $(\ell(u) \le s \wedge C(\ell(u))) \vee (r(u) \le t \wedge D(r(u)))$ trong ngoặc. Cách này cũng dùng được cho $\exists y \le t \, \exists z \le s(y) \, C(y, z)$, với cận $\langle t, b_s(t) \rangle$, vì $s(y) \le b_s(y) \le b_s(t)$.

2. Hai lớp $\Sigma^b_i$ và $\Pi^b_i$ đều được chứa trong $\Sigma^b_{i + 1}$ và trong $\Pi^b_{i + 1}$. Hãy đẩy các phép phủ định vào bên trong và dùng phần 1 cho $i + 1$.
:::

## Quy nạp theo các chữ số

::: definition def:barm-polynomial-induction (Quy nạp đa thức) {lean="none: Mathlib có nguyên lý quy nạp theo các chữ số nhị phân, nhưng không có lý thuyết nào lấy nó làm lược đồ"}
**Quy nạp đa thức** cho một công thức $A(x)$, có thể có tham số, là tiên đề
$$ A(0) \; \wedge \; \forall x \, \bigl( A(\lfloor x / 2 \rfloor) \rightarrow A(x) \bigr) \; \rightarrow \; \forall x \, A(x) . $$ {#eq:barm-pind}
:::

Tiên đề này đúng đối với các số tự nhiên, theo phép quy nạp mạnh, vì $\lfloor x / 2 \rfloor < x$ khi $x > 0$. Để đến được 37, ta đi qua các số do những chữ số đầu của 37 tạo thành: $0, 1, 2, 4, 9, 18, 37$. Đó là 6 bước, chứ không phải 37 bước (@fig:barm-induction).

::: figure fig:barm-induction {fig=f13-barm-induction width=0.95}
Hai con đường từ 0 đến 37. Hàng trên có 37 bước, mỗi bước dài một đơn vị. Hàng dưới có sáu bước, một bước cho mỗi chữ số nhị phân của 37, số được viết là 100101 theo hệ nhị phân. Mỗi bước nhân đôi số đang có, và cộng thêm một nếu chữ số mới là 1.
:::

::: definition def:barm-theories (Các lý thuyết $\mathsf{S}^i_2$ và $\mathsf{T}^i_2$) {lean="none: Mathlib không có các lý thuyết của số học bị chặn"}
Cho $i \ge 1$. Lý thuyết $\mathsf{S}^i_2$ là $\mathsf{BFP}$ cùng với quy nạp đa thức cho mọi công thức $\Sigma^b_i$. Lý thuyết $\mathsf{T}^i_2$ là $\mathsf{BFP}$ cùng với quy nạp thông thường, $A(0) \wedge \forall x \, (A(x) \rightarrow A(S(x))) \rightarrow \forall x \, A(x)$, cho mọi công thức $\Sigma^b_i$.
:::

Các tên này là của Buss. Các lý thuyết của ông chỉ có số ít ký hiệu trong @rem:barm-buss-language và một danh sách hữu hạn các tiên đề cơ bản. Với $i \ge 1$, các lý thuyết $\mathsf{S}^i_2$ và $\mathsf{T}^i_2$ của ông định nghĩa được mọi hàm thuộc $\mathsf{FP}$. Nếu ta thêm ký hiệu cho các hàm này và dùng các ký hiệu ấy trong các phép quy nạp, thì không có định lý mới nào xuất hiện trong ngôn ngữ cũ [@buss1998fragments, Mục 1.3.3 và 1.3.4]. Các tiên đề của $\mathsf{BFP}$ cũng chứng minh được ở đó, bằng các phép quy nạp theo các chữ số. Vậy các lý thuyết của ta và của ông chứng minh cùng những câu, nếu chỉ xét các câu với các ký hiệu của ông.

## Một ví dụ: căn bậc hai

::: example ex:barm-square-root (Mỗi số có một căn bậc hai nguyên)
Ta chỉ ra trong $\mathsf{S}^1_2$ rằng $\exists y \le x \, R(x, y)$ đúng với mọi $x$, trong đó $R$ là công thức của @eq:barm-root. Chứng minh thường gặp đi từ $x$ đến $x + 1$: căn bậc hai giữ nguyên hoặc tăng thêm một. Đó là một chứng minh trong $\mathsf{T}^1_2$.

Đối với một phép quy nạp theo các chữ số, ta cần một bước đi từ một số ngắn hơn. Hãy bỏ đi *hai* chữ số: đặt $q = \lfloor x / 4 \rfloor$ và gọi $s$ là căn bậc hai nguyên của $q$, nên $s^2 \le q < (s + 1)^2$. Khi đó
$$ (2s)^2 = 4 s^2 \le 4q \le x < 4 (q + 1) \le 4 (s + 1)^2 = (2s + 2)^2 . $$
Vậy căn bậc hai nguyên của $x$ là $2s$ hoặc $2s + 1$, và một phép thử quyết định.

Nhưng quy nạp đa thức chỉ cho ta $\lfloor x / 2 \rfloor$ chứ không cho $\lfloor x / 4 \rfloor$. Vì vậy ta mang theo hai căn bậc hai. Cho $A(x)$ là $\exists y \le x \, R(x, y)$, và cho $B(x)$ là $A(x) \wedge A(\lfloor x / 2 \rfloor)$. Công thức $B(x)$ thuộc $\Sigma^b_1$ theo @lem:barm-closure. Ta có $B(0)$, vì 0 là căn bậc hai của 0. Nếu $B(\lfloor x / 2 \rfloor)$ đúng thì $\lfloor x / 2 \rfloor$ và $\lfloor x / 4 \rfloor$ có căn bậc hai nguyên. Căn thứ hai cho một căn bậc hai nguyên của $x$ như ở trên, và do đó cho $B(x)$. Với $x = 99$, điều xảy ra là như sau:

| số | 0 | 1 | 3 | 6 | 12 | 24 | 49 | 99 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| căn | 0 | 1 | 1 | 2 | 3 | 4 | 7 | 9 |

Căn 9 của 99 đến từ căn 4 của 24: đó là 8 hoặc 9, và $81 \le 99$.
:::

## Quy nạp thông thường cho ta quy nạp đa thức

::: proposition prop:barm-s-in-t (Lý thuyết $\mathsf{T}^i_2$ chứng minh $\mathsf{S}^i_2$) {lean="none: Mathlib không có các lý thuyết của số học bị chặn"}
Cho $i \ge 1$. Lý thuyết $\mathsf{T}^i_2$ chứng minh quy nạp đa thức cho mọi công thức $\Sigma^b_i$.
:::

::: proof
Cho $A$ thuộc $\Sigma^b_i$. Giả sử $A(0)$ đúng và $A(\lfloor x / 2 \rfloor)$ kéo theo $A(x)$ với mỗi $x$. Cố định một số $a$. Ta chứng minh $A(\mathrm{top}(a, u))$ bằng quy nạp thông thường theo $u$. Công thức này thuộc $\Sigma^b_i$, vì ta chỉ thay $x$ bằng một hạng thức.

Với $u = 0$, công thức ấy là $A(0)$. Giả sử nó đúng với $u$. Nếu $u < |a|$ thì $\mathrm{top}(a, u)$ là một nửa của $\mathrm{top}(a, S(u))$, và giả thiết về $A$ cho ta $A(\mathrm{top}(a, S(u)))$. Nếu $u \ge |a|$ thì cả hai số đều là $a$. Vậy công thức đúng với mọi $u$. Với $u = |a|$, nó là $A(a)$.
:::

## Thêm một lượng từ để đi được con đường dài

Theo chiều ngược lại, ta phải leo từ 0 đến $a$ bằng các bước dài một đơn vị, trong khi chỉ có khoảng $|a|$ bước của quy nạp đa thức. Mẹo ở đây là nói về các *bước nhảy*. Nếu $A$ vẫn đúng sau mỗi bước nhảy dài $u$ thì $A$ vẫn đúng sau mỗi bước nhảy dài $2u$, vì đó là hai bước nhảy dài $u$.

Cụm từ “với mỗi điểm xuất phát $x$” là một lượng từ mới, loại $\forall$. Vì vậy ta cần quy nạp đa thức cho các công thức $\Pi^b_{i + 1}$.

::: lemma lem:barm-pi-induction (Đi xuống) {lean="none: Mathlib không có các lý thuyết của số học bị chặn"}
Cho $j \ge 1$. Lý thuyết $\mathsf{S}^j_2$ chứng minh quy nạp đa thức cho mọi công thức $\Pi^b_j$.
:::

::: proof
Cho $C$ thuộc $\Pi^b_j$, với $C(0)$ và $C(\lfloor x / 2 \rfloor) \rightarrow C(x)$ với mọi $x$. Giả sử $C(a)$ sai. Khi đó $C(\lfloor a / 2 \rfloor)$ cũng sai, và cứ thế đi xuống đến 0. Đây là một phép quy nạp cho công thức $\Sigma^b_j$ là $D(w) := \neg C(\mathrm{sh}(a, w))$, trong đó $\mathrm{sh}(a, w)$ là $a$ bỏ đi $|w|$ chữ số cuối.

Ta có $D(0)$, vì $\mathrm{sh}(a, 0) = a$. Cho $w > 0$, và giả sử $D(\lfloor w / 2 \rfloor)$ đúng. Theo định nghĩa của $\mathrm{sh}$ trong @ex:barm-addition, $\mathrm{sh}(a, w)$ là một nửa của $\mathrm{sh}(a, \lfloor w / 2 \rfloor)$. Nếu $C$ sai với một số thì $C$ sai với một nửa của số ấy. Vậy $D(w)$ đúng. Theo quy nạp đa thức, ta có $D(a)$. Nhưng $\mathrm{sh}(a, a) = 0$, nên $C(0)$ sai, mâu thuẫn.
:::

::: theorem thm:barm-t-in-s (Lý thuyết $\mathsf{S}^{i + 1}_2$ chứng minh $\mathsf{T}^i_2$) {lean="none: Mathlib không có các lý thuyết của số học bị chặn"}
Cho $i \ge 1$. Lý thuyết $\mathsf{S}^{i + 1}_2$ chứng minh quy nạp thông thường cho mọi công thức $\Sigma^b_i$.
:::

::: proof
Cho $A$ thuộc $\Sigma^b_i$, với $A(0)$ và $A(x) \rightarrow A(S(x))$ với mọi $x$. Cố định một số $a$. Gọi $C(u)$ là mệnh đề nói rằng $A$ vẫn đúng sau mỗi bước nhảy dài $u$ mà không đi quá $a$:
$$ C(u) \; := \; \forall x \le a \; \bigl( x + u \le a \wedge A(x) \; \rightarrow \; A(x + u) \bigr) . $$ {#eq:barm-jump}
Theo phần 2 của @lem:barm-closure, công thức trong ngoặc thuộc $\Pi^b_{i + 1}$, và theo phần 1, $C(u)$ cũng vậy. Do đó, theo @lem:barm-pi-induction, ta được dùng quy nạp đa thức cho $C$.

Ta có $C(0)$. Bây giờ cho $u > 0$ và $e = \lfloor u / 2 \rfloor$, và giả sử $C(e)$ đúng. Cho $x + u \le a$ và $A(x)$. Vì $x + e \le a$ nên ta có $A(x + e)$ theo $C(e)$. Ta cũng có $(x + e) + e \le a$, nên $C(e)$ với điểm xuất phát $x + e$ cho ta $A(x + 2e)$. Nếu $u$ chẵn thì $u = 2e$ và ta đã xong. Nếu $u$ lẻ thì $u = 2e + 1$, và một bước theo giả thiết về $A$ dẫn từ $x + 2e$ đến $x + u$. Vậy $C(u)$ đúng.

Theo quy nạp đa thức, $C(a)$ đúng. Với $x = 0$, nó nói rằng $A(0)$ kéo theo $A(a)$.
:::

Vậy hai loại lý thuyết cùng tạo thành một cái thang (@fig:barm-theories):
$$ \mathsf{S}^1_2 \subseteq \mathsf{T}^1_2 \subseteq \mathsf{S}^2_2 \subseteq \mathsf{T}^2_2 \subseteq \cdots $$ {#eq:barm-ladder}
Hợp của chúng được gọi là $\mathsf{S}_2$ hoặc $\mathsf{T}_2$. Lý thuyết này có phép quy nạp cho mọi công thức bị chặn của ngôn ngữ của ta, vì mỗi công thức như vậy tương đương với một công thức thuộc một lớp $\Sigma^b_i$ nào đó.

::: figure fig:barm-theories {fig=f13-barm-theories width=0.9}
Cái thang của các lý thuyết. Mỗi bước từ $\mathsf{S}^i_2$ đến $\mathsf{T}^i_2$ giữ nguyên các công thức và làm cho phép quy nạp dài hơn. Mỗi bước từ $\mathsf{T}^i_2$ đến $\mathsf{S}^{i + 1}_2$ thêm một lượng từ và làm cho phép quy nạp ngắn trở lại. Chưa có bước nào mà người ta biết được nó có thêm định lý mới hay không.
:::

Trong cái thang của các $\mathsf{I}\Sigma_n$ ở Chương 8, mỗi bước đều là bao hàm thực sự (@thm:frag-strict). Ở đây chưa ai biết điều này cho bất kỳ bước nào, và @sec:barm-complexity giải thích điều gì phụ thuộc vào nó.

::: check chk:barm-theories

1. Trên đường đến 100, quy nạp đa thức đi qua những số nào?
2. Vì sao $B(x)$ trong @ex:barm-square-root là một phép hội, chứ không chỉ là $A(x)$?
3. Trong chứng minh của @thm:barm-t-in-s, vì sao $C$ cần một lượng từ phổ dụng trên điểm xuất phát $x$?
:::
