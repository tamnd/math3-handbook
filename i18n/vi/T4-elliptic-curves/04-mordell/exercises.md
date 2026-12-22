---
title: Bài tập
source: content/T4-elliptic-curves/04-mordell/exercises.md
source_hash: "458c7c2a"
translator: agent
reviewed_by: ""
---

::: exercise exr:mord-two-heights {level=1}
Tính $H$ và $h$ cho $-\tfrac32$ và cho $\tfrac{129}{100}$.
:::

::: exercise exr:mord-count-three {level=1}
Liệt kê các số hữu tỉ $x$ với $H(x) \leq 3$. Có bao nhiêu số như vậy, và số đó so với cận trong chứng minh của @prop:mord-finite-height thế nào?
:::

::: exercise exr:mord-rank-x3-plus-1 {level=1}
Euler đã chứng minh rằng sáu điểm của @prop:glaw-e1-z6 là toàn bộ $E(\mathbb{Q})$ với $y^2 = x^3 + 1$. Tìm hạng và nhóm con xoắn, và kiểm tra rằng $[E(\mathbb{Q}) : 2E(\mathbb{Q})] = 2^r\,|E(\mathbb{Q})[2]|$.
:::

::: exercise exr:mord-model-heights {level=1}
Phép đổi biến $X = 4x$, $Y = 8y + 4$ đưa $y^2 + y = x^3 - x$ về $Y^2 = X^3 - 16X + 16$. Tính $H(x)$ và $H(X)$ cho $5P = (\tfrac14, -\tfrac58)$ và $7P = (-\tfrac59, \tfrac{8}{27})$. Sau đó chứng minh $H(x)/4 \leq H(4x) \leq 4H(x)$ với mọi số hữu tỉ $x$.
:::

::: exercise exr:mord-torsion-height-zero {level=1}
Trên $y^2 = x^3 + 1$, cho $P = (2, 3)$. Tính $h(2^nP)/4^n$ với $n = 0, 1, 2, 3$, và giải thích giới hạn bằng @prop:mord-canonical-quadratic.
:::

::: exercise exr:mord-lean-doubling {level=1 lean=true}
Trên $y^2 = x^3 - 2$, tiếp tuyến tại $P = (3, 5)$ có hệ số góc $3x^2/(2y)$. Trong Lean, hãy chứng minh bằng `norm_num` trên $\mathbb{Q}$ rằng hệ số góc này bằng $\tfrac{27}{10}$, rằng $(\tfrac{27}{10})^2 - 2 \cdot 3 = \tfrac{129}{100}$, và rằng $(\tfrac{129}{100}, -\tfrac{383}{1000})$ nằm trên đường cong.
:::

::: exercise exr:mord-alpha-x3-minus-x {level=2}
Tìm ảnh của $\alpha$ trên $y^2 = x^3 - x$. Những ứng viên nào của @prop:mord-alpha-image xuất hiện?
:::

::: exercise exr:mord-double-three-five {level=2}
Trên $y^2 = x^3 - 2$, cho $P = (3, 5)$. Tính $h(2P) - 4h(P)$ và $h(4P) - 4h(2P)$ bằng $\Phi$ và $\Psi$ của @ex:mord-double-three-five, và so sánh chúng với $\kappa'' = \log 17$.
:::

::: exercise exr:mord-x3-plus-1-mod-2 {level=2}
Tính $E(\mathbb{Q})/2E(\mathbb{Q})$ cho $y^2 = x^3 + 1$ bằng đẳng giống bậc 2, không dùng định lý của Euler. (a) Chuyển điểm $(-1, 0)$ về $(0, 0)$, và tìm $a$, $b$ và $\bar{E}$. (b) Chứng tỏ $\alpha(\Gamma) = \{1, 3\}$. (c) Chứng tỏ $\bar{\alpha}(\bar{\Gamma}) = \{1, -3\}$; với lớp $-1$, rút gọn @eq:mord-quartic theo môđulô 3. (d) Tìm $[\Gamma : 2\Gamma]$ và $r$.
:::

::: exercise exr:mord-x3-minus-x-rank {level=2}
Chứng tỏ rằng $y^2 = x^3 - x$ có hạng 0 bằng @prop:mord-index-formula, và tìm $[\Gamma : 2\Gamma]$.
:::

::: exercise exr:mord-x3-plus-x-rank {level=2}
Chứng tỏ rằng $y^2 = x^3 + x$ có hạng 0. Ở đây $\alpha$ nhỏ và $\bar{\alpha}$ lớn hết mức có thể.
:::

::: exercise exr:mord-canonical-37a {level=2 compute=true}
Chạy @alg:mord-canonical cho $P = (0, 0)$ trên $y^2 + y = x^3 - x$ với $n \leq 12$. Cho $\hat{h}(P)$ đến bốn chữ số, và cho biết từ $n$ nào trở đi bốn chữ số đầu không còn thay đổi.
:::

::: exercise exr:mord-descent-m {level=3}
Cho $m \geq 2$, và thay (c) và (d) của @thm:mord-descent bằng: $h(mP) \geq m^2h(P) - \kappa$ với mọi $P$, và $\Gamma/m\Gamma$ hữu hạn. Chứng minh rằng $\Gamma$ vẫn hữu hạn sinh.
:::

::: exercise exr:mord-second-lemma {level=3}
Cho $D$ là biệt thức của $f$ trong @eq:mord-integral, và đặt
$$ f_1 = -12X^2Z - 8aXZ^2 + (4a^2 - 16b)Z^3 , \qquad g_1 = 3X^3 - aX^2Z - 5bXZ^2 + (2ab - 27c)Z^3 . $$
(a) Kiểm tra rằng $f_1\Phi + g_1\Psi = 4DZ^7$. (b) Chứng tỏ rằng $\gcd(\Phi(m, e^2), \Psi(m, e^2))$ chia hết $4D$. (c) Chứng minh phần (b) của @thm:mord-height-lemmas bằng đồng nhất thức này và một $C$ tường minh, không dùng kết thức: xét riêng $|m| \geq Ae^2$ và $|m| < Ae^2$, với một $A$ thích hợp.
:::

::: exercise exr:mord-alpha-hom {level=3}
Chứng minh khẳng định sau @prop:mord-alpha-hom: $\bar{\alpha}$ là một đồng cấu với hạt nhân $\phi(\Gamma)$. Với hạt nhân, chứng tỏ rằng $\bar{x} = w^2$ với $w \neq 0$ có nghịch ảnh $x = (w^2 - a + \bar{y}/w)/2$, $y = wx$.
:::

::: exercise exr:mord-index-formula {level=3}
(a) Chứng tỏ rằng $E$ và $\bar{E}$ có cùng hạng. (b) Đường cong đi cặp của $\bar{E}$ là $y^2 = x^3 + 4ax^2 + 16bx$. Chứng tỏ rằng @prop:mord-index-formula cho cùng một $2^r$ với $\bar{E}$ như với $E$. (c) Chứng tỏ rằng $\varepsilon\,[\Gamma : 2\Gamma] = \bar{\varepsilon}\,[\bar{\Gamma} : 2\bar{\Gamma}]$, trong đó $\bar{\varepsilon}$ bằng 1 hoặc 2 tùy theo $b$ là số chính phương hay không.
:::

::: exercise exr:mord-mordell1922 {level=4 source=mordell1922}
Phép xuống thang của Mordell chia đôi các điểm, như bước 3 trong chứng minh của @thm:mord-descent. Cho $E$ là @eq:mord-integral và $P = (x_1, y_1)$ là một điểm với $2P \neq O$. (a) Chứng tỏ rằng tọa độ $x$ của các điểm $Q \in E(\mathbb{C})$ với $2Q = P$ là nghiệm của $\Phi(X, 1) - x_1\Psi(X, 1)$. (b) Chứng tỏ rằng có bốn điểm $Q$ như vậy, với bốn tọa độ $x$ khác nhau. (c) Trên $y^2 = x^3 - 2$, lấy $P = (\tfrac{129}{100}, -\tfrac{383}{1000})$. Tìm đa thức bậc bốn, các nghiệm hữu tỉ của nó, và mọi điểm hữu tỉ $Q$ với $2Q = P$.
:::

::: exercise exr:mord-weil1929 {level=4 source=weil1929}
Weil đã chứng minh định lý trên mọi trường số. Lấy $K = \mathbb{Q}(i)$, $E : y^2 = x^3 - 2x$ và $P = (-1, 1)$. (a) Chứng tỏ rằng $[i](x, y) = (-x, iy)$ là một phép đổi biến chấp nhận được từ $E$ vào chính nó, do đó là một tự đẳng cấu của $E(K)$, và $[i]^2 = -1$. (b) Chứng tỏ rằng $P$ có cấp vô hạn, bằng @thm:tors-nagell-lutz áp dụng cho $2P$. (c) Chứng tỏ rằng $P$ và $[i]P$ sinh ra một nhóm con của $E(K)$ có hạng 2, nên $E$ có hạng ít nhất 2 trên $K$.
:::
