---
title: "Hai góc và một khoảng cách"
source: content/S19-trigonometry/03-heights-distances/02-hgt-two-angles.md
source_hash: "7b5b0e2d"
translator: agent
reviewed_by: ""
---

Trong @ex:hgt-tree, ta có thể đi tới chân cây và đo khoảng cách. Ngọn tháp của @fig:hgt-opening đứng bên kia sông, nên ta không tới được chân của nó. Khi đó một góc là không đủ: một ngọn tháp thấp gần sông và một ngọn tháp cao xa sông có thể cho cùng một góc. Ta cần một phép đo thứ hai.

## Lùi lại dọc theo một đường thẳng

Đo góc nâng của đỉnh từ hai điểm $A$ và $B$ thẳng hàng với chân, và đo khoảng cách $AB$ (@fig:hgt-two-angles). Điểm $B$ ở gần hơn cho góc lớn hơn.

::: figure fig:hgt-two-angles {fig=s19-hgt-two-angles width=0.85}
Đỉnh $P$ của một chiều cao $h$, với chân $F$ trên mặt đất bằng phẳng. Các điểm $A$ và $B$ thẳng hàng với $F$, và $AB = d$. Từ $A$, góc nâng của $P$ là $\alpha$, và từ $B$ nó là $\beta$, với $\alpha < \beta$.
:::

::: proposition prop:hgt-two-angles (Chiều cao từ hai góc)
Trong @fig:hgt-two-angles, với $0^\circ < \alpha < \beta < 90^\circ$,
$$ h = \frac{d \tan \alpha \tan \beta}{\tan \beta - \tan \alpha} . $$ {#eq:hgt-two-angles}
:::

::: proof
Các tam giác $AFP$ và $BFP$ có góc vuông tại $F$ và cạnh chung $FP = h$. Trong $BFP$, $\tan \beta = \frac{h}{FB}$, nên $FB = \frac{h}{\tan \beta}$. Tương tự, trong $AFP$, $FA = \frac{h}{\tan \alpha}$. Vì $B$ nằm giữa $A$ và $F$, $FA - FB = d$:
$$ \frac{h}{\tan \alpha} - \frac{h}{\tan \beta} = d, \qquad h \cdot \frac{\tan \beta - \tan \alpha}{\tan \alpha \tan \beta} = d . $$
Vì $\alpha < \beta$ nên $\tan \alpha < \tan \beta$ (@prop:rtt-increasing), do đó ta có thể chia cho $\tan \beta - \tan \alpha$. Điều này cho công thức.
:::

Bạn không cần nhớ @eq:hgt-two-angles. Trong một bài toán, hãy viết hai phương trình $FA = \frac{h}{\tan \alpha}$ và $FB = \frac{h}{\tan \beta}$, rồi giải chúng. Chứng minh trên chỉ ra cách làm.

::: example ex:hgt-thirty (Các góc 30° và 60°)
Từ $A$, góc nâng của đỉnh một ngọn tháp là $30^\circ$. Sau khi đi 20 m về phía ngọn tháp, góc đó là $60^\circ$. Khi đó
$$ h = \frac{20 \cdot \frac{\sqrt3}{3} \cdot \sqrt3}{\sqrt3 - \frac{\sqrt3}{3}} = \frac{20}{\frac{2\sqrt3}{3}} = 10\sqrt3 \approx 17.32 \text{ m}. $$
Đây là @ex:spa-two-angles của Chương 2, ở đó ta đã tìm được cùng đáp số bằng một tam giác cân.
:::

::: example ex:hgt-river (Chiều rộng của một con sông)
Một cái cây đứng ở bờ bên kia của một con sông. Từ một điểm $B$ ở bờ bên này, đối diện với cái cây, góc nâng của ngọn cây là $40^\circ$. Từ một điểm $A$ xa sông hơn 15 m, trên cùng đường thẳng đó, góc này là $28^\circ$. Tìm chiều cao của cái cây và chiều rộng của con sông.

Theo @eq:hgt-two-angles với $d = 15$, $\alpha = 28^\circ$ và $\beta = 40^\circ$,
$$ h = \frac{15 \tan 28^\circ \tan 40^\circ}{\tan 40^\circ - \tan 28^\circ} \approx \frac{15 \cdot 0.5317 \cdot 0.8391}{0.3074} \approx 21.77 \text{ m}. $$
Chiều rộng của con sông là $FB = \frac{h}{\tan 40^\circ} \approx 25.95$ m. Ở bước này ta dùng giá trị đầy đủ của $h$, không dùng giá trị đã làm tròn.
:::

## Hai góc từ một điểm

Đôi khi hai góc được đo từ một điểm, tới hai vật nằm cái này trên cái kia.

::: example ex:hgt-flagpole (Cột cờ trên một tòa nhà)
Một cột cờ đứng trên mái của một tòa nhà. Từ một điểm cách tòa nhà 40 m, góc nâng của đỉnh tòa nhà là $35^\circ$, và góc nâng của đỉnh cột cờ là $41^\circ$. Cột cờ dài bao nhiêu?

Cả hai đỉnh đều ở trên cùng một chân, với khoảng cách theo phương nằm ngang 40 m. Đỉnh tòa nhà cao hơn mắt $40 \tan 35^\circ$, và đỉnh cột cao hơn mắt $40 \tan 41^\circ$. Cột cờ là hiệu của chúng:
$$ 40 (\tan 41^\circ - \tan 35^\circ) \approx 40 (0.8693 - 0.7002) \approx 6.76 \text{ m}. $$
Ở đây độ cao của mắt không quan trọng, vì nó bị triệt tiêu.
:::

## Sai số trong các góc lan truyền thế nào

Một máy đo góc nghiêng đo một góc chính xác tới khoảng một độ. Sai số trong chiều cao lớn bao nhiêu? Lấy @ex:hgt-river và chỉ thay đổi góc tại $A$.

| $\alpha$ | $27^\circ$ | $28^\circ$ | $29^\circ$ |
|---|---|---|---|
| $h$ (m) | 19,46 | 21,77 | 24,50 |

Một sai số một độ làm chiều cao thay đổi hơn 10 %. Lý do nằm ở mẫu số của @eq:hgt-two-angles. Hiệu $\tan \beta - \tan \alpha$ nhỏ khi hai góc gần nhau, và một sai số nhỏ trong một số nhỏ là một sai số lớn trong thương của nó.

::: pitfall pit:hgt-close-angles (Các điểm quá gần nhau)
Nếu $A$ và $B$ gần nhau, hai góc gần như bằng nhau, và kết quả không đáng tin cậy. Hãy chọn các điểm sao cho các góc khác nhau từ $10^\circ$ trở lên. Đo mỗi góc nhiều lần và dùng giá trị trung bình.
:::

::: check chk:hgt-two-angles
1. Từ $A$, góc nâng của đỉnh một vách đá là $20^\circ$, và từ $B$, gần hơn 50 m, góc đó là $35^\circ$. Tìm chiều cao của vách đá.
2. Trong @fig:hgt-two-angles, tìm khoảng cách $AF$ theo $d$, $\alpha$ và $\beta$.
3. Một bức tượng cao 3 m đứng trên một cây cột. Từ một điểm trên mặt đất, góc nâng của đỉnh bức tượng là $50^\circ$ và góc nâng của chân bức tượng là $45^\circ$. Điểm đó cách cây cột bao xa?
:::
