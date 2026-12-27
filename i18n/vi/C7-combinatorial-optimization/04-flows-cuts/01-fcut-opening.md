---
title: "Hai thị trấn nối với nhau mạnh đến đâu?"
source: content/C7-combinatorial-optimization/04-flows-cuts/01-fcut-opening.md
source_hash: "9f466c1f"
translator: agent
reviewed_by: ""
---

## Xe tải thay cho kilômét

Hãy lấy bản đồ của @sec:gopt-opening và quên các độ dài đi. Bây giờ mỗi con đường có một *khả năng thông qua*, tức là số xe tải mỗi phút mà nó chở được theo mỗi chiều.

| đường | AB | AC | AH | BC | BE | BH | CD | CF | DE | DG | EH | FG |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| xe tải mỗi phút | 2 | 4 | 3 | 1 | 5 | 5 | 1 | 1 | 1 | 3 | 3 | 4 |

Bạn có thể gửi ba xe tải mỗi phút từ A đến F không? Hãy thử trước khi đọc tiếp. Một lời giải dùng các đường đi A, C, F và A, C, D, G, F và A, H, E, D, G, F, mỗi đường đi một xe. Khi đó con đường AC chở hai xe, DG và FG cũng vậy. Mỗi con đường khác chở nhiều nhất một xe.

Bốn xe thì không thể được. Hãy nhìn các thị trấn D, F và G trong @fig:fcut-opening. Mỗi xe đến F phải đi vào nhóm này, mà chỉ các con đường CD, CF và DE dẫn vào đó. Cả ba cộng lại chở được 3 xe. *Một nhóm thị trấn chứa F mà không chứa A là một chứng minh rằng không thể có thêm xe nào đến nơi*. Một nhóm như thế là phía của đỉnh thu trong một [[s-t-cut|lát cắt s-t]] của D12, với A là đỉnh phát và F là đỉnh thu.

Với hai thị trấn $x$ và $y$, gọi $\lambda(x, y)$ là khả năng thông qua nhỏ nhất của một nhóm chứa đúng một trong hai thị trấn đó. Khả năng thông qua của một nhóm là tổng trên các con đường đi ra khỏi nhóm. Mỗi con đường dùng được theo cả hai chiều, nên một nhóm và phần bù của nó có cùng khả năng thông qua, và $\lambda(x, y) = \lambda(y, x)$. Hãy thay mỗi con đường bằng hai cung, mỗi chiều một cung. Theo @thm:flw-max-flow-min-cut, số $\lambda(x, y)$ cũng là số xe tải lớn nhất có thể đi từ $x$ đến $y$ mỗi phút. Nếu trên một con đường có xe đi ngược chiều gặp nhau, hãy cho cả hai xe quay đầu: luồng vẫn như cũ, còn con đường bớt xe.

## Hai mươi tám câu hỏi

Có 28 cặp thị trấn. Đây là $\lambda$ của tất cả các cặp.

| | B | C | D | E | F | G | H |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | 7 | 6 | 3 | 7 | 3 | 3 | 7 |
| B | | 6 | 3 | 9 | 3 | 3 | 11 |
| C | | | 3 | 6 | 3 | 3 | 6 |
| D | | | | 3 | 4 | 4 | 3 |
| E | | | | | 3 | 3 | 9 |
| F | | | | | | 5 | 3 |
| G | | | | | | | 3 |

Hãy kiểm tra một ô bằng tay. Các con đường ở H chở được $3 + 5 + 3 = 11$ xe, các con đường ở B chở được $2 + 1 + 5 + 5 = 13$ xe. Vậy $\lambda(B, H) \le 11$. Và 11 xe có thể đi từ B đến H: 5 xe trên con đường nối thẳng, 3 xe qua E, 2 xe qua A, và một xe qua C rồi A. Con đường AH chở $2 + 1 = 3$ xe.

Bảng có 28 ô nhưng chỉ có bảy số khác nhau: 3, 4, 5, 6, 7, 9 và 11. Số 3 xuất hiện 15 lần. Đó có phải là một sự tình cờ của bản đồ này không? Hãy xét ba thị trấn, chẳng hạn A, B và D. Ba số là $\lambda(A, B) = 7$ và $\lambda(A, D) = \lambda(B, D) = 3$. Trong mỗi bộ ba, hai số nhỏ nhất bằng nhau. Lý do như sau. Một nhóm chứa đúng một trong hai thị trấn $x$ và $z$ thì cũng chứa đúng một trong hai thị trấn $x$ và $y$, hoặc đúng một trong hai thị trấn $y$ và $z$, dù thị trấn $y$ nằm ở đâu. Vậy
$$ \lambda(x, z) \ge \min(\lambda(x, y), \lambda(y, z)) . $$ {#eq:fcut-ultra}
Hãy lấy $\lambda(x, z)$ là số nhỏ nhất trong ba số. Khi đó giá trị nhỏ nhất ở vế phải không lớn hơn nó, nên một trong hai số kia bằng nó.

## Một cây có bảy số

Bất đẳng thức @eq:fcut-ultra có một hệ quả bất ngờ. Hãy vẽ cả 28 đoạn nối giữa các thị trấn, và cho đoạn nối $xy$ trọng số $\lambda(x, y)$. Lấy một cây khung $T$ có tổng trọng số lớn nhất. Cho $x$ và $y$ là hai thị trấn, và đi theo đường đi giữa chúng trong $T$.

- Dùng @eq:fcut-ultra nhiều lần dọc theo đường đi, ta thấy $\lambda(x, y)$ ít nhất bằng trọng số nhỏ nhất trên đường đi.
- Nếu $\lambda(x, y)$ lớn hơn một trọng số nào đó trên đường đi, ta có thể đổi cạnh ấy của $T$ lấy $xy$ và được một cây nặng hơn.

Vậy $\lambda(x, y)$ đúng bằng trọng số nhỏ nhất trên đường đi. Một cây trên tám thị trấn có bảy cạnh. *Do đó có nhiều nhất bảy số khác nhau, và một cây cho thấy tất cả.* Điều này đúng cho mọi đồ thị có khả năng thông qua: với $n$ đỉnh có nhiều nhất $n - 1$ số khác nhau.

Một cây như thế có các cạnh AB 7, AC 6, CD 3, BE 9, DG 4, FG 5 và BH 11. Hãy đọc $\lambda(E, F)$: đường đi là E, B, A, C, D, G, F với các số 9, 7, 6, 3, 4, 5, và số nhỏ nhất là 3. Cây còn cho thấy nhiều hơn nữa. Hãy bỏ cạnh CD khỏi cây. Hai phần là $\{A, B, C, E, H\}$ và $\{D, F, G\}$, và phần thứ hai chính là nhóm trong @fig:fcut-opening. Trong @sec:fcut-gomory-hu, ta sẽ thấy rằng đó cũng không phải là sự tình cờ, và @fig:fcut-tree vẽ cây này.

::: pitfall pit:fcut-weak-town (Các con đường ở một thị trấn không nói lên nó được nối mạnh đến đâu)
Các con đường ở A chở được 9 xe và các con đường ở G chở được 7 xe. Nhưng $\lambda(A, G) = 3$. Khả năng thông qua của các con đường ở $x$ và ở $y$ chỉ cho một cận trên của $\lambda(x, y)$, không cho gì hơn.
:::

## Chương này hỏi gì

Bảng trên gợi ra bốn câu hỏi, và mỗi câu có chỗ của nó trong chương này.

1. *Một cặp.* D12 tìm luồng lớn nhất bằng các đường tăng. Có phương pháp nào hoàn toàn không tìm đường đi không? Đó là @sec:fcut-push-relabel.
2. *Chi phí.* Hai kế hoạch có thể chở cùng một số xe tải mà kế hoạch này rẻ hơn kế hoạch kia. Kế hoạch nào rẻ nhất, và chứng chỉ của nó là gì? Đó là @sec:fcut-costs, và hai mục sau đó đưa ra các thuật toán.
3. *Mọi cặp.* Cây ở trên có được từ cả 28 số. Có thể tìm nó bằng bảy lần tính luồng không? Đó là @sec:fcut-gomory-hu.
4. *Không có cặp nào.* Số nhỏ nhất trong bảng là 3. Đó là khả năng thông qua của nhóm yếu nhất trong mọi nhóm. Có $2^7 - 1 = 127$ cách chia tám thị trấn thành hai nhóm khác rỗng. Có cách nào tìm thẳng ra cách chia tốt nhất không? Đó là @sec:fcut-global.

::: check chk:fcut-opening
1. Tìm một nhóm chứng minh $\lambda(A, B) \le 7$. Những con đường nào đi ra khỏi nhóm đó?
2. Có người đo giữa ba thị trấn $x$, $y$ và $z$ và được các số $\lambda(x, y) = 5$, $\lambda(y, z) = 8$ và $\lambda(x, z) = 6$. Vì sao chắc chắn có sai sót?
3. Con đường DE bị đóng. Những số nào trong hàng của A thay đổi, và thành bao nhiêu?
:::
