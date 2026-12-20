---
title: "Các điểm có cấp hữu hạn"
source: content/T4-elliptic-curves/03-torsion/01-tors-points.md
source_hash: "68e4dece"
translator: agent
reviewed_by: ""
---

Mỗi điểm của một đường cong eliptic sinh ra một nhóm con cyclic của $E(K)$. Khi nhóm con đó hữu hạn, điểm ấy là một điểm xoắn. Mục này đặt tên cho các điểm này và tìm các điểm cấp 2 và cấp 3.

## Điểm xoắn

::: definition def:tors-torsion-point (Điểm xoắn)
Cho $E$ là một đường cong eliptic trên một trường $K$ (@def:glaw-elliptic-curve). Một điểm $P \in E(K)$ là một **điểm xoắn** khi $nP = O$ với một số nguyên $n \geq 1$ nào đó. Số $n$ nhỏ nhất như vậy là [[order-of-element|cấp]] của $P$. Các điểm xoắn tạo thành nhóm con xoắn $E(K)_{\mathrm{tors}}$ của $E(K)$ (@def:fab-torsion). Với $n \geq 1$, nhóm $E[n]$ là tập các điểm $P$ với $nP = O$ và có tọa độ trong một bao đóng đại số $\overline{K}$.
:::

Một điểm xoắn cũng được gọi là một điểm có cấp hữu hạn. Với $K = \mathbb{Q}$, nhóm $E[n]$ nằm trong $E(\overline{\mathbb{Q}})$, và $E(\mathbb{Q})_{\mathrm{tors}}$ là hợp của các nhóm $E[n] \cap E(\mathbb{Q})$.

Trên $y^2 = x^3 + 1$, sáu điểm của @prop:glaw-e1-z6 là các điểm xoắn, với cấp 1, 6, 3, 2, 3, 6 cho $O$, $P$, $2P$, $3P$, $4P$, $5P$. @sec:tors-nagell-lutz chỉ ra rằng $E(\mathbb{Q})$ không có điểm xoắn nào khác. Trên $y^2 = x^3 - 2$, điểm $(3, 5)$ không phải là một điểm xoắn, như @exr:tors-x3-minus-2 chỉ ra.

Chương 4 chứng minh rằng $E(\mathbb{Q})$ hữu hạn sinh, nên nhóm con xoắn của nó hữu hạn theo @thm:fab-structure. Chương này không cần định lý đó. Định lý Nagell-Lutz cho tính hữu hạn một cách trực tiếp, với một danh sách tường minh các ứng viên.

## Các điểm cấp 2

Từ đây trở đi, một dạng rút gọn là $y^2 = f(x)$ với $f(x) = x^3 + ax + b$, trên một trường $K$ có $2 \neq 0$. Biệt thức của nó là $\Delta = -16(4a^3 + 27b^2)$, bằng 16 lần biệt thức của $f$. Vậy $\Delta \neq 0$ đúng khi $f$ có ba nghiệm phân biệt trong $\overline{K}$.

::: proposition prop:tors-order-two (Các điểm cấp 2)
Cho $E : y^2 = f(x)$ là một dạng rút gọn trên một trường $K$ có $2 \neq 0$ và $\Delta \neq 0$. Một điểm $P = (x, y) \in E(K)$ có cấp 2 khi và chỉ khi $y = 0$ và $f(x) = 0$. Nhóm $E[2]$ có bốn phần tử và đẳng cấu với $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$. Nhóm $E(K)[2] = E[2] \cap E(K)$ có 1, 2 hoặc 4 phần tử, tùy theo $f$ có 0, 1 hay 3 nghiệm trong $K$.
:::

::: proof
Trên dạng rút gọn, $-(x, y) = (x, -y)$. Một điểm $P \neq O$ có cấp 2 khi $P = -P$, tức là $y = -y$. Vì $2 \neq 0$, điều này nghĩa là $y = 0$, và khi đó $f(x) = 0$.

Trên $\overline{K}$, đa thức bậc ba $f$ có ba nghiệm phân biệt $e_1$, $e_2$, $e_3$, nên $E[2] = \{O, (e_1, 0), (e_2, 0), (e_3, 0)\}$. Một nhóm cấp 4 trong đó mọi phần tử $P$ đều có $2P = O$ thì không cyclic, nên nó là $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$. Cuối cùng, $f$ không thể có đúng hai nghiệm trong $K$, vì tổng của ba nghiệm là $0 \in K$.
:::

Trên $y^2 = x^3 - x$, cả ba nghiệm $0$, $1$, $-1$ đều hữu tỉ, nên $E(\mathbb{Q})[2]$ có bốn phần tử. Trên $y^2 = x^3 + 1$, chỉ có nghiệm $-1$ là hữu tỉ, và $E(\mathbb{Q})[2] = \{O, (-1, 0)\}$ (@fig:tors-order-two-three). Hai điểm còn lại của $E[2]$ có $x = (1 \pm \sqrt{-3})/2$.

::: figure fig:tors-order-two-three {fig=t4-tors-order-two-three width=0.95}
Bên trái: ba điểm cấp 2 trên $y^2 = x^3 - x$, nơi tiếp tuyến thẳng đứng. Bên phải: hai điểm cấp 3 trên $y^2 = x^3 + 1$, các điểm uốn $(0, \pm 1)$, nơi tiếp tuyến cắt đường cong ba lần.
:::

## Các điểm cấp 3

Một điểm cấp 2 có tiếp tuyến thẳng đứng. Một điểm cấp 3 có tiếp tuyến tiếp xúc với đường cong đến cấp ba, theo mệnh đề tiếp theo. Mệnh đề này cũng xuất hiện trong @exr:glaw-flex-order-three.

::: proposition prop:tors-order-three-flex (Các điểm cấp 3 là các điểm uốn)
Cho $E$ là một đường cong eliptic trên một trường $K$ và $P \in E(K)$ với $P \neq O$. Khi đó $3P = O$ khi và chỉ khi $P$ là một điểm uốn của $E$ (@def:cubc-flex). Nếu $2 \neq 0$ trong $K$ và $E$ là dạng rút gọn $y^2 = x^3 + ax + b$, thì $P = (x, y)$ có cấp 3 đúng khi $\psi_3(x) = 0$, trong đó
$$ \psi_3(x) = 3x^4 + 6ax^2 + 12bx - a^2 . $$ {#eq:tors-psi3}
:::

::: proof
Gọi $T$ là tiếp tuyến tại $P$, và $P * P$ là điểm thứ ba của nó. Theo @exr:glaw-collinear-sum, $P * P = -2P$. Vậy $3P = O$ nghĩa là $2P = -P$, tức là $P * P = P$. Điều đó nói rằng $T$ cắt $E$ tại $P$ với bội 3, tức là $P$ là một điểm uốn.

Bây giờ xét dạng rút gọn. Công thức tiếp tuyến của @eq:glaw-short-add, với hệ số góc $\lambda = (3x^2 + a)/(2y)$, cho, khi $y \neq 0$,
$$ x(2P) = \lambda^2 - 2x = \frac{x^4 - 2ax^2 - 8bx + a^2}{4y^2} . $$ {#eq:tors-double-x}
Cho $P$ có cấp 3. Khi đó $y \neq 0$, vì $P$ không có cấp 2, và $2P = -P$ cho $x(2P) = x$. Với $y^2 = x^3 + ax + b$, điều này trở thành $x^4 - 2ax^2 - 8bx + a^2 = 4x(x^3 + ax + b)$, tức là $-\psi_3(x) = 0$.

Ngược lại, cho $\psi_3(x) = 0$. Khai triển trực tiếp cho $\psi_3 = 2ff'' - f'^2$. Nếu $y = 0$ thì $f(x) = 0$ và $\psi_3(x) = -f'(x)^2 \neq 0$, vì các nghiệm của $f$ là nghiệm đơn. Vậy $y \neq 0$, và phép tính ở trên cho $x(2P) = x$. Khi đó $2P = \pm P$, và $2P = P$ sẽ cho $P = O$. Vậy $2P = -P$ và $3P = O$.
:::

Trên $y^2 = x^3 + 1$, $\psi_3 = 3x^4 + 12x = 3x(x^3 + 4)$. Nghiệm $x = 0$ cho hai điểm $(0, \pm 1)$ cấp 3. Ba nghiệm còn lại có $x^3 = -4$ và $y^2 = -3$, nên sáu điểm của chúng không thực. Tổng cộng, $E[3]$ có $2 + 6 = 8$ điểm ngoài $O$, và $E(\mathbb{Q})[3] = \{O, (0, 1), (0, -1)\}$.

Con số $9 = 3^2$ không phải là ngẫu nhiên. Mục tiếp theo chỉ ra rằng $E[n]$ có $n^2$ điểm trên $\mathbb{C}$, và $\psi_3$ là đa thức đầu tiên của một họ các đa thức $\psi_n$ tìm ra chúng.

::: check chk:tors-points
1. Cấp của $(-1, 0)$ trên $y^2 = x^3 + 1$ là bao nhiêu?
2. $y^2 = x^3 - 2$ có bao nhiêu điểm cấp 2 trên $\mathbb{Q}$, và bao nhiêu trên $\mathbb{R}$?
3. Hãy tính $\psi_3$ cho $y^2 = x^3 - x$.
:::
