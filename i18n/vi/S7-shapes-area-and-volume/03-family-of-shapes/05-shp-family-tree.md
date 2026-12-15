---
title: Cây gia đình
source: content/S7-shapes-area-and-volume/03-family-of-shapes/05-shp-family-tree.md
source_hash: "d133031d"
translator: agent
reviewed_by: ""
---

Ben đã không đúng khi nói rằng con diều của Lan là một hình vuông bị kéo dài. Nhưng bạn ấy cũng không sai xa lắm: một hình vuông là một hình cánh diều! Trong mục này, bạn thấy một hình có thể thuộc nhiều họ như thế nào. Bạn cũng vẽ các đoạn thẳng nối các đỉnh đối diện của một hình.

## Một hình, nhiều họ

Mỗi nghĩa trong chương này đều nói “ít nhất” hoặc liệt kê những gì một hình phải có. Nó không bao giờ nói một hình không được có gì. Vậy một hình có nhiều hơn mức cần thiết vẫn thuộc họ đó. Một hình vuông có bốn góc vuông, nên nó là một hình chữ nhật. Một hình vuông có bốn cạnh bằng nhau, nên nó là một hình thoi. @fig:shp-family-tree đặt tất cả các họ tứ giác vào một hình vẽ.

::: figure fig:shp-family-tree {fig=s7-shp-family-tree width=0.95}
Cây gia đình của các tứ giác. Mỗi mũi tên đi từ một họ tới một họ nhỏ hơn nằm bên trong nó.
:::

Hãy đọc một mũi tên là “mọi ... đều là ...”, từ đầu mũi tên ngược về gốc của nó. Mũi tên từ hình bình hành tới hình chữ nhật nói: mọi hình chữ nhật đều là hình bình hành. Hãy đi ngược các mũi tên từ hình vuông, và bạn sẽ ghé qua mọi họ của cây. Vậy một hình vuông là một hình chữ nhật, một hình thoi, một hình bình hành, một hình cánh diều, một hình thang và một tứ giác.

::: proposition prop:shp-square-family (Một hình vuông là một hình chữ nhật và một hình thoi)
Mọi hình vuông đều là hình chữ nhật, và mọi hình vuông đều là hình thoi.
:::

::: proof (Vì sao lại như vậy)
Một hình vuông có bốn góc vuông, và một hình chữ nhật cần bốn góc vuông. Vậy một hình vuông là một hình chữ nhật. Một hình vuông có bốn cạnh bằng nhau, và một hình thoi cần bốn cạnh bằng nhau. Vậy một hình vuông là một hình thoi.
:::

::: proposition prop:shp-rect-para (Một hình chữ nhật là một hình bình hành)
Mọi hình chữ nhật đều là hình bình hành.
:::

::: proof (Vì sao lại như vậy)
Lấy một hình chữ nhật ABCD với AB ở dưới. Hai cạnh DA và BC đều gặp AB theo một góc vuông, nên cả hai đều vuông góc với AB. Hai đường thẳng cùng vuông góc với một đường thẳng thì chỉ cùng một hướng, như khi bạn trượt ê ke dọc theo thước kẻ ở Chương 1. Vậy DA và BC song song. Cũng như vậy, AB và DC đều vuông góc với BC, nên chúng song song. Hai cặp cạnh song song tạo nên một hình bình hành.
:::

::: proposition prop:shp-rhombus-para (Một hình thoi là một hình bình hành và một hình cánh diều)
Mọi hình thoi đều là hình bình hành, và mọi hình thoi đều là hình cánh diều.
:::

::: proof (Vì sao lại như vậy)
Lấy một hình thoi ABCD. Bốn cạnh của nó bằng nhau, nên AB và BC là hai cạnh bằng nhau kề nhau, và CD và DA cũng vậy. Vậy nó là một hình cánh diều. Bây giờ hãy kẻ đoạn thẳng AC. Hình tam giác ABC có hai cạnh bằng nhau, BA và BC, nên hai góc BAC và BCA của nó bằng nhau theo @prop:shp-iso-base. Hai hình tam giác ABC và ADC có ba cạnh như nhau, nên hình này khớp lên hình kia, và góc BCA bằng góc DCA. Vậy góc BAC bằng góc DCA. Hai góc này tạo thành một chữ Z với AB, AC và DC. Khi các góc của một chữ Z bằng nhau, nét trên và nét dưới của nó song song, nên AB và DC song song. Cũng như vậy, AD và BC song song.
:::

Các mũi tên còn lại thì ngắn gọn. Một hình bình hành có hai cặp cạnh song song, nên nó có ít nhất một cặp: nó là một hình thang. Hình thang và hình cánh diều có bốn cạnh, nên chúng là tứ giác.

::: pitfall pit:shp-backwards (Các mũi tên chỉ đi một chiều)
Mọi hình vuông đều là hình chữ nhật. Nhưng không phải mọi hình chữ nhật đều là hình vuông: một trang sách có bốn góc vuông, nhưng các cạnh của nó không bằng nhau hết. Cũng như vậy, mọi hình thoi đều là hình cánh diều, nhưng con diều của Lan không phải là hình thoi. Một mũi tên của cây không bao giờ đi ngược lại.
:::

## Đường chéo

Một **đường chéo** của một đa giác là một đoạn thẳng nối hai đỉnh không kề nhau. Một tứ giác có hai đường chéo. Hai thanh tre bắt chéo của con diều của Lan nằm dọc theo các đường chéo của nó. @fig:shp-diagonals cho thấy các đường chéo của năm tứ giác.

::: figure fig:shp-diagonals {fig=s7-shp-diagonals width=0.9}
Các đường chéo của năm tứ giác, vẽ bằng nét đứt. Các gạch chỉ các nửa bằng nhau, và một hình vuông nhỏ chỉ một góc vuông ở chỗ các đường chéo cắt nhau.
:::

Hãy đo các đường chéo trong hình, hoặc tự vẽ các hình của bạn rồi đo. Bạn sẽ tìm ra các sự thật sau.

- Trong một hình bình hành, mỗi đường chéo cắt đường chéo kia thành hai nửa bằng nhau.
- Trong một hình chữ nhật, hai đường chéo cũng bằng nhau. Vậy bốn nửa đều bằng nhau.
- Trong một hình thoi, các đường chéo cắt nhau theo một góc vuông.
- Trong một hình cánh diều, các đường chéo cắt nhau theo một góc vuông, và một đường chéo cắt đường chéo kia làm đôi.
- Một hình vuông là một hình chữ nhật và một hình thoi, nên các đường chéo của nó có tất cả các tính chất này.

Ở đây cây gia đình giúp ta đỡ tốn công. Một sự thật về mọi hình bình hành cũng là một sự thật về mọi hình chữ nhật, mọi hình thoi và mọi hình vuông, vì chúng đều là hình bình hành.

Một đa giác có nhiều cạnh hơn thì có nhiều đường chéo hơn. Từ mỗi đỉnh, có một đường chéo đi tới mỗi đỉnh khác, trừ hai đỉnh kề với nó. Vậy một đa giác có $n$ đỉnh có $n - 3$ đường chéo đi từ mỗi đỉnh. @fig:shp-count-diagonals cho thấy tất cả các đường chéo của ba đa giác.

::: figure fig:shp-count-diagonals {fig=s7-shp-count-diagonals width=0.65}
Tất cả các đường chéo của một tứ giác, một hình ngũ giác và một hình lục giác.
:::

::: example ex:shp-count-diagonals (Đếm các đường chéo của một hình lục giác)
Một hình lục giác có 6 đỉnh. Từ mỗi đỉnh có $6 - 3 = 3$ đường chéo, nên ta đếm được $6 \times 3 = 18$. Nhưng ta đã đếm mỗi đường chéo hai lần, mỗi lần từ một đầu. Vậy một hình lục giác có $18 \div 2 = 9$ đường chéo. Cũng như vậy, một hình ngũ giác có $5 \times 2 \div 2 = 5$ đường chéo, và một hình bát giác có $8 \times 5 \div 2 = 20$ đường chéo.
:::

## Trò chơi: Đoán hình của tôi

Đây là một trò chơi cho hai người chơi trở lên. Hãy chép sáu tấm thẻ của @fig:shp-game lên bìa cứng, rồi cắt chúng ra.

::: figure fig:shp-game {fig=s7-shp-game width=0.85}
Sáu tấm thẻ của trò chơi: một hình vuông, một hình chữ nhật, một hình thoi, một hình bình hành, một hình thang và một hình cánh diều.
:::

1. Một người chơi bí mật lấy một tấm thẻ.
2. Những người chơi khác đặt câu hỏi về cạnh, góc hoặc đường chéo. Câu trả lời phải là có hoặc không. Không được hỏi “Có phải hình vuông không?”.
3. Sau mỗi câu trả lời, những người chơi úp các tấm thẻ không phù hợp xuống.
4. Khi chỉ còn một tấm thẻ, những người chơi nói tên của nó. Đếm số câu hỏi, rồi để người chơi tiếp theo lấy một tấm thẻ. Người chơi tìm ra một tấm thẻ với ít câu hỏi nhất sẽ thắng.

Kim lấy một tấm thẻ. Ben hỏi: “Nó có góc vuông không?” “Không.” “Nó có hai cặp cạnh song song không?” “Có.” “Mọi cạnh của nó có bằng nhau không?” “Không.” “Đó là hình bình hành, thẻ S!” Ben cần ba câu hỏi.

::: check chk:shp-family
1. Có phải mọi hình thoi đều là hình vuông không? Có phải mọi hình vuông đều là hình thoi không?
2. Một hình chữ nhật thuộc những họ nào của cây?
3. Một đa giác có 7 cạnh có bao nhiêu đường chéo?
:::
