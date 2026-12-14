---
title: Lời giải
source: content/S23-vectors-and-complex-numbers/01-arrows-that-add/solutions.md
source_hash: "5db87b9b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:moves-and-arrows
1. Đúng. Cả hai đều đi 3 bước sang trái và 2 bước xuống dưới.
2. $\overrightarrow{AB} = \overrightarrow{DC}$ và $\overrightarrow{AD} = \overrightarrow{BC}$ là đúng. $\overrightarrow{AB} = \overrightarrow{CD}$ là sai: $\overrightarrow{CD}$ chỉ theo hướng ngược lại.
3. $\overrightarrow{PQ} = \overrightarrow{RS}$, theo @prop:equal-arrows-midpoint với các điểm $P$, $Q$, $R$, $S$ đóng vai trò của $A$, $B$, $C$, $D$.
:::

::: answer chk:adding-arrows
1. $\overrightarrow{PP} = \mathbf{0}$.
2. $\overrightarrow{AB}$, theo @eq:difference.
3. 10 N, vì $\sqrt{6^2 + 8^2} = 10$.
4. Không. Giả sử $\lVert \mathbf{u} \rVert = 2$ và $\lVert \mathbf{v} \rVert = 5$. Các mũi tên của $\mathbf{u}$, $\mathbf{v}$ và $\mathbf{u} + \mathbf{v}$ nối đuôi nhau tạo thành một tam giác (có thể bị dẹt), nên $5 \le 2 + \lVert \mathbf{u} + \mathbf{v} \rVert$, và tổng có độ dài ít nhất là 3.
:::

::: answer chk:stretching-arrows
1. $\lVert -3\mathbf{v} \rVert = 6$ và $\lVert \tfrac{1}{4}\mathbf{v} \rVert = \tfrac{1}{2}$.
2. Có: $2\mathbf{u} - 6\mathbf{v} = -2(-\mathbf{u} + 3\mathbf{v})$.
3. $-\mathbf{u} + 9\mathbf{v}$.
4. Trên đường thẳng $AB$, ở phía của $A$ không chứa $B$, và xa $A$ gấp đôi so với $B$.
:::

::: answer chk:combinations
1. $\mathbf{u} + 1.5\,\mathbf{v}$.
2. $a - 1 = 3$ và $2 = b$, nên $a = 4$ và $b = 2$, theo tính duy nhất trong @thm:two-directions.
3. $\tfrac{1}{2}(\mathbf{b} + \mathbf{c})$.
4. $\sqrt{5^2 - 3^2} = 4$ km/h.
:::

## Bài tập

::: solution exr:read-arrows-grid
(a) $\overrightarrow{GH} = -\overrightarrow{AB}$: nó đi 3 bước sang trái và 2 bước xuống dưới, tức là dịch chuyển ngược lại.

(b) Không. Theo @prop:collinear-points, các mũi tên vẽ từ $A$ của các bội của $\overrightarrow{AB}$ kết thúc trên đường thẳng $AB$, mà các điểm lưới trên đó là 3 bước sang phải và 2 bước lên trên, 6 bước sang phải và 4 bước lên trên, và cứ thế. Mũi tên của $\overrightarrow{EF}$ vẽ từ $A$ kết thúc ở điểm 2 bước sang phải và 3 bước lên trên, điểm này không nằm trên đường thẳng đó.

(c) $X$ cách $A$ 2 bước sang phải và 3 bước lên trên.
:::

::: solution exr:vector-or-point
(a) Một điểm. (b) Một vectơ: quãng đi bộ có độ dài và hướng, và nó có thể bắt đầu ở bất kỳ đâu. (c) Một số. (d) Một vectơ. (e) Một điểm. (f) Một vectơ. (g) Một điểm. (h) Một vectơ.

Người chấm bài tìm lý do ở (b) và (h): một dịch chuyển không cho biết nó bắt đầu từ đâu.
:::

::: solution exr:simplify-sums
(a) $\overrightarrow{AD}$, dùng quy tắc ba điểm hai lần.

(b) $\overrightarrow{CB}$, theo @eq:difference với $A$ đóng vai trò của $O$.

(c) Đổi thứ tự: $\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CA} = \overrightarrow{AA} = \mathbf{0}$.

(d) $\overrightarrow{OA} - \overrightarrow{OB} = \overrightarrow{BA}$, và $\overrightarrow{BA} + \overrightarrow{AC} = \overrightarrow{BC}$.
:::

::: solution exr:solve-for-x
Trừ $\mathbf{u}$ ở cả hai vế: $2\mathbf{x} = 4\mathbf{u} - 3\mathbf{v}$. Nhân với $\tfrac{1}{2}$: $\mathbf{x} = 2\mathbf{u} - \tfrac{3}{2}\mathbf{v}$. Thử lại: $2(2\mathbf{u} - \tfrac{3}{2}\mathbf{v}) + \mathbf{u} = 4\mathbf{u} - 3\mathbf{v} + \mathbf{u} = 5\mathbf{u} - 3\mathbf{v}$.
:::

::: solution exr:hexagon-vectors
Sáu tam giác $OAB$, $OBC$, ... đều là tam giác đều, nên $OABC$ là một hình thoi, do đó là một hình bình hành. Theo quy tắc hình bình hành, $\overrightarrow{OA} + \overrightarrow{OC} = \overrightarrow{OB}$, nên $\overrightarrow{OC} = \mathbf{v} - \mathbf{u}$. Theo @eq:difference, $\overrightarrow{AB} = \overrightarrow{OB} - \overrightarrow{OA} = \mathbf{v} - \mathbf{u}$. Đỉnh $D$ đối diện với $A$, nên $\overrightarrow{OD} = -\mathbf{u}$ và $\overrightarrow{AD} = -\mathbf{u} - \mathbf{u} = -2\mathbf{u}$. Đỉnh $E$ đối diện với $B$, nên $\overrightarrow{OE} = -\mathbf{v}$ và $\overrightarrow{EC} = \overrightarrow{OC} - \overrightarrow{OE} = 2\mathbf{v} - \mathbf{u}$.
:::

::: solution exr:quadrilateral-midpoints
Cố định một điểm $O$ và gọi $\mathbf{a}$, $\mathbf{b}$, $\mathbf{c}$, $\mathbf{d}$ là các mũi tên từ $O$ đến $A$, $B$, $C$, $D$. Theo @eq:midpoint và @eq:difference,
$$ \overrightarrow{PQ} = \tfrac{1}{2}(\mathbf{b} + \mathbf{c}) - \tfrac{1}{2}(\mathbf{a} + \mathbf{b}) = \tfrac{1}{2}(\mathbf{c} - \mathbf{a}), \qquad \overrightarrow{SR} = \tfrac{1}{2}(\mathbf{c} + \mathbf{d}) - \tfrac{1}{2}(\mathbf{d} + \mathbf{a}) = \tfrac{1}{2}(\mathbf{c} - \mathbf{a}). $$
Vậy $\overrightarrow{PQ} = \overrightarrow{SR}$. Cả hai cũng bằng $\tfrac{1}{2}\overrightarrow{AC}$, nên hai cạnh $PQ$ và $SR$ song song với đường chéo $AC$.
:::

::: solution exr:collinear-check
$\overrightarrow{AC} = \overrightarrow{OC} - \overrightarrow{OA} = 2\mathbf{a} - 2\mathbf{b} = -2(\mathbf{b} - \mathbf{a}) = -2\overrightarrow{AB}$. Theo @prop:collinear-points, $C$ nằm trên đường thẳng $AB$. Vì $t = -2 < 0$ nên điểm $C$ nằm ở phía của $A$ không chứa $B$, và $AC = 2AB$.
:::

::: solution exr:ratio-point
Vì $AP : PB = 1 : 2$ nên điểm $P$ nằm ở một phần ba quãng đường từ $A$ đến $B$, do đó $\overrightarrow{AP} = \tfrac{1}{3}\overrightarrow{AB}$. Khi đó
$$ \overrightarrow{OP} = \overrightarrow{OA} + \tfrac{1}{3}\left(\overrightarrow{OB} - \overrightarrow{OA}\right) = \tfrac{2}{3}\overrightarrow{OA} + \tfrac{1}{3}\overrightarrow{OB}. $$
Với $AP : PB = m : n$, làm các bước tương tự với $\overrightarrow{AP} = \tfrac{m}{m + n}\overrightarrow{AB}$ ta được $\overrightarrow{OP} = \tfrac{n}{m + n}\overrightarrow{OA} + \tfrac{m}{m + n}\overrightarrow{OB}$. Chú ý rằng số đứng trước $\overrightarrow{OA}$ ứng với phần nằm xa nó, tức là $n$.
:::

::: solution exr:four-points-identity
Chuyển vế phải sang vế trái: $\overrightarrow{AB} + \overrightarrow{CD} - \overrightarrow{AD} - \overrightarrow{CB} = \overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CD} + \overrightarrow{DA}$, đây là một đường đi khép kín và bằng $\mathbf{0}$ theo @ex:closed-path.
:::

::: solution exr:river-time
(a) Thuyền đi ngang sông với tốc độ 5 km/h, nên sang sông hết $0.6 / 5 = 0.12$ h, tức là 7.2 phút. Trong thời gian đó dòng nước đẩy thuyền đi $3 \times 0.12 = 0.36$ km, nên thuyền cập bờ lệch 360 m về phía hạ lưu.

(b) Như trong @ex:river-heading, hướng mũi thuyền hợp với bờ, về phía thượng nguồn, một góc $\theta$ với $\cos\theta = \tfrac{3}{5}$, nên $\theta \approx 53.1^\circ$. Thuyền sang sông với tốc độ $\sqrt{5^2 - 3^2} = 4$ km/h, và hết $0.6 / 4 = 0.15$ h, tức là 9 phút.
:::

::: solution exr:zero-multiple
Theo @eq:length-of-multiple, $\lVert t\mathbf{v} \rVert = |t| \, \lVert \mathbf{v} \rVert$. Vectơ duy nhất có độ dài $0$ là $\mathbf{0}$. Vậy $t\mathbf{v} = \mathbf{0}$ đúng khi $|t| \, \lVert \mathbf{v} \rVert = 0$, tức là khi $t = 0$ hoặc $\lVert \mathbf{v} \rVert = 0$, và điều thứ hai có nghĩa là $\mathbf{v} = \mathbf{0}$.
:::

::: solution exr:centroid-sum
Trong @thm:medians-meet, điểm $O$ có thể là điểm bất kỳ. Lấy $O = G$: khi đó $\overrightarrow{GG} = \tfrac{1}{3}(\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC})$, và $\overrightarrow{GG} = \mathbf{0}$. Nhân với 3.
:::

::: hint exr:cevians-meet
Đặt $\mathbf{a} = \overrightarrow{OA}$ và $\mathbf{b} = \overrightarrow{OB}$. Viết $\overrightarrow{OP}$ theo hai cách: một lần với $\overrightarrow{BP} = s\overrightarrow{BM}$, một lần với $\overrightarrow{AP} = r\overrightarrow{AN}$. Sau đó so sánh các số đứng trước $\mathbf{a}$ và đứng trước $\mathbf{b}$.
:::

::: solution exr:cevians-meet
Theo gợi ý, $\overrightarrow{OP} = \mathbf{b} + s(\tfrac{1}{2}\mathbf{a} - \mathbf{b}) = \tfrac{s}{2}\mathbf{a} + (1 - s)\mathbf{b}$ và $\overrightarrow{OP} = \mathbf{a} + r(\tfrac{2}{3}\mathbf{b} - \mathbf{a}) = (1 - r)\mathbf{a} + \tfrac{2r}{3}\mathbf{b}$. Hai vectơ $\mathbf{a}$ và $\mathbf{b}$ không cùng phương, vì $OAB$ là một tam giác, nên theo @thm:two-directions ta có $\tfrac{s}{2} = 1 - r$ và $1 - s = \tfrac{2r}{3}$. Khi đó $r = 1 - \tfrac{s}{2}$ và $1 - s = \tfrac{2}{3} - \tfrac{s}{3}$, nên $s = \tfrac{1}{2}$ và $r = \tfrac{3}{4}$. Vậy $P$ là trung điểm của $BM$, với $BP : PM = 1 : 1$, và $AP : PN = 3 : 1$.
:::

::: hint exr:trapezium-midline
Viết $\overrightarrow{MN}$ hai lần, một lần theo đường $M$, $A$, $B$, $N$ và một lần theo đường $M$, $D$, $C$, $N$, rồi cộng lại.
:::

::: solution exr:trapezium-midline
Theo quy tắc ba điểm, $\overrightarrow{MN} = \overrightarrow{MA} + \overrightarrow{AB} + \overrightarrow{BN}$ và $\overrightarrow{MN} = \overrightarrow{MD} + \overrightarrow{DC} + \overrightarrow{CN}$. Vì $M$ và $N$ là trung điểm nên $\overrightarrow{MA} + \overrightarrow{MD} = \mathbf{0}$ và $\overrightarrow{BN} + \overrightarrow{CN} = \mathbf{0}$. Cộng lại ta được $2\overrightarrow{MN} = \overrightarrow{AB} + \overrightarrow{DC}$. Trong hình thang, $AB$ và $DC$ song song và cùng hướng, nên $\overrightarrow{DC} = k\overrightarrow{AB}$ với $k > 0$. Khi đó $\overrightarrow{MN} = \tfrac{1 + k}{2}\overrightarrow{AB}$, vectơ này song song với $AB$ và có độ dài $\tfrac{1}{2}(AB + k \, AB) = \tfrac{1}{2}(AB + DC)$.
:::

::: hint exr:three-forces
Vẽ ba lực nối đuôi nhau.
:::

::: solution exr:three-forces
Gọi các lực là $\mathbf{f}_1$, $\mathbf{f}_2$, $\mathbf{f}_3$, có độ lớn 3 N, 4 N và 5 N. Vẽ chúng nối đuôi nhau từ một điểm $A$: $\mathbf{f}_1 = \overrightarrow{AB}$, $\mathbf{f}_2 = \overrightarrow{BC}$, $\mathbf{f}_3 = \overrightarrow{CD}$. Tổng là $\overrightarrow{AD} = \mathbf{0}$, nên $D = A$ và $ABC$ là một tam giác có các cạnh 3, 4 và 5. Vì $3^2 + 4^2 = 5^2$ nên định lý Pythagoras đảo cho một góc vuông tại $B$. Góc giữa $\mathbf{f}_1$ và $\mathbf{f}_2$, khi vẽ từ cùng một điểm, bằng $180^\circ$ trừ góc $ABC$ của tam giác, nên nó cũng bằng $90^\circ$. Người chấm bài tìm bước cuối cùng này: góc của tam giác tại $B$ là góc giữa $\overrightarrow{BA} = -\mathbf{f}_1$ và $\overrightarrow{BC} = \mathbf{f}_2$.
:::

::: hint exr:polygon-sum
Quay toàn bộ hình quanh $O$ một góc $360^\circ / n$. Điều gì xảy ra với mỗi mũi tên $\overrightarrow{OA_k}$, và do đó với tổng?
:::

::: solution exr:polygon-sum
Gọi $\mathbf{s}$ là tổng, vẽ từ $O$. Phép quay quanh $O$ một góc $360^\circ / n$ biến $A_k$ thành $A_{k + 1}$ (và $A_n$ thành $A_1$). Một phép quay quanh $O$ biến hình bình hành thành hình bình hành, nên theo quy tắc hình bình hành, nó biến mũi tên từ $O$ của một tổng thành tổng của các mũi tên đã quay. Các mũi tên đã quay lại chính là các mũi tên $\overrightarrow{OA_k}$, theo một thứ tự khác, nên mũi tên của $\mathbf{s}$ vẽ từ $O$ được quay thành chính nó. Một phép quay với góc nằm giữa $0^\circ$ và $360^\circ$ dời mọi điểm khác $O$, nên điểm cuối của mũi tên này là $O$ và $\mathbf{s} = \mathbf{0}$.
:::

::: hint exr:swimmer-drift
Vẽ dòng nước $\mathbf{c}$ từ điểm xuất phát $P$ đến một điểm $C$. Điểm cuối của $\mathbf{h} + \mathbf{c}$ nằm trên đường tròn tâm $C$ bán kính 2. Điểm cập bờ lệch về phía hạ lưu ít nhất khi đường đi từ $P$ dốc nhất có thể, tức là khi nó tiếp xúc với đường tròn này.
:::

::: solution exr:swimmer-drift
Theo gợi ý, đường đi dốc nhất từ $P$ tiếp xúc với đường tròn tại một điểm $T$. Bán kính $CT$ là mũi tên của $\mathbf{h}$, và nó vuông góc với đường đi $PT$, là mũi tên của $\mathbf{h} + \mathbf{c}$. Trong tam giác vuông $PTC$, cạnh huyền là $PC = 3$ và cạnh $CT$ bằng 2. Hướng bơi $\mathbf{h}$ hợp với bờ, về phía thượng nguồn, một góc $\theta$ với $\cos\theta = \tfrac{2}{3}$, nên $\theta \approx 48.2^\circ$. Khi đó người bơi bị trôi về phía hạ lưu một đoạn bằng $\sqrt{5}/2 \approx 1.12$ lần bề rộng con sông.
:::

::: hint exr:ceva-vectors
Gọi $P$ là giao điểm của $BE$ và $CF$, và đặt $\mathbf{b} = \overrightarrow{AB}$, $\mathbf{c} = \overrightarrow{AC}$. Tìm $\overrightarrow{AP}$ theo $\mathbf{b}$ và $\mathbf{c}$ như trong @exr:cevians-meet. Đường thẳng $AP$ cắt $BC$ tại điểm $D'$ với $BD' : D'C$ bằng số đứng trước $\mathbf{c}$ chia cho số đứng trước $\mathbf{b}$; bạn sẽ tìm được $\tfrac{1}{qr}$. Ba đoạn thẳng đi qua một điểm đúng khi $D' = D$.
:::
