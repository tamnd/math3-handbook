---
title: "Cận dưới: đi lên bằng những cái tên lớn"
source: content/F13-proof-theory/12-beyond-predicativity/06-impd-lower.md
source_hash: "a1903d68"
translator: agent
reviewed_by: ""
---

Trong Chương 4, $\mathsf{PA}(X)$ đi lên đến $\varepsilon_0$ theo các số thứ tự mà nó đã đạt tới: từ $\alpha$ đến $\omega^\alpha$, mỗi lần một bước nhảy (@thm:gent-lower). Lý thuyết $\mathsf{ID}_1$ thực hiện cùng những bước nhảy ấy, nhưng nó bắt đầu ở cái tên $\Omega + 1$. Mỗi bước nhảy cho một cái tên mới ở trên $\Omega$, và $\psi$ đưa cái tên ấy xuống một số thứ tự đếm được.

## Định lý

Từ đây mọi *ký hiệu số thứ tự* đều là ký hiệu số thứ tự của @def:impd-notation, dưới dạng mã, và $<$ là thứ tự của chúng. Lý thuyết $\mathsf{PRA}$ định nghĩa thứ tự, tổng và hàm $K$, và $\mathsf{ID}_1$ chứa $\mathsf{PA}$. Một công thức $F(x)$ của $\mathsf{ID}_1$ có thể có thêm những biến tự do khác. *Quy nạp siêu hạn đến $t$ cho $F$* là công thức
$$ \forall x \, \bigl( \forall y < x \; F(y) \rightarrow F(x) \bigr) \rightarrow \forall y < t \; F(y) , $$ {#eq:impd-ti}
trong đó $x$ và $y$ chỉ các ký hiệu số thứ tự.

::: theorem thm:impd-lower (Chứng minh thứ tự tốt trong $\mathsf{ID}_1$) {lean="none: Mathlib không có số học Peano cùng với các chứng minh của nó"}
Với mỗi ký hiệu số thứ tự $t < \Omega$ và mỗi công thức $F(x)$ trong ngôn ngữ của nó, $\mathsf{ID}_1$ chứng minh quy nạp siêu hạn đến $t$ cho $F$. Vậy số thứ tự chứng minh của $\mathsf{ID}_1$ ít nhất bằng $\psi(\varepsilon_{\Omega + 1})$.
:::

Chứng minh dùng một số tính chất của các ký hiệu số thứ tự. Lý thuyết $\mathsf{PRA}$ chứng minh chúng bằng quy nạp theo kích thước, từ các quy tắc của @def:impd-notation. Ta đọc $\omega^e$ là $e$ nếu $e$ là $\Omega$ hoặc $\psi(c)$.

1. Thứ tự này là tuyến tính, và @lem:gent-blocks đúng đối với các tổng và các lũy thừa của $\omega$. Nếu $c \ge a$ thì $c = a + d$, và mọi số hạng của $d$ đều là số hạng của $c$.
2. Ta có $K(a + b) \subseteq K(a) \cup K(b)$, $K(\omega^a) = K(a)$, và $K(0) = K(\Omega) = \emptyset$.
3. Nếu $a < \Omega$ thì mọi phần tử của $K(a)$ đều không lớn hơn $a$. Và $a$ được dựng từ các phần tử ấy và $0$ bằng các tổng và các lũy thừa của $\omega$.

## Tập các ký hiệu số thứ tự đạt tới được

Gọi $W$ là phần đạt tới được của các ký hiệu số thứ tự dưới $\Omega$. Toán tử của nó là công thức dương “$x$ là một ký hiệu số thứ tự dưới $\Omega$, và $P(y)$ với mọi ký hiệu số thứ tự $y < x$”. Theo @eq:impd-id-closed và phần đầu của @ex:impd-id1-uses,
$$ a \in W \quad \Longleftrightarrow \quad a < \Omega \text{ và } b \in W \text{ với mọi } b < a . $$ {#eq:impd-w-fixed}
Vậy $W$ đóng xuống dưới: nếu $a \in W$ và $b < a$ thì $b \in W$. Lược đồ tập nhỏ nhất @eq:impd-id-least cho ta *phép quy nạp trên $W$*. Nếu với mỗi $a \in W$, $F(a)$ suy ra được từ $F(b)$ với mọi $b < a$, thì $F$ đúng trên $W$. Để thấy điều này, hãy dùng lược đồ cho công thức $a \in W \rightarrow F(a)$.

::: lemma lem:impd-w-closed (Tổng và lũy thừa) {lean="none: Mathlib không có số học Peano cùng với các chứng minh của nó"}
Lý thuyết $\mathsf{ID}_1$ chứng minh: nếu $a, b \in W$ thì $a + b \in W$ và $\omega^a \in W$.
:::

::: proof
*Tổng.* Cố định $a \in W$. Ta chỉ ra $a + b \in W$ bằng quy nạp theo $b \in W$. Cho $c < a + b$. Khi đó $c < a$, hoặc $c = a + d$ với $d < b$. Trong cả hai trường hợp, $c \in W$, theo @eq:impd-w-fixed hoặc theo giả thiết quy nạp. Vậy $a + b \in W$.

*Lũy thừa.* Ta dùng quy nạp theo $a \in W$. Cho $c < \omega^a$. Nếu $c = 0$ thì $c \in W$, vì không có gì ở dưới nó. Nếu $c$ khác 0 thì $c < \omega^{d} \cdot n$ với một $d < a$ nào đó và một số $n$ nào đó. Theo giả thiết quy nạp, $\omega^{d} \in W$. Theo phần đầu và quy nạp thông thường theo $n$, ta có $\omega^{d} \cdot n \in W$, và do đó $c \in W$.
:::

## Những cái tên ở trên $\Omega$

Một ký hiệu số thứ tự ở trên $\Omega$ không thuộc $W$. Nhưng ta có thể nói rằng nó được dựng từ các phần tử của $W$. Đặt
$$ M = \{ a : K(a) \subseteq W \} . $$ {#eq:impd-m}
Theo tính chất 2, $0$ và $\Omega$ thuộc $M$, và $M$ đóng dưới các tổng và các lũy thừa của $\omega$. Nếu $a \in M$ và $\omega^d$ là một số hạng của $a$ thì $d \in M$, vì $K(d) \subseteq K(a)$. Hơn nữa, một ký hiệu số thứ tự $a < \Omega$ thuộc $M$ khi và chỉ khi nó thuộc $W$. Điều này suy ra từ tính chất 3: nếu $a \in W$ thì các phần tử của $K(a)$ thuộc $W$, vì $W$ đóng xuống dưới. Nếu $K(a) \subseteq W$ thì $a \in W$, theo @lem:impd-w-closed.

Ta gọi $F$ là *lũy tiến trên $M$* nếu $F(a)$ đúng với mỗi $a \in M$ sao cho $F(b)$ đúng với mọi $b < a$ thuộc $M$. Đặt $\Omega_0 = \Omega + 1$ và $\Omega_{n + 1} = \omega^{\Omega_n}$. Mọi $\Omega_n$ đều thuộc $M$, vì $K(\Omega_n) = \emptyset$.

::: lemma lem:impd-m-induction (Quy nạp trên $M$) {lean="none: Mathlib không có số học Peano cùng với các chứng minh của nó"}
Với mỗi số $n$ và mỗi công thức $F$, $\mathsf{ID}_1$ chứng minh: nếu $F$ lũy tiến trên $M$ thì $F(a)$ đúng với mọi $a < \Omega_n$ thuộc $M$.
:::

::: proof
Ta dùng quy nạp theo $n$, ở bên ngoài lý thuyết. Giả sử $F$ lũy tiến trên $M$.

*Với $n = 0$.* Các phần tử của $M$ dưới $\Omega$ là các phần tử của $W$. Vậy $F$ đúng với chúng, bằng quy nạp trên $W$, và sau đó đúng với $\Omega$, vì $F$ lũy tiến.

*Từ $n$ đến $n + 1$.* Như trong @eq:gent-jump, nhưng chỉ trên $M$, gọi $F'(\xi)$ là công thức: với mỗi $a \in M$, nếu $F$ đúng trong $M$ ở dưới $a$ thì $F$ đúng trong $M$ ở dưới $a + \omega^\xi$. Ta chỉ ra rằng $F'$ lũy tiến trên $M$. Cho $\xi \in M$, giả sử $F'(\xi')$ đúng với mọi $\xi' < \xi$ thuộc $M$, và giả sử $F$ đúng trong $M$ ở dưới $a \in M$. Lấy $c \in M$ với $c < a + \omega^\xi$. Nếu $c < a$ thì không còn gì phải chứng minh. Nếu $c = a$ thì $F(c)$ đúng vì $F$ lũy tiến. Trong trường hợp còn lại, $c = a + d$ với $0 \ne d < \omega^\xi$. Gọi $\omega^{\xi'}$ là số hạng đầu tiên của $d$, và lấy $k$ lớn hơn số các số hạng của $d$. Khi đó $\xi' < \xi$ và $d < \omega^{\xi'} \cdot k$. Vì $\omega^{\xi'}$ là một số hạng của $c \in M$, ta có $\xi' \in M$. Vậy ta được dùng $F'(\xi')$ cho $a$, rồi cho $a + \omega^{\xi'}$, và cứ thế tiếp tục. Bằng quy nạp thông thường theo $k$, $F$ đúng trong $M$ ở dưới $a + \omega^{\xi'} \cdot k$. Điều này cho ta $F(c)$.

Theo giả thiết quy nạp cho $n$ và công thức $F'$, $F'(\xi)$ đúng với mọi $\xi < \Omega_n$ thuộc $M$. Vì $\Omega_n \in M$ và $F'$ lũy tiến, $F'(\Omega_n)$ cũng đúng. Với $a = 0$, điều này nói rằng $F$ đúng trong $M$ ở dưới $\omega^{\Omega_n} = \Omega_{n + 1}$.
:::

## Đường đi xuống

::: lemma lem:impd-psi-w (Các giá trị của $\psi$ đạt tới được) {lean="none: Mathlib không có số học Peano cùng với các chứng minh của nó"}
Gọi $G(a)$ là khẳng định: nếu $\psi(a)$ là một ký hiệu số thứ tự thì $\psi(a) \in W$. Lý thuyết $\mathsf{ID}_1$ chứng minh rằng $G$ lũy tiến trên $M$.
:::

::: proof
Cho $\psi(a)$ là một ký hiệu số thứ tự, và giả sử $G(b)$ đúng với mọi $b < a$ thuộc $M$. Theo @eq:impd-w-fixed, chỉ cần chỉ ra $c \in W$ với mọi $c < \psi(a)$. Ta dùng quy nạp theo kích thước của $c$.

Nếu $c$ không phải là một số hạng duy nhất $\psi(b)$ thì các phần tử của $K(c)$ có kích thước nhỏ hơn kích thước của $c$. Theo tính chất 3, chúng không lớn hơn $c$, nên chúng ở dưới $\psi(a)$. Theo giả thiết quy nạp, chúng thuộc $W$. Vậy $c \in M$, và vì $c < \Omega$, ta có $c \in W$.

Bây giờ cho $c = \psi(b)$. Khi đó $b < a$ theo quy tắc của thứ tự. Lấy một phần tử $\psi(d)$ của $K(b)$. Vì $\psi(b)$ là một ký hiệu số thứ tự, $d < b$. Vậy $\psi(d) < \psi(b) < \psi(a)$, và $\psi(d)$ có kích thước nhỏ hơn kích thước của $c$. Theo giả thiết quy nạp, $\psi(d) \in W$. Điều này đúng với mọi phần tử của $K(b)$, nên $b \in M$. Bây giờ $G(b)$ cho ta $\psi(b) \in W$.
:::

::: proof {of=thm:impd-lower}
Cho $n$ là một số. Theo @lem:impd-m-induction cho $n + 1$ và theo @lem:impd-psi-w, $G(\Omega_n)$ đúng. Vì $K(\Omega_n) = \emptyset$, $\psi(\Omega_n)$ là một ký hiệu số thứ tự. Vậy $\mathsf{ID}_1$ chứng minh $\psi(\Omega_n) \in W$.

Cho $t < \Omega$ là một ký hiệu số thứ tự. Các phần tử của $K(t)$ là hữu hạn số hạng $\psi(b)$. Mỗi $b$ ở dưới một $\Omega_n$ nào đó, vì các số $\Omega_n$ có giới hạn $\varepsilon_{\Omega + 1}$. Vậy có một $n$ chung sao cho mọi phần tử của $K(t)$ đều ở dưới $\psi(\Omega_n)$. Số này là một số epsilon, nên $t < \psi(\Omega_n)$ theo tính chất 3. Nếu tiền đề của @eq:impd-ti đúng thì $F$ đúng trên $W$, bằng quy nạp trên $W$, và do đó đúng với mọi $y < t$.

Với công thức $X(x)$, điều này cho ta một thứ tự có kiểu $t$, theo @thm:impd-notation. Cận trên nhỏ nhất của mọi $t < \Omega$ là $\psi(\varepsilon_{\Omega + 1})$.
:::

Đi lên như vậy nhanh đến mức nào? Theo @eq:impd-base-omega, $\Omega_1 = \Omega \cdot \omega$, $\Omega_2 = \Omega^\omega$ và $\Omega_3 = \Omega^{\Omega^\omega}$. Từ @thm:impd-psi-values, và từ @exr:impd-psi-multiples cho $\Omega_1$, ta được các giá trị trong @fig:impd-lower: $\psi(\Omega_0) = \varepsilon_{\varphi_2(0) + 1}$, $\psi(\Omega_1) = \varphi_2(\omega)$ và $\psi(\Omega_2) = \varphi_\omega(0)$. Vậy $\varepsilon_0$ và $\varphi_2(0)$ bị vượt qua ngay ở bước đầu tiên. Số thứ tự $\Gamma_0 = \psi(\Omega^\Omega)$, giới hạn của Chương 11, nhỏ hơn $\psi(\Omega_3)$.

::: figure fig:impd-lower {fig=f13-impd-lower width=0.95}
Đường đi lên. Ở hàng trên, các bước nhảy dẫn từ $\Omega_0 = \Omega + 1$ đến $\Omega_1, \Omega_2, \Omega_3$. Hàm $\psi$ đưa mỗi số ấy xuống một phần tử của $W$ ở hàng dưới.
:::

Chứng minh này phi vị từ ở chỗ nào? Công thức $G$ nói về $W$, và chứng minh dùng lược đồ tập nhỏ nhất cho những công thức thuộc loại này. Trong trường hợp $n = 0$ của @lem:impd-m-induction, tập $W$ được dùng để chứng minh một điều về chính $W$.

::: check chk:impd-lower

1. Số $n$ nhỏ nhất với $\varphi_3(0) < \psi(\Omega_n)$ là bao nhiêu?
2. Việc $\psi(b)$ là một ký hiệu số thứ tự, chứ không chỉ là một biểu thức, được dùng ở chỗ nào trong chứng minh của @lem:impd-psi-w?
3. Vì sao $\Omega$ thuộc $M$ nhưng không thuộc $W$?
:::
