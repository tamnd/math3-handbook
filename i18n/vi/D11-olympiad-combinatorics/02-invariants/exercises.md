---
title: "Bài tập"
source: content/D11-olympiad-combinatorics/02-invariants/exercises.md
source_hash: "53cd9328"
translator: agent
reviewed_by: ""
---

::: exercise exr:ivt-board-thirty {level=1}
Các số $1, 2, \dots, 30$ nằm trên một tấm bảng. Một nước đi xóa hai số $a$ và $b$ và viết $\lvert a - b \rvert$. Chứng minh rằng số cuối cùng là số lẻ.
:::

::: exercise exr:ivt-cups {level=1}
Bảy chiếc cốc úp ngược. Chứng minh rằng nếu một nước đi lật đúng bốn cốc, các cốc không bao giờ có thể cùng đứng ngửa. Sau đó tìm ba nước đi làm cả bảy cốc đứng ngửa khi một nước đi lật đúng năm cốc.
:::

::: exercise exr:ivt-inversions-count {level=1}
Đếm số nghịch thế của $5\,1\,4\,2\,3$ và của $2\,3\,4\,5\,1$. Mỗi hoán vị đó là chẵn hay lẻ?
:::

::: exercise exr:ivt-sum-board {level=1}
Các số $1, 2, \dots, 20$ nằm trên một tấm bảng. Một nước đi xóa hai số $a$ và $b$ và viết $a + b - 1$. Tìm một đại lượng không thay đổi, và dùng nó để tìm số cuối cùng.
:::

::: exercise exr:ivt-difference-final {level=2}
Trên bảng $1, 2, \dots, 10$ với các nước đi $a, b \mapsto \lvert a - b \rvert$ của Mục 1, chứng minh rằng số cuối cùng có thể là mỗi số trong $1, 3, 5, 7, 9$, và không là số nào khác.
:::

::: exercise exr:ivt-chameleons {level=2}
Một hòn đảo có 14 con tắc kè hoa màu xám, 15 con màu nâu và 17 con màu đỏ thẫm, với quy tắc của Mục 3. Chứng minh rằng tất cả chúng có thể trở thành màu nâu, và đưa ra các cuộc gặp.
:::

::: exercise exr:ivt-product-board {level=2}
Các số $1, 2, \dots, n$ nằm trên một tấm bảng, và một nước đi xóa $a$ và $b$ và viết $a + b + ab$. Tìm số cuối cùng.
:::

::: exercise exr:ivt-harmonic {level=2}
Các số $1, 2, 3, 4, 5, 6$ nằm trên một tấm bảng, và một nước đi xóa $a$ và $b$ và viết $\frac{ab}{a + b}$. Tìm số cuối cùng.
:::

::: exercise exr:ivt-cycle-parity {level=2}
Một hoán vị $p$ của $n$ phần tử có $c$ chu trình, kể cả các điểm bất động. Chứng minh rằng $\operatorname{inv}(p) \equiv n - c \pmod 2$. Dùng điều đó để chứng minh rằng một chu trình có độ dài chẵn là một hoán vị lẻ.
:::

::: exercise exr:ivt-shifted-fifteen {level=2}
Một trò chơi mười lăm ô có chỗ trống ở góc trên bên trái và sau đó là các quân $1, 2, \dots, 15$ theo thứ tự, theo từng hàng. Nó có thể giải được không?
:::

::: exercise exr:ivt-knights {level=2}
Một câu đố cũ đặt hai con mã trắng ở hai góc trên của một bàn ba nhân ba và hai con mã đen ở hai góc dưới. Một nước đi di chuyển một con mã như trong cờ vua tới một ô trống. Chứng minh rằng các con mã không bao giờ có thể đứng sao cho hai con mã trắng ở hai góc đối diện và hai con mã đen ở hai góc còn lại. (Vẽ đồ thị các nước đi của con mã trên tám ô khác ô trung tâm.)
:::

::: exercise exr:ivt-bfs-code {level=2 compute=true}
Sửa chương trình của Mục 6 cho một bàn hai nhân ba với các quân từ 1 tới 5, được giải xong khi là $1\,2\,3$ trên $4\,5$ và chỗ trống. Có bao nhiêu vị trí có thể đạt tới vị trí đã giải xong? Vị trí xa nhất cần bao nhiêu nước đi, và đó là những vị trí nào? Kiểm tra rằng phép thử chẵn lẻ của @thm:ivt-fifteen, được sửa cho bàn này, là đầy đủ.
:::

::: exercise exr:ivt-lean {level=2 lean=true}
Trong Lean 4 với Mathlib, định nghĩa các xâu của câu đố MIU dưới dạng các danh sách trên một kiểu có ba chữ cái M, I và U, và bốn quy tắc dưới dạng một quan hệ. Chứng minh rằng số chữ cái I trong một xâu suy ra được không chia hết cho 3, và suy ra @prop:ivt-miu. Sau đó phát biểu @thm:ivt-swap-parity bằng `Equiv.Perm.sign` và `Equiv.swap`.
:::

::: exercise exr:ivt-pentagon-win {level=3}
Hoàn thành trò chơi ngũ giác của @ex:ivt-pentagon: chứng minh rằng trò chơi có thể thắng tại đỉnh $k$ với $k \equiv W \pmod 5$. (Tìm một tổ hợp các lượt chơi cộng 1 vào hai đỉnh kề với một đỉnh $v$ và $-2$ vào $v$, và một tổ hợp chuyển 5 từ một đỉnh sang đỉnh kề với nó.)
:::

::: exercise exr:ivt-miu-complete {level=3}
Chứng minh rằng trong câu đố MIU, mọi xâu $\mathrm{M}\mathrm{I}^k$ với $3 \nmid k$ đều có thể suy ra được, trong đó $\mathrm{I}^k$ là xâu gồm $k$ chữ cái I.
:::

::: exercise exr:ivt-lamps-circle {level=3}
Bây giờ $n \ge 4$ ngọn đèn đứng thành một vòng tròn, tất cả đều tắt, và một nước đi bật hoặc tắt ba ngọn đèn kề nhau. Chứng minh rằng mọi trạng thái đều có thể đạt tới nếu $3 \nmid n$, và đúng $2^{n-2}$ trạng thái có thể đạt tới nếu $3 \mid n$.
:::

::: exercise exr:ivt-chameleon-rule {level=3}
Một hòn đảo có $g$ con tắc kè hoa màu xám, $b$ con màu nâu và $c$ con màu đỏ thẫm, với quy tắc của Mục 3. Chứng minh rằng tất cả chúng có thể trở thành màu đỏ thẫm khi và chỉ khi $g \equiv b \pmod 3$, với một ngoại lệ: mọi con tắc kè hoa đều màu xám, hoặc mọi con đều màu nâu, và số lượng của chúng là một bội của 3.
:::

::: exercise exr:ivt-fifteen-solvable {level=4 source=johnson1879}
Chứng minh rằng mọi vị trí của trò chơi mười lăm ô với $\operatorname{inv} + d$ chẵn đều có thể giải được.
:::

## Cùng trao đổi

- Một bất biến chứng minh rằng một điều gì đó không thể xảy ra, và một cách xây dựng chứng minh rằng một điều gì đó có thể xảy ra. Hãy lấy một bài toán của chương này và thảo luận với một người bạn xem nửa nào khó hơn, và vì sao.
- Mục 4 nói rằng một bất biến của một bảng số phải là đối xứng. Hãy trao đổi xem điều gì thay đổi khi các số đứng thành một hàng và một nước đi chỉ có thể kết hợp các số kề nhau.
- Hãy dạy trò chơi mười lăm ô cho một người chưa thấy chứng minh. Đưa cho họ vị trí năm 1880 trước, và để họ thử. Sau đó dẫn họ tới nghịch thế bằng hình các sợi dây của @fig:ivt-inversions.
- Một dự án nhỏ: viết một chương trình tìm đồ thị trạng thái của hàng đèn với $n$ từ 3 tới 12 và đếm các thành phần của nó. So sánh số đếm với bốn giá trị của bất biến của @prop:ivt-lamps.
