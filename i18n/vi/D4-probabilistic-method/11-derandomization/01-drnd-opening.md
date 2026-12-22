---
title: "Từ một chứng minh tới một thuật toán"
source: content/D4-probabilistic-method/11-derandomization/01-drnd-opening.md
source_hash: "a687d9e1"
translator: agent
reviewed_by: ""
---

Mục này biến chứng minh bằng mômen bậc nhất của @prop:large-cut thành một thuật toán.

## Lát cắt ngẫu nhiên

Cho $G$ là một đồ thị với các đỉnh $v_1, \dots, v_n$ và $m$ cạnh. Đặt mỗi đỉnh vào phía 0 hoặc phía 1 bằng một đồng xu cân đối, một cách độc lập. Gọi $X$ là số cạnh có hai đầu nằm ở hai phía khác nhau, tức là kích thước của lát cắt. Một cạnh bị cắt với xác suất $1/2$, nên theo tính tuyến tính của kỳ vọng (@thm:linearity-expectation-finite)
$$ \mathbb{E} X = \frac{m}{2} . $$ {#eq:drnd-cut-mean-zero}
Vậy có một lát cắt với ít nhất $m/2$ cạnh (@prop:dp-first-moment). Chứng minh không nói đó là lát cắt nào, và việc xét hết $2^n$ lát cắt tốn thời gian mũ.

## Cố định một đỉnh

Gọi $s(v)$ là phía của $v$. Tách tổng định nghĩa $\mathbb{E} X$ theo phía của $v_1$. Mỗi phía có xác suất $1/2$, nên
$$ \mathbb{E} X = \tfrac12 \, \mathbb{E}[X \mid s(v_1) = 0] + \tfrac12 \, \mathbb{E}[X \mid s(v_1) = 1] . $$
Vậy với một trong hai phía, trung bình có điều kiện ít nhất là $m/2$. Ta cố định $v_1$ ở phía đó và tiếp tục với $v_2$, giữ điều kiện trên $v_1$. Ở mỗi bước, trung bình có điều kiện không giảm. Sau bước $n$ nó là kích thước của lát cắt, nên lát cắt có ít nhất $m/2$ cạnh.

Ở đây các trung bình có điều kiện dễ tính. Cố định các phía của $v_1, \dots, v_j$. Một cạnh có cả hai đầu nằm trong số các đỉnh này thì hoặc bị cắt hoặc không. Mọi cạnh khác vẫn bị cắt với xác suất $1/2$. Gọi $c_j$ là số cạnh bị cắt giữa các đỉnh đã đặt, và $e_j$ là số cạnh có cả hai đầu đã được đặt. Khi đó
$$ \mathbb{E}[X \mid s(v_1), \dots, s(v_j)] = c_j + \frac{m - e_j}{2} . $$ {#eq:drnd-cut-mean}

## Quy tắc

Bây giờ đặt $v_{j+1}$. Giả sử $a$ láng giềng đã đặt của nó nằm ở phía 0 và $b$ láng giềng nằm ở phía 1. Ở phía 1, đỉnh này thêm $a$ cạnh bị cắt, và ở phía 0 nó thêm $b$ cạnh; trong cả hai trường hợp $e_j$ tăng thêm $a + b$. Vậy theo @eq:drnd-cut-mean, trung bình có điều kiện thay đổi một lượng $\pm (a - b)/2$. Phía tốt hơn là phía đối diện với đa số các láng giềng đã đặt, và nó làm trung bình tăng thêm $\lvert a - b \rvert / 2$.

Vậy phương pháp cho một quy tắc tham lam không chứa xác suất nào: đặt mỗi đỉnh ở phía đối diện với phần lớn các láng giềng đã đặt của nó. Xác suất nằm trong chứng minh, không nằm trong thuật toán. Khác với phép tìm kiếm cục bộ của @exr:dp-cut-greedy, quy tắc này chỉ xét mỗi đỉnh một lần.

::: example ex:drnd-petersen (Đồ thị Petersen)
Đánh nhãn chu trình ngoài của đồ thị Petersen là $0, 1, 2, 3, 4$, và nối $i$ với đỉnh trong $i + 5$, còn các đỉnh trong tạo thành chu trình $5, 7, 9, 6, 8$. Khi hòa, đỉnh đi sang phía 0. Đỉnh 0 đi sang phía 0, và trung bình vẫn là $7.5$. Đỉnh 1 thấy 0 ở phía 0, nên nó đi sang phía 1, và trung bình tăng lên 8. Sau đó 2 và 3 luân phiên, với các trung bình $8.5$ và 9. Đỉnh 4 thấy 3 ở phía 1 và 0 ở phía 0, một trường hợp hòa, nên nó đi sang phía 0 và trung bình vẫn là 9. Các đỉnh trong theo sau, và đỉnh 9 thấy ba láng giềng 4, 6 và 7 của nó ở phía 0. Nó đi sang phía 1 và thêm $3/2$. @fig:drnd-opening cho thấy các trung bình $7.5, 7.5, 8, 8.5, 9, 9, 9.5, 10, 10, 10.5, 12$. Lát cắt có 12 cạnh, lớn nhất có thể đối với đồ thị này.
:::

Trên đồ thị Petersen, quy tắc tìm được một lát cắt tốt nhất là nhờ may mắn. Quy tắc bảo đảm $m/2$ và không hơn: trên một số đồ thị nó kết thúc gần $m/2$ trong khi có một lát cắt chứa mọi cạnh (@exr:drnd-greedy-bad).

## Bài toán lát cắt cực đại

**Bài toán lát cắt cực đại** đòi một lát cắt có nhiều cạnh nhất trong một đồ thị cho trước. Năm 1972, R. Karp chứng minh rằng dạng có trọng số trên cạnh của bài toán là NP-đầy đủ [@karp1972]. M. Garey, D. Johnson và L. Stockmeyer chứng minh điều tương tự cho câu hỏi “$G$ có một lát cắt với ít nhất $c$ cạnh hay không?” [@garey1976]. Lát cắt lớn nhất có nhiều nhất $m$ cạnh, nên quy tắc cho ít nhất một nửa kích thước lớn nhất: nó là một thuật toán xấp xỉ với tỉ số $1/2$.

Ý tưởng này dùng được cho mọi chứng minh bằng mômen bậc nhất mà các lựa chọn ngẫu nhiên của nó độc lập và các trung bình có điều kiện của nó tính được. @sec:drnd-conditional phát biểu phương pháp dưới dạng này.

::: check chk:drnd-opening
1. Dùng @eq:drnd-cut-mean để tính trung bình có điều kiện cho đường đi có các cạnh $v_1 v_2$, $v_2 v_3$ và $v_3 v_4$, sau khi $v_1$ và $v_2$ được đặt ở cùng một phía.
2. Chạy quy tắc trên tam giác $K_3$. Nó cắt bao nhiêu cạnh, và đó có phải là tốt nhất không?
3. Vì sao trung bình có điều kiện sau bước cuối cùng bằng kích thước của lát cắt?
:::
