---
title: Hệ phương trình tuyến tính
source: content/A1-linear-algebra/02-systems/index.md
source_hash: "b18dbff6"
translator: agent
reviewed_by: ""
---

Khoảng hai nghìn năm trước, một cuốn sách bài toán của Trung Quốc, *Nine Chapters on the Mathematical Art*, đặt ra câu hỏi sau. Ba bó lúa loại tốt, hai bó loại vừa và một bó loại kém cho 39 đấu thóc. Hai bó tốt, ba bó vừa và một bó kém cho 34 đấu. Một bó tốt, hai bó vừa và ba bó kém cho 26 đấu. Mỗi bó của từng loại cho bao nhiêu thóc? Sách giải bài này bằng các que tính trên một bàn tính, theo một phương pháp mà ta vẫn dùng và vẫn dạy đến ngày nay [@hart2011, Chapter 1]. Viết bằng ký hiệu của chúng ta, câu hỏi là một hệ ba phương trình ba ẩn:

$$ \begin{aligned} 3x + 2y + z &= 39 \\ 2x + 3y + z &= 34 \\ x + 2y + 3z &= 26 \end{aligned} $$

Đoán mò không đi được xa ở đây, vì đáp số không phải là số tự nhiên. Chương này đưa ra phương pháp giải, và phương pháp ấy chạy giống hệt nhau cho ba phương trình hay ba nghìn phương trình. Chương cũng đưa ra hai hình ảnh cho thấy phương pháp tìm được gì. @fig:systems-opening vẽ cả hai hình ảnh cho một hệ mà ta dùng suốt chương. Bên trái, mỗi phương trình là một mặt phẳng trong không gian, và nghiệm là điểm duy nhất nằm trên cả ba mặt phẳng. Bên phải, các cột của hệ là những mũi tên, và nghiệm cho biết cần cộng bao nhiêu lần mỗi mũi tên để đến được vế phải.

::: figure fig:systems-opening {fig=a1-systems-opening width=1.0}
Hai hình ảnh của hệ $x + y + z = 6$, $2x + y - z = 1$, $x - y + 2z = 5$. (a) Mỗi phương trình là một mặt phẳng; ba mặt phẳng gặp nhau tại một điểm duy nhất $(1, 2, 3)$, và mỗi cặp mặt phẳng cắt nhau theo một đường thẳng màu xám đi qua điểm đó. (b) Chính ba số $1, 2, 3$ là hệ số của các cột: $\mathbf{a}_1 + 2\mathbf{a}_2 + 3\mathbf{a}_3$ dừng tại vế phải $\mathbf{b}$.
:::

Phương pháp đó là phép khử. Bạn sẽ dùng nó trong mọi chương tiếp theo: để xét xem các vectơ có độc lập hay không, để tìm ma trận nghịch đảo, để tìm vectơ riêng, để khớp một đường thẳng với dữ liệu. Vì vậy ta đi chậm, chứng minh rằng nó đúng, và đếm xem nó tốn bao nhiêu phép tính.

## Mục tiêu

Học xong chương này, bạn có thể:

- vẽ một hệ nhỏ theo hai cách: như các đường thẳng hay mặt phẳng gặp nhau, và như một tổ hợp các cột đi đến vế phải;
- giải một hệ bằng phép khử và thế ngược, và đưa một ma trận bất kỳ về dạng bậc thang rút gọn của nó, bằng tay và bằng các chương trình Go;
- dựa vào dạng bậc thang rút gọn để biết một hệ vô nghiệm, có đúng một nghiệm hay có vô số nghiệm, và viết mọi nghiệm dưới dạng một nghiệm riêng cộng với các nghiệm của hệ thuần nhất;
- chứng minh rằng các phép biến đổi hàng không làm thay đổi tập nghiệm, và dạng bậc thang rút gọn của một ma trận là duy nhất;
- lập hệ phương trình cho dòng điện trong một mạch điện, cho lưu lượng trong một mạng đường phố và cho các nguyên tử của một phản ứng hóa học;
- đếm số phép tính của phép khử, và giải thích vì sao máy tính phải chọn phần tử trụ và vì sao nó mất chữ số.

## Kiến thức cần có

<!-- mhb:allow C006 S11 is a prerequisite of S24 through S12 to S23, which are not written yet -->
Bạn cần [[vector>|vectơ]], [[linear-combination>|tổ hợp tuyến tính]], [[line>|đường thẳng]] và [[plane>|mặt phẳng]] của Chương 1, cùng với [[linear-equation|phương trình tuyến tính]] và [[solution-set|tập nghiệm]] của đại số phổ thông (S11). @sec:networks dùng định luật Ohm cho một điện trở; mục đó nhắc lại định luật này.
