---
title: "Bốn điều kiện trên một đường thẳng"
source: content/G14-cohomology-of-schemes/13-chern-classes/01-chrn-opening.md
source_hash: "6f23fd90"
translator: agent
reviewed_by: ""
---

## Các đường thẳng trên một mặt bậc ba

Cho $K$ đóng đại số và $S = V_+(F) \subset \mathbb{P}^3$ là một mặt bậc ba. Những đường thẳng nào nằm trên $S$? Các đường thẳng trong $\mathbb{P}^3$ là các điểm của lược đồ Grassmann $G = \operatorname{Gr}(2, 4)$, và $G$ trơn có số chiều $4$ (@thm:fop-grassmannian).

Trên một mảnh của $G$, đường thẳng có các điểm $(s : t : as + ct : bs + dt)$, và $a, b, c, d$ là các tọa độ. Ta thay các điểm này vào $F$ và được
$$ F(s, t, as + ct, bs + dt) = \varphi_0s^3 + \varphi_1s^2t + \varphi_2st^2 + \varphi_3t^3 $$ {#eq:chrn-four}
với bốn đa thức $\varphi_i$ theo $a, b, c, d$. Đường thẳng nằm trên $S$ khi và chỉ khi cả bốn đa thức bằng $0$. Đây là bốn phương trình với bốn ẩn, nên ta chờ đợi hữu hạn đường thẳng. Với $S$ trơn, có đúng $27$ đường thẳng theo @thm:cubs-27.

Với dạng bậc ba $F = x_0^3 + x_1^3 + x_2^3 + x_3^3$, các phương trình là $1 + a^3 + b^3 = 0$, $3(a^2c + b^2d) = 0$, $3(ac^2 + bd^2) = 0$ và $1 + c^3 + d^3 = 0$.

## Một điều kiện, và bốn điều kiện

Trường hợp một phương trình trên $G$ là dễ. Phương trình đó là một lát cắt của một bó khả nghịch $\mathcal{L}$. Nếu không có thành phần nào của $G$ nằm trong các không điểm của lát cắt này, thì lớp của các không điểm là $c_1(\mathcal{L}) \cap [G]$ (@prop:chgr-chern-rules).

Bốn hàm $\varphi_i$ phụ thuộc vào các tọa độ $s, t$ của đường thẳng. Khi không dùng tọa độ, thu hẹp của $F$ là một phần tử của không gian các dạng bậc ba trên đường thẳng đó. Các không gian này có số chiều $4$ và tạo thành một bó tự do địa phương $\mathcal{E}$ hạng $4$ trên $G$. Dạng $F$ cho ta một lát cắt của $\mathcal{E}$, và các đường thẳng trên $S$ là các không điểm của nó.

Giả sử $\mathcal{E}$ có một bộ lọc trên $G$ với các thương khả nghịch $\mathcal{L}_1, \dots, \mathcal{L}_4$. Khi đó ta có thể cắt bốn lần, đầu tiên bằng ảnh của lát cắt trong $\mathcal{L}_4$, và cứ như vậy. Con số cần tìm sẽ là bậc của $c_1(\mathcal{L}_1) \cap \dots \cap c_1(\mathcal{L}_4) \cap [G]$. Nhưng ta không thấy một bộ lọc nào như vậy. Lớp của các không điểm của một lát cắt của một phân thớ hạng $4$ là gì?

Bốn câu hỏi dẫn dắt cả chương.

1. Một phân thớ hạng $e$ có những lớp nào, và lớp nào là lớp của các không điểm của một lát cắt?
2. Làm thế nào để giao với một lược đồ con đóng được cho một cách địa phương bởi $d$ phương trình, nếu phần giao quá lớn?
3. Ta có thể nhân mọi chu trình trên một đa tạp trơn không? Một điểm chung nhận bội nào?
4. Các lớp này cho ta các đặc trưng Euler như thế nào?

## Các quy ước

Các quy ước của Mục 12.1 vẫn có hiệu lực: $K$ là một trường, $k$ là số chiều của một chu trình, và mọi lược đồ đều tách và có kiểu hữu hạn trên $K$. Một *phân thớ* trên $X$ là một bó tự do địa phương có hạng hữu hạn không đổi. Mọi thành phần của một lược đồ *có số chiều thuần $k$* đều có số chiều $k$. Nếu một lớp có số chiều âm thì nó bằng $0$.

::: check chk:chrn-opening

1. Để một đường thẳng trong $\mathbb{P}^3$ nằm trên một mặt bậc hai thì cần bao nhiêu điều kiện? Bạn chờ đợi họ các đường thẳng trên một mặt bậc hai có số chiều nào?
2. Bạn chờ đợi có bao nhiêu đường thẳng trên một mặt bậc $4$ trong $\mathbb{P}^3$?
3. Tìm mọi nghiệm của bốn phương trình ứng với $x_0^3 + x_1^3 + x_2^3 + x_3^3$ nếu $\operatorname{char}K \neq 3$. Vì sao có ít hơn $27$ nghiệm?
:::
