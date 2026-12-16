---
title: "Hình thang của Garfield"
source: content/S16-euclidean-geometry/07-pythagoras-three-ways/03-pyt-garfield.md
source_hash: "41e2a02d"
translator: agent
reviewed_by: ""
---

Năm 1876, James A. Garfield, khi đó là một nghị sĩ Quốc hội Hoa Kỳ, tìm ra một chứng minh ngắn cho định lý Pythagore và đăng nó trên tạp chí *New England Journal of Education* [@loomis1940]. Năm năm sau, ông trở thành tổng thống Hoa Kỳ. Chứng minh của ông đặt hai bản sao của tam giác vuông cạnh nhau và thêm một tam giác nữa. Ba tam giác tạo thành một hình thang, và chứng minh tính diện tích của nó theo hai cách.

Chứng minh dùng các sự kiện về diện tích ở @sec:pyt-euclid và thêm một sự kiện nữa từ S7, Chương 7: hình thang có hai cạnh song song $x$ và $y$ và chiều cao $h$ có diện tích $\tfrac12 (x + y) h$. Chương 10 cũng chứng minh công thức này.

::: theorem thm:pyt-garfield (Chứng minh của Garfield)
Gọi $a$ và $b$ là hai cạnh góc vuông và $c$ là cạnh huyền của một tam giác vuông. Ghép hình thang ở @fig:pyt-garfield (a) từ hai bản sao của tam giác và một tam giác vuông cân có hai cạnh góc vuông bằng $c$. Diện tích của nó vừa bằng $\tfrac12 (a + b)^2$, vừa bằng $ab + \tfrac12 c^2$. Do đó $a^2 + b^2 = c^2$.
:::

::: figure fig:pyt-garfield {fig=s16-pyt-garfield width=0.95}
(a) Hình thang $PQVU$ của Garfield. Hai tam giác $UPZ$ và $ZQV$ là bản sao của tam giác vuông có hai cạnh góc vuông $a$ và $b$, và tam giác $UZV$ vuông tại $Z$. (b) Bốn bản sao của tam giác trong một hình vuông cạnh $a + b$. Hình thang ở (a) bằng một nửa hình vuông này.
:::

::: proof
Trên một đường thẳng, chọn các điểm $P$, $Z$ và $Q$ theo thứ tự đó với $PZ = b$ và $ZQ = a$, nên $PQ = a + b$. Về một phía của đường thẳng, dựng các đường vuông góc tại $P$ và tại $Q$, và trên chúng chọn các điểm $U$ và $V$ với $PU = a$ và $QV = b$ (Tiên đề 2 và Tiên đề 4).

Tam giác $UPZ$ có hai cạnh góc vuông $PU = a$ và $PZ = b$, với góc vuông xen giữa. Theo c.g.c (@def:cgr-axiom-sas), nó bằng tam giác vuông của ta, nên $UZ = c$. Tương tự, tam giác $ZQV$, với hai cạnh góc vuông $ZQ = a$ và $QV = b$, có $ZV = c$. Với sự tương ứng $P \to Q$, $U \to Z$, $Z \to V$, hai tam giác này bằng nhau, nên $\angle QZV = \angle PUZ$.

Các góc tại $Z$ nằm về một phía của đường thẳng $PQ$ có tổng bằng một góc bẹt:
$$ \angle PZU + \angle UZV + \angle VZQ = 180^\circ . $$
Trong tam giác vuông $UPZ$, $\angle PZU + \angle PUZ = 90^\circ$ (@cor:pll-angle-facts). Ta thay $\angle PUZ$ bằng góc bằng nó là $\angle VZQ$ và được $\angle PZU + \angle VZQ = 90^\circ$, nên $\angle UZV = 90^\circ$.

Hai đường thẳng $PU$ và $QV$ cùng vuông góc với $PQ$, nên chúng song song, và $PQVU$ là một hình thang có hai cạnh song song $PU = a$, $QV = b$ và chiều cao $PQ = a + b$. Diện tích của nó là
$$ \tfrac12 (a + b)(a + b) = \tfrac12 (a^2 + 2ab + b^2) . $$
Các đoạn thẳng $ZU$ và $ZV$ chia hình thang thành ba tam giác. Hai tam giác có diện tích $\tfrac12 ab$, và tam giác thứ ba có hai cạnh góc vuông $c$ và $c$ với góc vuông xen giữa, nên diện tích của nó là $\tfrac12 c^2$. Tổng là $ab + \tfrac12 c^2$. Hai biểu thức của diện tích bằng nhau:
$$ \tfrac12 a^2 + ab + \tfrac12 b^2 = ab + \tfrac12 c^2 . $$
Trừ đi $ab$ rồi nhân với 2: $a^2 + b^2 = c^2$.
:::

Trong chứng minh, góc tại $Z$ cần đến tổng các góc, nên chứng minh này cũng dùng tiên đề song song, như @rem:pyt-parallel đã nói mọi chứng minh đều phải dùng. Công thức diện tích hình thang cũng cần tiên đề này, qua các tính chất của hình bình hành.

## Bốn tam giác trong một hình vuông

Hình của Garfield là một nửa của một hình cổ hơn. Đặt bốn bản sao của tam giác vuông vào một hình vuông cạnh $a + b$, như trong @fig:pyt-garfield (b). Mỗi cạnh của hình vuông lớn được chia thành hai đoạn $a$ và $b$. Lập luận của chứng minh ở trên, áp dụng tại mỗi góc của hình bên trong, cho thấy hình bên trong có bốn góc vuông. Bốn cạnh của nó là các cạnh huyền, nên nó là một hình vuông cạnh $c$. Bây giờ ta tính diện tích theo hai cách:
$$ (a + b)^2 = 4 \cdot \tfrac12 ab + c^2, \quad\text{nên}\quad a^2 + 2ab + b^2 = 2ab + c^2 . $$
Đây chính là đẳng thức của Garfield, nhân với 2. Cắt hình vuông ở (b) theo một đường chéo của hình vuông bên trong, bạn được hai bản sao của hình thang Garfield.

::: example ex:pyt-rearrange (Dời chỗ bốn tam giác)
Nhiều sách trình bày cùng ý này mà không dùng đại số. Trong hình vuông cạnh $a + b$, trước hết đặt bốn tam giác như ở @fig:pyt-garfield (b): phần không bị che là hình vuông $c^2$. Sau đó trượt các tam giác thành hai hình chữ nhật $a \times b$ ở hai góc của hình vuông lớn: phần không bị che bây giờ là một hình vuông $a^2$ và một hình vuông $b^2$. Ở cả hai vị trí, bốn tam giác che cùng một diện tích, nên các phần không bị che có diện tích bằng nhau: $c^2 = a^2 + b^2$. @exr:pyt-rearrange yêu cầu bạn vẽ vị trí thứ hai.
:::

::: pitfall pit:pyt-picture-proof (Một hình vẽ chưa phải là chứng minh)
Một hình như @fig:pyt-garfield (b) gợi ý rằng hình bên trong là hình vuông. Để chứng minh điều đó, ta phải chỉ ra bốn góc của nó là góc vuông. Trong chứng minh của @thm:pyt-garfield, đó là bước với $\angle UZV$, và bước này dùng tổng các góc. Một chứng minh chỉ đưa ra hình vẽ đã bỏ qua đúng bước duy nhất cần đến hình học của mặt phẳng.
:::

::: check chk:pyt-garfield
1. Tính diện tích hình thang Garfield ứng với tam giác có hai cạnh góc vuông 3 và 4, theo hai cách.
2. Trong chứng minh của @thm:pyt-garfield, vì sao $PQVU$ là một hình thang?
3. Chứng minh này dùng sự kiện nào về diện tích mà chứng minh của Euclid không dùng?
:::
