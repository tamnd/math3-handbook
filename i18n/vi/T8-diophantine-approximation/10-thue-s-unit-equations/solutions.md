---
title: "Lời giải"
source: content/T8-diophantine-approximation/10-thue-s-unit-equations/solutions.md
source_hash: "1f7d62ba"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dsun-opening
1. Với $(5, 4)$: $125 + 100 - 160 - 64 = 1$. Với $(-9, 5)$: $-729 + 405 + 450 - 125 = 1$.
2. Số mũ là $\kappa = \frac{3n+2}4 = \frac{14}4 = 3.5$, nhỏ hơn $4$.
3. Không. Dạng này là $c\,G_1^2G_2$ với hai dạng tuyến tính khác nhau $G_1 = x + y$ và $G_2 = 2x + 3y$. Vậy trường hợp $s \geq 2$ áp dụng được, và dạng nhận mỗi giá trị $m \neq 0$ hữu hạn lần.
:::

::: answer chk:dsun-effective
1. Vế trái là $x(\theta_j - \theta_k) + y(-\theta_i\theta_j + \theta_j\theta_k + \theta_i\theta_k - \theta_j\theta_k) = (\theta_j - \theta_k)(x - \theta_iy)$, tức là vế phải.
2. Số $\Gamma$ bằng $\frac{(\theta_j - \theta_k)\beta_i}{(\theta_i - \theta_j)\beta_k}$. Ở đây $\theta_j \neq \theta_k$, và $\beta_i \neq 0$ vì tích của mọi $\beta_l$ là $m \neq 0$.
3. Số mũ là $\kappa = 3 - \frac1{100} = 2.99$.
:::

::: answer chk:dsun-solving
1. Các liên hợp là $1 + 4\theta_i - 2\theta_i^2 = -27.140\ldots$, $0.00628\ldots$ và $-5.8661\ldots$. Tích của chúng là $1$. Một cách chính xác: $\operatorname{N}(\varepsilon_2)$ là kết thức của $t^3 - 9t - 2$ và $1 + 4t - 2t^2$, và kết thức này là $1$.
2. Số $\delta\beta_j/\beta_k = 1 + \Gamma$ là số thực và nằm trong $(\frac12, \frac32)$.
3. Các điều kiện $\lvert a\rvert \leq 2$ và $\lvert b\rvert \leq 1$ cho $5 \cdot 3 = 15$ cặp, và cùng với dấu là $30$ số.
:::

::: answer chk:dsun-hypergeometric
1. Ta có $X_1 = \binom{4/3}{0}\binom21 - \binom{4/3}{1}\binom11z = 2 - \frac43z$. Với $(1-z)^{-1/3} = 1 + \frac z3 + \dots$, ta được $U_1 = 2 + \frac23z - \frac43z = 2 - \frac23z$. Tại $z = \frac3{128}$, $N_1 = 128$, $X_1 = \frac{63}{32}$ và $U_1 = \frac{127}{64}$, nên $a_1 = 4 \cdot 128 \cdot \frac{63}{32} = 1008$ và $b_1 = 5 \cdot 128 \cdot \frac{127}{64} = 1270$.
2. Theo định lý Dirichlet, có vô hạn $p/q$ với $\lvert\sqrt[3]2 - p/q\rvert < q^{-2}$. Với $\kappa < 2$ và $q$ lớn, số này nhỏ hơn $c\,q^{-\kappa}$.
3. Ở cách chọn $j$: vì định thức khác $0$, hai vectơ $(a_r, b_r)$ và $(a_{r+1}, b_{r+1})$ không cùng tỉ lệ với $(q, p)$, nên $a_jp - b_jq \neq 0$ với một trong chúng.
:::

::: answer chk:dsun-s-unit
1. Ta có $A_1 = 10$, $B_1 = -8$, $C_1 = -2$ và $c = 3$: $10 \cdot 1 - 8 \cdot 8 = -54 = -2 \cdot 27$.
2. Với $N \geq 1$ và $\Lambda$ gần $1$, $F_N(\Lambda)$ gần $3N - 0.97 > 0$, nên Bước 2 không cho gì. Với $N = 0$, số $\Delta_0 = ab' - ba'$ khác $0$ khi $P' \neq P$, nên không cần đồng nhất thức thứ hai, và Bước 3 cho $\Lambda \geq \frac53$.
3. Đó là các nghiệm với $a^2 + ab + b^2 = 0$, tức là $a/b$ là một căn bậc ba nguyên thủy của đơn vị. Khi đó $x$ và $y$ là các căn của đơn vị có độ cao $0$, và chúng thuộc các nghiệm nhỏ.
:::

::: answer chk:dsun-counting
1. Đó là $(\frac19, \frac89)$, $(\frac89, \frac19)$, $(9, -8)$, $(-8, 9)$, $(\frac98, -\frac18)$ và $(-\frac18, \frac98)$.
2. Phần (3): một cận tính được cho các độ cao biến một phép tìm hữu hạn thành một chứng minh. Trong thực hành, cận này quá lớn, và phép rút gọn của de Weger làm nó giảm trước.
3. Nếu không có điều kiện này, $(kx, ky)$ với $k$ là một tích các số nguyên tố $p_i$ là một nghiệm khi $(x, y)$ là nghiệm, vì $F(kx, ky) = k^nF(x, y)$. Vậy sẽ có vô hạn nghiệm.
:::

::: answer chk:dsun-more
1. Không: $3 + (-3) = 0$ là một tổng riêng bằng $0$.
2. Đó là $L_{1v} = X_1 + X_2 + X_3$, $L_{2v} = X_2$ và $L_{3v} = X_3$.
3. Giá trị tuyệt đối của nó là $\frac{3 + \sqrt5}2 > 1$, còn một căn của đơn vị có giá trị tuyệt đối $1$.
:::

::: answer chk:dsun-abc
1. Ta có $\operatorname{rad}(1 \cdot 8 \cdot 9) = 6 < 9$.
2. Với $a = t^3$, $b = 1 - t^3$, $c = 1$, ta có $\operatorname{rad}(abc) = t(1 - t^3)$ sai khác một hằng số, có bậc $4$, và $\max \deg = 3 = 4 - 1$.
3. Ở bước từ $a' = b' = 0$ đến việc $a$ và $b$ là hằng số. Trong đặc số $p$, đa thức $t^p$ có đạo hàm $0$.
:::

::: answer chk:dsun-integral-points
1. Ở đây $e_1 = 0$, $e_2 = 1$, $e_3 = -1$ và $D = (0 - 1)(0 + 1)(1 + 1) = -2$. Vậy $d_i \in \{\pm1, \pm2\}$.
2. Các điểm ở vô cực là các không điểm của $x^3 - 2y^3$: hướng thực $x = \sqrt[3]2\,y$ và hai hướng phức, tổng cộng là ba. Vậy đường cong có hữu hạn điểm nguyên, và ta gặp lại @thm:dsun-thue.
3. Phương trình $u + v = 1$ đến từ đồng nhất thức $(w_1 - w_2) + (w_2 - w_3) = w_1 - w_3$, và đồng nhất thức này cần ba căn bậc hai. Với $f$ bậc hai, đường cong $y^2 = f(x)$ có thể có vô hạn điểm nguyên, như phương trình Pell cho thấy.
:::

## Bài tập

::: solution exr:dsun-six
Một phép tìm cho $(1, 0)$, $(0, 1)$, $(-1, -1)$, $(2, -1)$, $(1, 3)$ và $(-3, -2)$. Với $F = x^3 - 3xy^2 + y^3$, ta khai triển và được
$$ F(-y, x - y) = -y^3 + 3y(x - y)^2 + (x - y)^3 = x^3 - 3xy^2 + y^3 , $$
và ma trận của ánh xạ này có đa thức đặc trưng $t^2 + t + 1$, nên lập phương của nó là ma trận đơn vị. Các quỹ đạo là $(1, 0) \mapsto (0, 1) \mapsto (-1, -1)$ và $(2, -1) \mapsto (1, 3) \mapsto (-3, -2)$. Không có nghiệm nào khác [@bennett2001b, Section 1].
:::

::: solution exr:dsun-two
Cho $x = \pm2^a$ và $y = \pm2^b$. Cả hai không thể cùng âm. Nếu cả hai dương thì cả hai nhỏ hơn $1$, nên $a, b \leq -1$ và $2^a + 2^b \leq 1$, với đẳng thức chỉ khi $a = b = -1$. Nếu $y < 0 < x$ thì $2^a = 1 + 2^b$. Với $b < 0$, số $2^{a-b} = 2^{-b} + 1$ lẻ và ít nhất là $3$, điều này không thể xảy ra. Với $b > 0$, vế phải lẻ và ít nhất là $3$. Vậy $b = 0$ và $a = 1$. Các nghiệm là $(\frac12, \frac12)$, $(2, -1)$ và $(-1, 2)$.
:::

::: solution exr:dsun-ms-triple
Ở đây $a = (t + 1)^2$, $b = -(t - 1)^2$ và $c = 4t$ nguyên tố cùng nhau, vì các nghiệm $-1$, $1$, $0$ của chúng khác nhau. Đa thức $\operatorname{rad}(abc) = t(t - 1)(t + 1)$ có bậc $3$, và $\max(\deg a, \deg b, \deg c) = 2 = 3 - 1$.
:::

::: solution exr:dsun-reducible
*Tuyến tính.* Cho $F = cL^k$ với $L = ax + by$, $\gcd(a, b) = 1$. Chọn $x_0, y_0$ với $ax_0 + by_0 = 1$. Khi đó $(x_0 + tb, y_0 - ta)$ cho $L = 1$ và $F = c$ với mọi $t \in \mathbb{Z}$.

*Toàn phương.* Cho $F = cQ^k$ với $Q = ax^2 + bxy + ey^2$, trong đó $D = b^2 - 4ae > 0$ không phải là số chính phương. Khi đó $a \neq 0$. Phương trình Pell $u^2 - Dv^2 = 1$ có vô hạn nghiệm (@thm:pell-existence). Với $x = u - bv$ và $y = 2av$, ta có
$$ Q(x, y) = a(u^2 - 2buv + b^2v^2) + 2abuv - 2ab^2v^2 + 4a^2ev^2 = a(u^2 - Dv^2) = a . $$
Các $v$ khác nhau cho các $y$ khác nhau, nên $F = ca^k$ vô hạn lần.

*Các dạng bậc ba.* Phương trình $(x - 2y)^3 = 1$ có các nghiệm $(1 + 2t, t)$. Ngược lại, một dạng bậc ba không thể là một hằng số nhân với một lũy thừa của một dạng toàn phương, vì $3$ lẻ. Vậy theo @prop:dsun-thue-condition, một dạng bậc ba nhận một giá trị $m \neq 0$ vô hạn lần là $cL^3$.
:::

::: solution exr:dsun-catalan-small
Trường hợp $b = 0$ cho $2^a = 0$, và $a = 0$ cho $3^b = 2$: không thể được. Cho $a, b \geq 1$. Theo môđun $3$, $2^a \equiv -1$, nên $a$ lẻ. Với $a = 1$ ta được $b = 1$. Với $a \geq 2$, theo môđun $4$ ta được $3^b \equiv 1$, nên $b = 2c$ chẵn, và $(3^c - 1)(3^c + 1) = 2^a$. Hai lũy thừa của $2$ có hiệu $2$ là $2$ và $4$, nên $c = 1$, $b = 2$ và $a = 3$. Các nghiệm là $(a, b) = (1, 1)$ và $(3, 2)$.
:::

::: solution exr:dsun-two-three-five
Cho $a, b, c \geq 1$.

*$a = 1$.* Theo môđun $3$, $5^c \equiv 2$, nên $c$ lẻ. Theo môđun $8$, $5^c \equiv 5$, nên $3^b \equiv 3$ và $b$ lẻ. Nếu $b \geq 2$ thì theo môđun $9$, $5^c \equiv 2$, và vì $5$ có cấp $6$ theo môđun $9$, ta có $c \equiv 5 \pmod 6$. Khi đó theo môđun $7$, $5^c \equiv 5^5 \equiv 3$, nên $3^b \equiv 1$ và $6 \mid b$, trái với $b$ lẻ. Vậy $b = 1$ và $c = 1$.

*$a \geq 2$.* Theo môđun $4$, $3^b \equiv 1$, nên $b = 2\beta$ chẵn. Theo môđun $3$, $2^a \equiv 2^c$, nên $a \equiv c \pmod 2$. Nếu $c$ lẻ thì $a \geq 3$ lẻ, và theo môđun $8$ ta được $1 \equiv 5$, điều này sai. Vậy $c = 2\gamma$, và $(5^\gamma - 3^\beta)(5^\gamma + 3^\beta) = 2^a$. Viết hai thừa số là $2^s < 2^t$. Tổng $2 \cdot 5^\gamma$ của chúng là $2$ nhân với một số lẻ, nên $s = 1$, và $3^\beta + 1 = 2^{t-1}$. Với $\beta$ lẻ, $3^\beta + 1 \equiv 4 \pmod 8$, nên $3^\beta + 1 = 4$ và $\beta = 1$. Với $\beta \geq 2$ chẵn, $3^\beta + 1 \equiv 2 \pmod 8$, điều này không thể xảy ra. Vậy $\beta = 1$, $t = 3$, $\gamma = 1$ và $a = 4$.

Các nghiệm là $(1, 1, 1)$ và $(4, 2, 2)$: $2 + 3 = 5$ và $16 + 9 = 25$. Với $a, b, c \geq 0$: $c = 0$ là không thể. Với $a = 0$, theo môđun $4$ ta cần $3^b \equiv 0$, không thể được. Với $b = 0$, $5^c - 1 = 2^a$. Với $c$ lẻ, $5^c - 1 = 4(5^{c-1} + \dots + 1)$ có tổng trong ngoặc lẻ, nên $5^c - 1 = 4$ và $c = 1$. Với $c$ chẵn, $5^{c/2} + 1 \equiv 2 \pmod 4$ chia hết $2^a$ và lớn hơn $2$, không thể được. Vậy chỉ có thêm $(2, 0, 1)$, tức là $4 + 1 = 5$.
:::

::: solution exr:dsun-mod-nine
Các lập phương theo môđun $9$ là $0$, $1$ và $8$, nên $2y^3 \in \{0, 2, 7\}$ theo môđun $9$. Các hiệu $x^3 - 2y^3$ nhận các giá trị $0, 1, 2, 3, 6, 7, 8$ theo môđun $9$, không bao giờ là $5$.
:::

::: solution exr:dsun-six-images
Từ $x + y = 1$ ta được $\frac1x + \frac{x-1}x = 1$ và $\frac1y + \frac{y-1}y = 1$, với các phần tử $S$-khả nghịch ở vế trái. Sáu giá trị này là các ảnh của $x$ dưới nhóm cấp $6$ sinh bởi $x \mapsto 1 - x$ và $x \mapsto 1/x$. Có ít giá trị hơn khi một ánh xạ khác ánh xạ đồng nhất cố định $x$: $1 - x = x$ cho $x = \frac12$, $1/x = x$ cho $x = -1$, $x/(x - 1) = x$ cho $x = 2$, còn $1/(1 - x) = x$ hoặc $(x - 1)/x = x$ cho $x^2 - x + 1 = 0$. Vậy quỹ đạo $\{\frac12, 2, -1\}$ có ba phần tử, và quỹ đạo $\{\frac{1 \pm \sqrt{-3}}2\}$ có hai phần tử, khi $\sqrt{-3} \in K$.
:::

::: solution exr:dsun-golden
Đặt $\varphi = \frac{1 + \sqrt5}2$, và gọi $u'$ là liên hợp của $u$. Đặt $n = uu' = \pm1$ và $s = u + u' \in \mathbb{Z}$. Khi đó $(1 - u)(1 - u') = 1 - s + n = \pm1$. Với $n = 1$ ta được $s \in \{1, 3\}$, và với $n = -1$ ta được $s \in \{-1, 1\}$. Đa thức $t^2 - t + 1$ không có nghiệm thực. Các đa thức khác cho: $t^2 - 3t + 1$ có các nghiệm $\varphi^2$ và $\varphi^{-2}$; $t^2 - t - 1$ có các nghiệm $\varphi$ và $-\varphi^{-1}$; $t^2 + t - 1$ có các nghiệm $-\varphi$ và $\varphi^{-1}$. Vậy có sáu phần tử khả nghịch: $\varphi^2, \varphi^{-2}, \varphi, -\varphi^{-1}, -\varphi, \varphi^{-1}$. Chẳng hạn, $1 - \varphi = -\varphi^{-1}$.
:::

::: solution exr:dsun-norm-two
Cho $\mathfrak{p}$ có chuẩn $2$, tức là $\mathcal{O}_K/\mathfrak{p} = \mathbb{F}_2$. Một phần tử khả nghịch có ảnh là một phần tử khác không, tức là $1$. Vậy $1 - u \in \mathfrak{p}$, và $1 - u$ không phải là một phần tử khả nghịch.
:::

::: solution exr:dsun-davenport
Đặt $n = \deg f \geq 1$ và $h = f^3 - g^2 \neq 0$. Nếu $\deg h \geq 3n$ thì $\deg h \geq \frac n2 + 1$. Nếu không, $\deg g^2 = 3n$, nên $\deg g = \frac{3n}2$. Các đa thức $f^3$, $-g^2$ và $h$ đôi một nguyên tố cùng nhau, vì một nhân tử bất khả quy chung của hai đa thức trong đó chia hết $f$ và $g$. Không phải tất cả chúng là hằng số. Theo @thm:dsun-mason-stothers,
$$ 3n \leq \deg\operatorname{rad}(f^3g^2h) - 1 \leq n + \tfrac{3n}2 + \deg h - 1 , $$
nên $\deg h \geq \frac n2 + 1$.
:::

::: solution exr:dsun-degenerate
Bộ số $(2^k, -2^k, \frac12, \frac12)$ là một nghiệm với mọi $k \in \mathbb{Z}$, có tổng riêng $2^k - 2^k = 0$. Theo @thm:dsun-many, chỉ có hữu hạn nghiệm không suy biến, nên mọi nghiệm khác có một tổng riêng bằng $0$.
:::

::: solution exr:dsun-recurrence
Đa thức đặc trưng $t^2 - 2t + 3$ có các nghiệm đơn $\alpha, \bar\alpha = 1 \pm \sqrt{-2}$, và $u_n = (\alpha^n - \bar\alpha^n)/(2\sqrt{-2})$, nên cả hai hệ số khác $0$. Thương $\alpha/\bar\alpha = \alpha^2/3 = \frac{-1 + 2\sqrt{-2}}3$ có vết $-\frac23$, nên nó không phải là số nguyên đại số và không phải là căn của đơn vị. Theo môđun $3$, hệ thức truy hồi là $u_{n+2} \equiv 2u_{n+1}$, nên $u_n \equiv 2^{n-1} \not\equiv 0$ với $n \geq 1$.
:::

::: solution exr:dsun-syzygy-two
Từ định nghĩa, ta có $A_2 = \binom70\binom42a^2 + \binom71\binom32ab + \binom72\binom22b^2 = 6a^2 + 21ab + 21b^2$, $B_2 = 21a^2 + 21ab + 6b^2$, và $C_2 = 6(a + b)^2 - 21(a + b)b + 21b^2 = 6a^2 - 9ab + 6b^2$. Nhân $C_2$ với $(a + b)^5$, ta được các hệ số $6, 21, 21, 0, 0, 21, 21, 6$ của $a^7, a^6b, \dots, b^7$. Đây là các hệ số của $A_2a^5 + B_2b^5$.

Với phần (3) và $N = 1$: $A_1 = 2a + 4b$, $B_1 = -4a - 2b$ và $k_1 = \binom42\binom41 = 24$. Theo chứng minh, $M = \kappa(abc)^3(a^2 + ab + b^2)$, và một giá trị xác định $\kappa$. Tại $(a, b) = (1, 1)$: $M = 6 \cdot 48 - 48 \cdot (-6) = 576 = 24 \cdot 2^3 \cdot 3$. Tại $(1, -2)$, ở đó $c = -1$: $M = (-6)(3)(-32) - 48 \cdot 0 = 576 = 24 \cdot 2^3 \cdot 3$ một lần nữa.
:::

::: solution exr:dsun-abc-fermat
Một nghiệm với $d = \gcd(x, y)$ cho nghiệm nguyên tố cùng nhau $(x/d, y/d, z/d)$, nên ta giả sử $x, y, z$ nguyên tố cùng nhau và $n \geq 4$. Khi đó $\operatorname{rad}(x^ny^nz^n) \leq xyz < z^3$, và @eq:dsun-abc với $\varepsilon = \frac16$ cho $z^n < K z^{7/2}$ với $K = \max(K_{1/6}, 1)$. Vậy $z^{n - 7/2} < K$, điều này chặn $z$, nên có hữu hạn nghiệm nguyên tố cùng nhau. Vì $z \geq 2$, ta cũng có $2^{n - 7/2} < K$, nên không có nghiệm nào với $n \geq n_0 = 4 + \log_2K$.
:::

::: solution exr:dsun-from-units
Như trong Mục 10.2, ta có thể lấy $F$ monic, với các nghiệm $\theta_1, \dots, \theta_n$ trong một trường $L$ và $\beta_l = x - \theta_ly$. Vì $\beta_1\cdots\beta_n = m$, mỗi iđêan $(\beta_l)$ của $\mathcal{O}_L$ chia hết $(m)$. Gọi $S$ là tập các iđêan nguyên tố của $\mathcal{O}_L$ chia hết $m\prod_{i\neq j}(\theta_i - \theta_j)$. Khi đó mọi $\beta_l$ và $\theta_i - \theta_j$ là phần tử $S$-khả nghịch. Lấy các chỉ số $1, 2, 3$, điều này làm được vì $n \geq 3$. Chia @eq:dsun-siegel-identity cho $(\theta_2 - \theta_3)\beta_1$, ta được $u + v = 1$ với
$$ u = \frac{(\theta_1 - \theta_3)\beta_2}{(\theta_2 - \theta_3)\beta_1}, \qquad v = -\frac{(\theta_1 - \theta_2)\beta_3}{(\theta_2 - \theta_3)\beta_1} , $$
cả hai là phần tử $S$-khả nghịch. Theo @thm:dsun-s-unit, $u$ nhận hữu hạn giá trị, và $\beta_2/\beta_1 = (t - \theta_2)/(t - \theta_1)$ với $t = x/y$ khi $y \neq 0$ cũng vậy. Ánh xạ này của $t$ là đơn ánh vì $\theta_1 \neq \theta_2$, nên $x/y$ nằm trong một tập hữu hạn. Như trong chứng minh của @thm:dsun-thue, mỗi phân số cho nhiều nhất hai nghiệm, và $y = 0$ cho nhiều nhất hai nghiệm. Với phần (3) của @thm:dsun-bounds, chứng minh này cho một cận tính được.
:::

::: solution exr:dsun-compute
Phép tìm cho mười phương trình: $1 + 1 = 2$, $1 + 2 = 3$, $1 + 3 = 4$, $1 + 8 = 9$, $2 + 9 = 11$, $3 + 8 = 11$, $1 + 11 = 12$, $11 + 16 = 27$, $1 + 32 = 33$ và $1 + 242 = 243$. Theo phép đếm của Mục 10.6, chúng cho $3 + 6 \cdot 9 = 57$ cặp. Phép tìm chỉ chứng minh rằng có ít nhất $57$ nghiệm. Một chứng minh rằng danh sách là đầy đủ cần một cận cho các nghiệm, chẳng hạn bằng phương pháp của de Weger.
:::

::: solution exr:dsun-lean
Định lý `Polynomial.flt` của Mathlib phát biểu định lý Fermat cho các đa thức trên một trường $k$ trong đó $n \neq 0$. Với $n \geq 3$ và các đa thức khác không $a$, $b$, $c$ có $a^n + b^n = c^n$, cả ba có `natDegree` bằng $0$, nếu $a$ và $b$ nguyên tố cùng nhau. Chứng minh của nó dùng `Polynomial.abc`, tức là định lý Mason-Stothers. Phần đầu của kết luận là điều cần chứng minh.

```lean
import Mathlib.NumberTheory.FLT.Polynomial

open Polynomial

example {a b c : ℚ[X]} (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0)
    (hab : IsCoprime a b) (heq : a ^ 3 + b ^ 3 = c ^ 3) : a.natDegree = 0 := by
  exact (Polynomial.flt (k := ℚ) (by norm_num) (by norm_num) ha hb hc hab heq).1
```
:::
