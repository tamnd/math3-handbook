---
title: "Đếm các mặt"
source: content/G26-convex-geometry/04-face-numbers/01-fltc-opening.md
source_hash: "d1fb224a"
translator: agent
reviewed_by: ""
---

## Năm khối và ba con số

Hãy đếm các đỉnh, các cạnh và các mặt phẳng bao quanh một khối. Gọi ba số này là $V$, $E$ và $F$. Với năm khối đều của không gian, các số đếm nằm trong bảng sau.

| Khối | $V$ | $E$ | $F$ | $V - E + F$ |
| --- | --- | --- | --- | --- |
| tứ diện | $4$ | $6$ | $4$ | $2$ |
| hình lập phương | $8$ | $12$ | $6$ | $2$ |
| khối bát diện | $6$ | $12$ | $8$ | $2$ |
| khối mười hai mặt | $20$ | $30$ | $12$ | $2$ |
| khối hai mươi mặt | $12$ | $30$ | $20$ | $2$ |

Cột cuối luôn bằng $2$. Hình lập phương $[-1, 1]^3$ cho thấy một lý do của quy luật này. Tám đỉnh của nó là các điểm $(\pm 1, \pm 1, \pm 1)$, và sáu mặt bên của nó là các tập $x_i = \pm 1$. Mỗi cạnh trong $12$ cạnh của nó được cho bởi một tọa độ tự do và một cách chọn dấu cho hai tọa độ kia, nên $E = 3 \cdot 4$.

Các đỉnh, các cạnh và các mặt bên của một đa diện lồi là các mặt có số chiều $0$, $1$ và $2$ của nó (@def:pltp-face). Trong chương này $P$ là một đa diện lồi, và ta đếm các mặt của nó ở mỗi số chiều.

::: definition def:fltc-f-vector (Số các mặt) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $P$ là một đa diện lồi có số chiều $d \ge 0$. Với $-1 \le i \le d$, gọi $f_i(P)$ là số các mặt có số chiều $i$ của $P$. **f-vectơ** của $P$ là $f(P) = (f_0(P), f_1(P), \dots, f_{d-1}(P))$.
:::

Mặt rỗng là mặt có số chiều $-1$ duy nhất, và $P$ là mặt có số chiều $d$ duy nhất (@prop:pltp-faces, phần 3). Vậy luôn có $f_{-1}(P) = 1$ và $f_d(P) = 1$, và f-vectơ bỏ hai số này ra. Một đa giác có $k$ đỉnh có $f = (k, k)$. Hình lập phương có $f = (8, 12, 6)$. Ta viết $f_i$ thay cho $f_i(P)$ khi chỉ có một đa diện lồi đang được xét.

## Số chiều bốn

Ta có thể đếm như vậy trong $\mathbb{R}^4$. Ba đa diện lồi sau là các ví dụ có ích nhất.

1. Đơn hình $\operatorname{conv}\{0, e_1, e_2, e_3, e_4\}$. Mỗi tập gồm $k + 1$ trong $5$ đỉnh của nó sinh ra một mặt có số chiều $k$, nên $f = (5, 10, 10, 5)$.
2. Hình lập phương $[0, 1]^4$. Một mặt có số chiều $k$ cố định $4 - k$ tọa độ bằng $0$ hoặc $1$, nên $f_k = \binom{4}{k} 2^{4-k}$ và $f = (16, 32, 24, 8)$.
3. Khối 24 ô, là bao lồi của $24$ điểm có hai tọa độ bằng $\pm 1$ và hai tọa độ bằng $0$. Các mặt tối đa của nó nằm trên $8$ siêu phẳng $\pm x_i = 1$ và trên $16$ siêu phẳng $\pm x_1 \pm x_2 \pm x_3 \pm x_4 = 2$. Mỗi mặt tối đa là một khối bát diện, và $f = (24, 96, 96, 24)$.

Chương trình của chúng tôi tìm được cả ba f-vectơ từ các danh sách đỉnh. Trong mỗi trường hợp,
$$ f_0 - f_1 + f_2 - f_3 = 0 . $$
Với đơn hình, đẳng thức này là $5 - 10 + 10 - 5 = 0$, với hình lập phương là $16 - 32 + 24 - 8 = 0$, và với khối 24 ô là $24 - 96 + 96 - 24 = 0$. Trong số chiều $3$ tổng bằng $2$, và trong số chiều $4$ tổng bằng $0$. Mục 4.4 chứng minh rằng
$$ f_0 - f_1 + f_2 - \dots + (-1)^{d-1} f_{d-1} = 1 - (-1)^d $$
với mọi đa diện lồi có số chiều $d$.

## Ba câu hỏi

Các ví dụ dẫn tới ba câu hỏi của chương này.

1. Những phương trình tuyến tính nào đúng cho số các mặt của mọi đa diện lồi có số chiều $d$? Mục 4.4 chứng minh rằng mỗi phương trình như vậy suy ra từ hệ thức Euler. Các đa diện đơn thỏa mãn nhiều hệ thức hơn, và Mục 4.5 tìm các hệ thức này bằng h-vectơ.
2. Những bộ ba $(V, E, F)$ nào là số đếm của một đa diện lồi có số chiều $3$? Mục 4.6 cho câu trả lời đầy đủ, và @fig:fltc-region minh họa câu trả lời đó. Chẳng hạn, không có đa diện lồi nào có số chiều $3$ và có $7$ cạnh.
3. Một đa diện lồi có $n$ đỉnh có thể có bao nhiêu mặt tối đa? Trong số chiều $3$, câu trả lời là $2n - 4$. Trong số chiều $4$, một đa diện lồi có $7$ đỉnh có thể có $14$ mặt tối đa, và định lý chặn trên ở Mục 4.8 chứng minh rằng $14$ là số lớn nhất.

::: check chk:fltc-opening

1. Tìm f-vectơ của một hình chóp đáy vuông, và kiểm tra $V - E + F = 2$.
2. Hình lập phương $[0, 1]^5$ có bao nhiêu mặt có số chiều $k$? Tìm $f_0$ và $f_4$.
3. Với đơn hình $\operatorname{conv}\{0, e_1, \dots, e_4\}$, giá trị của $f_{-1} - f_0 + f_1 - f_2 + f_3 - f_4$ là bao nhiêu?
:::
