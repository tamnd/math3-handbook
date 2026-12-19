---
title: Điểm đồng luân tạo ra móng ngựa
source: content/N10-dynamical-systems/09-horseshoe/06-hors-smale-birkhoff.md
source_hash: "2f40206c"
translator: agent
reviewed_by: ""
---

Chương 3 đã tìm các điểm đồng luân hoành trong ánh xạ Poincaré của phương trình Duffing có ngoại lực (@ex:stm-duffing), và chứng minh rằng quỹ đạo của một điểm như vậy gập đa tạp không ổn định thành một mớ rối (@prop:stm-homoclinic-accumulates). Mục này chứng minh rằng một móng ngựa ẩn trong mọi mớ rối như vậy. Công cụ là một bổ đề về các đường cong cắt một đa tạp ổn định.

## Bổ đề lambda

@fig:hors-lambda cho thấy điều xảy ra với một đường cong $\Delta$ cắt đa tạp ổn định của một điểm yên ngựa. Các ảnh của nó bị kéo về phía điểm yên ngựa dọc theo $W^s$ và bị giãn dọc theo $W^u$. **Bổ đề lambda** nói rằng chúng xếp thẳng hàng với đa tạp không ổn định, cả về vị trí lẫn về hướng.

::: figure fig:hors-lambda {fig=n10-hors-lambda panels=1 width=0.8}
Bổ đề lambda cho $f(x, y) = (2x, \frac12 y)$. Đoạn thẳng $\Delta$ cắt đa tạp ổn định $W^s$, tức trục $y$, tại $(0, 1)$. Ảnh $f^n(\Delta)$ của nó cắt tại $(0, 2^{-n})$ với độ dốc $-4^{-n}$, nên các ảnh tiến tới đa tạp không ổn định $W^u$, tức trục $x$, cả về vị trí lẫn về độ dốc.
:::

::: theorem thm:hors-lambda-lemma (Bổ đề lambda)
Cho $p$ là một điểm bất động yên ngựa hyperbolic của một vi phôi $C^1$ $f$ của mặt phẳng, và cho $\Delta$ là một đường cong $C^1$ cắt hoành $W^s(p)$ tại một điểm. Cho $B$ là một cung compact của $W^u(p)$ chứa $p$. Với mọi $\varepsilon > 0$ và mọi $n$ lớn, đường cong $f^n(\Delta)$ chứa một cung $\varepsilon$-gần $B$ theo nghĩa $C^1$. Tức là, có các tham số hóa của hai cung khác nhau ít hơn $\varepsilon$, với các đạo hàm khác nhau ít hơn $\varepsilon$.
:::

Kết quả này được phát biểu không có chứng minh; xem [@palis1982, Chapter 2] và [@katok1995, Chapter 6]. Với ánh xạ tuyến tính của @fig:hors-lambda nó là một phép tính. Đoạn thẳng $\Delta$ từ $(-\frac12, \frac32)$ tới $(\frac12, \frac12)$ có độ dốc $-1$. Ánh xạ nhân độ dốc với $\frac14$ và độ cao với $\frac12$, nên $f^n(\Delta)$ là đoạn thẳng có độ dốc $-4^{-n}$ qua $(0, 2^{-n})$, từ $x = -2^{n-1}$ tới $x = 2^{n-1}$. Trên mọi khoảng $\lvert x \rvert \le r$ nó hội tụ tới trục $x$, cùng với độ dốc của nó. Tổng quát ánh xạ không tuyến tính, và chứng minh kiểm soát các độ dốc bằng các nón bất biến, như trong @prop:hors-cones.

## Định lý Smale và Birkhoff

::: theorem thm:hors-smale-birkhoff (Điểm đồng luân tạo ra móng ngựa)
Cho $q$ là một điểm đồng luân hoành (@def:stm-homoclinic-point, @def:stm-transverse) của một điểm bất động yên ngựa hyperbolic $p$ của một vi phôi $C^1$ $f$ của mặt phẳng. Khi đó với mọi lân cận $V$ của tập $\{ p \} \cup \{ f^k(q) : k \in \mathbb{Z} \}$ có một $M \ge 1$ và một tập compact $\Lambda \subset V$ với $f^M(\Lambda) = \Lambda$. Tập $\Lambda$ là một tập hyperbolic của $f^M$, và $f^M$ trên $\Lambda$ liên hợp với phép dịch hai phía trên hai ký hiệu.
:::

Birkhoff đã tìm được các quỹ đạo tuần hoàn tích tụ về một điểm đồng luân hoành. Smale thấy móng ngựa đứng sau chúng và chứng minh định lý [@smale1965]. Các bài giảng của Moser cho một chứng minh bằng các dãy [@moser1973], và một chứng minh khác có trong [@katok1995, Chapter 6]. Ta chứng minh định lý trong một mô hình, trong đó $f$ tuyến tính gần $p$ và chuyến đi xa $p$ của $q$ là một phép tịnh tiến. Chứng minh tổng quát đi theo cùng hình ảnh đó, với bổ đề lambda và các nón thay cho các công thức chính xác.

*Mô hình.* Cho $\kappa \ge 2$ và $0 < \delta < \frac13$, và cho $f$ là một vi phôi của mặt phẳng với $f(x, y) = (\kappa x, y / \kappa)$ trên dải $\{ \lvert x \rvert \le (1 + \delta)/\kappa, \ \lvert y \rvert \le 1 + \delta \}$. Vậy $p = 0$ là một điểm yên ngựa, với các trục là các đa tạp địa phương. Giả sử với một $N \ge 1$ nào đó
$$ f^N(x, y) = (x - 1, \ y + 1) \qquad \text{on } B_u = [1 - \delta, 1 + \delta] \times [-\delta, \delta] . $$ {#eq:hors-excursion}
Khi đó $q_u = (1, 0) \in W^u(p)$ được $f^N$ biến thành $q_s = (0, 1) \in W^s(p)$, nên $q_s$ là một điểm đồng luân. Ảnh của trục nằm ngang gần $q_u$ là nằm ngang gần $q_s$, và cắt hoành trục thẳng đứng $W^s$ ở đó. @fig:hors-homoclinic (a) cho thấy hình ảnh với $\kappa = 3$, $\delta = 0.2$ và $N = 1$.

::: figure fig:hors-homoclinic {fig=n10-hors-homoclinic panels=2 width=1.0}
Mô hình của định lý Smale và Birkhoff, với $\kappa = 3$, $\delta = 0.2$, $n = 2$ và $N = 1$. (a) Hộp $U = [-\delta, 1 + \delta]^2$, điểm yên ngựa $0$ với trục không ổn định và trục ổn định của nó, các điểm đồng luân $q_u$ và $q_s$, hộp $B_u$ và ảnh $B_s = f^N(B_u)$ của nó, và dải $D$. (b) Dải $D$ phóng to, với các dải mỏng $D_0$ và $D_1$ và các ảnh của chúng qua $F = f^3$, cắt $D$ theo chiều kia.
:::

Chọn $n \ge 1$ với $\kappa^{-n} (1 + \delta) \le \delta$, đặt $M = n + N$, và đặt $D = [-\delta, \delta] \times [-\delta, 1 + \delta]$, một dải dọc theo trục ổn định chứa $q_s$. Đặt
$$ D_0 = \{ (x, y) \in D : \lvert x \rvert \le \delta \kappa^{-M} \} , \qquad D_1 = \{ (x, y) \in D : x \in \kappa^{-n} [1 - \delta, 1 + \delta] \} . $$
Hai dải rời nhau, và $D_1$ nằm trong $D$ vì $\kappa^{-n}(1 + \delta) \le \delta$. Một điểm của $D_0$ ở lại trong dải tuyến tính trong $M$ bước, nên $f^M(x, y) = (\kappa^M x, \kappa^{-M} y)$ trên $D_0$. Một điểm của $D_1$ ở lại trong dải tuyến tính trong $n$ bước và rơi vào $B_u$, vì $\kappa^{-n}(1 + \delta) \le \delta$; sau đó chuyến đi đưa nó trở lại gần $q_s$. Vậy
$$ F = f^M = \begin{cases} (\kappa^M x, \ \kappa^{-M} y) & \text{on } D_0 , \\ (\kappa^n x - 1, \ \kappa^{-n} y + 1) & \text{on } D_1 . \end{cases} $$ {#eq:hors-model-map}
Mỗi nhánh là afin, giãn $x$ và co $y$, và biến dải của nó lên một dải nằm ngang của $D$:
$$ F(D_0) = [-\delta, \delta] \times \kappa^{-M} [-\delta, 1 + \delta] , \qquad F(D_1) = [-\delta, \delta] \times \big( 1 + \kappa^{-n} [-\delta, 1 + \delta] \big) . $$
@fig:hors-homoclinic (b) cho thấy bốn hình chữ nhật nơi $D_0 \cup D_1$ gặp $F(D_0) \cup F(D_1)$. Đây là móng ngựa của Mục 9.1 với các tỉ số khác.

*Chứng minh @thm:hors-smale-birkhoff trong mô hình.* Tọa độ thứ nhất qua $F$ là ánh xạ $X$ với hai nhánh $x \mapsto \kappa^M x$ và $x \mapsto \kappa^n x - 1$. Chúng được định nghĩa trên hai khoảng con rời nhau của $I = [-\delta, \delta]$, và mỗi nhánh biến khoảng của nó lên $I$ bằng một ánh xạ afin giãn. Tọa độ thứ hai qua $F^{-1}$ là ánh xạ $Y$ với các nhánh $y \mapsto \kappa^M y$ và $y \mapsto \kappa^n (y - 1)$ trên hai khoảng con rời nhau của $J = [-\delta, 1 + \delta]$, mỗi khoảng được biến lên $J$. Chứng minh của @lem:hors-tent-itinerary chỉ dùng các tính chất này của $T$. Vậy các điểm của $I$ có $X$-quỹ đạo ở lại trong miền xác định tạo thành một tập Cantor $C_X$, và hành trình là một phép đồng phôi từ $C_X$ lên $\Sigma_2$. Điều tương tự đúng cho $Y$ và một tập Cantor $C_Y$. Như trong @prop:hors-product-cantor và @thm:hors-horseshoe-conjugacy, các điểm có $F$-quỹ đạo ở lại trong $D_0 \cup D_1$ tạo thành $\Lambda = C_X \times C_Y$, và mã là một phép liên hợp từ $F$ trên $\Lambda$ tới phép dịch hai phía. Đạo hàm của $F$ là ma trận đường chéo, với các phần tử $\kappa^M$ và $\kappa^{-M}$ trên $D_0$ và $\kappa^n$ và $\kappa^{-n}$ trên $D_1$, nên $\Lambda$ là hyperbolic đối với $F$. Còn phải thấy rằng quỹ đạo của $\Lambda$ qua $f$ ở lại gần vòng lặp. Bên ngoài các hộp $f^j(B_u)$ với $0 < j < N$, là các hộp co lại về các điểm $f^j(q_u)$ khi $\delta \to 0$, một điểm của quỹ đạo này có dạng $(\kappa^k x_0, \kappa^{-k} y_0)$ với $(x_0, y_0) \in \Lambda$ và $0 \le k \le M$. Ở đây $y_0$ nằm trong phạm vi $\delta$ của $0$ hoặc của $1$. Kiểm tra các trường hợp cho thấy một điểm như vậy nằm trong phạm vi $\delta + 2\kappa^{-n/2}$ theo chuẩn max của $p$, của một điểm $f^{k-n}(q_u) = (\kappa^{k-n}, 0)$ hoặc của một điểm $f^k(q_s) = (0, \kappa^{-k})$. Với $\delta$ nhỏ và $n$ lớn quỹ đạo nằm trong $V$. $\square$

Với $\kappa = 3$, $\delta = 0.2$, $n = 2$ và $N = 1$, điểm bất động của $F$ trong $D_1$ là nghiệm của $9x - 1 = x$ và $\frac19 y + 1 = y$, nên nó là $(\frac18, \frac98)$. Quỹ đạo của nó qua $f$ là
$$ \big( \tfrac18, \tfrac98 \big) \mapsto \big( \tfrac38, \tfrac38 \big) \mapsto \big( \tfrac98, \tfrac18 \big) \mapsto \big( \tfrac18, \tfrac98 \big) , $$
một quỹ đạo tuần hoàn của $f$ có chu kỳ $3$ chạy một lần dọc theo vòng đồng luân. Mã $0^k 1$ cho các quỹ đạo chờ $kM$ bước gần điểm yên ngựa trước mỗi chuyến đi vòng quanh vòng lặp. Đây là các quỹ đạo tuần hoàn mà Birkhoff đã tìm được gần một quỹ đạo đồng luân.

## Phương trình Duffing

Với phương trình Duffing có ngoại lực và tắt dần của @ex:stm-duffing với $\omega = 1$, định lý Melnikov (@thm:stm-melnikov) cho các điểm đồng luân hoành của ánh xạ Poincaré với mọi $\varepsilon \ne 0$ nhỏ khi $\gamma / \delta > 0.7530$, theo @eq:stm-duffing-threshold. Theo @thm:hors-smale-birkhoff, khi đó một bước lặp của ánh xạ Poincaré có một móng ngựa. Vậy bộ dao động có các nghiệm tuần hoàn với vô hạn chu kỳ, tất cả là bội của chu kỳ của ngoại lực. Với mỗi dãy hai phía gồm các số không và số một, nó có một nghiệm chờ gần điểm yên ngựa hoặc đi một chuyến vòng quanh vòng đồng luân, theo thứ tự mà dãy quy định. Móng ngựa không phải là một tập hút, nên một nghiệm điển hình vẫn có thể dừng lại trên một chuyển động tuần hoàn sau một giai đoạn chuyển tiếp dài và bất thường.

Hành vi như vậy được gặp lần đầu trong phương trình van der Pol có ngoại lực. Cartwright và Littlewood tìm được các nghiệm tuần hoàn có hai chu kỳ rất khác nhau tồn tại cạnh nhau [@cartwright1945]. Levinson đơn giản hóa phương trình thành một phương trình tuyến tính từng khúc và tìm được vô hạn nghiệm tuần hoàn được mã hóa bằng các dãy ký hiệu [@levinson1949], và móng ngựa ra đời từ việc Smale đọc bài báo của ông.

::: check chk:hors-smale-birkhoff
1. Trong mô hình với $\kappa = 3$, $\delta = 0.2$, $n = 2$ và $N = 1$, tính $D_0$, $D_1$, $F(D_0)$ và $F(D_1)$.
2. Tìm điểm bất động của $F$ trong $D_0$. Nó là quỹ đạo nào của $f$?
3. Với $\kappa = 2$ và $\delta = 0.2$, $n$ nhỏ nhất với $\kappa^{-n}(1 + \delta) \le \delta$ là bao nhiêu?
:::
