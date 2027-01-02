---
title: "Đi tiếp từ đây"
source: content/A18-noncommutative-rings/07-skew-polynomial-rings/09-skpl-next.md
source_hash: "f4bc6889"
translator: agent
reviewed_by: ""
---

Nhiều vành được dựng từ một trường bằng một số mở rộng đa thức xoắn liên tiếp. Ma trận lượng tử là ví dụ tiếp theo sau mặt phẳng lượng tử.

## Các mở rộng lặp

Một vành đa thức xoắn lặp là một vành
$$ R[x_1; \sigma_1, \delta_1][x_2; \sigma_2, \delta_2] \cdots [x_n; \sigma_n, \delta_n] , $$
trong đó mỗi $\sigma_j$ là một tự đồng cấu và mỗi $\delta_j$ là một $\sigma_j$-đạo hàm của vành đã dựng trước $x_j$. Đại số Weyl $A_n$ là một vành như vậy theo @eq:skpl-weyl-iterated, với $2n$ biến trên $k$. Nếu $R$ là một miền Noether và mọi $\sigma_j$ đều là tự đẳng cấu, thì vành này là một miền Noether, theo @prop:skpl-domain và @thm:skpl-hilbert ở mỗi bước.

Cho $k$ là một trường và các $q_{ij} \in k$ khác không với $i < j$. Không gian afin lượng tử có các phần tử sinh $x_1, \dots, x_n$ và các quan hệ $x_j x_i = q_{ij} x_i x_j$ với $i < j$. Nó là một mở rộng lặp
$$ k[x_1][x_2; \sigma_2] \cdots [x_n; \sigma_n] , \qquad \sigma_j(x_i) = q_{ij} \, x_i \quad (i < j) . $$
Mỗi $\sigma_j$ tồn tại theo phép trình bày của vành đã dựng trước $x_j$, vì nó nhân cả hai vế của mỗi quan hệ với cùng một vô hướng khác không, và nghịch đảo của nó dùng các $q_{ij}^{-1}$. Với $n = 2$, đây là mặt phẳng lượng tử.

## Ma trận lượng tử

Manin [@manin1987] nghiên cứu mặt phẳng lượng tử với $x y = q^{-1} y x$, tức là quy tắc $y x = q x y$ của chúng ta. Ông cũng định nghĩa các ma trận lượng tử cỡ $2 \times 2$. Đại số của chúng có các phần tử sinh $a, b, c, d$ và sáu quan hệ: $b c = c b$, $a d - d a = (q^{-1} - q) \, b c$, và
$$ a b = q^{-1} b a , \quad a c = q^{-1} c a , \quad b d = q^{-1} d b , \quad c d = q^{-1} d c . $$
Cho $a, b, c, d$ giao hoán với $x$ và $y$, và cho $q^2 \neq -1$. Khi đó các quan hệ này đúng khi và chỉ khi cả hai cặp $(a x + b y, c x + d y)$ và $(a x + c y, b x + d y)$ đều thỏa mãn quy tắc của mặt phẳng lượng tử [@manin1987, Proposition 4]. Manin bổ sung nghịch đảo của định thức lượng tử $a d - q^{-1} b c$ để được nhóm lượng tử $GL_q(2)$, và bổ sung quan hệ định thức này bằng $1$ để được $SL_q(2)$. Tập A29 nghiên cứu các đại số phân bậc trong số các vành này. Chương 10 đo sự tăng trưởng của các vành như vậy bằng chiều Gelfand-Kirillov.

::: check chk:skpl-next

1. Viết không gian afin lượng tử với $n = 3$ và mọi $q_{ij} = -1$ thành một mở rộng lặp, và cho biết $\sigma_3$.
2. Chỉ ra rằng với $q = 1$, sáu quan hệ của ma trận lượng tử nói rằng $a, b, c, d$ giao hoán với nhau.
:::
