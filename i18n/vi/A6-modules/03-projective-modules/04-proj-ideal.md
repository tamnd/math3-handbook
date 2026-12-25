---
title: Một iđêan xạ ảnh nhưng không tự do
source: content/A6-modules/03-projective-modules/04-proj-ideal.md
source_hash: "34f5d522"
translator: agent
reviewed_by: ""
---

## Iđêan

Cho $R = \mathbb{Z}[\sqrt{-5}]$ và $I = (2, 1 + \sqrt{-5})$. Một phần tử $2u + (1 + \sqrt{-5})v$ của $I$ có dạng $a + b\sqrt{-5}$ với $a \equiv b \pmod 2$, và mọi phần tử như vậy đều thuộc $I$, vì $a + b\sqrt{-5} = b(1 + \sqrt{-5}) + (a - b)$ với $a - b$ chẵn. Vậy
$$ I = \{ a + b\sqrt{-5} : a \equiv b \pmod 2 \} . $$ {#eq:proj-ideal}
@sec:ufd-failure đã chứng minh rằng $I$ không phải iđêan chính. Một phần tử sinh sẽ có chuẩn (@def:idom-norm) là ước của cả $N(2) = 4$ lẫn $N(1 + \sqrt{-5}) = 6$, nên chuẩn của nó sẽ là $1$ hoặc $2$. Không có phần tử nào có chuẩn $a^2 + 5b^2 = 2$, và một phần tử có chuẩn $1$ là một phần tử khả nghịch, trong khi $1 \notin I$. @fig:proj-ideal vẽ $I$ bên trong $R$.

::: figure fig:proj-ideal {fig=a6-proj-ideal width=0.9}
Vành $\mathbb{Z}[\sqrt{-5}]$ và iđêan $I = (2, 1 + \sqrt{-5})$ như các dàn trong mặt phẳng phức. $I$ là tập mọi $a + b\sqrt{-5}$ với $a \equiv b \pmod 2$, và ô cơ sở của nó có diện tích gấp đôi ô cơ sở của vành. Không có phần tử nào có chuẩn $2$, nên $I$ không phải iđêan chính. Nó là một môđun xạ ảnh không tự do.
:::

## Một phép chẻ bằng tay

Để chứng tỏ $I$ là xạ ảnh, ta viết nó thành một hạng tử trực tiếp của $R^2$. Đặt
$$ \psi: R^2 \to I, \quad \psi(r, s) = 2r + (1 + \sqrt{-5})s, \qquad \varphi: I \to R^2, \quad \varphi(x) = \Bigl(-x, \tfrac{1 - \sqrt{-5}}{2}\,x\Bigr) . $$ {#eq:proj-psi-phi}
Ánh xạ $\psi$ là toàn ánh theo định nghĩa của $I$. Ánh xạ $\varphi$ được tính trong trường $\mathbb{Q}(\sqrt{-5})$, và các giá trị của nó nằm trong $R^2$: với $x = 2u + (1 + \sqrt{-5})v$,
$$ \tfrac{1 - \sqrt{-5}}{2}\,x = (1 - \sqrt{-5})u + 3v , $$
vì $(1 - \sqrt{-5})(1 + \sqrt{-5}) = 6$. Cả hai ánh xạ đều $R$-tuyến tính.

::: theorem thm:proj-ideal-not-free (Một iđêan xạ ảnh không tự do) {lean="none: chứng minh cần các phép tính trong vành ℤ[√-5], một phép tính dài mà Lean chưa có"}
Cho $R = \mathbb{Z}[\sqrt{-5}]$ và $I = (2, 1 + \sqrt{-5})$.

1. $\psi\varphi = \mathrm{id}_I$, nên $R^2 \cong I \oplus \ker \psi$ và $I$ là xạ ảnh.
2. $I$ không tự do.
3. $\ker \psi \cong I$, nên $I \oplus I \cong R^2$.
:::

::: proof
1. Với $x \in I$, $\psi\varphi(x) = -2x + (1 + \sqrt{-5})\tfrac{1 - \sqrt{-5}}{2}x = -2x + 3x = x$. Vậy $\varphi$ chẻ dãy $0 \to \ker \psi \to R^2 \xrightarrow{\psi} I \to 0$, và $R^2 \cong I \oplus \ker \psi$. Khi đó $I$ là xạ ảnh theo @thm:proj-equivalent.

2. Hai phần tử bất kỳ $x, y$ của $I$ thỏa $y \cdot x - x \cdot y = 0$, một quan hệ với các hệ số $y$ và $-x$ trong $R$. Vậy hai phần tử khác nhau của $I$ không thể cùng nằm trong một cơ sở, và một cơ sở của $I$ có nhiều nhất một phần tử. Vì $I \neq 0$, một cơ sở sẽ gồm đúng một phần tử $\alpha$, và khi đó $I = R\alpha$ sẽ là iđêan chính, điều này sai.

3. Cho $(r, s) \in \ker \psi$, tức là $2r = -(1 + \sqrt{-5})s$. Ánh xạ $(r, s) \mapsto s$ là đơn ánh trên $\ker \psi$, vì trong miền nguyên $R$, $r$ được xác định bởi $s$. Ảnh của nó là tập các $s$ với $(1 + \sqrt{-5})s \in 2R$. Với $s = a + b\sqrt{-5}$, tích $(1 + \sqrt{-5})s = (a - 5b) + (a + b)\sqrt{-5}$ thuộc $2R$ khi và chỉ khi $a + b$ và $a - 5b = (a + b) - 6b$ đều chẵn, tức là khi $s \in I$ theo @eq:proj-ideal. Vậy $\ker \psi \cong I$, và $R^2 \cong I \oplus I$ theo 1.
:::

Chứng minh của 2 dùng được cho mọi iđêan khác không của một miền nguyên giao hoán: một iđêan như vậy là tự do khi và chỉ khi nó là iđêan chính. Vậy các iđêan không chính của một miền nguyên không bao giờ tự do, và định lý cho thấy một số iđêan như vậy vẫn là xạ ảnh.

## Lũy đẳng của iđêan

Ánh xạ hợp $\varphi\psi: R^2 \to R^2$ là một lũy đẳng có ảnh $\varphi(I) \cong I$, theo dạng 4 của @thm:proj-equivalent. Ma trận của nó có các cột $\varphi\psi(e_1) = \varphi(2)$ và $\varphi\psi(e_2) = \varphi(1 + \sqrt{-5})$:
$$ e = \begin{pmatrix} -2 & -1 - \sqrt{-5} \\ 1 - \sqrt{-5} & 3 \end{pmatrix} . $$ {#eq:proj-ideal-idempotent}
Vết của nó bằng $1$. Một phép nhân trực tiếp kiểm tra được $e^2 = e$, và @alg:proj-idempotent trong @sec:proj-idempotents làm điều đó bằng máy. Ma trận $1 - e$ là lũy đẳng có ảnh $\ker \psi$, môđun mà phần 3 đã đồng nhất với $I$.

## Định lý Steinitz

Vành $\mathbb{Z}[\sqrt{-5}]$ là vành số nguyên của trường $\mathbb{Q}(\sqrt{-5})$. Steinitz đã mô tả mọi môđun xạ ảnh hữu hạn sinh trên các vành như vậy [@steinitz1911]. Ta phát biểu định lý của ông mà không chứng minh; A7 chứng minh nó cho các miền Dedekind, và T2 dùng nó.

::: theorem thm:proj-steinitz (Steinitz) {lean="none: phép phân loại Steinitz cho các môđun trên một miền Dedekind không có trong Mathlib"}
Cho $R$ là vành số nguyên của một trường số.

1. Với các iđêan khác không $J$ và $J'$, ta có $J \oplus J' \cong R \oplus JJ'$.
2. Mọi $R$-môđun xạ ảnh hữu hạn sinh $P \neq 0$ đều đẳng cấu với $R^{n - 1} \oplus J$ với một $n \geq 1$ và một iđêan khác không $J$ nào đó.
3. $R^{n - 1} \oplus J \cong R^{m - 1} \oplus J'$ khi và chỉ khi $n = m$ và $J' = \lambda J$ với một $\lambda$ khác không nào đó trong trường các thương.
:::

Với $R = \mathbb{Z}[\sqrt{-5}]$, phần 1 cho $I \oplus I \cong R \oplus I^2$, và $I^2 = (2)$ (@ex:ufd-ideal-factorization) đẳng cấu với $R$. Đây lại chính là phần 3 của @thm:proj-ideal-not-free. Phần 3 của định lý nói rằng $R \oplus I$ không đẳng cấu với $R^2$, vì $I$ không có dạng $\lambda R$. Vậy không thể làm $I$ trở thành tự do bằng cách cộng thêm một bản sao của $R$. @sec:proj-stably-free xét các môđun làm được như vậy.

::: check chk:proj-ideal
1. Xác định xem số nào trong các số $4$, $3 + \sqrt{-5}$, $1 + 2\sqrt{-5}$ và $6$ thuộc $I$.
2. Tính $\varphi(2)$ và $\varphi(1 + \sqrt{-5})$, và kiểm tra các cột của @eq:proj-ideal-idempotent.
3. Tìm một phần tử $(r, s) \neq 0$ của $\ker \psi$.
:::
