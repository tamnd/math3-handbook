---
title: Lời giải
source: content/T4-elliptic-curves/01-plane-cubics/solutions.md
source_hash: "56e0cb8b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cubc-examples
1. Với $t = 3$, $x = (1 - 9)/(1 + 9) = -4/5$ và $y = 3(-4/5 + 1) = 3/5$. Điểm đó là $(-4/5, 3/5)$.
2. Đường thẳng là $y = x + 1$, và $x^3 + 1 - (x + 1)^2 = x^3 - x^2 - 2x = x(x - 2)(x + 1)$. Điểm thứ ba là $(-1, 0)$.
3. Ba nghiệm của $x^3 + (a - m^2)x^2 + \cdots$ có tổng bằng $m^2 - a$, nên $x_3 = m^2 - a - x_1 - x_2$.
:::

::: answer chk:cubc-projective
1. $[2 : 4 : 6] = [1 : 2 : 3] = [1/3 : 2/3 : 1]$. Điểm $[-1 : -2 : 3]$ thì khác, vì một nhân tử $-1$ sẽ cho tọa độ cuối cùng là $-3$.
2. Ở đây $a = 2$ và $b = -3$, nên điểm ở vô cực là $[b : -a : 0] = [-3 : -2 : 0] = [3 : 2 : 0]$. Các đường thẳng $X - Y = 0$ và $X - Y + Z = 0$ gặp nhau tại nơi $Z = 0$ và $X = Y$, tức là tại $[1 : 1 : 0]$.
3. $Y^2Z = X^3 - XZ^2$. Tại $Z = 0$ phương trình cho $X^3 = 0$, nên điểm ở vô cực duy nhất là $O = [0 : 1 : 0]$.
:::

::: answer chk:cubc-intersection
1. $x^3 - x = x(x - 1)(x + 1)$ có ba nghiệm đơn, nên bội bằng 1 tại mỗi điểm $(0, 0)$, $(1, 0)$ và $(-1, 0)$.
2. $F = Y^2Z - X^3 - Z^3$ có $\nabla F = (-3X^2, 2YZ, Y^2 - 3Z^2)$, bằng $(-12, 6, 6)$ tại $(2, 3, 1)$. Tiếp tuyến là $-12X + 6Y + 6Z = 0$, tức là $y = 2x - 1$.
3. Với $f = y^2 + y - x^3 + x$, ta có $f_x = 1$ và $f_y = 1$ tại $(0, 0)$, nên tiếp tuyến là $y = -x$. Thay vào ta được $x^2 - x - x^3 + x = x^2(1 - x)$. Bội tại $(0, 0)$ bằng 2, nên đó không phải là điểm uốn, và tiếp tuyến cắt đường cong thêm một lần nữa tại $(1, -1)$.
:::

::: answer chk:cubc-singular
1. Ở đây $f(x) = x^3 - 3x + 2 = (x - 1)^2(x + 2)$. Một điểm kỳ dị có $y = 0$ và $f(x) = f'(x) = 0$, nên đó là $(1, 0)$. Với $x = 1 + u$, phương trình trở thành $y^2 = u^3 + 3u^2$, nên $f_2 = y^2 - 3u^2 = (y - \sqrt 3 u)(y + \sqrt 3 u)$. Điểm đó là một điểm nút, với các tiếp tuyến $y = \pm\sqrt 3 (x - 1)$.
2. $\Delta(x^3 - x) = 4$. Với $p$ lẻ, nó khác 0 trong $\mathbb{F}_p$, nên đường cong không kỳ dị theo @prop:cubc-weierstrass-smooth. Với $p = 2$, nó kỳ dị tại $(1, 0)$, theo @pit:cubc-char-two. Vậy chỉ có $p = 2$.
3. Trên $\mathbb{F}_2$, $f_y = 2y = 0$ và $f_x = -3x^2 = x^2$, nên $x = 0$. Khi đó $f = y^2 - 1 = 0$ cho $y = 1$. Điểm $(0, 1)$ là điểm kỳ dị.
:::

::: answer chk:cubc-chord-tangent
1. Hệ số góc là $(3 - 1)/(2 - 0) = 1$, nên $x_3 = 1 - 0 - 2 = -1$ và $y_3 = 1 + 1 \cdot (-1 - 0) = 0$. Vậy $(0, 1) * (2, 3) = (-1, 0)$, và $(0, 1) + (2, 3) = (-1, 0)$, chính là ảnh phản xạ của nó.
2. Tiếp tuyến tại $(0, 0)$ là đường thẳng đứng, vì tại đó $y = 0$, nên $(0, 0) + (0, 0) = O$. Đường thẳng qua $(1, 0)$ và $(-1, 0)$ là $y = 0$, với điểm thứ ba $(0, 0)$. Vậy $(1, 0) + (-1, 0) = O * (0, 0) = (0, 0)$.
3. Đường thẳng cắt đường cong hai lần tại $P$ và một lần tại $Q$, tổng cộng ba lần, nên điểm thứ ba sau $P$ và $Q$ là $P$.
:::

::: answer chk:cubc-rational
1. $t = y/x = 6/3 = 2$. Với $t = 3$, điểm là $(9 - 1, 27 - 3) = (8, 24)$; kiểm tra $24^2 = 576 = 512 + 64$.
2. $(-3)^3 - 36 \cdot (-3) = -27 + 108 = 81 = 9^2$. Ba số là $(9 - 36)/9 = -3$, $-36/9 = -4$ và $45/9 = 5$. Tam giác với các cạnh 3, 4, 5 có diện tích 6.
3. Với $\varphi = g/h$, mỗi giá trị $c$ chỉ đạt được tại hữu hạn nghiệm của đa thức khác không $g - ch$, và có vô hạn số hữu tỉ $t$ không phải là nghiệm của $h$.
:::

::: answer chk:cubc-link-g2
1. Các điểm là $[1 : 1 : 0]$, $[1 : 0 : 1]$ và $[0 : 1 : 1]$. Trong $\mathbb{F}_2^3$, $(1, 1, 0) + (1, 0, 1) = (0, 1, 1)$.
2. $Y^3 - XZ^2$ trở thành $s^3t^3 - s^2t^4 = s^2t^3(s - t)$. Các nghiệm $s = 0$, $t = 0$ và $s = t$ cho $[0 : 0 : 1]$, $[1 : 0 : 0]$ và $[1 : 1 : 1]$, với các bội $2 + 3 + 1 = 6$.
:::

## Bài tập

::: solution exr:cubc-third-point
Hệ số góc là $(1 - 0)/(0 - (-1)) = 1$, nên $x_3 = 1 - (-1) - 0 = 2$ và $y_3 = 0 + 1 \cdot (2 + 1) = 3$. Điểm thứ ba là $(2, 3)$, và $3^2 = 9 = 2^3 + 1$. Tổng là ảnh phản xạ của nó, $(-1, 0) + (0, 1) = (2, -3)$.
:::

::: solution exr:cubc-p2-f3
Chín điểm $[x : y : 1]$ và các điểm $[0 : 1 : 0]$, $[1 : 1 : 0]$, $[2 : 1 : 0]$ và $[1 : 0 : 0]$: tổng cộng mười ba điểm. Một đường thẳng có $3^2 - 1 = 8$ vectơ khác không, hai vectơ cho mỗi điểm, nên nó có 4 điểm. Các đường thẳng là các bộ $(a, b, c)$ khác không, sai khác một nhân tử, nên có 13 đường thẳng.
:::

::: solution exr:cubc-node-check
Không. Với $f = y^2 - x^3 - 3x^2$, ta có $f_x = -3x(x + 2)$ và $f_y = 2y$. Một điểm kỳ dị có $y = 0$ và $x \in \{0, -2\}$, và $f(-2, 0) = -4 \neq 0$. Vậy $(0, 0)$ là điểm kỳ dị duy nhất, và $f_2 = y^2 - 3x^2 = (y - \sqrt 3 x)(y + \sqrt 3 x)$ cho thấy đó là một điểm nút với các tiếp tuyến $y = \pm\sqrt 3 x$, không xác định trên $\mathbb{Q}$. Đường thẳng $y = tx$ cho $t^2x^2 = x^3 + 3x^2$, nên $x = t^2 - 3$ và $y = t^3 - 3t$.
:::

::: solution exr:cubc-homogenize
Nhân mỗi đơn thức với một lũy thừa của $Z$ để đạt bậc 3: $F = Y^2Z + YZ^2 - X^3 + XZ^2$. Tại $Z = 0$, $F = -X^3$, nên điểm ở vô cực duy nhất là $O = [0 : 1 : 0]$. Gradient là $\nabla F = (-3X^2 + Z^2,\ 2YZ + Z^2,\ Y^2 + 2YZ + 2XZ)$, bằng $(0, 0, 1)$ tại $O$. Vậy $O$ không kỳ dị, với tiếp tuyến $Z = 0$. Với $p = (0, 1, 0)$ và $q = (1, 0, 0)$, ta được $F(sp + tq) = F(t, s, 0) = -t^3$, nên $I_O(C, T) = 3$ và $O$ là một điểm uốn.
:::

::: solution exr:cubc-lean-point
Bổ đề biến mục tiêu thành $5^2 + 0 \cdot 3 \cdot 5 + 0 \cdot 5 = 3^3 + 0 \cdot 3^2 + 0 \cdot 3 + (-2)$, và `norm_num` kiểm tra $25 = 25$.

```lean
import Mathlib.AlgebraicGeometry.EllipticCurve.Affine.Basic

/-- The curve y^2 = x^3 - 2 over ℚ, with a₆ = -2. -/
def E : WeierstrassCurve ℚ := ⟨0, 0, 0, 0, -2⟩

example : E.toAffine.Equation 3 5 := by
  rw [WeierstrassCurve.Affine.equation_iff]
  simp only [E]
  norm_num
```
:::

::: solution exr:cubc-tangent-17
Hệ số góc là $3x^2/(2y) = 3/8$ tại $(-1, 4)$, nên tiếp tuyến là $y = 4 + 3(x + 1)/8$. Khi đó $x_3 = 9/64 + 2 = 137/64$ và $y_3 = 4 + \frac 38(137/64 + 1) = 4 + 603/512 = 2651/512$. Kiểm tra: $(2651/512)^2 = 7\,027\,801/262\,144$ và $(137/64)^3 + 17 = 2\,571\,353/262\,144 + 4\,456\,448/262\,144$, hai giá trị bằng nhau. Vậy $2 \cdot (-1, 4) = (137/64, -2651/512)$.
:::

::: solution exr:cubc-flexes-e2
Điểm $O$ là một điểm uốn, còn một điểm có $y_0 = 0$ thì không, vì tiếp tuyến thẳng đứng của nó đi qua $O$. Cho $y_0 \neq 0$ và $m = f'(x_0)/(2y_0)$. Khi đó $g(x) = f(x) - (y_0 + m(x - x_0))^2$ có $g(x_0) = g'(x_0) = 0$ và $g''(x_0) = f''(x_0) - 2m^2$. Vậy điểm đó là điểm uốn khi và chỉ khi $2f(x_0)f''(x_0) = f'(x_0)^2$. Với $f = x^3 + 1$, điều này là $12x(x^3 + 1) = 9x^4$, nên $3x(x^3 + 4) = 0$. Nghiệm $x = 0$ cho $(0, 1)$ và $(0, -1)$. Ba nghiệm của $x^3 = -4$ cho $y^2 = -3$, nên $y = \pm\sqrt{-3}$, tức là sáu điểm. Cùng với $O$, có chín điểm uốn. Các điểm uốn hữu tỉ là $O$, $(0, 1)$ và $(0, -1)$.
:::

::: solution exr:cubc-node-param
Với $f = y^2 - x^3 - x^2$, một điểm kỳ dị có $y = 0$, $x^2(x + 1) = 0$ và $x(3x + 2) = 0$, nên đó là $(0, 0)$. Tại đó $f_2 = y^2 - x^2 = (y - x)(y + x)$, với hai nhân tử không tỉ lệ vì $2 \neq 0$: một điểm nút với các tiếp tuyến $y = \pm x$. Điểm $(t^2 - 1, t^3 - t)$ nằm trên đường cong, vì $(t^3 - t)^2 = (t^2 - 1)^2t^2$. Với $(x, y) \neq (0, 0)$ trên đường cong, ta có $x \neq 0$, và $t = y/x$ thỏa $t^2 = x + 1$, nên $x = t^2 - 1$ và $y = t^3 - t$. Các giá trị $t = \pm 1$ cho $(0, 0)$, và mọi $t$ khác được xác định bởi điểm của nó dưới dạng $y/x$.
:::

::: solution exr:cubc-pq-count
Có $q^3 - 1$ vectơ khác không trong $\mathbb{F}_q^3$, và mỗi điểm là tập $q - 1$ bội khác không của một trong các vectơ đó. Vậy có $(q^3 - 1)/(q - 1) = q^2 + q + 1$ điểm. Một đường thẳng được cho bởi một bộ $(a, b, c)$ khác không, sai khác một nhân tử, nên số đường thẳng cũng bằng số điểm. Một đường thẳng là một không gian con chiều 2, với $q^2 - 1$ vectơ khác không, nên nó có $(q^2 - 1)/(q - 1) = q + 1$ điểm. Theo đối ngẫu, có $q + 1$ đường thẳng đi qua mỗi điểm.
:::

::: solution exr:cubc-e4-multiples
Với $P + 3P$, trong đó $3P = (-1, -1)$, hệ số góc là $(-1 - 0)/(-1 - 0) = 1$, nên $x_3 = 1 - 0 + 1 = 2$ và $y_3 = 0 + 1 \cdot 2 = 2$. Phép phản xạ $(x, y) \mapsto (x, -y - 1)$ cho $4P = (2, -3)$; kiểm tra $9 - 3 = 6 = 8 - 2$. Với $P + 4P$, hệ số góc là $-3/2$, nên $x_3 = 9/4 - 2 = 1/4$ và $y_3 = (-3/2)(1/4) = -3/8$. Vậy $5P = (1/4, 3/8 - 1) = (1/4, -5/8)$. Với $2P + 2P$, tiếp tuyến tại $(1, 0)$ có hệ số góc $(3x^2 - 1)/(2y + 1) = 2$, cho $(2, 2)$ và lại được $4P = (2, -3)$.
:::

::: solution exr:cubc-chord-sequence
Gọi `Multiples` của gói với $(-2, 3)$ và $n = 10$. Các tọa độ thứ nhất là $-2$, $8$, $19/25$, $752/529$, $174598/32761$, $-4471631/3027600$, $12870778678/76545001$, $-3705032916448/1556248765009$, $15080161077203059/1146705139411225$ và

$$ x(10P) = 2621479238320017368/21550466484219504001 . $$

Số chữ số của các mẫu số là 1, 1, 2, 3, 5, 7, 8, 13, 16, 20. Tốc độ tăng xấp xỉ bậc hai, và các mẫu số là số chính phương. Chương 4 giải thích cả hai điều này bằng độ cao của một điểm. Phép kiểm thử `TestChordSequence` kiểm tra các số chữ số này và $x(10P)$.
:::

::: solution exr:cubc-singular-test-proof
Với một đơn thức $X^iY^jZ^k$, lấy đạo hàm theo $X$ rồi đặt $Z = 1$ cho $ix^{i - 1}y^j$, chính là đạo hàm theo $x$ của $x^iy^j$. Theo tính tuyến tính, $F_X(x, y, 1) = f_x(x, y)$, và tương tự $F_Y(x, y, 1) = f_y(x, y)$. Ngoài ra $F(a, b, 1) = f(a, b)$. Đồng nhất thức Euler của @lem:cubc-taylor tại $p = (a, b, 1)$ cho $aF_X(p) + bF_Y(p) + F_Z(p) = d\,F(p)$. Vậy $f = f_x = f_y = 0$ tại $(a, b)$ cho $F_Z(p) = 0$, và chiều ngược lại là hiển nhiên. Tại một điểm không kỳ dị, $F_Z(p) = -aF_X(p) - bF_Y(p)$, nên tiếp tuyến là $f_x(a, b)(X - aZ) + f_y(a, b)(Y - bZ) = 0$.
:::

::: solution exr:cubc-rational-third-proof
Cho $P = [p]$ với $p \in K^3$. Nếu $P \neq Q$, lấy $Q = [q]$ với $q \in K^3$. Nếu $P = Q$, lấy $q \in K^3$ không tỉ lệ với $p$ sao cho $\nabla F(p) \cdot q = 0$; điều này làm được vì $\nabla F(p) \in K^3$ khác 0. Khi đó $G(s, t) = F(sp + tq)$ có hệ số trong $K$, và là một dạng bậc ba khác không theo @lem:cubc-no-line. Nếu $P \neq Q$ thì $G = st\,(\alpha s + \beta t)$; nếu $P = Q$ thì $G = t^2(\alpha s + \beta t)$. Phép chia giữ các hệ số trong $K$, nên $\alpha, \beta \in K$, không đồng thời bằng 0. Nhân tử còn lại triệt tiêu tại $[s : t] = [\beta : -\alpha]$, nên $P * Q = [\beta p - \alpha q]$ có tọa độ trong $K$. Với một đường bậc ba Weierstrass, $O = [0 : 1 : 0]$ có tọa độ trong $K$, nên $P + Q = O * (P * Q)$ cũng vậy.
:::

::: solution exr:cubc-weierstrass-smooth-proof
Điểm $O$ không kỳ dị (@ex:cubc-o-flex). Theo @thm:cubc-singular-test với $h = y^2 - f(x)$, một điểm $(a, b)$ là điểm kỳ dị khi và chỉ khi $2b = 0$, $f(a) = b^2$ và $f'(a) = 0$. Vì $2 \neq 0$, điều này nói rằng $b = 0$ và $a$ là một nghiệm bội của $f$ (@thm:sepn-multiple-root), và trường hợp này bị loại trừ khi và chỉ khi $\Delta(f) \neq 0$.

Bây giờ cho $f$ trên $\mathbb{F}_p$, với $p$ lẻ, có một nghiệm bội $\alpha$. Nếu $f = (x - \alpha)^3$ và $p \neq 3$ thì $-3\alpha \in \mathbb{F}_p$ cho $\alpha \in \mathbb{F}_p$. Với $p = 3$, $\alpha^3 = c \in \mathbb{F}_3$ và $c^3 = c$, nên $\alpha = c$, vì phép lập phương là đơn ánh. Nếu không thì $f = (x - \alpha)^2(x - \beta)$ với $\beta \neq \alpha$, và $\gcd(f, f') = x - \alpha$, được tính bằng thuật toán Euclid trong $\mathbb{F}_p[x]$, nên $\alpha \in \mathbb{F}_p$.
:::

::: solution exr:cubc-bezout-conic-param
Đặt $B(u, v) = u^{\mathsf T}Sv$, sao cho $G(u + v) = G(u) + 2B(u, v) + G(v)$.

1. Nếu $G = 0$ trên một mặt phẳng $U$ thì $B = 0$ trên $U$, vì $2 \neq 0$. Vậy $S$ ánh xạ $U$ vào tập các vectơ trực giao với $U$, có chiều 1, mâu thuẫn với việc $S$ khả nghịch.
2. Đặt $a = G(v)$ và $b = -2B(p_0, v)$. Khi đó $G(ap_0 + bv) = 2abB(p_0, v) + b^2G(v) = b\,(2aB(p_0, v) + bG(v)) = b\,(2G(v)B(p_0, v) - 2B(p_0, v)G(v)) = 0$. Nếu $b \neq 0$ thì $\varphi \neq 0$, vì $v \notin Kp_0$. Nếu $b = 0$ và $G(v) = 0$ thì đường thẳng qua $[p_0]$ và $[v]$ sẽ nằm trong $Q$, mâu thuẫn với phần 1.
3. $[\varphi(v)] = [p_0]$ khi và chỉ khi $B(p_0, v) = 0$, điều xảy ra tại đúng một điểm $[v]$ của $W$, vì $p_0 \notin W$ và $Sp_0 \neq 0$. Một điểm $R \neq [p_0]$ của $Q$ nằm trên đúng một đường thẳng qua $[p_0]$, và đường thẳng này cắt $W$ tại một điểm $[v]$. Hai nghiệm của $b(2aB(p_0, v) + bG(v))$ trên đường thẳng đó là $[p_0]$ và $[\varphi(v)]$, nên $[\varphi(v)] = R$. Các đường thẳng phân biệt qua $[p_0]$ chỉ gặp nhau tại $[p_0]$, nên các điểm $[v]$ phân biệt khác điểm nói trên cho các ảnh phân biệt, và ánh xạ là một song ánh.
:::

::: solution exr:cubc-nine-flexes
1. Trên $Y = 0$, $F(t, 0, s) = a\,st^2 + et^3$, nên $I_R(C, T) \geq 3$ khi và chỉ khi $a = 0$. Với $H$, viết $F = YZ^2 + (aX^2 + bXY + cY^2)Z + F_3(X, Y)$. Tại $(0, 0, 1)$, các đạo hàm cấp hai là $F_{XX} = 2a$, $F_{XY} = b$, $F_{YY} = 2c$, $F_{XZ} = 0$, $F_{YZ} = 2$ và $F_{ZZ} = 0$, nên
$$ H(R) = \det\begin{pmatrix} 2a & b & 0 \\ b & 2c & 2 \\ 0 & 2 & 0 \end{pmatrix} = -8a . $$
2. Quy tắc dây chuyền cho đa thức cho $\operatorname{Hess}(F \circ A)(v) = A^{\mathsf T}\operatorname{Hess}(F)(Av)A$, và lấy định thức ta được công thức. Một phép đổi tọa độ giữ nguyên các điểm uốn và đưa mọi điểm của $C$ về $[0 : 0 : 1]$ với tiếp tuyến $Y = 0$, tức là dạng của phần 1. Vậy $R$ là một điểm uốn khi và chỉ khi $H(R) = 0$.
3. Gần gốc tọa độ của phần 1, $f_y = 1$, nên các điểm phức của $C$ tạo thành đồ thị $y = \phi(x)$ của một chuỗi lũy thừa, và một điểm là điểm uốn khi và chỉ khi tại đó $\phi'' = 0$. Nếu mọi điểm đều là điểm uốn thì $\phi$ sẽ tuyến tính, và một đường thẳng sẽ nằm trong $C$, mâu thuẫn với @lem:cubc-no-line. Vậy $H$ không triệt tiêu trên toàn bộ $C$, và $F$ bất khả quy theo cùng bổ đề đó. Theo định lý Bézout, $C$ và $H = 0$ cắt nhau tại 9 điểm tính cả bội, nên $C$ có nhiều nhất 9 điểm uốn. Đường cong $y^2 = x^3 + 1$ có đúng chín điểm uốn (@exr:cubc-flexes-e2).
:::

::: solution exr:cubc-newton
1. Ba nghiệm thực: một ôvan và một nhánh không bị chặn, như $y^2 = x^3 - x$. Một nghiệm thực: một nhánh, như $y^2 = x^3 + 1$. Một nghiệm kép $\alpha$ lớn hơn một nghiệm đơn $\gamma$: một vòng tự cắt tại $(\alpha, 0)$, như $y^2 = x^3 + x^2$. Một nghiệm kép nhỏ hơn một nghiệm đơn: một điểm cô lập $(\alpha, 0)$ và một nhánh, như $y^2 = x^2(x - 1)$. Một nghiệm bội ba: điểm lùi $y^2 = (x - \alpha)^3$. Đây là năm parabol phân kỳ của Newton: có ôvan, thuần túy, có nút, có điểm cô lập và có điểm lùi.
2. Hai đường đầu không kỳ dị (@prop:cubc-weierstrass-smooth), ba đường sau kỳ dị tại $(\alpha, 0)$. Đường có nút có một điểm nút với các tiếp tuyến thực. Đường có điểm cô lập có $f_2 = y^2 + ku^2$ với $u = x - \alpha$ và $k = \gamma - \alpha > 0$: một điểm nút với hai tiếp tuyến phức. Đường có điểm lùi có $f_2 = y^2$, một điểm lùi.
:::

::: solution exr:cubc-fermat-tangent
1. Hệ số góc của tiếp tuyến là $\lambda = 3x^2/(2y)$, và $x' = \lambda^2 - 2x$ theo @sec:cubc-chord-tangent. Dùng $y^2 = x^3 + c$, ta có $x' = (9x^4 - 8xy^2)/(4y^2) = (9x^4 - 8x^4 - 8cx)/(4y^2) = (x^4 - 8cx)/(4y^2)$.
2. Với $(3, 5)$: $x' = (81 + 48)/100 = 129/100$. Với $(129/100, 383/1000)$: $x^4 + 16x = 276\,922\,881/10^8 + 2064/100 = 2\,340\,922\,881/10^8$ và $4y^2 = 586\,756/10^6$, nên $x' = 2\,340\,922\,881/58\,675\,600$.
3. Vì $v(x^3) = -6k < 1 = v(-2)$, ta có $v(y^2) = v(x^3 - 2) = -6k$ và $v(y) = -3k$. Ở tử số, $v(x^4) = -8k < 4 - 2k = v(16x)$, nên $v(x^4 + 16x) = -8k$. Mẫu số có $v(4y^2) = 2 - 6k$. Vậy $v(x') = -8k - 2 + 6k = -2k - 2$. Bắt đầu từ $x = 129/100$, với $k = 1$, các số mũ là $-2, -4, -6, \ldots$, đôi một khác nhau, nên các điểm đôi một khác nhau. Mỗi điểm có $y \neq 0$, nên ta có thể lấy tiếp tuyến một lần nữa, và $y^2 = x^3 - 2$ có vô hạn điểm hữu tỉ.
:::
