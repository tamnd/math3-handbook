---
title: Chọn thứ tự dễ hơn
source: content/S3-multiplying-and-dividing/04-turn-around/04-easier-order.md
source_hash: "0068e3d9"
translator: agent
reviewed_by: ""
---

Kim có 5 đồng xu 10. Ben có 10 đồng xu 5. @fig:trn-coins cho thấy cả hai. Ai có nhiều tiền hơn? Các đồng xu của Kim là 5 chục, tức là 50. Các đồng xu của Ben là 10 lần 5, cũng là 50. Hai bạn có số tiền bằng nhau: $5 \times 10 = 10 \times 5$.

::: figure fig:trn-coins {fig=s3-trn-coins width=1}
(a) 5 đồng xu 10 của Kim. (b) 10 đồng xu 5 của Ben. Cả hai đều đáng giá 50.
:::

Khi tính một tích, bạn có thể chọn thứ tự dễ hơn với mình. Đếm cách 10 dễ hơn đếm cách 5, và đếm 2 bước dễ hơn đếm 9 bước.

::: proposition prop:trn-easier (Dùng thứ tự dễ hơn)
Để tìm một tích, bạn có thể đếm với độ dài bước là thừa số nào cũng được. Hãy chọn thứ tự có các bước mà bạn biết rõ, hoặc có ít bước hơn.
:::

::: proof (Vì sao lại như vậy)
Cả hai thứ tự cho cùng một tích theo @prop:trn-any-order. Vậy đáp số không phụ thuộc vào thứ tự mà bạn đếm.
:::

::: remark rem:trn-two-ways (Hai cách viết)
Cuốn sách này viết số nhóm trước: 3 đĩa, mỗi đĩa 4 cái bánh, là $3 \times 4$. Một số sách viết số vật trong mỗi nhóm trước. Chẳng hạn ở Nhật Bản và Việt Nam, 3 đĩa, mỗi đĩa 4 cái bánh, là $4 \times 3$. Hãy xoay mảng 3 hàng, mỗi hàng 4, và bạn được 4 hàng, mỗi hàng 3, với đúng những cái bánh đó. Vậy tích đều là 12 (@prop:trn-any-order), và trẻ học ở trường nào cũng được cùng một đáp số.
:::

::: example ex:trn-ten-sevens (Bảy chục)
Một gói có 7 cái bút chì, và cả lớp có 10 gói. Đó là $10 \times 7$. Đếm cách 7, 10 lần? Hãy đổi chỗ: $7 \times 10 = 70$. Có 70 cái bút chì.
:::

::: pitfall pit:trn-story-order (Viết theo câu chuyện trước)
Trong một câu chuyện, hãy viết phép nhân theo cách câu chuyện kể: 10 gói, mỗi gói 7, là $10 \times 7$. Sau đó bạn có thể đổi chỗ để đếm. Ben viết $7 \times 10$ cho câu chuyện, rồi bạn ấy nói có 7 gói. Hãy giữ đúng câu chuyện, và chỉ đổi chỗ khi đếm.
:::

## Trò chơi: Thẻ sinh đôi

Trò chơi cho hai người chơi. Viết các phép nhân của bảng nhân 2, 3, 4 và 5 lên các tấm thẻ, mỗi thẻ một phép nhân, như $3 \times 4$ và $4 \times 3$. Bỏ ra các phép nhân có hai thừa số bằng nhau. Trộn các thẻ và úp chúng xuống. Lần lượt mỗi người lật hai thẻ. Nếu chúng là sinh đôi, hãy nói tích và giữ lấy cặp thẻ. Nếu không, úp chúng lại. Người có nhiều cặp hơn thì thắng. @fig:trn-game cho thấy một cặp sinh đôi và hai thẻ không phải sinh đôi.

::: figure fig:trn-game {fig=s3-trn-game width=0.9}
Thẻ sinh đôi: (a) một cặp sinh đôi, $3 \times 4$ và $4 \times 3$; (b) hai thẻ không phải sinh đôi, $2 \times 5$ và $5 \times 3$.
:::

::: check chk:trn-easier
1. Cái nào dễ đếm hơn: $9 \times 2$ đếm cách 2, hay $2 \times 9$ đếm cách 9? Tích bằng bao nhiêu?
2. 4 đồng xu 10 hay 10 đồng xu 4: cái nào đáng giá hơn?
3. Viết câu chuyện “6 hộp, mỗi hộp 5 quả trứng” thành một phép nhân, rồi tính nó theo thứ tự dễ hơn.
:::
