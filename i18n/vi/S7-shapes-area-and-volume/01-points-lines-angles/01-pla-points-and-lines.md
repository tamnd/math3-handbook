---
title: Điểm, đoạn thẳng, đường thẳng và tia
source: content/S7-shapes-area-and-volume/01-points-lines-angles/01-pla-points-and-lines.md
source_hash: "008ce948"
translator: agent
reviewed_by: ""
---

Mọi hình trong cuốn sách này được làm từ các điểm và các đường đi thẳng. Trong bài này, bạn học tên của các phần đó, cách vẽ chúng và cách gọi tên chúng bằng chữ cái.

## Điểm

Một **điểm** đánh dấu một chỗ. Nó không có chiều dài và không có chiều rộng. Nó cho biết ở đâu, và không gì hơn. Trên giấy, ta biểu diễn một điểm bằng một dấu chấm nhỏ, và ta đặt tên cho nó bằng một chữ cái in hoa. Các ngôi sao trong @fig:pla-opening là các điểm A, B, C và D.

## Đoạn thẳng

Các đường Kim vẽ trong @fig:pla-opening dừng lại ở các ngôi sao. Một **đoạn thẳng** là đường đi thẳng giữa hai điểm. Hai điểm đó là hai đầu mút của nó. Ta gọi tên một đoạn thẳng bằng hai đầu mút của nó, nên đường đi từ A đến B là đoạn thẳng AB. Đường đi đó cũng là đoạn thẳng BA.

Một đoạn thẳng có một [[length|độ dài]]. Bạn đo nó bằng thước kẻ, như ở S2, Chương 9: đặt vạch 0 ở một đầu mút và đọc vạch ở đầu mút kia. Các cạnh của một [[triangle|hình tam giác]] và của một [[square|hình vuông]] là các đoạn thẳng.

## Đường thẳng và tia

Mép biển trong @fig:pla-opening không dừng lại. Trong toán học, một **đường thẳng** là một đường đi thẳng kéo dài mãi về cả hai phía. Nó không có đầu mút, nên nó không có độ dài. Ta chỉ vẽ được một phần của đường thẳng. Vì thế ta vẽ một phần và đặt một đầu mũi tên ở mỗi đầu. Các đầu mũi tên nói: “Đường này còn kéo dài nữa.” Ta gọi tên một đường thẳng bằng hai điểm nằm trên nó, nên đường thẳng đi qua C và D là đường thẳng CD.

Tia sáng của ngọn hải đăng nằm giữa hai loại trên. Nó bắt đầu ở ngọn đèn và kéo dài về một phía. Một **tia** là một đường đi thẳng bắt đầu ở một điểm và kéo dài mãi về một phía. Ta vẽ nó với một đầu mũi tên. Ta gọi tên một tia bằng điểm gốc của nó và một điểm nữa nằm trên nó, với điểm gốc viết trước. @fig:pla-three-kinds cho thấy ba loại đường đi thẳng.

::: figure fig:pla-three-kinds {fig=s7-pla-three-kinds width=0.85}
(a) Đoạn thẳng AB dừng lại ở cả hai đầu. (b) Đường thẳng CD kéo dài qua cả hai điểm. (c) Tia EF bắt đầu ở E và kéo dài qua F.
:::

::: pitfall pit:pla-ray-order (Điểm gốc của tia viết trước)
Đoạn thẳng AB và đoạn thẳng BA là cùng một đường đi. Nhưng tia EF và tia FE không giống nhau. Tia EF bắt đầu ở E, đi qua F và kéo dài tiếp. Tia FE bắt đầu ở F, đi qua E và kéo dài tiếp, theo hướng ngược lại. Vì thế khi gọi tên một tia, hãy viết điểm gốc trước.
:::

::: example ex:pla-name-paths (Gọi tên các đường đi)
Trong @fig:pla-opening Kim vẽ bốn đoạn thẳng: AB, BC, CD và DA. Tia sáng là một tia: nó bắt đầu ở ngọn đèn. Nếu ta gọi ngọn đèn là L và một ngôi sao trên tia sáng là S, thì tia sáng là tia LS. Mép biển là một đường thẳng, vì nó kéo dài về cả hai phía.
:::

## Hai điểm, một đường thẳng

Hãy đánh dấu hai điểm trên trang giấy và vẽ một đường thẳng đi qua chúng. Bây giờ hãy thử vẽ một đường thẳng thứ hai đi qua cùng hai điểm đó. Bạn không vẽ được: nó nằm chồng lên đường thứ nhất. Qua hai điểm có đúng một đường thẳng.

Vì thế một người thợ xây chỉ cần hai cái cọc và một sợi dây căng để đánh dấu một bức tường thẳng.

## Có bao nhiêu đoạn thẳng?

Kim nối bốn ngôi sao. Bạn ấy có thể nối mỗi ngôi sao với từng ngôi sao còn lại. Có bao nhiêu đoạn thẳng? @fig:pla-count-segments cho đáp án với 2, 3, 4 và 5 điểm.

::: figure fig:pla-count-segments {fig=s7-pla-count-segments width=0.8}
Mỗi cặp điểm được nối bằng một đoạn thẳng. Không có ba điểm nào nằm trên cùng một đường thẳng.
:::

Ta có thể đếm các đoạn thẳng mà không cần hình vẽ.

::: proposition prop:pla-count-segments (Đếm các đoạn thẳng)
Lấy một số điểm, trong đó không có ba điểm nào nằm trên cùng một đường thẳng, và nối mỗi cặp điểm bằng một đoạn thẳng. Khi có $n$ điểm, thì có $n \times (n - 1) \div 2$ đoạn thẳng.
:::

::: proof (Vì sao lại như vậy)
Hãy đứng ở một trong các điểm. Nó được nối với mọi điểm còn lại, nên có $n - 1$ đoạn thẳng bắt đầu ở đó. Có $n$ điểm, nên nếu ta đếm các đoạn thẳng ở mỗi điểm, ta đếm được $n \times (n - 1)$ đầu mút của các đoạn thẳng. Nhưng mỗi đoạn thẳng có hai đầu mút, nên ta đã đếm mỗi đoạn thẳng hai lần. Vậy số đoạn thẳng là một nửa của $n \times (n - 1)$, tức là $n \times (n - 1) \div 2$.
:::

Với 4 ngôi sao của Kim, quy tắc cho $4 \times 3 \div 2 = 6$ đoạn thẳng. Đó là 4 cạnh của con diều, AB, BC, CD và DA, và thêm 2 đoạn nữa, AC và BD. Với 5 điểm, quy tắc cho $5 \times 4 \div 2 = 10$, như trong @fig:pla-count-segments.

::: check chk:pla-points
1. Vẽ một đoạn thẳng PQ dài 6 cm. Rồi vẽ tia QP. Đầu mũi tên của nó chỉ về phía nào?
2. Một đường thẳng có dài hơn một đoạn thẳng không? Hãy nói vì sao.
3. Sáu thị trấn nằm gần một cái hồ, và không có ba thị trấn nào nằm trên cùng một đường thẳng. Một con đường nối mỗi cặp thị trấn. Có bao nhiêu con đường?
:::
