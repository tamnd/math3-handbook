---
title: Lời giải
source: content/T4-elliptic-curves/02-group-law/solutions.md
source_hash: "d640f81c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:glaw-group
1. Đường thẳng $x = 0$ qua chúng có điểm thứ ba là $O$, nên tổng là $O * O = O$. 2. Đường thẳng $y = x + 1$ đi qua $P = (2, 3)$, $2P = (0, 1)$ và $3P = (-1, 0)$. Vậy $P + 2P = O * 3P = -3P$. 3. Nó là ảnh đối xứng của chính nó, nên nó là nghịch đảo của chính nó, và nó không phải $O$.
:::

::: answer chk:glaw-formulas
1. Hệ số góc là $\lambda = (0 - 3)/(-1 - 2) = 1$. Khi đó $x_3 = 1 - 2 - (-1) = 0$ và $y_3 = -(1 \cdot (0 - 2) + 3) = -1$. Vậy $(2, 3) + (-1, 0) = (0, -1)$, chính là $P + 3P = 4P$ trong bảng của @fig:glaw-e1-table. 2. Ở đây $-(x, y) = (x, -y - 1)$. Vậy $-(1, 0) = (1, -1)$ và $-(-1, -1) = (-1, 0)$. 3. Một điểm cấp 2 bằng nghịch đảo của chính nó: $y_1 = -y_1 - a_1x_1 - a_3$, tức là $2y_1 + a_1x_1 + a_3 = 0$.
:::

::: answer chk:glaw-associativity
1. Áp dụng $O * {\cdot}$ cho cả hai vế. Vì $A + B = O * (A * B)$, vế trái trở thành $(P + Q) + R$ và vế phải trở thành $P + (Q + R)$. 2. Đường thẳng $\ell_2$ chứa $P + Q$, $R$ và $X$; đường thẳng $m_3$ chứa $P$, $Q + R$ và $Y$. Sau chứng minh, $X = Y$ nằm trên cả hai. 3. Cả chín điểm đều nằm trên $E$, và một đường thẳng không phải là một thành phần của $E$ cắt nó tại nhiều nhất ba điểm theo @lem:glaw-line-divides.
:::

::: answer chk:glaw-weierstrass
1. Phương trình là $[1, 0, 1, 0, 0]$. Vậy $b_2 = 1 + 0 = 1$, $b_4 = 0 + 1 \cdot 1 = 1$ và $b_6 = 1 + 0 = 1$. 2. Không. Biệt thức của nó là $-432 = -16 \cdot 27$, bằng 0 trong $\mathbb{F}_3$. Quả thật $x^3 + 1 = (x + 1)^3$ trong đặc số 3. 3. Với $x$ có trọng số 2 và $y$ có trọng số 3, mọi số hạng đều có trọng số 6. Hệ số $a_5$ sẽ nhân với một đơn thức có trọng số 1, và không có đơn thức nào như vậy.
:::

::: answer chk:glaw-j-invariant
1. Phương trình có $a = 0$, nên $c_4 = 0$ và $j = 0$. 2. Phép co giãn $[\tfrac12, 0, 0, 0]$, tức là $x = x'/4$ và $y = y'/8$. Nó cho $y'^2 = x'^3 + 64$. 3. Với $u$ thực, số $u^6 = (u^3)^2$ lớn hơn hoặc bằng 0. Trong $\mathbb{C}$ mọi số đều có sáu căn bậc sáu.
:::

::: answer chk:glaw-nagell
1. Đạo hàm của $F$ theo $z$ tại $P = [0 : 1 : 0]$ là $d$, và hai đạo hàm còn lại bằng 0 tại đó. Điểm này không kỳ dị, nên $d \neq 0$. 2. Với $k = 9$, $X = 12 \cdot 9/3 = 36$ và $Y = 36 \cdot 9 \cdot 1/3 = 108$. Vậy $(2, 1)$ đi tới $(36, 108)$. 3. Nó đưa $Y$ thành $-Y$ và giữ nguyên $X$. Trên mô hình, nó là ánh xạ $P \mapsto -P$.
:::

::: answer chk:glaw-fields
1. Một. Biệt thức của nó là $-432 < 0$, nên $x^3 + 1$ có một nghiệm thực, là $-1$. 2. $P + 8P = 9P = O$, vì $P$ có cấp 9. 3. Mỗi giá trị trong $p$ giá trị của $x$ cho nhiều nhất hai giá trị của $y$, và $O$ thêm một điểm.
:::

## Bài tập

::: solution exr:glaw-double-three-five
Ở đây $\lambda = 27/10$. Khi đó $x_3 = \lambda^2 - 2x_1 = 729/100 - 6 = 129/100$, và
$$ y_3 = -\left( \lambda(x_3 - x_1) + y_1 \right) = -\left( \frac{27}{10} \cdot \left( -\frac{171}{100} \right) + 5 \right) = -\frac{383}{1000} . $$
Vậy $2P = (129/100, -383/1000)$. Điểm này nằm trên đường cong: $(129/100)^3 - 2 = 146689/10^6 = (383/1000)^2$.
:::

::: solution exr:glaw-37a-inverse
Ở đây $a_1 = 0$ và $a_3 = 1$, nên $-(x, y) = (x, -y - 1)$, và $-(2, -3) = (2, 2)$. Cả hai điểm đều cho $y^2 + y = 6 = x^3 - x$.
:::

::: solution exr:glaw-delta-32a
Phương trình là $[0, 0, 0, -1, 0]$. Vậy $b_2 = 0$, $b_4 = -2$, $b_6 = 0$ và $b_8 = -1$. Khi đó $c_4 = 0 - 24(-2) = 48$, $c_6 = 0$, và $\Delta = -8(-2)^3 = 64$. Ngoài ra $j = 48^3/64 = 110592/64 = 1728$. Vì $\Delta = 64 > 0$, đa thức bậc ba $x^3 - x$ có ba nghiệm thực $-1, 0, 1$, nên $E(\mathbb{R})$ có hai thành phần: một ôvan trên $[-1, 0]$ và một nhánh không bị chặn trên $[1, \infty)$.
:::

::: solution exr:glaw-collinear-sum
Nếu $P$, $Q$, $R$ nằm trên một đường thẳng thì $R = P * Q$, nên $P + Q = O * R = -R$ và $P + Q + R = O$. Ngược lại, nếu $P + Q + R = O$ thì $R = -(P + Q) = O * (O * (P * Q))$. Vì $O * (O * S) = S$, điều này là $R = P * Q$. Nói riêng, $P * Q = -(P + Q)$.
:::

::: solution exr:glaw-lean-delta
Tập simp khai triển `Δ` theo các $a_i$, và `norm_num` tính kết quả.

```lean
import Mathlib.AlgebraicGeometry.EllipticCurve.Weierstrass

/-- The curve y^2 = x^3 - x over the rationals. -/
def E32 : WeierstrassCurve ℚ := { a₁ := 0, a₂ := 0, a₃ := 0, a₄ := -1, a₆ := 0 }

example : E32.Δ = 64 := by
  norm_num [E32, WeierstrassCurve.Δ, WeierstrassCurve.b₂, WeierstrassCurve.b₄,
    WeierstrassCurve.b₆, WeierstrassCurve.b₈]
```
:::

::: solution exr:glaw-37a-multiples
Ở đây $a_3 = 1$, $a_4 = -1$ và các hệ số còn lại bằng 0. Với $4P = 3P + P$, dây cung qua $(-1, -1)$ và $(0, 0)$ là $y = x$, với $\lambda = 1$ và $\nu = 0$. Vậy $x_3 = 1 + 1 - 0 = 2$ và $y_3 = -2 - 0 - 1 = -3$, và $4P = (2, -3)$. Với $5P$, dây cung qua $(2, -3)$ và $(0, 0)$ là $y = -\tfrac32 x$. Vậy $x_3 = \tfrac94 - 2 = \tfrac14$ và $y_3 = \tfrac32 \cdot \tfrac14 - 1 = -\tfrac58$, và $5P = (\tfrac14, -\tfrac58)$. Với $6P$, dây cung qua $(\tfrac14, -\tfrac58)$ và $(0, 0)$ là $y = -\tfrac52 x$. Vậy $x_3 = \tfrac{25}{4} - \tfrac14 = 6$ và $y_3 = \tfrac52 \cdot 6 - 1 = 14$, và $6P = (6, 14)$.
:::

::: solution exr:glaw-xy-weierstrass
Ở đây $b_2 = 1$, $b_4 = 0$, $b_6 = -4$ và $b_8 = -1$, và với $\eta = 2y + x$ đường cong là $\eta^2 = 4x^3 + x^2 - 4$. Khi đó $c_4 = 1$ và $c_6 = 863$, và phép thế $x = (X - 3)/36$, $\eta = Y/108$ cho
$$ Y^2 = X^3 - 27X - 46602 . $$
Biệt thức của phương trình ban đầu là $\Delta = -1 \cdot (-1) - 27 \cdot 16 = -431$, và $j = c_4^3/\Delta = -1/431$. Với phương trình mới, $-16(4 \cdot (-27)^3 + 27 \cdot 46602^2) = -938193186816 = 6^{12} \cdot (-431)$. Phép đổi biến có $u = 1/6$, nên đây là $u^{-12}\Delta$, đúng như @prop:glaw-delta-scale nói.
:::

::: solution exr:glaw-j-zero-f7
Theo @alg:glaw-short-form mọi đường cong đều có dạng rút gọn, và $j = 0$ nghĩa là $a = 0$, với $b \neq 0$. Một phép đổi biến giữa các dạng rút gọn là một phép co giãn, với $b' = u^{-6}b = b$, vì $u^6 = 1$ trong $\mathbb{F}_7^\times$. Vậy sáu đường cong $y^2 = x^3 + b$ đôi một không đẳng cấu. Số điểm của chúng là 12, 9, 13, 3, 7 và 4.
:::

::: solution exr:glaw-order-f5
Các bội được liệt kê trong @sec:glaw-fields: $P = (0, 1)$, $2P = (4, 2)$, $3P = (2, 1)$, $4P = (3, 4)$, $5P = (3, 1)$, $6P = (2, 4)$, $7P = (4, 3)$, $8P = (0, 4)$ và $9P = O$. Điểm $(2, 1) = 3P$ có cấp $9/\gcd(3, 9) = 3$, và $(3, 4) = 4P$ có cấp $9/\gcd(4, 9) = 9$.
:::

::: solution exr:glaw-flex-order-three
Theo @exr:glaw-collinear-sum, $P * P = -2P$. Điểm $P$ là một điểm uốn khi và chỉ khi tiếp tuyến tại $P$ chỉ gặp $E$ tại $P$, tức là khi $P * P = P$. Điều này nghĩa là $-2P = P$, hay $3P = O$. Trên $y^2 = x^3 + 1$, các điểm cấp 3 trong nhóm $\mathbb{Z}/6\mathbb{Z}$ của @prop:glaw-e1-z6 là $2P = (0, 1)$ và $4P = (0, -1)$. Tiếp tuyến tại đó là $y = \pm 1$, cắt đường cong tại nơi $x^3 = 0$, ba lần. Điểm $O$ luôn là một điểm uốn, nên các điểm uốn hữu tỉ là $O$, $(0, 1)$ và $(0, -1)$.
:::

::: solution exr:glaw-sum-cubes-26
Với $k = 26$, điểm $(3, -1)$ đi tới $X = 12 \cdot 26/2 = 156$ và $Y = 36 \cdot 26 \cdot 4/2 = 1872$, trên $Y^2 = X^3 - 292032$. Hệ số góc của tiếp tuyến tại đó là $39/2$, nên $2P = (273/4, -1287/8)$. Ánh xạ ngược cho
$$ u = \frac{936 - 1287/8}{6 \cdot 273/4} = \frac{53}{28} , \qquad v = \frac{936 + 1287/8}{6 \cdot 273/4} = \frac{75}{28} . $$
Quả thật $53^3 + 75^3 = 148877 + 421875 = 570752 = 26 \cdot 28^3$. Vậy $26 = (53/28)^3 + (75/28)^3$.
:::

::: solution exr:glaw-assoc-thousand
Phép thử `TestAssociativityThousand` trong `examples/T4/ellcurve/ellcurve_test.go` làm việc này với một hạt giống cố định. Cả 1000 bộ ba đều đạt. Tọa độ $x$ của $30P$, tổng lớn nhất, có 528 chữ số trên gạch phân số và 526 chữ số dưới. Phép thử kiểm tra mã, không kiểm tra luật nhóm (@pit:glaw-assoc-numbers).
:::

::: solution exr:glaw-cayley-bacharach-distinct
(a) Nếu một đường thẳng $L = 0$ chứa bốn trong số các điểm thì $F_1$ và $F_2$ sẽ triệt tiêu tại bốn điểm của nó. Theo @lem:glaw-line-divides với $d = 3$, dạng $L$ sẽ chia hết cả hai, tức là một nhân tử chung.

(b) Cho $Q$ là một cônic qua bảy trong số các điểm. Nếu $Q$ là tích của hai đường thẳng trên $K$ thì một trong hai đường chứa bốn trong số các điểm, trái với (a). Hai đường thẳng liên hợp trên $\bar K$ có chung nhiều nhất một $K$-điểm. Vậy $Q$ bất khả quy trên $\bar K$, và vì $2 \neq 0$ nên ma trận đối xứng của nó khả nghịch. Trên $\bar K$, @prop:cubc-bezout-conic cho thấy nó cắt một đường bậc ba không có thành phần chung tại nhiều nhất sáu điểm. Vậy $Q$ chia hết $F_1$ và $F_2$, tức là một nhân tử chung.

(c) Các dạng $F_1$ và $F_2$ không phải là bội của nhau, vì chúng không có nhân tử chung. Cùng với (a) và (b), các giả thiết của @thm:glaw-cayley-bacharach được thỏa mãn, với mọi thứ tự của chín điểm.
:::

::: solution exr:glaw-delta-scale
(a) Phép tịnh tiến, rồi phép trượt, rồi phép co giãn hợp thành $x = u^2x' + r$, $y = u^3y' + su^2x' + t$.

(b) Dưới phép co giãn, @eq:glaw-change-a cho $a_i' = u^{-i}a_i$, và do đó $b_i' = u^{-i}b_i$, vì $b_i$ có trọng số $i$. Dưới phép trượt, khai triển trực tiếp cho $b_i' = b_i$. Dưới phép tịnh tiến, $b_2' = b_2 + 12r$, $b_4' = b_4 + rb_2 + 6r^2$, $b_6' = b_6 + 2rb_4 + r^2b_2 + 4r^3$, và $b_8' = b_8 + 3rb_6 + 3r^2b_4 + r^3b_2 + 3r^4$.

(c) Phép co giãn nhân $c_4$, $c_6$ và $\Delta$ với $u^{-4}$, $u^{-6}$ và $u^{-12}$, theo trọng số. Phép trượt không thay đổi gì. Với phép tịnh tiến, thế vào $c_4 = b_2^2 - 24b_4$:
$$ (b_2 + 12r)^2 - 24(b_4 + rb_2 + 6r^2) = b_2^2 - 24b_4 . $$
Cùng phép thế đó trong $c_6$ và trong @eq:glaw-delta cho $c_6' = c_6$ và $\Delta' = \Delta$. Đây là các đồng nhất thức với hệ số nguyên, nên chúng đúng trên mọi trường.
:::

::: solution exr:glaw-j-classifies
Các bất biến j bằng nhau cho $a^3b'^2 = a'^3b^2$, như trong chứng minh của @thm:glaw-j-classifies. Vì $K$ đóng đại số nên có $u$ với $u^4 = a/a'$. Khi đó
$$ (u^6)^2 = u^{12} = \frac{a^3}{a'^3} = \frac{b^2}{b'^2} , $$
nên $u^6 = \pm b/b'$. Nếu dấu là $-$, thay $u$ bằng $iu$, trong đó $i^2 = -1$. Phép thay này giữ nguyên $u^4$ và đổi dấu $u^6$. Bây giờ $a' = u^{-4}a$ và $b' = u^{-6}b$, nên phép co giãn $[u, 0, 0, 0]$ đưa đường cong thứ nhất thành đường cong thứ hai, theo @eq:glaw-short-scaling.

Trên $\mathbb{Q}$ lấy $y^2 = x^3 + x + 1$ và $y^2 = x^3 + 4x + 8$. Cả hai đều có $4a^3/(4a^3 + 27b^2) = 4/31$, nên có cùng $j$. Một đẳng cấu trên $\mathbb{Q}$ sẽ là một phép co giãn với $u^4 = 1/4$ và $u^6 = 1/8$, nên $u^2 = \tfrac12$. Không số hữu tỉ nào có bình phương bằng $\tfrac12$.
:::

::: solution exr:glaw-real-circles
(a) Lấy liên hợp các chuỗi cho thấy $\bar\Lambda$ có các bất biến thực $g_2$ và $g_3$. Hai lưới có cùng $j$, nên $\bar\Lambda = c\Lambda$ với một $c \neq 0$ nào đó, theo @thm:ell-uniformization và @prop:ell-similar-lattices. Theo @eq:ell-scaling, $c^4 = 1$ nếu $g_2 \neq 0$ và $c^6 = 1$ nếu $g_3 \neq 0$. Nếu $g_2g_3 \neq 0$ thì $c = \pm 1$. Nếu $g_3 = 0$ hoặc $g_2 = 0$ thì $\Lambda$ đồng dạng với $\Lambda_i$ hoặc $\Lambda_\rho$, là lưới bất biến dưới các căn bậc bốn hoặc bậc sáu của đơn vị. Trong mọi trường hợp $c\Lambda = \Lambda$, nên $\bar\Lambda = \Lambda$.

(b) Từ các chuỗi, $\Phi(\bar z) = \overline{\Phi(z)}$. Vậy $\Phi(z)$ thực khi và chỉ khi $\Phi(\bar z) = \Phi(z)$, tức là khi $\bar z - z \in \Lambda$.

(c) Cho $\omega_1 > 0$ sinh $\Lambda \cap \mathbb{R}$ và $i\omega_2$ với $\omega_2 > 0$ sinh $\Lambda \cap i\mathbb{R}$. Vì $2\omega = (\omega + \bar\omega) + (\omega - \bar\omega)$, hoặc $\Lambda = \mathbb{Z}\omega_1 + \mathbb{Z}i\omega_2$, trường hợp hình chữ nhật, hoặc $\Lambda$ còn chứa $(\omega_1 + i\omega_2)/2$. Điều kiện $\bar z - z = -2i \operatorname{Im} z \in \Lambda$ nghĩa là $\operatorname{Im} z \in \tfrac{\omega_2}{2}\mathbb{Z}$. Trong trường hợp hình chữ nhật, các nghiệm theo modulo $\Lambda$ là hai đường tròn $\mathbb{R}/\mathbb{Z}\omega_1$ và $\tfrac{i\omega_2}{2} + \mathbb{R}/\mathbb{Z}\omega_1$, và nhóm là $\mathbb{R}/\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$. Trong trường hợp kia, $\tfrac{i\omega_2}{2} \equiv -\tfrac{\omega_1}{2}$ theo modulo $\Lambda$, nên đường tròn thứ hai chính là đường tròn thứ nhất, và nhóm là $\mathbb{R}/\mathbb{Z}$.

(d) Nhóm $\mathbb{R}/\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$ có ba phần tử cấp 2 còn $\mathbb{R}/\mathbb{Z}$ có một. Số điểm thực $(e, 0)$ cấp 2 là ba khi $\Delta > 0$ và là một khi $\Delta < 0$.
:::

::: solution exr:glaw-poincare
(a) và (b) Với mọi $A$ và $B$, @exr:glaw-collinear-sum cho $A * B = -(A + B)$. Vậy
$$ P \oplus Q = T * (P * Q) = -\big( T - (P + Q) \big) = P + Q - T . $$
Song ánh $\varphi(P) = P - T$ thỏa mãn $\varphi(P \oplus Q) = \varphi(P) + \varphi(Q)$, nên $\oplus$ là một luật nhóm với phần tử không $T$ và $\varphi$ là một đẳng cấu.

(c) Các nhóm $(E(\mathbb{Q}), \oplus)$ và $(E(\mathbb{Q}), +)$ đẳng cấu, nên chúng có cùng cấu trúc và cần cùng số phần tử sinh.
:::

::: solution exr:glaw-nagell
(a) Điểm thứ ba $Q$ của tiếp tuyến tại $P$ là hữu tỉ theo sự kiện 2 của @sec:glaw-group, và $Q \neq P$ vì $P$ không phải là điểm uốn.

(b) Với $Q = [0 : 1 : 0]$, hệ số của $y^3$ là $F(0, 1, 0) = 0$, nên $F = y^2L + yM + N$ với $L$, $M$, $N$ là các dạng theo $x$ và $z$ có bậc 1, 2 và 3.

(c) Khai triển, $(2Ly + M)^2 = 4L^2y^2 + 4LMy + M^2 = 4L(F - N) + M^2$. Vậy $4LF = (2Ly + M)^2 - G$ với $G = M^2 - 4LN$. Các đường thẳng qua $Q$ là $\beta x = \alpha z$, và hai điểm còn lại của một đường thẳng như vậy trùng nhau khi và chỉ khi biệt thức $G(\alpha, \beta)$ triệt tiêu. Đường thẳng qua $Q$ và $P$ là tiếp tuyến tại $P$, nên $G$ triệt tiêu tại đó. Nghiệm này là nghiệm đơn. Lấy $P$ trong bản đồ $z = 1$ và đặt $f = F(x, y, 1)$. Tại $P$, $f = 0$ và $f_y = 2Ly + M = 0$, nên lấy đạo hàm $4Lf = (2Ly + M)^2 - G$ theo $x$ ta được $4Lf_x = -G_x$. Ở đây $f_x \neq 0$ vì $P$ không kỳ dị, và $L \neq 0$ tại $P$, vì nếu không thì tiếp tuyến tại $Q$, là $L = 0$, cũng sẽ là tiếp tuyến tại $P$. Vậy $G_x \neq 0$ tại $P$.

(d) Viết $g(x) = g_1(x - r) + g_2(x - r)^2 + g_3(x - r)^3 + g_4(x - r)^4$, với $g_1 = g'(r) \neq 0$. Đặt $x = r + 1/t$ và $w = \eta t^2$. Khi đó
$$ w^2 = g_1t^3 + g_2t^2 + g_3t + g_4 . $$
Nhân với $g_1^2$ và đặt $W = g_1t$, $V = g_1w$:
$$ V^2 = W^3 + g_2W^2 + g_1g_3W + g_1^2g_4 , $$
một phương trình Weierstrass. Nghiệm $x = r$ đi tới $t = \infty$, chính là điểm $O$.
:::
