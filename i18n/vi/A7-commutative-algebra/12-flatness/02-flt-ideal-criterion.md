---
title: "Tiêu chuẩn iđêan"
source: content/A7-commutative-algebra/12-flatness/02-flt-ideal-criterion.md
source_hash: "104d93ff"
translator: agent
reviewed_by: ""
---

Định nghĩa tính phẳng nói về mọi ánh xạ đơn ánh. Chỉ cần kiểm tra các phép nhúng $I \subseteq A$ của các iđêan hữu hạn sinh là đủ. Với một iđêan $I$ và một môđun $M$, đặt
$$ \mu_I : I \otimes_A M \to M, \qquad a \otimes m \mapsto am . $$ {#eq:flt-mu}
Đó là $I \otimes_A M \to A \otimes_A M$ hợp với đẳng cấu $A \otimes_A M \cong M$, và ảnh của nó là $IM$. Vậy $\mu_I$ là đơn ánh đúng khi $I \otimes_A M \to IM$ là một đẳng cấu (@fig:flt-ideal-criterion).

::: theorem thm:flt-ideal-criterion (Tiêu chuẩn iđêan)
Với một môđun $M$ trên một vành $A$, các điều sau tương đương.

1. Môđun $M$ là phẳng.
2. Ánh xạ $\mu_I : I \otimes_A M \to M$ là đơn ánh với mọi iđêan $I$ của $A$.
3. Ánh xạ $\mu_I$ là đơn ánh với mọi iđêan hữu hạn sinh $I$ của $A$.
:::

::: proof
Tính phẳng áp dụng cho $I \to A$ cho phần 2, và phần 2 chứa phần 3.

*Phần 3 kéo theo phần 2.* Cho $z = \sum_i a_i \otimes m_i \in I \otimes_A M$ với $\mu_I(z) = 0$, và cho $I_0$ là iđêan sinh bởi hữu hạn các phần tử $a_i$. Phần tử $z_0 = \sum_i a_i \otimes m_i$ của $I_0 \otimes_A M$ có $\mu_{I_0}(z_0) = 0$, nên $z_0 = 0$ theo phần 3. Ánh xạ $I_0 \otimes_A M \to I \otimes_A M$ gửi $z_0$ thành $z$, nên $z = 0$.

*Phần 2 kéo theo phần 1.* Cho $M^+ = \operatorname{Hom}_{\mathbb{Z}}(M, \mathbb{Q}/\mathbb{Z})$ là môđun đặc trưng (A6, @def:injf-character-module). Theo A6, @prop:injf-lambek, $M$ phẳng khi $M^+$ là nội xạ. Theo tiêu chuẩn Baer (A6, @thm:injf-baer), chỉ cần mở rộng mỗi ánh xạ $A$-tuyến tính $f : I \to M^+$ lên $A$. Định nghĩa
$$ \chi : I \otimes_A M \to \mathbb{Q}/\mathbb{Z}, \qquad \chi(a \otimes m) = f(a)(m) . $$ {#eq:flt-chi}
Vế phải cộng tính theo $a$ và theo $m$, và $f(ra)(m) = (rf(a))(m) = f(a)(rm)$, nên $\chi$ tồn tại theo A6, @thm:tnsm-universal. Vì $\mu_I$ là đơn ánh nên $\mu_I^+ : M^+ \to (I \otimes_A M)^+$ là toàn ánh (A6, @prop:injf-character). Vậy có $\psi \in M^+$ với $\chi = \psi \mu_I$, tức là $f(a)(m) = \psi(am) = (a\psi)(m)$. Do đó $f(a) = a\psi$ với mọi $a \in I$, và $r \mapsto r\psi$ mở rộng $f$ lên $A$.
:::

::: lean thm:flt-ideal-criterion
:::

::: figure fig:flt-ideal-criterion {fig=a7-flt-ideal-criterion width=0.85}
Tiêu chuẩn cho một iđêan. Ánh xạ $\mu_I$ là $I \otimes_A M \to A \otimes_A M$ hợp với một đẳng cấu. Tính phẳng làm cho hạt nhân ở bên trái bằng không. Bên dưới là trường hợp $A = \mathbb{Z}$, $I = (2)$, $M = \mathbb{Z}/2$: hạt nhân là toàn bộ $I \otimes_A M \cong \mathbb{Z}/2$.
:::

Nếu $A$ là một miền iđêan chính và $I = (a)$ với $a \ne 0$, thì $I \otimes_A M \cong M$ qua $a \otimes m \mapsto m$, và $\mu_I$ là phép nhân với $a$. Vậy $M$ phẳng đúng khi nó không có xoắn, và A6, @thm:injf-flat-torsion-free lại xuất hiện ở đây. Một chiều đúng trên mọi miền nguyên. Một môđun phẳng trên một miền nguyên thì không có xoắn, nhờ các iđêan $(a)$. Chiều ngược lại có thể sai.

::: example ex:flt-maximal-ideal (Một môđun không xoắn mà không phẳng)
Cho $A = k[x, y]$ và $M = \mathfrak{m} = (x, y)$, một môđun con của $A$ và do đó không xoắn. Lấy $z = x \otimes y - y \otimes x$ trong $\mathfrak{m} \otimes_A \mathfrak{m}$. Khi đó $\mu_{\mathfrak{m}}(z) = xy - yx = 0$. Để thấy rằng $z \ne 0$, dùng ánh xạ song tuyến tính $\mathfrak{m} \times \mathfrak{m} \to k$ gửi $(f, g)$ thành $f_x g_y$, trong đó $f_x$ là hệ số của $x$ trong $f$ và $g_y$ là hệ số của $y$ trong $g$. Ánh xạ này là $A$-song tuyến tính khi $x$ và $y$ tác động lên $k$ như $0$, vì $xf$ và $yf$ không có phần tuyến tính. Ánh xạ cảm sinh gửi $z$ thành $1 \cdot 1 - 0 \cdot 0 = 1$. Vậy $\mu_{\mathfrak{m}}$ không phải là đơn ánh, và $\mathfrak{m}$ không phẳng.
:::

Trên một miền Dedekind, tức là một miền nguyên Noether đóng nguyên có chiều không quá $1$ (@def:dede-dedekind), hai khái niệm này trùng nhau. Vành không nhất thiết là một miền iđêan chính.

::: proposition prop:flt-dedekind (Trên một miền Dedekind, phẳng nghĩa là không xoắn)
Cho $A$ là một miền Dedekind. Một $A$-môđun $M$ là phẳng đúng khi nó không có phần tử xoắn nào ngoài $0$.
:::

::: lean prop:flt-dedekind
:::

Chứng minh là @exr:flt-dedekind. Các vành địa phương $A_{\mathfrak{m}}$ là trường hoặc vành định giá rời rạc (@prop:dede-local), nên chúng là các miền iđêan chính. Trên chúng các môđun không xoắn là phẳng, và có thể kiểm tra tính phẳng tại các iđêan tối đại (@prop:flt-local, mà chứng minh không dùng mệnh đề này). Nói riêng, mọi iđêan của $\mathbb{Z}[\sqrt{-5}]$ đều phẳng, kể cả iđêan $(2, 1 + \sqrt{-5})$, vốn không tự do.

::: check chk:flt-ideal-criterion
1. Cho $A = k[x]/(x^2)$ và $M = k = A/(x)$. Tìm $\mu_I$ với $I = (x)$. Môđun $M$ có phẳng không?
2. Vì sao $\mu_I$ là đơn ánh với $I = 0$ và với $I = A$?
3. Iđêan $(2, x)$ của $\mathbb{Z}[x]$ có phải là một môđun phẳng không?
:::
