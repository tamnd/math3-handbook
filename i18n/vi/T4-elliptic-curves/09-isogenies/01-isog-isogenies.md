---
title: "Đẳng giống"
source: content/T4-elliptic-curves/09-isogenies/01-isog-isogenies.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Trong suốt chương, $K$ là một trường có đặc số $p \neq 2$, cho phép $p = 0$, và $\overline{K}$ là một bao đóng đại số của $K$. Một đường cong eliptic trên $K$ sẽ được cho bởi một phương trình
$$ E : \ y^2 = f(x) , \qquad f(x) = x^3 + a_2x^2 + a_4x + a_6 \in K[x] , $$ {#eq:isog-curve}
trong đó $f$ có ba nghiệm phân biệt trong $\overline{K}$. Khi $p \neq 2$, phép bù bình phương theo $y$ là một phép đổi biến chấp nhận được (@def:glaw-change), nên mọi đường cong của @def:glaw-elliptic-curve đều có một phương trình như vậy. Đặc số 2 cần dạng Weierstrass đầy đủ, và ta để nó cho [@silverman2009, Chapter III].

## Ánh xạ hữu tỉ

Trường hàm $\overline{K}(E)$ là trường các phân thức của $\overline{K}[x, y]/(y^2 - f(x))$, như trong @cor:cubc-function-field. Vì $f$ không phải là một bình phương trong $\overline{K}(x)$, $\overline{K}(E) = \overline{K}(x)(y)$ có bậc 2 trên $\overline{K}(x)$, và mỗi $h \in \overline{K}(E)$ viết được duy nhất dưới dạng $h = a + by$ với $a, b \in \overline{K}(x)$. Tại một điểm $P = (x_0, y_0)$ mà ở đó $a$ và $b$ xác định, ta đặt $h(P) = a(x_0) + b(x_0)y_0$.

Một $h$ khác không chỉ triệt tiêu tại hữu hạn điểm. Thật vậy, $N = a^2 - b^2f \neq 0$ vì $f$ không phải là một bình phương, và $h(P) = 0$ cho $N(x_0) = h(P)\,(a(x_0) - b(x_0)y_0) = 0$.

Cho $E' : y^2 = g(x)$ là một đường cong thứ hai có dạng @eq:isog-curve. Một *ánh xạ hữu tỉ* $\phi : E \to E'$ là một cặp $(R_1, R_2)$ gồm các phần tử của $\overline{K}(E)$ với $R_2^2 = g(R_1)$. Nó gửi $P$ tới $(R_1(P), R_2(P))$ ở mọi nơi cả hai đều xác định. Ta tạm công nhận rằng nó mở rộng được lên toàn bộ $E(\overline{K})$ [@silverman2009, Proposition II.2.1]. Theo đoạn trước, hai ánh xạ hữu tỉ trùng nhau tại vô hạn điểm thì bằng nhau. Ánh xạ nhận giá trị $O'$ tại mọi điểm được coi là ánh xạ hằng. Ánh xạ được gọi là *xác định trên* $K$ khi $R_1, R_2 \in K(E)$.

::: definition def:isog-isogeny (Đẳng giống)
Cho $E$ và $E'$ là các đường cong eliptic trên $K$. Một **đẳng giống** $\phi : E \to E'$ là một ánh xạ hữu tỉ không phải ánh xạ hằng và gửi $O$ tới $O'$. Hai đường cong được gọi là *đẳng giống* khi có một đẳng giống từ $E$ tới $E'$. Một đẳng giống từ $E$ tới chính nó được gọi là một *tự đồng cấu* của $E$.
:::

1. Với một số nguyên $n \neq 0$, **ánh xạ nhân với n** $[n] : E \to E$ gửi $P$ tới $nP$. Nó là một ánh xạ hữu tỉ theo @prop:glaw-formulas. Với $n$ lẻ, nó giữ cố định các điểm cấp 2, còn @sec:isog-degree xử lý $n = 2$ và các hợp thành, nên nó không phải ánh xạ hằng. Hạt nhân của nó là nhóm $E[n]$ gồm các điểm có $nP = O$ (@def:tors-torsion-point).
2. Với $E$ trên $\mathbb{F}_q$, tự đồng cấu Frobenius $\varphi(x, y) = (x^q, y^q)$ của @def:ecff-frobenius là một tự đồng cấu.
3. Ánh xạ $\phi$ của @prop:mord-two-isogeny là một đẳng giống từ $y^2 = x^3 + ax^2 + bx$ tới $\bar{E}$. Với $y^2 = x^3 - x$, nó là $\phi(x, y) = (x - 1/x, \ y(1 + 1/x^2))$ lên $y^2 = x^3 + 4x$ (@fig:isog-opening).
4. Nếu $K$ chứa một căn bậc hai $i$ của $-1$, thì $[i](x, y) = (-x, iy)$ là một tự đồng cấu của $y^2 = x^3 - x$, vì $(iy)^2 = -(x^3 - x) = (-x)^3 - (-x)$.

Một phép tịnh tiến $P \mapsto P + T$ với $T \neq O$ không phải là một đẳng giống, vì nó di chuyển $O$. Định nghĩa không đòi hỏi $\phi$ tôn trọng phép cộng, và định lý tiếp theo nói rằng điều này tự động đúng.

::: theorem thm:isog-homomorphism (Các đẳng giống là các đồng cấu)
Cho $\phi : E \to E'$ là một đẳng giống. Khi đó $\phi(P + Q) = \phi(P) + \phi(Q)$ với mọi $P, Q \in E(\overline{K})$.
:::

Ta không chứng minh định lý trong trường hợp tổng quát; xem [@silverman2009, Theorem III.4.8], chứng minh ở đó dùng nhóm các lớp ước. Trên một trường con của $\mathbb{C}$, mặt xuyến của Chương 8 cho một chứng minh (@exr:isog-homomorphism-tori). Với $[n]$ và $\varphi$, định lý đúng theo @prop:ecff-frobenius-hom, và với đẳng giống bậc 2, nó đúng theo @prop:mord-two-isogeny.

*Hạt nhân* $\ker \phi$ của $\phi$ là tập các $P$ với $\phi(P) = O'$, một nhóm con theo định lý trên. Các tự đồng cấu của Chương 6 chính là các tự đồng cấu ở đây cùng với $0$. Tổng $\phi + \psi$, cho bởi $P \mapsto \phi(P) + \psi(P)$, là một đẳng giống trừ khi nó là ánh xạ không. Ta viết $\operatorname{Hom}(E, E')$ cho nhóm các đẳng giống $E \to E'$ cùng với $0$. Hợp thành của các đẳng giống lại là một đẳng giống, theo @sec:isog-degree. Như trong Chương 6, ta viết $n$ thay cho $[n]$ và $\psi\phi$ thay cho $\psi \circ \phi$.

## Dạng của một đẳng giống

Bổ đề tiếp theo chứng minh điều mà Chương 6 đã hứa: tọa độ thứ nhất của $\phi(P)$ là một hàm hữu tỉ của $x(P)$.

::: lemma lem:isog-form (Dạng của một đẳng giống)
Cho $\phi : E \to E'$ là một đẳng giống giữa các đường cong $y^2 = f(x)$ và $y^2 = g(x)$. Khi đó có $r, s \in \overline{K}(x)$, với $r$ không phải hằng và $s \neq 0$, sao cho
$$ \phi(x, y) = \bigl(r(x), \ y\,s(x)\bigr) , \qquad f(x)\,s(x)^2 = g(r(x)) . $$ {#eq:isog-form}
:::

::: proof
Gọi $\sigma$ là tự đẳng cấu $a + by \mapsto a - by$ của $\overline{K}(E)$ trên $\overline{K}(x)$. Theo tọa độ, $h \circ [-1] = \sigma(h)$, vì $-(x, y) = (x, -y)$. Viết $\phi = (R_1, R_2)$. Theo @thm:isog-homomorphism, $\phi(-P) = -\phi(P)$ với mọi $P$, điều này cho $\sigma(R_1) = R_1$ và $\sigma(R_2) = -R_2$. Viết $R_1 = a + by$, đẳng thức thứ nhất nói rằng $b = 0$, nên $R_1 = r(x)$. Đẳng thức thứ hai nói rằng $R_2$ không có phần nào nằm trong $\overline{K}(x)$, nên $R_2 = y\,s(x)$. Hệ thức $R_2^2 = g(R_1)$ trở thành $f s^2 = g(r)$.

Nếu $s = 0$ thì $g(r) = 0$, nên $r$ là một nghiệm của $g$ và $\phi$ là ánh xạ hằng. Nếu $r$ là một hằng số $c$ thì $f s^2 = g(c)$, và khi đó $f$ sẽ bằng một hằng số nhân với một bình phương. Vậy $r$ không phải hằng và $s \neq 0$.
:::

Với đẳng giống $\phi$ của $y^2 = x^3 - x$ ở trên, $r = (x^2 - 1)/x$ và $s = (x^2 + 1)/x^2$. Hạt nhân của nó là $\{O, T\}$ với $T = (0, 0)$, điểm mà tại đó $r$ có một cực điểm. Điểm $P = (2, \sqrt6)$ trên nhánh và điểm $P + T = (-\tfrac12, \tfrac{\sqrt6}{4})$ trên ô van đều đi tới $(\tfrac32, \tfrac54\sqrt6)$.

Mỗi điểm cấp 2 của $y^2 = x^3 - x$ cho một đẳng giống loại này, lên ba đường cong khác nhau (@fig:isog-kernel). Mục 9.3 đưa ra các công thức.

::: figure fig:isog-kernel {fig=t4-isog-kernel width=0.85}
Các điểm thực của $y^2 = x^3 - x$ và ba điểm cấp 2 của nó, $T_1 = (-1, 0)$, $T_2 = (0, 0)$ và $T_3 = (1, 0)$. Nhóm con $\{O, T_k\}$ là hạt nhân của một đẳng giống bậc 2 lên đường cong được ghi bên cạnh $T_k$: $y^2 = x^3 - 11x + 14$, $y^2 = x^3 + 4x$ và $y^2 = x^3 - 11x - 14$. Đường cong thứ nhất và đường cong cuối có $j = 287496$, còn đường cong ở giữa có $j = 1728$.
:::

::: check chk:isog-isogenies
1. $(x, y) \mapsto (x + 1, y)$ có phải là một đẳng giống từ $y^2 = x^3 - x$ tới $y^2 = (x - 1)^3 - (x - 1)$ không? Nó có phải là một đẳng cấu giữa các đường cong không?
2. Hãy tìm $r$ và $s$ của @lem:isog-form cho $[-1]$ và cho $[i]$ trên $y^2 = x^3 - x$.
3. Vì sao một ánh xạ hằng $E \to E'$ với giá trị $O'$ không phải là một đẳng giống, mặc dù nó là một đồng cấu?
:::
