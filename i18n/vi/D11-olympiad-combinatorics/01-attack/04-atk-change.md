---
title: "Thay đổi bài toán"
source: content/D11-olympiad-combinatorics/01-attack/04-atk-change.md
source_hash: "cf47b5a3"
translator: agent
reviewed_by: ""
---

Nếu một bài toán không chịu khuất phục, hãy thay đổi nó. Giải nó từ cuối thay vì từ đầu. Đếm cái bạn không muốn thay vì cái bạn muốn. Nói nó bằng một ngôn ngữ khác, nơi một sự kiện đã biết áp dụng được. Thêm một điều kiện để có một trường hợp riêng, hay bỏ một điều kiện để xem nó làm gì. Bài toán đã thay đổi không phải là bài toán gốc, nhưng lời giải của nó thường đi được phần lớn chặng đường tới lời giải của bài toán gốc. Mục này cho thấy bốn cách thay đổi như vậy.

## Làm ngược

::: example ex:atk-bachet (Trò chơi tới 100)
Hai người chơi bắt đầu từ tổng 0 và lần lượt đi. Mỗi lượt cộng một số tự nhiên từ 1 tới 10 vào tổng. Người chơi đưa tổng tới đúng 100 thắng. Người chơi nào có thể chắc chắn thắng, và bằng cách nào?
:::

Một dạng của trò chơi này xuất hiện trong một cuốn sách tiếng Pháp về các câu đố số của C.-G. Bachet, in năm 1612 [@bachet1612]. Chơi nó theo chiều xuôi thì rối: từ 0 có mười nước đi, từ mỗi nước đó lại có mười nước nữa, và cây có nhiều nhánh hơn mức bất kỳ ai có thể kiểm tra. Vậy hãy bắt đầu từ cuối.

- Nếu bạn nói 100, bạn thắng. Vậy bạn muốn nói 100.
- Bạn có thể nói 100 nếu đối thủ để lại một tổng từ 90 tới 99. Đối thủ buộc phải để lại một tổng như vậy nếu bạn nói 89: từ 89, mọi nước đi đều cho một tổng từ 90 tới 99. Vậy bạn muốn nói 89.
- Theo cùng lập luận đó, từ 78 mọi nước đi dẫn tới một tổng từ 79 tới 88, và từ đó bạn có thể nói 89. Vậy bạn muốn nói 78.

Lùi lại 11 mỗi lần, các tổng cần nói là $100, 89, 78, 67, 56, 45, 34, 23, 12, 1$: các số có số dư 1 khi chia cho 11. @fig:atk-backwards đánh dấu chúng.

::: figure fig:atk-backwards {fig=d11-atk-backwards}
Các tổng cần nói trong trò chơi tới 100, tìm được bằng cách làm ngược từ 100. Mỗi tổng lớn hơn tổng trước 11. Dù đối thủ cộng bao nhiêu, từ 1 tới 10, người chơi có thể cộng phần còn lại cho đủ 11 và nói tổng được đánh dấu tiếp theo.
:::

Vậy người đi trước thắng: nói 1, và sau mỗi nước đi của đối thủ, người cộng một số $a$ nào đó từ 1 tới 10, hãy cộng $11 - a$, cũng là một số từ 1 tới 10. Khi đó tổng đi qua $1, 12, 23, \dots, 89$ và đạt 100 vào lượt của người đi trước. Đối thủ không bao giờ có thể nói một tổng được đánh dấu, vì các tổng được đánh dấu cách nhau 11 và một nước đi cộng nhiều nhất 10.

Phương pháp làm ngược tìm ra chiến lược; chứng minh sau đó chạy theo chiều xuôi, như trong đoạn cuối. Chương 12 biến điều này thành một lý thuyết trò chơi, với các trạng thái trong đó người đến lượt đi thắng hay thua.

Làm ngược không chỉ dành cho trò chơi: Mục 1 đã tìm ra cặp $8$ và $0$ bằng cách nhìn vào cuối danh sách các câu trả lời. Khi phần đầu của một quá trình có nhiều lựa chọn và phần cuối có ít, hãy bắt đầu từ cuối.

## Đếm phần bù

::: example ex:atk-strings (Các xâu có hai số 1 liền nhau)
Có bao nhiêu xâu gồm $n$ chữ số, mỗi chữ số là 0 hoặc 1, chứa hai số 1 nằm cạnh nhau ở đâu đó?
:::

Một xâu có thể chứa khối 11 một lần, hai lần, chồng lên nhau như trong 111, và theo nhiều cách khác. Để đếm trực tiếp các xâu này, ta sẽ phải phân loại chúng theo vị trí đầu tiên của một khối 11, và phép đếm trở nên rối. Các xâu không có khối này đơn giản hơn, và [[complement|phần bù]] của cái ta muốn chính là các xâu này. Có tất cả $2^n$ xâu, nên đáp số là $2^n - a_n$, trong đó $a_n$ là số xâu độ dài $n$ không có hai số 1 nào nằm cạnh nhau.

Để đếm $a_n$, hãy nhìn vào chữ số cuối cùng. Một xâu tốt độ dài $n \ge 3$ kết thúc bằng 0 hoặc bằng 01. Nếu nó kết thúc bằng 0, bỏ số 0 đi cho một xâu tốt bất kỳ độ dài $n - 1$. Nếu nó kết thúc bằng 01, bỏ 01 đi cho một xâu tốt bất kỳ độ dài $n - 2$. Vậy
$$ a_n = a_{n-1} + a_{n-2} , \qquad a_1 = 2 , \quad a_2 = 3 , $$
vì 0 và 1 là tốt, và 00, 01 và 10 là tốt. Đây là các [[fibonacci-number|số Fibonacci]], dịch đi: $a_n = F_{n+2}$, với $F_1 = F_2 = 1$. Đáp số của câu hỏi là $2^n - F_{n+2}$. Với $n = 10$, nó là $1024 - 144 = 880$.

Phần bù giúp ích khi các đối tượng xấu có một mô tả đơn giản, như khi “ít nhất một” chuyển thành “không có”.

## Chuyển đổi bài toán

::: proposition prop:atk-consecutive-product (Tích các số nguyên liên tiếp)
Tích của $k$ số nguyên liên tiếp chia hết cho $k!$.
:::

Như một mệnh đề về tính chia hết, điều này đòi ta đếm các thừa số 2, 3, 5, ... trong một tích và trong $k!$, rồi so sánh các số đếm. Việc đó làm được, nhưng tốn công. Hãy chuyển nó thành một phép đếm, và nó trở thành một sự kiện đã biết.

::: proof
Cho các số nguyên là $m + 1, m + 2, \dots, m + k$. Nếu một trong số chúng bằng 0, tích bằng 0, chia hết cho $k!$. Nếu tất cả đều dương, thì $m \ge 0$ và
$$ (m + 1)(m + 2) \cdots (m + k) = k! \cdot \frac{(m + k)!}{m! \, k!} = k! \binom{m + k}{k} . $$
[[binomial-coefficient|Hệ số nhị thức]] $\binom{m+k}{k}$ đếm các tập con cỡ $k$ của một tập có $m + k$ phần tử, nên nó là một số nguyên, và tích chia hết cho $k!$. Nếu mọi số nguyên đều âm, tích bằng $(-1)^k$ nhân với tích các giá trị tuyệt đối của chúng, là $k$ số nguyên dương liên tiếp.
:::

::: lean prop:atk-consecutive-product
:::

Phép chuyển đổi đã biến một câu hỏi về thừa số thành sự kiện rằng một số đếm là một số tự nhiên. Khuôn mẫu này lặp lại trong Chương 6 và 7: một số là số nguyên, hay chẵn, hay chia hết cho $p$, vì nó đếm các đối tượng đi theo nhóm 1, 2 hay $p$.

## Thêm hay bỏ một điều kiện

Hai cách thay đổi nữa đi theo hai hướng ngược nhau.

**Thêm một điều kiện.** Giải một trường hợp riêng trước: $n$ nhỏ, dữ liệu đối xứng, hay một đối tượng ở một vị trí thuận tiện. Câu đố bắt tay trước hết được giải cho một cặp được mời. Lời giải của một trường hợp riêng thường dùng được trong trường hợp tổng quát với vài thay đổi nhỏ; nếu không, nó cho thấy trường hợp tổng quát khó hơn ở đâu.

**Bỏ một điều kiện.** Bỏ đi một điều kiện và xem điều gì thay đổi. Nếu bài toán vẫn đúng, chứng minh không nên dùng điều kiện đó. Nếu nó trở thành sai, phản ví dụ cho thấy điều kiện đi vào chứng minh ở đâu. Với hình tròn, lục giác có 30 miền thay vì 31, nên chứng minh phải dùng “không có ba dây cung nào đi qua một điểm” tại các giao điểm, và Mục 5 cho thấy ở đâu.

::: example ex:atk-drop-condition (Các quả cân không phải lũy thừa của 2)
Trong bài toán cái cân, thay các quả cân $1, 2, 4$ bằng $1, 2, 3$. Quả cân 3 không nặng hơn $1 + 2$, nên @lem:atk-heaviest sai: cách đặt “1 bên trái, 2 bên trái, 3 bên phải” là hợp lệ, vì $3 \le 3$, mặc dù quả cân nặng nhất ở bên phải. Chứng minh của Mục 3 dựa vào bổ đề, nên số đếm có thể thay đổi, và nó thay đổi thật: các bài tập tìm ra 17 cách đặt, không phải 15.
:::

Chứng minh của Mục 3 đã dùng việc mỗi quả cân nặng hơn tổng của mọi quả cân nhẹ hơn, và các quả cân mới phá vỡ đúng điều đó. Bỏ một điều kiện đã cho thấy nó cần ở đâu.

::: check chk:atk-change
1. Trong trò chơi tới 100, lần này đối thủ đi trước. Bạn vẫn có thể thắng nếu đối thủ mắc lỗi. Bạn nên nhảy vào ở những tổng nào?
2. Có bao nhiêu xâu độ dài 5 gồm các số 0 và 1 chứa hai số 1 nằm cạnh nhau? Liệt kê 13 xâu không chứa.
3. Chứng minh rằng tích của 4 số nguyên liên tiếp chia hết cho 24, dùng @prop:atk-consecutive-product, và kiểm tra điều đó với $5 \cdot 6 \cdot 7 \cdot 8$.
:::
