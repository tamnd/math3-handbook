---
title: Đĩa và nửa mặt phẳng
source: content/N5-complex-analysis/09-conformal/04-conf-disc.md
source_hash: "b99dcf57"
translator: agent
reviewed_by: ""
---

Cho $\mathbb{D} = \{ z : |z| < 1 \}$ là đĩa đơn vị và $\mathbb{H} = \{ z : \operatorname{Im} z > 0 \}$ là nửa mặt phẳng trên. Cả hai đều có biên là một đường tròn trong $\hat{\mathbb{C}}$, và một ánh xạ Möbius biến miền này lên miền kia. Mục này mô tả ánh xạ đó và các tự đẳng cấu của cả hai miền.

## Phép biến đổi Cayley

::: definition def:conf-cayley (Phép biến đổi Cayley)
**Phép biến đổi Cayley** là ánh xạ Möbius
$$ C(z) = \frac{z - i}{z + i} , \qquad C^{-1}(w) = i \, \frac{1 + w}{1 - w} . $$ {#eq:conf-cayley}
:::

::: lean def:conf-cayley
:::

::: proposition prop:conf-cayley (Nửa mặt phẳng lên đĩa) {lean="none: thư viện này chỉ có việc nửa mặt phẳng được ánh xạ vào trong đĩa, chưa có tính toàn ánh"}
Phép biến đổi Cayley ánh xạ $\mathbb{H}$ lên $\mathbb{D}$ và $\mathbb{R} \cup \{\infty\}$ lên đường tròn đơn vị, với $C(i) = 0$, $C(0) = -1$, $C(1) = -i$ và $C(\infty) = 1$.
:::

::: proof
Số $|C(z)| = \frac{|z - i|}{|z + i|}$ nhỏ hơn $1$ đúng khi $z$ gần $i$ hơn gần $-i$, tức là khi $\operatorname{Im} z > 0$. Nó bằng $1$ đúng khi $z$ là số thực. Vì $C$ là một song ánh của $\hat{\mathbb{C}}$, và $C^{-1}$ ánh xạ $\mathbb{D}$ vào $\mathbb{H}$ theo cùng phép tính, $C$ ánh xạ $\mathbb{H}$ lên $\mathbb{D}$.
:::

@fig:conf-cayley cho thấy ảnh của một lưới trong $\mathbb{H}$. Các đường nằm ngang $\operatorname{Im} z = t$ đi tới các đường tròn trong $\mathbb{D}$ tiếp xúc với đường tròn đơn vị tại $1 = C(\infty)$. Các đường thẳng đứng đi tới các cung cắt đường tròn đơn vị theo góc vuông, vì chúng là các phần của những đường thẳng cắt $\mathbb{R}$ theo góc vuông.

::: figure fig:conf-cayley {fig=n5-conf-cayley width=0.66 panels=2}
(a) Các đường thẳng $\operatorname{Re} z = k/2$, $-4 \le k \le 4$, và $\operatorname{Im} z = 0.25, 0.5, 1, 2$ trong $\mathbb{H}$. (b) Ảnh của chúng qua phép biến đổi Cayley. Đường thẳng $\operatorname{Im} z = t$ đi tới đường tròn tâm $\frac{t}{1 + t}$ và bán kính $\frac{1}{1 + t}$, đường tròn này tiếp xúc với đường tròn đơn vị tại $1$. Điểm $i$ đi tới $0$.
:::

## Tự đẳng cấu của đĩa

Với $a \in \mathbb{D}$ đặt
$$ \varphi_a(z) = \frac{z - a}{1 - \bar a z} . $$ {#eq:conf-phi}
Cực điểm $\frac{1}{\bar a}$ của nó nằm ngoài đĩa đóng, và $\varphi_a(a) = 0$. Một phép tính trực tiếp cho đẳng thức
$$ 1 - |\varphi_a(z)|^2 = \frac{(1 - |a|^2)(1 - |z|^2)}{|1 - \bar a z|^2} , $$ {#eq:conf-phi-identity}
vì $|1 - \bar a z|^2 - |z - a|^2 = 1 + |a|^2 |z|^2 - |z|^2 - |a|^2 = (1 - |a|^2)(1 - |z|^2)$.

::: proposition prop:conf-phi (Các ánh xạ $\varphi_a$) {lean="none: thư viện này chỉ có việc đĩa được ánh xạ vào chính nó, chưa có việc ánh xạ là bảo giác và toàn ánh"}
Cho $a \in \mathbb{D}$. Ánh xạ $\varphi_a$ là một ánh xạ bảo giác từ $\mathbb{D}$ lên $\mathbb{D}$ với $\varphi_a(a) = 0$, và $\varphi_a^{-1} = \varphi_{-a}$. Nó ánh xạ đường tròn đơn vị lên chính nó, và
$$ \varphi_a'(0) = 1 - |a|^2 , \qquad \varphi_a'(a) = \frac{1}{1 - |a|^2} . $$ {#eq:conf-phi-derivative}
:::

::: proof
Theo @eq:conf-phi-identity, $|\varphi_a(z)| < 1$ khi $|z| < 1$ và $|\varphi_a(z)| = 1$ khi $|z| = 1$. Một phép tính cho thấy $\varphi_{-a}(\varphi_a(z)) = z$, nên $\varphi_{-a}$ là ánh xạ ngược của $\varphi_a$, và nó ánh xạ $\mathbb{D}$ vào $\mathbb{D}$ vì cùng lý do. Vậy $\varphi_a$ là một song ánh của $\mathbb{D}$. Theo @eq:conf-mobius-derivative, $\varphi_a'(z) = \frac{1 - |a|^2}{(1 - \bar a z)^2}$, điều này cho @eq:conf-phi-derivative và không bao giờ bằng $0$.
:::

::: definition def:conf-disc-automorphism (Tự đẳng cấu của đĩa)
Một **tự đẳng cấu của đĩa** là một ánh xạ bảo giác từ $\mathbb{D}$ lên $\mathbb{D}$. Các phép quay $z \mapsto e^{i\theta} z$, các ánh xạ $\varphi_a$ và hợp của chúng là các tự đẳng cấu của đĩa.
:::

::: lean def:conf-disc-automorphism
:::

Mục tiếp theo chứng minh rằng mọi tự đẳng cấu của đĩa đều là $e^{i\theta} \varphi_a$ với $\theta$ và $a$ nào đó (@thm:conf-disc-automorphisms). Vậy các tự đẳng cấu di chuyển mọi điểm tới mọi điểm khác: $\varphi_{-b} \circ \varphi_a$ gửi $a$ tới $b$. @fig:conf-disc-automorphism cho thấy $\varphi_a$ di chuyển đĩa như thế nào. Các điểm gần $a$ di chuyển về $0$ và giãn ra, còn các điểm ở phía bên kia di chuyển tới gần đường tròn.

::: figure fig:conf-disc-automorphism {fig=n5-conf-disc-automorphism width=0.66 panels=2}
(a) Các đường tròn $|z| = 0.2, 0.4, 0.6, 0.8$ và mười hai bán kính của $\mathbb{D}$. (b) Ảnh của chúng qua $\varphi_a$ với $a = 0.5$. Các đường tròn đi tới các đường tròn và các bán kính đi tới các cung của những đường tròn qua $\varphi_a(0) = -0.5$ và $\varphi_a(\infty) = -\frac{1}{\bar a} = -2$.
:::

## Tự đẳng cấu của nửa mặt phẳng

Với một ánh xạ Möbius $T$ có ma trận thực, một phép tính ngắn cho
$$ \operatorname{Im} T(z) = \frac{(ad - bc) \operatorname{Im} z}{|cz + d|^2} . $$ {#eq:conf-im}

::: proposition prop:conf-half-plane-automorphisms (Tự đẳng cấu của nửa mặt phẳng) {lean="none: thư viện này chỉ có việc các ánh xạ này là tự đẳng cấu, chưa có việc không còn tự đẳng cấu nào khác"}
Cho $a, b, c, d$ thực với $ad - bc = 1$. Khi đó $T(z) = \frac{az + b}{cz + d}$ là một tự đẳng cấu của $\mathbb{H}$. Mọi tự đẳng cấu của $\mathbb{H}$ đều có dạng này, và các ma trận $M$ và $-M$ cho cùng một ánh xạ.
:::

::: proof
Theo @eq:conf-im, $T$ ánh xạ $\mathbb{H}$ vào $\mathbb{H}$, và ánh xạ ngược của nó cũng vậy, vì nó có ma trận thực $\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$ với định thức $1$. Ngược lại, cho $F$ là một tự đẳng cấu của $\mathbb{H}$. Khi đó $C \circ F \circ C^{-1}$ là một tự đẳng cấu của $\mathbb{D}$, nên nó là một ánh xạ Möbius theo @thm:conf-disc-automorphisms, và $F$ là một ánh xạ Möbius. Nó ánh xạ $\mathbb{H}$ lên $\mathbb{H}$, nên do tính liên tục nó ánh xạ biên $\mathbb{R} \cup \{\infty\}$ lên chính nó. Khi đó $F$ gửi $0, 1, \infty$ tới ba điểm của $\mathbb{R} \cup \{\infty\}$, và ma trận của @alg:conf-three-points là thực. Theo @eq:conf-im định thức $\delta$ của nó dương, vì $F(i) \in \mathbb{H}$, và ma trận chia cho $\sqrt\delta$ có định thức $1$. Khẳng định cuối cùng là phần 3 của @thm:conf-mobius-group.
:::

Vậy các tự đẳng cấu của $\mathbb{H}$ tương ứng với các ma trận thực $2 \times 2$ có định thức $1$, với $M$ và $-M$ được đồng nhất. Ánh xạ $S(z) = -\frac{1}{z}$, với ma trận $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, và phép tịnh tiến $z \mapsto z + 1$ có ma trận nguyên. Các ánh xạ có ma trận nguyên với định thức $1$ là các phép biến đổi modula của lý thuyết số.

::: check chk:conf-disc
1. Tìm một tự đẳng cấu của $\mathbb{D}$ gửi $\frac12$ tới $-\frac{i}{2}$.
2. Tìm một tự đẳng cấu của $\mathbb{H}$ gửi $i$ tới $2 + 3i$.
3. Chứng tỏ rằng $z \mapsto \frac{2z + 1}{z + 1}$ ánh xạ $\mathbb{H}$ lên $\mathbb{H}$.
:::
