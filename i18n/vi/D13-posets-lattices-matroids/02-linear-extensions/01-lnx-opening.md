---
title: "Một câu hỏi cho trọng tài"
source: content/D13-posets-lattices-matroids/02-linear-extensions/01-lnx-opening.md
source_hash: "b88af046"
translator: agent
reviewed_by: ""
---

Ba vận động viên $a$, $b$ và $c$ về đích trong một cuộc đua, và không có hai người nào về đích cùng lúc. Bạn không nhìn thấy lúc về đích. Bạn chỉ biết một điều: $a$ về đích trước $b$. Không có thông tin nào về $c$. Một trọng tài đã thấy cả cuộc đua. Trọng tài chỉ trả lời một loại câu hỏi: “$x$ có về đích trước $y$ không?” Bạn muốn biết đầy đủ thứ tự về đích với càng ít câu hỏi càng tốt.

Có ba thứ tự về đích phù hợp với điều bạn biết. Từ người đầu tiên đến người cuối cùng, chúng là
$$ c \, a \, b, \qquad a \, c \, b, \qquad a \, b \, c . $$ {#eq:lnx-three-orders}
Trong mỗi thứ tự, $a$ đứng trước $b$, còn $c$ chiếm một trong ba vị trí. @fig:lnx-judge vẽ điều đã biết thành một tập sắp thứ tự, với $a$ nằm dưới $b$ và $c$ đứng riêng, và vẽ ba thứ tự thành ba cột.

Bạn nên hỏi câu nào trước? Câu hỏi “$a$ có về đích trước $b$ không?” là vô ích, vì bạn đã biết câu trả lời. Câu hỏi “$a$ có về đích trước $c$ không?” có câu trả lời “không” trong một thứ tự, $c \, a \, b$, và câu trả lời “có” trong hai thứ tự. Vậy nó chia ba thứ tự theo tỉ lệ 1:2. Câu hỏi “$b$ có về đích trước $c$ không?” cũng chia chúng theo tỉ lệ 1:2: câu trả lời là “có” chỉ trong $a \, b \, c$.

Không có câu hỏi nào chia ba thứ tự tốt hơn. Một câu trả lời để lại một số nguyên các thứ tự, nên một trong hai câu trả lời để lại ít nhất hai trong ba thứ tự. Trong trường hợp xấu nhất, bạn cần hai câu hỏi, và hai câu hỏi là đủ. Sau câu trả lời “có” cho câu hỏi “$a$ trước $c$?”, câu hỏi “$b$ trước $c$?” tách hai thứ tự còn lại.

Bây giờ lấy một tập vận động viên bất kỳ và một tập điều đã biết bất kỳ. Mỗi điều đã biết nói rằng một vận động viên về đích trước một vận động viên khác, và các điều đã biết không mâu thuẫn với nhau. Có phải luôn có một câu hỏi chia các thứ tự có thể xảy ra với tỉ lệ ít nhất là 1:2, trừ khi chỉ còn lại một thứ tự? Khi đó, sau mỗi câu trả lời, còn lại nhiều nhất hai phần ba số thứ tự, và số câu hỏi tăng chậm. Đó là giả thuyết $1/3$-$2/3$. S. S. Kislitsyn phát biểu nó năm 1968. Tháng 12 năm 2026 có hai công trình tuyên bố đã chứng minh nó, và vào ngày 29 tháng 12 năm 2026 chưa công trình nào trong hai công trình đó được bình duyệt. @sec:lnx-known nêu chi tiết. Chương này chứng minh giả thuyết cho một trường hợp quan trọng.

Các điều đã biết lập thành một tập sắp thứ tự $P$ trên tập các vận động viên, và các thứ tự về đích có thể xảy ra là các mở rộng tuyến tính của $P$. @sec:lnx-extensions định nghĩa chúng và chứng minh các tính chất đầu tiên của chúng. @sec:lnx-counting và @sec:lnx-forests đếm chúng, và @sec:lnx-order-polynomial tìm số của chúng trong một đa thức. @sec:lnx-balance đo xem một câu hỏi chia chúng tốt đến đâu. @sec:lnx-width-two phát biểu giả thuyết và chứng minh nó cho các tập sắp thứ tự có độ rộng $2$. @sec:lnx-known nói những gì đã biết cho các tập sắp thứ tự khác.

Mọi tập sắp thứ tự trong chương này đều hữu hạn. Ta viết $n$ cho số phần tử của tập sắp thứ tự $P$.

::: check chk:lnx-opening

1. Bốn vận động viên về đích trong một cuộc đua. Bạn biết rằng $a$ về đích trước $b$ và $c$ về đích trước $d$. Liệt kê các thứ tự về đích có thể xảy ra, và tìm một câu hỏi chia chúng theo tỉ lệ 3:3.
2. Bạn chỉ biết rằng $a$ về đích trước $c$ và $b$ về đích trước $c$. Có bao nhiêu thứ tự có thể xảy ra, và câu hỏi nào tách chúng?
3. Với năm thứ tự có thể xảy ra, một câu hỏi cho được cách chia tốt nhất nào? Vì sao không bao giờ tốt hơn tỉ lệ 2:3?
:::
