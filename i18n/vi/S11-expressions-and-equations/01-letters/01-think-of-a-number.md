---
title: Nghĩ một số
source: content/S11-expressions-and-equations/01-letters/01-think-of-a-number.md
source_hash: "18c2006d"
translator: agent
reviewed_by: ""
---

Hãy thử trò chơi của @fig:let-opening với vài số do bạn chọn. Bắt đầu với 7: nhân đôi được 14, cộng 6 được 20, chia đôi được 10, trừ 7 được 3. Bắt đầu với 100: bạn được 200, rồi 206, rồi 103, rồi 3. @fig:let-trick-table cho thấy sáu số xuất phát, và số nào cũng kết thúc ở 3.

::: figure fig:let-trick-table {fig=s11-let-trick-table width=0.85}
Trò chơi với sáu số xuất phát. Các hàng khác nhau, nhưng hàng cuối là 3 ở mọi cột.
:::

Bảng làm ta tin rằng đáp số luôn là 3. Nhưng bảng không chứng minh điều đó. Có nhiều số hơn bất kỳ bảng nào chứa nổi, và bảng không cho ta biết điều gì xảy ra với một số không có trong bảng. Ta cần một cách để nói về mọi số cùng một lúc.

## Một cái tên cho mọi số

Cách đó là đặt tên cho số bí mật. Trong @fig:let-opening, tên là chữ $n$. Chữ giống như một cái hộp đóng kín có một số bên trong: ta không nhìn thấy số, nhưng vẫn nói được điều gì xảy ra với nó.

::: definition def:let-variable (Biến) {lean="none: a word for a use of letters in school algebra, not a statement"}
**Biến** là một chữ thay cho một số. Số đó có thể là một số ta chưa biết, hoặc bất kỳ số nào trong một tập hợp ta chọn.
:::

Cùng một chữ có thể chứa những số khác nhau vào những lúc khác nhau, như cái hộp trong @fig:let-box. Trong trò chơi, $n$ là số bí mật của người bạn ấy. Ngày mai một người bạn khác có một số bí mật khác, và $n$ thay cho số đó.

::: figure fig:let-box {fig=s11-let-box width=0.6}
Biến $n$ là tên của một cái hộp. Hôm nay hộp có thể chứa 2, ngày mai chứa 5 và ngày kia chứa 13. Tên thì vẫn giữ nguyên.
:::

::: example ex:let-variables (Chữ trong các quy tắc)
Sau đây là vài quy tắc có chữ.

- Một hộp đựng 6 quả trứng. Vậy $b$ hộp đựng $6 \times b$ quả trứng. Chữ $b$ là số hộp.
- Đi taxi mất 3 euro lúc lên xe và 2 euro cho mỗi ki-lô-mét. Một chuyến đi $k$ ki-lô-mét hết $3 + 2 \times k$ euro. Chữ $k$ là số ki-lô-mét.
- Bây giờ bạn $a$ tuổi. 5 năm nữa bạn $a + 5$ tuổi.
:::

Không phải chữ nào trong toán học cũng là biến. Trong câu “sợi dây dài $5$ m”, chữ m là viết tắt của “mét”. Đó là tên của một đơn vị, và nó không thay cho một số. Trong câu “$a$ là một cạnh của tam giác”, chữ đó gọi tên một cạnh, và độ dài của cạnh là một số mà ta cũng có thể gọi là $a$. Khi gặp một chữ, hãy tự hỏi: chữ này thay cho số nào?

## Vì sao trò chơi luôn đúng

Bây giờ ta chứng minh được rằng trò chơi luôn cho 3. Ta đi theo cái hộp trong @fig:let-opening và không bao giờ nhìn vào bên trong nó.

::: proposition prop:let-trick (Trò chơi cho 3)
Nghĩ một số, nhân đôi số đó, cộng 6, chia đôi kết quả, rồi trừ đi số đã nghĩ. Đáp số là 3 với mọi số xuất phát.
:::

::: proof
Gọi số xuất phát là $n$. Nhân đôi cho ta hai hộp, $2n$. Cộng 6 cho ta hai hộp và sáu đơn vị, $2n + 6$. Chia đôi cắt hai hộp thành một hộp và sáu đơn vị thành ba đơn vị, nên ta có $n + 3$. Bỏ đi cái hộp chứa số xuất phát thì còn lại ba đơn vị. Không ở bước nào ta dùng đến việc trong hộp là số nào, nên đáp số là 3 với mọi số.
:::

::: lean prop:let-trick
:::

Phép chứng minh làm được điều mà bảng không làm được. Bảng chỉ kiểm tra sáu số. Phép chứng minh dùng một chữ cho số bất kỳ, nên nó kiểm tra mọi số cùng một lúc.

::: pitfall pit:let-fruit (Chữ là một số, không phải một đồ vật)
Một số bạn đọc $3a + 2b$ là “3 quả táo và 2 quả chuối”. Cách đọc đó nhanh chóng dẫn đến sai. Trong quy tắc “một cây bút giá $a$ cent và một quyển sách giá $b$ cent”, chữ $a$ là giá của một cây bút tính bằng cent, tức là một số. Khi đó $3a + 2b$ là giá của 3 cây bút và 2 quyển sách. Hãy luôn nói “$a$ là số ...” hoặc “$a$ là giá của ...”.
:::

::: check chk:let-variable
1. Làm trò chơi với số xuất phát 12. Bạn có được 3 không?
2. Một vé xe buýt giá 2 euro. Hãy viết giá của $t$ vé.
3. Trong câu “cái hộp nặng $4$ kg”, chữ kg có phải là biến không?
4. Hãy sửa trò chơi để đáp số luôn là 5. Bạn sửa bước nào?
:::
