---
title: "Một con số, hai nhóm"
source: content/A15-finite-group-theory/08-projective-special-linear/01-pslq-opening.md
source_hash: "cd7fbad2"
translator: agent
reviewed_by: ""
---

Lấy một ma trận $3 \times 3$ với các phần tử thuộc trường $\mathbb{F}_2 = \{0, 1\}$, và đòi hỏi định thức của nó khác 0. Cột thứ nhất có thể là vectơ bất kỳ trong 7 vectơ khác không. Cột thứ hai phải tránh 0 và cột thứ nhất, nên còn 6 vectơ. Cột thứ ba phải tránh bốn tổ hợp của hai cột đầu, nên còn 4 vectơ. Vậy nhóm $\mathrm{GL}_3(2)$ có $7 \cdot 6 \cdot 4 = 168$ phần tử.

Bây giờ lấy các ma trận $2 \times 2$ có định thức 1 trên trường $\mathbb{F}_7$. Có $(49 - 1)(49 - 7)/6 = 336$ ma trận như thế. Một ma trận $M$ tác động lên đường thẳng xạ ảnh $\{0, 1, \dots, 6, \infty\}$ bằng ánh xạ phân tuyến tính của @eq:prim-fractional, và $M$ với $-M$ cho cùng một ánh xạ. Vậy các ánh xạ này tạo thành một nhóm có $336/2 = 168$ phần tử. Ta gọi nhóm này là $\mathrm{PSL}_2(7)$.

Nhóm thứ nhất hoán vị 7 điểm và nhóm thứ hai hoán vị 8 điểm, xem @fig:pslq-opening. Bảy điểm là các vectơ khác không của $\mathbb{F}_2^3$, và các đường thẳng của mặt phẳng Fano là các tập $\{u, v, u + v\}$. Vậy nếu một hoán vị $g$ của các điểm biến các đường thẳng thành các đường thẳng, thì $g(u + v) = g(u) + g(v)$. Đặt $g(0) = 0$, ta được một ánh xạ tuyến tính, và nó thuộc $\mathrm{GL}_3(2)$.

Các ma trận của hai nhóm có cỡ khác nhau, trên hai trường có đặc số khác nhau. Việc hai cấp bằng nhau có phải là ngẫu nhiên không? Để thử lần đầu, ta có thể so sánh cấp của các phần tử.

::: example ex:pslq-gl3 (Cấp của các phần tử trong nhóm thứ nhất)
Cho $V = \mathbb{F}_2^3$ và $1 \ne g \in \mathrm{GL}_3(2)$. Ta đếm các phần tử cấp 2, cấp 4 rồi cấp 3, theo thứ tự này.

*Cấp 2.* Khi đó $(g - 1)^2 = g^2 - 1 = 0$, nên ảnh của $g - 1$ nằm trong hạt nhân của nó. Vì $\dim V = 3$, ảnh có số chiều 1. Vậy $g(v) = v + f(v)a$ với một vectơ $a \ne 0$ và một dạng tuyến tính $f \ne 0$ sao cho $f(a) = 0$. Có 7 dạng $f$, và mỗi hạt nhân có 3 vectơ khác không $a$. Ta được 21 phần tử.

*Cấp 4.* Nếu cấp của $g$ là một lũy thừa của 2, thì một lũy thừa nào đó của $N = g - 1$ bằng 0. Vì $\dim V = 3$, điều này có nghĩa là $N^3 = 0$, và $g^4 = 1 + N^4 = 1$. Cấp bằng 4 đúng khi $N^2 = g^2 - 1 \ne 0$. Nếu $N^2v \ne 0$, thì $v, Nv, N^2v$ là một cơ sở của $V$, và cơ sở này xác định $N$. Ngược lại, mỗi cơ sở trong 168 cơ sở đến từ một $N$ như thế. Các vectơ $v$ có $N^2v \ne 0$ là bốn vectơ nằm ngoài một mặt phẳng, nên mỗi $N$ thuộc về bốn cơ sở. Ta được $168/4 = 42$ phần tử.

*Cấp 3.* Vì $x^3 - 1 = (x - 1)(x^2 + x + 1)$, không gian $V$ là tổng trực tiếp của $L = \ker(g - 1)$ và $E = \ker(g^2 + g + 1)$. Nhóm $\langle g \rangle$ di chuyển các vectơ khác không của $E$ theo các quỹ đạo gồm ba vectơ, nên $3$ chia hết $\lvert E \rvert - 1$. Vì $g \ne 1$, ta có $E \ne 0$, và do đó $\dim E = 2$. Có $7 \cdot 4 = 28$ cặp gồm một đường thẳng $L$ và một mặt phẳng $E$ với $L \not\subset E$. Trên $E$ có hai phần tử cấp 3, vì $\mathrm{GL}_2(2) \cong S_3$. Ta được 56 phần tử. Một phần tử giao hoán với $g$ giữ nguyên $L$ và $E$, và nó giao hoán với $g$ trên $E$. Vậy nó là một lũy thừa của $g$. Do đó không có phần tử nào có cấp lớn hơn 3 và là một bội của 3.

*Phần còn lại.* Ta có $168 - 1 - 21 - 42 - 56 = 48$. Cho $g$ là một trong 48 phần tử này. Cấp của nó không phải là một lũy thừa của 2 và không chia hết cho 3, nên có một lũy thừa $h$ của $g$ có cấp 7. Phần tử $h$ hoán vị 7 vectơ khác không theo một chu trình. Các hoán vị giao hoán với một 7-chu trình là các lũy thừa của chu trình ấy, nên $g$ có cấp 7.

| cấp | 1 | 2 | 3 | 4 | 7 |
| --- | --- | --- | --- | --- | --- |
| số phần tử | 1 | 21 | 56 | 42 | 48 |
:::

Trong @ex:pslq-partition-seven, ta đếm các phần tử của $\mathrm{PSL}_2(7)$ theo một cách khác, và ta được đúng năm con số này. Thật ra hai nhóm đẳng cấu. Ta chứng minh nhiều hơn: mỗi nhóm đơn cấp 168 đẳng cấu với $\mathrm{PSL}_2(7)$, và $\mathrm{GL}_3(2)$ là nhóm đơn (@thm:pslq-168). Chứng minh không bắt đầu từ một đẳng cấu. Nó lấy một nhóm đơn cấp 168 chưa biết và tìm ra đường thẳng xạ ảnh trên $\mathbb{F}_7$ ở bên trong nhóm ấy.

Cả hai nhóm thuộc về một họ có hai tham số, là các nhóm $\mathrm{PSL}_n(q)$ gồm các ma trận $n \times n$ có định thức 1 trên trường có $q$ phần tử, sai khác các nhân tử vô hướng. Tất cả chúng là nhóm đơn, trừ hai ngoại lệ nhỏ. Chứng minh cần có sẵn nhiều phần tử dễ tính toán. Các phần tử này là các phép co dịch. Ta đã gặp chúng: đó là 21 phần tử $v \mapsto v + f(v)a$ cấp 2 ở trên.

::: check chk:pslq-opening
1. Đếm các ma trận $2 \times 2$ trên $\mathbb{F}_5$ có định thức 1. Chúng cho bao nhiêu ánh xạ của đường thẳng xạ ảnh trên $\mathbb{F}_5$?
2. Cho $g \in \mathrm{GL}_3(2)$ có cấp 7. Có bao nhiêu trong 48 phần tử cấp 7 là lũy thừa của $g$? Nhóm có bao nhiêu 7-nhóm con Sylow?
3. Phần tử $v \mapsto v + f(v)a$ cấp 2 giữ cố định những vectơ khác không nào?
:::
