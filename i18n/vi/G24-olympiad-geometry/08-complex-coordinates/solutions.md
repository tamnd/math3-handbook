---
title: "Lời giải"
source: content/G24-olympiad-geometry/08-complex-coordinates/solutions.md
source_hash: "af023511"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cxg-dictionary
1. Ta có $q = (c - b)/(a - b) = (-1 + i)/(-2) = (1 - i)/2$. Acgumen của nó là $\theta = -45^\circ$, nên $\angle ABC = 45^\circ$, ba điểm chạy ngược chiều kim đồng hồ theo @prop:cxg-angle (d), và $\measuredangle ABC \equiv -45^\circ \equiv 135^\circ$.
2. Không. Ở đây $k = \dfrac{(-2)(1 + i)}{(-1 - i)(2i)} = \dfrac{-2 - 2i}{2 - 2i} = -i$, không phải là số thực.
3. Khi $A = C$, số $k$ bằng 0 với mọi $B$ và $D$ khác $A$. Khi đó chỉ có ba điểm, mà ba điểm luôn cùng nằm trên một đường tròn hoặc một đường thẳng, nên phép kiểm tra không cho ta biết điều gì. Khi $A = D$, số $k$ không xác định.
:::

::: answer chk:cxg-unit-circle
1. Theo @prop:cxg-chord (a), đường thẳng có phương trình $z + i\,\overline{z} = 1 + i$. Với $z = \tfrac12(1 + i)$, ta có $i\,\overline{z} = \tfrac12(i + 1)$, và tổng là $1 + i$. Vậy điểm này nằm trên đường thẳng.
2. Tại $2 \cdot 1 \cdot i/(1 + i) = 2i(1 - i)/2 = 1 + i$, theo @prop:cxg-tangents-meet.
3. Ta có $h = 1 + i - 1 = i$, là đỉnh $B$. Cạnh $AC$ là một đường kính, nên góc tại $B$ vuông, và @prop:cxg-orthocentre, sau khi đổi tên các đỉnh, cho $h = b$.
:::

::: answer chk:cxg-incentre
1. Ta có $uv + vw + wu = e^{i45^\circ} + e^{i135^\circ} + i = (\sqrt2 + 1)i$, nên điểm này là $-(\sqrt2 + 1)i$. Đó là tâm đường tròn bàng tiếp góc $B$, tức là $I_b$. Thật vậy, góc tại $B$ vuông, nên $r_b = s = \sqrt2 + 1$ theo @exr:tcc-right-radii sau khi đổi tên các đỉnh, và $I_b$ nằm trên trục ảo, phía dưới $AC$.
2. Có đúng hai bộ, theo @lem:cxg-square-roots, đó là $(u, v, w)$ và $(-u, -v, -w)$. Khi cả ba dấu cùng đổi, mỗi tích $uv$, $vw$, $wu$ không thay đổi.
:::

::: answer chk:cxg-similar
1. Tâm là $(1 + i)/(1 - i) = i$ theo @thm:cxg-similarity-centre. Tỉ số đồng dạng là $\lvert i \rvert = 1$ và góc là $90^\circ$, nên $f$ là phép quay góc $90^\circ$ ngược chiều kim đồng hồ quanh $i$. Kiểm tra: $f(i) = -1 + 1 + i = i$.
2. Có, vì $0 + \omega \cdot 1 + \omega^2 e^{i60^\circ} = e^{i120^\circ} + e^{i300^\circ} = 0$.
3. Ta có $P = Q = R = G$, theo @thm:cxg-napoleon (b).
:::

::: answer chk:cxg-choice
1. (a) Có: một hình vuông ứng với phép nhân với $\pm i$, và một hình bình hành ứng với đẳng thức $a + c = b + d$. (b) Không phù hợp lắm, vì có hai đường tròn. Các phép biến đổi góc như trong Chương 1, hoặc phép đồng dạng xoắn của Chương 6, ngắn hơn. (c) Không phù hợp lắm, vì đây là một tỉ số của các góc. Hãy dùng góc hoặc lượng giác.
2. Một đáp án:

```go file=examples/G24/cxgeo/cxgeo_test.go region=foot
foot := func(a, b, c complex128) complex128 {
    return complex(cmplx.Abs(Foot(b, c, a)-(a+b+c)/2)-0.5, 0)
}
```

Hiệu của chân đường cao kẻ từ $A$ và $n$ là $-bc/(2a)$, nên phỏng đoán đúng, theo @exr:cxg-nine-point.

3. Chưa. Đó chỉ là một dấu hiệu ủng hộ phỏng đoán. Việc làm tròn có thể che đi một sai số nhỏ, và khẳng định có thể sai với những tam giác mà chương trình không thử.
:::

::: answer chk:cxg-olympiad
1. Nửa đường chéo bằng $\sqrt2$, nên hình này là hình trong ví dụ được phóng to theo tỉ số $\sqrt2$, và $t = \sqrt2(\sqrt3 - 1)/2 = (\sqrt6 - \sqrt2)/2$.
2. Các góc của tam giác $APD$ là $\alpha$, $3\alpha$ và $180^\circ - 4\alpha$. Với $\alpha = 50^\circ$, số cuối cùng là số âm.
:::

## Lời giải các bài tập

::: solution exr:cxg-translate
(a) $m = \tfrac12(a + b)$. (b) Với $A \ne B$ và $C \ne D$, ta có $\dfrac{a - b}{c - d} = -\dfrac{\overline{a} - \overline{b}}{\overline{c} - \overline{d}}$ (@prop:cxg-lines (b)). (c) $(c - a)(\overline{b} - \overline{a}) = (\overline{c} - \overline{a})(b - a)$. Dạng này cũng đúng khi $A = B$, lúc đó ba điểm luôn thẳng hàng. (d) $a + c = b + d$, với $A$, $B$, $C$ không thẳng hàng. (e) $c = b + i(a - b)$, theo bảng của @sec:cxg-dictionary.
:::

::: solution exr:cxg-translate-more
(f) $ab = cd$, theo @prop:cxg-chords-meet (a). (g) Với hai điểm $Z_1 \ne Z_2$ của tiếp tuyến, @prop:cxg-chord (b) cho $(z_1 - z_2) + a^2(\overline{z_1} - \overline{z_2}) = 0$, nên thương của $z_1 - z_2$ và số phức liên hợp của nó là $-a^2$. Với dây cung $BC$, thương này là $-bc$ theo @eq:cxg-chord-direction. Vậy điều kiện là $a^2 = bc$. (h) $z + ab\,\overline{z} = a + b$. (i) $a + b = 0$. (j) $f = \tfrac12(a + b + c - ab/c)$, theo @prop:cxg-foot với $\overline{c} = 1/c$.
:::

::: solution exr:cxg-perpendicular-chords
Đặt $q = (a - b)/(c - d)$. Theo @eq:cxg-chord-direction, $q/\overline{q} = (-ab)/(-cd) = ab/(cd)$. Theo @prop:cxg-lines (b), $AB \perp CD$ khi và chỉ khi $\overline{q} = -q$, tức là $q/\overline{q} = -1$, hay $ab = -cd$.
:::

::: solution exr:cxg-euler-line
Ở đây $o = 0$, $g = \tfrac13(a + b + c)$ và $h = a + b + c$ theo @prop:cxg-orthocentre. Vậy $h = 3g$, và $O$, $G$, $H$ nằm trên một đường thẳng đi qua $O$, với $\lvert OH \rvert = 3\lvert OG \rvert$. Chúng trùng nhau khi và chỉ khi $a + b + c = 0$. Khi đó $\lvert a + b \rvert = \lvert c \rvert = 1$, nên $2 + 2\operatorname{Re}(a\overline{b}) = 1$ và $\operatorname{Re}(a\overline{b}) = -\tfrac12$. Vậy $\angle AOB = 120^\circ$, và theo cùng cách đó $\angle BOC = \angle COA = 120^\circ$. Ba dây cung bằng nhau, và tam giác là tam giác đều. Ngược lại, một tam giác đều có $G = O$.
:::

::: solution exr:cxg-nine-point
Theo @prop:cxg-orthocentre, $n = \tfrac12(a + b + c)$. Với trung điểm của $BC$, ta có $\tfrac12(b + c) - n = -\tfrac12 a$. Với trung điểm của $AH$, ta có $\tfrac12(a + h) - n = \tfrac12 a$. Chân đường cao kẻ từ $A$ là $\tfrac12(b + c + a - bc/a)$ theo @prop:cxg-foot với $\overline{a} = 1/a$, và hiệu của nó và $n$ là $-bc/(2a)$. Cả ba hiệu đều có môđun $\tfrac12$. Với sáu điểm còn lại, ta hoán vị vòng quanh các chữ cái.
:::

::: solution exr:cxg-reflect-orthocentre
Theo @prop:cxg-foot, ảnh đối xứng là $b + c - bc\,\overline{h}$. Ở đây $\overline{h} = 1/a + 1/b + 1/c$, nên $bc\,\overline{h} = bc/a + c + b$, và ảnh đối xứng là $-bc/a$. Môđun của nó bằng 1.
:::

::: solution exr:cxg-polygon-product
Các số $\zeta^k$ với $0 \le k \le n - 1$ là $n$ nghiệm khác nhau của $z^n - 1$ (@thm:uni-roots-of-unity). Theo @thm:fta-factor, $z^n - 1 = (z - 1)q_1(z)$, và $q_1$ có các nghiệm $\zeta, \dots, \zeta^{n-1}$, vì $\zeta^k - 1 \ne 0$. Làm tiếp như vậy, sau $n$ lần ta được $z^n - 1 = \prod_{k=0}^{n-1}(z - \zeta^k)$, với hệ số cao nhất bằng 1. Lấy môđun hai vế, ta được khẳng định thứ nhất. Với $\lvert z \rvert = 1$, ta có $\lvert z^n - 1 \rvert \le \lvert z^n \rvert + 1 = 2$. Dấu bằng xảy ra khi và chỉ khi $-1 = tz^n$ với $t \ge 0$ (@thm:plane-triangle), tức là $z^n = -1$. Đó là các điểm $e^{i(180^\circ + 360^\circ k)/n}$, các điểm chính giữa của các cung nối hai đỉnh kề nhau. Vậy giá trị lớn nhất của tích là 2, đạt được tại $n$ điểm này. Giá trị nhỏ nhất là 0, đạt được tại các đỉnh.
:::

::: solution exr:cxg-excentre
Gọi $L$ là điểm chính giữa của cung $BC$ không chứa $A$, nên $l = -vw$. Theo @cor:tcc-incentre-excentre (b), $L$ là trung điểm của $II_a$. Vậy
$$ I_a = 2l - I = -2vw + (uv + vw + wu) = uv + wu - vw . $$
Đây là $-(uv + vw + wu)$ với $u$ được thay bằng $-u$. Theo cùng cách đó, $I_b = 2m - I = uv + vw - wu$ có được khi đổi dấu của $v$, và $I_c = vw + wu - uv$ khi đổi dấu của $w$.
:::

::: solution exr:cxg-simson
Gọi $X$, $Y$, $Z$ lần lượt là các chân đường vuông góc trên $BC$, $CA$, $AB$. Theo @prop:cxg-foot với $\overline{p} = 1/p$, ta có
$$ x - y = \tfrac12(b - a)(1 - c/p) = \frac{(b - a)(p - c)}{2p}, \qquad x - z = \frac{(c - a)(p - b)}{2p} . $$
Nếu $P = B$ hoặc $P = C$ thì có hai chân trùng nhau, và không còn gì phải chứng minh. Tương tự, $P = A$ cho $y = z$. Trong các trường hợp còn lại, đặt $s = (x - y)/(x - z) = \frac{(b - a)(p - c)}{(c - a)(p - b)}$. Thay mỗi chữ bằng nghịch đảo của nó, ta được
$$ \overline{s} = \frac{(1/b - 1/a)(1/p - 1/c)}{(1/c - 1/a)(1/p - 1/b)} = \frac{(a - b)(c - p)\cdot ac \cdot pb}{ab \cdot pc \cdot (a - c)(b - p)} = s . $$
Vậy $s$ là số thực, và $Y$ nằm trên đường thẳng $XZ$ theo @prop:cxg-lines (c).
:::

::: solution exr:cxg-van-aubel
Hình vuông ở bên phải mũi tên $x \to y$ có tâm $\tfrac12(x + y) - \tfrac12 i(y - x)$: đó là trung điểm cộng với một nửa cạnh đã quay góc $90^\circ$ theo chiều kim đồng hồ. Vậy $p = \tfrac12\bigl((1 + i)a + (1 - i)b\bigr)$, và tương tự với $q$, $r$, $s$. Khi đó
$$ r - p = \tfrac12\bigl((1 + i)(c - a) + (1 - i)(d - b)\bigr) = -i(s - q) . $$
Vậy $\lvert PR \rvert = \lvert QS \rvert$. Nếu $P \ne R$ thì thương $(r - p)/(s - q) = -i$ là số thuần ảo, và $PR \perp QS$ theo @prop:cxg-lines (b). Nếu $P = R$ thì $Q = S$. Không bước nào dùng đến hình dạng của $ABCD$.
:::

::: solution exr:cxg-ptolemy
(a) Cả hai vế đều bằng $ab - ad - bc + cd$.

(b) Đặt $z = (a - b)(c - d)$ và $w = (a - d)(b - c)$. Theo (a) và @thm:plane-triangle, $\lvert AC \rvert\,\lvert BD \rvert = \lvert z + w \rvert \le \lvert z \rvert + \lvert w \rvert$, và đây là bất đẳng thức cần chứng minh.

(c) Các điểm khác nhau, nên $z \ne 0$. Khi dấu bằng xảy ra, ta có $w = tz$ với $t \ge 0$ (@thm:plane-triangle), và $t > 0$ vì $w \ne 0$. Vậy $w/z$ là số thực. Số trong @thm:cxg-concyclic cho các điểm $A$, $C$, $B$, $D$ theo thứ tự này là
$$ \frac{(b - a)(d - c)}{(b - c)(d - a)} = -\frac{z}{w} , $$
và nó là số thực. Vậy bốn điểm cùng nằm trên một đường tròn hoặc một đường thẳng. @thm:lgt-ptolemy chứng minh bất đẳng thức bằng một tam giác thùy túc, và cần xét riêng trường hợp $A$, $B$, $C$ thẳng hàng. Ở đây, một đồng nhất thức bao gồm mọi vị trí. Chương 7 còn tìm được thứ tự của các điểm khi dấu bằng xảy ra. Ở đây thứ tự đó ẩn trong điều kiện $t > 0$, và ta không tìm nó ra.
:::

::: solution exr:cxg-false-guess
Một cách kiểm tra phỏng đoán:

```go file=examples/G24/cxgeo/cxgeo_test.go region=squares
cen := func(x, y complex128) complex128 { return ((1+1i)*x + (1-1i)*y) / 2 }
guess := func(a, b, c complex128) complex128 {
    if Cross(a, b, c) < 0 {
        b, c = c, b
    }
    p, q, r := cen(b, c), cen(c, a), cen(a, b)
    one := cmplx.Abs(p + Omega*q + Omega*Omega*r)
    other := cmplx.Abs(p + Omega*Omega*q + Omega*r)
    return complex(math.Min(one, other), 0)
}
```

Việc đổi chỗ $b$ và $c$ làm cho tam giác chạy ngược chiều kim đồng hồ, nên các hình vuông ở bên phải các cạnh nằm bên ngoài tam giác. Hàm bằng 0 khi và chỉ khi $PQR$ là tam giác đều theo một trong hai chiều, hoặc chỉ là một điểm (@prop:cxg-equilateral). Phép kiểm thử `TestFalseGuess` cho giá trị lớn nhất $0.731$ trên 10,000 tam giác, nên phỏng đoán sai.

Trong chứng minh, ta coi $A$, $B$, $C$ chạy ngược chiều kim đồng hồ; nếu không, ta đổi tên $B$ và $C$ cho nhau, và việc này chỉ đổi chỗ $Q$ và $R$. Với các tâm của @exr:cxg-van-aubel, ta có $p = \tfrac12\bigl((1 + i)b + (1 - i)c\bigr)$, $q = \tfrac12\bigl((1 + i)c + (1 - i)a\bigr)$, $r = \tfrac12\bigl((1 + i)a + (1 - i)b\bigr)$. Khi đó
$$ i(r - q) = \tfrac12\bigl(-2a + (1 + i)b + (1 - i)c\bigr) = p - a . $$
Vậy $\lvert AP \rvert = \lvert QR \rvert$. Điểm $P$ nằm khác phía với $A$ đối với $BC$, nên $P \ne A$, và $AP \perp QR$ theo @prop:cxg-lines (b).
:::

::: solution exr:cxg-newton-incentre
Lấy đường tròn nội tiếp làm đường tròn đơn vị, nên $I = 0$. Gọi $P$, $Q$, $R$, $S$ lần lượt là các tiếp điểm của nó với $AB$, $BC$, $CD$, $DA$. Điểm $A$ là điểm chung của hai tiếp tuyến tại $S$ và $P$, nên $s + p \ne 0$ và $a = 2sp/(s + p)$ theo @prop:cxg-tangents-meet. Theo cùng cách đó, $b = 2pq/(p + q)$, $c = 2qr/(q + r)$ và $d = 2rs/(r + s)$. Số phức liên hợp của $a$ là $\overline{a} = 2/(s + p)$. Đặt $e_1 = p + q + r + s$ và $e_3 = pqr + pqs + prs + qrs$. Khi đó
$$ a + c = \frac{2(spq + spr + qrs + pqr)}{(s + p)(q + r)} = \frac{2e_3}{(s + p)(q + r)}, \qquad \overline{a} + \overline{c} = \frac{2e_1}{(s + p)(q + r)} . $$
Gọi $M$ và $N$ lần lượt là trung điểm của $AC$ và $BD$, với $M \ne N$. Nếu $m = 0$ hoặc $n = 0$ thì $I$ là một trong hai điểm này. Trong trường hợp còn lại, $\overline{a} + \overline{c} \ne 0$, nên $e_1 \ne 0$ và $m/\overline{m} = e_3/e_1$. Cũng phép tính này cho $n/\overline{n} = e_3/e_1$, vì $e_1$ và $e_3$ không đổi khi ta hoán vị vòng quanh các chữ cái. Vậy $m\overline{n} = \overline{m}n$ là số thực, và $m = tn$ với một số thực $t \ne 1$. Khi đó $(0 - m)/(n - m) = -t/(1 - t)$ là số thực, và $I$ nằm trên đường thẳng $MN$ theo @prop:cxg-lines (c).
:::

## Gợi ý

::: hint exr:cxg-touch-triangle
Lấy đường tròn nội tiếp làm đường tròn đơn vị. Khi đó $a = 2yz/(y + z)$, và cứ thế với $b$ và $c$, theo @prop:cxg-tangents-meet. Đặt $o = 2xyz(x + y + z)/\bigl((x + y)(y + z)(z + x)\bigr)$. Kiểm tra rằng $o - a = -2y^2z^2/\bigl((x + y)(y + z)(z + x)\bigr)$. Vậy $\lvert o - a \rvert = 2/\lvert (x + y)(y + z)(z + x) \rvert$, giá trị này như nhau với cả ba đỉnh, và $o$ là tâm đường tròn ngoại tiếp (@prop:cir-three-points). Trực tâm của $XYZ$ là $x + y + z$ theo @prop:cxg-orthocentre. Chỉ ra rằng $o/(x + y + z)$ bằng số phức liên hợp của nó. Nếu $x + y + z = 0$ thì trực tâm chính là $I$.
:::

::: hint exr:cxg-imo1975
Lấy $a = -1$, $b = 1$ và $C$ nằm phía trên trục thực, nên $A$, $B$, $C$ chạy ngược chiều kim đồng hồ. Khi đó $r = -i\tan 15^\circ = -(2 - \sqrt3)i$. Theo định lý sin trong tam giác $BCP$, $\lvert BP \rvert / \lvert BC \rvert = \sin 30^\circ/\sin 105^\circ$, và điều tương tự đúng trong tam giác $CAQ$. Với $\lambda = (1 + i)(\sqrt3 - 1)/2$, ta được $p = 1 + \overline{\lambda}(c - 1)$ và $q = -1 + \lambda(c + 1)$. Chứng minh $q - r = i(p - r)$: so sánh các hệ số của $c$, trong đó $i\overline{\lambda} = \lambda$, và các hằng số, cả hai đều bằng $(3 - \sqrt3)(-1 + i)/2$. Ngoài ra $P \ne R$, vì $p = r$ cho $c = 1 + (r - 1)/\overline{\lambda} = -\sqrt3\,i$, và điểm này nằm phía dưới trục thực.
:::

::: hint exr:cxg-imo1986
Với $\rho = \omega^2$, phép quay góc $120^\circ$ theo chiều kim đồng hồ là $P_{k+1} = \rho P_k + (1 - \rho)a_{k+1}$. Ba bước cho $P_{3m+3} = P_{3m} + t$ với $t = (1 - \rho)(a_3 + \rho a_2 + \rho^2 a_1)$, nên $P_{1986} = P_0 + 662t$. Vậy $t = 0$. Nhân $a_3 + \omega^2 a_2 + \omega a_1 = 0$ với $\omega^2$ và dùng @prop:cxg-equilateral (a).
:::
