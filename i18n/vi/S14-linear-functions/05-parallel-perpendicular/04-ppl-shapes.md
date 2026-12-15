---
title: Các hình trên lưới
source: content/S14-linear-functions/05-parallel-perpendicular/04-ppl-shapes.md
source_hash: "c7f69936"
translator: agent
reviewed_by: ""
---

Bao vẽ một hình có bốn đỉnh trên giấy kẻ ô vuông. Nó trông giống một hình chữ nhật, nhưng các cạnh của nó không nằm theo các đường của lưới, nên bạn ấy không thể đếm ô vuông để kiểm tra các góc. Một chiếc thước đo góc chỉ cho các góc gần đúng. Hình đó có phải là hình chữ nhật không? Với hệ số góc, ta có thể quyết định bằng các con số chính xác. Trong mục này, ta kiểm tra các hình bình hành, hình chữ nhật và tam giác vuông trên một lưới ô vuông.

## Góc vuông trong một tam giác

Mỗi đỉnh của một tam giác trên lưới là điểm gặp nhau của hai cạnh. Theo @thm:ppl-perp, ta có thể dùng hệ số góc của hai cạnh để kiểm tra góc ở đó có phải là góc vuông không.

::: proposition prop:ppl-right-angle (Góc vuông tại một đỉnh)
Cho $A$, $B$ và $C$ là ba điểm không nằm trên một đường thẳng. Giả sử các đường thẳng $BA$ và $BC$ không thẳng đứng, với các hệ số góc $m_1$ và $m_2$. Khi đó góc $ABC$ là góc vuông khi và chỉ khi $m_1 \times m_2 = -1$. Nếu một trong hai đường thẳng là thẳng đứng, góc đó là góc vuông khi và chỉ khi đường thẳng còn lại nằm ngang.
:::

::: proof
Góc $ABC$ là góc vuông khi và chỉ khi các đường thẳng $BA$ và $BC$ vuông góc. Khi cả hai đường thẳng có hệ số góc, điều này xảy ra khi và chỉ khi $m_1 \times m_2 = -1$, theo @thm:ppl-perp. Khi $BA$ thẳng đứng, đường thẳng duy nhất qua $B$ vuông góc với nó là đường thẳng nằm ngang qua $B$, theo S12. Vậy góc đó là góc vuông khi và chỉ khi $BC$ nằm ngang. Điều tương tự đúng khi đổi tên $A$ và $C$ cho nhau.
:::

::: example ex:ppl-right-triangle (Một tam giác vuông)
Chứng tỏ rằng tam giác có các đỉnh $P = (0, 0)$, $Q = (4, 1)$ và $R = (-1, 4)$ có một góc vuông.

Bước 1. Hệ số góc của $PQ$ là $\tfrac{1}{4}$, và hệ số góc của $PR$ là $\frac{4}{-1} = -4$.

Bước 2. Tích là $\tfrac{1}{4} \times (-4) = -1$.

Bước 3. Theo @prop:ppl-right-angle, góc tại $P$ là góc vuông.
:::

::: example ex:ppl-almost (Một phản ví dụ)
Thay đổi một đỉnh một chút: $P = (0, 0)$, $Q = (5, 1)$ và $R = (-1, 4)$. Các hệ số góc của $PQ$ và $PR$ là $\tfrac{1}{5}$ và $-4$, với tích $-\tfrac{4}{5}$. Vậy góc tại $P$ không phải là góc vuông. Hệ số góc của $QR$ là $\frac{4 - 1}{-1 - 5} = -\tfrac{1}{2}$. Tích của nó với $\tfrac{1}{5}$ và với $-4$ là $-\tfrac{1}{10}$ và 2, nên các góc tại $Q$ và $R$ cũng không phải là góc vuông. Trên hình vẽ, góc tại $P$ trông như một góc vuông: nó khoảng 93 độ. Chỉ các con số mới cho thấy sự thật.
:::

## Hình bình hành và hình chữ nhật

Nhắc lại từ S12 rằng hình bình hành là một hình có bốn đỉnh mà các cạnh đối song song, và hình chữ nhật là một hình bình hành có một góc vuông. Khi đó cả bốn góc của nó đều là góc vuông. Hình vuông là một hình chữ nhật có bốn cạnh bằng nhau.

::: example ex:ppl-rectangle (Hình của Bao)
Hình của Bao có các đỉnh $A = (0, 0)$, $B = (4, 2)$, $C = (3, 4)$ và $D = (-1, 2)$, theo thứ tự này. Nó có phải là hình chữ nhật không? @fig:ppl-shapes cho thấy hình này.

Bước 1. Tìm hệ số góc của bốn cạnh. $AB$: $\frac{2}{4} = \tfrac{1}{2}$. $BC$: $\frac{4 - 2}{3 - 4} = -2$. $CD$: $\frac{2 - 4}{-1 - 3} = \tfrac{1}{2}$. $DA$: $\frac{0 - 2}{0 - (-1)} = -2$.

Bước 2. So sánh các cạnh đối. $AB$ và $CD$ đều có hệ số góc $\tfrac{1}{2}$. Chúng là hai đường thẳng khác nhau, vì $D$ không nằm trên đường thẳng $AB$: $\tfrac{1}{2} \times (-1) = -\tfrac{1}{2} \neq 2$. Vậy chúng song song. Tương tự, $BC$ và $DA$ song song. Vậy $ABCD$ là một hình bình hành.

Bước 3. Kiểm tra một góc. Tại $A$, các cạnh có hệ số góc $\tfrac{1}{2}$ và $-2$, với tích $-1$. Vậy góc tại $A$ là góc vuông.

Bước 4. Vậy $ABCD$ là một hình chữ nhật. Nó không phải là hình vuông: $AB^{2} = 4^{2} + 2^{2} = 20$, nhưng $AD^{2} = 1^{2} + 2^{2} = 5$.
:::

::: figure fig:ppl-shapes {fig=s14-ppl-shapes width=0.55}
Hình của Bao với các đỉnh $A = (0, 0)$, $B = (4, 2)$, $C = (3, 4)$ và $D = (-1, 2)$. Các cạnh dài có hệ số góc $\tfrac{1}{2}$, và các cạnh ngắn có hệ số góc $-2$. Tích là $-1$, nên mỗi góc là một góc vuông.
:::

Phép kiểm tra ở Bước 2 cần cẩn thận với thứ tự của các đỉnh. Các cạnh của $ABCD$ là $AB$, $BC$, $CD$ và $DA$. Các đoạn thẳng $AC$ và $BD$ là các đường chéo, không phải các cạnh.

## Một phép kiểm tra hình bình hành bằng một quãng đi

Có một phép kiểm tra ngắn hơn cho hình bình hành. Trong hình của Bao, quãng đi từ $A$ đến $B$ là 4 theo chiều ngang và 2 lên trên, và quãng đi từ $D$ đến $C$ cũng là 4 theo chiều ngang và 2 lên trên.

::: proposition prop:ppl-same-walk (Các quãng đi bằng nhau tạo thành một hình bình hành)
Cho $A$, $B$, $C$ và $D$ là bốn điểm, với $D$ không nằm trên đường thẳng $AB$. Giả sử quãng đi từ $A$ đến $B$ giống quãng đi từ $D$ đến $C$: cùng một số theo chiều ngang và cùng một số lên trên. Khi đó $ABCD$ là một hình bình hành.
:::

::: proof
Cho quãng đi từ $A$ đến $B$ và từ $D$ đến $C$ là $u$ theo chiều ngang và $v$ lên trên. Khi đó quãng đi từ $A$ đến $D$ và quãng đi từ $B$ đến $C$ cũng bằng nhau. Thật vậy, nếu $A = (a_1, a_2)$ và $D = (d_1, d_2)$ thì $B = (a_1 + u, a_2 + v)$ và $C = (d_1 + u, d_2 + v)$. Vậy quãng đi từ $B$ đến $C$ là $d_1 - a_1$ theo chiều ngang và $d_2 - a_2$ lên trên, tức là quãng đi từ $A$ đến $D$.

Hai quãng đi bằng nhau cho các đường thẳng có cùng hướng. Nếu $u \neq 0$, các đường thẳng $AB$ và $DC$ đều có hệ số góc $\frac{v}{u}$. Nếu $u = 0$, cả hai đường thẳng đều thẳng đứng. Hai đường thẳng khác nhau, vì $D$ không nằm trên đường thẳng $AB$. Vậy $AB$ và $DC$ song song, theo Mục 1.

Các đường thẳng $AD$ và $BC$ cũng khác nhau. Vì $D$ không nằm trên đường thẳng $AB$, các điểm $A$, $B$ và $D$ không nằm trên một đường thẳng, nên $B$ không nằm trên đường thẳng $AD$. Các quãng đi từ $A$ đến $D$ và từ $B$ đến $C$ bằng nhau, nên $AD$ và $BC$ song song theo cùng cách đó. Vậy $ABCD$ là một hình bình hành.
:::

Phép kiểm tra này cho ngay đỉnh thứ tư của một hình bình hành. Nếu $A = (1, 1)$, $B = (5, 2)$ và $D = (2, 4)$, thì $C$ là $D$ được dời theo quãng đi từ $A$ đến $B$, 4 theo chiều ngang và 1 lên trên: $C = (6, 5)$.

::: pitfall pit:ppl-wrong-pairs (Ghép sai cặp cạnh)
Nam kiểm tra $ABCD$ có phải là hình bình hành không bằng cách so sánh hệ số góc của $AB$ và $BC$. Các cạnh này gặp nhau tại $B$, nên chúng không bao giờ song song. Với hình bình hành, hãy so sánh các cạnh đối, $AB$ với $CD$ và $BC$ với $DA$. Với góc vuông, hãy so sánh hai cạnh gặp nhau tại một đỉnh. Hãy viết bốn cạnh theo thứ tự trước khi bắt đầu.
:::

::: check chk:ppl-shapes
1. Tam giác có các đỉnh $(1, 1)$, $(3, 5)$ và $(7, 3)$ có góc vuông không? Tại đỉnh nào?
2. Hình có các đỉnh $(0, 0)$, $(3, 1)$, $(4, 4)$ và $(1, 3)$, theo thứ tự này, có phải là hình bình hành không? Nó có phải là hình chữ nhật không?
3. Ba đỉnh của một hình bình hành $ABCD$ là $A = (-2, 1)$, $B = (3, 2)$ và $D = (0, 5)$. Tìm $C$.
4. Các đường chéo của hình vuông có các đỉnh $(0, 0)$, $(2, 0)$, $(2, 2)$ và $(0, 2)$ có hệ số góc nào? Chúng có vuông góc không?
:::
