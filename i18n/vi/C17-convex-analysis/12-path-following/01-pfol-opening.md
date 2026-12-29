---
title: "Một đường cong đi qua chính giữa"
source: content/C17-convex-analysis/12-path-following/01-pfol-opening.md
source_hash: "64ab2673"
translator: agent
reviewed_by: ""
---

Cực đại hóa $3 x_1 + 2 x_2$ với ràng buộc $x_1 + x_2 \le 4$, $x_1 + 3 x_2 \le 6$, $x_1 \le 3$ và $x_1, x_2 \ge 0$. Đây là bài toán quy hoạch của cuốn sách (@ex:lpcx-volume-program). Tập chấp nhận được $P$ của nó là tứ giác có các đỉnh $(0, 0)$, $(3, 0)$, $(3, 1)$ và $(0, 2)$. Điểm $(3, 1)$ làm cho ba hàng đầu chặt và có giá trị $11$. Các giá $(2, 0, 1)$ của ba hàng chứng minh rằng $11$ là giá trị lớn nhất: trên $P$ ta có $3 x_1 + 2 x_2 = 2 (x_1 + x_2) + x_1 \le 2 \cdot 4 + 3 = 11$.

Phương pháp đơn hình tìm ra $(3, 1)$ bằng cách đi trên các cạnh của $P$, chẳng hạn từ $(0, 0)$ đến $(3, 0)$ rồi đến $(3, 1)$. Chương này đi một con đường khác, xuyên qua phần trong của $P$. Viết năm hàng dưới dạng $\langle a_i, x \rangle \le b_i$ với $a_4 = (-1, 0)$, $a_5 = (0, -1)$ và $b_4 = b_5 = 0$, và đặt $s_i(x) = b_i - \langle a_i, x \rangle$. [[logarithmic-barrier|Hàm chắn lôgarit]]
$$ \varphi(x) = - \sum_{i=1}^{5} \log s_i(x) $$
hữu hạn bên trong $P$ và tiến tới $+\infty$ tại biên. Với mỗi $t > 0$, hàm $- t (3 x_1 + 2 x_2) + \varphi(x)$ có đúng một điểm cực tiểu $x(t)$ trong phần trong của $P$, như @sec:pfol-path chứng minh. Gradient của hàm triệt tiêu tại đó:
$$ 3 t = \frac{1}{s_1} + \frac{1}{s_2} + \frac{1}{s_3} - \frac{1}{s_4} , \qquad 2 t = \frac{1}{s_1} + \frac{3}{s_2} - \frac{1}{s_5} , $$ {#eq:pfol-volume-centre}
với $s_i = s_i(x(t))$. Tại $t = 0$, điểm cực tiểu là tâm giải tích của $P$, điểm $(0.8333, 0.7143)$ khi làm tròn đến bốn chữ số thập phân. Khi $t$ tăng, số hạng $- t (3 x_1 + 2 x_2)$ kéo điểm về phía đỉnh $(3, 1)$. @fig:pfol-path, ở đầu chương, vẽ đường cong này.

Các phương trình @eq:pfol-volume-centre cho ta nhiều hơn là điểm đó. Đặt $y_i = 1 / (t s_i)$ với $i = 1, \dots, 5$. Năm số này dương, và sau khi chia cho $t$, các phương trình nói rằng $y_1 + y_2 + y_3 - y_4 = 3$ và $y_1 + 3 y_2 - y_5 = 2$. Vậy $p = (y_1, y_2, y_3)$ là một điểm chấp nhận được của bài toán đối ngẫu của @ex:lpcx-volume-program, và giá trị $4 y_1 + 6 y_2 + 3 y_3$ của nó là một cận trên của giá trị lớn nhất. Hiệu của hai giá trị là
$$ 4 y_1 + 6 y_2 + 3 y_3 - (3 x_1 + 2 x_2) = \sum_{i=1}^{5} y_i s_i = \frac{5}{t} , $$
vì $\sum_i y_i b_i - \sum_i y_i \langle a_i, x \rangle = \sum_i y_i s_i$ và mỗi tích $y_i s_i$ bằng $1/t$. Vậy điểm $x(t)$ đi kèm một chứng chỉ: giá trị tại đó thấp hơn giá trị lớn nhất không quá $5/t$. @tbl:pfol-volume liệt kê tám điểm của đường, được tính bằng chương trình của chương này.

| $t$ | $x_1(t)$ | $x_2(t)$ | $3 x_1 + 2 x_2$ | $11 - (3 x_1 + 2 x_2)$ | $5/t$ |
|---|---|---|---|---|---|
| $0.1$ | $0.9948$ | $0.7503$ | $4.4850$ | $6.5150$ | $50$ |
| $0.3$ | $1.3967$ | $0.7822$ | $5.7545$ | $5.2455$ | $16.667$ |
| $1$ | $2.3598$ | $0.7567$ | $8.5928$ | $2.4072$ | $5$ |
| $3$ | $2.8038$ | $0.8381$ | $10.0877$ | $0.9123$ | $1.667$ |
| $10$ | $2.9433$ | $0.9392$ | $10.7084$ | $0.2916$ | $0.5$ |
| $30$ | $2.9813$ | $0.9786$ | $10.9009$ | $0.0991$ | $0.1667$ |
| $100$ | $2.9944$ | $0.9934$ | $10.9701$ | $0.0299$ | $0.05$ |
| $1000$ | $2.9994$ | $0.9993$ | $10.9970$ | $0.0030$ | $0.005$ |

: Các điểm của đường trung tâm của bài toán quy hoạch của cuốn sách, làm tròn đến bốn chữ số thập phân. Khe ở cột thứ năm luôn nhỏ hơn $5/t$. {#tbl:pfol-volume}

Bảng cho thấy hai sự kiện. Thứ nhất, cận $5/t$ đúng và không xa giá trị thật: với $t$ lớn, khe gần bằng $3/t$. Phần $2/t$ còn lại là khoảng cách từ giá trị đối ngẫu đến $11$. Thứ hai, đường bị uốn cong. Với $t$ nhỏ, điểm chủ yếu di chuyển sang phải, và chỉ khi đến gần đỉnh thì $x_2$ mới tăng lên $1$.

Đường cong cho ta một phương pháp. Lấy một điểm gần $x(t)$. Tăng $t$, và di chuyển về phía điểm mới của đường bằng một bước của phương pháp Newton. Lặp lại. Mỗi bước cần giải một hệ tuyến tính cỡ $2$, và mỗi bước làm chứng chỉ $5/t$ nhỏ đi theo một hệ số cố định. Còn lại hai câu hỏi, và phần còn lại của chương trả lời chúng. Trong một bước, $t$ được tăng bao nhiêu để một bước Newton vẫn đủ? Và phương pháp khởi động thế nào? Với bài toán này, câu trả lời của @sec:pfol-short-step là hệ số $1 + (5/36)/(1/9 + \sqrt5) \approx 1.0592$. Từ $t = 1$ đến $t = 5 \cdot 10^6$, nơi chứng chỉ bằng $10^{-6}$, việc này cần $269$ bước.

Đó là nhiều bước cho một bài toán mà phương pháp đơn hình giải bằng hai phép xoay. Điều đáng chú ý là dạng của số bước. Nó phụ thuộc vào số hàng $\nu = 5$ và vào độ chính xác, qua $\sqrt{\nu} \log(\nu/\varepsilon)$, và không phụ thuộc vào gì khác. Với một bài toán có $10^6$ hàng, cùng quy tắc đó cho một cận đa thức theo kích thước của dữ liệu (@sec:pfol-linear). Với phương pháp đơn hình, ta chưa biết quy tắc xoay nào có một cận như vậy (@sec:lpcx-strongly-polynomial).

::: check chk:pfol-opening
(a) Kiểm tra rằng $p = (2, 0, 1)$ chấp nhận được với bài toán đối ngẫu và có giá trị $11$. (b) Tại $t = 1$, bảng cho $x(1) = (2.3598, 0.7567)$. Tính năm phần bù và điểm đối ngẫu $(y_1, y_2, y_3)$, và kiểm tra giá trị $4 y_1 + 6 y_2 + 3 y_3 \approx 8.5928 + 5$. (c) Kiểm tra số bước $269$: giải $1.0592^k \ge 5 \cdot 10^6$ theo $k$.
:::
