---
title: Từ một câu chuyện đến một phương trình
source: content/S8-patterns-rules-and-data/07-missing-number/05-mbx-stories.md
source_hash: "46b1596b"
translator: agent
reviewed_by: ""
---

Ben mua 3 cái bút cùng giá, và một quyển vở giá 2 nghìn đồng. Bạn ấy trả tất cả 11 nghìn đồng. Một cái bút giá bao nhiêu? Ben làm theo năm bước.

1. Chọn ẩn. Giá của một cái bút là $\square$.
2. Vẽ một sơ đồ đoạn thẳng của câu chuyện, như trong @fig:mbx-story.
3. Viết phương trình: $3 \times \square + 2 = 11$.
4. Giải nó. Làm ngược “$+ 2$”: $11 - 2 = 9$. Làm ngược “$\times 3$”: $9 \div 3 = 3$.
5. Kiểm tra trong câu chuyện, và trả lời bằng lời. Ba cái bút giá 3 và quyển vở có giá tổng cộng là $9 + 2 = 11$. Một cái bút giá 3 nghìn đồng.

::: figure fig:mbx-story {fig=s8-mbx-story width=1}
Sơ đồ đoạn thẳng của câu chuyện của Ben: ba phần bằng nhau cho các cái bút và một phần 2 cho quyển vở làm thành 11.
:::

::: example ex:mbx-cinema (Vé xem phim)
Bốn người bạn mua 4 vé xem phim và một xô bỏng ngô giá 6 nghìn đồng. Họ trả 38 nghìn đồng. Gọi $t$ là giá của một vé. Khi đó $4t + 6 = 38$. Làm ngược “$+ 6$”: 32. Làm ngược “$\times 4$”: 8. Một vé giá 8 nghìn đồng. Kiểm tra: $4 \times 8 + 6 = 38$. Ở đây $t$ là một giá tiền, chứ không phải một cái vé (@sec:ltr-number).
:::

::: example ex:mbx-ages (Hai số tuổi)
Tuổi của dì Kim gấp 3 lần tuổi của Kim, và dì hơn Kim 20 tuổi. Hãy vẽ một đoạn thẳng gồm 1 ô cho Kim và một đoạn thẳng gồm 3 ô cho dì. Đoạn thẳng của dì dài hơn 2 ô, và phần đó là 20 tuổi. Vậy $2 \times \square = 20$, và $\square = 10$. Kim 10 tuổi. Kiểm tra: dì của bạn ấy $3 \times 10 = 30$ tuổi, và $30 - 10 = 20$.
:::

::: pitfall pit:mbx-question (Trả lời đúng câu được hỏi)
Trong câu chuyện về hai số tuổi, giả sử câu hỏi là “Dì bao nhiêu tuổi?”. Ô trống là 10, nhưng 10 là tuổi của Kim. Câu trả lời là $3 \times 10 = 30$ tuổi. Trước khi trả lời, hãy đọc lại câu hỏi.
:::

## Trò chơi: Nghĩ một số

Dành cho 2 người chơi, với giấy và một cái bút chì.

1. Người chơi A nghĩ một số tự nhiên từ 1 đến 20 và giữ bí mật.
2. A nói to hai bước làm với số đó, chẳng hạn “Tớ nhân đôi nó. Tớ cộng 5.” Rồi A nói kết quả.
3. Người chơi B viết phương trình, chẳng hạn $2 \times \square + 5 = 31$, và giải nó, như trong @fig:mbx-game.
4. A cho xem số bí mật. Nếu B đúng, B được một điểm. Rồi đổi vai.

::: figure fig:mbx-game {fig=s8-mbx-game width=1}
Một ván “Nghĩ một số”. Số bí mật của Kim đi qua “$\times 2$” và “$+ 5$” và cho 31. Ben làm ngược các bước từ phải sang trái: $31 - 5 = 26$ và $26 \div 2 = 13$.
:::

Để trò chơi khó hơn, hãy dùng ba bước, hoặc một bước như “Tớ nhân nó với chính nó”. Khi đó B có thể phải đoán, kiểm tra và điều chỉnh.

::: check chk:mbx-stories
1. Kim mua 5 hình dán cùng giá. Bạn ấy trả bằng một tờ 20 nghìn đồng và được trả lại 5 nghìn đồng. Viết một phương trình, và tìm giá của một hình dán.
2. Trong “Nghĩ một số”, Ben nói: “Tớ nhân nó với 4. Tớ bớt 3. Tớ được 29.” Số của bạn ấy là số nào?
3. Bố của Ben 41 tuổi. Tuổi của bố hơn 4 lần tuổi của Ben là 5 tuổi. Ben bao nhiêu tuổi?
:::
