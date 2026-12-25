---
title: "Điểm trơn và điểm kỳ dị"
label: sec:rlr-opening
source: content/A7-commutative-algebra/11-regular-local-rings/01-rlr-opening.md
source_hash: "f7268e36"
translator: agent
reviewed_by: ""
---

## Hai điểm của một đường cong

Cho $k$ là một trường và $B = k[x, y]/(y^2 - x^3)$, vành của đường cong lùi. Ta cũng viết $x$ và $y$ cho các lớp trong $B$. Các điểm $(0, 0)$ và $(1, 1)$ cho hai iđêan tối đại của $B$ và hai vành địa phương. Cả hai vành địa phương đều có chiều $1$. Ta đếm số phần tử sinh mà các iđêan tối đại của chúng cần.

*Tại $(1, 1)$.* Đặt $u = x - 1$ và $v = y - 1$. Iđêan tối đại là $\mathfrak{m} = (u, v)$, và phương trình $(1 + v)^2 = (1 + u)^3$ trở thành
$$ v(2 + v) = u(3 + 3u + u^2) . $$ {#eq:rlr-smooth-point}
Nếu $2 \ne 0$ trong $k$, thì $2 + v$ khả nghịch trong vành địa phương, vì giá trị của nó tại điểm này là $2$. Vậy $v$ là một bội của $u$, và $\mathfrak{m} = (u)$. Nếu $2 = 0$ trong $k$, thì $3 \ne 0$. Lúc này $3 + 3u + u^2$ khả nghịch, và $\mathfrak{m} = (v)$. Một phần tử sinh là đủ trong mọi đặc số.

*Tại $(0, 0)$.* Lúc này $\mathfrak{m} = (x, y)$, và phương trình $y^2 = x^3$ không có hạng tử tuyến tính. Iđêan $\mathfrak{m}^2$ sinh bởi $x^2$, $xy$ và $y^2$. Vậy phương trình không cho hệ thức nào giữa $x$ và $y$ theo modulo $\mathfrak{m}^2$, và mục tiếp theo biến điều này thành một chứng minh rằng $\mathfrak{m}$ cần hai phần tử sinh.

Vậy trong chiều $1$, iđêan tối đại có một phần tử sinh tại điểm trơn, và có hai phần tử sinh tại mũi nhọn. Theo @eq:hsam-embedding, số phần tử sinh không bao giờ nhỏ hơn chiều. Mũi nhọn hiện ra như một phần dôi ra.

## Đạo hàm bên trong vành

Tại $(1, 1)$, @eq:rlr-smooth-point nói rằng $2v \equiv 3u$ theo modulo $\mathfrak{m}^2$. Hãy so sánh với tiếp tuyến $2(y - 1) = 3(x - 1)$ trong @fig:rlr-opening. Việc chuyển sang $\mathfrak{m}/\mathfrak{m}^2$ bỏ đi mọi hạng tử cấp $2$ trở lên, như đạo hàm vẫn làm, và không cần giới hạn nào. Vì vậy phương pháp này dùng được trên mọi trường, và cả cho các vành số. Trong $\mathbb{Z}[\sqrt{-3}]$, iđêan nguyên tố $\mathfrak{p} = (2, 1 + \sqrt{-3})$ cần hai phần tử sinh trong vành địa phương của nó, mặc dù vành ấy có chiều $1$ (@exr:rlr-sqrt3). Tại iđêan nguyên tố này, $\mathbb{Z}[\sqrt{-3}]$ có một mũi nhọn, và $\mathbb{Z}[\omega]$ ở Chương 5 sửa mũi nhọn ấy.

Mọi vành trong chương này đều giao hoán. Một vành địa phương $(A, \mathfrak{m}, k)$ có iđêan tối đại $\mathfrak{m}$ và trường thặng dư $k = A/\mathfrak{m}$. Khi một vành chứa một trường $k$ và ta lấy vành địa phương tại một điểm có tọa độ trong $k$, trường thặng dư của nó lại là $k$.

::: check chk:rlr-opening
1. Phần tử nào trong $x - 4$ và $y - 8$ sinh ra iđêan tối đại của vành địa phương của $y^2 = x^3$ tại $(4, 8)$ trên $\mathbb{Q}$?
2. Vành địa phương của hai trục $xy = 0$ tại gốc tọa độ có chiều $1$. Iđêan tối đại của nó có vẻ cần bao nhiêu phần tử sinh?
3. Trong đặc số $3$, phần tử nào trong $x - 1$ và $y - 1$ sinh ra iđêan tối đại tại điểm $(1, 1)$ của đường cong lùi?
:::
