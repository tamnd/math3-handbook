---
title: "Chứng minh bằng tam giác đồng dạng"
source: content/S16-euclidean-geometry/07-pythagoras-three-ways/01-pyt-similar.md
source_hash: "65e02904"
translator: agent
reviewed_by: ""
---

Trong cả chương, $ABC$ là một tam giác vuông tại $C$. Hai cạnh góc vuông của nó là $a = BC$ và $b = CA$, và cạnh huyền là $c = AB$. Mỗi cạnh được ký hiệu bằng chữ cái thường của đỉnh đối diện với nó.

::: theorem thm:pyt-similar (Pythagore)
Trong tam giác $ABC$ vuông tại $C$,
$$ a^2 + b^2 = c^2 . $$ {#eq:pyt-main}
:::

Chứng minh thứ nhất kẻ đường cao từ đỉnh góc vuông. Đường cao này chia tam giác thành hai tam giác nhỏ hơn, và cả hai đều đồng dạng với tam giác ban đầu. Trước khi dùng điều này, ta phải biết chân đường cao nằm ở đâu.

::: lemma lem:pyt-foot-between (Chân đường cao nằm trên cạnh huyền)
Gọi $H$ là chân đường vuông góc kẻ từ $C$ đến đường thẳng $AB$. Khi đó $H$ nằm giữa $A$ và $B$, nên $AH + HB = AB$.
:::

::: proof
Các góc tại $A$ và $B$ là góc nhọn, vì tổng của chúng bằng $90^\circ$ (@cor:pll-angle-facts). Trước hết, $H \ne A$: nếu $H = A$ thì tam giác $ABC$ có hai góc vuông tại $A$ và tại $C$, và tổng của chúng đã bằng $180^\circ$. Tương tự, $H \ne B$. Bây giờ giả sử $A$ nằm giữa $H$ và $B$. Khi đó $\angle CAH$ và $\angle CAB$ là hai góc kề bù, nên $\angle CAH = 180^\circ - \angle CAB$ là góc tù. Nhưng tam giác $CAH$ vuông tại $H$, và tổng các góc của nó sẽ lớn hơn $180^\circ$. Vậy $A$ không nằm giữa $H$ và $B$, và tương tự $B$ không nằm giữa $H$ và $A$. Do đó $H$ nằm giữa $A$ và $B$ (@cor:prf-one-between).
:::

Trong @fig:pyt-similar (a), ta viết $h = CH$ cho đường cao, $p = BH$ và $q = AH$ cho hai đoạn của cạnh huyền. Theo @lem:pyt-foot-between, $p + q = c$.

::: figure fig:pyt-similar {fig=s16-pyt-similar width=0.95}
(a) Đường cao $CH$ chia tam giác vuông $ABC$ thành hai tam giác $ACH$ và $CBH$. Hai đoạn của cạnh huyền là $q = AH$ và $p = BH$. (b) Hai tam giác $ACH$ và $CBH$ được vẽ tách rời. Các dấu cùng màu chỉ các góc bằng nhau: mỗi tam giác nhỏ có cả hai góc nhọn của tam giác $ABC$.
:::

::: proof (của @thm:pyt-similar)
Hai tam giác $ACH$ và $ABC$ vuông tại $H$ và tại $C$, và chúng có chung góc tại $A$. Theo trường hợp g.g (@thm:smr-aa), chúng đồng dạng, với sự tương ứng $A \to A$, $H \to C$, $C \to B$. Các cạnh tương ứng tỉ lệ với nhau (@def:smr-similar), nên
$$ \frac{AH}{AC} = \frac{AC}{AB}, \quad\text{tức là}\quad b^2 = q \cdot c . $$
Tương tự, hai tam giác $BCH$ và $BAC$ vuông tại $H$ và tại $C$, và chúng có chung góc tại $B$. Chúng đồng dạng với sự tương ứng $B \to B$, $H \to C$, $C \to A$, nên $BH / BC = BC / BA$, tức là $a^2 = p \cdot c$. Ta cộng hai đẳng thức và dùng $p + q = c$:
$$ a^2 + b^2 = p \cdot c + q \cdot c = (p + q) \cdot c = c \cdot c = c^2 . $$
:::

Đây là chứng minh mà @ex:smr-altitude đã chuẩn bị. Nó ngắn vì Chương 6 đã làm phần khó: trường hợp g.g dựa trên định lý Thales. Chứng minh này cho ta nhiều hơn định lý. Nó còn cho hai đẳng thức $a^2 = pc$ và $b^2 = qc$, và một đẳng thức thứ ba suy ra từ hai tam giác nhỏ.

::: theorem thm:pyt-altitude (Đường cao ứng với cạnh huyền)
Gọi $CH$ là đường cao ứng với cạnh huyền của tam giác vuông $ABC$, với $h = CH$, $p = BH$ và $q = AH$. Khi đó
$$ h^2 = p \cdot q, \qquad a^2 = p \cdot c, \qquad b^2 = q \cdot c . $$
:::

::: proof
Hai đẳng thức sau đã có trong chứng minh của @thm:pyt-similar. Với đẳng thức đầu, ta so sánh hai tam giác nhỏ $AHC$ và $CHB$. Cả hai đều vuông tại $H$. Trong tam giác vuông $AHC$, $\angle ACH = 90^\circ - \angle A$ (@cor:pll-angle-facts). Trong tam giác vuông $ABC$, ta cũng có $\angle B = 90^\circ - \angle A$. Vậy $\angle ACH = \angle CBH$, và theo g.g hai tam giác đồng dạng với sự tương ứng $A \to C$, $H \to H$, $C \to B$. Khi đó $AH / CH = CH / BH$, tức là $h^2 = q \cdot p$.
:::

Đẳng thức $h^2 = pq$ nói rằng $h$ là trung bình nhân của $p$ và $q$. Tương tự, $a$ là trung bình nhân của $p$ và $c$, và $b$ là trung bình nhân của $q$ và $c$. Trong Quyển VI, Euclid dùng sự kiện đầu tiên để dựng trung bình nhân của hai độ dài cho trước $p$ và $q$ [@heath1908]. Đặt chúng nối tiếp nhau trên một đường thẳng, rồi tìm điểm $C$ trên đường vuông góc tại $H$ mà từ đó nhìn $AB$ dưới một góc vuông. Chương 8 cho thấy $C$ nằm trên đường tròn đường kính $AB$.

::: example ex:pyt-numbers (Mọi độ dài từ hai độ dài)
Một tam giác vuông có hai cạnh góc vuông $a = 15$ và $b = 20$, tính bằng xăng-ti-mét. Theo @thm:pyt-similar, $c^2 = 225 + 400 = 625$, nên $c = 25$. Theo @thm:pyt-altitude, $p = a^2 / c = 225 / 25 = 9$ và $q = b^2 / c = 400 / 25 = 16$. Khi đó $h^2 = pq = 144$, nên $h = 12$. Kiểm tra bằng diện tích: một nửa tích hai cạnh góc vuông là $\tfrac12 \cdot 15 \cdot 20 = 150$, và một nửa tích cạnh huyền với đường cao là $\tfrac12 \cdot 25 \cdot 12 = 150$. Tổng quát, $ab = ch$, vì cả hai đều bằng hai lần diện tích tam giác.
:::

::: example ex:pyt-leg (Tìm một cạnh góc vuông)
Một tam giác vuông có cạnh huyền 13 cm và một cạnh góc vuông 5 cm. Cạnh góc vuông kia $x$ thỏa mãn $5^2 + x^2 = 13^2$, nên $x^2 = 169 - 25 = 144$ và $x = 12$ cm. Độ dài là số dương, nên ta lấy căn dương.
:::

::: pitfall pit:pyt-which-side (Bình phương nhầm cạnh)
Đẳng thức $a^2 + b^2 = c^2$ đúng khi $c$ là cạnh huyền, tức là cạnh đối diện với góc vuông. Một học sinh đọc @ex:pyt-leg thành “hai cạnh là 5 và 13, nên cạnh thứ ba là $\sqrt{5^2 + 13^2} = \sqrt{194}$” đã dùng 13 như một cạnh góc vuông. Trước khi dùng định lý, hãy tìm góc vuông và gọi tên cạnh đối diện với nó. Cạnh huyền là cạnh dài nhất (@cor:iso-longest-side), nên một cạnh góc vuông cần tìm luôn ngắn hơn cạnh huyền.
:::

::: remark rem:pyt-parallel (Chỗ tiên đề song song xuất hiện)
Mọi chứng minh định lý Pythagore đều cần tiên đề song song (@def:pll-axiom-parallel). Chứng minh ở trên dùng nó qua trường hợp g.g, vốn cần tổng các góc, và qua định lý Thales. Không có tiên đề này thì định lý sai. Trên mặt cầu, với các đường tròn lớn đóng vai đường thẳng, hãy lấy cực bắc và hai điểm trên xích đạo cách nhau một phần tư xích đạo. Tam giác mà chúng tạo thành có ba góc vuông và ba cạnh bằng nhau, nên $a^2 + b^2 = 2c^2$, chứ không phải $c^2$. Trên mặt cầu, các tiên đề khác cũng không còn đúng: có nhiều đường tròn lớn đi qua hai điểm đối nhau, trái với Tiên đề 1 (@rem:pll-sphere). Trong hình học hyperbolic ở phần ghi chú của Chương 3, chỉ có tiên đề song song là sai. Ở đó $a^2 + b^2 < c^2$ trong mọi tam giác vuông; ta không chứng minh điều này ở đây. Chương 3 đã cho thấy các Tiên đề 1 đến 5 không chứng minh được tổng các góc. Chúng cũng không chứng minh được định lý Pythagore.
:::

::: check chk:pyt-similar
1. Một tam giác vuông có hai cạnh góc vuông 6 cm và 8 cm. Tính cạnh huyền, đường cao ứng với cạnh huyền và hai đoạn của cạnh huyền.
2. Trong một tam giác vuông, đường cao ứng với cạnh huyền chia cạnh huyền thành hai đoạn 1 cm và 4 cm. Tính đường cao.
3. Vì sao chân đường cao kẻ từ đỉnh góc vuông không thể nằm ngoài cạnh huyền?
:::
