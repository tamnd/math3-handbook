---
title: "Các tính chất của phép cộng"
source: content/S10-integers-and-rational-numbers/03-adding-integers/04-laws-of-adding.md
source_hash: "edcc102f"
translator: agent
reviewed_by: ""
---

Leo xem tài khoản ngân hàng của mình trong một tuần. Thứ Hai, bạn ấy nhận 12 vì giúp một người hàng xóm. Thứ Ba, bạn ấy trả 5 cho một cuốn sách, và thứ Tư trả 8 cho một tấm vé. Thứ Năm, bạn ấy được một người bạn trả lại 3, và thứ Sáu bạn ấy trả 6 cho bữa trưa. Đầu tuần, tài khoản của bạn ấy ở mức 0. Bây giờ tài khoản ở đâu? Bạn ấy có thể cộng từng số một. Có cách nào nhanh hơn không?

## Thứ tự và cách nhóm không quan trọng

Với các số bằng 0 hoặc lớn hơn 0, bạn đã biết hai tính chất của phép cộng. Tính chất giao hoán nói rằng $a + b = b + a$: thứ tự không quan trọng. Tính chất kết hợp nói rằng $(a + b) + c = a + (b + c)$: cách nhóm không quan trọng. Các tính chất này có còn đúng khi một vài số là số âm không? @fig:iad-swap thử tính chất thứ nhất với $-2 + 5$ và $5 + (-2)$.

::: figure fig:iad-swap {fig=s10-iad-swap width=1}
Thứ tự của phép cộng. (a) Từ 0, lần di chuyển $-2$ rồi lần di chuyển $+5$ dừng ở 3. (b) Từ 0, lần di chuyển $+5$ rồi lần di chuyển $-2$ cũng dừng ở 3. Vậy $-2 + 5 = 5 + (-2)$.
:::

::: proposition prop:iad-laws (Các tính chất của phép cộng với mọi số)
Với mọi số $a$, $b$ và $c$, dương, âm hay bằng 0:

1. $a + b = b + a$ (tính chất giao hoán);
2. $(a + b) + c = a + (b + c)$ (tính chất kết hợp);
3. $a + 0 = a$.
:::

::: proof
Ta xem các số nguyên như các nhóm thẻ. Tổng $a + b$ là nhóm mà bạn có được khi gộp các thẻ của $a$ và các thẻ của $b$ lại với nhau. Đặt $b$ vào cùng $a$ cho cùng một đống thẻ như đặt $a$ vào cùng $b$. Vậy $a + b = b + a$. Với ba số, bạn gộp ba nhóm lại với nhau. Bạn ghép hai nhóm nào trước cũng được, vì đống thẻ cuối cùng có cùng những tấm thẻ. Vậy $(a + b) + c = a + (b + c)$. Cộng 0 có nghĩa là không thêm thẻ nào, nên $a + 0 = a$. Với phân số và số thập phân, ta dùng các lần di chuyển: điểm kết thúc của một chuỗi di chuyển chỉ phụ thuộc vào tổng quãng đường bạn đi sang phải và tổng quãng đường bạn đi sang trái.
:::

Các tính chất này cho biết một tổng của nhiều số chỉ có một giá trị, dù thứ tự và cách nhóm thế nào. Vì vậy ta có thể viết $-2 + 5 + (-4)$ mà không cần dấu ngoặc để nhóm, và ta có thể cộng các số của nó theo bất kỳ thứ tự nào.

::: example ex:iad-laws (Dùng các tính chất để cộng nhanh)
1. $-37 + 59 + 37$. Đặt các số đối cạnh nhau: $-37 + 37 = 0$. Vậy tổng là $0 + 59 = 59$.
2. $-6 + 13 + (-4)$. Đặt các số âm cạnh nhau: $-6 + (-4) = -10$. Rồi $-10 + 13 = 3$.
3. $2.5 + (-7) + 7.5$. Đặt $2.5$ và $7.5$ cạnh nhau: $10$. Rồi $10 + (-7) = 3$.
:::

::: example ex:iad-laws-non (Một phản ví dụ)
Leo đổi chỗ các số của $8 + (-3)$, và viết $3 + (-8)$. Đây không phải là cùng một tổng: $8 + (-3) = 5$, nhưng $3 + (-8) = -5$. Bạn ấy đã chuyển dấu âm từ số này sang số kia. Một dấu thuộc về số của nó. Khi bạn đổi thứ tự, mỗi số giữ dấu của chính nó: $8 + (-3) = -3 + 8$.
:::

## Gom các số dương và các số âm

Các tính chất cho ta một cách làm nhanh với một tổng dài. Gom tất cả các số dương, gom tất cả các số âm, cộng mỗi nhóm, rồi cộng hai kết quả. @fig:iad-chain cho thấy tuần của Leo như một chuỗi di chuyển từ 0.

::: figure fig:iad-chain {fig=s10-iad-chain width=1}
Tài khoản của Leo trong một tuần, như các lần di chuyển từ 0, xếp chồng từ dưới lên: $+12$, $-5$, $-8$, $+3$ và $-6$. Lần di chuyển cuối cùng dừng ở $-4$.
:::

::: example ex:iad-collect (Một tuần tiền bạc)
Tìm $12 + (-5) + (-8) + 3 + (-6)$.

Bước 1. Gom các số dương. $12 + 3 = 15$.

Bước 2. Gom các số âm. $-5 + (-8) + (-6) = -19$, theo quy tắc cho hai số cùng dấu.

Bước 3. Cộng hai kết quả. $15 + (-19)$ là tổng hai số khác dấu. $19 - 15 = 4$, và $-19$ có giá trị tuyệt đối lớn hơn. Vậy tổng là $-4$.

Bước 4. Trả lời câu hỏi. Tài khoản của Leo ở mức $-4$: bạn ấy nợ 4. @fig:iad-chain cho thấy cùng điểm kết thúc đó.
:::

Với cách làm này, chỉ một bước cần đến quy tắc cho hai số khác dấu. Mỗi nhóm gồm các số cùng một dấu, nên dễ cộng.

::: example ex:iad-scores (Điểm trong một cuộc thi đố)
Trong một cuộc thi đố, một câu trả lời đúng được $+4$ điểm, một câu trả lời sai được $-1$ điểm và không trả lời được 0 điểm. Các câu trả lời của Mai được $4$, $-1$, $4$, $0$, $-1$, $-1$, $4$, $-1$ điểm. Các điểm dương của bạn ấy cộng lại được $4 + 4 + 4 = 12$. Các điểm âm của bạn ấy cộng lại được $-1 + (-1) + (-1) + (-1) = -4$. Tổng điểm của bạn ấy là $12 + (-4) = 8$.
:::

::: pitfall pit:iad-lose-sign (Mỗi số giữ dấu của nó)
Khi bạn sắp xếp lại một tổng dài, hãy chép mỗi số cùng với dấu của chính nó. Bạn nên khoanh tròn các số âm trước, rồi gạch bỏ mỗi số khi bạn đưa nó vào một nhóm. Cuối cùng, đếm các số trong các nhóm của bạn: số lượng phải bằng số lượng các số trong tổng.
:::

::: check chk:iad-laws-of-adding
1. Tính nhẩm $-45 + 18 + 45$.
2. Tìm $-3 + 8 + (-7) + 2 + (-5)$ bằng cách gom các số dương và các số âm.
3. Một thang máy bắt đầu ở tầng 0. Nó di chuyển $+6$, $-4$, $-5$, $+2$ và $-3$ tầng. Nó dừng ở đâu?
4. $-9 + 4$ có giống $4 + (-9)$ không? Nó có giống $9 + (-4)$ không? Giải thích.
:::
