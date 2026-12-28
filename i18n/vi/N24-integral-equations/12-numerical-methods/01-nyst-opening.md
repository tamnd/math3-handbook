---
title: "Mười sáu con số và một bảng"
source: content/N24-integral-equations/12-numerical-methods/01-nyst-opening.md
source_hash: "9747ae52"
translator: agent
reviewed_by: ""
---

Xét phương trình
$$ u(x) - \frac12 \int_0^1 e^{xy} \, u(y) \, dy = g(x) , \qquad g(x) = e^x - \frac{e^{x+1} - 1}{2 (x + 1)} , \qquad 0 \le x \le 1 . $$ {#eq:nyst-opening}
Vế phải được chọn sao cho $u(x) = e^x$ là nghiệm, vì $\int_0^1 e^{xy} e^y \, dy = \frac{e^{x+1} - 1}{x + 1}$. Nhờ vậy ta đo được sai số của một chương trình. Chương trình chỉ biết nhân và hàm $g$.

## Bốn ẩn

Công thức Gauss với bốn nút trên $[0, 1]$ có các nút và các trọng số sau.

| $j$ | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| $x_j$ | .0694318 | .3300095 | .6699905 | .9305682 |
| $w_j$ | .1739274 | .3260726 | .3260726 | .1739274 |

Công thức này thay một tích phân bằng một tổng, $\int_0^1 f \, dy \approx \sum_j w_j f(x_j)$. Ta đưa tổng này vào @eq:nyst-opening và chỉ xét phương trình tại $x = x_1, \dots, x_4$. Ta được bốn phương trình tuyến tính cho bốn số $z_j \approx u(x_j)$:
$$ z_i - \frac12 \sum_{j=1}^4 w_j e^{x_i x_j} z_j = g(x_i) , \qquad i = 1, \dots, 4 . $$ {#eq:nyst-opening-system}
Ma trận có mười sáu phần tử:
$$ \begin{pmatrix} .912616 & -.166815 & -.170800 & -.092768 \\ -.088979 & .818205 & -.203380 & -.118225 \\ -.091105 & -.203380 & .744593 & -.162222 \\ -.092768 & -.221643 & -.304127 & .793263 \end{pmatrix} . $$

::: example ex:nyst-opening (Nghiệm của bốn phương trình)
Phép khử cho các số $z_j$ ở hàng thứ hai.

| $x_j$ | .0694318 | .3300095 | .6699905 | .9305682 |
| --- | --- | --- | --- | --- |
| $z_j$ | 1.0718989 | 1.3909812 | 1.9542187 | 2.5359493 |
| $e^{x_j}$ | 1.0718990 | 1.3909813 | 1.9542188 | 2.5359496 |

Hiệu lớn nhất là $2.7 \cdot 10^{-7}$. Ta đã dùng mười sáu giá trị của nhân và bốn giá trị của $g$.
:::

Nghiệm tại một điểm không phải là nút thì bằng bao nhiêu? Ta không cần vẽ một đường cong qua bốn điểm. Chính phương trình cho ta một công thức: ta đưa bốn số vào tổng rồi giải ra $u(x)$,
$$ u_4(x) = g(x) + \frac12 \sum_{j=1}^4 w_j e^{x x_j} z_j , \qquad 0 \le x \le 1 . $$ {#eq:nyst-opening-between}
Tại các nút, giá trị này là $z_i$, theo @eq:nyst-opening-system. Ở giữa các nút, nó cũng chính xác như tại các nút. Sai số lớn nhất trên 201 điểm cách đều của $[0, 1]$ là $3.4 \cdot 10^{-7}$.

## Bảng kết quả

Cùng chương trình ấy dùng được cho mọi công thức cầu phương. Bảng tiếp theo cho sai số lớn nhất tại 201 điểm.

| số bước | công thức hình thang | công thức Simpson | số nút | công thức Gauss |
| --- | --- | --- | --- | --- |
| 2 | $3.6 \cdot 10^{-1}$ | $1.6 \cdot 10^{-2}$ | 1 | $4.7 \cdot 10^{-1}$ |
| 4 | $8.1 \cdot 10^{-2}$ | $1.1 \cdot 10^{-3}$ | 2 | $1.1 \cdot 10^{-2}$ |
| 8 | $2.0 \cdot 10^{-2}$ | $6.9 \cdot 10^{-5}$ | 3 | $8.1 \cdot 10^{-5}$ |
| 16 | $5.0 \cdot 10^{-3}$ | $4.4 \cdot 10^{-6}$ | 4 | $3.4 \cdot 10^{-7}$ |
| 32 | $1.2 \cdot 10^{-3}$ | $2.7 \cdot 10^{-7}$ | 5 | $8.8 \cdot 10^{-10}$ |
| 64 | $3.1 \cdot 10^{-4}$ | $1.7 \cdot 10^{-8}$ | 6 | $1.6 \cdot 10^{-12}$ |

Khi số bước tăng gấp đôi, sai số của công thức hình thang giảm bốn lần, và sai số của công thức Simpson giảm mười sáu lần. Với một tích phân riêng lẻ, sai số của hai công thức này cũng giảm theo đúng các hệ số ấy. Vậy sai số của nghiệm có vẻ đi theo sai số của công thức cầu phương. Với các công thức Gauss, thêm một nút là được thêm hai hoặc ba chữ số. @fig:nyst-errors vẽ toàn bộ bảng này.

Bảng đặt ra bốn câu hỏi.

1. Ta đã thay một toán tử trên một không gian vô hạn chiều bằng một ma trận. Vì sao được phép làm như vậy? (@sec:nyst-method và @sec:nyst-convergence)
2. Với một nhân và một công thức cầu phương đã cho, sai số lớn bao nhiêu? (@sec:nyst-rates và @sec:nyst-periodic)
3. Ta làm gì nếu nhân hoặc nghiệm không trơn? (@sec:nyst-logarithm và @sec:nyst-close)
4. Ma trận ứng với $n$ nút có $n^2$ phần tử, và phép khử cần khoảng $\frac13 n^3$ phép nhân. Ta làm gì nếu $n$ là $10^5$? (@sec:nyst-multipole và @sec:nyst-projection)

::: check chk:nyst-opening
1. Viết ra hệ phương trình ứng với công thức Gauss có một nút, $x_1 = \frac12$ và $w_1 = 1$, rồi giải hệ ấy. So sánh với $e^{1/2}$.
2. Vì sao ma trận không đối xứng, mặc dù nhân đối xứng? Ma trận đường chéo nào làm cho nó trở thành đối xứng?
3. Sai số của công thức hình thang với 64 bước là $3.1 \cdot 10^{-4}$. Cần khoảng bao nhiêu bước để được $3.4 \cdot 10^{-7}$?
:::
