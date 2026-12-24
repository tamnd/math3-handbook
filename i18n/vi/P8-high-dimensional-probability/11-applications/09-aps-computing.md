---
title: "Tính toán"
source: content/P8-high-dimensional-probability/11-applications/09-aps-computing.md
source_hash: "960b72c2"
translator: agent
reviewed_by: ""
---

Quy hoạch @eq:aps-program trở thành một quy hoạch tuyến tính sau một phép đổi biến, và mọi chương trình giải quy hoạch tuyến tính đều xử lý được quy hoạch này. Với $n$ lớn, một phép lặp ngắn là đủ. Phép lặp này dùng hai ánh xạ dễ tính. Ánh xạ thứ nhất làm cho mỗi tọa độ nhỏ đi,
$$ S(z)_i = \operatorname{sgn}(z_i) \, ( \lvert z_i \rvert - 1 )_+ , $$ {#eq:aps-soft}
và ánh xạ thứ hai là phép chiếu trực giao lên tập nghiệm của $Az = b$. Nếu $A$ có hạng $m$ thì phép chiếu này là $P(v) = v - A^{\mathsf T} (AA^{\mathsf T})^{-1} (Av - b)$. Phép lặp này là phương pháp tách của Douglas và Rachford [@douglasrachford1956; @lionsmercier1979].

::: algorithm alg:aps-l1 (Chuẩn $\ell^1$ nhỏ nhất)
1. cho trước một ma trận $A$ kích thước $m \times n$ có hạng $m$, một vectơ $b$ và một số $\eta > 0$
2. đặt $z = 0$
3. lặp lại
4. | đặt $x = S(z)$
5. | đặt $y = P(2x - z)$
6. | nếu $\lvert y - x \rvert \le \eta$, trả về $y$
7. | thay $z$ bằng $z + y - x$
:::

Điểm $x$ có nhiều tọa độ bằng $0$ trong hầu hết các bước, và $y$ thỏa mãn $Ay = b$. Khi hai điểm này trùng nhau, điểm chung là một nghiệm của quy hoạch. Cận sau đây phát biểu khẳng định đó với một sai số, nên quy tắc dừng là an toàn.

::: proposition prop:aps-stopping (Quy tắc dừng) {lean="none: không có trong Mathlib"}
Cho $x$ và $y$ là các điểm của một bước của @alg:aps-l1, và cho $d = \lvert y - x \rvert$. Với mỗi $u$ có $Au = b$, ta có
$$ \lVert y \rVert_1 \le \lVert u \rVert_1 + d \, \big( 2 \sqrt n + \lvert u - y \rvert \big) . $$ {#eq:aps-stopping}
:::

::: proof
Đặt $v = z - x$. Theo @eq:aps-soft, ta có $\lvert v_i \rvert \le 1$ với mọi $i$, và $v_i = \operatorname{sgn} x_i$ nếu $x_i \ne 0$. Vậy $\langle v, x \rangle = \lVert x \rVert_1$ và $\langle v, u \rangle \le \lVert u \rVert_1$. Vì $2x - z = x - v$, vectơ $y - (x - v)$ trực giao với $\ker A$, và $\ker A$ chứa $u - y$. Do đó $\langle v, u - y \rangle = \langle x - y, u - y \rangle \ge - d \lvert u - y \rvert$, và
$$ \lVert u \rVert_1 \ge \langle v, x \rangle + \langle v, y - x \rangle + \langle v, u - y \rangle \ge \lVert x \rVert_1 - d \sqrt n - d \lvert u - y \rvert . $$
Cuối cùng, $\lVert x \rVert_1 \ge \lVert y \rVert_1 - d \sqrt n$.
:::

Việc $\lvert y - x \rvert$ dần đến $0$ là một định lý của Lions và Mercier cho phương pháp này, và ta dùng định lý đó mà không chứng minh [@lionsmercier1979]. Ngưỡng $1$ trong @eq:aps-soft hợp với các vectơ có tọa độ cỡ $1$. Với dữ liệu khác, trước hết ta chia $b$ cho một số.

Trong chương trình, các hàng của $A$ trước hết được trực chuẩn hóa, và việc này không làm thay đổi các nghiệm. Một vectơ ngẫu nhiên $x$ có $s$ vị trí ngẫu nhiên với các giá trị $N(0, 1)$. Ma trận $A$ là Gauss và được chọn mới cho mỗi $x$. Lần chạy là thành công nếu khoảng cách từ điểm $y$ cuối cùng đến vectơ này không vượt quá $0.001$ lần độ dài của vectơ. Ở đây $\eta = 10^{-5}$. Với $n = 1000$, $s = 10$ và $m = 160$, cả mười vectơ của phép thử đều được tìm thấy, chín vectơ trong số đó sau chưa đến $600$ bước và một vectơ sau $2103$ bước. Bảng sau có $n = 200$ và $s = 10$, với $50$ vectơ cho mỗi $m$ và nhiều nhất $1000$ bước.

| $m$ | $20$ | $30$ | $40$ | $50$ | $60$ | $70$ |
| --- | --- | --- | --- | --- | --- | --- |
| số lần thành công | $0$ | $2$ | $26$ | $46$ | $50$ | $50$ |

Cận @eq:aps-descent-width ở đây là $72.4$, và số $\tau$ tốt nhất cho $40.8$. Với các ma trận nhỏ, một phép kiểm tra so sánh thuật toán với một phép tìm kiếm đầy đủ. Một quy hoạch tuyến tính có một nghiệm với nhiều nhất $m$ tọa độ khác $0$, nên với $m = 3$ và $n = 7$, chỉ cần giải $\binom73 = 35$ hệ.

Việc ước lượng ma trận hiệp phương sai không cần phép lặp nào, trừ khi tính chuẩn của $\Sigma_N - \Sigma$, và chương trình tìm chuẩn này bằng phương pháp lũy thừa. Với vectơ Gauss trong $\mathbb{R}^{100}$, các mẫu gồm $100$, $1000$ và $10000$ điểm cho các sai số $3.11$, $0.68$ và $0.20$.

::: check chk:aps-computing
1. Thuật toán làm gì khi $b = 0$?
2. Cho $n = 2$ và $A = (3, 1)$, $b = 3$. Hãy thực hiện bước đầu tiên từ $z = 0$.
3. Thuật toán dừng với $y$ ở xa vectơ $x$ của thí nghiệm. Đây có phải là lỗi của thuật toán không?
:::
