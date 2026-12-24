---
title: "Cách tô màu cho các nước đi"
source: content/D11-olympiad-combinatorics/08-colouring-tiling/05-tile-moves.md
source_hash: "c47ec93f"
translator: agent
reviewed_by: ""
---

Một cách tô màu cũng theo dõi được một quân cờ di chuyển. Nếu mỗi nước đi thay đổi các màu theo một cách đã biết, các màu cho một bất biến của quá trình, theo nghĩa của Chương 2. Mục này dùng các cách tô màu cho một trò chơi một người và cho quân mã.

## Trò chơi một người của IMO 1993

Bài 3 của kỳ thi Olympic Toán học Quốc tế lần thứ 34, tổ chức tại Istanbul năm 1993, là một trò chơi trên một bàn cờ vô hạn [@imo1993]. Lúc đầu, $n^2$ quân cờ lấp đầy một khối $n \times n$ ô, mỗi ô một quân. Một nước đi là một bước nhảy: một quân nhảy theo hàng hoặc cột qua một quân bên cạnh, vào ô trống ngay phía sau. Quân bị nhảy qua bị loại khỏi bàn. Với những $n$ nào thì trò chơi có thể kết thúc với một quân trên bàn?

::: proposition prop:tile-solitaire (IMO 1993, Bài 3)
Trò chơi có thể kết thúc với một quân khi và chỉ khi $n$ không chia hết cho 3.
:::

Chứng minh có hai phần: một cách tô màu cho thấy trường hợp $n$ chia hết cho 3 thất bại, và một phép xây dựng cho thấy các giá trị $n$ còn lại đều được.

::: proof
Tô ô $(x, y)$ bằng $(x + y) \bmod 3$, như ở bên trái của @fig:tile-solitaire. Gọi $a_0$, $a_1$ và $a_2$ là số quân trên các ô màu 0, 1 và 2. Một bước nhảy dùng ba ô liên tiếp của một hàng hoặc một cột. Các tổng $x + y$ của ba ô này là ba số nguyên liên tiếp, nên ba ô có ba màu khác nhau. Bước nhảy lấy các quân khỏi hai ô và đặt một quân lên ô thứ ba. Vậy hai trong các số $a_0, a_1, a_2$ giảm 1 và một số tăng 1. Mỗi số trong ba số đổi tính chẵn lẻ, nên tính chẵn lẻ của $a_0 - a_1$ và $a_1 - a_2$ không đổi.

Cho $n = 3m$. Mỗi hàng của khối có $n$ ô liên tiếp, và chứa $m$ ô mỗi màu. Vậy lúc đầu $a_0 = a_1 = a_2 = 3m^2$, và $a_0 - a_1$ và $a_1 - a_2$ chẵn. Khi còn một quân, các số là 1, 0 và 0 theo một thứ tự nào đó, và ít nhất một trong hai hiệu là lẻ. Vậy không có dãy bước nhảy nào dẫn từ lúc đầu đến một quân.

Bây giờ giả sử $n$ không chia hết cho 3. Phép xây dựng dùng một nước gồm ba bước nhảy, vẽ ở bên phải của @fig:tile-solitaire. Giả sử ba quân đứng trên một cột, tại $(x, y)$, $(x, y - 1)$ và $(x, y - 2)$, một quân thứ tư đứng tại $(x - 1, y)$, và ô $(x + 1, y)$ trống. Quân tại $(x - 1, y)$ nhảy đến $(x + 1, y)$. Quân tại $(x, y - 2)$ nhảy đến $(x, y)$. Quân tại $(x + 1, y)$ nhảy trở lại $(x - 1, y)$. Ba quân của cột đã bị loại, quân thứ tư trở lại chỗ cũ, và không ô nào khác thay đổi. Cùng nước đó dùng được sau mọi phép xoay hoặc phép đối xứng của bàn cờ.

Giả sử khối có các cột từ 0 đến $w - 1$ và các hàng từ 0 đến $h - 1$, với $w \ge 2$ và $h \ge 4$, và đặt $t = h - 1$ là hàng trên cùng. Ta dọn sạch ba hàng trên cùng. Lần lượt với $x = w - 1, w - 2, \dots, 2$, nước ở trên loại các quân của cột $x$ trên các hàng $t$, $t - 1$, $t - 2$, với quân thứ tư tại $(x - 1, t)$. Ô $(x + 1, t)$ trống, vì cột của nó đã được dọn hoặc nằm ngoài khối. Còn lại sáu quân trên ba hàng trên cùng, ở các cột 0 và 1. Quân tại $(0, t - 3)$ loại chúng bằng sáu bước nhảy: $(0, t)$ đến $(2, t)$, $(0, t - 1)$ đến $(2, t - 1)$, $(0, t - 3)$ đến $(0, t - 1)$, $(2, t)$ đến $(2, t - 2)$, $(2, t - 2)$ đến $(0, t - 2)$, và $(0, t - 1)$ đến $(0, t - 3)$. Các bước này kết thúc với quân trở lại $(0, t - 3)$ và khối bị cắt còn $h - 3$ hàng.

Bắt đầu với $n \ge 5$. Dọn sạch ba hàng trên cùng của khối $n \times n$, với $w = n$ và $h = n$. Rồi lấy đối xứng hình qua một đường chéo và dọn sạch ba cột bên phải theo cùng cách, với $n$ cột làm chiều cao và $n - 3 \ge 2$ hàng làm chiều rộng. Còn lại một khối $(n - 3) \times (n - 3)$. Lặp lại cho đến khi cạnh bằng 1, 2 hoặc 4; vì 3 không chia hết $n$, cạnh không bao giờ bằng 3. Với cạnh 1, trò chơi đã kết thúc. Với cạnh 2, khối gồm các ô $(0, 0)$, $(1, 0)$, $(0, 1)$, $(1, 1)$, các bước nhảy $(0, 0)$ đến $(2, 0)$, $(0, 1)$ đến $(2, 1)$ và $(2, 1)$ đến $(2, -1)$ để lại một quân. Với cạnh 4, khối gồm các ô $(x, y)$ với $0 \le x, y \le 3$, mười lăm bước nhảy trong bảng dưới đây để lại một quân tại $(3, 3)$.
:::

Một phép tìm kiếm bằng máy tính đã tìm ra mười lăm bước nhảy này cho khối cạnh 4. Mỗi mục cho ô nơi quân nhảy xuất phát và ô nơi nó đáp xuống, và các bước nhảy đi theo các hàng của bảng.

| Bước nhảy | Thứ 1 | Thứ 2 | Thứ 3 | Thứ 4 | Thứ 5 |
| --- | --- | --- | --- | --- | --- |
| 1 đến 5 | $(0, 1) \to (0, -1)$ | $(0, 2) \to (0, 4)$ | $(1, 1) \to (1, -1)$ | $(0, -1) \to (2, -1)$ | $(1, 2) \to (1, 4)$ |
| 6 đến 10 | $(0, 4) \to (2, 4)$ | $(2, 0) \to (4, 0)$ | $(3, 2) \to (3, 0)$ | $(3, 3) \to (1, 3)$ | $(2, 1) \to (2, 3)$ |
| 11 đến 15 | $(2, 4) \to (2, 2)$ | $(4, 0) \to (2, 0)$ | $(2, -1) \to (2, 1)$ | $(2, 1) \to (2, 3)$ | $(1, 3) \to (3, 3)$ |

::: figure fig:tile-solitaire {fig=d11-tile-solitaire}
Trò chơi một người của IMO 1993. Trái: khối $6 \times 6$ với màu $(x + y) \bmod 3$ của mỗi ô, 12 ô mỗi màu. Một bước nhảy sang phải để lại 11, 11 và 13 quân trên các màu 0, 1 và 2, và cả ba tính chẵn lẻ đều đổi. Phải: ba bước nhảy loại ba quân của một cột nhờ một quân thứ tư, quân này kết thúc tại nơi nó bắt đầu.
:::

Chương trình vẽ @fig:tile-solitaire thực hiện toàn bộ phép xây dựng với mỗi $n \le 20$ không chia hết cho 3, kiểm tra rằng mọi bước nhảy đều hợp lệ, và kiểm tra rằng còn lại một quân. Phần tô màu của chứng minh là lập luận chẵn lẻ quen thuộc của Chương 2, với ba màu thay vì hai. Phép xây dựng là phần lớn hơn của công việc, như thường lệ: bất biến cho biết những $n$ nào không thể được, và chỉ một phép xây dựng mới cho thấy các giá trị còn lại thì được.

## Quân mã trên bảng bốn hàng

Quân mã đi hai ô theo một hướng và một ô theo hướng kia. Một hành trình khép kín của quân mã trên một bảng thăm mọi ô một lần bằng các nước đi của quân mã và trở về điểm xuất phát bằng một nước nữa. Trên cách tô màu bàn cờ vua, một nước đi của quân mã thay đổi $x + y$ đi 1 hoặc 3, nên nó luôn đổi màu. Vì thế một cách tô màu cho một điều kiện. Chứng minh tiếp theo dùng hai cách tô màu cùng lúc.

::: proposition prop:tile-knight (Không có hành trình khép kín trên bốn hàng)
Không có $n \ge 1$ nào để bảng $4 \times n$ có một hành trình khép kín của quân mã.
:::

::: proof
Giả sử có một hành trình khép kín. Gọi các ô của hàng 0 và hàng 3 là các ô ngoài và các ô của hàng 1 và hàng 2 là các ô trong, như ở bên phải của @fig:tile-knight. Quân mã trên một hàng ngoài đi 1 hoặc 2 hàng, nên nó đáp xuống một hàng trong. Do đó trong hành trình, mỗi ô ngoài được theo sau bởi một ô trong. Hành trình thăm $2n$ ô ngoài và $2n$ ô trong. Mỗi ô trong $2n$ ô ngoài được theo sau bởi một ô trong, và các ô ngoài khác nhau được theo sau bởi các ô khác nhau, nên các ô theo sau là toàn bộ $2n$ ô trong. Vậy không ô trong nào được theo sau bởi một ô trong khác, và trong hành trình khép kín các ô ngoài và ô trong xen kẽ nhau.

Các màu bàn cờ vua cũng xen kẽ dọc theo hành trình. Vậy, dọc theo hành trình, các ô ngoài chính là các ô của một màu. Nhưng hàng 0 chứa các ô của cả hai màu khi $n \ge 2$, và với $n = 1$ thì không có nước đi nào của quân mã. Mâu thuẫn này chứng minh mệnh đề.
:::

::: figure fig:tile-knight {fig=d11-tile-knight}
Hai cách tô màu của bảng $4 \times 6$. Trái: cách tô màu bàn cờ vua; sáu nước đi của quân mã từ $(2, 1)$ đều đổi màu. Phải: các hàng ngoài 0 và 3 được tô đậm; ba nước đi của quân mã từ $(1, 0)$ đều kết thúc ở một hàng trong.
:::

Không cách tô màu nào chứng minh được mệnh đề nếu thiếu cách kia: cách tô màu bàn cờ vua cho phép một hành trình với $2n$ ô mỗi màu, và các hàng ngoài có đúng một nửa số ô. Mâu thuẫn đến từ việc so sánh hai cách. Cùng ý tưởng dùng hai cách tô màu đã xuất hiện trong @ex:tile-monomino.

::: check chk:tile-moves
1. Trong khối $4 \times 4$ của trò chơi một người, tìm $a_0$, $a_1$ và $a_2$. Chúng có ngăn được việc còn một quân ở cuối không?
2. Thực hiện các bước nhảy cho khối cạnh 2, và vẽ bàn cờ sau mỗi bước nhảy.
3. Vì sao chứng minh của @prop:tile-knight thất bại với một bảng năm hàng, với hàng 0 và hàng 4 là các hàng ngoài?
:::
