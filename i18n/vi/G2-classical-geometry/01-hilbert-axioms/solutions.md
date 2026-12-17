---
title: Lời giải
source: content/G2-classical-geometry/01-hilbert-axioms/solutions.md
source_hash: "e819d174"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hax-euclid
1. Không. Một điểm chung có $y = x$ và $2x^2 = 1$, nên $x^2 = 1/2$, và không số hữu tỉ nào có bình phương này.
2. Có một đường thẳng $\ell$ và một điểm $P$ không nằm trên $\ell$ sao cho có ít nhất hai đường thẳng đi qua $P$ song song với $\ell$.
3. Khái niệm chung thứ nhất: những thứ cùng bằng một thứ thì bằng nhau. Nó biến $AC = AB$ và $BC = AB$ thành $AC = BC$.
:::

::: answer chk:hax-incidence
1. Có. Các cặp lấy từ $\{ 1, 2, 3 \}$ nằm trên đường thẳng thứ nhất, và các cặp chứa $4$ nằm trên ba đường thẳng kia, mỗi cặp trên một đường thẳng. Mỗi đường thẳng có hai điểm, và $1$, $2$, $4$ không thẳng hàng. Không có đường song song: đường thẳng thứ nhất gặp mỗi đường thẳng khác, và ba đường thẳng kia gặp nhau tại $4$.
2. Đường thẳng $\{ B, C \}$.
3. I1. Hai điểm xuyên tâm đối, chẳng hạn hai cực, nằm trên vô hạn đường tròn lớn.
:::

::: answer chk:hax-betweenness
1. Các điểm $(1, 1)$ và $(3, 3)$. Điểm $(-1, -1)$ không nằm trên tia, vì $(0, 0)$ nằm giữa nó và $(2, 2)$.
2. Trong $\mathbb{R}^2$, lấy $A = (0, 0)$, $B = (2, 0)$, $C = (0, 2)$ và đường thẳng $y = x$. Nó gặp $AB$ và $AC$ tại $A$ và gặp $BC$ tại $(1, 1)$. Bổ đề giả thiết rằng đường thẳng không đi qua đỉnh nào.
3. Chúng ở cùng phía, vì một đường thẳng chỉ có hai phía.
:::

::: answer chk:hax-congruence
1. C1. Nó cho đúng một điểm như vậy trên tia, khác $C$.
2. $AB \cong AC$ và $BM \cong CM$. Các góc tại $B$ và $C$ bằng nhau theo @thm:hax-isosceles, và chúng là các góc $\angle ABM$ và $\angle ACM$. Vậy c.g.c cho $ABM \cong ACM$.
3. Góc ngoài tại $C$ là góc bù của một góc vuông, nên nó là một góc vuông, và theo @thm:hax-exterior-angle nó lớn hơn góc tại $A$.
:::

::: answer chk:hax-neutral
1. Số đo của nó nhiều nhất là $180 - 40 - 75 = 65$. Trong $\mathbb{R}^2$, nó đúng bằng $65$.
2. Góc tại $A$ là $\angle CAM = 30$, góc tại $E$ bằng $\angle BAM = 30$, và góc tại $C$ là $60 + 60 = 120$.
3. Nó cần một số tự nhiên $n$ với $\alpha / 2^n < \varepsilon$. Một số $n$ như vậy tồn tại với các số thực dương. Trong một trường có các phần tử dương vô cùng bé, nó có thể không tồn tại.
:::

::: answer chk:hax-cartesian
1. $d_T = 3 + 2 = 5$, và khoảng cách Euclid là $\sqrt{9 + 4} = \sqrt{13}$.
2. Với $f(x, y) = 2x - y - 1$, $f(0, 0) = -1$ và $f(2, 1) = 2$. Hai giá trị trái dấu, nên có; điểm chung là $(2/3, 1/3)$.
3. Tia là $(s, 2s)$ với $s \ge 0$, và $d_T = 3s = 6$ cho $(2, 4)$.
:::

::: answer chk:hax-finite-models
1. $25$ điểm, $30$ đường thẳng, và $6$ đường thẳng đi qua mỗi điểm.
2. Đường song song có hệ số góc $3$, nên nó là $y = 3x + b$ với $2 = 3 + b$. Do đó $b = -1 = 4$, và đường thẳng là $y = 3x + 4$.
3. $a \cdot a = a + 1$. Tiếp theo, $(a + 1)^2 = a^2 + 2a + 1 = a^2 + 1 = a$. Cuối cùng, $a(a + 1) = 1$, nên nghịch đảo của $a$ là $a + 1$.
:::

## Bài tập

::: solution exr:hax-four-point
Cho $\{ X, Y \}$ là một đường thẳng và $P$ là một điểm nằm ngoài nó, và cho $Q$ là điểm thứ tư. Các đường thẳng đi qua $P$ là $PX$, $PY$ và $PQ$. Hai đường đầu gặp $\{ X, Y \}$, còn $\{ P, Q \}$ thì không. Vậy có đúng một đường song song. Các lớp đường thẳng song song là $\{ AB, CD \}$, $\{ AC, BD \}$ và $\{ AD, BC \}$.
:::

::: solution exr:hax-two-lines
Nếu hai đường thẳng phân biệt có hai điểm chung $A \ne B$, thì có hai đường thẳng cùng chứa $A$ và $B$. Điều này mâu thuẫn với tính duy nhất trong I1.
:::

::: solution exr:hax-point-two-lines
Cho $P$ là một điểm. Theo I3, có một điểm $Q \ne P$, và I1 cho đường thẳng $PQ$. Theo I3, không phải mọi điểm đều nằm trên $PQ$, nên có một điểm $R$ nằm ngoài nó. Đường thẳng $PR$ khác $PQ$, và cả hai đều đi qua $P$.
:::

::: solution exr:hax-f3-plane
Các đường thẳng đi qua $(0, 0)$ là $y = 0$ với $(0, 0)$, $(1, 0)$, $(2, 0)$; $y = x$ với $(0, 0)$, $(1, 1)$, $(2, 2)$; $y = 2x$ với $(0, 0)$, $(1, 2)$, $(2, 1)$; và $x = 0$ với $(0, 0)$, $(0, 1)$, $(0, 2)$. Với phần thứ hai, $m = (0 - 1)/(2 - 1) = -1 = 2$ và $b = 1 - 2 = 2$, nên đường thẳng là $y = 2x + 2$, với các điểm $(0, 2)$, $(1, 1)$, $(2, 0)$.
:::

::: solution exr:hax-seven-points
Cho $P$ là một điểm. Có một đường thẳng $\ell$ không đi qua $P$. Thật vậy, lấy ba điểm $A$, $B$, $C$ không thẳng hàng. Nếu các đường thẳng $AB$ và $AC$ cùng chứa $P \ne A$, thì chúng trùng nhau. Vậy một trong các đường thẳng $AB$, $AC$, $BC$ không đi qua $P$, hoặc $P = A$ và $BC$ không đi qua nó.

Mỗi đường thẳng đi qua $P$ gặp $\ell$ tại một điểm, và hai đường thẳng đi qua $P$ gặp $\ell$ tại hai điểm khác nhau, vì nếu không chúng sẽ trùng nhau. Mỗi điểm $Q$ của $\ell$ cho đường thẳng $PQ$. Vậy có đúng ba đường thẳng đi qua $P$. Mỗi điểm khác $P$ nằm trên đúng một trong số chúng, và mỗi đường có hai điểm khác $P$. Vậy có $1 + 3 \cdot 2 = 7$ điểm. Mỗi điểm nằm trên ba đường thẳng và mỗi đường thẳng có ba điểm, nên số $L$ các đường thẳng thỏa mãn $3L = 7 \cdot 3$, và $L = 7$.
:::

::: solution exr:hax-isosceles-converse
So sánh $ABC$ với cùng tam giác đó đọc thành $ACB$. Cạnh $BC$ ứng với $CB$, góc tại $B$ ứng với góc tại $C$, và góc tại $C$ ứng với góc tại $B$. Các cặp này bằng nhau, nên g.c.g cho $ABC \cong ACB$. Nói riêng, $AB \cong AC$.
:::

::: solution exr:hax-summit-angles
Các tam giác $DAB$ và $CBA$ có $AD \cong BC$, cạnh chung $AB$, và các góc vuông tại $A$ và $B$. Theo c.g.c, $BD \cong AC$. Khi đó các tam giác $ADC$ và $BCD$ có $AD \cong BC$, cạnh chung $CD$, và $AC \cong BD$. Theo c.c.c, chúng bằng nhau, nên $\angle ADC \cong \angle BCD$.
:::

::: solution exr:hax-taxicab-circle
1. Tập đó là $\lvert x \rvert + \lvert y \rvert = 1$. Trong góc phần tư thứ nhất, nó là đoạn thẳng $x + y = 1$ từ $(1, 0)$ đến $(0, 1)$, và các góc phần tư khác cho ba cạnh còn lại. Nó là một hình vuông có các đỉnh $(1, 0)$, $(0, 1)$, $(-1, 0)$, $(0, -1)$.
2. Lấy các tâm $(0, 0)$ và $(1, 1)$. Cả hai đường tròn đều chứa đoạn thẳng $x + y = 1$ với $0 \le x \le 1$: đường thứ nhất theo phần 1, và đường thứ hai vì ở đó $\lvert x - 1 \rvert + \lvert y - 1 \rvert = 2 - x - y = 1$.
:::

::: solution exr:hax-n-squared
Cho $P$ là một điểm. Theo phần 2, có $n + 1$ đường thẳng đi qua $P$, và theo phần 1, mỗi đường có $n - 1$ điểm khác $P$. Hai đường thẳng trong số này chỉ có chung điểm $P$, và mỗi điểm $Q \ne P$ nằm trên đường thẳng $PQ$. Vậy có $1 + (n + 1)(n - 1) = n^2$ điểm.
:::

::: solution exr:hax-crossbar-proof
Theo B2, có một điểm $E$ với $A$ nằm giữa $C$ và $E$. Đường thẳng $AD$ không đi qua điểm nào trong $E$, $B$, $C$, vì nó chỉ gặp các đường thẳng $AC$ và $AB$ tại $A$. Nó gặp đoạn thẳng $EC$ tại $A$. Theo tiên đề Pasch, nó gặp đoạn thẳng $EB$ hoặc đoạn thẳng $BC$. Cho $r$ là tia từ $A$ qua $D$, và $r'$ là tia đối của nó.

Các điểm của $r$ khác $A$ nằm ở phía của đường thẳng $AB$ chứa $D$, do đó chứa $C$. Các điểm của đoạn thẳng $EB$ khác $B$ nằm ở phía của $AB$ chứa $E$, tức là phía kia. Vậy $r$ không gặp $EB$. Các điểm của $r'$ khác $A$ nằm ở phía của $AB$ khác phía của $C$, và các điểm của $BC$ khác $B$ nằm ở phía của $C$; vậy $r'$ không gặp $BC$. Tương tự, với đường thẳng $AC$, $r'$ nằm ở phía khác phía của $B$, trong khi $EB$ bỏ đi $E$ nằm ở phía của $B$; vậy $r'$ không gặp $EB$.

Vậy đường thẳng $AD$ gặp $BC$, tại một điểm của $r$. Điểm này không phải là $B$ hay $C$, vì không điểm nào trong hai điểm đó nằm trên đường thẳng $AD$, nên nó nằm giữa $B$ và $C$.
:::

::: solution exr:hax-summit-obtuse
Đường chéo $AC$ cắt $ABCD$ thành các tam giác $ABC$ và $ACD$. Vì nó nằm trong miền trong của các góc tại $A$ và $C$, bốn góc của $ABCD$ có cùng tổng với sáu góc của hai tam giác. Theo @thm:hax-saccheri-legendre, tổng này nhiều nhất là $360$. Các góc tại $A$ và $B$ là $90$, và các góc trên bằng nhau theo @exr:hax-summit-angles, với số đo $\gamma$. Vậy $180 + 2\gamma \le 360$, và $\gamma \le 90$.
:::

::: solution exr:hax-rectangle
1. Như trong @exr:hax-summit-obtuse, tổng các góc của tứ giác là tổng các góc của hai tam giác, giờ bằng $360$. Vậy $180 + 2\gamma = 360$, và các góc trên là góc vuông.
2. Một đường chéo cắt hình chữ nhật thành hai tam giác. Tổng các góc của mỗi tam giác nhiều nhất là $180$ và hai tổng cộng lại bằng $360$, nên cả hai đều bằng $180$. Theo sự kiện đã dẫn, mỗi tam giác có tổng các góc $180$.
:::

::: solution exr:hax-pasch-independent
1. Các điểm và các đường thẳng là của $\mathbb{R}^2$, nên I1 đến I3 đúng. Trên mỗi đường thẳng, quan hệ nằm giữa đến từ thứ tự của $\mathbb{R}$ qua một song ánh: tham số trên các đường thẳng thông thường, và $s \mapsto \varphi(s)$ trên $m$. B1 và B3 là các sự kiện về ba số thực phân biệt. Với B2 trên $m$, cho $P(r) \ne P(s)$, lấy $u$ với $\varphi(u) = 2\varphi(s) - \varphi(r)$, số này tồn tại vì $\varphi$ là một song ánh.
2. Đường thẳng $\ell$ không đi qua điểm nào trong $A$, $B$, $C$, và nó gặp $AB$ tại $(0, 0)$. Đường thẳng $BC$ là $y = -1$, không gặp $\ell$. Đường thẳng $AC$ là $m$, với $A = P(0)$ và $C = P(2)$, và nó gặp $\ell$ tại $P(1)$. Bây giờ $\varphi(1) = 3$ không nằm giữa $\varphi(0) = 0$ và $\varphi(2) = 2$, nên $P(1)$ không thuộc đoạn thẳng $AC$.
:::

::: solution exr:hax-separation-collinear
Viết $\sim$ như trong chứng minh của @thm:hax-plane-separation. Như ở đó, chọn một điểm $D$ của $\ell$ nằm ngoài $m$ và một điểm $E$ với $A$ nằm giữa $D$ và $E$. Khi đó $A \sim E$ và $E$ nằm ngoài $m$. Vì $A \not\sim B$ và $A \sim E$, tính bắc cầu cho $E \not\sim B$. Các điểm $E$, $B$, $C$ không thẳng hàng, và $\ell$ gặp $EB$ và $BC$, nên theo @lem:hax-pasch-two-sides nó không gặp $EC$, và $E \sim C$. Khi đó $A \sim E \sim C$ cho $A \sim C$.
:::

::: hint exr:hax-affine-search
Một mặt phẳng afin cấp $3$ có $12$ đường thẳng, mỗi đường $3$ điểm. Thêm từng đường thẳng một: đường thẳng tiếp theo chứa cặp điểm đầu tiên mà chưa đường thẳng nào chứa, và một đường thẳng bị loại khi nó làm một cặp được chứa hai lần. Việc tìm kiếm cho $840$ mặt phẳng trên các điểm $0$ đến $8$, và tất cả chúng đều đẳng cấu với mặt phẳng trên $\mathbb{F}_3$. Với cấp $4$, trước hết cố định năm đường thẳng đi qua $0$ và một lớp đường song song. Khi đó việc tìm kiếm cho thấy mỗi mặt phẳng cấp $4$ đều đẳng cấu với mặt phẳng trên trường có bốn phần tử.
:::

::: hint exr:hax-pasch-interior
Theo @thm:hax-crossbar, tia từ $A$ qua $D$ gặp $BC$ tại một điểm $F$, và $D$ nằm giữa $A$ và $F$. Nếu $F$ nằm trên đường thẳng, thì đường thẳng gặp $BC$. Nếu không, áp dụng tiên đề Pasch cho tam giác $ABF$. Sau đó dùng @lem:hax-pasch-two-sides.
:::

::: hint exr:hax-saccheri-acute
c.g.c cho $DAM$ và $CBM$, rồi c.c.c cho $DNM$ và $CNM$, cho thấy $MN$ vuông góc với $CD$, và cũng vuông góc với $AB$. Vậy $AMND$ có các góc vuông tại $A$, $M$, $N$ và một góc nhọn tại $D$. Nếu $ND \cong MA$, thì $AMND$ là một tứ giác Saccheri có đáy $MN$, nên các góc của nó tại $A$ và $D$ bằng nhau, điều này sai. Nếu $ND$ ngắn hơn, lấy $A'$ nằm giữa $M$ và $A$ với $MA' \cong ND$. Trong tứ giác Saccheri $MNDA'$, góc tại $A'$ là một góc ngoài của tam giác $AA'D$, nên nó lớn hơn một góc vuông. Nhưng nó bằng $\angle NDA'$, góc này nhỏ hơn góc nhọn tại $D$.
:::

::: hint exr:hax-non-archimedean
1. $n$ đoạn thẳng kết thúc tại $(n, 0)$, và $n < t$ với mỗi $n$.
2. Dùng quy nạp với $s_1 = 1/t$. Bước đi từ $s_k \le 2k/t$ đến $s_{k+1} \le 2(k + 1)/t$ quy về $4k(k + 1) \le t^2$.
3. Một số đo độ sẽ cho $\alpha$ một số đo $x > 0$. Các góc của phần 2 có tang nhỏ hơn $1$, nên chúng nhỏ hơn $45$, và $kx < 45$ với mỗi $k$. Không số thực dương nào làm được điều này.
:::
