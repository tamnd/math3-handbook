---
title: "Lời giải"
source: content/G6-riemann-surfaces/08-algebraic-curves/solutions.md
source_hash: "f25730b2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:acrv-examples
1. Các cấp là $0, 2, 3, 4, 5, 6, 6$. Chỉ có cấp $6$ xuất hiện hai lần.
2. Đó là $x^5$ và $y^2$, cả hai đều có cấp $10$.
3. Xét như một đa thức theo $x$, phương trình $x^3 y + x + y^3 = 0$ có bậc $3$, và một giá trị tổng quát của $y$ đạt được tại ba điểm. Vậy $y$ có bậc $3$.
:::

::: answer chk:acrv-function-field
1. Các giá trị trên $t$ là $t + y$ và $t - y$ với $y^2 = t^5 - 1$. Vậy $c_1 = 2t$ và $c_2 = t^2 - t^5 + 1$.
2. Bậc bằng $2$, bậc của $z^2$. Với $w = z$, ta được $P = y^2 - x$.
3. Bậc bằng $5$, vì $y$ có một cực điểm, cấp $5$.
:::

::: answer chk:acrv-embedding
1. Khi $\deg D \geq 1$. Với $\deg D = 0$, ánh xạ là hằng, và với $\deg D < 0$, ta có $l(D) = 0$.
2. Ta có $l(D) = 2$ và $l(D - p - q) = l(0) = 1 \neq 0$. Với mỗi $p$, có một $q$ như vậy theo @prop:divl-torus-classes. Vậy @eq:acrv-separate không thỏa.
3. Ta có $\deg D = 7$ và $n = 4$. Đường cong có bậc $7$ trong $\mathbb{P}^4$.
:::

::: answer chk:acrv-algebraic
1. Ta có $f = z^2$, nên $d = 2$. Các giá trị của $M/L_0 = z$ trên thớ nằm trên $t$ là $\pm \sqrt{t}$, và $G = X_1^2 - X_0 X_2$.
2. Cả hai dạng đều triệt tiêu tại $\varphi(\infty) = (0 : 0 : 1)$.
3. Đó là $X_0 X_2 - X_1^2$ và $X_0 X_3 - X_1 X_2$. Tại $(1 : 0 : 0 : 0)$, các gradient là $(0, 0, 1, 0)$ và $(0, 0, 0, 1)$.
:::

::: answer chk:acrv-equivalence
1. Ta có $F(z) = z^3 + 1$, bậc $3$.
2. Theo @thm:acrv-equivalence, $Y$ song chỉnh hình với $\mathbb{P}^1$.
3. Nó biến hằng số $i$ thành $-i$, trong khi $F^*$ giữ cố định các hằng số.
:::

::: answer chk:acrv-canonical
1. Giống bằng $3$, và $\varphi_K = (1 : x : x^2)$. Nó không là một phép dìm tại các điểm phân nhánh của $x$. Đó là bảy điểm $(e^{2 \pi i k/7}, 0)$ và $\infty$.
2. Giống bằng $3 - 3 = 0$, theo @prop:acrv-nodes.
3. Đường thẳng $y = 0$ cắt đường cong tại những điểm có $z^3 x = 0$. Vậy $\operatorname{div} \omega_2 = 3 (1 : 0 : 0) + (0 : 0 : 1)$.
:::

::: answer chk:acrv-cubics
1. Giao điểm thứ ba trên đường thẳng là $(2, 3)$, nên tổng là $(2, -3)$.
2. Đó là $O$ và ba điểm $(e_i, 0)$ với $h(e_i) = 0$. Thật vậy, $2P = O$ nghĩa là $P = -P$, và $-(x, y) = (x, -y)$.
3. Tiếp tuyến tại $O$ là $x + y = 0$. Trên đó $x^3 + y^3 = 0$, nên phương trình trở thành $z^3 = 0$. Các điểm $(x : y : z)$, $(y : x : z)$ và $O$ nằm trên một đường thẳng, vì hiệu của hai vectơ đầu là một bội của $(1, -1, 0)$. Vậy $-(x : y : z) = (y : x : z)$ khi ba điểm khác nhau, và do tính liên tục, đẳng thức luôn đúng.
:::

## Bài tập

::: solution exr:acrv-p1-field
1. Hàm $f$ có các cực điểm cấp $2$ tại $0$ và tại $\infty$ và không có cực điểm nào khác, nên nó có bậc $4$. Theo @thm:acrv-finite-extension, bậc của mở rộng bằng $4$. Phương trình là $z^4 - f z^2 + 1 = 0$.
2. Theo @thm:acrv-equivalence, chúng đến từ các tự đẳng cấu của $\mathbb{P}^1$. Theo @thm:rsurf-automorphisms, chúng cho bởi $z \mapsto (az + b)/(cz + d)$ với $ad - bc \neq 0$.
:::

::: solution exr:acrv-degree-two
1. Hàm $1/(x - 1)$. Hàm $x$ có bậc $2$ và phân nhánh tại $(1, 0)$, nên $x - 1$ có một không điểm kép tại đó và không có không điểm nào khác.
2. Theo @prop:acrv-hyperelliptic-canonical, một hàm như vậy có dạng $m \circ x$ với một ánh xạ Möbius $m$. Các cực điểm của nó lập thành một thớ của $x$. Vậy hàm đó tồn tại khi và chỉ khi $x(p) = x(q)$, tức là $p = (x_0, y_0)$ và $q = (x_0, -y_0)$ với $y_0 \neq 0$. Khi đó $1/(x - x_0)$ là một hàm như vậy.
3. Không có hàm nào bậc $1$, vì giống khác $0$. Hàm $(y + i)/x^2$ có bậc $3$. Gần $(0, -i)$, ta có $y + i = x^5/(y - i)$, nên ở đó không có cực điểm. Tại $(0, i)$ có một cực điểm cấp $2$, và tại $\infty$ có một cực điểm cấp $5 - 4 = 1$.
:::

::: solution exr:acrv-quintic
1. Ta có $g = 4 \cdot 3/2 = 6$. Vì $2H$ là chính tắc theo @prop:acrv-plane-genus, nên $l(2H) = 6$.
2. Chọn các tọa độ với $(0 : 1 : 0) \notin C$, và cho $H$ là ước của $z = 0$. Một ước chính tắc hữu hiệu là $\operatorname{div} \omega$ với $\omega = P \, dx/f_y$ và $\deg P \leq 2$. Đặt $Q = z^2 P(x/z, y/z)$. Theo chứng minh của @prop:acrv-plane-genus, $\operatorname{div} \omega = \operatorname{div}(Q/z^2) + 2H$. Đây là ước các không điểm của $Q$ trên $C$.
:::

::: solution exr:acrv-genus-table
Các đầu ra là $6 - 4 = 2$, $3 - 2 = 1$, $10$, $1 - 1 = 0$, và một lỗi, vì $3 - 4 < 0$. Theo @eq:acrv-delta-genus, không có đường bậc bốn bất khả quy nào có các điểm với $\delta = 3$ và $\delta = 1$.
:::

::: solution exr:acrv-two-functions
Hàm $f^i w^j$ nằm trong $L((i + j) D)$, và $i + j \leq 4d - 2$. Vậy cả $4d^2$ đơn thức đều nằm trong $L((4d - 2) D)$. Theo @thm:divl-dimension-bound, số chiều của không gian này tối đa là $(4d - 2) d + 1 = 4d^2 - 2d + 1$. Số này nhỏ hơn $4d^2$. Vậy các đơn thức phụ thuộc tuyến tính, và một hệ thức không tầm thường chính là đa thức $R$.
:::

::: solution exr:acrv-base-points
1. Theo @prop:rroc-large-degree, $l(D) = \deg D + 1 - g$ và $l(D - p) = \deg D - g$, vì $\deg(D - p) \geq 2g - 1$. Vậy không có $p$ nào là điểm cơ sở (@eq:divl-base-point-free).
2. Đặt $D = K + p$. Khi đó $l(D) = (2g - 1) + 1 - g = g = l(K) = l(D - p)$, nên $p$ là một điểm cơ sở.
:::

::: solution exr:acrv-not-plane
1. Đó là $g = 0, 1, 3, 6, 10$, với $d = 1$ hoặc $2$, và $3, 4, 5, 6$. Các đường cong $x^d + y^d + z^d = 0$ trơn, và $(d - 1)(d - 2)/2$ tăng khi $d \geq 2$.
2. Giống ít nhất bằng $3$. Theo @prop:rroc-plane-differentials, trong tọa độ thuần nhất, $\varphi_K$ cho bởi mọi đơn thức bậc $e = d - 3 \geq 1$. Vậy mọi thương $M L_0^{e - 1}/L_0^e = M/L_0$ của các dạng tuyến tính $M, L_0$ đều là thương của các vi phân chỉnh hình. Các thương này tách các điểm của $\mathbb{P}^2$, và gần một điểm, một số thương trong đó là tọa độ afin. Vậy $\varphi_K$ là một phép nhúng, và đường cong không siêu eliptic theo @thm:acrv-canonical.
:::

::: solution exr:acrv-cusp
1. Với $t = 1/s$, điểm đó là $(t^3 : 1 : t^5)$, nên ánh xạ mở rộng được với $\infty \mapsto (0 : 1 : 0)$. Với $s \neq 0, \infty$, ta có $s = y/x^2$ trong các tọa độ với $z = 1$, và $0 \mapsto (0 : 0 : 1)$. Vậy ánh xạ đơn ánh. Cho $y^2 = x^5$. Nếu $x \neq 0$, đặt $s = y/x^2$. Khi đó $s^2 = x$ và $s^5 = s x^2 = y$. Nếu $z = 0$ thì $x = 0$. Vậy ánh xạ là toàn ánh. Vì $s = y/x^2$, các tọa độ sinh ra $\mathbb{C}(s)$, và $\mathbb{P}^1$ là phép chuẩn hóa.
2. Gradient của $y^2 z^3 - x^5$ là $(-5 x^4, 2 y z^3, 3 y^2 z^2)$. Nó chỉ triệt tiêu tại $(0 : 1 : 0)$ và $(0 : 0 : 1)$. Tại điểm thứ nhất, các tọa độ là $a = t^3$ và $b = t^5$, và chứng minh của @prop:acrv-hyperelliptic-closure cho $\delta = 4$. Tại điểm thứ hai, chúng là $s^2$ và $s^5$. Một mầm có cấp ít nhất $4$ có dạng $A_1(s^2) \, s^4 + A_2(s^2) \, s^5$, nên nó nằm trong $\mathcal{O}$. Dưới cấp $4$ có $1$ và $s^2$. Vậy $\delta = 4 - 2 = 2$.
3. Ta có $6 - 4 - 2 = 0$, giống của $\mathbb{P}^1$.
:::

::: solution exr:acrv-two-branches
1. Hàm $a$ là một bản đồ tại cả hai điểm. Một chuỗi lũy thừa $H$ cho các mầm $h_1 = H(a, \beta_1(a))$ và $h_2 = H(a, \beta_2(a))$. Hiệu $h_2 - h_1$ chia hết cho $\beta_2 - \beta_1$, do đó chia hết cho $a^m$. Ngược lại, giả sử $h_2 - h_1 = a^m u$. Vì $\beta_2 - \beta_1 = a^m e$ với $e(0) \neq 0$, chuỗi $H = h_1(a) + (b - \beta_1(a)) \, u(a)/e(a)$ cho cặp $(h_1, h_2)$. Vậy $\mathcal{O}$ được cho bởi $m$ điều kiện độc lập: $m$ hệ số đầu tiên của $h_1$ và $h_2$ trùng nhau. Do đó $\delta_q = m$.
2. Với $a = x/y$ và $b = 1/y$, đường cong là $b^2 = a^4 - b^4$. Tại hai điểm ở vô cùng, $x$ có một cực điểm đơn và $y$ có một cực điểm kép, nên $a$ là một bản đồ, và $b/a^2 = y/x^2$ nhận các giá trị $1$ và $-1$. Vậy $\beta_1 - \beta_2 = 2a^2 + \cdots$, và $\delta = 2$. Đường cong không có điểm kỳ dị nào khác. Công thức cho $3 - 2 = 1$, và @prop:brc-hyperelliptic-genus cho $\lceil 4/2 \rceil - 1 = 1$.
:::

::: solution exr:acrv-origin
1. Đặt $R = P \ast Q$. Theo @eq:acrv-group-law, $A(R) = s - A(P) - A(Q)$. Vì $A(O) = 0$, giao điểm thứ ba trên đường thẳng đi qua $O$ và $R$ có ảnh $s - A(R) = A(P) + A(Q)$.
2. Cho $P \neq Q$ là các điểm uốn, nên $3 A(P) = 3 A(Q) = s$. Với $R = P \ast Q$, ta được $3 A(R) = 3s - s - s = s$, nên $R$ là một điểm uốn. Nếu $R = P$ thì $2 A(P) + A(Q) = s = 3 A(P)$ và $Q = P$, mâu thuẫn. Tương tự, $R \neq Q$.
:::

::: solution exr:acrv-prove-extension
1. Giả sử $w$ thỏa một phương trình đa thức bậc $m < n$ trên $\mathbb{C}(f)$. Với $t$ tổng quát gần $t_1$, phương trình đó cho một đa thức khác không bậc tối đa $m$ nhận $n$ giá trị khác nhau của $w$ trên $f^{-1}(t)$ làm nghiệm. Điều này không thể xảy ra. Vậy phương trình bậc $n$ có bậc nhỏ nhất, nó bất khả quy, và $1, w, \dots, w^{n - 1}$ là một cơ sở của $\mathbb{C}(f, w)$.
2. Với $t$ gần $t_1$, ngoài một tập hữu hạn, $w$ có $n$ giá trị khác nhau trên $f^{-1}(t)$ và $h$ có các giá trị hữu hạn ở đó. Các số $w(p_i) - w(p_j) + c (h(p_i) - h(p_j))$ với $i < j$ khác $0$, trừ nhiều nhất một giá trị $c$ cho mỗi cặp. Theo @lem:acrv-symmetric, $w$ và $h$ thỏa các phương trình bậc $n$, nên $[\mathbb{C}(f, w, h) : \mathbb{C}(f)] \leq n^2$.
3. Chọn $c$ tốt cho cả phần 2 và cho tính sinh. Khi đó $\mathbb{C}(f, w, h) = \mathbb{C}(f, w + ch)$ có bậc $n$ trên $\mathbb{C}(f)$ theo phần 1. Trường này chứa $\mathbb{C}(f, w)$, cũng có bậc $n$. Vậy hai trường bằng nhau, và $h \in \mathbb{C}(f, w)$. Điều này đúng với mọi $h$, nên $\mathcal{M}(X) = \mathbb{C}(f, w)$. Một $w$ thích hợp tồn tại theo @lem:acrv-values.
:::

::: solution exr:acrv-prove-embedding
1. Một ước chính tắc có bậc $2g - 2$. Các ước $K - D$, $K - D + p$ và $K - D + p + q$ có bậc tối đa lần lượt là $-3$, $-2$ và $-1$, nên các không gian của chúng bằng $0$. Do đó $l(D) = \deg D + 1 - g$, $l(D - p) = l(D) - 1$ và $l(D - p - q) = l(D) - 2$.
2. Đẳng thức thứ nhất nói rằng không có điểm cơ sở. Cho $p \neq q$. Có một $f \in L(D - q)$ không nằm trong $L(D - p - q)$. Siêu phẳng của $f$ chứa $\varphi_D(q)$ và không chứa $\varphi_D(p)$. Với $p = q$, có một $f \in L(D - p)$ không nằm trong $L(D - 2p)$. Siêu phẳng của nó kéo lui thành một ước có hệ số $1$ tại $p$. Cho $L$ là dạng tuyến tính của nó và $L'$ là một dạng với $L'(\varphi_D(p)) \neq 0$. Khi đó $(L/L') \circ \varphi_D$ có một không điểm đơn tại $p$, nên đạo hàm của $\varphi_D$ tại $p$ khác $0$.
:::

::: solution exr:acrv-prove-canonical
Gọi $\Omega(-p)$ và $\Omega(-p - q)$ là các không gian gồm các $\omega \in \Omega(X)$ triệt tiêu tại $p$, và tại $p$ và $q$ (triệt tiêu kép tại $p$ nếu $p = q$). Chúng đẳng cấu với $L(K - p)$ và $L(K - p - q)$. Theo @prop:rroc-canonical, $\Omega(-p)$ có số chiều $g - 1$. Nếu hai không gian bằng nhau thì $l(K - p - q) = g - 1$, và @thm:rroc-riemann-roch cho $l(p + q) = 2 + 1 - g + g - 1 = 2$. Vậy có một hàm khác hằng với các cực điểm nằm trong $p + q$. Bậc của nó bằng $2$, vì bậc $1$ cho giống $0$. Vậy $X$ siêu eliptic. Nếu $X$ không siêu eliptic thì với mọi $p, q$, có một $\omega$ triệt tiêu tại $p$ mà không triệt tiêu tại $q$ (hoặc, khi $p = q$, triệt tiêu với cấp đúng bằng $1$ tại $p$). Vậy $\varphi_K$ đơn ánh và là một phép dìm, như trong lời giải của @exr:acrv-prove-embedding.

Ngược lại, cho $f$ có bậc $2$, và cho $p + q$ là ước các cực điểm của nó. Khi đó $l(p + q) \geq 2$ và $l(K - p - q) = l(p + q) - 3 + g \geq g - 1$. Vậy mỗi $\omega$ triệt tiêu tại $p$ cũng triệt tiêu tại $q$, hoặc triệt tiêu kép tại $p$. Do đó $\varphi_K(p) = \varphi_K(q)$, hoặc đạo hàm của $\varphi_K$ tại $p$ bằng $0$.
:::

::: solution exr:acrv-genus-three-quartic
1. Ta có $x, y, 1 \in L(K)$, nên các tích của bốn hàm trong số đó nằm trong $L(4K)$. Bậc của nó là $16 \geq 2g - 1$, nên $l(4K) = 16 + 1 - 3 = 14 < 15$.
2. Theo @thm:acrv-canonical, $\varphi_K$ là một phép nhúng. Cho $L_0, L_1$ là các dạng tuyến tính không có không điểm chung trên đường cong chính tắc. Khi đó $L_1/L_0$ có bậc $\deg K = 4$, và với mọi $t$ trừ hữu hạn giá trị, đường thẳng $L_1 = t L_0$ cắt đường cong tại $4$ điểm khác nhau. Nếu một dạng $G$ bậc nhỏ hơn $4$ triệt tiêu trên đường cong thì nó triệt tiêu trên mỗi đường thẳng đó. Hợp của chúng trù mật trong $\mathbb{P}^2$, nên $G = 0$.
3. Nếu $F = AB$ với các nhân tử có bậc nhỏ hơn thì $A(x, y, 1) \, B(x, y, 1) = 0$ trong trường $\mathcal{M}(X)$, nên một nhân tử triệt tiêu tại $(x, y, 1)$, trái với phần 2. Vậy $F$ bất khả quy. Sau một phép đổi tọa độ tuyến tính, $x$ khác hằng và $F$ chứa $Y^4$. Một thớ tổng quát của $x$ gồm các điểm có $y$ khác nhau. Theo @thm:acrv-primitive, mỗi dạng triệt tiêu trên đường cong là một bội của $F$. Theo phần 1 của @thm:acrv-algebraic, đường cong là tập các không điểm chung của các dạng này, tức là $F = 0$. Theo @lem:acrv-plane-image, nó trơn.
:::

::: solution exr:acrv-noether
1. Sáu tích này độc lập, vì một dạng bậc hai triệt tiêu trên đường cong chính tắc thì bằng $0$ theo phần 2 của @exr:acrv-genus-three-quartic. Ngoài ra $l(2K) = 8 + 1 - 3 = 6$.
2. Một mặt phẳng kéo lui thành một ước chính tắc, bậc $2g - 2 = 6$. Có $10$ đơn thức bậc hai theo bốn biến, và $l(2K) = 12 + 1 - 4 = 9$. Vậy có một dạng bậc hai $Q \neq 0$ triệt tiêu trên $C$. Nếu $Q$ là tích của các dạng tuyến tính thì một trong số đó triệt tiêu trên $C$, nhưng cơ sở của $\Omega(X)$ độc lập tuyến tính. Vậy $Q$ bất khả quy. Có $20$ đơn thức bậc ba và $l(3K) = 18 + 1 - 4 = 15$. Vậy các dạng bậc ba triệt tiêu trên $C$ có số chiều ít nhất là $5$, còn các bội của $Q$ có số chiều $4$.
3. Các dạng bậc hai theo $g$ biến có số chiều $g(g + 1)/2$. Theo định lý, chúng được ánh xạ lên một không gian số chiều $l(2K) = 4g - 4 + 1 - g = 3g - 3$. Hạt nhân có số chiều $g(g + 1)/2 - 3g + 3 = (g - 2)(g - 3)/2$. Số này bằng $0, 1, 3$ với $g = 3, 4, 5$.
:::

::: solution exr:acrv-chow
1. Giả sử $A$ vô hạn. Vì $\mathbb{P}^1$ compact, $A$ có một điểm giới hạn $q$, và $q \in A$. Gần $q$, các hàm xác định $A$ có các không điểm dần tới $q$, nên chúng đều bằng $0$, và $A$ chứa một lân cận của $q$. Vậy tập các điểm giới hạn của $A$ là mở. Tập này cũng đóng và khác rỗng, nên nó là $\mathbb{P}^1$.
2. Đó là phần 1 của @thm:acrv-algebraic.
3. Giả sử $R(z, e^z) = 0$ với $R = \sum_{j \leq m} r_j(z) w^j$ và $r_m \neq 0$. Khi đó $\sum_j r_j(z) e^{(j - m) z} = 0$. Khi $z \to \infty$ theo các giá trị thực, các hạng tử với $j < m$ dần tới $0$, nên $r_m(z) \to 0$, và đa thức $r_m$ bằng $0$, mâu thuẫn. Tập đó không đóng: với $z = -n$, các điểm $(-n : e^{-n} : 1)$ dần tới $(1 : 0 : 0)$, một điểm không nằm trong tập.
:::

::: solution exr:acrv-compute
1. Các đầu ra là $\wp'^2 - 4 \wp^3 + 4 \wp = 0$ và $y^2 - x^5 + 1 = 0$, mỗi trường hợp một hệ thức.
2. Có $7 + 4 + 2 = 13$ đơn thức, với $j = 0, 1, 2$, và $2$ hệ thức. Đó là $y^2 - x^5 + 1 = 0$ và tích của nó với $x$. Cả $13$ đơn thức đều nằm trong $L(12 \infty)$, có số chiều $12 - 1 = 11$. Điều này để lại ít nhất $2$ hệ thức. Theo @thm:acrv-primitive, mỗi hệ thức là một bội của $y^2 - x^5 + 1$, và chỉ các nhân tử $\alpha + \beta x$ giữ cấp không vượt quá $12$.
3. Ta có $\wp'' = z^{-4} (6 + 6 G_4 z^4 + \cdots)$. Với $a = 2$, $b = 4$ và $N = 4$, hệ thức là $\wp'' - 6 \wp^2 + 30 G_4 = 0$, ở đây là $\wp'' = 6 \wp^2 - 2$.
:::

::: solution exr:acrv-lean
Cả hai phần đều là các phép tính với số tự nhiên.

```lean
import Mathlib.Tactic.NormNum

example : (4 - 1) * (4 - 2) / 2 = 3 ∧ (5 - 1) * (5 - 2) / 2 - 4 = 2 := by
  norm_num
```
:::
