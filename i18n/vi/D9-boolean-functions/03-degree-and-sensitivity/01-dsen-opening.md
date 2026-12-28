---
title: "Hai tập trong một hình lập phương"
source: content/D9-boolean-functions/03-degree-and-sensitivity/01-dsen-opening.md
source_hash: "7bd8e9e7"
translator: agent
reviewed_by: ""
---

Hình lập phương $Q_3$ có các đỉnh là tám điểm của $\{-1, 1\}^3$, và một cạnh nối hai điểm khác nhau ở đúng một tọa độ. Lấy bốn điểm có một số chẵn tọa độ bằng $-1$:

$$ (1, 1, 1), \quad (-1, -1, 1), \quad (-1, 1, -1), \quad (1, -1, -1) . $$

Không có hai điểm nào trong số đó kề nhau. Một bước dọc theo một cạnh đổi một tọa độ, nên nó làm số tọa độ bằng $-1$ thay đổi một đơn vị, và tính chẵn lẻ của số đó đổi. Vậy có một tập bốn đỉnh không chứa cạnh nào bên trong.

Bây giờ lấy năm đỉnh. Thêm một điểm thứ năm vào bốn điểm trên. Điểm này có một số lẻ tọa độ bằng $-1$, nên cả ba đỉnh kề của nó đều nằm trong tập. Một cách chọn tốt hơn là đường đi trong @fig:dsen-five:

$$ (-1, 1, 1), \quad (-1, -1, 1), \quad (1, -1, 1), \quad (1, -1, -1), \quad (1, 1, -1) . $$

Ở đây mỗi điểm có một hoặc hai đỉnh kề trong tập. Có thể làm tốt hơn không, tức là mỗi điểm có không quá một đỉnh kề trong tập? Không. Cắt hình lập phương thành hai mặt $x_3 = 1$ và $x_3 = -1$. Mỗi mặt là một hình vuông có bốn đỉnh, và một trong hai mặt chứa ít nhất ba trong năm điểm. Ba đỉnh của một hình vuông luôn tạo thành một đường đi gồm hai cạnh, vì đỉnh còn thiếu đối diện với một trong ba đỉnh đó. Đỉnh ở giữa đường đi này có hai đỉnh kề trong tập.

Vậy khi số chiều là 3, câu trả lời là 2. Khi số chiều là $n$, các điểm có một số chẵn tọa độ bằng $-1$ lại tạo thành một tập gồm $2^{n-1}$ đỉnh không chứa cạnh nào bên trong. Hãy thêm một đỉnh nữa, theo cách tốt nhất mà bạn có thể. Khi đó, một đỉnh nào đó phải có bao nhiêu đỉnh kề trong tập? Gọi giá trị nhỏ nhất có thể là $h(n)$. Ta đã chứng minh $h(3) = 2$.

Câu hỏi này đã cũ. Năm 1988, F. Chung, Z. Füredi, R. Graham và P. Seymour chứng minh rằng $h(n)$ ít nhất bằng $(\frac{1}{2} - o(1)) \log_2 n$. Họ cũng dựng một tập gồm $2^{n-1} + 1$ đỉnh trong đó không đỉnh nào có hơn $\lceil \sqrt{n} \rceil$ đỉnh kề [@chungetal1988]; ta lấy cả hai sự kiện này từ phần trình bày trong [@huang2019]. Vậy $h(n)$ nằm giữa một bội của $\log_2 n$ và $\lceil \sqrt{n} \rceil$, và trong khoảng ba mươi năm không ai biết nó nằm ở đâu. Năm 2019, Huang chứng minh $h(n) \ge \sqrt{n}$ [@huang2019]. Vì $h(n)$ là một số nguyên nên $h(n) = \lceil \sqrt{n} \rceil$.

Vì sao một câu hỏi về các tập đỉnh lại thuộc về một cuốn sách về hàm Boole? Mối liên hệ như sau, và @sec:dsen-equivalence chứng minh nó. Cho $f$ là một hàm Boole trên $n$ bit. Ta gọi tọa độ $i$ là *nhạy* tại một điểm $x$ nếu việc đổi $x_i$ làm đổi giá trị $f(x)$. Độ nhạy của $f$ là số lớn nhất các tọa độ nhạy tại một điểm. Năm 1992, C. Gotsman và N. Linial chứng minh rằng các cận cho $h$ chính là các cận so sánh độ nhạy với bậc của $f$ [@gotsmanlinial1992]. Còn bậc thì gần với nhiều số đo khác của $f$: số bit mà một chương trình phải đọc, kích thước của một chứng minh cho giá trị của hàm, và các số đo khác nữa. Trước Huang, không ai chặn được các số đo này bằng một lũy thừa của độ nhạy.

Chương này đi theo thứ tự sau. @sec:dsen-trees và @sec:dsen-sensitivity định nghĩa các số đo đếm bit. @sec:dsen-degree nghiên cứu bậc, và @sec:dsen-markov chứng minh rằng bậc kiểm soát độ nhạy theo khối, bằng một bất đẳng thức cổ điển cho các đa thức một biến. @sec:dsen-signs dựng ma trận của Huang, @sec:dsen-huang chứng minh định lý của ông, và @sec:dsen-equivalence quay lại với các hàm Boole.

::: check chk:dsen-opening

1. Tìm một tập năm đỉnh của $Q_3$ trong đó có một đỉnh có ba đỉnh kề trong tập.
2. Chỉ ra rằng trong $Q_2$, tức là một hình vuông, mỗi tập ba đỉnh đều có một đỉnh có hai đỉnh kề trong tập. $h(2)$ bằng bao nhiêu?
3. Với $n = 16$, $\lceil \sqrt{n} \rceil$ bằng bao nhiêu, và $\frac{1}{2} \log_2 n$ bằng bao nhiêu?
:::
