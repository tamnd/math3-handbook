---
title: So sánh bằng số trung bình cộng
source: content/S8-patterns-rules-and-data/08-the-mean/05-fsh-compare.md
source_hash: "0f77fd73"
translator: agent
reviewed_by: ""
---

Kim và Ben thi nhảy xa. Kim nhảy 3 lần: 105, 115 và 110 cm. Ben nhảy 4 lần: 100, 110, 95 và 115 cm. Ai nhảy giỏi hơn? Tổng của Ben, 420 cm, nhiều hơn tổng của Kim, 330 cm, nhưng Ben nhảy nhiều lần hơn. Để công bằng, hãy so sánh các số trung bình cộng, như ở @fig:fsh-jumps.

::: figure fig:fsh-jumps {fig=s8-fsh-jumps width=1}
3 lần nhảy của Kim và 4 lần nhảy của Ben, tính bằng cm. Mỗi chấm là một lần nhảy, và cái nêm đánh dấu số trung bình cộng. Số trung bình cộng của Kim là 110 cm, và của Ben là 105 cm.
:::

Số trung bình cộng của Kim là $330 \div 3 = 110$ cm. Số trung bình cộng của Ben là $420 \div 4 = 105$ cm. Tính theo lần nhảy trung bình, Kim nhảy xa hơn 5 cm. Số trung bình cộng giúp bạn so sánh các nhóm có số phần tử khác nhau, vì nó cho biết mỗi phần tử có bao nhiêu.

::: example ex:fsh-classes (Hai lớp)
Lớp A có 25 bạn, và các bạn đọc 150 quyển sách trong học kỳ này. Lớp B có 30 bạn, và các bạn đọc 165 quyển sách. Lớp B đọc nhiều sách hơn, nhưng tính theo mỗi bạn thì lớp A đọc $150 \div 25 = 6$ quyển, còn lớp B đọc $165 \div 30 = 5.5$ quyển.
:::

Số trung bình cộng không phải lúc nào cũng kể một câu chuyện đúng. @fig:fsh-pocket cho thấy tiền tiêu vặt của năm bạn trong một tuần.

::: figure fig:fsh-pocket {fig=s8-fsh-pocket width=0.7}
Tiền tiêu vặt của năm bạn trong một tuần, tính bằng nghìn đồng: 2, 2, 3, 3 và 40. Số trung bình cộng là 10, nhưng bốn trong năm bạn được ít hơn 4.
:::

::: pitfall pit:fsh-one-large (Một số rất lớn kéo số trung bình cộng)
Tổng số tiền tiêu vặt là 50 nghìn đồng, nên số trung bình cộng là $50 \div 5 = 10$. Một bạn mới nghe nói “số trung bình cộng là 10” có thể nghĩ rằng hầu hết các bạn được khoảng 10. Thật ra bốn trong năm bạn chỉ được 2 hoặc 3. Một số rất lớn kéo số trung bình cộng lên. Trước khi dùng một số trung bình cộng, hãy nhìn các số.
:::

Ở S13 (Dữ liệu và xác suất), bạn gặp những cách khác để mô tả phần giữa của một dãy số, những cách không bị một số rất lớn kéo đi nhiều như vậy.

## Trò chơi: Tạo số trung bình cộng

Dành cho 2 đến 4 người chơi, với một con xúc xắc và các thẻ số từ 1 đến 10 (mỗi số bốn thẻ).

1. Gieo xúc xắc. Số trên xúc xắc là số đích.
2. Chia cho mỗi người chơi 5 thẻ.
3. Mỗi người chơi chọn 3 thẻ của mình và tìm số trung bình cộng của chúng, như ở @fig:fsh-game.
4. Người chơi có số trung bình cộng gần số đích nhất được một điểm. Nếu hai người chơi hòa nhau, cả hai cùng được điểm. Người chơi đầu tiên được 5 điểm sẽ thắng.

::: figure fig:fsh-game {fig=s8-fsh-game width=1}
Một ván “Tạo số trung bình cộng”. Xúc xắc ra 6. Từ các thẻ trên tay 2, 9, 5, 10 và 4, các thẻ 9, 5 và 4 có số trung bình cộng $(9 + 5 + 4) \div 3 = 6$, đúng bằng số đích.
:::

Một mẹo: hãy dùng “phần vượt bằng phần thiếu” (@prop:fsh-balance) để chọn thẻ cho nhanh. Với số đích 6, các thẻ 9, 5 và 4 vượt 3, thiếu 1 và thiếu 2.

::: check chk:fsh-compare
1. Mai ghi được 12, 15 và 18 điểm trong 3 ván. Sam ghi được 14, 16, 10 và 20 điểm trong 4 ván. Số trung bình cộng của ai cao hơn?
2. Tuổi của năm người ở một bữa tiệc là 8, 9, 9, 10 và 64. Tìm số tuổi trung bình cộng. Nó có mô tả tốt bữa tiệc không?
3. Trong “Tạo số trung bình cộng”, số đích là 4, và các thẻ trên tay bạn là 1, 8, 3, 6 và 10. Ba thẻ nào cho số trung bình cộng là 4?
:::
