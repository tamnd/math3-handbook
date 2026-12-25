---
title: "Dạng toàn phương trên một trường"
source: content/T5-local-fields/11-hilbert-symbol/02-lqfm-forms.md
source_hash: "b6ee4dab"
translator: agent
reviewed_by: ""
---

Trong mục này, $K$ là một trường có đặc số khác $2$, và $V$ là một không gian vectơ hữu hạn chiều trên $K$, có số chiều $n$. Theo @thm:form-polarization, một [[quadratic-form-field|dạng toàn phương]] $Q$ trên $V$ ứng với đúng một dạng song tuyến tính đối xứng $B$ sao cho $Q(x) = B(x, x)$, và
$$ Q(x + y) = Q(x) + 2B(x, y) + Q(y) . $$ {#eq:lqfm-polar}
Số chiều $n$ là *hạng* của $Q$. Trong chương này, mọi dạng toàn phương đều không suy biến, tức là $B$ không suy biến (@def:form-nondegenerate). Vậy $0$ là vectơ $x$ duy nhất sao cho $B(x, y) = 0$ với mọi $y \in V$.

Ta viết $Q \cong Q'$ nếu hai dạng tương đương, tức là nếu có một đẳng cấu tuyến tính $\varphi : V \to V'$ với $Q'(\varphi(x)) = Q(x)$. Ta viết $Q \perp Q'$ để chỉ *tổng trực giao*, tức là dạng $Q(x) + Q'(x')$ trên $V \oplus V'$. Với $a_1, \dots, a_n \in K^\times$, ta ký hiệu $\langle a_1, \dots, a_n \rangle$ là dạng $a_1x_1^2 + \dots + a_nx_n^2$. Theo @thm:form-orthogonal-basis, mỗi dạng đều tương đương với một *dạng chéo* như vậy. *Biệt thức* $d(Q)$ là lớp của định thức của ma trận của $B$ trong nhóm $K^\times/K^{\times 2}$. Theo @def:form-congruent, nó không phụ thuộc vào cơ sở. Đối với dạng chéo, nó là lớp của $a_1a_2 \cdots a_n$. Ta dùng cùng một chữ để viết một lớp trong $K^\times/K^{\times 2}$ và một phần tử của lớp đó. Vậy $d(Q) = -1$ có nghĩa là biệt thức là lớp của $-1$.

Có hai điều về các không gian con được dùng thường xuyên. Cho $W \subseteq V$ là một không gian con mà trên đó $B$ không suy biến, và cho $W^\perp$ là không gian gồm mọi $x$ sao cho $B(x, w) = 0$ với mọi $w \in W$. Khi đó $W \cap W^\perp = 0$ và $\dim W + \dim W^\perp = n$ (@exr:form-perp-dim). Vậy $V = W \oplus W^\perp$, và $Q$ là tổng trực giao của các thu hẹp của nó trên $W$ và $W^\perp$. Cả hai thu hẹp này đều không suy biến. Đặc biệt, nếu $Q(v) = a \neq 0$ thì
$$ Q \cong \langle a \rangle \perp Q' , \qquad d(Q') = a\,d(Q) . $$ {#eq:lqfm-split}
Ở đây $Q'$ là thu hẹp của $Q$ trên không gian $v^\perp$.

## Các dạng có nghiệm

::: definition def:lqfm-isotropic (Đẳng hướng, phổ dụng, hyperbolic)
Cho $Q$ là một dạng toàn phương không suy biến trên $V$.

1. Một *nghiệm* của $Q$ là một vectơ $x \neq 0$ với $Q(x) = 0$. Một **dạng đẳng hướng** là một dạng có nghiệm. Một dạng không có nghiệm được gọi là *không đẳng hướng*.
2. Ta nói rằng $Q$ *biểu diễn* $a \in K^\times$ nếu $Q(x) = a$ với một $x \in V$ nào đó. Một **dạng phổ dụng** là một dạng biểu diễn mọi phần tử của $K^\times$.
3. Cho $H$ là dạng $xy$ trên $K^2$. Một **dạng hyperbolic** là một dạng tương đương với một tổng trực giao $H^m = H \perp \dots \perp H$ của $m \geq 0$ bản sao của $H$.
:::

::: lean def:lqfm-isotropic
:::

Dạng $H$ có ma trận với $0$ trên đường chéo và $\frac12$ ở hai vị trí còn lại. Vậy $d(H) = -\frac14 = -1$. Từ $xy = \bigl(\frac{x + y}2\bigr)^2 - \bigl(\frac{x - y}2\bigr)^2$ ta thấy rằng $H \cong \langle 1, -1 \rangle$.

::: proposition prop:lqfm-isotropic (Một nghiệm cho một phần hyperbolic) {lean="none: Mathlib có dạng đẳng hướng và dạng phi đẳng hướng, nhưng không có sự tách ra một mặt phẳng hyperbolic"}
Cho $Q$ là một dạng toàn phương không suy biến trên một trường $K$ có đặc số khác $2$.

1. Nếu $Q$ đẳng hướng thì $Q \cong H \perp Q'$ với một dạng $Q'$ có hạng $n - 2$, và $Q$ là dạng phổ dụng.
2. Một dạng hạng $2$ là đẳng hướng khi và chỉ khi biệt thức của nó bằng $-1$. Mọi dạng đẳng hướng hạng $2$ đều tương đương với $H$.
:::

::: proof
1. Giả sử $Q(e) = 0$ với $e \neq 0$. Vì $B$ không suy biến nên có một $w$ với $B(e, w) \neq 0$, và ta có thể nhân $w$ với một số để $B(e, w) = \frac12$. Đặt $f = w - Q(w)e$. Khi đó $B(e, f) = \frac12$ và $Q(f) = Q(w) - 2Q(w)B(e, w) = 0$. Vậy $Q(xe + yf) = 2xyB(e, f) = xy$. Các vectơ $e$ và $f$ độc lập tuyến tính, vì $B(e, e) = 0$ và $B(e, f) \neq 0$. Trên không gian $W$ mà chúng sinh ra, $Q$ là dạng $H$, và dạng này không suy biến. Do đó $V = W \oplus W^\perp$. Dạng $H$ nhận giá trị $a$ tại $(a, 1)$, nên $Q$ là dạng phổ dụng.

2. Nếu $Q$ có hạng $2$ và đẳng hướng thì $Q \cong H$ theo phần 1, và $d(Q) = -1$. Bây giờ cho $Q = \langle a, b \rangle$ với $ab = -c^2$. Khi đó $Q(c, a) = ac^2 + ba^2 = a(c^2 + ab) = 0$.
:::

@fig:lqfm-hyperbolic biểu diễn $H$ trên $\mathbb{R}$. Trên mọi trường, ta đều có hai đường thẳng gồm các nghiệm này, và ngoài chúng không có nghiệm nào khác.

::: figure fig:lqfm-hyperbolic {fig=t5-lqfm-hyperbolic width=0.62}
Các giá trị của dạng $H = xy$ tại các điểm $(x, y)$ có tọa độ nguyên từ $-3$ đến $3$. Dạng này chỉ bằng $0$ trên hai đường thẳng. Các đường cong là $xy = 2$ và $xy = -2$. Mỗi giá trị $a \neq 0$ đều đạt được, chẳng hạn tại $(a, 1)$.
:::

::: corollary cor:lqfm-represents (Giá trị là nghiệm khi thêm một biến) {lean="none: chứng minh cần sự tách ra một mặt phẳng hyperbolic, mà Mathlib không có"}
Cho $Q$ là một dạng không suy biến và $a \in K^\times$. Khi đó $Q$ biểu diễn $a$ khi và chỉ khi $Q \perp \langle -a \rangle$ là dạng đẳng hướng.
:::

::: proof
Nếu $Q(x) = a$ thì $(x, 1)$ là một nghiệm của $Q(x) - ay^2$. Ngược lại, cho $(x, y)$ là một nghiệm của dạng này. Nếu $y \neq 0$ thì $Q(y^{-1}x) = a$. Nếu $y = 0$ thì $x$ là một nghiệm của $Q$, và $Q$ là dạng phổ dụng theo @prop:lqfm-isotropic.
:::

::: pitfall pit:lqfm-universal (Phổ dụng không có nghĩa là đẳng hướng)
Dạng $x^2 + y^2$ trên $\mathbb{F}_3$ nhận các giá trị $1 = 1 + 0$ và $2 = 1 + 1$. Vậy nó là dạng phổ dụng, nhưng nó không có nghiệm. Biệt thức của nó là $1$, và $-1$ không phải là một bình phương trong $\mathbb{F}_3$. Một cái bẫy thứ hai là dấu: điều kiện để có nghiệm khi hạng bằng $2$ là $d = -1$, chứ không phải $d = 1$.
:::

## Giản ước

Ta có thể bỏ cùng một phần khỏi hai dạng tương đương hay không? Với các số nguyên thì không được (@exr:lqfm-cancellation-integers). Năm 1937, Witt chứng minh rằng trên một trường thì điều này được phép [@witt1937]. Trong A2, đây là một bài tập (@exr:form-witt-cancellation), và ở đây ta chứng minh nó.

::: theorem thm:lqfm-cancellation (Định lý giản ước Witt) {lean="none: Mathlib không có định lý giản ước Witt"}
Cho $K$ là một trường có đặc số khác $2$, và cho $Q$, $Q_1$, $Q_2$ là các dạng toàn phương không suy biến trên $K$. Nếu $Q_1 \perp Q \cong Q_2 \perp Q$ thì $Q_1 \cong Q_2$.
:::

Đây là **định lý giản ước Witt**.

::: proof
*Kế hoạch.* Ta giản ước từng biến một. Muốn vậy, ta cần một đẳng cấu của $V$ bảo toàn dạng và biến một vectơ cho trước thành một vectơ khác có cùng giá trị. Một phép phản xạ làm được điều này.

*Bước 1: một biến là đủ.* Cho $Q \cong \langle a_1, \dots, a_r \rangle$. Nếu có thể giản ước các dạng hạng $1$ thì ta giản ước $\langle a_r \rangle$, rồi $\langle a_{r - 1} \rangle$, và cứ thế tiếp tục. Vậy ta có thể giả sử $Q = \langle a \rangle$. Khi đó có một dạng $F$ trên một không gian $V$ và các vectơ $v, w \in V$ với $F(v) = F(w) = a \neq 0$, sao cho $F$ tương đương với $Q_1$ trên $v^\perp$ và với $Q_2$ trên $w^\perp$. Giả sử $\sigma : V \to V$ là một ánh xạ tuyến tính với $F(\sigma(x)) = F(x)$ và $\sigma(v) = w$. Khi đó $\sigma$ biến $v^\perp$ thành toàn bộ $w^\perp$, và $Q_1 \cong Q_2$.

*Bước 2: các phép phản xạ.* Cho $B$ là dạng song tuyến tính của $F$. Với $u \in V$ mà $F(u) \neq 0$, ta đặt
$$ s_u(x) = x - \frac{2B(x, u)}{F(u)}u . $$ {#eq:lqfm-reflection}
Khi đó $F(s_u(x)) = F(x) - \frac{4B(x, u)^2}{F(u)} + \frac{4B(x, u)^2}{F(u)} = F(x)$. Vậy $s_u$ bảo toàn dạng.

*Bước 3: vectơ $u$.* Theo @eq:lqfm-polar, ta có $F(v + w) + F(v - w) = 2F(v) + 2F(w) = 4a \neq 0$. Vậy một trong hai số này khác $0$.

Nếu $F(v - w) \neq 0$, ta lấy $u = v - w$. Ta có $F(u) = 2a - 2B(v, w) = 2B(v, u)$. Vậy $s_u(v) = v - u = w$, và $\sigma = s_u$ có tính chất cần tìm.

Nếu $F(v + w) \neq 0$, ta lấy $u = v + w$. Bây giờ $F(u) = 2a + 2B(v, w) = 2B(v, u)$. Vậy $s_u(v) = v - u = -w$, và $\sigma = -s_u$ có tính chất cần tìm.
:::

::: theorem thm:lqfm-decomposition (Phân tích Witt) {lean="none: Mathlib không có phân tích Witt"}
Cho $Q$ là một dạng toàn phương không suy biến trên một trường $K$ có đặc số khác $2$. Khi đó
$$ Q \cong H^m \perp Q_0 $$ {#eq:lqfm-decomposition}
với một số $m \geq 0$ và một dạng không đẳng hướng $Q_0$, có thể có hạng $0$. Số $m$ và lớp của $Q_0$ được xác định bởi $Q$. Số $m$ là số chiều lớn nhất của một không gian con của $V$ mà trên đó $Q$ bằng $0$.
:::

Số $m = m(Q)$ là **chỉ số Witt** của $Q$, và $Q_0$ là *phần không đẳng hướng*.

::: proof
*Sự tồn tại.* Nếu $Q$ không đẳng hướng, ta lấy $m = 0$. Nếu không phải như vậy thì $Q \cong H \perp Q'$ theo @prop:lqfm-isotropic, và ta tiếp tục với $Q'$. Hạng nhỏ dần, nên quá trình này dừng lại.

*Tính duy nhất.* Giả sử $H^m \perp Q_0 \cong H^{m'} \perp Q_0'$ với $m \leq m'$. Ta giản ước $H^m$ và được $Q_0 \cong H^{m' - m} \perp Q_0'$. Nếu $m' > m$ thì vế phải có nghiệm còn vế trái không có. Vậy $m' = m$ và $Q_0 \cong Q_0'$.

*Các không gian con.* Trong $H^m$, các vectơ với $y_1 = \dots = y_m = 0$ lập thành một không gian con có số chiều $m$ mà trên đó $Q$ bằng $0$. Bây giờ cho $W$ là một không gian con có số chiều $r \geq 1$ mà trên đó $Q$ bằng $0$. Ta chứng tỏ rằng $m \geq r$. Cho $e_1, \dots, e_r$ là một cơ sở của $W$. Có $r$ dạng tuyến tính $B(e_i, \cdot)$ trên $V$, và chúng độc lập tuyến tính vì $B$ không suy biến. Do đó có một $w$ với $B(e_1, w) = \frac12$ và $B(e_i, w) = 0$ với $i > 1$. Đặt $f = w - Q(w)e_1$. Như trong @prop:lqfm-isotropic, $e_1$ và $f$ sinh ra một không gian với dạng $H$. Theo @eq:lqfm-polar, $B$ bằng $0$ trên $W$, nên $e_2, \dots, e_r$ trực giao với $e_1$ và với $f$. Sau $r$ bước như vậy, ta được $Q \cong H^r \perp Q'$. Theo phần về sự tồn tại áp dụng cho $Q'$ và theo tính duy nhất, ta có $m \geq r$.
:::

@fig:lqfm-decomposition biểu diễn một phân tích như vậy.

::: figure fig:lqfm-decomposition {fig=t5-lqfm-decomposition width=0.95}
Một dạng có chỉ số Witt bằng $3$. Mỗi mặt phẳng trong ba mặt phẳng có một cơ sở $e_i, f_i$ gồm các nghiệm với $B(e_i, f_i) = \frac12$. Các vectơ $e_1, e_2, e_3$ sinh ra một không gian con mà trên đó dạng bằng $0$. Trong ô cuối cùng là phần không đẳng hướng $Q_0$.
:::

::: example ex:lqfm-four-squares-index (Bốn bình phương trên ba trường)
Cho $Q = \langle 1, 1, 1, 1 \rangle$, được xem là một dạng trên ba trường.

Trên $\mathbb{R}$, dạng này không đẳng hướng, nên $m = 0$. Trên $\mathbb{Q}_5$, có một $i$ với $i^2 = -1$. Vậy $\langle 1, 1 \rangle$ có biệt thức $1 = -1$ và tương đương với $H$. Do đó $Q \cong H^2$ và $m = 2$.

Trên $\mathbb{Q}_3$, số $-1$ không phải là một bình phương, và $\langle 1, 1 \rangle$ không đẳng hướng. Nhưng $1 + 1 = 2$, và $2 = -c^2$ với một $c \in \mathbb{Z}_3$ nào đó, vì $-2 \equiv 1 \pmod 3$. Vậy $\langle 1, 1 \rangle$ biểu diễn $-1$. Theo @eq:lqfm-split, ta có $\langle 1, 1 \rangle \cong \langle -1, -1 \rangle$, và $Q \cong \langle 1, 1, -1, -1 \rangle \cong H^2$. Vậy ta lại có $m = 2$, mặc dù $Q$ là tổng của hai mặt phẳng không đẳng hướng.
:::

Như vậy ta biết mọi dạng trên $K$ nếu ta biết các dạng không đẳng hướng. Trên $\mathbb{R}$, với mỗi hạng $n \geq 1$ có hai dạng như vậy: tổng của $n$ bình phương và dạng đối của nó. Trên $\mathbb{Q}_p$, chỉ có hữu hạn dạng không đẳng hướng, và mọi dạng đó đều có hạng không quá $4$ (@sec:lqfm-classification).

## Một xích nối các dạng chéo

Một dạng có nhiều dạng chéo. Chúng liên hệ với nhau như thế nào? Khi hạng bằng $2$, có một quy tắc đơn giản. Nếu $c = ax^2 + by^2 \neq 0$ thì theo @eq:lqfm-split ta có
$$ \langle a, b \rangle \cong \langle c, abc \rangle . $$ {#eq:lqfm-two-entries}
Khi hạng lớn hơn, chỉ cần dùng quy tắc này nhiều lần là đủ.

::: lemma lem:lqfm-chain (Bổ đề xích) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Giả sử $\langle a_1, \dots, a_n \rangle \cong \langle b_1, \dots, b_n \rangle$ trên một trường có đặc số khác $2$. Khi đó có một xích các dạng chéo bắt đầu bằng dạng thứ nhất và kết thúc bằng dạng thứ hai. Trong xích này, mỗi bước thay không quá hai hệ số $c_i, c_j$ bằng $c_i', c_j'$ với $\langle c_i, c_j \rangle \cong \langle c_i', c_j' \rangle$. Trong một bước chỉ thay một hệ số, $c_i$ được nhân với một bình phương.
:::

::: proof
Ta quy nạp theo $n$. Với $n = 1$, ta có $b_1 = a_1c^2$, và một bước là đủ. Giả sử $n \geq 2$.

*Đưa $b_1$ lên vị trí đầu tiên.* Số $b_1$ được dạng thứ nhất biểu diễn. Xét mọi dạng chéo $\langle c_1, \dots, c_n \rangle$ mà ta có thể đi tới bằng một xích từ $\langle a_1, \dots, a_n \rangle$. Mỗi dạng này đều biểu diễn $b_1$. Ta chọn một dạng trong số đó, và một tổng $b_1 = c_{i_1}x_1^2 + \dots + c_{i_r}x_r^2$ với các chỉ số khác nhau, sao cho $r$ nhỏ nhất có thể. Đổi chỗ hai hệ số là một bước, nên ta có thể giả sử $i_j = j$. Giả sử $r \geq 2$. Khi đó $c = c_1x_1^2 + c_2x_2^2$ khác $0$. Nếu không thì ta có thể bỏ hai số hạng này, hoặc $b_1 = 0$ khi $r = 2$. Theo @eq:lqfm-two-entries, ta có thể thay $c_1, c_2$ bằng $c, c_1c_2c$. Bây giờ $b_1 = c \cdot 1^2 + c_3x_3^2 + \dots + c_rx_r^2$ chỉ có $r - 1$ số hạng. Điều này mâu thuẫn với cách chọn $r$. Vậy $r = 1$ và $b_1 = c_1x_1^2$. Thêm một bước nữa thay $c_1$ bằng $b_1$.

*Tiếp tục với phần còn lại.* Bây giờ ta có $\langle b_1, c_2, \dots, c_n \rangle \cong \langle b_1, b_2, \dots, b_n \rangle$. Theo @thm:lqfm-cancellation, ta có $\langle c_2, \dots, c_n \rangle \cong \langle b_2, \dots, b_n \rangle$. Giả thiết quy nạp cho một xích đối với hai dạng này, và xích đó không động đến $b_1$.
:::

::: example ex:lqfm-chain (Một xích trên $\mathbb{Q}$)
@fig:lqfm-chain bắt đầu bằng ba bình phương. Vì $1 + 1 = 2$, bước đầu tiên là $\langle 1, 1 \rangle \cong \langle 2, 2 \rangle$. Tiếp theo, $2 + 1 = 3$ cho $\langle 2, 1 \rangle \cong \langle 3, 6 \rangle$, và $2 + 3 = 5$ cho $\langle 2, 3 \rangle \cong \langle 5, 30 \rangle$. Cuối cùng, $30 + 6 = 36$ là một bình phương, nên $\langle 30, 6 \rangle \cong \langle 1, 180 \rangle \cong \langle 1, 5 \rangle$. Ta đã tìm ra rằng $\langle 1, 1, 1 \rangle \cong \langle 5, 1, 5 \rangle$. Ta cũng có thể thấy ngay điều này, vì $1 + 4 = 5$ cho $\langle 1, 1 \rangle \cong \langle 5, 5 \rangle$.
:::

::: figure fig:lqfm-chain {fig=t5-lqfm-chain width=0.95}
Một xích các dạng chéo tương đương trên $\mathbb{Q}$. Các hệ số được đánh dấu là hai hệ số vừa thay đổi ở bước trước. Dưới mũi tên là tổng cho hệ số mới thứ nhất, sai khác một nhân tử bình phương. Tích của các hệ số chỉ thay đổi một nhân tử bình phương.
:::

Giả sử một biểu thức theo các hệ số $a_1, \dots, a_n$ không thay đổi trong mỗi bước của một xích như vậy. Khi đó nó chỉ phụ thuộc vào lớp của dạng. Trong @sec:lqfm-hasse, ta dùng điều này cho một tích các ký hiệu.

::: check chk:lqfm-forms
1. Tìm chỉ số Witt của $\langle 1, 1, -1 \rangle$ và của $\langle 1, 2, 3 \rangle$ trên $\mathbb{R}$ và trên $\mathbb{Q}_5$.
2. Cho $Q$ có hạng $n$ và chỉ số Witt $m$. Chứng tỏ rằng $2m \leq n$, và $d(Q) = (-1)^m d(Q_0)$.
3. Trên $\mathbb{Q}$, có đúng là $\langle 2, 3 \rangle \cong \langle 5, 30 \rangle$ không? Trên $\mathbb{Q}$, có đúng là $\langle 2, 3 \rangle \cong \langle 1, 6 \rangle$ không?
:::
