---
title: Lời giải
source: content/G6-riemann-surfaces/02-branched-coverings/solutions.md
source_hash: "6f5fbc35"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:brc-examples
1. Các nghịch ảnh của $-8$ là $-2$ và $2 e^{\pm i \pi / 3}$. Một nửa vòng quay của $w = 8 e^{i \theta}$, từ $\theta = 0$ đến $\theta = \pi$, làm căn bậc ba $2 e^{i \theta / 3}$ quay một góc $\pi / 3$, và điều tương tự đúng với hai căn còn lại.
2. Phía trên năm căn bậc năm của đơn vị, nơi $x^5 - 1 = 0$, và phía trên $\infty$. Tại $\infty_X$, hàm $y$ có một cực điểm cấp $5$, nên nó không phải là một bản đồ tại đó.
3. Phía trên $(1 : 0)$, ta có $z = 0$ và $y^3 = -x^3$, cho các điểm $(1 : -1 : 0)$, $(1 : -\omega : 0)$ và $(1 : -\omega^2 : 0)$ với $\omega = e^{2 \pi i / 3}$. Các giá trị có một nghịch ảnh là $(1 : 1)$, $(\omega : 1)$ và $(\omega^2 : 1)$, tại đó $x^3 = z^3$ buộc $y = 0$.
:::

::: answer chk:brc-degree
1. Ở đây $f = (z^4 + 1) / z^2$ và $f'(z) = 2z - 2/z^3$, đạo hàm này triệt tiêu tại $z^4 = 1$. Vậy $\pm 1$ và $\pm i$ là các điểm phân nhánh với $e = 2$, với các giá trị $2$ và $-2$. Các điểm $0$ và $\infty$ là cực điểm cấp $2$, nên tại đó cũng có $e = 2$. Thớ phía trên $\infty$ là $\{ 0, \infty \}$, và $2 + 2 = 4$.
2. Ta có $e_0 = 2 \cdot 3 = 6$, bằng bậc $6$ của $z \mapsto z^6$, nên $0$ là điểm duy nhất phía trên $0$.
3. Số cực điểm, tính cả bội, bằng $\deg f$. Nếu nó bằng $1$, thì theo @cor:brc-simple-pole hình xuyến sẽ song chỉnh hình với $\mathbb{P}^1$, một mặt đơn liên, trong khi hình xuyến không đơn liên.
:::

::: answer chk:brc-coverings
1. Các điểm rẽ nhánh là $2$, $-2$ và $\infty$, nên $f$ là một ánh xạ phủ phía trên $\mathbb{P}^1 \setminus \{ 2, -2, \infty \}$. Phía trên mỗi điểm đó có hai điểm với $e = 2$, nên mỗi đơn đạo địa phương là tích của hai chuyển vị rời nhau.
2. Ta có $\sigma_3 = ((1 \, 2)(2 \, 3))^{-1}$. Với $(1 \, 2)$ tác động trước, $(1 \, 2)(2 \, 3)$ biến $1 \mapsto 3$, $3 \mapsto 2$ và $2 \mapsto 1$, nên nó là $(1 \, 3 \, 2)$ và $\sigma_3 = (1 \, 2 \, 3)$. Phía trên điểm rẽ nhánh thứ ba có một điểm, với $e = 3$.
3. Với $m = 2$, nhóm $\pi_1(\mathbb{P}^1 \setminus B, y_0)$ là nhóm tự do trên một đường đóng $\gamma_1$, nên nó là $\mathbb{Z}$, và ảnh của nó là cyclic.
:::

::: answer chk:brc-riemann-hurwitz
1. Sáu điểm $\pm 1$, $\pm i$, $0$, $\infty$ có $e = 2$, nên $-2 = 4 (-2) + 6$.
2. Ta có $N = 7$, nên $m = 4$ và $g = 3$. Vì $N$ lẻ, có một điểm phía trên $\infty$.
3. Không. Công thức sẽ trở thành $0 = 3 \cdot 2 + \sum_p (e_p - 1) \ge 6$.
:::

::: answer chk:brc-algebraic-functions
1. Ở đây $a_0 = 1$, và $F = F_y = 0$ cho $y = 0$ và $x(x - 1) = 0$, nên $S = \{ 0, 1 \}$. Gần $\infty$, $y = \pm x \sqrt{1 - 1/x}$ có hai giá trị không gặp nhau, nên có hai điểm phía trên $\infty$, mỗi điểm có $e = 1$.
2. Đa thức $y^2 - x^2 = (y - x)(y + x)$ khả quy. Cách dựng cho $X_0$ có hai thành phần, là các đường thẳng $y = x$ và $y = -x$ bỏ đi các điểm phía trên $S = \{ 0 \}$, và việc lấp lại cho hai mặt cầu rời nhau.
3. Với $y^2 = x^3$, các chuỗi là $y = \pm x^{3/2}$, mỗi chuỗi có một số hạng. Gần $x = 1$, ta có $x^5 - 1 = 5 t^2 + 10 t^4 + \dots$ với $t = (x - 1)^{1/2}$, nên $y = \sqrt{5} \, t \, (1 + 2 t^2 + \dots)^{1/2} = \sqrt{5} \, t + \sqrt{5} \, t^3 + \dots$.
:::

::: answer chk:brc-existence
1. Không. Tích bằng $1$, nhưng $(1 \, 2)$ và $(3 \, 4)$ sinh ra một nhóm bảo toàn $\{ 1, 2 \}$, nên nó không bắc cầu. Danh sách này cho hai phép phủ bậc $2$, chứ không phải một mặt liên thông.
2. Tích $(1 \, 2 \, 3 \, 4)^4$ bằng $1$, và nhóm là bắc cầu. Phía trên mỗi điểm rẽ nhánh có một điểm với $e = 4$, nên $2g - 2 = 4 (-2) + 4 \cdot 3 = 4$ và $g = 3$. Đây là đơn đạo của $x^4 + y^4 = 1$ theo $x$.
3. Ta có $2g - 2 = n (-2 + 2 (1 - 1/n)) = -2$, nên $g = 0$. Theo tính duy nhất trong @thm:brc-existence, phép phủ là $z \mapsto z^n$ của $\mathbb{P}^1$, với các điểm rẽ nhánh $0$ và $\infty$.
:::

::: answer chk:brc-quotients
1. Vì $i (\mathbb{Z} + i \mathbb{Z}) = \mathbb{Z} + i \mathbb{Z}$, ánh xạ này là một tự đẳng cấu cấp $4$. Nó giữ cố định $z$ khi $(1 - i) z \in \Lambda$, cho $0$ và $(1 + i)/2$, với nhóm con ổn định cấp $4$. Bình phương của nó $z \mapsto -z$ còn giữ cố định $1/2$ và $i/2$, hai điểm mà $z \mapsto iz$ đổi chỗ cho nhau; nhóm con ổn định của chúng có cấp $2$. Ký hiệu là $(0; 4, 4, 2)$, và thật vậy $0 = 4 (-2 + \frac{3}{4} + \frac{3}{4} + \frac{1}{2})$.
2. Với $\iota$, ký hiệu là $(0; 2, 2, 2, 2, 2, 2)$. Ánh xạ $(x, y) \mapsto (\zeta_5 x, y)$ giữ cố định $(0, i)$, $(0, -i)$ và $\infty_X$, với các nhóm con ổn định cấp $5$, nên $2 = 5 (2h - 2 + 3 \cdot \frac{4}{5})$ cho $h = 0$ và ký hiệu $(0; 5, 5, 5)$.
3. Trong chứng minh của @thm:brc-hurwitz-bound, $r = 4$ và $h = 0$ cho $A \ge 1/6$, nên $|G| = (2g - 2)/A \le 12 (g - 1)$.
:::

## Bài tập

::: solution exr:brc-rational-degree
1. Các nghiệm $\pm i$ của $z^2 + 1$ không phải là nghiệm của $z^3 - 1$, nên phân thức ở dạng tối giản, và $\deg f = \max(3, 2) = 3$.
2. Các cực điểm là $\pm i$, đều là cực điểm đơn, và $\infty$, tại đó $f(z) = z (1 - z^{-3}) / (1 + z^{-2})$ có một cực điểm đơn. Vậy thớ phía trên $\infty$ là $\{ i, -i, \infty \}$, mỗi điểm có $e = 1$, và $1 + 1 + 1 = 3$.
:::

::: solution exr:brc-joukowski
1. Hàm $f = (z^2 + 1)/z$ có bậc $2$. Đạo hàm của nó $1 - 1/z^2$ triệt tiêu tại $z = \pm 1$, đó là các điểm phân nhánh với $e = 2$ và các giá trị $\pm 2$. Các cực điểm $0$ và $\infty$ là cực điểm đơn. Vậy các điểm rẽ nhánh là $2$ và $-2$.
2. Ta có $-2 = 2 (-2) + 1 + 1$.
:::

::: solution exr:brc-sextic
Các điểm rẽ nhánh là sáu căn bậc sáu của đơn vị, phía trên mỗi điểm có một điểm với $e = 2$. Vì $\deg h = 6$ chẵn, có hai điểm phía trên $\infty$ và không có phân nhánh ở đó. Theo @prop:brc-hyperelliptic-genus, $m = 3$ và $g = 2$; thật vậy $2 = 2 (-2) + 6$.
:::

::: solution exr:brc-degree-one
1. Mỗi thớ có các bội với tổng bằng $1$, nên nó là một điểm với $e = 1$. Vậy $f$ là song ánh, và gần mỗi điểm nó là $z \mapsto z$ trong các bản đồ thích hợp, nên nghịch đảo của nó là chỉnh hình.
2. Với một ánh xạ như vậy có bậc $n$, @eq:brc-riemann-hurwitz sẽ trở thành $-2 = n \cdot 0 + \sum_p (e_p - 1) \ge 0$.
:::

::: solution exr:brc-fibre-count
1. Theo @thm:brc-degree, $\sum_{p \in f^{-1}(q)} e_p = n$, và số điểm là $\sum_{p} 1 = n - \sum_p (e_p - 1)$.
2. Lấy $V$ và các đĩa $U_1, \dots, U_r$ quanh các điểm của $f^{-1}(q)$ như trong chứng minh của @thm:brc-degree. Trên $U_i$, ánh xạ là $z_i \mapsto z_i^{k_i}$ lên $V$, nên mỗi thớ phía trên $V$ có một điểm trong mỗi $U_i$, và các tập này rời nhau. Vậy thớ đó có ít nhất $r$ điểm.
:::

::: solution exr:brc-trigonal
Phía trên một nghiệm $a$ của $x^4 = 1$, $x^4 - 1$ có một không điểm đơn, nên $F_x \ne 0$ tại $(a, 0)$, hàm $y$ là một bản đồ tại đó, và $x - a = y^3 \cdot u(y)$ với $u(0) \ne 0$. Vậy có một điểm với $e = 3$. Gần $\infty$, đặt $u = 1/x$. Khi đó $y^3 = u^{-4} (1 - u^4)$, và một đường đóng quanh $u = 0$ nhân $u^{-4/3}$ với $e^{-8 \pi i / 3}$, một căn nguyên thủy bậc ba của đơn vị, vì $\gcd(3, 4) = 1$. Vậy ba giá trị được hoán vị theo một chu trình độ dài $3$, và có một điểm phía trên $\infty$ với $e = 3$. Ở những chỗ khác có ba điểm. Vậy $2g - 2 = 3 (-2) + 4 \cdot 2 + 2 = 4$, và $g = 3$.
:::

::: solution exr:brc-fermat-quotient
1. Các $d^2$ cặp $(a, b)$ cho các ánh xạ phân biệt, vì $(a x : b y : z) = (x : y : z)$ với mọi điểm của $C_d$ buộc $a = b = 1$. Chúng bảo toàn $x^d + y^d = z^d$, và $(a x)^d = x^d$, nên $(x^d : z^d)$ là hằng trên các quỹ đạo.
2. Một điểm với $xyz \ne 0$ có nhóm con ổn định tầm thường, vì $(a x : b y : z) = (x : y : z)$ cho $a = b = 1$. Các $d$ điểm với $x = 0$ có nhóm con ổn định $\{ (a, 1) \}$, các $d$ điểm với $y = 0$ có $\{ (1, b) \}$, và các $d$ điểm $(1 : \eta : 0)$ với $\eta^d = -1$ có $\{ (a, a) \}$. Mỗi tập là một quỹ đạo. Một giá trị tổng quát $(s : 1)$ của $(x^d : z^d)$ có phía trên nó $d^2$ điểm với $x^d = s$, $y^d = 1 - s$, tạo thành một quỹ đạo. Vậy ánh xạ $C_d / G \to \mathbb{P}^1$ có bậc $1$, và $h = 0$ theo @exr:brc-degree-one. Ký hiệu là $(0; d, d, d)$.
3. Ta có $2g - 2 = d^2 (-2 + 3 (1 - 1/d)) = d^2 - 3d$, nên $g = (d^2 - 3d + 2)/2 = (d - 1)(d - 2)/2$.
:::

::: solution exr:brc-cubic-monodromy
1. Đạo hàm $f'(z) = 3 z^2 - 3$ triệt tiêu tại $\pm 1$, với $e = 2$, và $f(1) = -2$, $f(-1) = 2$. Tại $\infty$, cực điểm có cấp $3$. Các điểm rẽ nhánh là $2$, $-2$ và $\infty$.
2. Đánh số thớ phía trên $0$ là $1 = -\sqrt{3}$, $2 = 0$, $3 = \sqrt{3}$. Phía trên mỗi điểm $\pm 2$ có một điểm với $e = 2$ và một điểm với $e = 1$, nên đơn đạo địa phương là một chuyển vị. Khi $w$ chạy dọc $[0, 2]$, các nghiệm thực của $z^3 - 3z = w$ ở hai bên điểm cực đại địa phương $z = -1$ gặp nhau tại đó, nên các nghiệm $1$ và $2$ đổi chỗ cho nhau và $\sigma_1 = (1 \, 2)$. Tương tự, $\sigma_2 = (2 \, 3)$ quanh $-2$. Với các đường đóng quanh $2$ rồi quanh $-2$ theo thứ tự ngược chiều kim đồng hồ, $\sigma_1 \sigma_2 = (1 \, 3 \, 2)$, nên $\sigma_\infty = (1 \, 2 \, 3)$, một chu trình độ dài $3$ như phần 1 của @prop:brc-monodromy-product đòi hỏi.
:::

::: solution exr:brc-wp-prime
1. Hàm $\wp'$ có một cực điểm trong một hình bình hành chu kỳ, cấp $3$ tại $0$, nên $\deg \wp' = 3$ và $e_0 = 3$.
2. Công thức @eq:brc-riemann-hurwitz cho $0 = 3 (-2) + 2 + R$, nên các điểm khác đóng góp $R = 4$. Tại một điểm $p \ne 0$, trong bản đồ $z$, bội của $\wp'$ lớn hơn cấp không điểm của $\wp''$ tại $p$ đúng một đơn vị. Hàm $\wp''$ có một cực điểm, cấp $4$, nên nó có $4$ không điểm tính cả cấp (@thm:ell-zeros-poles), đúng như phép đếm đòi hỏi.
:::

::: solution exr:brc-equal-genus
1. Công thức cho $(1 - n)(2g - 2) = \sum_p (e_p - 1) \ge 0$. Với $2g - 2 > 0$, điều này buộc $n = 1$, nên $f$ là song chỉnh hình theo @exr:brc-degree-one.
2. Với $g = 1$, công thức trở thành $0 = 0 + \sum_p (e_p - 1)$, nên mọi $e_p = 1$.
3. Ánh xạ $z \mapsto z^2$ trên $\mathbb{P}^1$.
:::

::: solution exr:brc-cells
1. Tập $Y'$ nằm trong $Y \setminus B$, và thu hẹp của một phép phủ lên nghịch ảnh của một không gian con là một phép phủ. Theo @prop:brc-covering-off-branch, nó có $n$ lá.
2. Lấy một cấu trúc CW trên $Y$ trong đó các đường tròn $\partial D_b$ là các phức con và mỗi $D_b$ là một ô $2$ chiều. Bỏ đi các đĩa mở là bỏ đi $|B|$ ô có số chiều $2$, nên $\chi(Y') = \chi(Y) - |B| = 2 - 2h - |B|$. Theo @eq:brc-over-disc, $f^{-1}(D_b)$ là hợp rời của các đĩa đóng, mỗi đĩa ứng với một điểm phía trên $b$. Vậy $X'$ là $X$ bỏ đi $|f^{-1}(B)|$ đĩa mở, và $\chi(X') = 2 - 2g - |f^{-1}(B)|$.
3. Theo @prop:cell-covering-euler, $\chi(X') = n \chi(Y')$. Theo @exr:brc-fibre-count, $|f^{-1}(B)| = n |B| - \sum_p (e_p - 1)$. Thay vào, ta được $2 - 2g - n |B| + \sum_p (e_p - 1) = n (2 - 2h) - n |B|$, đây chính là @eq:brc-riemann-hurwitz.
:::

::: solution exr:brc-plane-curve
1. Đường cong $C$ không phải là toàn bộ $\mathbb{P}^2$, nên có một điểm $O \notin C$; chuyển nó tới $(0 : 1 : 0)$. Ánh xạ $\pi$ có hữu hạn điểm rẽ nhánh, nên một phép đổi tuyến tính của $(x, z)$, phép này giữ cố định $O$, chuyển một giá trị không phải là điểm rẽ nhánh tới $(1 : 0)$.
2. Các đa thức $F_y$ và $z^{d-1}$ thuần nhất cùng bậc $d - 1$, nên thương của chúng là một hàm phân hình được xác định tốt trên $C$. Một điểm của $C$ với $z = 0$ không phải là $O$, nên nó có $x \ne 0$ và nằm phía trên $(1 : 0)$; nó là $(1 : t : 0)$ với $t$ là một nghiệm đơn của $F(1, t, 0)$, nên $F_y(1, t, 0) \ne 0$. Vì $\pi$ không phân nhánh tại đó, $z / x$ là một bản đồ có không điểm đơn, và $G$ có một cực điểm cấp $d - 1$.
3. Tại chỗ $z \ne 0$, đặt $z = 1$; khi đó $G = f_y$, và @eq:brc-polar cho cấp $e_p - 1$.
4. Với $d = 1$, $G$ là một hằng số khác không, không có không điểm hay cực điểm nào. Với $d \ge 2$, $G \colon C \to \mathbb{P}^1$ khác hằng, vì nó có cực điểm. Theo @thm:brc-degree, các bội phía trên $0$ và phía trên $\infty$ đều có tổng bằng $\deg G$, và chúng là cấp của các không điểm và của các cực điểm.
:::

::: solution exr:brc-genus-two
1. Cho $\varphi$ có cấp nguyên tố $p$ và $r$ điểm bất động. Mỗi điểm bất động có nhóm con ổn định $\langle \varphi \rangle$, nên @eq:brc-quotient-rh trở thành $2 = 2p(h - 1) + r(p - 1)$. Vì $h \ge 0$, ta có $r(p - 1) \le 2 + 2p$, và $r \le 2 + 4/(p - 1) \le 6$.
2. Ta có $(e^{\pi i / 4} y)^2 = i y^2 = i x (x^4 - 1) = (i x)((i x)^4 - 1)$, nên $\varphi$ bảo toàn đường cong afin. Nó mở rộng tới điểm duy nhất $\infty_X$, và giữ cố định điểm đó, theo @thm:laur-riemann-removable trong bản đồ tại đó. Vì $\varphi^k (x, y) = (i^k x, e^{k \pi i / 4} y)$, cấp của nó là $8$ và $\varphi^4 (x, y) = (x, -y) = \iota (x, y)$.
3. Các điểm $(0, 0)$ và $\infty_X$ được $\varphi$ giữ cố định, với nhóm con ổn định cấp $8$. Bốn điểm $(a, 0)$ với $a^4 = 1$ tạo thành một quỹ đạo, với nhóm con ổn định $\langle \iota \rangle$ cấp $2$. Không có điểm nào khác được giữ cố định bởi $\varphi^2 (x, y) = (-x, i y)$ hoặc bởi $\iota$. Ký hiệu là $(0; 8, 8, 2)$, và $2 = 8 (-2 + \frac{7}{8} + \frac{7}{8} + \frac{1}{2})$.
:::

::: solution exr:brc-hurwitz-next
Đi theo chứng minh của @thm:brc-hurwitz-bound. Mọi trường hợp trừ $h = 0$, $r = 3$, $m_1 = 2$, $m_2 = 3$ đều cho $A \ge 1/20$. Trong trường hợp đó, $m_3 \ge 8$ trừ khi ký hiệu là $(0; 2, 3, 7)$, và khi đó $A = 1/6 - 1/m_3 \ge 1/24$. Vậy $|G| = (2g - 2)/A < 84 (g - 1)$ kéo theo $|G| \le 48 (g - 1)$, với dấu bằng chỉ khi ký hiệu là $(0; 2, 3, 8)$. Giá trị $A = 1/20$ chỉ đến từ $(0; 2, 4, 5)$, vì $1/6 - 1/m_3 = 1/20$ không có nghiệm nguyên; điều này cho $|G| = 40 (g - 1)$.
:::

::: solution exr:brc-hurwitz1891
1. Một đơn đạo địa phương tại một điểm rẽ nhánh khác $1$, nên trong $S_2$ nó là $(1 \, 2)$. Tích $(1 \, 2)^{|B|}$ bằng $1$ khi và chỉ khi $|B|$ chẵn, và khi đó danh sách là bắc cầu nếu $B$ khác rỗng. Phép liên hợp trong $S_2$ là tầm thường, nên phép phủ là duy nhất. Giống của nó là $|B|/2 - 1$.
2. Chọn $\tau_1, \tau_2, \tau_3$ trong số $3$ chuyển vị theo $27$ cách. Khi đó $\tau_4 = (\tau_1 \tau_2 \tau_3)^{-1}$ là hoán vị lẻ, nên nó là một chuyển vị. Danh sách là bắc cầu trừ khi cả bốn chuyển vị bằng nhau, điều này xảy ra ở $3$ danh sách, nên có $24$ danh sách bắc cầu. Chúng sinh ra $S_3$, mà tâm hóa tử của nó trong $S_3$ là tầm thường, nên $S_3$ tác động tự do trên chúng bằng phép liên hợp, và có $24 / 6 = 4$ lớp, tức là $4$ phép phủ.
3. Ta có $2g - 2 = 3 (-2) + 4 = -2$, nên $g = 0$.
:::

::: solution exr:brc-macbeath1965
1. Trong abel hóa, $a^2 = b^3 = 1$ và $(ab)^7 = a^7 b^7 = ab = 1$. Vậy $b = a^{-1}$ có cấp chia hết cả $2$ và $3$, do đó $a = b = 1$, và $G = [G, G]$.
2. Nếu $a = 1$ hoặc $b = 1$ hoặc $ab = 1$, các hệ thức làm cho $G$ là cyclic, và một nhóm cyclic bằng nhóm con hoán tử của nó thì tầm thường. Vậy $a$, $b$ và $(ab)^{-1}$ có cấp $2$, $3$ và $7$, chúng sinh ra $G$, và tích của chúng bằng $1$. Mục 2.6 cho một mặt trên đó $G$ tác động, và @eq:brc-regular-genus cho $2g - 2 = |G| (-2 + \frac{1}{2} + \frac{2}{3} + \frac{6}{7}) = |G| / 42$, nên $g = 1 + |G|/84$.
3. Ta có $g = 1 + 504/84 = 7$.
:::

::: solution exr:brc-compute
Với $y^2 = x^5 - 1$, chương trình tìm được chuyển vị $(1 \, 2)$ tại mỗi căn bậc năm của đơn vị và tại $\infty$. Tích $(1 \, 2)^6$ bằng $1$, $R = 6$ và $g = 1 + 2(0 - 1) + 3 = 2$. Với $x^4 + y^4 = 1$, với $y = (1 - x^4)^{1/4}$, chương trình tìm được chu trình độ dài $4$ là $j \mapsto j + 1$ tại mỗi nghiệm của $x^4 = 1$, và ánh xạ đồng nhất tại $\infty$, nơi bốn giá trị $y \approx e^{\pi i (2k + 1)/4} x$ không gặp nhau. Tích của bốn phép dịch là $j \mapsto j + 4$, tức là ánh xạ đồng nhất. Vậy $R = 4 \cdot 3 = 12$ và $g = 1 + 4(0 - 1) + 6 = 3$.
:::

::: solution exr:brc-lean-klein
Cả hai vế đều bằng $4$, và `norm_num` tính được chúng.

```lean
import Mathlib.Tactic.NormNum

example : (2 * 3 - 2 : ℤ) = 168 * (-2) + 84 * 1 + 56 * 2 + 24 * 6 := by
  norm_num
```
:::
