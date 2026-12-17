---
title: Lời giải
source: content/S12-geometry-and-transformations/09-pythagoras/solutions.md
source_hash: "0aee08bd"
translator: agent
reviewed_by: ""
---

::: answer chk:pyth-squares
1. Cạnh huyền là $PR$, đối diện góc vuông tại $Q$. Các cạnh góc vuông là $PQ$ và $QR$.
2. Hình vuông bao quanh có cạnh $1 + 3 = 4$ và diện tích 16. Bốn tam giác mỗi tam giác có diện tích $\frac{1}{2} \cdot 1 \cdot 3 = 1.5$, tổng cộng 6. Vậy hình vuông nghiêng có diện tích $16 - 6 = 10$, và $10 = 1^2 + 3^2$.
3. Diện tích là $1 + 1 = 2$, nên cạnh huyền là $\sqrt{2}$. Điều này khớp với @prop:irr-diagonal: cạnh huyền là đường chéo của một hình vuông cạnh 1.
:::

::: answer chk:pyth-proof
1. Hình vuông lớn có diện tích $(2 + 5)^2 = 49$. Bốn tam giác có diện tích $4 \cdot \frac{1}{2} \cdot 2 \cdot 5 = 20$. Hình vuông ở giữa có diện tích $49 - 20 = 29$, và $29 = 2^2 + 5^2$.
2. Một hình thoi có bốn cạnh dài bằng nhau, nhưng diện tích của nó nhỏ hơn $c^2$ khi các góc của nó không phải là góc vuông. Chứng minh cần diện tích $c^2$, nên nó cũng cần các góc vuông.
3. $\sqrt{12^2 + 5^2} = \sqrt{144 + 25} = \sqrt{169} = 13$ cm.
:::

::: answer chk:pyth-finding
1. $\sqrt{49 + 576} = \sqrt{625} = 25$.
2. $\sqrt{169 - 144} = \sqrt{25} = 5$.
3. $\sqrt{1 + 9} = \sqrt{10} \approx 3.16$.
4. Cạnh 13 là cạnh dài nhất, nên nó là cạnh huyền. Bình phương của các cạnh góc vuông 5 và 12 cộng lại bằng bình phương của 13: $25 + 144 = 169$. Bạn ấy đã đặt cạnh huyền vào chỗ của một cạnh góc vuông, và $25 + 169 = 194$ không bằng 144.
:::

::: answer chk:pyth-converse
1. Có. $9^2 + 40^2 = 81 + 1600 = 1681 = 41^2$, nên theo @thm:pyth-converse góc đối diện cạnh 41 là một góc vuông.
2. Cạnh dài nhất là 6. Vì $4^2 + 5^2 = 41$ lớn hơn $6^2 = 36$, góc đối diện cạnh 6 là góc nhọn. Hai góc kia cũng là góc nhọn, nên tam giác là tam giác nhọn.
3. Bạn ấy đúng khi nói không có góc vuông. Nhưng $13 < 16$, nên góc đối diện cạnh 4 là góc tù theo @thm:pyth-angle-test. Tam giác là tam giác tù, không phải tam giác nhọn.
:::

::: answer chk:pyth-triples
1. Có. $20^2 + 21^2 = 400 + 441 = 841 = 29^2$.
2. $b = \frac{169 - 1}{2} = 84$ và $c = 85$. Kiểm tra: $169 + 7056 = 7225 = 85^2$.
3. Các cạnh góc vuông 1 và 3, vì $1 + 9 = 10$. Đường xoắn ốc cần 9 tam giác để đến $\sqrt{10}$, còn cách này chỉ cần một. Nó tiết kiệm được 8 tam giác.
4. Không. Theo @prop:pyth-shortest, đường ngắn nhất từ vòi nước đến hàng rào là đường vuông góc, dài 6 m. Mọi điểm của hàng rào cách vòi ít nhất 6 m, và 6 m lớn hơn 5 m.
:::

::: solution exr:pyth-name-sides
1. Cạnh huyền là $KL$. Các cạnh góc vuông là $KM$ và $LM$.
2. Góc tại $Z$ là $180^\circ - 35^\circ - 55^\circ = 90^\circ$. Vậy cạnh huyền là $XY$, và các cạnh góc vuông là $XZ$ và $YZ$.
3. Cạnh huyền là $EF$. Các cạnh góc vuông là $DE$ và $DF$.
:::

::: solution exr:pyth-hypotenuse
1. $\sqrt{36 + 64} = \sqrt{100} = 10$.
2. $\sqrt{81 + 144} = \sqrt{225} = 15$.
3. $\sqrt{2} \approx 1.41$.
4. $\sqrt{4 + 25} = \sqrt{29} \approx 5.39$.
5. $\sqrt{0.09 + 0.16} = \sqrt{0.25} = 0.5$.
:::

::: solution exr:pyth-leg
1. $\sqrt{169 - 25} = \sqrt{144} = 12$.
2. $\sqrt{625 - 49} = \sqrt{576} = 24$.
3. $\sqrt{36 - 9} = \sqrt{27} \approx 5.20$.
4. $\sqrt{1 - 0.36} = \sqrt{0.64} = 0.8$.
:::

::: solution exr:pyth-sum-error
Bạn thứ nhất đã cộng các độ dài. Định lý cộng các bình phương, không cộng các độ dài (@pit:pyth-sum). Ngoài ra $c < 5 + 12$ theo bất đẳng thức tam giác, nên 17 không thể đúng. Bạn thứ hai đã trừ, như thể 12 là cạnh huyền. Nhưng các cạnh góc vuông là 5 và 12, và cạnh huyền là cạnh dài nhất. Đáp số đúng là $c = \sqrt{25 + 144} = \sqrt{169} = 13$.
:::

::: solution exr:pyth-right-test
1. Có: $64 + 225 = 289 = 17^2$. Góc vuông nằm giữa các cạnh 8 và 15.
2. Không: $49 + 64 = 113$, và $11^2 = 121$.
3. Có: $144 + 256 = 400 = 20^2$. Góc vuông nằm giữa các cạnh 12 và 16. Đây là bộ 3, 4, 5 nhân với 4.
4. Có: $4 + 9 = 13 = (\sqrt{13})^2$. Góc vuông nằm giữa các cạnh 2 và 3.
5. Không: $100 + 576 = 676 = 26^2$, và $25^2 = 625$. Tam giác là tam giác nhọn.
:::

::: solution exr:pyth-kind
1. Nhọn: $25 + 49 = 74 > 64$.
2. Tù: $36 + 49 = 85 < 100$.
3. Vuông: $121 + 3600 = 3721 = 61^2$.
:::

::: solution exr:pyth-rectangles
1. $\sqrt{400 + 441} = \sqrt{841} = 29$ cm.
2. $7\sqrt{2} \approx 9.90$ m.
3. Đường chéo của cánh cửa là $\sqrt{4 + 0.81} = \sqrt{4.81}$ m. Vì $2.19^2 = 4.7961 < 4.81$, đường chéo dài hơn 2.19 m. Vậy tấm ván 2.1 m đi qua được.
:::

::: solution exr:pyth-walk
Hai chặng của quãng đường là các cạnh góc vuông của một tam giác vuông. Đường thẳng dài $\sqrt{49 + 576} = \sqrt{625} = 25$ km. Quãng đường đã đi là $7 + 24 = 31$ km, nên đường thẳng ngắn hơn 6 km.
:::

::: solution exr:pyth-grid
1. $\sqrt{9 + 1} = \sqrt{10} \approx 3.16$.
2. $\sqrt{4 + 4} = \sqrt{8} = 2\sqrt{2} \approx 2.83$.
3. $\sqrt{16 + 9} = 5$.
4. $\sqrt{144 + 25} = 13$.

Các độ dài ở câu 3 và 4 là số tự nhiên.
:::

::: solution exr:pyth-isosceles
Gọi tam giác là $ABC$ với $AB = AC = 10$ và $BC = 12$, và gọi $H$ là chân đường cao kẻ từ $A$, với $AH = h$.

1. Các tam giác $AHB$ và $AHC$ có một góc vuông tại $H$ và cạnh huyền 10. Vậy $BH^2 = 100 - h^2 = CH^2$, và $BH = CH$ theo @thm:sqr-one-root. Điểm duy nhất của đường thẳng $BC$ cách đều $B$ và $C$ là trung điểm. Vậy $BH = CH = 6$.
2. $h^2 = 100 - 36 = 64$, nên $h = 8$. Diện tích là $\frac{1}{2} \cdot 12 \cdot 8 = 48$.
:::

::: solution exr:pyth-equilateral
1. Chân đường cao chia cạnh thành hai nửa dài 1. Vậy đường cao là $\sqrt{4 - 1} = \sqrt{3} \approx 1.73$.
2. Diện tích là $\frac{1}{2} \cdot 2 \cdot \sqrt{3} = \sqrt{3} \approx 1.73$.
3. Đường cao $h$ là một cạnh góc vuông của một tam giác vuông có cạnh huyền $s$ và cạnh góc vuông kia $\frac{s}{2}$. Vậy $h^2 = s^2 - \frac{s^2}{4} = \frac{3s^2}{4}$, và $h = \frac{\sqrt{3} \cdot s}{2}$ theo @thm:sqr-product.
:::

::: solution exr:pyth-rhombus
Các đường chéo chia hình thoi thành bốn tam giác vuông có các cạnh góc vuông 3 cm và 4 cm. Mỗi cạnh là một cạnh huyền: $\sqrt{9 + 16} = 5$ cm. Chu vi là $4 \cdot 5 = 20$ cm.
:::

::: solution exr:pyth-box
1. $\sqrt{9 + 16} = 5$ dm.
2. Các cạnh góc vuông là đường chéo của đáy, 5 dm, và cạnh thẳng đứng, 12 dm. Que dài $\sqrt{25 + 144} = \sqrt{169} = 13$ dm.
:::

::: solution exr:pyth-even-rule
1. $(b + 2)^2 = b^2 + 4b + 4$. Vậy $a^2 + b^2 = (b + 2)^2$ khi và chỉ khi $a^2 = 4b + 4$.
2. Viết $a = 2m$. Khi đó $\frac{a^2}{4} = m^2$, nên $b = m^2 - 1$ là một số tự nhiên, và $b \ge 3$ vì $m \ge 2$. Ngoài ra $4b + 4 = a^2$, nên theo câu 1 các số $a$, $b$, $b + 2$ là một bộ ba.
3. Bảng:

| $a$ | 4 | 6 | 8 | 10 | 12 |
| --- | --- | --- | --- | --- | --- |
| $b$ | 3 | 8 | 15 | 24 | 35 |
| $b + 2$ | 5 | 10 | 17 | 26 | 37 |

Bộ ba 6, 8, 10 là 3, 4, 5 nhân với 2, và 10, 24, 26 là 5, 12, 13 nhân với 2. Các bộ ba 4, 3, 5 và 8, 15, 17 và 12, 35, 37 không phải là bội của một bộ ba nhỏ hơn.
:::

::: hint exr:pyth-trapezoid
Với câu 1, dùng định lý trong các tam giác $GDF$ và $FEK$. Với câu 2, chỉ ra rằng góc $EFK$ bằng góc $DGF$, và dùng tổng các góc của tam giác $GDF$.
:::

::: solution exr:pyth-trapezoid
1. Tam giác $GDF$ có một góc vuông tại $D$ và các cạnh góc vuông $DF = a$ và $DG = b$. Vậy $GF^2 = a^2 + b^2 = c^2$, và $GF = c$. Tương tự, tam giác $FEK$ có các cạnh góc vuông $FE = b$ và $EK = a$, nên $FK = c$.
2. Các tam giác $GDF$ và $FEK$ có ba cạnh tương ứng bằng nhau $a$, $b$ và $c$, nên chúng bằng nhau theo @thm:cng-sss. Góc $DGF$ đối diện cạnh $a$ trong tam giác thứ nhất, và góc $EFK$ đối diện cạnh $a$ trong tam giác thứ hai. Vậy hai góc này bằng nhau. Trong tam giác $GDF$, các góc $DFG$ và $DGF$ có tổng bằng $90^\circ$. Vậy các góc $DFG$ và $EFK$ có tổng bằng $90^\circ$. Các điểm $D$, $F$, $E$ nằm trên một đường thẳng, nên góc $GFK$ bằng $180^\circ - 90^\circ = 90^\circ$.
3. Diện tích của hình thang là $\frac{1}{2}(a + b)(a + b) = \frac{1}{2}(a + b)^2$. Nó cũng là tổng diện tích của ba tam giác vuông: $\frac{1}{2}ab + \frac{1}{2}ab + \frac{1}{2}c^2$. Vậy $\frac{1}{2}(a^2 + 2ab + b^2) = ab + \frac{1}{2}c^2$. Nhân với 2 và bớt $2ab$: $a^2 + b^2 = c^2$.
:::

::: hint exr:pyth-odd-legs
Viết một số lẻ dưới dạng $2k + 1$, và tìm số dư của bình phương của nó khi chia cho 4. Làm tương tự với một số chẵn $2j$.
:::

::: solution exr:pyth-odd-legs
Giả sử $a$ và $b$ đều lẻ. Bình phương của một số lẻ là $(2k + 1)^2 = 4k^2 + 4k + 1 = 4(k^2 + k) + 1$, nên nó chia cho 4 dư 1. Vậy $c^2 = a^2 + b^2$ chia cho 4 dư 2. Khi đó $c^2$ chẵn, nên $c$ chẵn (@prop:irr-odd-square). Viết $c = 2j$. Khi đó $c^2 = 4j^2$ chia cho 4 dư 0, không phải dư 2. Điều này không thể xảy ra. Vậy $a$ và $b$ không thể cùng lẻ.
:::

::: hint exr:pyth-bamboo
Gọi $x$ là độ cao của chỗ gãy. Phần bị gãy dài $10 - x$, và nó là cạnh huyền của một tam giác vuông có các cạnh góc vuông $x$ và 3.
:::

::: solution exr:pyth-bamboo
Theo định lý, $x^2 + 3^2 = (10 - x)^2 = 100 - 20x + x^2$. Bớt $x^2$ ở cả hai vế: $9 = 100 - 20x$, nên $20x = 91$ và $x = 4.55$. Cây tre bị gãy ở độ cao 4.55 xích. Kiểm tra: $4.55^2 + 9 = 29.7025 = 5.45^2$.
:::
