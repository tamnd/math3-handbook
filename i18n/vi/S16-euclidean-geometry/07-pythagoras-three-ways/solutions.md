---
title: "Lời giải"
source: content/S16-euclidean-geometry/07-pythagoras-three-ways/solutions.md
source_hash: "c812c6cc"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pyt-similar
1. Cạnh huyền là $\sqrt{36 + 64} = 10$ cm. Đường cao là $6 \cdot 8 / 10 = 4.8$ cm, vì $ab = ch$. Hai đoạn của cạnh huyền là $36 / 10 = 3.6$ cm, kề với cạnh góc vuông 6, và $64 / 10 = 6.4$ cm, kề với cạnh góc vuông 8.
2. $h^2 = 1 \cdot 4 = 4$, nên $h = 2$ cm.
3. Theo @lem:pyt-foot-between: các góc ở hai đầu cạnh huyền là góc nhọn, và nếu chân đường cao nằm ngoài thì ta có một tam giác vừa có góc vuông vừa có góc tù.
:::

::: answer chk:pyt-euclid
1. $\triangle NBA$. Phép quay một phần tư vòng quanh $B$ biến $C$ thành $N$ thì biến $D$ thành $A$.
2. $AB = 13$ cm. Hình chữ nhật $AHLE$ kề với $A$ có diện tích bằng hình vuông trên $CA$, tức là 144 cm², và $HBDL$ có diện tích 25 cm². Vì $AE = 13$ nên $AH = 144 / 13 \approx 11.08$ cm.
3. Sự kiện 4, diện tích tam giác có đáy $AG$ và chiều cao $AC$, và @cor:pgm-parallel-segments cho chiều cao. Sự kiện 3 cho diện tích $b^2$ của hình vuông.
:::

::: answer chk:pyt-garfield
1. Tính như một hình thang: $\tfrac12 (3 + 4) \cdot 7 = 24.5$. Tính như ba tam giác: $6 + 6 + \tfrac12 \cdot 25 = 24.5$.
2. Hai cạnh $PU$ và $QV$ cùng vuông góc với $PQ$, nên chúng song song (@thm:pll-alternate-parallel).
3. Diện tích hình thang.
:::

::: answer chk:pyt-converse
1. $64 + 225 = 289 = 17^2$: vuông. $36 + 81 = 117 \ne 121$: không vuông. $2.25 + 4 = 6.25 = 2.5^2$: vuông. $1 + 1 = 2$: vuông.
2. $36 < 16 + 25 = 41$: nhọn. $49 > 41$: tù.
3. Ở dòng 2, để đi từ $DE^2 = a^2 + b^2$ đến $DE^2 = c^2$.
:::

::: answer chk:pyt-special
1. $s\sqrt2 = 10$, nên $s = 10 / \sqrt2 = 5\sqrt2 \approx 7.07$ cm.
2. Cạnh huyền dài 14 cm, và cạnh góc vuông còn lại dài $7\sqrt3 \approx 12.12$ cm.
3. $(35, 12, 37)$. Nó là bộ ba nguyên thủy: 37 là số nguyên tố và không chia hết 35 hay 12.
:::

::: answer chk:pyt-distance
1. $\sqrt{6^2 + 8^2} = 10$.
2. Bình phương các cạnh là $25$, $1 + 4 = 5$ và $16 + 4 = 20$. Vì $5 + 20 = 25$, tam giác là tam giác vuông, với góc vuông tại $(1, 2)$.
3. $\sqrt{1 + 1 + 1} = \sqrt3 \approx 1.73$ m.
:::

## Bài tập

::: solution exr:pyt-missing-side
(a) $c = \sqrt{81 + 144} = 15$. (b) $b = \sqrt{289 - 64} = 15$. (c) $c = \sqrt5 \approx 2.24$. (d) $a = \sqrt{100 - 36} = 8$. (e) $c = \sqrt{50} = 5\sqrt2 \approx 7.07$.
:::

::: solution exr:pyt-altitude-numbers
$AB = 20$. Theo @thm:pyt-altitude, $CH^2 = 4 \cdot 16 = 64$, nên $CH = 8$. $AC^2 = AH \cdot AB = 80$, nên $AC = 4\sqrt5 \approx 8.94$. $BC^2 = HB \cdot AB = 320$, nên $BC = 8\sqrt5 \approx 17.89$. Kiểm tra: $80 + 320 = 400 = 20^2$.
:::

::: solution exr:pyt-euclid-rectangles
$AB = \sqrt{64 + 225} = 17$ cm. Theo @thm:pyt-euclid, hình chữ nhật $AHLE$ kề với $A$ có diện tích bằng hình vuông trên $CA$, tức là 225 cm², và $HBDL$ có diện tích bằng hình vuông trên $BC$, tức là 64 cm². Cả hai hình chữ nhật đều có một cạnh 17 cm, nên $AH = 225 / 17 \approx 13.24$ cm và $HB = 64 / 17 \approx 3.76$ cm. Tổng của chúng là $289 / 17 = 17$ cm.
:::

::: solution exr:pyt-classify
Trong mỗi trường hợp, ta so sánh bình phương cạnh lớn nhất với tổng bình phương hai cạnh kia (@thm:pyt-acute-obtuse).

(a) $81 + 144 = 225$: vuông. (b) $36 + 49 = 85 < 100$: tù. (c) $100 + 576 = 676$: vuông. (d) $25 + 36 = 61 > 49$: nhọn. (e) $4 + 5 = 9$: vuông. (f) $0.49 + 5.76 = 6.25$: vuông.
:::

::: solution exr:pyt-special-numbers
(a) Mỗi cạnh góc vuông bằng $10 / \sqrt2 = 5\sqrt2 \approx 7.07$ cm.

(b) Với ký hiệu của @prop:pyt-special, $s\sqrt3 = 6$, nên $s = 6 / \sqrt3 = 2\sqrt3 \approx 3.46$ cm. Cạnh huyền là $2s = 4\sqrt3 \approx 6.93$ cm.

(c) Đường cao là $\tfrac{\sqrt3}{2} \cdot 8 = 4\sqrt3 \approx 6.93$ cm, và diện tích là $\tfrac12 \cdot 8 \cdot 4\sqrt3 = 16\sqrt3 \approx 27.7$ cm².
:::

::: solution exr:pyt-distance-points
(a) $\sqrt{5^2 + 12^2} = 13$ và $\sqrt{3^2 + 4^2} = 5$.

(b) Bình phương các cạnh là $2^2 + 4^2 = 20$ từ $(1, 0)$ đến $(3, 4)$, $4^2 + 2^2 = 20$ từ $(1, 0)$ đến $(-3, 2)$, và $6^2 + 2^2 = 40$ từ $(3, 4)$ đến $(-3, 2)$. Vì $20 + 20 = 40$, theo @thm:pyt-converse tam giác vuông tại $(1, 0)$. Nó cũng là tam giác cân.

(c) Một điểm $(x, y)$ nằm trên đường tròn khi $x^2 + y^2 = 25$. Điều này đúng với $(5, 0)$, $(3, 4)$ và $(-3, -4)$, nhưng không đúng với $(4, 4)$, ở đó $x^2 + y^2 = 32$.
:::

::: solution exr:pyt-triples-table
$(5, 1)$ cho $(24, 10, 26)$, $(5, 3)$ cho $(16, 30, 34)$, $(6, 5)$ cho $(11, 60, 61)$, và $(7, 2)$ cho $(45, 28, 53)$. Kiểm tra: $45^2 + 28^2 = 2025 + 784 = 2809 = 53^2$. Hai bộ đầu có ước chung 2, vì $m$ và $n$ đều lẻ. Hai bộ sau là nguyên thủy: 61 và 53 là số nguyên tố và không chia hết các số còn lại.
:::

::: solution exr:pyt-screen
Gọi các cạnh là $16k$ và $9k$. Khi đó $(256 + 81) k^2 = 140^2$, nên $k = 140 / \sqrt{337} \approx 7.626$ cm. Chiều rộng khoảng 122.0 cm và chiều cao khoảng 68.6 cm. Màn hình thứ hai đồng dạng với màn hình thứ nhất, với diện tích gấp đôi, nên tỉ số đồng dạng là $\sqrt2$ (@thm:smr-area-ratio). Kích thước của nó là $140\sqrt2 \approx 198$ cm.
:::

::: solution exr:pyt-ladder
(a) $\sqrt{5^2 - 1.4^2} = \sqrt{25 - 1.96} = \sqrt{23.04} = 4.8$ m.

(b) Bây giờ chân thang cách tường 2 m, và đầu thang ở độ cao $\sqrt{25 - 4} = \sqrt{21} \approx 4.58$ m. Đầu thang trượt xuống khoảng 0.22 m, ít hơn nhiều so với 0.6 m. Độ thay đổi của hai cạnh góc vuông không bằng nhau, vì đại lượng không đổi là tổng bình phương của chúng, chứ không phải tổng của chúng.
:::

::: solution exr:pyt-rhombus
Hình thoi là một hình bình hành, nên hai đường chéo cắt nhau tại trung điểm của mỗi đường (@thm:pgm-properties), và chúng vuông góc với nhau (@thm:pgm-rectangle-rhombus). Chúng chia hình thoi thành bốn tam giác vuông có hai cạnh góc vuông 5 cm và 12 cm. Vậy cạnh hình thoi là $\sqrt{25 + 144} = 13$ cm, và diện tích là $4 \cdot \tfrac12 \cdot 5 \cdot 12 = 120$ cm², bằng nửa tích hai đường chéo.
:::

::: solution exr:pyt-isosceles-height
(a) Đường cao kẻ từ đỉnh gặp cạnh đáy tại trung điểm của nó (@prop:iso-apex-line). Nó chia tam giác thành hai tam giác vuông có cạnh huyền 13 và một cạnh góc vuông 5, nên đường cao bằng 12 và diện tích là $\tfrac12 \cdot 10 \cdot 12 = 60$.

(b) Diện tích cũng bằng nửa tích của một cạnh bên với đường cao ứng với nó: $\tfrac12 \cdot 13 \cdot h = 60$, nên $h = 120 / 13 \approx 9.23$.

(c) Các góc lớn nhất đối diện với các cạnh 13: $169 < 169 + 100$, nên chúng là góc nhọn. Góc ở đỉnh đối diện với cạnh 10: $100 < 169 + 169$, nên nó là góc nhọn. Tam giác là tam giác nhọn.
:::

::: solution exr:pyt-rhs-again
Cho hai tam giác $ABC$ và $DEF$ vuông tại $C$ và $F$, với $AB = DE$ và $AC = DF$. Theo định lý Pythagore, $BC^2 = AB^2 - AC^2 = DE^2 - DF^2 = EF^2$, nên $BC = EF$. Khi đó c.c.c (@thm:cgr-sss) cho $\triangle ABC \cong \triangle DEF$. Chứng minh này không phải là lập luận vòng quanh, vì chứng minh của @thm:pyt-similar không dùng trường hợp cạnh huyền-cạnh góc vuông. Nó dùng tổng các góc, trường hợp g.g và định lý Thales, và các chứng minh của chúng ở Chương 3, 5 và 6 cũng không dùng trường hợp cạnh huyền-cạnh góc vuông.
:::

::: solution exr:pyt-thirty-converse
Cho tam giác $ABC$ vuông tại $C$ và $BC = \tfrac12 AB$. Như trong chứng minh của @prop:pyt-special, chọn $D$ trên tia đối của tia $CB$ với $CD = CB$. Theo c.g.c, $\triangle ACB \cong \triangle ACD$, nên $AD = AB$. Ngoài ra $BD = 2BC = AB$. Vậy tam giác $ABD$ đều, và $\angle B = 60^\circ$ (@cor:pll-angle-facts). Hai góc nhọn của tam giác $ABC$ có tổng bằng $90^\circ$, nên $\angle A = 30^\circ$, và đây là góc đối diện với $BC$.
:::

::: solution exr:pyt-rearrange
Trong cả hai hình, bốn bản sao của tam giác nằm trong hình vuông cạnh $a + b$, không chồng lên nhau. Vậy các phần không bị che có cùng diện tích $(a + b)^2 - 2ab$. Trong @fig:pyt-garfield (b), phần không bị che là một hình vuông cạnh $c$, còn trong hình mới, nó là một hình vuông cạnh $a$ và một hình vuông cạnh $b$. Vậy $c^2 = a^2 + b^2$. Hình vẽ không cho thấy phần không bị che ở @fig:pyt-garfield (b) là hình vuông: bốn góc của nó là góc vuông vì hai góc nhọn của tam giác có tổng bằng $90^\circ$ (@pit:pyt-picture-proof).
:::

::: solution exr:pyt-midpoint-hypotenuse
Trung điểm là $M = (\tfrac{b}{2}, \tfrac{a}{2})$. Theo @cor:pyt-distance,
$$ MA^2 = \left(\tfrac{b}{2}\right)^2 + \left(\tfrac{a}{2}\right)^2, \quad MB^2 = \left(\tfrac{b}{2}\right)^2 + \left(\tfrac{a}{2}\right)^2, \quad MC^2 = \left(\tfrac{b}{2}\right)^2 + \left(\tfrac{a}{2}\right)^2 . $$
Vậy $MA = MB = MC = \tfrac12 \sqrt{a^2 + b^2} = \tfrac{c}{2}$. Đường tròn đường kính $AB$ có tâm $M$ và bán kính $\tfrac{c}{2}$, nên nó đi qua $C$: đỉnh góc vuông nằm trên đường tròn nhận cạnh huyền làm đường kính.
:::

::: solution exr:pyt-acute-range
(a) Theo bất đẳng thức tam giác (@thm:iso-triangle-inequality), $12 - 5 < x < 12 + 5$, nên $x$ là một trong các số $8, 9, \ldots, 16$.

(b) Nếu $x \le 12$ thì cạnh lớn nhất là 12, và góc đối diện với nó là góc nhọn khi $144 < 25 + x^2$, tức là $x^2 > 119$, nên khi $x = 11$ và $x = 12$. Nó không bao giờ là góc vuông, vì 119 không phải là số chính phương. Nếu $x \ge 13$ thì cạnh lớn nhất là $x$, và ta so sánh $x^2$ với $169$: vuông khi $x = 13$, tù khi $x = 14$, 15 và 16. Vậy tam giác vuông khi $x = 13$, nhọn khi $x = 11$ và 12, và tù khi $x = 8$, 9, 10, 14, 15 và 16.
:::

::: hint exr:pyt-bhaskara
Mỗi cạnh của hình vuông nhỏ là một phần của một cạnh góc vuông dài $b$, sau khi cắt đi cạnh góc vuông ngắn $a$ của tam giác kế tiếp. Với các góc của hình vuông nhỏ, hãy dùng các góc vuông của các tam giác.
:::

::: solution exr:pyt-bhaskara
(a) Dọc theo cạnh góc vuông dài của mỗi tam giác là cạnh góc vuông ngắn của tam giác kế tiếp, bắt đầu từ cùng một đỉnh của hình vuông lớn, vì các góc tại đỉnh đó có tổng bằng $90^\circ$. Phần còn lại của cạnh góc vuông dài, có độ dài $b - a$, là một cạnh của hình vuông nhỏ. Các góc của hình vuông nhỏ là góc vuông, vì mỗi góc đối đỉnh hoặc kề bù với một góc vuông của một tam giác.

(b) $c^2 = 2ab + b^2 - 2ab + a^2 = a^2 + b^2$.

(c) Hình vuông nhỏ thu lại thành một điểm, và bốn tam giác lấp đầy hình vuông lớn. Khi đó $c^2 = 2a^2$, chính là @prop:pyt-special (a).
:::

::: hint exr:pyt-parallelogram-law
Với (a), đặt $A = (0, 0)$, $B = (p, 0)$ và $D = (q, r)$. Với (b), kéo dài đường trung tuyến quá trung điểm một đoạn bằng chính nó.
:::

::: solution exr:pyt-parallelogram-law
(a) Với $A = (0, 0)$, $B = (p, 0)$ và $D = (q, r)$, đỉnh thứ tư là $C = (p + q, r)$. Theo @cor:pyt-distance,
$$ AC^2 + BD^2 = (p + q)^2 + r^2 + (q - p)^2 + r^2 = 2p^2 + 2q^2 + 2r^2 . $$
Ở đây $AB^2 = p^2$ và $BC^2 = AD^2 = q^2 + r^2$, nên tổng bằng $2AB^2 + 2BC^2$.

(b) Gọi tam giác là $PQR$ với $PQ = c$, $QR = a$, $RP = b$, và gọi $M$ là trung điểm của $PQ$, nên $RM = m$. Chọn $S$ trên tia đối của tia $MR$ với $MS = MR$. Hai đường chéo $PQ$ và $RS$ của $PRQS$ cắt nhau tại trung điểm của mỗi đường, nên nó là hình bình hành (@thm:pgm-tests), có các cạnh $a$, $b$ và các đường chéo $c$, $2m$. Theo (a), $c^2 + 4m^2 = 2a^2 + 2b^2$.
:::

::: hint exr:pyt-flag
Đặt hình chữ nhật lên hệ trục: $A = (0, 0)$, $B = (w, 0)$, $C = (w, h)$, $D = (0, h)$, và $P = (x, y)$.
:::

::: solution exr:pyt-flag
Theo @cor:pyt-distance,
$$ PA^2 + PC^2 = x^2 + y^2 + (x - w)^2 + (y - h)^2, \qquad PB^2 + PD^2 = (x - w)^2 + y^2 + x^2 + (y - h)^2 . $$
Hai tổng có cùng bốn số hạng.
:::

::: hint exr:pyt-perp-diagonals
Hai đường chéo chia tứ giác thành bốn tam giác vuông có chung đỉnh $O$.
:::

::: solution exr:pyt-perp-diagonals
Các tam giác $AOB$, $BOC$, $COD$ và $DOA$ vuông tại $O$. Theo định lý Pythagore, $AB^2 = OA^2 + OB^2$, $BC^2 = OB^2 + OC^2$, $CD^2 = OC^2 + OD^2$ và $DA^2 = OD^2 + OA^2$. Vậy
$$ AB^2 + CD^2 = OA^2 + OB^2 + OC^2 + OD^2 = BC^2 + DA^2 . $$
:::

::: hint exr:pyt-lunes
Nửa hình tròn dựng trên một đoạn thẳng có độ dài $s$ có diện tích $\tfrac{\pi}{8} s^2$. Với (b), hãy tính theo hai cách diện tích của hình gồm tam giác và hai nửa hình tròn nhỏ.
:::

::: solution exr:pyt-lunes
(a) Các nửa hình tròn có diện tích $\tfrac{\pi}{8} a^2$, $\tfrac{\pi}{8} b^2$ và $\tfrac{\pi}{8} c^2$, và theo định lý Pythagore $\tfrac{\pi}{8} a^2 + \tfrac{\pi}{8} b^2 = \tfrac{\pi}{8} c^2$.

(b) Gọi $T$ là diện tích tam giác và $L$ là tổng diện tích hai hình trăng khuyết. Tam giác cùng hai nửa hình tròn nhỏ là cùng một hình với nửa hình tròn lớn cùng hai hình trăng khuyết. Vậy $T + \tfrac{\pi}{8} a^2 + \tfrac{\pi}{8} b^2 = \tfrac{\pi}{8} c^2 + L$, và theo (a), $L = T$. Hippocrates ở Chios, vào thế kỷ thứ năm trước Công nguyên, đã tìm ra diện tích của một hình trăng khuyết như vậy cho tam giác vuông cân, diện tích chính xác đầu tiên của một miền giới hạn bởi các cung tròn [@oconnor1999hc]. Ibn al-Haytham, vào khoảng năm 1000, đã viết về diện tích của những hình trăng khuyết như vậy, và mệnh đề cho mọi tam giác vuông thường được gán cho ông [@oconnor1999ah].
:::

::: hint exr:pyt-even-leg
Với (b), nếu $x$ và $y$ đều lẻ thì $x^2 + y^2$ chia cho 4 dư bao nhiêu?
:::

::: solution exr:pyt-even-leg
(a) $(2k + 1)^2 = 4(k^2 + k) + 1$ và $(2k)^2 = 4k^2$.

(b) Nếu $x$ và $y$ đều lẻ thì $x^2 + y^2$ chia cho 4 dư 2. Theo (a), không số chính phương nào như vậy. Vậy $x$ hoặc $y$ là số chẵn.

(c) Nếu $x$ và $y$ đều chẵn thì $z^2$ chẵn, nên $z$ chẵn, và 2 là một ước chung. Điều này không thể xảy ra trong một bộ ba nguyên thủy, nên theo (b) có đúng một trong hai số $x$ và $y$ là số chẵn. Khi đó $z^2 = x^2 + y^2$ chia cho 4 dư 1, nên $z$ là số lẻ.
:::

::: hint exr:pyt-spider
Có ba cách trải hai mặt thành một hình chữ nhật, tùy theo cạnh mà đường đi cắt qua. Trong mỗi cách, đường đi là đường chéo của một hình chữ nhật.
:::

::: solution exr:pyt-spider
Đường đi đi từ một mặt sang một mặt kề với nó. Trải hai mặt thành một hình chữ nhật; đường đi ngắn nhất là đường chéo của hình chữ nhật đó. Ba hình chữ nhật có thể có là $6 \times (4 + 3)$, $4 \times (6 + 3)$ và $3 \times (6 + 4)$, với các đường chéo $\sqrt{36 + 49} = \sqrt{85} \approx 9.22$ m, $\sqrt{16 + 81} = \sqrt{97} \approx 9.85$ m và $\sqrt{9 + 100} = \sqrt{109} \approx 10.44$ m. Đường đi ngắn nhất dài khoảng 9.22 m: băng qua sàn nhà rồi leo lên bức tường dài. Đường chéo của căn phòng là $\sqrt{36 + 16 + 9} = \sqrt{61} \approx 7.81$ m.
:::

::: hint exr:pyt-all-triples
Viết $y^2 = (z - x)(z + x)$. Chứng minh rằng $z - x$ và $z + x$ là số chẵn, và $\tfrac{z + x}{2}$ và $\tfrac{z - x}{2}$ không có ước chung. Tích của chúng là số chính phương $(\tfrac{y}{2})^2$, nên mỗi số là một số chính phương: $\tfrac{z + x}{2} = m^2$ và $\tfrac{z - x}{2} = n^2$.
:::
