---
title: Không có bộ nhớ
source: content/C24-control-theory/04-stabilization/06-stbz-static.md
source_hash: "8beb7a33"
translator: agent
reviewed_by: ""
---

Một bộ điều khiển của @thm:stbz-output-feedback có trạng thái riêng $z$ của nó. Các bộ điều khiển đơn giản nhất không có trạng thái: đầu vào là một hàm tuyến tính cố định của đầu ra,
$$ u = Jy , \qquad J \in \mathbb{R}^{m \times p} . $$ {#eq:stbz-static}
Đây là **phản hồi đầu ra tĩnh**. Với $y = Cx$ vòng kín là $x' = (A + BJC) x$, nên ta tìm một $J$ làm $A + BJC$ thành một ma trận Hurwitz. Với $C = I$ đây là phản hồi trạng thái, và các Mục 4.2 tới 4.4 trả lời câu hỏi này. Với các $C$ khác, câu trả lời có thể là không, ngay cả khi có một bộ điều khiển động.

## Lại là bộ tích phân kép

Lấy $x_1' = x_2$, $x_2' = u$ với $y = x_1$, như trong Mục 4.5. Luật điều khiển tĩnh $u = j x_1$ với một số $j$ cho $x_1'' = j x_1$ và đa thức đặc trưng $s^2 - j$. Các nghiệm của đa thức này là $\pm \sqrt j$ khi $j > 0$, $\pm i \sqrt{-j}$ khi $j < 0$, và nghiệm kép $0$ khi $j = 0$. Không có trường hợp nào mà cả hai nghiệm đều có phần thực âm. Bộ điều khiển của @ex:stbz-separation-double có một trạng thái với số chiều $2$, và nó dùng được. Vậy ở đây bộ nhớ của bộ điều khiển là cần thiết. Một luật điều khiển tĩnh phi tuyến cũng không giúp được.

::: proposition prop:stbz-static-fails (Không có luật điều khiển tĩnh cho bộ tích phân kép) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $g \colon \mathbb{R} \to \mathbb{R}$ liên tục với $g(0) = 0$, và lấy vòng kín của $x'' = u$ với luật điều khiển $u = g(x)$:
$$ x' = v , \qquad v' = g(x) . $$ {#eq:stbz-static-loop}
Đặt $G(x) = \int_0^x g$ và $E(x, v) = \frac12 v^2 - G(x)$. Khi đó $E$ là hằng dọc theo mỗi nghiệm. Với mỗi $v_0 \ne 0$, không nghiệm nào xuất phát từ $(0, v_0)$ tiến tới $(0, 0)$. Do đó gốc tọa độ không ổn định tiệm cận đối với @eq:stbz-static-loop.
:::

Ở đây $g$ chỉ liên tục, nên một điểm xuất phát có thể có nhiều nghiệm (@sec:exu-peano). Ta dùng @def:lyap-asymptotic với “mỗi nghiệm” thay cho “nghiệm”. Vậy gốc tọa độ ổn định tiệm cận nếu nó ổn định, và nếu mỗi nghiệm từ mỗi điểm xuất phát gần $0$ tồn tại với mọi $t \ge 0$ và tiến tới $0$. Mệnh đề nói về mọi nghiệm, nên nó không cần tính duy nhất.

::: proof
Theo định lý cơ bản của giải tích, $G$ thuộc lớp $C^1$ với $G' = g$, nên $E$ thuộc lớp $C^1$. Cho $(x, v)$ là một nghiệm trên một khoảng. Nó thuộc lớp $C^1$, và theo quy tắc dây chuyền
$$ \frac{d}{dt} E(x(t), v(t)) = v v' - g(x) x' = v g(x) - g(x) v = 0 . $$
Vậy $E$ là hằng dọc theo nghiệm này.

Cho $v_0 \ne 0$. Nếu một nghiệm xuất phát từ $(0, v_0)$ không tồn tại trên toàn bộ $[0, \infty)$, thì định nghĩa đã không thỏa mãn. Cho $(x, v)$ là một nghiệm xuất phát từ $(0, v_0)$ trên $[0, \infty)$. Khi đó $E(x(t), v(t)) = E(0, v_0) = \frac12 v_0^2 > 0$ với mọi $t \ge 0$. Nếu $(x(t), v(t)) \to (0, 0)$, thì $E(x(t), v(t)) \to E(0, 0) = 0$, vì $E$ liên tục. Điều này mâu thuẫn với giá trị hằng $\frac12 v_0^2$. Các điểm $(0, v_0)$ nằm trong mọi hình cầu tâm ở gốc tọa độ, nên gốc tọa độ không ổn định tiệm cận.
:::

Giả thiết $g(0) = 0$ làm cho gốc tọa độ là một điểm cân bằng. Không có nó, $v' = g(0) \ne 0$ tại gốc tọa độ, hàm hằng $(0, 0)$ không phải là nghiệm, và câu hỏi không đặt ra. Chứng minh chỉ cho thấy chuyển động không tắt dần. Bản thân tính ổn định không nhất thiết mất đi: với $g(x) = -x$ các quỹ đạo là các đường tròn $x^2 + v^2 = v_0^2$, và gốc tọa độ ổn định. Với $g(x) = x$ nó không ổn định. @fig:stbz-static cho thấy các quỹ đạo đóng của hai luật điều khiển.

::: figure fig:stbz-static {fig=c24-stbz-static width=0.9}
Các quỹ đạo của vòng kín @eq:stbz-static-loop qua $(0, v_0)$ với $v_0 = 0.3$, $1.5$ và $2$, đi theo chiều kim đồng hồ. (a) Luật điều khiển $g(x) = -x$: các đường tròn. (b) Luật điều khiển $g(x) = -x^3$: các đường cong $\frac12 v^2 + \frac14 x^4 = \frac12 v_0^2$. Mỗi quỹ đạo giữ nguyên năng lượng của nó, và không quỹ đạo nào tới được gốc tọa độ.
:::

Mệnh đề cần đầu ra $y = x_1$. Nếu ta đo toàn bộ trạng thái, $y = x$, thì luật điều khiển tĩnh $u = -x_1 - 2 x_2$ của @ex:stbz-double-integrator dùng được.

## Một đầu vào và một đầu ra

Cho $m = p = 1$, với một cột $b \in \mathbb{R}^n$, một hàng $c \in \mathbb{R}^{1 \times n}$ và độ lợi $j \in \mathbb{R}$. Đặt $p_j(s) = \det(sI - A - jbc)$. Mỗi phần tử của $sI - A - jbc$ là một đa thức theo $s$ và $j$. Vậy
$$ p_j(s) = s^n + a_1(j) s^{n - 1} + \dots + a_n(j) , $$
trong đó mỗi $a_k$ là một đa thức thực theo $j$. Hệ số cao nhất bằng $1$ với mọi $j$, vì chỉ tích của các phần tử trên đường chéo chứa $s^n$, và nó chứa $s^n$ với hệ số $1$.

::: proposition prop:stbz-intervals (Các độ lợi làm ổn định của một vòng) {lean="none: chưa có kế hoạch gắn với Lean"}
Tập $S = \{ j \in \mathbb{R} : A + jbc \text{ là một ma trận Hurwitz} \}$ là hợp của hữu hạn khoảng mở rời nhau. Tập $S$ có thể rỗng, và một khoảng có thể không bị chặn.
:::

::: proof
Theo @cor:fbck-hurwitz-minors với $a_0 = 1$, một số $j$ thuộc $S$ khi và chỉ khi $\Delta_k(p_j) > 0$ với $k = 1, \dots, n$. Mỗi $\Delta_k(p_j)$ là một định thức với các phần tử $0$, $1$ và $a_i(j)$, nên nó là một đa thức thực $q_k(j)$.

Nếu một $q_k$ nào đó là đa thức $0$, thì $S$ rỗng. Trong trường hợp còn lại, cho $R$ là tập các nghiệm thực của các đa thức $q_1, \dots, q_n$. Tập này hữu hạn, vì một đa thức khác $0$ bậc $d$ có nhiều nhất $d$ nghiệm. Các điểm của $R$ cắt $\mathbb{R}$ thành hữu hạn khoảng mở. Nếu $R$ rỗng, khoảng duy nhất là $\mathbb{R}$. Trên mỗi khoảng không $q_k$ nào có nghiệm, nên theo định lý giá trị trung gian mỗi $q_k$ có dấu không đổi ở đó. Do đó mỗi khoảng hoặc nằm trong $S$ hoặc không giao với $S$. Một điểm $r \in R$ là một nghiệm của một $q_k$ nào đó, nên $q_k(r) = 0$ và $r \notin S$. Vậy $S$ là hợp của một số khoảng trong các khoảng này, và chúng rời nhau.
:::

::: example ex:stbz-intervals
Cho $A$ có các hàng $(0, 1, 0)$, $(0, 0, 1)$ và $(0, -2, -3)$, cho $b = e_3$ và $c = (1, 0, 0)$. Khi đó $A + jbc$ có hàng cuối $(j, -2, -3)$. Nó là một ma trận đồng hành như trong @sec:ctrb-single-input, nên
$$ p_j(s) = s^3 + 3 s^2 + 2 s - j . $$
Ở đây $a_1 = 3$, $a_2 = 2$ và $a_3 = -j$. Các định thức con là $\Delta_1 = 3$, $\Delta_2 = a_1 a_2 - a_3 = 6 + j$ và $\Delta_3 = a_3 \Delta_2 = -j(6 + j)$. Cả ba đều dương khi và chỉ khi $-6 < j < 0$, nên $S$ là khoảng $(-6, 0)$. Tại $j = -6$ ta được $p_j = (s + 3)(s^2 + 2)$, với các nghiệm $\pm i \sqrt 2$ nằm trên trục ảo. Tại $j = 0$ xuất hiện nghiệm $0$.
:::

Với bộ tích phân kép và $y = x_1$ ta có $p_j = s^2 - j$. Ở đây $a_1$ là đa thức $0$, nên $\Delta_1 = 0$ với mọi $j$ và $S$ rỗng. Đây là trường hợp một định thức con triệt tiêu đồng nhất.

## Nhiều đầu vào và nhiều đầu ra

Với một ma trận $J$, các hệ số của $\det(sI - A - BJC)$ là các đa thức theo $mp$ phần tử của $J$. Tiêu chuẩn của Mục 1.6 vẫn mô tả tập các $J$ làm ổn định bằng hữu hạn bất đẳng thức đa thức, nhưng bây giờ với $mp$ ẩn. Lần tra cứu tài liệu của chúng tôi ngày 31 tháng 12 năm 2026 không tìm thấy phép kiểm tra hiệu quả nào quyết định được một $J$ như vậy có tồn tại hay không, và chúng tôi không biết một phép kiểm tra hiệu quả nào. Khi có bộ nhớ, câu hỏi trở nên dễ: theo @thm:stbz-output-feedback, một bộ điều khiển động tồn tại khi và chỉ khi hai tiêu chuẩn hạng thỏa mãn.

Một bài toán quyết định là NP-khó nếu một phương pháp cho nó chạy trong thời gian đa thức sẽ cho một phương pháp như vậy cho mọi bài toán trong lớp NP. Phần lớn các nhà nghiên cứu dự đoán rằng không có phương pháp như vậy. Chúng tôi biết hai loại kết quả. Cả hai đều dùng quy ước dấu $u = Jy$ của chúng ta.

- Blondel và Tsitsiklis [@blondeltsitsiklis1997] đã chứng minh năm 1997 rằng bài toán sau là NP-khó. Cho $A$, $B$, $C$ và một khoảng cho mỗi phần tử của $J$, quyết định xem có một $J$ nào với các phần tử nằm trong các khoảng này làm $A + BJC$ thành một ma trận Hurwitz hay không. Hệ quả 2 của họ phát biểu điều tương tự cho phản hồi trạng thái, $C = I$, với các cận cho các phần tử của $J$. Bài báo đưa ra giả thuyết rằng bài toán không có các khoảng cũng khó.
- Bốn bản thảo tháng 9 năm 2026 tuyên bố tính khó khi không có các khoảng. Chúng chưa qua bình duyệt khi chương này được viết. Löfberg [@lofberg2026], đưa lên ngày 15 tháng 9 năm 2026, tuyên bố rằng bài toán đã NP-khó với một đầu vào và nhiều đầu ra, bằng một phép quy dẫn từ bài toán Nằm giữa (Betweenness). Ahmadi, Chaudhry, Narang và Tang [@ahmadi2026] đưa bản thảo của họ lên ngày 17 tháng 9 và sửa lại ngày 20 tháng 9 năm 2026. Họ tuyên bố rằng bài toán NP-khó mạnh với các ma trận nguyên $A$ và $B$ và một hàng đầu ra nguyên $C$. Barkai và Shames [@barkaishames2026], đưa lên ngày 30 tháng 9 năm 2026, tuyên bố tính NP-khó bằng một phép quy dẫn từ bài toán tổng tập con (Subset Sum). Liu [@liu2026], đưa lên ngày 30 tháng 9 và sửa lại ngày 3 tháng 10 năm 2026, tuyên bố rằng bài toán là đầy đủ đối với lý thuyết tồn tại của các số thực. Liu cũng tuyên bố điều này cho các đối tượng điều khiển với hệ số nguyên, điều khiển được và quan sát được, có hai đầu vào, và tuyên bố tính NP-khó mạnh cho một họ đối tượng điều khiển có một đầu vào.

Nếu các tuyên bố này đúng, thì không có phép kiểm tra nào chạy trong thời gian đa thức cho bài toán tĩnh, trừ khi P = NP. Với một đầu vào và một đầu ra, @prop:stbz-intervals vẫn cho một câu trả lời hữu hạn, vì ở đó các đa thức có một ẩn.

::: check chk:stbz-static
1. Với luật điều khiển $u = -x - x^3$ trong @prop:stbz-static-fails, hãy viết ra $E$.
2. Tìm tập $S$ của @prop:stbz-intervals cho $p_j(s) = s^3 + 2 s^2 + s - j$.
3. Vì sao @prop:stbz-static-fails cần $g(0) = 0$?
:::
