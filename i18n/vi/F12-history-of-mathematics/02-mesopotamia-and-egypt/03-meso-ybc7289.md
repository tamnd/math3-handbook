---
title: Đường chéo của một hình vuông
source: content/F12-history-of-mathematics/02-mesopotamia-and-egypt/03-meso-ybc7289.md
source_hash: "c5af2945"
translator: agent
reviewed_by: ""
---

YBC 7289 là một tấm đất sét tròn nhỏ trong Bộ sưu tập Babylon của Yale. Nơi tìm thấy và niên đại của nó không được biết, và Fowler và Robson xếp nó vào một phần ba đầu của thiên niên kỷ thứ hai trước Công nguyên [@fowlerrobson1998, p. 366]. Nó cho thấy một hình vuông với hai đường chéo. Số 30 đứng trên một cạnh, và các số 1 24 51 10 và 42 25 35 đứng trên một đường chéo (p. 367). @fig:meso-ybc7289 cho thấy cách bố trí.

::: figure fig:meso-ybc7289 {fig=f12-meso-ybc7289 width=0.55}
YBC 7289: một hình vuông với các đường chéo, số 30 trên một cạnh, và 1 24 51 10 và 42 25 35 trên một đường chéo. Một hình vẽ sơ đồ theo Fowler và Robson 1998, không theo tỉ lệ.
:::

## Đọc các số

Tấm đất sét không cố định độ lớn của các số trên nó (@sec:meso-sexagesimal), nên một cách đọc là một lựa chọn. Đọc số thứ nhất là $1;24,51,10$. Khi đó
$$ 1;24,51,10 = 1 + \frac{24}{60} + \frac{51}{60^2} + \frac{10}{60^3} = \frac{305470}{216000} = 1.41421296\ldots, $$
trong khi $\sqrt 2 = 1.41421356\ldots$. Hiệu là $1;24,51,10 - \sqrt 2 = -6.0 \cdot 10^{-7}$. Số thứ hai là tích với cạnh: $30 \cdot 1;24,51,10 = 42;25,35$. Vậy tấm đất sét nhân cạnh 30 với một giá trị xấp xỉ của $\sqrt 2$ để có đường chéo. Nếu đọc cạnh là $0;30$, thì $0;42,25,35$ xấp xỉ $1/\sqrt 2$, và hai số trên đường chéo tạo thành một cặp nghịch đảo; Fowler và Robson tường thuật cách đọc này của Friberg (p. 368).

Giá trị này có một tên gọi trong một văn bản khác. Một danh sách hệ số, YBC 7243, cho $1;24,51,10$ là hệ số của đường chéo của một hình vuông (p. 370). Fowler và Robson đọc YBC 7289 như một bài tập ở trường: một người chép học việc lấy hệ số từ một danh sách như vậy rồi nhân (p. 366).

## Giá trị này tốt đến đâu?

Bình phương của giá trị này là $1;59,59,59,38,1,40$ (@exr:meso-square-value), nhỏ hơn 2 một chút. Trong một ghi chú, Fowler và Robson bình phương các giá trị lân cận của giá trị này. Họ kết luận rằng $1;24,51,10$ là giá trị xấp xỉ bốn vị trí tốt nhất của $\sqrt 2$ (p. 375). Họ đếm cả vị trí hàng đơn vị, nên theo cách đếm của chúng tôi, giá trị này có ba vị trí. Đây là lý do theo ngôn ngữ của chúng ta. Từ $(1;24,51,10)^2 < 2 < (1;24,51,11)^2$ ta có $1;24,51,10 < \sqrt 2 < 1;24,51,11$. Khoảng cách giữa hai đầu mút là $1/60^3 \approx 4.6 \cdot 10^{-6}$, và $\sqrt 2$ nằm trên đầu mút dưới $6.0 \cdot 10^{-7}$. Vậy đầu mút dưới là đầu mút gần hơn.

## Một cách phục dựng phương pháp

Không văn bản thời Babylon cổ nào mà chúng tôi đã mở nói giá trị này được tìm ra như thế nào. Fowler và Robson đưa ra một cách phục dựng (pp. 374-375). Bắt đầu từ $1;30$, có bình phương $2;15$ lớn quá $0;15$. Một lần hiệu chỉnh thứ nhất cho $1;25$, là giá trị mà danh sách hệ số TMS 3 cho đường chéo của một hình vuông (p. 374). Một bước thứ hai dùng số nghịch đảo của $1;25$ và cho $1;24,51,10,35,\dots$. Giá trị này lớn quá, và cắt nó sau ba vị trí thì được $1;24,51,10$ (p. 375).

Cũng những số đó xuất hiện từ phép lặp Heron (@prop:cpl-heron),
$$ x_{n+1} = \frac{1}{2}\left( x_n + \frac{2}{x_n} \right). $$ {#eq:meso-heron}
Nó thay $x_n$ bằng trung bình cộng của $x_n$ và $2/x_n$, hai số nằm ở hai phía của $\sqrt 2$.

::: example ex:meso-heron (Ba bước tiến tới đường chéo)
Bắt đầu từ $x_0 = 3/2 = 1;30$. Khi đó $2/x_0 = 4/3$, và trung bình cộng là $x_1 = 17/12 = 1;25$. Tiếp theo $2/x_1 = 24/17 = 1;24,42,21,10,35,\dots$, và trung bình cộng là $x_2 = 577/408$.

| $n$ | $x_n$ | cơ số 60 | $x_n - \sqrt 2$ |
| --- | --- | --- | --- |
| 0 | $3/2$ | $1;30$ | $8.6 \cdot 10^{-2}$ |
| 1 | $17/12$ | $1;25$ | $2.5 \cdot 10^{-3}$ |
| 2 | $577/408$ | $1;24,51,10,35,17,38,\dots$ | $2.1 \cdot 10^{-6}$ |

Theo @prop:cpl-heron, sai số sau một bước là $(x_n - \sqrt 2)^2/(2 x_n)$. Với $n = 1$, sai số này là $(2.45 \cdot 10^{-3})^2/(17/6) = 2.1 \cdot 10^{-6}$, như trong bảng. Cắt $577/408$ sau ba vị trí, và bạn được giá trị của tấm đất sét (@exr:meso-577).
:::

Sự trùng khớp của các con số không chứng minh rằng một người chép đã dùng phương pháp này. Các phân số $17/12$ và $577/408$ cũng là những phân số hội tụ của liên phân số của $\sqrt 2$, nên có những con đường khác đến được chúng. Cách phục dựng này chỉ cho thấy rằng một phương pháp nằm trong tầm tay của những người chép cho ra con số trên tấm đất sét.

::: check chk:meso-ybc7289

1. Kiểm tra $30 \cdot 1;24,51,10 = 42;25,35$ bằng cách viết cả hai vế dưới dạng phân số có mẫu số $60^2$.
2. Chỉ ra rằng $1;24,51,10 \cdot 0;42,25,35$ gần bằng $1$, và nói vì sao nó phải như vậy.
3. Chứng minh rằng $x_{n+1} \ge \sqrt 2$ trong @eq:meso-heron với mọi $x_n > 0$. Vì sao một người chép dùng phương pháp này phải cắt kết quả theo hướng xuống?
:::
