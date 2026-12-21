---
title: "Bài tập"
source: content/T4-elliptic-curves/09-isogenies/exercises.md
source_hash: "76dd5c76"
translator: agent
reviewed_by: ""
---

::: exercise exr:isog-two-kernel {level=1}
Cho $\phi$ là đẳng giống bậc 2 của @fig:isog-opening. (a) Hãy chứng minh rằng $\ker \phi = \{O, (0, 0)\}$. (b) Hãy chứng minh rằng $\phi$ gửi $(1, 0)$ và $(-1, 0)$ tới $(0, 0)$. (c) Hãy chứng minh rằng thớ của $\phi$ đi qua một điểm $P$ là $\{P, P + (0, 0)\}$.
:::

::: exercise exr:isog-deg-three {level=1}
Hãy dùng các đa thức chia của Chương 3 để chứng minh rằng $\deg[3] = 9$. Hãy suy ra rằng $\#E[3] = 9$ khi $p \neq 3$, và khi đó $\psi_3$ có 4 nghiệm phân biệt.
:::

::: exercise exr:isog-negation {level=1}
Hãy chứng minh rằng $(x, y) \mapsto (x, -y)$ là đẳng giống $[-1]$. Hãy tìm bậc của nó và hằng số $c_{[-1]}$ của nó, và chứng minh rằng $[-1]$ là đối ngẫu của chính nó.
:::

::: exercise exr:isog-frobenius-degrees {level=1}
Cho $E$ là $y^2 = x^3 + x + 1$ trên $\mathbb{F}_5$, với $a = -3$. (a) Hãy tìm bậc của $\varphi - 1$, $\varphi + 1$ và $\varphi + 3$. (b) Hãy chứng minh rằng chúng tách được, và cho biết cỡ của các hạt nhân của chúng. (c) Hãy chứng minh rằng hạt nhân của $\varphi + 3$ chỉ giao với $E(\mathbb{F}_5)$ tại $O$.
:::

::: exercise exr:isog-lean-partner {level=1 lean=true}
Đẳng giống bậc 2 của @prop:isog-two-isogeny đưa $y^2 = x^3 + ax^2 + bx$ tới $y^2 = x^3 + a'x^2 + b'x$ với $a' = -2a$ và $b' = a^2 - 4b$. Hãy chứng minh trong Lean rằng $a'^2 - 4b' = 16b$. Hãy suy ra rằng đường cong ảnh không kỳ dị.
:::

::: exercise exr:isog-image-x3-x2-x {level=2}
Cho $E$ là $y^2 = x^3 + x^2 + x$. (a) Hãy tìm ảnh của đẳng giống bậc 2 có hạt nhân $\{O, (0, 0)\}$ bằng @prop:isog-two-isogeny và bằng công thức Vélu, và đối chiếu hai kết quả. (b) Hãy tính cả hai bất biến j, và chứng minh rằng hai đường cong không đẳng cấu trên $\overline{\mathbb{Q}}$.
:::

::: exercise exr:isog-i-squared {level=2}
Cho $E$ là $y^2 = x^3 - x$. (a) Hãy chứng minh rằng $[i](x, y) = (-x, iy)$ biến $E$ vào chính nó, và $[i]^2 = [-1]$. (b) Hãy tìm $\deg[i]$ và $c_{[i]}$. (c) Hãy chứng minh rằng $\widehat{[i]} = [-i] = [i]^3$.
:::

::: exercise exr:isog-three-isogenous {level=2}
Trên $y^2 = x^3 + 1$, Mục 9.3 đã dùng nghiệm $x_Q = 0$ của $\psi_3$. (a) Hãy chứng minh rằng ba nhóm con cấp 3 còn lại có $x_0^3 = -4$, và không nhóm nào trong số đó được định nghĩa trên $\mathbb{Q}$. (b) Hãy chứng minh rằng công thức Vélu cho $y^2 = x^3 - 30x_0^2x + 253$ với mỗi nhóm con đó. (c) Hãy chứng minh rằng cả ba ảnh đều có $j = -12288000$.
:::

::: exercise exr:isog-weil-two {level=2}
Cho $E$ là $y^2 = (x - e_1)(x - e_2)(x - e_3)$ và $T_i = (e_i, 0)$. (a) Hãy chứng minh rằng $f_{2,T_i} = x - e_i$. (b) Hãy chứng minh rằng $e_2(T_i, T_j) = -1$ với $i \neq j$. (c) Hãy kiểm tra $e_2(T_1 + T_2, T_1) = e_2(T_1, T_1)\,e_2(T_2, T_1)$.
:::

::: exercise exr:isog-velu-compute {level=2 compute=true}
Cho $E$ là $y^2 = x^3 + x + 1$ trên $\mathbb{F}_{101}$, với 105 điểm và $j = 34$. (a) Hãy tìm các nghiệm của $\psi_3$ trong $\mathbb{F}_{101}$. (b) Với mỗi nghiệm, hãy tính đường cong ảnh bằng `Velu`, bất biến j của nó và số điểm của nó. (c) Với mỗi đẳng giống trong hai đẳng giống, hãy tìm số điểm của $E(\mathbb{F}_{101})$ nằm trong hạt nhân và cỡ của ảnh của $E(\mathbb{F}_{101})$. (d) Hãy chạy `TwoGraph` trên $y^2 = x^3 + 2x + 3$ và mô tả thành phần: số đỉnh, chu trình và các lá của nó.
:::

::: exercise exr:isog-isogenous-count {level=2}
(a) Cho $\phi : E \to E'$ là một đẳng giống giữa các đường cong trên $\mathbb{F}_q$ có các hệ số nằm trong $\mathbb{F}_q$. Hãy chứng minh rằng $\varphi_{E'}\phi = \phi\varphi_E$, và suy ra $\#E(\mathbb{F}_q) = \#E'(\mathbb{F}_q)$. (b) Trên $\mathbb{F}_{101}$, hãy tìm ảnh của đẳng giống bậc 2 của $y^2 = x^3 + 2x + 3$ có hạt nhân $\{O, (100, 0)\}$, và kiểm tra rằng cả hai đường cong đều có 96 điểm.
:::

::: exercise exr:isog-homomorphism-tori {level=3}
Cho $E$ và $E'$ là các đường cong trên $\mathbb{C}$ với các dàn $\Lambda$ và $\Lambda'$, và cho $\phi$ đến từ một ánh xạ chỉnh hình giữa các xuyến. (a) Hãy dùng @thm:ctor-maps để chứng minh rằng $\phi$ là một đồng cấu. (b) Hãy chứng minh rằng $\ker \phi \cong c^{-1}\Lambda'/\Lambda$ với một $c \neq 0$ nào đó thỏa $c\Lambda \subseteq \Lambda'$, nên $\#\ker \phi$ là chỉ số của $c\Lambda$ trong $\Lambda'$. (c) $c$ bằng bao nhiêu với $[n]$, và $\#\ker[n]$ bằng bao nhiêu?
:::

::: exercise exr:isog-deg-quadratic {level=3}
Hãy chứng minh @prop:isog-deg-quadratic theo cách chứng minh @lem:ecff-quadratic, dùng @thm:isog-dual cho những điều mà Chương 6 đã tạm thừa nhận.
:::

::: exercise exr:isog-roots-of-unity {level=3}
Hãy chứng minh @prop:isog-roots-of-unity. (a) Hãy dùng các phần 3 và 4 của @thm:isog-weil-properties để chứng minh $\mu_n \subseteq K$. (b) Hãy suy ra rằng $E[n] \not\subseteq E(\mathbb{Q})$ với $n \geq 3$. (c) Hãy chứng minh rằng $\mu_n$ có $n$ phần tử khi $p \nmid n$, và suy ra $n \mid q - 1$ trên $\mathbb{F}_q$. (d) Có thể có $E[5] \subseteq E(\mathbb{F}_{19})$ với một đường cong $E$ nào đó trên $\mathbb{F}_{19}$ không?
:::

::: exercise exr:isog-no-zero-divisors {level=3}
(a) Hãy chứng minh rằng $\operatorname{End}(E)$ không có ước của không. (b) Hãy chứng minh rằng $n\phi = 0$ với $n \neq 0$ kéo theo $\phi = 0$ trong $\operatorname{Hom}(E, E')$. (c) Hãy chứng minh rằng các phần tử khả nghịch của $\operatorname{End}(E)$ là các tự đồng cấu bậc 1, và tìm bốn phần tử khả nghịch của $\operatorname{End}(E)$ với $y^2 = x^3 - x$.
:::

::: exercise exr:isog-dual-frobenius {level=3}
Cho $E$ là một đường cong trên $\mathbb{F}_p$ có vết $a$. (a) Hãy chứng minh rằng $\hat{\varphi} = a - \varphi$ và $c_{\hat{\varphi}} = a$. (b) Hãy dùng $[p] = \hat{\varphi}\varphi$ để chứng minh rằng $E[p] \cong \mathbb{Z}/p$ khi $p \nmid a$, và $E[p]$ tầm thường khi $p \mid a$. (c) Hãy so sánh với định nghĩa đường cong siêu kỳ dị ở Chương 6.
:::

::: exercise exr:isog-velu1971 {level=4 source=velu1971}
Vélu đã xây dựng các công thức của ông từ các phép tịnh tiến [@velu1971]. Cho $T = (e, 0)$ là một điểm cấp 2 trên $y^2 = f(x)$. (a) Hãy chứng minh rằng $x(P + T) = e + f'(e)/(x - e)$ với $P = (x, y) \neq O, T$. (b) Hãy suy ra @eq:isog-velu-map cho $G = \{O, T\}$ từ $X = x(P) + (x(P + T) - e)$. (c) Hãy chứng minh rằng $X(P + T) = X(P)$. (d) Với $f = x^3 + ax^2 + bx$ và $e = 0$, hãy chứng minh rằng đường cong Vélu trở thành đường cong của @prop:isog-two-isogeny sau phép thế $x \mapsto x - a$.
:::

::: exercise exr:isog-deuring1941 {level=4 source=deuring1941}
Deuring đã tìm ra các đại số quaternion của các đường cong siêu kỳ dị [@deuring1941]. Cho $E$ là $y^2 = x^3 - x$ trên $\mathbb{F}_p$ với $p \equiv 3 \pmod 4$, $\beta = [i]$ và $\gamma = \varphi$. Cho $\alpha = a + b\beta + c\gamma + d\beta\gamma$ với các số nguyên $a, b, c, d$. (a) Hãy tìm $\hat{\alpha}$. (b) Hãy chứng minh rằng $\deg \alpha = a^2 + b^2 + p(c^2 + d^2)$. (c) Hãy suy ra rằng $1, \beta, \gamma, \beta\gamma$ độc lập trên $\mathbb{Z}$. (d) Hãy tìm $t$ và $\deg$ trong phần 1 của @thm:isog-endomorphism-classification cho $\beta\gamma$ và cho $1 + \gamma$.
:::

## Cùng trao đổi

1. Chương 4 đã viết ra bằng tay một đẳng giống bậc 2 và bạn đồng hành của nó. Công thức Vélu và đẳng giống đối ngẫu giải thích điều gì về chúng?
2. Vì sao Frobenius phá vỡ đẳng thức đếm $\#\ker \phi = \deg \phi$, và vì sao nó vẫn hữu ích trên một trường hữu hạn?
3. Hãy dạy lại: hãy giải thích, với @fig:isog-i-action, vì sao $\operatorname{End}(E)$ lớn hơn $\mathbb{Z}$ với $y^2 = x^3 - x$.
4. Dự án: với `TwoGraph`, hãy vẽ các thành phần của đồ thị đẳng giống bậc 2 của một vài đường cong trên $\mathbb{F}_{101}$, và liên hệ hình dạng của chúng với vết.
