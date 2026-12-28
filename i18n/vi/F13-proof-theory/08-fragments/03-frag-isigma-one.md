---
title: "Một lượng từ đã là nhiều"
source: content/F13-proof-theory/08-fragments/03-frag-isigma-one.md
source_hash: "43bec2f6"
translator: agent
reviewed_by: ""
---

Ngôn ngữ của $\mathsf{I}\Sigma_1$ chỉ có các ký hiệu hàm $S$, $+$ và $\cdot$. Lý thuyết này nói về $2^x$ bằng cách nào? Công thức phải nói: có một dãy $1, 2, 4, \dots$ trong đó mỗi số gấp đôi số ngay trước nó, và $y$ đứng ở vị trí $x$. Vậy ta cần mã cho các dãy. Gödel đã tìm ra chúng (@thm:inc-beta). Ở đó, ta đã chứng minh bằng toán học thông thường rằng các mã tồn tại. Bây giờ chính lý thuyết phải chứng minh điều này, mà chỉ với phép quy nạp cho một $\exists$. Cuối cùng, mỗi hàm đệ quy nguyên thủy có một định nghĩa trong $\mathsf{I}\Sigma_1$.

## Các công thức mà lý thuyết quyết định

Một công thức là *$\Delta_1$ trong $\mathsf{I}\Sigma_1$* nếu nó là $\Sigma_1$ và cũng là $\Pi_1$ trong $\mathsf{I}\Sigma_1$. Ta nói rằng một công thức $F(\vec{x}, y)$ thuộc $\Sigma_1$ *định nghĩa một hàm* trong $\mathsf{I}\Sigma_1$ nếu $\mathsf{I}\Sigma_1$ chứng minh rằng với mọi $\vec{x}$ có đúng một $y$ với $F(\vec{x}, y)$.

::: lemma lem:frag-delta-one (Làm việc với các công thức $\Delta_1$) {lean="none: Mathlib không có các mảnh của số học"}

1. Các công thức $\Delta_1$ trong $\mathsf{I}\Sigma_1$ đóng đối với mọi phép nối và đối với các lượng từ bị chặn.
2. Lý thuyết $\mathsf{I}\Sigma_1$ có phép quy nạp và nguyên lý số nhỏ nhất cho các công thức này.
3. Nếu $F(\vec{x}, y)$ định nghĩa một hàm trong $\mathsf{I}\Sigma_1$ thì $F$ là $\Delta_1$. Nếu hơn nữa $B(y)$ là $\Delta_1$ thì công thức “giá trị $y$ của $F$ tại $\vec{x}$ thỏa mãn $B$” cũng là $\Delta_1$.
:::

::: proof

1. Đối với các phép nối, xem @sec:frag-principles, và đối với các lượng từ bị chặn, dùng @lem:frag-bounded với $m = 1$. Ta dùng được bổ đề này vì $\mathsf{I}\Sigma_1$ chứng minh $\mathsf{B}\Sigma_1$.
2. Mỗi công thức $\Delta_1$ tương đương với một công thức thuộc $\Sigma_1$, và ta có cả phép quy nạp lẫn nguyên lý số nhỏ nhất cho công thức ấy.
3. Công thức $F(\vec{x}, y)$ tương đương với $\forall z \, ( F(\vec{x}, z) \rightarrow z = y )$, và công thức này là $\Pi_1$. Công thức thứ hai viết được dưới dạng $\exists y \, ( F(\vec{x}, y) \wedge B(y) )$ và dưới dạng $\forall y \, ( F(\vec{x}, y) \rightarrow B(y) )$.
:::

## Mỗi dãy ngắn có một mã

Nhắc lại rằng $\beta(c, d, i)$ là số dư của $c$ khi chia cho $m_i = 1 + (i + 1) \cdot d$ (@def:inc-beta). Công thức $\beta(c, d, i) = y$ bị chặn, và $\mathsf{I}\Sigma_0$ chứng minh rằng có đúng một $y$ như vậy. Ta viết $u \equiv v \pmod m$ nếu $u$ và $v$ có cùng số dư khi chia cho $m$. Lý thuyết $\mathsf{I}\Sigma_0$ chứng minh các luật thông thường của đồng dư thức.

::: lemma lem:frag-coding (Mã của các dãy) {lean="none: Mathlib không có các mảnh của số học"}
Cho $F(x, y)$ là một công thức $\Sigma_1$, có thể có thêm các biến tự do khác. Lý thuyết $\mathsf{I}\Sigma_1$ chứng minh:
$$ \forall x \le n \; \exists y \, F(x, y) \rightarrow \exists c \, \exists d \; \forall x \le n \; F \bigl( x, \beta(c, d, x) \bigr) . $$
:::

Chứng minh trong F2 dùng định lý về các đồng dư thức đồng thời và một số tính chất của ước chung. Ở đây mỗi bước phải là một phép quy nạp cho một công thức đơn giản. Có bốn bước:

1. một cận $w$ cho mọi giá trị;
2. một số $d$ chia hết cho mọi số nhỏ;
3. nghịch đảo của $m_i$ theo môđun $m_j$, bằng một phép tính trực tiếp;
4. một phép quy nạp sửa $c$ ở từng vị trí, hết vị trí này đến vị trí khác.

::: proof
Hãy làm việc trong $\mathsf{I}\Sigma_1$ và giả sử $\forall x \le n \, \exists y \, F(x, y)$.

1. *Cận.* Theo phép thu thập cho $\Sigma_1$, có một $w$ với $\forall x \le n \, \exists y \le w \, F(x, y)$.

2. *Số $d$.* Với mỗi $m$, có một số $d \ne 0$ chia hết cho mọi $e$ với $1 \le e \le m$. Đây là một công thức $\Sigma_1$, và ta quy nạp theo $m$. Với $m = 0$, lấy $d = 1$. Nếu $d$ dùng được cho $m$ thì $d \cdot S(m)$ dùng được cho $S(m)$. Gọi $m$ là số lớn nhất trong các số $n$, $w$ và 1, và cố định một số $d$ dùng được. Khi đó $w \le m \le d$, nên $w$ nhỏ hơn mọi số $m_i$.

3. *Nghịch đảo.* Ta gọi $u$ là *khả nghịch theo môđun* $v$ nếu có một $s < v$ với $s \cdot u \equiv 1 \pmod v$. Đây là một công thức bị chặn. Nếu $u$ và $u'$ khả nghịch theo môđun $v$ thì $u \cdot u'$ cũng vậy: hãy nhân các nghịch đảo với nhau. Ta khẳng định rằng $m_i$ khả nghịch theo môđun $m_j$ nếu $i \ne j$ và $i, j \le n$.
Trước hết, cho $i = j + e$ với $e \ge 1$. Vì $e \le n$, có một $g$ với $d = e \cdot g$. Theo môđun $m_j$, ta có $m_i = m_j + e \cdot d \equiv e \cdot d$. Ta cũng có $(j + 1) \cdot d + 1 \equiv 0$, nên bình phương của $(j + 1) \cdot d$ là $\equiv 1$. Kết hợp lại, ta được
$$ (j + 1)^2 \cdot g \cdot m_i \; \equiv \; (j + 1)^2 \cdot g \cdot e \cdot d \; = \; \bigl( (j + 1) \cdot d \bigr)^2 \; \equiv \; 1 \pmod{m_j} . $$ {#eq:frag-inverse}
Bây giờ cho $j = i + e$ với $e \ge 1$. Khi đó $m_i + e \cdot d = m_j \equiv 0$, nên chính tích ấy đồng dư với số đối của 1. Hãy nhân tích này thêm một lần với $m_j - 1$, cũng là số đối của 1.

4. *Phép quy nạp.* Cho $E(k)$ nói rằng có các số $c$ và $M$ sao cho

   - số $M$ khả nghịch theo môđun $m_j$ với mỗi $j$ mà $k \le j \le n$,
   - số $m_i$ là ước của $M$ với mỗi $i < k$ mà $i \le n$,
   - công thức $F(i, \beta(c, d, i))$ đúng với mỗi $i < k$ mà $i \le n$.

   Hai điều kiện đầu là các công thức bị chặn. Điều kiện thứ ba là một lượng từ bị chặn đứng trước một công thức $\Sigma_1$. Vậy $E(k)$ là $\Sigma_1$ theo @lem:frag-bounded. Công thức $E(0)$ đúng với $c = 0$ và $M = 1$. Giả sử $E(k)$ đúng với $c$ và $M$, và cho $k \le n$. Lấy $y \le w$ với $F(k, y)$, và lấy $s$ với $s \cdot M \equiv 1 \pmod{m_k}$. Ta cộng một bội của $M$ vào $c$:
$$ c' = c + t \cdot M \qquad \text{với} \qquad t = s \cdot \bigl( y + (m_k - 1) \cdot c \bigr) . $$ {#eq:frag-correct}
   Theo môđun $m_k$, ta được $c' \equiv c + y + (m_k - 1) \cdot c \equiv y$. Vì $y \le w < m_k$, số dư là $y$, và do đó $F(k, \beta(c', d, k))$ đúng. Với $i < k$, số $m_i$ là ước của $M$, nên $c'$ và $c$ có cùng số dư, và không có gì thay đổi ở các vị trí trước. Với $M' = M \cdot m_k$, hai điều kiện đầu đúng cho $S(k)$, theo bước 3. Vậy $E(S(k))$ đúng. Nếu $k > n$ thì $E(k)$ kéo theo $E(S(k))$ với cùng các số ấy. Theo quy nạp, ta có $E(S(n))$, và đó là khẳng định cần chứng minh.
:::

::: example ex:frag-powers-code (Các lũy thừa của 2 cho đến 32)
Ta mã hóa $1, 2, 4, 8, 16, 32$. Số $d = 6$ đủ lớn: nó cho ta các số $7, 13, 19, 25, 31, 37$, không có hai số nào trong đó có ước chung lớn hơn 1, và mỗi số lớn hơn giá trị ở vị trí của nó. Bây giờ hãy sửa từng vị trí, hết vị trí này đến vị trí khác, mỗi lần với $t$ nhỏ nhất:

| Vị trí | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| số chia $m_i$ | 7 | 13 | 19 | 25 | 31 | 37 |
| giá trị $2^i$ | 1 | 2 | 4 | 8 | 16 | 32 |
| số $c$ | 1 | 15 | 1562 | 43058 | 475308 | 7175183 |

Số 15 có số dư 1 khi chia cho 7 và số dư 2 khi chia cho 13. Bước đến 1562 cộng thêm $17 \cdot 91$, và vì $91 = 7 \cdot 13$, hai số dư trước đó được giữ nguyên. Cặp $c = 7175183$, $d = 6$ mã hóa cả sáu số. @fig:frag-sequence cho thấy một công thức đọc $2^5 = 32$ từ cặp ấy như thế nào.
:::

::: figure fig:frag-sequence {fig=f13-frag-sequence width=1.0}
Phép tính $2^5$ dưới dạng một dãy được mã hóa. Các số $c$ và $d$ cho ta một số dư ở mỗi vị trí. Công thức kiểm tra số đầu tiên là 1, kiểm tra rằng mỗi giá trị gấp đôi giá trị ngay trước nó, và đọc giá trị ở vị trí 5.
:::

## Đệ quy

Một phép đệ quy tạo ra một dãy theo từng bước. Một công thức nói: có một mã của một dãy bắt đầu đúng, trong đó mỗi bước đều đúng, và dãy ấy có $y$ ở cuối.

::: lemma lem:frag-recursion (Định nghĩa bằng đệ quy) {lean="none: Mathlib không có các mảnh của số học"}
Giả sử $G(\vec{x}, y)$ và $H(\vec{x}, i, z, y)$ định nghĩa các hàm $g$ và $h$ trong $\mathsf{I}\Sigma_1$. Cho $R(\vec{x}, n, y)$ là công thức
$$ \exists c \, \exists d \, \Bigl( G \bigl( \vec{x}, \beta(c, d, 0) \bigr) \wedge \forall i < n \; H \bigl( \vec{x}, i, \beta(c, d, i), \beta(c, d, S(i)) \bigr) \wedge \beta(c, d, n) = y \Bigr) . $$ {#eq:frag-recursion}
Khi đó $R$ là $\Sigma_1$ trong $\mathsf{I}\Sigma_1$, nó định nghĩa một hàm $f$ ở đó, và $\mathsf{I}\Sigma_1$ chứng minh $f(\vec{x}, 0) = g(\vec{x})$ và $f(\vec{x}, S(n)) = h(\vec{x}, n, f(\vec{x}, n))$.
:::

::: proof
Công thức $R$ là $\Sigma_1$, vì lượng từ $\forall i < n$ đứng trước một công thức $\Sigma_1$ là được phép theo @lem:frag-bounded. Nếu $c, d$ thỏa mãn hai điều kiện đầu của $R$ với $\vec{x}$ và $n$, ta nói rằng chúng *mã hóa một lần chạy đến* $n$. Khi đó chúng cũng mã hóa một lần chạy đến mỗi số nhỏ hơn.

*Chỉ có một giá trị.* Giả sử $c, d$ và $c', d'$ mã hóa các lần chạy đến $n$. Khi đó $i \le n \rightarrow \beta(c, d, i) = \beta(c', d', i)$ suy ra bằng quy nạp theo $i$, cho một công thức bị chặn, vì $g$ và $h$ chỉ có một giá trị.

*Có một giá trị.* Ta quy nạp theo $n$ cho công thức $\Sigma_1$ là $\exists y \, R(\vec{x}, n, y)$. Với $n = 0$, @lem:frag-coding cho ta một mã của dãy có một phần tử là $g(\vec{x})$. Giả sử $c, d$ mã hóa một lần chạy đến $n$. Ta không thể thêm một phần tử mới vào mã này, vì giá trị mới có thể lớn hơn số chia ở vị trí của nó. Vì vậy ta tạo một mã mới. Cho $F(i, y)$ là công thức
$$ \bigl( i \le n \wedge y = \beta(c, d, i) \bigr) \; \vee \; \bigl( i = S(n) \wedge H(\vec{x}, n, \beta(c, d, n), y) \bigr) . $$
Đó là một công thức $\Sigma_1$, và với mỗi $i \le S(n)$ có đúng một $y$. Theo @lem:frag-coding, có $c', d'$ với $F(i, \beta(c', d', i))$ cho mọi $i \le S(n)$. Chúng mã hóa một lần chạy đến $S(n)$.

*Các đẳng thức.* Đẳng thức thứ nhất là điều kiện bắt đầu. Một mã của một lần chạy đến $S(n)$ cũng là mã của một lần chạy đến $n$. Vậy phần tử của nó ở vị trí $n$ là $f(\vec{x}, n)$, và phần tử kế tiếp là $h(\vec{x}, n, f(\vec{x}, n))$.
:::

Hãy nhìn hai phép quy nạp cho một công thức $\Sigma_1$: một phép ở bên trong một dãy, để sửa $c$, và một phép dọc theo độ dài của dãy, mỗi lần với một mã mới. Phép thu thập được dùng trong cả hai.

::: example ex:frag-power-formula (Công thức cho $2^x$)
Ở đây $g = 1$ và $h(i, z) = z + z$. Công thức cho $y = 2^x$ là
$$ P(x, y) = \exists c \, \exists d \, \bigl( \beta(c, d, 0) = 1 \wedge \forall i < x \; \beta(c, d, S(i)) = \beta(c, d, i) + \beta(c, d, i) \wedge \beta(c, d, x) = y \bigr) . $$ {#eq:frag-power}
Mọi thứ đứng sau $\exists c \, \exists d$ đều bị chặn. Theo bổ đề, $\mathsf{I}\Sigma_1$ chứng minh $P(0, 1)$ và $P(x, y) \rightarrow P(S(x), y + y)$, hai điều mà @ex:frag-four-proofs cần đến. Nó cũng chứng minh rằng $2^x$ có đúng một giá trị với mỗi $x$. Với $x = 5$ và $y = 32$, các số $c = 7175183$ và $d = 6$ là các nhân chứng.
:::

## Toàn bộ PRA

Các hàm đệ quy nguyên thủy sinh ra từ vài hàm ban đầu bằng phép hợp và phép đệ quy. Vậy bây giờ ta có thể định nghĩa tất cả chúng.

::: theorem thm:frag-pra-in-isigma (PRA bên trong $\mathsf{I}\Sigma_1$) {lean="none: Mathlib không có các mảnh của số học và không có lý thuyết PRA"}

1. Với mỗi ký hiệu hàm $f$ của $\mathsf{PRA}$, có một công thức $\Sigma_1$ là $G_f(\vec{x}, y)$ định nghĩa một hàm trong $\mathsf{I}\Sigma_1$, sao cho $\mathsf{I}\Sigma_1$ chứng minh các đẳng thức xác định của những hàm này. Trên các số tự nhiên, $G_f$ định nghĩa chính hàm $f$.
2. Lý thuyết $\mathsf{I}\Sigma_1$ chứa $\mathsf{PRA}$ theo nghĩa của @def:hilp-contains-pra. Mỗi lý thuyết trong ngôn ngữ $\mathcal{L}_A$ chứng minh các tiên đề của $\mathsf{I}\Sigma_1$ cũng vậy. Nói riêng, điều này đúng với $\mathsf{I}\Sigma_n$ khi $n \ge 1$ và với $\mathsf{PA}$.
:::

::: proof

1. Ta đi theo định nghĩa của $f$. Với các hàm ban đầu, lấy $y = 0$, $y = S(x)$ và $y = x_i$. Với một phép hợp, lấy $\exists \vec{z} \, ( G_{f_1}(\vec{x}, z_1) \wedge \dots \wedge G_{f_l}(\vec{x}, z_l) \wedge G_g(\vec{z}, y) )$. Với một phép đệ quy, lấy @eq:frag-recursion. Với hai ký hiệu đại diện cho tổng và tích, lấy $y = x_1 + x_2$ và $y = x_1 \cdot x_2$. Các đẳng thức của chúng là các tiên đề của $\mathsf{Q}$.

2. *Phép dịch.* Trước hết, gán cho mỗi hạng thức $t$ của $\mathsf{PRA}$ một công thức $V_t(z)$ nói rằng “$z$ là giá trị của $t$”. Nếu $t$ chỉ có các ký hiệu $0$, $S$, $+$ và $\cdot$ thì công thức ấy là $z = t$. Trong trường hợp còn lại, $t = f(s_1, \dots, s_k)$, và $V_t(z)$ là $\exists \vec{y} \, ( V_{s_1}(y_1) \wedge \dots \wedge V_{s_k}(y_k) \wedge G_f(\vec{y}, z) )$. Một đẳng thức $s = t$ được giữ nguyên nếu cả hai hạng thức chỉ có các ký hiệu của $\mathcal{L}_A$. Trong trường hợp còn lại, bản dịch của nó là $\exists z \, ( V_s(z) \wedge V_t(z) )$. Các phép nối và các lượng từ không thay đổi.

   *Điều kiện 1.* Các mệnh đề cho $\bot$ và $\rightarrow$ đúng theo định nghĩa. Một số hạng số là một hạng thức của $\mathcal{L}_A$. Vậy nếu ta đặt $\bar{n}$ vào chỗ của một biến thì mỗi hạng thức vẫn ở trong trường hợp của nó, và $A(\bar{n})^{\circ}$ là $A^{\circ}(\bar{n})$. Mã của $A^\circ$ được tính bằng một phép đệ quy theo $A$, và $\mathsf{PRA}$ chứng minh các điều này bằng quy nạp theo phép đệ quy ấy.

   *Điều kiện 2.* Cho $M$ là một mô hình của $\mathsf{I}\Sigma_1$. Theo phần 1, mỗi công thức $G_f$ định nghĩa một hàm trên $M$. Lấy các hàm này làm nghĩa của các ký hiệu $f$. Khi đó một công thức $A$ của $\mathsf{PRA}$ đúng trong $M$ với cùng các phần tử như $A^\circ$. Các tiên đề về $S$ và các đẳng thức xác định đúng trong $M$. Nếu $A$ không có lượng từ thì $A^\circ$ là $\Delta_1$ theo @lem:frag-delta-one, và do đó tiên đề quy nạp cho $A$ đúng trong $M$. Vậy mỗi định lý $A$ của $\mathsf{PRA}$ đúng trong $M$. Khi đó $A^\circ$ đúng trong mỗi mô hình của $\mathsf{I}\Sigma_1$, và theo định lý đầy đủ, $\mathsf{I}\Sigma_1 \vdash A^\circ$.
:::

Chương 1 đã dùng định lý này như một lời hứa. Bây giờ toàn bộ @sec:hilp-arithmetization áp dụng được cho mỗi mảnh từ $\mathsf{I}\Sigma_1$ trở lên, và định lý bất toàn thứ hai cũng vậy. Theo @thm:hilp-second, $\mathsf{I}\Sigma_1$ không chứng minh tính phi mâu thuẫn của chính nó.

## Ký hiệu cho mọi hàm

Các công thức $G_f$ dài, và không ai muốn thấy chúng trong một chứng minh. Từ đây ta dùng các ký hiệu. Các lớp $\Sigma_n^+$ và $\Pi_n^+$ được định nghĩa như trong @def:frag-classes, nhưng cho các công thức của ngôn ngữ của $\mathsf{PRA}$, với “không có lượng từ” ở chỗ của “bị chặn”.

::: definition def:frag-signs (Các mảnh có thêm ký hiệu) {lean="none: Mathlib không có các mảnh của số học"}
Với $n \ge 1$, lý thuyết $\mathsf{I}\Sigma_n^+$ là $\mathsf{PRA}$ cùng với lược đồ quy nạp cho mọi công thức thuộc $\Sigma_n^+$.
:::

::: proposition prop:frag-signs (Không có gì mới) {lean="none: Mathlib không có các mảnh của số học"}
Cho $n \ge 1$.

1. Với một công thức $A$ của $\mathcal{L}_A$, ta có $\mathsf{I}\Sigma_n^+ \vdash A$ khi và chỉ khi $\mathsf{I}\Sigma_n \vdash A$. Với mỗi công thức $A$ của ngôn ngữ của $\mathsf{PRA}$, $\mathsf{I}\Sigma_n^+ \vdash A$ kéo theo $\mathsf{I}\Sigma_n \vdash A^\circ$.
2. Trong $\mathsf{PRA}$, mỗi công thức bị chặn tương đương với một đẳng thức, và mỗi công thức $\Sigma_n^+$ tương đương với một công thức trong đó mỗi danh sách biến có một phần tử.
:::

::: proof
Ta bắt đầu với phần 2. @exr:hilp-least-number loại bỏ một lượng từ bị chặn, và @lem:hilp-indicator biến kết quả thành một đẳng thức. Đối với khẳng định thứ hai, dùng một hàm ghép cặp $\langle a, b \rangle$ với hai hàm ngược $(c)_0$ và $(c)_1$ của nó. Công thức $\exists y_1 \, \exists y_2 \, B(y_1, y_2)$ tương đương với $\exists y \, B((y)_0, (y)_1)$.

Phần 1, từ phải sang trái: $\mathsf{PRA}$ chứng minh các tiên đề của $\mathsf{Q}$. Theo phần 2, các tiên đề quy nạp của $\mathsf{I}\Sigma_n$ có mặt trong số các tiên đề quy nạp của $\mathsf{I}\Sigma_n^+$, sai khác một phép tương đương. Từ trái sang phải, ta lập luận như đối với @thm:frag-pra-in-isigma, với một mô hình của $\mathsf{I}\Sigma_n$. Chỉ có một điều mới: phép quy nạp cho một công thức $A = \exists \vec{y}_1 \, \forall \vec{y}_2 \cdots B$ thuộc $\Sigma_n^+$. Ở đây $B^\circ$ là $\Delta_1$. Nếu các lượng từ cuối cùng là $\exists$, hãy viết $B^\circ$ thành một công thức $\Sigma_1$, còn nếu chúng là $\forall$, hãy viết thành một công thức $\Pi_1$. Các lượng từ mới nhập vào danh sách cuối cùng. Vậy $A^\circ$ là $\Sigma_n$ trong $\mathsf{I}\Sigma_n$, và mô hình thỏa mãn phép quy nạp cho nó. Một công thức $A$ của $\mathcal{L}_A$ tương đương với bản dịch của chính nó. Hai công thức chỉ có thể khác nhau ở cách viết $x < y$: $\mathcal{L}_A$ dùng một lượng từ để nói rằng có một hiệu, còn $\mathsf{PRA}$ nói $y \mathbin{\dot -} x \ne 0$. Lý thuyết $\mathsf{I}\Sigma_1$ chứng minh rằng hai dạng này tương đương.
:::

Vậy đối với các định lý, các ký hiệu chỉ là chuyện tiện lợi. Đối với chân lý, chúng không chỉ là như vậy. Một máy tính có thể tính giá trị chân lý của một công thức bị chặn của $\mathcal{L}_A$ bằng một thủ tục đệ quy nguyên thủy. Với các công thức có mọi ký hiệu đệ quy nguyên thủy thì điều này không thể làm được. Một thủ tục chung quyết định tất cả chúng sẽ quyết định mỗi quan hệ đệ quy nguyên thủy, và theo phương pháp đường chéo, bản thân thủ tục ấy sẽ không đệ quy nguyên thủy. Các mục 8.4, 8.5 và 8.7 dùng ngôn ngữ có thêm các ký hiệu, và ta viết $\mathsf{I}\Sigma_n$, $\Sigma_n$ và $\Pi_n$ mà không có dấu cộng. @sec:frag-consistency cần một định nghĩa của chân lý, và mục ấy trở về với $\mathcal{L}_A$.

::: check chk:frag-isigma-one

1. Dùng máy tính bỏ túi kiểm tra rằng 1562 có các số dư đúng ở các vị trí 0, 1 và 2.
2. Trong chứng minh của @lem:frag-coding, ở đâu ta cần $d$ chia hết cho các số nhỏ, và ở đâu ta cần $d$ lớn?
3. Vì sao bước quy nạp trong chứng minh của @lem:frag-recursion cần một mã mới, mặc dù dãy chỉ nhận thêm một phần tử mới?
:::
