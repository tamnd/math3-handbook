---
title: Đa tạp tâm
source: content/N10-dynamical-systems/03-stable-manifolds/07-stm-center.md
source_hash: "34948e6b"
translator: agent
reviewed_by: ""
---

Khi đạo hàm tại một điểm cân bằng có giá trị riêng trên trục ảo, phần tuyến tính không còn quyết định điều gì xảy ra: $x' = -x^3$ và $x' = x^3$ có cùng phần tuyến tính $0$, và hành xử ngược nhau. Đa tạp ổn định và đa tạp không ổn định vẫn tồn tại, nhưng chúng bỏ sót các hướng quan trọng. Các hướng này tạo thành một đa tạp bất biến thứ ba, trên đó các số hạng phi tuyến quyết định, và hệ có thể được quy về đa tạp đó. Chương 5 dùng phép quy này để nghiên cứu rẽ nhánh.

## Định lý

Cho $0$ là một điểm cân bằng của $x' = f(x)$, sau một phép tịnh tiến, với $f$ thuộc lớp $C^k$, $1 \le k < \infty$. Viết $f(x) = Bx + g(x)$ với $B = Df(0)$, sao cho $g(0) = 0$ và $Dg(0) = 0$. Cho $E^s$, $E^c$ và $E^u$ là tổng các không gian riêng suy rộng của $B$ ứng với các giá trị riêng có phần thực âm, bằng không và dương. Chúng bất biến dưới $B$, và $\mathbb{R}^n = E^s \oplus E^c \oplus E^u$. Không gian con $E^c$ là *không gian con tâm*. Các chỉ số dưới $c$ và $su$ chỉ các phần của vectơ và của $B$ trong $E^c$ và trong $E^s \oplus E^u$.

::: definition def:stm-center-manifold (Đa tạp tâm)
Một **đa tạp tâm** của $0$ là một đa tạp $C^1$ $M$ qua $0$, tiếp xúc với $E^c$ tại $0$, và bất biến địa phương. Điều này có nghĩa là có một lân cận $U$ của $0$ sao cho một nghiệm xuất phát trên $M \cap U$ ở lại trên $M$, theo cả chiều thuận và chiều ngược của thời gian, chừng nào nó còn ở trong $U$.
:::

::: theorem thm:stm-center-manifold (Định lý đa tạp tâm)
Trong bối cảnh này, $0$ có một đa tạp tâm thuộc lớp $C^k$, là đồ thị $\{ a + h(a) \}$ của một ánh xạ $C^k$ $h$ từ một lân cận của $0$ trong $E^c$ vào $E^s \oplus E^u$ với $h(0) = 0$ và $Dh(0) = 0$. Nếu $E^u = 0$, phép quy sau đây đúng. Nếu $0$ ổn định, ổn định tiệm cận hoặc không ổn định đối với phương trình thu gọn
$$ a' = B_c \, a + g_c\big( a + h(a) \big) $$ {#eq:stm-reduced}
trên $E^c$, thì $0$ ổn định, ổn định tiệm cận hoặc không ổn định đối với $x' = f(x)$.
:::

Ta không chứng minh định lý này; xem Kelley [@kelley1967] cho sự tồn tại và sách của Carr [@carr1981] cho phép quy. Chứng minh sự tồn tại là biến đổi đồ thị của @sec:stm-graph-transform, với các hướng tâm đóng vai trò của các hướng không ổn định, sau một phép cắt. Phép cắt là chỗ tính duy nhất bị mất, vì các phép cắt khác nhau có thể cho các đa tạp khác nhau. Định lý tương tự đúng cho ánh xạ, với các giá trị riêng có môđun $1$ thay cho các giá trị riêng trên trục ảo.

Để tìm $h$, thay $x = a + h(a)$ vào phương trình. Tính bất biến nói rằng vận tốc dọc theo đồ thị tiếp xúc với đồ thị:
$$ Dh(a) \, \big( B_c a + g_c(a + h(a)) \big) = B_{su} h(a) + g_{su}\big( a + h(a) \big) . $$ {#eq:stm-center-equation}
Ta giải nó bằng chuỗi lũy thừa.

::: example ex:stm-center-reduction (Một phép quy về đa tạp tâm)
Cho $x' = xy$, $y' = -y - x^2$. Gốc tọa độ là một điểm cân bằng với $B = \operatorname{diag}(0, -1)$, nên $E^c$ là trục $x$ và $E^s$ là trục $y$. Hệ không đổi dưới $x \mapsto -x$, nên ta thử một hàm chẵn $h(x) = c_2 x^2 + c_4 x^4 + O(x^6)$. Khi đó @eq:stm-center-equation trở thành $h'(x) \, x h(x) = -h(x) - x^2$, tức là
$$ (2c_2 x + 4c_4 x^3)(c_2 x^3 + c_4 x^5) = -(c_2 + 1) x^2 - c_4 x^4 + O(x^6) . $$
Hệ số của $x^2$ cho $c_2 = -1$, và hệ số của $x^4$ cho $2c_2^2 = -c_4$, nên $c_4 = -2$ và $h(x) = -x^2 - 2x^4 + O(x^6)$. Phương trình thu gọn là
$$ x' = x \, h(x) = -x^3 - 2x^5 + O(x^7) , $$
và $0$ ổn định tiệm cận đối với nó. Theo @thm:stm-center-manifold, gốc tọa độ ổn định tiệm cận, mặc dù tuyến tính hóa của nó có giá trị riêng $0$. Các nghiệm gần đó trước hết rơi xuống đa tạp tâm với tốc độ $e^{-t}$, rồi bò dọc theo nó về $0$ như $x \approx 1/\sqrt{2t}$ (@fig:stm-center).
:::

::: figure fig:stm-center {fig=n10-stm-center width=0.62}
Các nghiệm của $x' = xy$, $y' = -y - x^2$ gần gốc tọa độ. Chúng nhanh chóng rơi xuống đa tạp tâm $y = h(x) \approx -x^2 - 2x^4$ (màu nhấn) rồi di chuyển chậm dọc theo nó vào gốc tọa độ. Các chấm đánh dấu các nghiệm tại các thời điểm $t = 0, 1, 2, 4, 8, 16, 32$.
:::

## Đa tạp tâm không nhất thiết duy nhất

::: proposition prop:stm-center-nonunique (Nhiều đa tạp tâm)
Với hệ $x' = x^2$, $y' = -y$ và mọi $c \in \mathbb{R}$, đường cong
$$ M_c = \{ (x, c \, e^{1/x}) : x < 0 \} \cup \{ (x, 0) : x \ge 0 \} $$
là một đa tạp tâm $C^\infty$ của gốc tọa độ.
:::

::: proof
Các giá trị riêng tại $0$ là $0$ và $-1$, với $E^c$ là trục $x$. Hàm $k(x) = c e^{1/x}$ với $x < 0$ và $k(0) = 0$ thuộc lớp $C^\infty$ trên $(-\infty, 0]$ với mọi đạo hàm bằng $0$ tại $0$, vì mỗi đạo hàm của $e^{1/x}$ là một đa thức theo $1/x$ nhân với $e^{1/x}$, và tích này dần tới $0$ khi $x \to 0^-$. Vậy $M_c$ là đồ thị của một hàm $C^\infty$ trên $\mathbb{R}$, tiếp xúc với trục $x$ tại $0$. Trên $x < 0$, dọc theo một nghiệm, $\frac{d}{dt} \big( c e^{1/x} \big) = -\frac{x'}{x^2} c e^{1/x} = -c e^{1/x}$, và đây là $y'$ với $y = c e^{1/x}$, nên các nghiệm xuất phát trên $M_c$ với $x < 0$ ở lại trên nó; $x$ của chúng tăng tới $0$. Nửa đường thẳng $y = 0$, $x \ge 0$, cũng bất biến.
:::

Mọi đa tạp $M_c$ trùng nhau khi $x \ge 0$, nơi các nghiệm rời xa $0$ theo hướng tâm. Ở phía $x < 0$, nơi chúng tiến tới $0$ chậm đến mức hướng ổn định có đủ thời gian kéo mọi nghiệm gần đó vào, có một đa tạp cho mỗi $c$. Tính không duy nhất không gây hại cho phép quy: mọi đa tạp tâm cho cùng một phương trình thu gọn tới mọi cấp trong chuỗi lũy thừa, ở đây là $x' = x^2$. Một đa tạp tâm của một hệ $C^\infty$ cũng không nhất thiết thuộc lớp $C^\infty$; với mỗi $k$ nó thuộc lớp $C^k$ trên một lân cận có thể co lại khi $k$ tăng [@carr1981].

::: check chk:stm-center
1. Tìm không gian con tâm của điểm cân bằng $0$ của $x' = -x + y^2$, $y' = y^3$, và số hạng đầu tiên của một đa tạp tâm.
2. Trong @prop:stm-center-nonunique, vì sao ở phía $x > 0$ không có đa tạp tâm nào khác ngoài $y = 0$?
3. @thm:stm-center-manifold có quyết định được tính ổn định của $0$ với $x' = x^2$, $y' = -y$ không?
:::
