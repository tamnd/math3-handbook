---
title: "Một góc gồm ba ô"
source: content/D6-algebraic-combinatorics/05-quasisymmetric-functions/01-qsym-opening.md
source_hash: "50016a3a"
translator: agent
reviewed_by: ""
---

Điền vào ba ô của hình dạng $(2, 1)$ các số nguyên $\ge 0$. Gọi các số trong ô là $a$ và $b$ ở hàng đầu và $c$ ở hàng thứ hai. Ta đòi hỏi các số không giảm dọc theo hàng và không giảm xuống dưới theo cột, tức là $a \le b$ và $a \le c$. Không có điều kiện nào giữa $b$ và $c$. Có bao nhiêu cách điền như vậy có tổng $a + b + c = n$?

Với $n$ nhỏ, một danh sách ngắn trả lời câu hỏi. Với $n = 1$, có hai cách điền, với $b = 1$ hoặc với $c = 1$, và các số còn lại bằng $0$. Với $n = 2$, có ba cách điền: $b = 2$, hoặc $c = 2$, hoặc $b = c = 1$. Chương trình của chúng tôi đã đếm các cách điền với $n = 0, 1, \dots, 6$ và tìm được

$$ 1, \; 2, \; 3, \; 5, \; 7, \; 9, \; 12 . $$

Một phép đổi biến cho mọi số này cùng lúc. Đặt $b = a + u$ và $c = a + v$. Khi đó $a, u, v$ là ba số nguyên $\ge 0$ tự do, và tổng bằng $3a + u + v$. Vậy hàm sinh là

$$ \sum_{n \ge 0} (\text{số cách điền có tổng } n) \, q^n = \frac{1}{(1 - q)^2 (1 - q^3)} , $$ {#eq:qsym-opening-first}

với một thừa số cho mỗi biến $u$, $v$ và $a$. Các hệ số đầu tiên là bảy số ở trên.

Giờ ta chia các cách điền theo một cách thứ hai. @fig:qsym-corner vẽ mỗi cách điền thành điểm nguyên $(b - a, c - a) = (u, v)$, với $a$ là tọa độ thứ ba không được vẽ. Đường chéo $b = c$ cắt góc phần tư thành hai phần.

::: figure fig:qsym-corner {fig=d6-qsym-corner width=0.97}
Bên trái: hình dạng $(2, 1)$ với các số $a, b$ ở hàng đầu và $c$ ở hàng thứ hai. Bên phải: các điểm $(b - a, c - a)$ có tọa độ từ $0$ đến $4$. Đường nét đứt là $b = c$. Các chấm đặc có $b \le c$, và các chấm rỗng có $c < b$.
:::

1. Các cách điền có $b \le c$ tạo thành xích $a \le b \le c$. Đặt $b = a + u$ và $c = b + w$. Tổng bằng $3a + 2u + w$, nên các cách điền này có hàm sinh $1/((1 - q)(1 - q^2)(1 - q^3))$.
2. Các cách điền có $c < b$ tạo thành xích $a \le c < b$. Đặt $c = a + v$ và $b = c + 1 + w$. Tổng bằng $3a + 2v + w + 1$, nên hàm sinh là $q/((1 - q)(1 - q^2)(1 - q^3))$.

Thừa số $q$ đến từ một bước ngặt duy nhất $c < b$. Tổng của hai phần là

$$ \frac{1 + q}{(1 - q)(1 - q^2)(1 - q^3)} , $$ {#eq:qsym-opening-second}

và đây lại là @eq:qsym-opening-first, vì $1 - q^2 = (1 - q)(1 + q)$. Chương trình của chúng tôi cũng đã đếm hai phần với $n \le 6$. Nó tìm được $1, 1, 2, 3, 4, 5, 7$ với $b \le c$ và $0, 1, 1, 2, 3, 4, 5$ với $c < b$.

Dạng thứ hai cho biết nhiều hơn dạng thứ nhất. Mẫu số của nó như nhau với mọi cách sắp thứ tự ba ô. Tử số của nó có một số hạng cho mỗi thứ tự mà ta có thể đọc các số trong ô theo đó. Các thứ tự này là $a, b, c$ và $a, c, b$. Số mũ của mỗi số hạng đếm các bước ngặt, có trọng số theo chỗ của chúng trong xích. Chương này chỉ ra rằng điều tương tự xảy ra với mọi tập sắp thứ tự hữu hạn, và điều đó cần nhiều biến hơn là chỉ $q$.

## Kế hoạch của chương

Thay $q^n$ bằng tích $x_a x_b x_c$ gồm một biến cho mỗi số trong ô. Khi đó tổng theo các cách điền là một chuỗi theo $x_1, x_2, \dots$. Chuỗi này không đối xứng nhưng có một tính chất yếu hơn. Các chuỗi như vậy là các hàm tựa đối xứng.

- @sec:qsym-ring định nghĩa vành $\operatorname{QSym}$ các hàm tựa đối xứng và hai cơ sở $M_\alpha$ và $F_\alpha$ của nó, và nhân các $M_\alpha$.
- @sec:qsym-p-partitions định nghĩa các P-phân hoạch và chứng minh bổ đề cơ bản: mỗi P-phân hoạch thuộc về đúng một thứ tự tuyến tính của tập sắp thứ tự.
- @sec:qsym-shuffle nhân các $F_\alpha$ bằng các cách trộn các từ.
- @sec:qsym-schur viết mỗi hàm Schur lệch thành một tổng các $F_\alpha$ theo các bảng Young chuẩn.
- @sec:qsym-major-index đặt $x_i = q^{i-1}$ và tìm chỉ số chính của các bảng Young chuẩn bằng các móc của Chương 4.
- @sec:qsym-ribbons nghiên cứu các hàm Schur của các hình dạng dải băng, và @sec:qsym-chromatic nghiên cứu hàm đối xứng đếm các cách tô màu đúng của một đồ thị.

Gói `examples/D6/quasi` tính toán trong cơ sở $M_\alpha$. Gói đếm trực tiếp các P-phân hoạch, các bảng Young chuẩn và các cách tô màu, và các phép thử của gói so sánh các số đếm đó với các công thức của chương.

::: check chk:qsym-opening
1. Liệt kê năm cách điền có tổng $3$, và với mỗi cách điền, cho biết $b \le c$ hay $c < b$.
2. Khai triển @eq:qsym-opening-second đến số hạng $q^4$ và so sánh với danh sách bảy số.
3. Điền vào hình dạng $(1, 1, 1)$ các số nguyên $\ge 0$ không giảm xuống dưới theo cột. Hàm sinh theo tổng là gì?
:::
