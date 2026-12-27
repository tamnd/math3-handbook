---
title: "Một trò chơi với các hộp"
source: content/F13-proof-theory/03-ordinal-notations/01-onot-opening.md
source_hash: "9b45d9f4"
translator: agent
reviewed_by: ""
---

## Một trò chơi có độ dài cố định

Hãy nhìn lại @fig:onot-opening. Quy tắc cố định hai điều: một hộp ở mức 1 hoặc 2 được thay bằng đúng ba hộp, và mỗi hộp trong ba hộp đó thấp hơn đúng một mức. Người chơi chỉ chọn hộp nào được lấy tiếp theo.

Cách chọn không ảnh hưởng đến độ dài. Một hộp không bao giờ tác động lên một hộp khác, nên ta có thể đếm số nước đi mà mỗi hộp gây ra. Một hộp ở mức 0 gây ra một nước đi. Một hộp ở mức 1 gây ra nước đi của chính nó và các nước đi của ba hộp ở mức 0, tức là $1 + 3 \cdot 1 = 4$ nước đi. Một hộp ở mức 2 gây ra $1 + 3 \cdot 4 = 13$ nước đi. Trò chơi kết thúc sau 13 nước đi, dù người chơi làm gì.

Khi có $b$ hộp mới thay cho ba hộp, gọi $M_b(l)$ là số nước đi mà một hộp ở mức $l$ gây ra. Khi đó
$$ M_b(0) = 1, \qquad M_b(l + 1) = 1 + b \cdot M_b(l) . $$ {#eq:onot-moves}
Vậy $M_{10}(2) = 1 + 10 \cdot 11 = 111$. Với $b$ cố định và một trạng thái ban đầu cố định, độ dài của trò chơi bị chặn bởi một số mà ta biết trước nước đi đầu tiên.

## Một trò chơi không có cận

Bây giờ quy tắc trở nên tự do. Một nước đi lấy một hộp ra và đặt vào chỗ của nó một số hữu hạn tùy ý các hộp, ở những mức tùy ý thấp hơn mức của hộp cũ. Người chơi chọn hộp được lấy, chọn số hộp mới và các mức của chúng, và chọn lại trong mỗi nước đi.

Bắt đầu với một hộp ở mức 1. Với mỗi số $n$, người chơi có thể tạo ra một ván chơi gồm $n + 1$ nước đi: nước đi đầu tiên đặt lên bàn $n$ hộp ở mức 0. Vậy trước nước đi đầu tiên, không số nào chặn được độ dài. Sau nước đi đầu tiên thì có một số chặn được. Từ một hộp ở mức 2, người chơi có thể đặt lên bàn $n$ hộp ở mức 1 và có một lựa chọn mới tại mỗi hộp trong số đó.

Có phải mọi ván chơi đều kết thúc không? Ta tìm một đại lượng nhỏ đi trong mỗi nước đi. Số hộp có thể tăng. Mức lớn nhất có thể giữ nguyên trong một thời gian dài. Nhưng số hộp ở mức mà nước đi diễn ra thì giảm, còn các hộp trên mức đó không thay đổi. Các số thứ tự đếm theo đúng cách này. Một trạng thái có $c_i$ hộp ở mức $i$, với $i = 0, \dots, m$, được gán số thứ tự
$$ \omega^m \cdot c_m + \dots + \omega \cdot c_1 + c_0 . $$ {#eq:onot-state}

::: example ex:onot-game-ends (Mỗi ván chơi tự do đều kết thúc)
Một nước đi lấy ra một hộp ở mức $i$. Các số $c_m, \dots, c_{i + 1}$ giữ nguyên, số $c_i$ giảm một lượng bằng 1, còn $c_{i - 1}, \dots, c_0$ có thể trở thành bất kỳ số nào. Hãy bỏ các số hạng có $c_j = 0$. Khi đó @eq:onot-state là một [[cantor-normal-form|dạng chuẩn Cantor]], và theo @prop:oar-normal-compare, chỗ khác nhau đầu tiên giữa hai dạng như vậy quyết định dạng nào nhỏ hơn. Chỗ khác nhau đầu tiên là ở mức $i$, và ở mức đó trạng thái mới có ít hộp hơn. Vậy số thứ tự của trạng thái mới nhỏ hơn. Không có dãy giảm vô hạn các số thứ tự (phần 4 của @prop:wo-basic-facts), nên ván chơi kết thúc.
:::

Dưới đây lại là trò chơi 13 nước đi, với ba hộp mới thấp hơn đúng một mức, khi người chơi luôn lấy một hộp ở mức nhỏ nhất:
$$ \begin{gathered} \omega^2 > \omega \cdot 3 > \omega \cdot 2 + 3 > \omega \cdot 2 + 2 > \omega \cdot 2 + 1 > \omega \cdot 2 > \omega + 3 \\ > \omega + 2 > \omega + 1 > \omega > 3 > 2 > 1 > 0 . \end{gathered} $$ {#eq:onot-thirteen}
Có 14 số thứ tự và 13 bước. Số thứ tự đầu tiên là một số thứ tự giới hạn, và nó không nói ván chơi sẽ dài bao nhiêu. Mỗi bước đi từ một số thứ tự giới hạn là một lần chọn một số.

## Từ các mức đến các mã

Mọi số thứ tự trong @eq:onot-state đều nhỏ hơn $\omega^\omega$, vì các mức là các số tự nhiên. Nhưng chứng minh trên chỉ dùng việc các mức so sánh được với nhau và không thể giảm mãi. Các trạng thái của trò chơi cũng có tính chất này, nên chúng có thể làm mức cho một trò chơi thứ hai. Một hộp của trò chơi thứ hai có mức là một số thứ tự nhỏ hơn $\omega^\omega$, và mỗi trạng thái của trò chơi đó là một số thứ tự nhỏ hơn $\omega^{\omega^\omega}$. Các trạng thái của trò chơi thứ hai là các mức của trò chơi thứ ba, và cứ thế tiếp tục. Các số thứ tự xuất hiện trong một trò chơi nào đó của dãy trò chơi này chính là các số thứ tự dưới $\varepsilon_0$.

Mỗi đối tượng ở đây đều hữu hạn: một hộp chứa một danh sách các hộp, các hộp này lại chứa các danh sách hộp, và các danh sách ở trong cùng thì rỗng. Vì vậy ta có thể đưa chúng vào máy tính. Mục tiếp theo làm việc này.

::: check chk:onot-opening

1. Từ một hộp ở mức 2, trò chơi có bao nhiêu nước đi nếu mỗi lần có hai hộp mới thấp hơn đúng một mức?
2. Trong trò chơi tự do bắt đầu từ một hộp ở mức 2, người chơi có thể tạo ra một ván chơi có đúng 100 nước đi không?
3. Thay đổi quy tắc tự do: một hộp mới cũng được phép có cùng mức với hộp cũ. Mỗi ván chơi có còn kết thúc không, và bước nào của @ex:onot-game-ends không còn đúng?
:::
