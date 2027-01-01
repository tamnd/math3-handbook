---
title: "Tám giải đấu"
source: content/D6-algebraic-combinatorics/04-schur-functions/01-schf-opening.md
source_hash: "46359507"
translator: agent
reviewed_by: ""
---

Ba người chơi gặp nhau, mỗi cặp một lần, và mỗi trận có một người thắng. Một danh sách ba người thắng của ba trận là một giải đấu giữa các người chơi $1, 2, 3$. Có ba trận, mỗi trận có hai người có thể thắng, nên có $2^3 = 8$ giải đấu. Gán cho người chơi $i$ chữ $x_i$. Mỗi giải đấu được gán tích các chữ của ba người thắng. Nếu người chơi $1$ thắng cả hai người kia và người chơi $2$ thắng người chơi $3$, thì tích là $x_1 \cdot x_1 \cdot x_2 = x_1^2 x_2$.

Tổng theo tám giải đấu dễ tìm. Trận giữa $i$ và $j$ góp $x_i$ hoặc $x_j$, và ba trận độc lập với nhau. Vậy tổng là tích

$$ \begin{aligned} (x_1 + x_2)(x_1 + x_3)(x_2 + x_3) &= x_1^2 x_2 + x_1^2 x_3 + x_1 x_2^2 + x_2^2 x_3 \\ &\quad + x_1 x_3^2 + x_2 x_3^2 + 2 x_1 x_2 x_3 . \end{aligned} $$ {#eq:schf-opening-sum}

Sáu trong các giải đấu có một người chơi thắng hai lần, và chúng cho sáu số hạng có một bình phương. Hai giải đấu còn lại là các chu trình: $1$ thắng $2$, $2$ thắng $3$ và $3$ thắng $1$, hoặc ngược lại. Mỗi chu trình cho $x_1 x_2 x_3$.

Giờ ta đếm một thứ khác. Một bảng Young nửa chuẩn có hình dạng $(2, 1)$ có hàng đầu $a \le b$ và hàng thứ hai $c$ với $a < c$ (@def:ptab-skew-tableau). Lấy các số từ $1, 2, 3$. Nếu $a = 1$, thì $b$ là $1$, $2$ hoặc $3$, và $c$ là $2$ hoặc $3$: sáu bảng Young. Nếu $a = 2$, thì $c = 3$ và $b$ là $2$ hoặc $3$: hai bảng Young. Vậy lại có tám bảng Young. Mỗi bảng Young được gán tích các $x_i$ theo các số $i$ trong bảng. Tám tích đó là

$$ x_1^2 x_2, \; x_1^2 x_3, \; x_1 x_2^2, \; x_1 x_2 x_3, \; x_1 x_2 x_3, \; x_1 x_3^2, \; x_2^2 x_3, \; x_2 x_3^2 , $$

ứng với các hàng $11 \mid 2$, $11 \mid 3$, $12 \mid 2$, $12 \mid 3$ và $13 \mid 2$, $13 \mid 3$, $22 \mid 3$, $23 \mid 3$. Tổng của chúng là đa thức @eq:schf-opening-sum. @fig:schf-tournaments đặt mỗi giải đấu trên một bảng Young có cùng tích.

Đây có phải là một sự trùng hợp không? Lấy $n$ người chơi. Một giải đấu lại là một cách chọn người thắng cho mỗi trận trong $\binom{n}{2}$ trận, nên có $2^{n(n-1)/2}$ giải đấu. Tổng các tích của chúng là

$$ \prod_{1 \le i < j \le n} (x_i + x_j) . $$ {#eq:schf-opening-product}

Các bảng Young tương ứng là các bảng có hình dạng bậc thang $(n - 1, n - 2, \dots, 1)$ với các số không quá $n$. Với $n = 3$, đây là hình dạng $(2, 1)$. @sec:schf-bialternant chứng minh rằng tổng theo các bảng Young này bằng tích @eq:schf-opening-product với mọi $n$. Tại $x_1 = \dots = x_n = 1$, điều này cho $2^{n(n-1)/2}$ bảng Young. Chứng minh không ghép từng giải đấu với từng bảng Young. Nó viết cả hai vế thành thương của hai định thức.

Tích @eq:schf-opening-product là họ hàng của một tích mà bạn đã biết từ D2. Ở đó, chứng minh của Gessel cho @thm:invol-vandermonde-tournaments viết $\prod_{i < j} (x_j - x_i)$ thành một tổng có dấu theo các giải đấu. Trong chương này, tích đó là mẫu số. Khi thay $x_i$ bằng $x_i^2$, nó trở thành tử số, và thương là @eq:schf-opening-product.

## Kế hoạch của chương

Tổng theo các bảng Young có hình dạng $\lambda$ là hàm Schur $s_\lambda$. Chương này cho ba công thức của hàm này và chứng minh rằng chúng bằng nhau.

- @sec:schf-tableaux định nghĩa $s_\lambda$ và các hàm lệch $s_{\lambda/\mu}$ như các tổng theo bảng Young.
- @sec:schf-alternants và @sec:schf-bialternant chứng minh rằng $s_\lambda(x_1, \dots, x_n)$ là thương của hai định thức luân phiên.
- @sec:schf-cauchy chứng minh rằng các $s_\lambda$ là cơ sở trực chuẩn mà Chương 3 cần tìm.
- @sec:schf-pieri cho các quy tắc Pieri cho $s_\mu h_k$ và $s_\mu e_k$, và toán tử liên hợp của phép nhân với $s_\mu$.
- @sec:schf-jacobi-trudi viết $s_{\lambda/\mu}$ thành một định thức của các $h_k$, bằng các đường đi không giao nhau.
- @sec:schf-hook-content và @sec:schf-plane-partitions đặt $x_i = q^{i-1}$. Khi đó các bảng Young cho các tích của các móc và các số nội dung, và các phân hoạch phẳng trong một hộp.

Gói `examples/D6/schur` tính $s_\lambda(x_1, \dots, x_n)$ theo cả ba cách, và các phép thử của gói so sánh các kết quả.

::: check chk:schf-opening
1. Liệt kê tám giải đấu giữa ba người chơi cùng các tích của chúng, và ghép mỗi giải đấu với một bảng Young của @fig:schf-tournaments.
2. Có bao nhiêu giải đấu giữa bốn người chơi? Những bảng Young nào sẽ tương ứng với chúng?
3. Đơn thức $x_1^2 x_2^2 x_3 x_4$ có hệ số nào trong $\prod_{i < j \le 4} (x_i + x_j)$? Đếm các giải đấu.
:::
