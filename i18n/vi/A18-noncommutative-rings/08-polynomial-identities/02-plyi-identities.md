---
title: "Các đồng nhất thức"
source: content/A18-noncommutative-rings/08-polynomial-identities/02-plyi-identities.md
source_hash: "2ea89dff"
translator: agent
reviewed_by: ""
---

Một đồng nhất thức của một đại số là một đa thức không giao hoán có giá trị bằng $0$ tại mọi phần tử. Ta đi từ một đồng nhất thức bất kỳ đến một đồng nhất thức đa tuyến tính, và ta tìm những đại số đầu tiên có và không có đồng nhất thức.

## Đa thức và giá trị của đa thức

Trong chương này, $k$ là một trường. Một $k$-đại số là một vành $A$ cùng với một đồng cấu vành từ $k$ vào tâm của $A$. Ta viết $\lambda a$ cho tích của ảnh của $\lambda$ với $a$. @sec:plyi-nil, @sec:plyi-kurosh và @exr:plyi-square-zero cũng dùng những đại số có thể không có đơn vị. Một $k$-đại số không có đơn vị là một $k$-không gian vectơ với một phép nhân kết hợp và $k$-song tuyến tính. Mỗi nơi như vậy đều nói rằng đại số có thể không có đơn vị.

Cho $X = \{x_1, x_2, \dots\}$ là một tập đếm được các biến. [[free-algebra|Đại số tự do]] $k\langle X \rangle$ có các từ theo các chữ cái $x_i$ làm một cơ sở (A6, @def:talg-free-algebra). Các từ là các đơn thức, từ rỗng là $1$, và mỗi đa thức $f \in k\langle X \rangle$ dùng hữu hạn biến. Bậc của $f \neq 0$ là độ dài lớn nhất của một từ có hệ số khác không trong $f$. Hệ số của từ rỗng là hạng tử tự do của $f$.

Cho $f \in k\langle x_1, \dots, x_n \rangle$ và $a_1, \dots, a_n \in A$. Giá trị $f(a_1, \dots, a_n)$ nhận được từ $f$ khi ta thay mỗi chữ cái $x_i$ bằng $a_i$ và thay từ rỗng bằng $1$. Nếu $A$ không có đơn vị, ta chỉ lấy giá trị của những đa thức có hạng tử tự do bằng $0$. Các từ nhân với nhau bằng cách viết từ này nối sau từ kia. Do đó giá trị của tổng hay tích của hai đa thức là tổng hay tích của các giá trị.

::: definition def:plyi-identity (Đồng nhất thức đa thức, PI-đại số) {lean="none: Mathlib has FreeAlgebra.lift for values but no polynomial identities"}
Cho $A$ là một $k$-đại số. Một **đồng nhất thức đa thức của vành** $A$ là một đa thức $f \in k\langle X \rangle$ với $f \neq 0$ sao cho $f(a_1, \dots, a_n) = 0$ với mọi $a_1, \dots, a_n \in A$. Nếu $A$ không có đơn vị, ta còn đòi hỏi hạng tử tự do của $f$ bằng $0$. Khi đó ta nói rằng $A$ thỏa $f$. Một **PI-đại số** là một $k$-đại số thỏa một đồng nhất thức đa thức nào đó.
:::

Các hệ số của một đồng nhất thức nằm trong $k$. Ta thường nói “đồng nhất thức” thay cho “đồng nhất thức đa thức”.

Vành không, tức là vành chỉ có một phần tử $0$, thỏa mọi đa thức, kể cả đa thức hằng $1$. Cho $A \neq 0$ là một đại số có đơn vị. Đồng cấu $k \to A$ là đơn ánh, vì hạt nhân của đồng cấu này là một iđêan của trường $k$ không chứa $1$. Giá trị của $f$ tại $a_1 = \dots = a_n = 0$ là hạng tử tự do của $f$ nhân với $1$. Vậy một đồng nhất thức của $A$ có hạng tử tự do bằng $0$, và bậc của đồng nhất thức đó ít nhất là $1$. Với một đại số không có đơn vị, định nghĩa đã đòi hỏi hạng tử tự do bằng $0$. Vậy trong cả hai trường hợp, một đồng nhất thức của một đại số $A \neq 0$ có bậc ít nhất là $1$. Ở những nơi mà bậc có vai trò, ta lấy $A \neq 0$.

::: example ex:plyi-first-identities (Những đồng nhất thức đầu tiên)
Mọi $k$-đại số giao hoán đều thỏa $x_1 x_2 - x_2 x_1$. Với mọi $k$-đại số giao hoán $C$, đại số $M_2(C)$ thỏa $(x_1 x_2 - x_2 x_1)^2 x_3 - x_3 (x_1 x_2 - x_2 x_1)^2$, theo @eq:plyi-wagner. Một $k$-đại số $N$ không có đơn vị, trong đó $a^2 = 0$ với mọi $a$, thỏa $x_1^2$.
:::

## Các đồng nhất thức đa tuyến tính

Một đa thức $f \in k\langle x_1, \dots, x_m \rangle$ là đa tuyến tính bậc $m$ khi
$$ f = \sum_{\sigma \in S_m} \alpha_\sigma \, x_{\sigma(1)} x_{\sigma(2)} \cdots x_{\sigma(m)} \qquad (\alpha_\sigma \in k) . $$ {#eq:plyi-multilinear}
Vậy mỗi từ của $f$ chứa mỗi biến $x_1, \dots, x_m$ đúng một lần. Giá trị của một đa thức đa tuyến tính là $k$-tuyến tính theo từng đối số. Do đó nếu một tập $B$ sinh $A$ trên $k$, thì một đa thức đa tuyến tính $f$ triệt tiêu trên $A$ ngay khi $f(b_1, \dots, b_m) = 0$ với mọi $b_1, \dots, b_m \in B$. Nhận xét này làm cho các đồng nhất thức đa tuyến tính dễ kiểm tra.

Với một biến $v$ và một đa thức $f$, cho $\deg_v f$ là số lần lớn nhất mà $v$ xuất hiện trong một từ của $f$.

::: proposition prop:plyi-linearization (Tuyến tính hóa) {lean="none: Mathlib has no polynomial identities"}
Cho $A$ là một $k$-đại số khác không, có hoặc không có đơn vị, thỏa một đồng nhất thức bậc $d$. Khi đó với một số $m$ nào đó sao cho $1 \leq m \leq d$, đại số $A$ thỏa một đồng nhất thức đa tuyến tính bậc $m$ có dạng
$$ x_1 x_2 \cdots x_m + \sum_{\sigma \neq \mathrm{id}} \alpha_\sigma \, x_{\sigma(1)} \cdots x_{\sigma(m)} . $$
:::

::: proof
Cho $f \in k\langle x_1, \dots, x_n \rangle$ là một đồng nhất thức bậc $d$ của $A$. Hạng tử tự do của $f$ bằng $0$, vì $A \neq 0$.

*Một bước.* Giả sử có một biến có bậc ít nhất là $2$ trong $f$; đặt lại tên biến đó là $x = x_1$. Cho $y = x_{n+1}$ là một biến mới, và đặt
$$ g = f(x + y, x_2, \dots, x_n) - f(x, x_2, \dots, x_n) - f(y, x_2, \dots, x_n) . $$
Với mọi $a, b, a_2, \dots, a_n \in A$, giá trị của $g$ tại $(a, a_2, \dots, a_n, b)$ là $f(a + b, \dots) - f(a, \dots) - f(b, \dots) = 0$. Hạng tử tự do của $g$ bằng $0$. Ta chỉ ra rằng $g \neq 0$.

Khai triển $f(x + y, x_2, \dots)$. Một từ $N$ của $f$ trong đó $x$ xuất hiện $e$ lần cho $2^e$ từ: tại mỗi vị trí của $x$, ta chọn $x$ hoặc $y$. Cách chọn “toàn $x$” cho các từ của $f(x, \dots)$, và cách chọn “toàn $y$” cho các từ của $f(y, \dots)$. Vậy $g = \sum_N c_N \sum_S N_S$. Ở đây $c_N$ là hệ số của $N$ trong $f$. Tập $S$ chạy trên các tập vị trí của $x$ trong $N$, trừ tập rỗng và tập mọi vị trí. Từ $N_S$ là từ $N$ với $y$ tại các vị trí trong $S$.

Cho $M$ là một từ của $f$ có hệ số $c \neq 0$, trong đó $x$ xuất hiện $e \geq 2$ lần. Cho $M'$ là từ $M$ sau khi thay chữ $x$ đầu tiên bằng $y$. Đây là $M_S$ với $S = \{\text{vị trí đầu tiên}\}$, và tập $S$ này được phép vì $e \geq 2$. Ngược lại, cho $N_S = M'$. Không từ nào của $f$ chứa $y$, nên $N$ là từ $M'$ với $x$ thay cho $y$, tức là $N = M$, và $S$ là tập các vị trí của $y$ trong $M'$. Vậy $M'$ xuất hiện một lần, và hệ số của $M'$ trong $g$ là $c \neq 0$. Vậy $g$ là một đồng nhất thức của $A$.

*Các bước dừng lại.* Mỗi từ $N_S$ có độ dài bằng độ dài của $N$, nên $\deg g \leq \deg f$. Trong $N_S$, chữ cái $x$ xuất hiện $e - \lvert S \rvert$ lần và $y$ xuất hiện $\lvert S \rvert$ lần, cả hai số đều không lớn hơn $e - 1$. Vậy $\deg_x g$ và $\deg_y g$ không lớn hơn $\deg_x f - 1$, và $\deg_v g \leq \deg_v f$ với các biến $v$ khác. Cho $\mu(f)$ là tổng của $3^{\deg_v f}$ trên các biến $v$ có $\deg_v f \geq 2$. Nếu $e_1 = \deg_x f$, thì bước này thay số hạng $3^{e_1}$ của $\mu$ bằng một số không lớn hơn $2 \cdot 3^{e_1 - 1} < 3^{e_1}$. Vậy $\mu(g) < \mu(f)$. Một dãy các số nguyên không âm giảm ở mỗi bước là một dãy hữu hạn. Do đó sau hữu hạn bước, ta được một đồng nhất thức $f$ có bậc không lớn hơn $d$ và hạng tử tự do bằng $0$. Trong $f$, mỗi biến xuất hiện nhiều nhất một lần trong mỗi từ.

*Bước cuối.* Chọn một từ $M$ của $f$ có ít biến nhất, và cho $x_{i_1}, \dots, x_{i_m}$ là các biến của $M$. Khi đó $m \geq 1$, vì hạng tử tự do bằng $0$, và $m \leq d$. Cho các biến khác bằng $0$; điều này được phép khi có hoặc không có đơn vị. Các từ còn lại chỉ dùng $x_{i_1}, \dots, x_{i_m}$, mỗi biến nhiều nhất một lần. Theo cách chọn $M$, mỗi từ đó dùng ít nhất $m$ biến, nên từ đó dùng mỗi biến này đúng một lần. Vậy ta được một đồng nhất thức đa tuyến tính bậc $m$, và đồng nhất thức này khác $0$, vì $M$ còn lại. Đặt lại tên các biến để $M = x_1 x_2 \cdots x_m$, và chia cho hệ số của $M$.
:::

::: example ex:plyi-linearize-square (Tuyến tính hóa một bình phương)
Cho $N$ là một $k$-đại số không có đơn vị sao cho $a^2 = 0$ với mọi $a \in N$. Đồng nhất thức $x^2$ có bậc $2$ theo $x$. Một bước cho
$$ (x + y)^2 - x^2 - y^2 = xy + yx . $$
Vậy $ab = -ba$ với mọi $a, b \in N$. Điều này đúng trong mọi đặc số, kể cả đặc số $2$; khi đó đẳng thức này nói rằng $ab = ba$.
:::

## Mở rộng trường vô hướng

Một đồng nhất thức đa tuyến tính vẫn đúng khi ta mở rộng trường vô hướng. Cho $F$ là một trường con của tâm của $A$. Khi đó $A$ là một $F$-đại số, và với một $F$-đại số giao hoán $C$, tích tensor $A \otimes_F C$ là một $F$-đại số với $(a \otimes c)(a' \otimes c') = aa' \otimes cc'$ (A6, @thm:tnsm-algebra).

::: proposition prop:plyi-extension (Mở rộng trường vô hướng) {lean="none: Mathlib has Algebra.TensorProduct.tmul_mul_tmul but no polynomial identities"}
Cho $A$ là một $k$-đại số có đơn vị và $f \in k\langle x_1, \dots, x_m \rangle$ là một đồng nhất thức đa tuyến tính của $A$.

1. Với mỗi $k$-đại số giao hoán $C$, đại số $A \otimes_k C$ thỏa $f$.
2. Cho $F$ là một trường con của tâm của $A$ chứa ảnh của $k$, và cho $C$ là một $F$-đại số giao hoán. Khi đó $A \otimes_F C$ thỏa $f$.
:::

::: proof
Nếu $A = 0$, thì $A \otimes_F C = 0$. Cho $A \neq 0$. Khi đó đồng cấu $k \to A$ là đơn ánh và biến $k$ lên một trường con của tâm, và phần 1 là phần 2 cho trường con này. Ta chứng minh phần 2. Vô hướng $\lambda \in k$ tác động lên $A \otimes_F C$ bởi $\lambda (a \otimes c) = (\lambda a) \otimes c$. Các tensor thuần $a \otimes c$ sinh $A \otimes_F C$ trên $k$. Vậy theo tính đa tuyến tính, chỉ cần lấy các đối số $a_i \otimes c_i$. Vì $C$ giao hoán,
$$ (a_{\sigma(1)} \otimes c_{\sigma(1)}) \cdots (a_{\sigma(m)} \otimes c_{\sigma(m)}) = a_{\sigma(1)} \cdots a_{\sigma(m)} \otimes c_1 c_2 \cdots c_m . $$
Với các hệ số $\alpha_\sigma$ của @eq:plyi-multilinear, ta được $f(a_1 \otimes c_1, \dots, a_m \otimes c_m) = f(a_1, \dots, a_m) \otimes c_1 \cdots c_m = 0$.
:::

::: example ex:plyi-lost-identity (Một đồng nhất thức bị mất)
Cho $\mathbb{F}_4 = \mathbb{F}_2[\omega]$ với $\omega^2 = \omega + 1$ là trường có bốn phần tử. Trường $\mathbb{F}_2$ thỏa $x^2 - x$, vì $0^2 = 0$ và $1^2 = 1$. Nhưng $\mathbb{F}_2 \otimes_{\mathbb{F}_2} \mathbb{F}_4 \cong \mathbb{F}_4$, và $\omega^2 - \omega = 1 \neq 0$. Vậy không thể bỏ giả thiết đa tuyến tính trong @prop:plyi-extension. Một bước tuyến tính hóa biến $x^2 - x$ thành $xy + yx$, và $\mathbb{F}_4$ thỏa đa thức này, vì $2ab = 0$.
:::

## Các đa thức chuẩn

::: definition def:plyi-standard (Đa thức chuẩn) {lean="none: Mathlib has no standard polynomials"}
Với $m \geq 1$, đa thức chuẩn bậc $m$ là
$$ s_m = \sum_{\sigma \in S_m} \operatorname{sgn}(\sigma) \, x_{\sigma(1)} x_{\sigma(2)} \cdots x_{\sigma(m)} . $$
Nếu $A$ thỏa $s_m$, ta nói rằng $A$ thỏa **đồng nhất thức chuẩn** bậc $m$.
:::

Các từ của $s_m$ đôi một khác nhau và các hệ số của chúng là $\pm 1$, nên $s_m \neq 0$. Chẳng hạn $s_1 = x_1$, $s_2 = x_1 x_2 - x_2 x_1$ và
$$ s_3 = x_1 x_2 x_3 - x_1 x_3 x_2 - x_2 x_1 x_3 + x_2 x_3 x_1 + x_3 x_1 x_2 - x_3 x_2 x_1 . $$

::: proposition prop:plyi-standard (Những tính chất đầu tiên) {lean="none: Mathlib has no standard polynomials"}
Cho $m \geq 1$, và cho $A$ và $B$ là các $k$-đại số có đơn vị.

1. Đa thức $s_m$ là đa tuyến tính. Với $a_1, \dots, a_m \in A$ sao cho $a_i = a_j$ với một cặp $i \neq j$ nào đó, ta có $s_m(a_1, \dots, a_m) = 0$.
2. Nếu $\dim_k A < m$, thì $A$ thỏa $s_m$.
3. Mọi $k$-đại số giao hoán đều thỏa $s_2$.
4. Nếu $A$ thỏa $f$, thì mọi đại số con và mọi đại số thương của $A$ đều thỏa $f$. Nếu mọi đại số $A_i$ của một họ đều thỏa $f$, thì tích $\prod_i A_i$ cũng thỏa $f$.
5. Nếu $A$ thỏa $f$ và $B$ thỏa $g$, thì $fg \neq 0$, và $A \times B$ thỏa $fg$.
:::

::: proof
1. Mỗi từ của $s_m$ chứa mỗi biến một lần. Cho $a_i = a_j$ với $i \neq j$, và cho $\tau$ là chuyển vị của $i$ và $j$. Ánh xạ $\sigma \mapsto \tau \sigma$ ghép các hoán vị thành từng cặp, và không $\sigma$ nào được ghép với chính nó. Vì $a_{\tau(l)} = a_l$ với mọi $l$, các từ của $\sigma$ và $\tau \sigma$ có cùng giá trị $a_{\sigma(1)} \cdots a_{\sigma(m)}$, và dấu của chúng ngược nhau. Vậy các số hạng triệt tiêu theo từng cặp. Ta không chia cho $2$, nên điều này cũng đúng trong đặc số $2$.

2. Cho $b_1, \dots, b_n$ là một cơ sở của $A$ với $n < m$. Theo tính đa tuyến tính, chỉ cần chỉ ra rằng $s_m(b_{j_1}, \dots, b_{j_m}) = 0$. Vì $n < m$, hai trong các chỉ số $j_1, \dots, j_m$ bằng nhau, và phần 1 cho $0$.

3. Đây là $s_2(a, b) = ab - ba = 0$.

4. Các giá trị của $f$ trên một đại số con là các giá trị trên $A$, nên chúng bằng $0$. Với một iđêan $I$, giá trị của $f$ tại các lớp $a_i + I$ là lớp của $f(a_1, \dots, a_n)$, và lớp này bằng $0$. Trong một tích, giá trị của $f$ được tính trong từng thành phần, nên giá trị đó bằng $0$.

5. Cho $d = \deg f$ và $e = \deg g$, và chọn một từ $w$ độ dài $d$ trong $f$ và một từ $w'$ độ dài $e$ trong $g$, với các hệ số khác không $c$ và $c'$. Hệ số của $ww'$ trong $fg$ là tổng các tích hệ số của mọi cặp gồm một từ $u$ của $f$ và một từ $u'$ của $g$ với $uu' = ww'$. Vì $\lvert u \rvert \leq d$ và $\lvert u' \rvert \leq e$, một cặp như vậy có $\lvert u \rvert = d$, nên $u = w$ và $u' = w'$. Vậy hệ số đó là $cc' \neq 0$, và $fg \neq 0$. Trong $A \times B$, giá trị của $fg$ tại $(a_i, b_i)$ là $(f(a) g(a), f(b) g(b)) = (0 \cdot g(a), f(b) \cdot 0) = 0$.
:::

Các quaternion $\mathbb{H}$ có chiều $4$ trên $\mathbb{R}$, nên chúng thỏa $s_5$. Theo phần 2, mọi đại số có chiều hữu hạn là một PI-đại số. Đại số $M_n(C)$ trên một $k$-đại số giao hoán $C$ có chiều vô hạn cũng là một PI-đại số, theo @thm:plyi-amitsur-levitzki.

## Đại số ngoài

::: example ex:plyi-exterior (Đại số ngoài)
Cho $V$ là một $k$-không gian với cơ sở $e_1, e_2, \dots$, hữu hạn hoặc vô hạn, và $E = \Lambda(V)$ là [[exterior-algebra|đại số ngoài]] của $V$ (A6, @def:talg-exterior-algebra). Với một tập hữu hạn các chỉ số $S = \{s_1 < \dots < s_r\}$, ta viết $e_S = e_{s_1} \cdots e_{s_r}$, với tích của $E$. Cho $E_0$ là không gian sinh bởi các $e_S$ với $\lvert S \rvert$ chẵn, và $E_1$ là không gian sinh bởi các $e_S$ với $\lvert S \rvert$ lẻ.

Các từ theo các $e_i$ sinh $E$. Trong $E$ ta có $e_i e_i = 0$, và theo @eq:talg-anticommute, mỗi lần đổi chỗ hai phần tử kề nhau $e_i e_j$ làm đổi dấu. Vậy các $e_S$ sinh $E$, và $e_S e_T$ bằng $0$ hoặc $\pm e_{S \cup T}$. Nói riêng, $E_1 E_1 \subseteq E_0$. Để chuyển $e_T$ qua $e_S$, ta thực hiện $\lvert S \rvert \lvert T \rvert$ lần đổi chỗ, nên $e_S e_T = (-1)^{\lvert S \rvert \lvert T \rvert} e_T e_S$. Vậy mọi phần tử của $E_0$ giao hoán với mọi phần tử của $E$, và $uv = -vu$ với $u, v \in E_1$. Viết $a = a_0 + a_1$ và $b = b_0 + b_1$ với $a_0, b_0 \in E_0$ và $a_1, b_1 \in E_1$. Khi đó
$$ ab - ba = a_1 b_1 - b_1 a_1 = 2 a_1 b_1 \in E_0 . $$
Vậy $ab - ba$ nằm trong tâm, và $E$ thỏa đồng nhất thức bậc $3$ là $(x_1 x_2 - x_2 x_1) x_3 - x_3 (x_1 x_2 - x_2 x_1)$.

Nếu $k$ có đặc số $2$, thì $ab - ba = 2 a_1 b_1 = 0$, và $E$ giao hoán. Nếu $k$ có đặc số $0$ và $V$ có chiều vô hạn, thì $E$ không thỏa đa thức chuẩn nào (@exr:plyi-exterior-infinite). Vậy một PI-đại số không nhất thiết thỏa một $s_m$ nào.
:::

## Những đại số không có đồng nhất thức

::: proposition prop:plyi-no-identity (Những đại số không có đồng nhất thức) {lean="none: Mathlib has no polynomial identities"}
1. Với mọi trường $k$, đại số tự do $k\langle x, y \rangle$ không thỏa đồng nhất thức đa thức nào.
2. Nếu $k$ có đặc số $0$, đại số Weyl $A_1(k)$ không thỏa đồng nhất thức đa thức nào.
:::

::: proof
1. Cho $f \in k\langle x_1, \dots, x_n \rangle$ là một đa thức khác không, và đặt $z_i = x^i y$ với $i = 1, \dots, n$. Một từ $x_{i_1} \cdots x_{i_r}$ có giá trị $x^{i_1} y x^{i_2} y \cdots x^{i_r} y$ tại $(z_1, \dots, z_n)$. Từ theo $x$ và $y$ này cho lại $i_1, \dots, i_r$: đó là số chữ cái $x$ đứng trước mỗi chữ $y$. Vậy các từ khác nhau của $f$ có giá trị khác nhau, và các giá trị này là các từ cơ sở của $k\langle x, y \rangle$. Do đó $f(z_1, \dots, z_n)$ có cùng các hệ số khác không như $f$, và $f(z_1, \dots, z_n) \neq 0$.

2. Giả sử $A_1(k)$ thỏa một đồng nhất thức. Đại số này khác $0$, nên theo @prop:plyi-linearization, nó thỏa một đồng nhất thức đa tuyến tính $h = \sum_\sigma \alpha_\sigma x_{\sigma(1)} \cdots x_{\sigma(m)}$ với $\alpha_{\mathrm{id}} = 1$. Cho $\theta : A_1(k) \to \operatorname{End}_k(k[x])$ là đồng cấu đứng trước @prop:weya-operators, đồng cấu biến $x$ thành phép nhân với $x$ và biến $\partial$ thành $\frac{d}{dx}$. Ta chỉ dùng tính chất $\theta$ là một đồng cấu.

Đặt $E = x \partial$. Khi đó $\theta(E)(x^j) = x \cdot j x^{j - 1} = j x^j$ với mọi $j \geq 0$, nên $\theta(p(E))(x^j) = p(j) x^j$ với mọi $p \in k[t]$. Với $i = 1, \dots, m$, cho
$$ p_i(t) = \prod_{l} \frac{t - l}{(m + 1 - i) - l} , $$
trong đó $l$ chạy trên $\{1, \dots, m\}$ trừ $m + 1 - i$. Các mẫu số là những số nguyên khác $0$ và có giá trị tuyệt đối nhỏ hơn $m$, và chúng khác $0$ trong $k$, vì $k$ có đặc số $0$. Vậy $p_i(m + 1 - i) = 1$, và $p_i(l) = 0$ với các $l \in \{1, \dots, m\}$ khác.

Cho $u_i = p_i(E) x$. Khi đó $\theta(u_i)(x^j) = p_i(j + 1) x^{j + 1}$. Với $\sigma \in S_m$, áp dụng $\theta(u_{\sigma(1)} \cdots u_{\sigma(m)})$ cho đa thức $1$. Nhân tử $u_{\sigma(m)}$ tác động trước, và $u_{\sigma(t)}$ tác động lên $x^{m - t}$. Vậy
$$ \theta(u_{\sigma(1)} \cdots u_{\sigma(m)})(1) = \prod_{t=1}^{m} p_{\sigma(t)}(m + 1 - t) \; x^m . $$
Nhân tử với chỉ số $t$ bằng $1$ nếu $\sigma(t) = t$ và bằng $0$ trong trường hợp khác. Vậy tích này bằng $x^m$ với $\sigma = \mathrm{id}$ và bằng $0$ với mọi $\sigma$ khác. Do đó $\theta(h(u_1, \dots, u_m))(1) = \alpha_{\mathrm{id}} x^m = x^m \neq 0$. Vậy $h(u_1, \dots, u_m) \neq 0$, mâu thuẫn.
:::

Đặc số $0$ chỉ được dùng để làm cho $1, \dots, m$ đôi một khác nhau trong $k$. Trong đặc số $p$, đại số $A_1(k)$ thỏa $s_{2p}$ (@exr:plyi-weyl-char-p). Cùng với phần 4 của @prop:plyi-standard, phần 1 cho một kết quả mạnh hơn: một đại số chứa một đại số tự do trên hai chữ cái không thỏa đồng nhất thức nào. Theo lưỡng phân Jategaonkar (@thm:oreq-jategaonkar), điều này đúng với mọi miền $R$ trên $k$ có các phần tử khác không $a, b$ sao cho $Ra \cap Rb = 0$ (@exr:plyi-domain-ore).

::: check chk:plyi-identities

1. $x_1 x_2 + x_2 x_1$ có là một đồng nhất thức của $\mathbb{F}_2$ không? $x_1^2$ có là một đồng nhất thức của một đại số có đơn vị $A \neq 0$ không?
2. Thực hiện một bước tuyến tính hóa cho $f = x_1^2 x_2$. Đa thức $g$ có những từ nào?
3. Chỉ ra rằng mọi $k$-đại số có đơn vị và có chiều $2$ đều giao hoán. Dùng cơ sở $1, a$.
:::
