---
title: "Các đặc trưng bất khả quy là một cơ sở"
source: content/A8-representations-of-finite-groups/03-characters-orthogonality/05-chor-basis.md
source_hash: "0d3ad8d6"
translator: agent
reviewed_by: ""
---

Các đặc trưng bất khả quy là trực chuẩn trong $\mathcal{C}(G)$, nên chúng độc lập tuyến tính, và có nhiều nhất $r$ đặc trưng như vậy, trong đó $r$ là số lớp. Với $S_3$ và $S_4$, ta đã tìm được đúng $3$ và $5$ đặc trưng. Mục này chỉ ra rằng điều đó luôn xảy ra.

::: theorem thm:chor-basis (Các đặc trưng bất khả quy là một cơ sở) {lean="none: chứng minh cần việc các đặc trưng bất khả quy lập thành một cơ sở của không gian các hàm lớp, điều mà Mathlib chưa có, và được để lại cho một lượt sau"}
Các đặc trưng bất khả quy của $G$ tạo thành một cơ sở trực chuẩn của $\mathcal{C}(G)$.
:::

::: proof
Theo @thm:chor-orthogonality, các đặc trưng bất khả quy phân biệt thì trực giao với nhau và có chuẩn $1$. Vậy chúng độc lập tuyến tính: nếu $\sum_\chi c_\chi\chi = 0$, thì lấy tích trong với $\psi$ cho $c_\psi = 0$. Còn lại là đếm chúng. Theo @thm:rgal-modules, các biểu diễn bất khả quy của $G$ là các $\mathbb{C}[G]$-môđun đơn, và tương đương là đẳng cấu môđun. Theo @cor:chor-determines và nhận xét sau @def:chor-character, hai biểu diễn bất khả quy tương đương đúng khi chúng có cùng đặc trưng. Vậy $|\operatorname{Irr}(G)|$ là số $\mathbb{C}[G]$-môđun đơn sai khác đẳng cấu. Theo A6, @thm:artw-sum-of-squares, $\mathbb{C}[G] \cong M_{n_1}(\mathbb{C}) \times \dots \times M_{n_r}(\mathbb{C})$, trong đó $r$ là số lớp. Theo A6, @thm:artw-artin-wedderburn, số $r$ này cũng là số môđun đơn. Vậy $|\operatorname{Irr}(G)| = r = \dim \mathcal{C}(G)$, và $r$ vectơ độc lập trong một không gian có số chiều $r$ tạo thành một cơ sở.
:::

Bước đếm là bước duy nhất cần đến A6. @exr:chor-basis-fourier chứng minh định lý bằng các đặc trưng và bổ đề Schur, không dùng đến cấu trúc của $\mathbb{C}[G]$. @fig:chor-class-functions minh họa định lý cho $S_3$. Nhân giá trị trên mỗi lớp $C$ với $\sqrt{|C|/|G|}$. Khi đó tích trong của @def:chor-inner-product trở thành tích chuẩn của $\mathbb{C}^3$, và ba đặc trưng bất khả quy trở thành ba vectơ trực chuẩn.

::: figure fig:chor-class-functions {fig=a8-chor-class-functions width=0.8}
Các hàm lớp của $S_3$ như các vectơ trong $\mathbb{R}^3$, với giá trị trên mỗi lớp $C$ được nhân với $\sqrt{|C|/6}$. Ba đặc trưng bất khả quy trở thành $(0.408, 0.707, 0.577)$, $(0.408, -0.707, 0.577)$ và $(0.816, 0, -0.577)$. Chúng là ba vectơ trực chuẩn, nên chúng là một cơ sở.
:::

::: corollary cor:chor-sum-squares (Đếm các đặc trưng bất khả quy) {lean="none: chứng minh cần việc các đặc trưng bất khả quy lập thành một cơ sở của không gian các hàm lớp, điều mà Mathlib chưa có, và được để lại cho một lượt sau"}
Số đặc trưng bất khả quy của $G$ bằng số lớp liên hợp của $G$, và $|G| = \sum_{\chi \in \operatorname{Irr}(G)}\chi(1)^2$.
:::

::: proof
Khẳng định thứ nhất là phép đếm trong chứng minh của @thm:chor-basis, và khẳng định thứ hai là @cor:chor-regular.
:::

Đây là dạng của A6, @thm:artw-sum-of-squares, mà A6 đã hứa: các $n_i$ ở đó là các bậc $\chi(1)$. @fig:chor-sum-squares minh họa nó cho $S_4$. Ở đây riêng hệ quả này đã xác định được các bậc. Có $5$ lớp, nên $24$ phải là tổng của năm bình phương, trong đó một bình phương là số $1$ của đặc trưng tầm thường. Một phép tìm kiếm ngắn cho thấy $1 + 1 + 4 + 9 + 9$ là tổng duy nhất như vậy.

::: figure fig:chor-sum-squares {fig=a8-chor-sum-squares width=0.9}
Các bậc của các đặc trưng bất khả quy của $S_4$ dưới dạng các hình vuông có cạnh $1, 1, 2, 3$ và $3$. Diện tích của chúng $1 + 1 + 4 + 9 + 9$ lấp đầy một hình chữ nhật cỡ $4 \times 6$ gồm $24$ ô đơn vị, mỗi ô ứng với một phần tử của $S_4$.
:::

## Nghịch đảo Fourier

Cho $f: G \to \mathbb{C}$ là một hàm bất kỳ, không nhất thiết là hàm lớp. Với một biểu diễn $\rho$, đặt $\hat{f}(\rho) = \sum_{g}f(g)\rho(g)$, một ma trận có cùng cỡ với $\rho$. Với mỗi lớp biểu diễn bất khả quy, chọn một biểu diễn $\rho$ trong lớp đó, có bậc $d_\rho$. Với $G = C_n$, mọi $\rho$ đều có bậc $1$, và $\hat f$ là [[discrete-fourier-transform|biến đổi Fourier rời rạc]].

::: theorem thm:chor-fourier-inversion (Nghịch đảo Fourier và Plancherel) {lean="none: chứng minh cần việc các đặc trưng bất khả quy lập thành một cơ sở của không gian các hàm lớp, điều mà Mathlib chưa có, và được để lại cho một lượt sau"}
Cho $f, h: G \to \mathbb{C}$, và đặt $h^{*}(g) = \overline{h(g^{-1})}$. Khi đó
$$ f(g) = \frac{1}{|G|}\sum_{\rho}d_\rho\operatorname{tr}\bigl(\rho(g^{-1})\hat{f}(\rho)\bigr), $$
$$ \sum_{g \in G}f(g)\overline{h(g)} = \frac{1}{|G|}\sum_{\rho}d_\rho\operatorname{tr}\bigl(\hat{f}(\rho)\widehat{h^{*}}(\rho)\bigr), $$
với một $\rho$ lấy từ mỗi lớp biểu diễn bất khả quy.
:::

::: proof
Cả hai vế của công thức thứ nhất đều tuyến tính theo $f$, nên chỉ cần xét $f = \delta_x$, hàm có giá trị $1$ tại $x$ và $0$ ở mọi chỗ khác. Khi đó $\hat{f}(\rho) = \rho(x)$, và vế phải là $\frac{1}{|G|}\sum_\rho d_\rho\chi_\rho(g^{-1}x)$. Theo @cor:chor-regular, biểu thức này là $\frac{1}{|G|}\chi_{\mathrm{reg}}(g^{-1}x)$, bằng $1$ khi $g = x$ và bằng $0$ trong trường hợp còn lại, tức là bằng $\delta_x(g)$.

Với công thức thứ hai, đặt $(f * k)(x) = \sum_y f(y)k(y^{-1}x)$. Đặt $x = yz$; khi đó $\widehat{f * k}(\rho) = \sum_{y, z}f(y)k(z)\rho(y)\rho(z) = \hat{f}(\rho)\hat{k}(\rho)$. Áp dụng công thức thứ nhất cho $f * h^{*}$ tại $g = 1$. Vế trái là $(f * h^{*})(1) = \sum_y f(y)h^{*}(y^{-1}) = \sum_y f(y)\overline{h(y)}$.
:::

Khi $\rho$ là unita (@exr:chor-basic-proof), $\widehat{h^{*}}(\rho)$ là chuyển vị liên hợp của $\hat{h}(\rho)$. Các hàm lớp là các $f$ có $\hat{f}(\rho)$ là vô hướng với mỗi $\rho$, và với chúng, các công thức trên chính là khai triển theo cơ sở $\operatorname{Irr}(G)$ (@exr:chor-fourier-proof).

Để lấy ví dụ, cho $f$ trên $S_3$ bằng $1$ tại $1$ và tại phép quay $r$, và bằng $0$ ở mọi chỗ khác, và dùng các ma trận nguyên của @sec:rgal-opening cho mặt phẳng. Khi đó $\hat{f}(1) = 2$, $\hat{f}(\operatorname{sgn}) = 2$, và
$$ \hat{f}(\chi) = I + r = \begin{pmatrix} 1 & -1 \\ 1 & 0 \end{pmatrix}. $$
Tại $g = r$, $\operatorname{tr}(r^{-1}(I + r)) = \operatorname{tr}(r^2 + I) = -1 + 2 = 1$, và công thức cho $\frac{1}{6}(2 + 2 + 2 \cdot 1) = 1 = f(r)$. Tại $g = r^2$, nó cho $\frac{1}{6}(2 + 2 + 2\operatorname{tr}(r + r^2)) = \frac{1}{6}(4 - 4) = 0$. @fig:chor-fourier vẽ hàm này và các hệ số của nó. Với Plancherel khi $h = f$, ta có $\widehat{f^{*}}(\chi) = I + r^2$ và $\operatorname{tr}((I + r)(I + r^2)) = \operatorname{tr}(2I + r + r^2) = 2$, nên vế phải là $\frac{1}{6}(4 + 4 + 2 \cdot 2) = 2$, số phần tử tại đó $f = 1$.

::: figure fig:chor-fourier {fig=a8-chor-fourier width=0.95}
Bên trái: hàm $f$ trên $S_3$ có giá trị $1$ tại $1$ và $r$, được vẽ dưới dạng sáu phần tử trong đó hai phần tử được tô đậm. Bên phải: các hệ số Fourier của nó, gồm các số $\hat{f}(1) = 2$ và $\hat{f}(\operatorname{sgn}) = 2$ và ma trận $\hat{f}(\chi) = I + r$ cỡ $2 \times 2$. Các trọng số $d_\rho = 1, 1, 2$ của công thức nghịch đảo nằm ở bên dưới.
:::

::: check chk:chor-basis
1. $D_4$ có bao nhiêu đặc trưng bất khả quy, và với những bậc nào?
2. Một hàm lớp $\varphi$ có $\langle \varphi, \chi \rangle = 0$ với mọi $\chi \in \operatorname{Irr}(G)$. Hàm $\varphi$ là gì?
3. Với $f = \delta_1$, $\hat{f}(\rho)$ bằng bao nhiêu, và công thức nghịch đảo nói gì tại $g = 1$?
:::
