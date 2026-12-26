---
title: Tọa độ
source: content/A1-linear-algebra/05-dimension/05-coordinate-vectors.md
source_hash: "64db67eb"
translator: agent
reviewed_by: ""
---

Một cơ sở gán cho mỗi vectơ một cái tên gồm các con số. Theo @prop:unique-combination, mỗi vectơ $\mathbf{x}$ là đúng một tổ hợp của các vectơ cơ sở, nên các hệ số của tổ hợp đó xác định $\mathbf{x}$. Nhờ các hệ số này, một phép tính trong một không gian bất kỳ có số chiều $n$ trở thành một phép tính trong $\mathbb{R}^n$, hoặc trong $\mathbb{F}^n$ trên một trường $\mathbb{F}$.

::: definition def:coordinates (Vectơ tọa độ)
Cho $\mathcal{B} = (\mathbf{v}_1, \dots, \mathbf{v}_n)$ là một cơ sở của $V$, và cho $\mathbf{x} = c_1\mathbf{v}_1 + \dots + c_n\mathbf{v}_n$. Ta gọi vectơ sau là **vectơ tọa độ** của $\mathbf{x}$ trong cơ sở $\mathcal{B}$:
$$ [\mathbf{x}]_{\mathcal{B}} = (c_1, \dots, c_n) . $$
Các số $c_i$ là các tọa độ của $\mathbf{x}$ trong $\mathcal{B}$.
:::

Tọa độ phụ thuộc vào thứ tự của cơ sở: nếu ta đổi chỗ $\mathbf{v}_1$ và $\mathbf{v}_2$, thì $c_1$ và $c_2$ cũng đổi chỗ cho nhau. Trong cơ sở chính tắc của $\mathbb{R}^n$, tọa độ của $\mathbf{x}$ là các thành phần của nó, $[\mathbf{x}]_{\mathcal{E}} = \mathbf{x}$, với $\mathcal{E} = (\mathbf{e}_1, \dots, \mathbf{e}_n)$. Trong $\mathcal{P}_n$ với cơ sở $1, x, \dots, x^n$, tọa độ của một đa thức là các hệ số của nó.

## Tọa độ trong mặt phẳng

Lấy cơ sở $\mathbf{b}_1 = (2, 1)$, $\mathbf{b}_2 = (1, 2)$ của $\mathbb{R}^2$, và vectơ $\mathbf{x} = (4, 5)$. Khi đó $\mathbf{x} = \mathbf{b}_1 + 2\mathbf{b}_2$, nên $[\mathbf{x}]_{\mathcal{B}} = (1, 2)$. @fig:basis-grid vẽ các đường thẳng trên đó $c_1$ là số nguyên và các đường thẳng trên đó $c_2$ là số nguyên. Chúng tạo thành một lưới hình bình hành, và tọa độ của $\mathbf{x}$ đếm số bước dọc theo lưới để đi từ $\mathbf{0}$ tới $\mathbf{x}$.

::: figure fig:basis-grid {fig=a1-basis-grid width=0.9}
Lưới của cơ sở $\mathbf{b}_1 = (2, 1)$, $\mathbf{b}_2 = (1, 2)$, vẽ chồng lên lưới của cơ sở chính tắc. (a) Vectơ $\mathbf{x} = (4, 5)$ gồm một bước theo $\mathbf{b}_1$ và hai bước theo $\mathbf{b}_2$, nên $[\mathbf{x}]_{\mathcal{B}} = (1, 2)$. (b) Trong cơ sở chính tắc, cùng vectơ đó có tọa độ $(4, 5)$.
:::

Để tìm tọa độ của một vectơ của $\mathbb{R}^n$, ta giải một hệ phương trình tuyến tính. Gọi $B$ là ma trận cỡ $n \times n$ có các cột $\mathbf{b}_1, \dots, \mathbf{b}_n$. Khi đó $c_1\mathbf{b}_1 + \dots + c_n\mathbf{b}_n = B\mathbf{c}$, nên tọa độ là nghiệm của $B\mathbf{c} = \mathbf{x}$. Các cột của $B$ độc lập, nên $B$ khả nghịch theo @thm:invertible-elementary, và
$$ [\mathbf{x}]_{\mathcal{B}} = B^{-1}\mathbf{x} , \qquad \mathbf{x} = B\,[\mathbf{x}]_{\mathcal{B}} . $$ {#eq:coordinates-inverse}
Với cơ sở trong hình,
$$ B^{-1}\mathbf{x} = \frac{1}{3}\begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}\begin{bmatrix} 4 \\ 5 \end{bmatrix} = \frac{1}{3}\begin{bmatrix} 3 \\ 6 \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \end{bmatrix} . $$
Trong thực hành, ta giải $B\mathbf{c} = \mathbf{x}$ bằng phép khử và không tính $B^{-1}$. Với hai cơ sở $\mathcal{B}$ và $\mathcal{C}$ của $\mathbb{R}^n$, có các ma trận $B$ và $C$, @eq:coordinates-inverse cho $C[\mathbf{x}]_{\mathcal{C}} = B[\mathbf{x}]_{\mathcal{B}}$, nên $[\mathbf{x}]_{\mathcal{C}} = C^{-1}B\,[\mathbf{x}]_{\mathcal{B}}$. Chương 6 nghiên cứu phép đổi cơ sở này.

## Tọa độ là tuyến tính

Tọa độ của một tổng là tổng các tọa độ. Chính điều này cho phép ta tính toán trong $\mathbb{F}^n$ thay cho $V$.

::: proposition prop:coordinates-linear (Tọa độ bảo toàn các phép toán)
Cho $\mathcal{B}$ là một cơ sở của $V$. Với mọi vectơ $\mathbf{x}$, $\mathbf{y}$ của $V$ và mọi vô hướng $c$,
$$ [\mathbf{x} + \mathbf{y}]_{\mathcal{B}} = [\mathbf{x}]_{\mathcal{B}} + [\mathbf{y}]_{\mathcal{B}} , \qquad [c\mathbf{x}]_{\mathcal{B}} = c\,[\mathbf{x}]_{\mathcal{B}} . $$
Mỗi danh sách $(c_1, \dots, c_n)$ trong $\mathbb{F}^n$ là vectơ tọa độ của đúng một vectơ của $V$.
:::

::: proof
Cho $\mathbf{x} = \sum a_i\mathbf{v}_i$ và $\mathbf{y} = \sum b_i\mathbf{v}_i$. Khi đó $\mathbf{x} + \mathbf{y} = \sum (a_i + b_i)\mathbf{v}_i$ và $c\mathbf{x} = \sum (ca_i)\mathbf{v}_i$ theo các quy tắc của không gian vectơ. Theo @prop:unique-combination, đây chính là các tổ hợp cho tọa độ, nên tọa độ của $\mathbf{x} + \mathbf{y}$ là $a_i + b_i$ và tọa độ của $c\mathbf{x}$ là $ca_i$. Danh sách $(c_1, \dots, c_n)$ là vectơ tọa độ của $\sum c_i\mathbf{v}_i$, và không là vectơ tọa độ của vectơ nào khác, cũng theo @prop:unique-combination.
:::

::: lean prop:coordinates-linear
:::

Vậy $\mathbf{x} \mapsto [\mathbf{x}]_{\mathcal{B}}$ là một tương ứng một đối một giữa $V$ và $\mathbb{F}^n$, bảo toàn tổng và bội. Một tổ hợp trong $V$ đi tới cùng tổ hợp đó của các vectơ tọa độ, và $\mathbf{0}$ đi tới $\mathbf{0}$. Do đó các vectơ của $V$ độc lập khi và chỉ khi các vectơ tọa độ của chúng độc lập, và một vectơ thuộc bao tuyến tính của các vectơ khác khi và chỉ khi vectơ tọa độ của nó thuộc bao tuyến tính của các vectơ tọa độ của chúng. Mỗi câu hỏi của chương này về một không gian có số chiều $n$ trở thành một câu hỏi về $\mathbb{F}^n$, và phép khử trả lời câu hỏi đó. Chương 6 gọi một tương ứng như vậy là một đẳng cấu.

::: example ex:polynomials-by-coordinates (Đa thức qua phép khử)
Các đa thức $p_1 = 1 + 2x + x^2$, $p_2 = 2 + 5x + 3x^2$ và $p_3 = x + x^2$ có là một cơ sở của $\mathcal{P}_2$ không? Trong cơ sở $1, x, x^2$, các vectơ tọa độ là $(1, 2, 1)$, $(2, 5, 3)$ và $(0, 1, 1)$. Đặt chúng làm các cột rồi rút gọn:
$$ \begin{bmatrix} 1 & 2 & 0 \\ 2 & 5 & 1 \\ 1 & 3 & 1 \end{bmatrix} \longrightarrow \begin{bmatrix} 1 & 2 & 0 \\ 0 & 1 & 1 \\ 0 & 1 & 1 \end{bmatrix} \longrightarrow \begin{bmatrix} 1 & 0 & -2 \\ 0 & 1 & 1 \\ 0 & 0 & 0 \end{bmatrix} . $$
Hạng bằng 2, nên ba đa thức phụ thuộc và không là một cơ sở. Cột thứ ba của dạng rút gọn cho phụ thuộc $p_3 = -2p_1 + p_2$, và thật vậy $-2 - 4x - 2x^2 + 2 + 5x + 3x^2 = x + x^2$.
:::

## Một cơ sở khác của không gian đa thức

Các đơn thức không phải lúc nào cũng là cơ sở tốt nhất của $\mathcal{P}_2$. Lấy ba điểm $0$, $1$, $2$ và các đa thức
$$ L_0 = \tfrac{1}{2}(x - 1)(x - 2), \qquad L_1 = -x(x - 2), \qquad L_2 = \tfrac{1}{2}x(x - 1) . $$
Mỗi $L_j$ nhận giá trị 1 tại điểm $j$ và giá trị 0 tại hai điểm còn lại, như @fig:polynomial-basis cho thấy. Chúng độc lập: nếu $a L_0 + b L_1 + c L_2 = 0$, thì các giá trị tại $0$, $1$, $2$ cho $a = 0$, $b = 0$, $c = 0$. Vậy theo @cor:n-vectors-basis, chúng là một cơ sở của $\mathcal{P}_2$, gọi là cơ sở Lagrange ứng với các điểm này.

::: figure fig:polynomial-basis {fig=a1-polynomial-basis width=0.95}
Hai cơ sở của $\mathcal{P}_2$. (a) Các đơn thức $1$, $x$, $x^2$. (b) Cơ sở Lagrange $L_0$, $L_1$, $L_2$ ứng với các điểm $0$, $1$, $2$: mỗi $L_j$ bằng 1 tại điểm $j$ và bằng 0 tại hai điểm còn lại.
:::

Tọa độ trong cơ sở Lagrange là các giá trị. Với $p$ thuộc $\mathcal{P}_2$, đa thức $p(0)L_0 + p(1)L_1 + p(2)L_2$ có cùng giá trị với $p$ tại ba điểm. Hiệu của hai đa thức này có bậc không quá 2 và có ba nghiệm, nên nó là đa thức không. Vậy
$$ [p]_{\mathcal{L}} = \bigl( p(0), p(1), p(2) \bigr) . $$
Với $p = 1 + x + x^2$, tọa độ trong cơ sở đơn thức là $(1, 1, 1)$ và tọa độ trong cơ sở Lagrange là $(1, 3, 7)$. Một câu hỏi về giá trị, chẳng hạn “tìm đa thức bậc không quá 2 đi qua ba điểm cho trước”, có ngay câu trả lời trong cơ sở Lagrange. Một câu hỏi về hệ số có câu trả lời trong cơ sở đơn thức. @exr:interpolation của Chương 2 đã tìm một parabol như vậy bằng một hệ phương trình tuyến tính. Cơ sở Lagrange cho câu trả lời mà không cần giải hệ nào.

Thư viện Lean của cuốn sách định nghĩa $[\mathbf{x}]_{\mathcal{B}}$ cho một cơ sở `b` của Mathlib qua `b.repr`, ánh xạ mà Mathlib gắn với mỗi cơ sở. Thư viện chứng minh rằng các tọa độ dựng lại được $\mathbf{x}$, rằng chúng là bộ hệ số duy nhất làm được điều đó, và chứng minh @prop:coordinates-linear.

::: lean def:coordinates
:::

::: check chk:coordinates
1. Tìm tọa độ của $(3, 3)$ trong cơ sở $(2, 1)$, $(1, 2)$ của $\mathbb{R}^2$.
2. Tìm tọa độ của $x^2$ trong cơ sở $1$, $1 + x$, $(1 + x)^2$ của $\mathcal{P}_2$.
3. Tọa độ của $L_1$ trong cơ sở đơn thức là gì?
:::
