---
title: "Đồng xu hay hình chuông"
source: content/D9-boolean-functions/09-invariance-principle/01-gsip-opening.md
source_hash: "9afc3093"
translator: agent
reviewed_by: ""
---

Chương 8 kết thúc bằng một câu hỏi: một hàm trông như thế nào khi mọi độ ảnh hưởng của nó cùng lúc đều nhỏ? Chương này nêu một câu trả lời. Nếu bậc của một hàm như vậy thấp, thì hàm đó có dáng điệu giống nhau trên các dấu ngẫu nhiên và trên các biến Gauss. Sau đây là một thí nghiệm cho thấy ý nghĩa của câu trả lời, và một thí nghiệm thứ hai cho thấy vì sao điều kiện về các độ ảnh hưởng là cần thiết.

Cho $n = 200$, và đặt
$$ f(x) = \frac{1}{\sqrt{n}} \big( x_1 x_2 + x_2 x_3 + \dots + x_{n-1} x_n + x_n x_1 \big) . $$
Đây là một đa thức bậc $2$ có $n$ số hạng, mỗi số hạng ứng với một cạnh của một chu trình trên $n$ điểm. Trước tiên, ta thay các dấu ngẫu nhiên có phân phối đều $x_i \in \{-1, 1\}$ vào $f$. Sau đó, ta thay các biến Gauss chuẩn tắc độc lập $g_1, \dots, g_n$ vào cùng đa thức đó. Trong cả hai trường hợp, $n$ tích trong tổng đôi một không tương quan, có trung bình $0$ và phương sai $1$, nên $f$ có trung bình $0$ và phương sai $1$.

Với các dấu, các tích $y_i = x_i x_{i+1}$ (với $x_{n+1} = x_1$) có phân phối đều trên các vectơ dấu có tích bằng $1$. Vậy $f(x) = (y_1 + \dots + y_n)/\sqrt{n}$ nhận các giá trị $(n - 2m)/\sqrt{n}$ với $m$ chẵn, với xác suất $\binom{n}{m} / 2^{n-1}$. Với các biến Gauss, hai tích kề nhau có chung một biến, và ta tính phân phối của $f(g)$ từ các trị riêng $\cos(2 \pi j/n)/\sqrt{n}$ của dạng toàn phương của nó.

Nửa bên trái của @fig:gsip-histograms cho thấy hai phân phối. Các cột là các xác suất trên hình lập phương, chia cho khoảng cách $4/\sqrt{n}$ giữa hai giá trị kề nhau. Đường cong là mật độ ở phía Gauss. Nhìn bằng mắt, hai phân phối trùng nhau. Các mômen bậc bốn khác nhau một chút. Một phép đếm chính xác, được các phép thử của chúng tôi kiểm tra bằng phép duyệt toàn bộ với $n$ nhỏ, cho
$$ \mathbb{E}[f(x)^4] = 3 - \frac{2}{n} = 2.99 , \qquad \mathbb{E}[f(g)^4] = 3 + \frac{18}{n} = 3.09 \qquad (n = 200) . $$ {#eq:gsip-cyclic-moments}
Cả hai số đều gần $3$, mômen bậc bốn của một biến chuẩn tắc.

Bây giờ ta lấy đa thức $x_1 x_2$, có $n = 2$ biến, trung bình $0$ và phương sai $1$. Với các dấu, nó nhận các giá trị $1$ và $-1$, mỗi giá trị với xác suất $\frac{1}{2}$. Với các biến Gauss, $g_1 g_2$ có một mật độ trên toàn đường thẳng, mật độ này dần tới vô cực tại $0$, và mômen bậc bốn của nó là $\mathbb{E}[g_1^4] \, \mathbb{E}[g_2^4] = 9$, so với $1$ cho các dấu. Nửa bên phải của @fig:gsip-histograms cho thấy hai phân phối.

Điều gì phân biệt hai trường hợp? Cả hai đa thức đều có bậc $2$, trung bình $0$ và phương sai $1$. Sự khác nhau nằm ở các độ ảnh hưởng. Trong tổng vòng, mỗi biến có mặt trong hai số hạng, mỗi số hạng có hệ số $1/\sqrt{n}$, nên mỗi biến có độ ảnh hưởng $2/n = 0.01$. Trong $x_1 x_2$, mỗi biến có độ ảnh hưởng $1$.

Với các tổng, định lý giới hạn trung tâm cho điều kiện. Một tổng $\sum_i a_i x_i$ với $\sum_i a_i^2 = 1$ gần một biến Gauss khi mọi trọng lượng $a_i^2$ đều nhỏ, và trọng lượng $a_i^2$ là độ ảnh hưởng của $x_i$. Với các đa thức bậc cao hơn, định lý giới hạn trung tâm không nói gì, vì các số hạng không độc lập. Phần còn lại của chương chỉ ra rằng, với bậc cố định, các độ ảnh hưởng nhỏ lại là điều kiện đúng, với sai số cỡ tổng bình phương của các độ ảnh hưởng. Với tổng vòng, tổng này bằng $n \cdot (2/n)^2 = 4/n$.

Từ @sec:gsip-space đến @sec:gsip-hypercontractive, chương xây dựng phía Gauss, với các đa thức Hermite đóng vai trò của các đặc trưng $\chi_S$. Từ @sec:gsip-sums đến @sec:gsip-tests, chương chứng minh nguyên lý bằng cách thay từng biến một, theo phương pháp của Lindeberg. @sec:gsip-bounded chuẩn bị cho Chương 10.
