---
title: "Lời giải"
source: content/T4-elliptic-curves/11-congruent-numbers/solutions.md
source_hash: "7291b0dc"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cnum-problem
1. Có. Vì $54 = 6 \cdot 3^2$, tam giác $9, 12, 15$ có diện tích $54$. 2. $(u, v) = (2, 1)$, và $uv(u - v)(u + v) = 2 \cdot 1 \cdot 1 \cdot 3 = 6$. 3. Với $c/2 = 5/2$: $1/4$, $25/4$ và $49/4$, là bình phương của $1/2$, $5/2$ và $7/2$, với công sai 6.
:::

::: answer chk:cnum-curve
1. $x = 6 \cdot 3/(5 - 4) = 18$ và $y = 72/(5 - 4) = 72$, nên được $(18, 72)$, như trong bảng. 2. $a = (16 - 25)/6 = -3/2$, $b = 2 \cdot 5 \cdot (-4)/6 = -20/3$ và $c = (16 + 25)/6 = 41/6$. Diện tích là $\frac12 \cdot \frac32 \cdot \frac{20}{3} = 5$. 3. Ở đây $D = 4 \cdot (-36)^3 = -186624$, và $y^2 = 81$ chia hết nó, vì $186624 = 81 \cdot 2304$. Vậy định lý Nagell-Lutz cho phép $(-3, 9)$. Điểm này bị loại ở bước tiếp theo: $x(2P) = 25/4$ không phải số nguyên.
:::

::: answer chk:cnum-torsion
1. Theo môđun 3, $x^3 - 25x \equiv x^3 - x$, bằng 0 tại $x = 0, 1, 2$. Vậy $\tilde{E}_5(\mathbb{F}_3)$ gồm $O$ và ba điểm cấp 2, tức bốn điểm. Vì $3 \nmid 2 \cdot 4 \cdot 5^6$, phần xoắn có cấp chia hết 4, và nó chứa bốn điểm có cấp không quá 2. 2. Tọa độ $y$ của nó khác 0, nên nó không phải một trong bốn điểm xoắn của @thm:cnum-torsion. 3. $12 = du^2/t^2$ với $d \in \{\pm 1, \pm 2, \pm 3, \pm 6\}$: $d = 3$, $u = 2$, $t = 1$.
:::

::: answer chk:cnum-twists
1. $E_{10} = E_1^{(10)}$. Hai đường cong đẳng cấu trên $\mathbb{Q}(\sqrt{10})$, qua $x = 10X$, $y = 10\sqrt{10}\,Y$. 2. $(2/13) = -1$, nên $\#E_2(\mathbb{F}_{13}) = 14 + 6 = 20$. $(3/13) = 1$, vì $4^2 = 16 \equiv 3$, nên $\#E_3(\mathbb{F}_{13}) = 14 - 6 = 8$. 3. $13 \equiv 5$ và $14 \equiv 6 \pmod 8$, nên số gốc bằng $-1$ và hạng được dự đoán là lẻ. $17 \equiv 1 \pmod 8$, nên số gốc bằng $+1$ và hạng được dự đoán là chẵn.
:::

::: answer chk:cnum-tunnell
1. $x^2 + 2y^2 + 8z^2 = 3$ có các nghiệm $(\pm 1, \pm 1, 0)$, nên $A(3) = 4$, và tương tự $B(3) = 4$. Vì $4 \neq 8$, 3 không là số đồng dư. 2. $13 \equiv 5 \pmod 8$, và @prop:cnum-tunnell-zero cho $A(13) = 0$. 3. $x^2 + 4y^2 + 8z^2 = 21$ không có nghiệm với $z = 0$, và với $z = \pm 1$ nó có $(\pm 3, \pm 1)$. Vậy $C(21) = 8$ và $D(21) = 0$. Vì $8 \neq 0$, 42 không là số đồng dư.
:::

::: answer chk:cnum-known
1. Cả hai đều có. $101$ là số nguyên tố với $101 \equiv 5 \pmod 8$, và $38 = 2 \cdot 19$ với $19 \equiv 3 \pmod 4$. Cả hai suy ra từ @prop:cnum-heegner. 2. Rằng hạng của $E_n$ có cùng tính chẵn lẻ với cấp triệt tiêu của hàm L, hoặc rằng Ш$(E_n)$ hữu hạn. Một trong hai điều đó là đủ. 3. Hạng dương theo @thm:cnum-congruent-rank, và chẵn theo phần 3 của @thm:cnum-parity. Vậy hạng ít nhất là 2.
:::

## Bài tập

::: solution exr:cnum-area-six
$a = (144 - 36)/36 = 3$, $b = 2 \cdot 6 \cdot 12/36 = 4$ và $c = (144 + 36)/36 = 5$. Diện tích là $3 \cdot 4/2 = 6$. Chiều ngược lại: $x = 6 \cdot 4/(5 - 3) = 12$ và $y = 72/2 = 36$.
:::

::: solution exr:cnum-four
Một tam giác có diện tích 4, khi co theo tỉ lệ $1/2$, có diện tích 1, điều không thể theo @thm:dio-right-triangle. Vậy 4 không là số đồng dư. Cách thứ hai: $(x, y) \mapsto (4x, 8y)$ là một đẳng cấu từ $E_1$ tới $E_4$, phép co giãn với $k = 2$ của @sec:cnum-curve. $E_1$ có hạng 0 theo @prop:tdsc-x3-minus-x, nên $E_4$ có hạng 0, và 4 không là số đồng dư theo @thm:cnum-congruent-rank.
:::

::: solution exr:cnum-tunnell-one
Trong mỗi phương trình trong bốn phương trình có vế phải bằng 1, các số hạng $2y^2$, $4y^2$, $8z^2$ và $32z^2$ phải bằng không. Vậy các nghiệm duy nhất là $(\pm 1, 0, 0)$, và $A(1) = B(1) = C(1) = D(1) = 2$. Khi đó $A(1) \neq 2B(1)$, nên 1 không là số đồng dư. Với $n = 2$, các số đếm là $C(1) = 2$ và $D(1) = 2$, nên 2 không là số đồng dư. Cả hai đều phù hợp với @prop:cnum-one-two-three.
:::

::: solution exr:cnum-lean
Đẳng thức là $81 = -27 + 108$. Với đường cong, `equation_iff` biến `Equation` thành $y^2 + a_1xy + a_3y = x^3 + a_2x^2 + a_4x + a_6$, mà với $a_4 = -36$ và các $a_i = 0$ khác chính là đẳng thức đó.

```lean
import Mathlib.AlgebraicGeometry.EllipticCurve.Affine.Basic
import Mathlib.Tactic.NormNum

def E6 : WeierstrassCurve ℚ := ⟨0, 0, 0, -36, 0⟩

example : (9 : ℚ) ^ 2 = (-3) ^ 3 - 36 * (-3) := by norm_num

example : E6.toAffine.Equation (-3) 9 := by
  rw [WeierstrassCurve.Affine.equation_iff]
  norm_num [E6]
```
:::

::: solution exr:cnum-thirty-four
$(-2)^3 - 34^2 \cdot (-2) = -8 + 2312 = 2304 = 48^2$. Bộ ba là $a = (4 - 1156)/48 = -24$, $b = 2 \cdot 34 \cdot (-2)/48 = -17/6$ và $c = (4 + 1156)/48 = 145/6$. Vậy tam giác là $24$, $17/6$, $145/6$, với diện tích $24 \cdot 17/12 = 34$. Ngoài ra $576 + 289/36 = 21025/36 = (145/6)^2$.
:::

::: solution exr:cnum-area-seven
$a = (625 - 49)/120 = 24/5$, $b = 2 \cdot 7 \cdot 25/120 = 35/12$ và $c = (625 + 49)/120 = 337/60$, là tam giác của @fig:cnum-opening. Với $(35/12, 24/5, 337/60)$, $c - a = (337 - 175)/60 = 27/10$. Vậy $x = 7 \cdot (24/5)/(27/10) = 112/9$ và $y = 98/(27/10) = 980/27$, là điểm mà phép tìm kiếm tìm ra.
:::

::: solution exr:cnum-counts-five-eleven
Với 5: $z = 0$ trong cả hai dạng, và $x^2 + 2y^2 = 5$ vô nghiệm, vì $5$ và $3$ không phải số chính phương. Vậy $A(5) = B(5) = 0$, và tiêu chuẩn thỏa, như phải xảy ra vì 5 là số đồng dư. Với 11: $x^2 + 2y^2 = 11$ cho $(\pm 3, \pm 1)$, và với $z = \pm 1$, $x^2 + 2y^2 = 3$ cho $(\pm 1, \pm 1)$. Vậy $A(11) = 4 + 8 = 12$, và $B(11) = 4$ từ $z = 0$. Vì $12 \neq 8$, 11 không là số đồng dư.
:::

::: solution exr:cnum-progression
Nếu $(a, b, c)$ có diện tích $n$, lấy $r = c/2$. Khi đó $r^2 \pm n = (a^2 + b^2 \pm 2ab)/4 = ((a \pm b)/2)^2$. Ngược lại, cho $r^2 - n = p^2$ và $r^2 + n = q^2$ với $p, q \geq 0$. Đặt $a = q - p$, $b = q + p$ và $c = 2r$. Khi đó $a^2 + b^2 = 2(p^2 + q^2) = 4r^2 = c^2$ và $ab = q^2 - p^2 = 2n$, nên $a, b > 0$ và diện tích bằng $n$. Với 6: $r = 5/2$ cho $1/4$, $25/4$, $49/4$. Với 7: $r = 337/120$ cho bình phương của $113/120$, $337/120$, $463/120$.
:::

::: solution exr:cnum-torsion-five
(a) Theo môđun 3, đường cong là $y^2 = x^3 - x$, và $\tilde{E}_5(\mathbb{F}_3) = \{O, (0, 0), (1, 0), (2, 0)\}$. Vì $3 \nmid 2 \cdot 4 \cdot 5^6$, @thm:tors-reduction-injective cho một phần xoắn có cấp chia hết 4. Nó chứa $O$, $(0, 0)$, $(\pm 5, 0)$, nên nó gồm đúng bốn điểm này. (b) $P$ có $y = 6 \neq 0$, nên nó không phải điểm xoắn. (c) Hệ số góc của tiếp tuyến là $(3 \cdot 16 - 25)/12 = 23/12$, nên $x(2P) = 529/144 + 8 = 1681/144 = (41/12)^2$ và $y(2P) = -62279/1728$. Bộ ba của nó là $(-1519/492, -4920/1519, -3344161/747348)$, và $\frac12 \cdot \frac{1519}{492} \cdot \frac{4920}{1519} = 5$.
:::

::: solution exr:cnum-twist-five
Với $E_1$, $x^3 - x$ nhận các giá trị $0, 0, 1, 4, 0$ tại $x = 0, \dots, 4$. Vậy $E_1(\mathbb{F}_5)$ gồm $O$, $(0, 0)$, $(1, 0)$, $(4, 0)$, $(2, \pm 1)$, $(3, \pm 2)$, tức tám điểm. Với $E_2$, $x^3 - 4x$ nhận các giá trị $0, 2, 0, 0, 3$, và 2 và 3 không phải số chính phương, nên có 4 điểm. $E_3$ chính là $E_2$ theo môđun 5, vì $9 \equiv 4$, và $E_4$ chính là $E_1$, vì $16 \equiv 1$. Theo @thm:cmul-gaussian-count, $5 = (-1)^2 + 2^2$ với $-1 + 2 \equiv 1 \pmod 4$, nên $a_5(E_1) = -2$. Công thức cho $6 + 2 = 8$ với $n = 1, 4$, khi $(n/5) = 1$, và $6 - 2 = 4$ với $n = 2, 3$.
:::

::: solution exr:cnum-scaling
Điểm của $(ka, kb, kc)$ trên $E_{nk^2}$ là $(nk^2 \cdot kb/(k(c - a)), \ 2n^2k^4/(k(c - a)))$, tức là $(k^2x, k^3y)$ với $(x, y)$ là điểm của $(a, b, c)$. Với $(3, 4, 5)$ và $k = 2$: điểm $(12, 36)$ của $E_6$ đi tới $(48, 288)$, và $(6, 8, 10)$ cho $x = 24 \cdot 8/4 = 48$ và $y = 2 \cdot 576/4 = 288$.
:::

::: solution exr:cnum-compute
(a) Có 608 số $n < 1000$ không có ước chính phương. Tiêu chuẩn không thỏa với 247 số trong đó: 76 số trong lớp 1, 82 số trong lớp 2, 89 số trong lớp 3, và không số nào trong các lớp 5, 6 và 7. (b) Với $n \leq 50$, tiêu chuẩn không thỏa với 1, 2, 3, 10, 11, 17, 19, 26, 33, 35, 42 và 43. Tất cả các số đó trừ 17 có hạng Selmer $s = 0$, còn 17 có $s = 2$. Vậy định lý Tunnell bổ sung đúng số 17 vào danh sách của Chương 5. (c) Tiêu chuẩn thỏa với 53 số. Dưới 300, đó là 34, 41, 65, 137, 138, 145, 154, 161, 194, 210, 219, 226, 257, 265, 291 và 299. Từ 300 đến 599, đó là 313, 323, 330, 353, 371, 386, 395, 410, 426, 434, 442, 457, 465, 505, 514, 546 và 561. Từ 600 trở đi, đó là 602, 609, 651, 658, 674, 689, 721, 723, 731, 761, 777, 793, 866, 889, 890, 905, 915, 985, 987 và 995.
:::

::: solution exr:cnum-triangles-points-proof
(a) $t^2 = (c - a)^2/b^2 = (c - a)/(c + a)$, vì $b^2 = (c - a)(c + a)$. Vậy $(1 - t^2)/(1 + t^2) = 2a/2c = a/c$, và $2t/(1 + t^2) = 2(c - a)/b \cdot (c + a)/(2c) = b/c$. (b) $ab = c^2 \cdot 2t(1 - t^2)/(1 + t^2)^2 = 2n$, nên $c^2t(1 - t^2) = n(1 + t^2)^2$. Khi đó $x^3 - n^2x = n^3(1 - t^2)/t^3 = n^4(1 + t^2)^2/(c^2t^4) = y^2$. (c) $x = n/t = nb/(c - a)$. Theo (a), $c - a = 2t^2c/(1 + t^2)$, nên $y = n^2(1 + t^2)/(t^2c) = 2n^2/(c - a)$. (d) Với $(x, y)$ có $y \neq 0$, ta có $x \neq 0$. Đặt $t = n/x$ và $c = n^2(1 + t^2)/(t^2y) = (x^2 + n^2)/y$. Khi đó (a) cho $a = c(1 - t^2)/(1 + t^2) = (x^2 - n^2)/y$ và $b = 2tc/(1 + t^2) = 2nx/y$, chính là @eq:cnum-to-triangle.
:::

::: solution exr:cnum-torsion-proof
(a) Theo định lý Mazur, một nhóm xoắn có bốn điểm cấp không quá 2 là $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2N\mathbb{Z}$ với $N \leq 4$. Với $N = 2$ hoặc $4$ nó có một điểm cấp 4, và với $N = 3$ nó có một điểm cấp 3. (b) Theo @eq:tors-double-x, $x(2P) = (x^2 + n^2)^2/(4y^2) > 0$. Vậy $x(2P) \neq 0, -n$. Nếu $x(2P) = n$ thì $(x^2 + n^2)^2 = 4n(x^3 - n^2x)$, tức là $(x^2 - 2nx - n^2)^2 = 0$. Vậy $x = n(1 \pm \sqrt2)$, không phải số hữu tỉ. (c) Với $a = -n^2$ và $b = 0$, $\psi_3 = 3x^4 - 6n^2x^2 - n^4$. Các nghiệm của nó có $x^2 = n^2(3 \pm 2\sqrt3)/3$, không phải số hữu tỉ. (d) Vậy $N = 1$, và phần xoắn có cấp 4.
:::

::: solution exr:cnum-twist-count-proof
(a) $(x, y) \mapsto (m^2x, m^3y)$ ánh xạ $y^2 = x^3 - x$ tới $y^2 = x^3 - m^4x = x^3 - n^2x$. (b) Nếu $f(x) = 0$, mỗi phương trình có một nghiệm duy nhất $y = 0$. Nếu $f(x)$ là một số chính phương khác không, $y^2 = f(x)$ có 2 nghiệm và $y^2 = f(x)/n$ không có nghiệm nào, vì $f(x)/n$ không phải số chính phương. Nếu $f(x)$ không phải số chính phương thì ngược lại. (c) Lấy tổng theo $x$ cho $2p$ điểm afin trên hai đường cong, và mỗi đường cong có một điểm $O$. Đường cong $ny^2 = x^3 - x$ đẳng cấu với $E_n$ theo sự kiện thứ ba của @sec:cnum-twists. Vậy $\#E_n(\mathbb{F}_p) = 2p + 2 - (p + 1 - a_p) = p + 1 + a_p$, chính là @eq:cnum-twist-count với $(n/p) = -1$. Trong trường hợp (a), $\#E_n(\mathbb{F}_p) = p + 1 - a_p$.
:::

::: solution exr:cnum-congruent-rank-proof
(a) Một tam giác có diện tích $n$ cho một điểm $P$ với $y \neq 0$. Theo @thm:cnum-torsion nó không phải điểm xoắn, nên hạng dương. (b) Với $(6, 8, 10) = 2(3, 4, 5)$ ta được $q = 2$, nên $r = 2$, và $r^2 = 4$ chia hết $n = 24$. Bước “$r = 1$” thất bại. Khi đó $c = 10$ và $x(2P) = 25$ là số nguyên, nên định lý Nagell-Lutz không nói gì. Phép rút gọn thay $E_{24}$ bằng $E_6$ và tam giác bằng $(3, 4, 5)$, khi đó $c = 5$ lẻ.
:::

::: solution exr:cnum-fermat1670
(a) $(X^2/Y^2)^3 - X^2/Y^2 = X^2(X^4 - Y^4)/Y^6 = (XZ/Y^3)^2$. (b) Nếu $ab = 2$ và $a^2 + b^2 = c^2$ thì $c^4 - 2^4 = (a^2 + b^2)^2 - 4a^2b^2 = (a^2 - b^2)^2$. Nhân với $d^4$, với $d$ là một mẫu số chung, ta được một nghiệm nguyên, và $a^2 \neq b^2$ vì $a^2 = 2$ không có nghiệm hữu tỉ. Với $X = c$ và $Y = 2$, điểm của (a) có $x = c^2/4$, chính là $x(2P)$ với $P$ là điểm của $(a, b, c)$ theo @thm:cnum-triangles-points. (c) Fermat chỉ ra rằng một tam giác có diện tích là số chính phương cho một tam giác nhỏ hơn cùng loại, rồi lặp lại. Sau khi co giãn, một tam giác như vậy có diện tích 1, nên nó là một điểm $P$ của $E_1$ với $y \neq 0$, và (b) biến nó thành $2P$. Tam giác nhỏ hơn của ông ứng với một điểm có độ cao nhỏ hơn, như bước từ $2P$ quay về $P$. Vì $E_1(\mathbb{Q})$ chỉ có bốn điểm cấp không quá 2 (@prop:tdsc-x3-minus-x), không có $P$ nào như vậy.
:::

::: solution exr:cnum-tunnell1983
(a) Tích cho các giá trị sau của $g_1, g_3, \dots, g_{39}$:

$$ 1, 2, 0, 0, 1, -2, 0, 0, -4, -2, 0, 0, -3, 0, 0, 0, 4, -4, 0, 0 . $$

Chẳng hạn $A(17) - 2B(17) = 16 - 8 = 8 = -2 \cdot (-4)$. Một phép kiểm tra bằng máy xác nhận $A(n) - 2B(n) = -2g_n$ với mọi $n < 600$ lẻ, và $g_n = 0$ với $n$ chẵn. (b) Với $h = q\prod(1 - q^{8k})(1 - q^{16k})\sum q^{4m^2} = \sum h_n q^n$, cùng phép kiểm tra đó cho $C(n) - 2D(n) = -2h_n$ với $n < 600$ lẻ. Chẳng hạn $h_{21} = -4$ và $C(21) - 2D(21) = 8$. (c) Tunnell chứng minh rằng với $n$ lẻ không có ước chính phương, $L(E_n, 1)$ bằng $g_n^2/\sqrt{n}$ nhân một hằng số khác không, và một công thức tương tự với $h_{n/2}$ đúng cho $n$ chẵn. Vậy $L(E_n, 1) = 0$ đúng khi tiêu chuẩn thỏa. Cùng với định lý của Coates và Wiles, điều này cho các phần 1 và 2 của @thm:cnum-tunnell, và giả thuyết cho phần 3.
:::
