---
title: Khoảng cách là một tập các cấu xạ
source: content/F14-monoidal-categories/07-enriched-categories/01-enrc-opening.md
source_hash: "4efc824e"
translator: agent
reviewed_by: ""
---

Một thị trấn có bốn quảng trường $a$, $b$, $c$, $d$ và sáu đường một chiều. Bạn cần $2$ phút để đi từ $a$ đến $b$, $3$ phút từ $b$ đến $c$, $1$ phút từ $c$ đến $d$ và $5$ phút từ $d$ đến $a$. Còn hai đường nữa, đi từ $a$ đến $c$ trong $7$ phút và từ $c$ đến $a$ trong $9$ phút. Chuyến đi tốt nhất giữa hai quảng trường mất bao lâu, và các thời gian này tuân theo những quy tắc nào?

## Hai quy tắc

Không ai chọn con đường đi trực tiếp từ $a$ đến $c$: đường đi qua $b$ cần $2 + 3 = 5$ phút. Gọi $t(x, y)$ là thời gian của chuyến đi tốt nhất từ $x$ đến $y$. Khi đó $t(a, c) = 5$, và $t(c, a) = 1 + 5 = 6$ theo đường đi qua $d$. Đường về lâu hơn đường đi, nên $t$ không phải là một mêtric. Hai quy tắc vẫn đúng với mọi quảng trường:
$$ 0 \ge t(x, x) , \qquad t(y, z) + t(x, y) \ge t(x, z) . $$ {#eq:enrc-two-rules}
Quy tắc thứ nhất nói rằng bạn có thể ở yên tại chỗ mà không mất thời gian. Quy tắc thứ hai nói rằng một chuyến đi từ $x$ đến $y$ và một chuyến đi từ $y$ đến $z$ cho một chuyến đi từ $x$ đến $z$.

Bây giờ hãy xét một phạm trù $\mathcal{C}$. Với mọi vật, ta có hai ánh xạ giữa các tập hợp,
$$ 1 \to \operatorname{Hom}(x, x) , \qquad \operatorname{Hom}(y, z) \times \operatorname{Hom}(x, y) \to \operatorname{Hom}(x, z) . $$ {#eq:enrc-two-maps}
Ánh xạ thứ nhất chọn ra cấu xạ đồng nhất, và ánh xạ thứ hai là phép hợp thành. Hai công thức trên có cùng một hình dạng. Số $t(x, y)$ đóng vai của tập $\operatorname{Hom}(x, y)$, tổng đóng vai của tích, $0$ đóng vai của tập một điểm, và dấu $\ge$ đóng vai của một mũi tên. Đây là sự tương ứng trong @fig:enrc-two-readings.

## Một định nghĩa với hai giá trị

Sự tương ứng trở nên chính xác nếu ta xem các số là một phạm trù. Các vật của nó là các phần tử của $[0, \infty]$, với đúng một cấu xạ $u \to v$ nếu $u \ge v$ và không có cấu xạ nào trong trường hợp còn lại. Phép cộng biến nó thành một phạm trù monoidal với vật đơn vị $0$. Khi đó một bảng thời gian thỏa @eq:enrc-two-rules là một tập các vật cùng với các "vật hom" $t(x, y)$, một cấu xạ đồng nhất $0 \to t(x, x)$ và một phép hợp thành $t(y, z) + t(x, y) \to t(x, z)$.

Vậy phép hợp thành không cần các tập cấu xạ. Nó cần một phạm trù monoidal $\mathcal{V}$ chứa các vật hom. Điều này cho một *phạm trù làm giàu* trên $\mathcal{V}$. Năm 1973, Lawvere công bố cách đọc này của các không gian mêtric [@lawvere1973].

Một định lý về mọi phạm trù làm giàu là một định lý về các phạm trù và cũng là một định lý về các khoảng cách. Bổ đề Yoneda sẽ nói rằng ta biết một điểm của một không gian mêtric qua các khoảng cách từ nó đến mọi điểm.

Một lời cảnh báo: các mũi tên đi từ số lớn đến số nhỏ. Vì thế một tích các số trong phạm trù này là một cận trên đúng.

::: check chk:enrc-opening
1. Tìm $t(b, a)$ và $t(d, c)$ trong thị trấn.
2. Trong phạm trù $[0, \infty]$ với $u \to v$ khi $u \ge v$, vật nào có đúng một mũi tên từ mỗi vật đến nó?
:::
