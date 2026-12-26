---
title: Tháp Hà Nội, đường thẳng và thỏ
source: content/D1-discrete-mathematics/06-recurrence-relations/01-first-examples.md
source_hash: "b16df41f"
translator: agent
reviewed_by: ""
---

Mục này lập các hệ thức truy hồi cho bốn bài toán. Trong mỗi bài, ta cắt một đối tượng cỡ $n$ thành một đối tượng cỡ nhỏ hơn và một phần nhỏ thêm vào. Khi đó số đếm cho cỡ $n$ đến từ các số đếm cho các cỡ nhỏ hơn. Sau đó ta giải hệ thức truy hồi: ở đây bằng phỏng đoán và quy nạp, và từ Mục 2 trở đi bằng một phương pháp.

## Tháp Hà Nội

Gọi $T_n$ là số bước ít nhất để chuyển một tháp $n$ đĩa từ một cọc sang một cọc khác, với các luật chơi ở đầu chương. Một đĩa cần một bước, nên $T_1 = 1$, và $T_0 = 0$. @fig:rec-hanoi cho thấy 7 bước là đủ cho ba đĩa.

::: proposition prop:hanoi-moves (Tháp Hà Nội)
Với mỗi $n \ge 1$, $T_n = 2 T_{n-1} + 1$. Vậy $T_n = 2^n - 1$ với mỗi $n \ge 0$.
:::

::: proof
Trước hết, $2T_{n-1} + 1$ bước là đủ. Chuyển $n - 1$ đĩa phía trên sang cọc thứ ba trong $T_{n-1}$ bước; chiếc đĩa lớn nhất nằm yên và không cản bước nào, vì mọi đĩa đều có thể đặt lên nó. Rồi chuyển chiếc đĩa lớn nhất, và sau đó chuyển $n - 1$ đĩa lên trên nó trong $T_{n-1}$ bước.

Tiếp theo, ít bước hơn thì không đủ. Chiếc đĩa lớn nhất phải di chuyển ít nhất một lần. Khi nó di chuyển lần đầu, nó rời khỏi cọc của mình để lại cọc trống và đi tới một cọc trống, nên $n - 1$ đĩa kia đều nằm trên cọc thứ ba. Để đưa chúng tới đó cần ít nhất $T_{n-1}$ bước. Khi chiếc đĩa lớn nhất di chuyển lần cuối, nó đi tới cọc cuối cùng của nó, và sau đó $n - 1$ đĩa phải được chuyển lên trên nó từ một cọc khác, việc này cần thêm ít nhất $T_{n-1}$ bước. Vậy mỗi lời giải có ít nhất $T_{n-1} + 1 + T_{n-1}$ bước.

Công thức suy ra bằng quy nạp: $T_0 = 2^0 - 1$, và nếu $T_{n-1} = 2^{n-1} - 1$ thì $T_n = 2(2^{n-1} - 1) + 1 = 2^n - 1$.
:::

::: lean prop:hanoi-moves
:::

Vậy 64 đĩa cần $2^{64} - 1 \approx 1.8 \cdot 10^{19}$ bước. Với mỗi giây một bước, việc đó mất hơn $5 \cdot 10^{11}$ năm. Chứng minh cũng cho thuật toán mà @fig:rec-hanoi làm theo: một hàm chuyển $n$ đĩa gọi chính nó hai lần cho $n - 1$ đĩa.

## Đường thẳng trong mặt phẳng

Vẽ $n$ đường thẳng trong mặt phẳng. Chúng cắt mặt phẳng thành bao nhiêu miền? Câu trả lời phụ thuộc vào các đường thẳng. Ta nói các đường thẳng ở vị trí tổng quát khi không có hai đường nào song song và không có ba đường nào đi qua cùng một điểm. Gọi $L_n$ là số miền với $n$ đường thẳng ở vị trí tổng quát. Khi không có đường thẳng nào thì có một miền, nên $L_0 = 1$. @fig:rec-lines vẽ bốn trường hợp đầu tiên.

::: figure fig:rec-lines {fig=d1-lines-regions width=0.9}
Một, hai, ba và bốn đường thẳng ở vị trí tổng quát cắt mặt phẳng thành 2, 4, 7 và 11 miền. Mỗi khung chứa mọi giao điểm, nên mỗi miền của mặt phẳng đều có phần nằm trong khung.
:::

::: proposition prop:lines-regions (Đường thẳng trong mặt phẳng) {lean="none: thư viện này chỉ có dãy số cho bởi hệ thức truy hồi, chưa có các miền của mặt phẳng"}
Với mỗi $n \ge 1$, $L_n = L_{n-1} + n$. Vậy $L_n = 1 + \frac{n(n+1)}{2}$ với mỗi $n \ge 0$.
:::

::: proof
Lấy $n$ đường thẳng ở vị trí tổng quát, và bỏ đi đường cuối cùng. $n - 1$ đường còn lại ở vị trí tổng quát và tạo ra $L_{n-1}$ miền. Bây giờ vẽ lại đường cuối cùng. Nó cắt mỗi đường còn lại tại một điểm, và $n - 1$ điểm này phân biệt, vì không có ba đường nào đi qua cùng một điểm. Các điểm đó cắt đường cuối cùng thành $n$ mảnh: hai nửa đường thẳng và $n - 2$ đoạn thẳng. Mỗi mảnh chạy qua một miền của $n - 1$ đường thẳng và cắt miền đó làm hai. Vậy đường cuối cùng thêm đúng $n$ miền. Công thức suy ra bằng quy nạp, vì $1 + \frac{(n-1)n}{2} + n = 1 + \frac{n(n+1)}{2}$.
:::

Số đếm không phụ thuộc vào cách chọn các đường thẳng, miễn là chúng ở vị trí tổng quát. Hai đường song song, hoặc ba đường đi qua cùng một điểm, cho ít miền hơn (@chk:rec-first-examples).

## Thỏ

Ở F1 Chương 7, ta đã gặp đàn thỏ của Leonardo xứ Pisa. Một cặp thỏ mới sinh được thả vào một cánh đồng ở tháng 1. Một cặp sinh sản từ tháng thứ hai của nó trở đi: một cặp có mặt trên cánh đồng ở tháng $m$ sinh một cặp mới ở tháng $m + 2$ và ở mỗi tháng sau đó. Không con thỏ nào chết. @fig:rec-rabbits theo dõi các cặp thỏ.

::: figure fig:rec-rabbits {fig=d1-fibonacci-rabbits width=0.85}
Các cặp thỏ từ tháng 1 đến tháng 6. Các chấm rỗng là các cặp non, và các chấm đặc là các cặp đủ tuổi sinh sản. Một đường màu xám nối một cặp với chính nó một tháng sau. Một đường màu nhấn nối một cặp chấm đặc với cặp mới mà nó sinh ra ở tháng tiếp theo.
:::

Gọi $R_n$ là số cặp thỏ ở tháng $n$. Các cặp của tháng $n$ là các cặp của tháng $n - 1$ và các cặp mới sinh. Một cặp sinh sản ở tháng $n$ khi và chỉ khi nó đã có mặt trên cánh đồng ở tháng $n - 2$. Vậy với $n \ge 3$,
$$ R_n = R_{n-1} + R_{n-2} , \qquad R_1 = R_2 = 1 , $$
và $R_n = F_n$ theo định nghĩa của các số Fibonacci (@def:fibonacci). Ở tháng 12 có $F_{12} = 144$ cặp. Đàn thỏ này không phải là mô hình tốt cho một cánh đồng thật, nhưng cùng hệ thức truy hồi đó xuất hiện trong nhiều phép đếm.

## Lát bằng ô vuông và quân domino

Một dải $1 \times n$ ô cần được phủ bằng các ô vuông, mỗi ô vuông lấp một ô, và các quân domino, mỗi quân lấp hai ô kề nhau. Gọi $t_n$ là số cách lát. Một cách lát dải cũng chính là một cách viết $n$ thành tổng có thứ tự của các số 1 và 2: đọc kích thước các mảnh từ trái sang phải. Vậy $t_3 = 3$, từ $1 + 1 + 1$, $1 + 2$ và $2 + 1$.

::: proposition prop:rec-square-domino (Các cách lát một dải)
Với mỗi $n \ge 0$, dải $1 \times n$ ô có $t_n = F_{n+1}$ cách lát bằng ô vuông và quân domino.
:::

::: proof
Dải rỗng có một cách lát, không có mảnh nào, nên $t_0 = 1 = F_1$, và $t_1 = 1 = F_2$. Cho $n \ge 2$. Các cách lát dải chia thành hai lớp theo mảnh đầu tiên. Nếu mảnh đó là một ô vuông, phần còn lại là một cách lát dải $n - 1$ ô, và mỗi cách lát như vậy xuất hiện một lần. Nếu mảnh đó là một quân domino, phần còn lại là một cách lát $n - 2$ ô. Theo [[sum-rule|quy tắc cộng]], $t_n = t_{n-1} + t_{n-2}$. Các dãy $(t_n)$ và $(F_{n+1})$ tuân theo cùng một quy tắc và bằng nhau khi $n = 0$ và $n = 1$, nên chúng bằng nhau với mọi $n$ theo quy nạp mạnh.
:::

::: lean prop:rec-square-domino
:::

Chứng minh này có khuôn mẫu của cả mục. Ta chia các đối tượng cỡ $n$ theo mảnh đầu tiên của chúng, hoặc theo chiếc đĩa lớn nhất hay đường thẳng cuối cùng, và phần còn lại là một đối tượng cỡ nhỏ hơn. @fig:rec-dominoes vẽ một bài toán khác có cùng các số đếm. @exr:rec-domino-strip yêu cầu chứng minh điều đó, và @exr:rec-no-adjacent-ones cho một bài toán thứ ba.

::: figure fig:rec-dominoes {fig=d1-domino-tilings width=0.85}
Mọi cách lát một dải $2 \times n$ ô bằng quân domino, với $n = 1, 2, 3, 4$. Có 1, 2, 3 và 5 cách như vậy. Các quân domino dựng đứng được tô đậm hơn. Mỗi cách lát bắt đầu bằng một quân domino dựng đứng hoặc bằng hai quân domino nằm ngang chồng lên nhau.
:::

::: check chk:rec-first-examples
1. Lời giải của @prop:hanoi-moves cần bao nhiêu bước cho 10 đĩa?
2. 3 đường thẳng cắt mặt phẳng thành bao nhiêu miền khi hai trong số chúng song song? Và khi cả ba đi qua cùng một điểm?
3. Liệt kê 5 cách lát một dải $1 \times 4$ ô dưới dạng tổng của các số 1 và 2.
:::
