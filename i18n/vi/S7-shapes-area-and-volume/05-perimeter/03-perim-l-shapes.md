---
title: Hình có bậc
source: content/S7-shapes-area-and-volume/05-perimeter/03-perim-l-shapes.md
source_hash: "8ec12a1e"
translator: agent
reviewed_by: ""
---

Nhiều căn phòng và khu vườn có một bậc, giống như chữ L. Các cạnh của chúng đi ngang hoặc đi lên đi xuống. Một bản vẽ thường cho một số cạnh nhưng không cho tất cả. Ở đây bạn tìm các cạnh còn thiếu, rồi tìm chu vi.

## Các cạnh còn thiếu của hình chữ L

Trường có một khu vườn thứ hai hình chữ L. Hãy nhìn @fig:perim-l-shape (a). Bản vẽ cho bốn cạnh: cạnh đáy dài 10 m, cạnh trái 7 m, cạnh trên 4 m và cạnh phải 3 m. Còn thiếu hai cạnh của bậc.

::: figure fig:perim-l-shape {fig=s7-perim-l-shape width=0.85}
Một khu vườn hình chữ L. (a) Cạnh đáy dài 10 m, cạnh trái 7 m, cạnh trên 4 m và cạnh phải 3 m. Hai cạnh của bậc có dấu chấm hỏi. (b) Các cạnh đi ngang ở phía trên, 4 m và 6 m, được tô đậm: cộng lại chúng dài bằng cạnh đáy. Các cạnh đi lên ở bên phải, 3 m và 4 m, cũng được tô đậm: cộng lại chúng dài bằng cạnh trái.
:::

Hãy nhìn các cạnh đi ngang. Cạnh đáy đi ngang hết cả khu vườn, 10 m. Ở phía trên, có hai cạnh đi ngang: cạnh trên dài 4 m và cạnh của bậc. Cộng lại chúng cũng đi ngang hết cả khu vườn. Vậy cạnh của bậc dài $10 - 4 = 6$ m.

Bây giờ hãy nhìn các cạnh đi lên. Cạnh trái đi lên hết cả khu vườn, 7 m. Ở bên phải, có hai cạnh đi lên: cạnh phải dài 3 m và cạnh của bậc. Cộng lại chúng cũng đi lên hết cả khu vườn. Vậy cạnh của bậc dài $7 - 3 = 4$ m.

::: example ex:perim-l-garden (Khu vườn chữ L)
Bây giờ đã biết cả sáu cạnh: 10 m, 3 m, 6 m, 4 m, 4 m và 7 m. Đi một vòng và cộng chúng: $10 + 3 + 6 + 4 + 4 + 7 = 34$ m. Hàng rào quanh khu vườn chữ L dài 34 m.
:::

::: pitfall pit:perim-wrong-side (Trừ đúng các cạnh)
Lan tìm cạnh còn thiếu đi ngang ở bậc là $7 - 4 = 3$ m. Nhưng 7 m là cạnh trái, cạnh này đi lên, còn cạnh của bậc thì đi ngang. Chỉ so một cạnh với các cạnh đi cùng hướng: cạnh ngang với cạnh ngang, cạnh đứng với cạnh đứng. Hãy tô chúng bằng hai màu, như trong @fig:perim-l-shape (b).
:::

## Mẹo bậc thang

Hãy nhìn lại @fig:perim-l-shape (b). Các cạnh tô đậm ở phía trên cộng lại được 10 m, bằng cạnh đáy. Các cạnh tô đậm ở bên phải cộng lại được 7 m, bằng cạnh trái. Vậy chu vi của khu vườn chữ L là $2 \times (10 + 7) = 34$ m, bằng chu vi của một hình chữ nhật 10 m nhân 7 m. Ta hoàn toàn không cần các cạnh còn thiếu!

Điều này đúng với mọi hình có các bậc đi xuống từ trái sang phải, như một cầu thang. @fig:perim-push cho thấy một hình có ba bậc.

::: figure fig:perim-push {fig=s7-perim-push width=0.85}
(a) Một hình có ba bậc ở góc trên bên phải, nằm trong một hình chữ nhật nét đứt 6 cm nhân 5 cm. Các mũi tên đẩy mỗi cạnh ngang lên tới phía trên, và mỗi cạnh đứng ra phía bên phải. (b) Các cạnh được đẩy tạo thành cả hình chữ nhật, 6 cm nhân 5 cm.
:::

::: proposition prop:perim-staircase (Mẹo bậc thang)
Lấy một hình chữ nhật và cắt các bậc ở một góc của nó, sao cho các cạnh của bậc đi ngang hoặc đi lên đi xuống. Khi đó hình còn lại có cùng chu vi với hình chữ nhật.
:::

::: proof (Vì sao điều này đúng)
Hãy nhìn @fig:perim-push (a). Đẩy mỗi cạnh đi ngang ở phía trên thẳng lên, tới cạnh trên của hình chữ nhật. Mỗi cạnh giữ nguyên độ dài. Các cạnh được đẩy không chồng lên nhau, và cộng lại chúng phủ hết cạnh trên của hình chữ nhật, vì mỗi bậc bắt đầu ở chỗ bậc trước nó kết thúc. Tương tự, đẩy mỗi cạnh đi lên ở bên phải thẳng ra bên phải. Cộng lại chúng phủ hết cạnh phải của hình chữ nhật. Cạnh đáy và cạnh trái không di chuyển. Vậy sau khi đẩy, các cạnh của hình đúng là bốn cạnh của hình chữ nhật. Phép đẩy không làm thay đổi độ dài, nên chu vi của hình bằng chu vi của hình chữ nhật.
:::

::: example ex:perim-stairs (Một hình có ba bậc)
Hình trong @fig:perim-push nằm vừa trong một hình chữ nhật 6 cm nhân 5 cm, với các bậc ở một góc. Theo @prop:perim-staircase, chu vi của nó là $2 \times (6 + 5) = 22$ cm. Bạn có thể kiểm tra bằng cách cộng tám cạnh: $6 + 2 + 2 + 1 + 1 + 2 + 3 + 5 = 22$ cm.
:::

## Một vết cắt ở giữa một cạnh

Mẹo bậc thang cần các bậc nằm ở một góc. Khi bạn cắt một mẩu ở giữa một cạnh, chu vi tăng lên. @fig:perim-notch cho thấy hai tấm thẻ 6 cm nhân 4 cm. Từ mỗi tấm thẻ, một hình vuông cạnh 2 cm được cắt đi.

::: figure fig:perim-notch {fig=s7-perim-notch width=0.75}
Hai tấm thẻ, mỗi tấm 6 cm nhân 4 cm, bị cắt đi một hình vuông cạnh 2 cm. (a) Hình vuông được cắt ở một góc. (b) Hình vuông được cắt ở giữa cạnh trên. Hai cạnh tô đậm của chỗ khuyết là cạnh mới.
:::

::: example ex:perim-two-cuts (Cắt ở góc và cắt ở giữa)
Trong @fig:perim-notch (a), hình vuông được cắt ở một góc. Đó là một hình có một bậc, nên chu vi của nó vẫn là $2 \times (6 + 4) = 20$ cm. Trong @fig:perim-notch (b), hình vuông được cắt ở giữa cạnh trên. Cạnh trên vẫn đi ngang 6 cm, chia thành ba đoạn: 2 cm, 2 cm ngang qua đáy chỗ khuyết, và 2 cm. Nhưng giờ đường đi đi xuống chỗ khuyết rồi lại đi lên. Hai cạnh 2 cm này là cạnh mới. Vậy chu vi là $20 + 2 + 2 = 24$ cm.
:::

::: pitfall pit:perim-notch (Không phải hình có bậc nào cũng được)
Kim dùng mẹo bậc thang cho mọi hình có các góc vuông. Nhưng một chỗ khuyết ở giữa một cạnh làm đường đi đi vào rồi lại đi ra, và mẹo này bỏ sót các cạnh thêm đó. Vì thế hãy kiểm tra hình trước. Đặt một cây bút chì nằm ngang qua hình ở độ cao bất kỳ, rồi đặt dọc ở chỗ bất kỳ. Nếu cây bút chì luôn cắt hình thành một đoạn liền, thì các bậc nằm ở các góc của hình chữ nhật, và phép đẩy trong chứng minh dùng được ở mỗi góc. Trong @fig:perim-notch (b), một cây bút chì nằm ngang gần cạnh trên cắt tấm thẻ thành hai đoạn, nên hãy cộng tất cả các cạnh.
:::

::: check chk:perim-l-shapes
1. Một hình chữ L có cạnh đáy 12 m, cạnh trái 8 m, cạnh trên 5 m và cạnh phải 3 m. Tìm hai cạnh còn thiếu và chu vi.
2. Một hình có các bậc ở một góc và nằm vừa trong một hình chữ nhật 9 cm nhân 4 cm. Chu vi của nó là bao nhiêu?
3. Một hình vuông cạnh 3 cm được cắt ở giữa cạnh đáy của một tấm thẻ 10 cm nhân 6 cm, sao cho chỗ khuyết ăn sâu 3 cm vào tấm thẻ. Bây giờ chu vi của tấm thẻ là bao nhiêu?
:::
