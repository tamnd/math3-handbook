---
title: Chọn phép tính
source: content/S3-multiplying-and-dividing/11-stories-in-two-steps/04-choose-the-operation.md
source_hash: "27fb39f2"
translator: agent
reviewed_by: ""
---

Mỗi bước của một câu chuyện là một câu chuyện nhỏ với một phép tính. Để chọn phép tính, hãy vẽ bước đó thành một đoạn và hỏi xem điều gì chưa biết. @fig:tws-choose cho thấy bốn đoạn mà bạn gặp thường xuyên nhất.

::: figure fig:tws-choose {fig=s3-tws-choose width=1}
Bốn đoạn cho một bước. Ở (a) và (c), tổng thể chưa biết. Ở (b), một trong hai phần chưa biết. Ở (d), một trong 3 phần bằng nhau chưa biết.
:::

::: proposition prop:tws-choose (Bốn đoạn, bốn phép tính)
Để tìm tổng thể từ hai phần, hãy cộng. Để tìm một phần còn thiếu từ tổng thể và phần kia, hãy trừ. Để tìm tổng thể từ các phần bằng nhau, hãy nhân. Để tìm một phần bằng nhau, hoặc số phần bằng nhau, từ tổng thể, hãy chia.
:::

::: proof (Vì sao lại như vậy)
Ở đoạn (a), hai phần lấp đầy tổng thể, nên tổng thể là tổng của chúng (@prop:bar-whole). Ở đoạn (b), phần còn thiếu là tổng thể bớt đi phần đã biết (@prop:bar-part). Đoạn (c) và đoạn (d) là các đoạn gồm các phần bằng nhau, nên bạn nhân hoặc chia (@prop:tws-equal-parts).
:::

::: example ex:tws-minibus (Hai bước, và một số dư)
Một lớp có 27 bạn nhỏ đi bảo tàng cùng 3 thầy cô giáo. Mỗi xe buýt nhỏ chở được 8 người. Lớp cần bao nhiêu xe buýt nhỏ? Bước 1, một đoạn gồm hai phần: $27 + 3 = 30$ người. Bước 2, một đoạn gồm các phần bằng nhau, mỗi phần 8: $30 \div 8 = 3 \text{ r } 6$. Ba xe buýt nhỏ chở đầy, và vẫn còn 6 người cần chỗ ngồi, nên lớp cần 4 xe buýt nhỏ (@sec:what-to-do-with-the-rest).
:::

::: pitfall pit:tws-one-word (Đọc cả câu chuyện, không chỉ một từ)
Kim có 12 vỏ ốc. Kim có nhiều hơn Ben 4 vỏ ốc. Ben có bao nhiêu vỏ ốc? Lan thấy từ “nhiều hơn” và làm phép cộng: $12 + 4 = 16$. Nhưng Ben có ít vỏ ốc hơn Kim, chứ không phải nhiều hơn. Hãy vẽ hai đoạn: đoạn của Kim là đoạn của Ben và thêm 4. Vậy Ben có $12 - 4 = 8$ vỏ ốc. Hãy chọn phép tính dựa vào đoạn thẳng, không dựa vào một từ.
:::

## Trò chơi: Cửa hàng của lớp

Một trò chơi cho hai người, với hai con xúc xắc, giấy và một cái bút chì. Ở cửa hàng của lớp, một cái bút chì giá 4 và một cục tẩy giá 3, như trong @fig:tws-game. Mỗi người có 30 để tiêu. Đến lượt mình, bạn gieo hai con xúc xắc. Chọn con xúc xắc nào cho số bút chì và con xúc xắc nào cho số cục tẩy. Tìm số tiền phải trả, và viết ra hai bước. Nếu số tiền nhiều hơn 30, bạn không mua gì cả. Người tiêu gần 30 hơn thắng ván đó. Chơi 5 ván.

::: figure fig:tws-game {fig=s3-tws-game width=0.8}
Cửa hàng của lớp: một cái bút chì giá 4 và một cục tẩy giá 3. Lan gieo được 3 và 5.
:::

::: check chk:tws-choose
1. Bạn dùng phép tính nào? (a) 6 cái túi, mỗi túi có 5 quả táo. Có bao nhiêu quả táo? (b) 35 bạn nhỏ chia thành các đội, mỗi đội 5 bạn. Có bao nhiêu đội? (c) Có 40 cái kẹo, và các bạn nhỏ ăn 13 cái. Còn lại bao nhiêu cái kẹo?
2. Vẽ một đoạn cho mỗi bước, và giải: Ben mua 2 quyển sách, mỗi quyển giá 9. Bạn ấy trả bằng một tờ tiền 20. Bạn ấy được trả lại bao nhiêu tiền thừa?
3. Trong trò chơi, Lan gieo được 3 và 5. Hãy tìm hai số tiền mà bạn ấy có thể chọn. Số nào gần 30 hơn?
:::
