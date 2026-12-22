---
title: "Liên kết: hệ tuyến tính"
source: content/N9-partial-differential-equations/03-laplace-equation/10-plp-link-c1.md
source_hash: "b2f44d42"
translator: agent
reviewed_by: ""
---

Mục này so sánh phương pháp giảm dư của mục trước với các phương pháp lặp của cuốn C1.

## Các phương trình năm điểm trong C1 {#sec:plp-c1-link link=C1}

C1 xét cùng các phương trình này, với các giá trị biên bằng $0$, như một hệ tuyến tính (@eq:itm-five-point). Ta nhân hệ với $h^2$ và viết nó dưới dạng $Ax = b$. Khi đó $A$ có $4$ trên đường chéo và $-1$ cho mỗi cặp láng giềng, còn $b$ chứa các số $h^2 f(P)$ và các giá trị biên cạnh $P$. Phương pháp giảm dư với $\omega = 1$ là phép lặp Gauss-Seidel (@def:itm-gauss-seidel), và với một thừa số tổng quát thì nó là phương pháp giảm dư liên tiếp (@def:itm-sor). @prop:plp-relax là một trường hợp riêng của @thm:itm-ostrowski-reich, một định lý đúng cho mọi ma trận đối xứng xác định dương. Khi đó năng lượng $J$ của ta bằng $\frac12 x^{\mathsf T} A x - b^{\mathsf T} x$ cộng một hằng số chỉ phụ thuộc vào $g$.

C1 cũng tìm ra tốc độ. Mỗi lượt quét nhân sai số với một số xấp xỉ bán kính phổ $\rho$ của một ma trận. Theo @prop:itm-model-rates, $\rho = \cos^2(\pi/N)$ với $\omega = 1$. Theo @prop:itm-optimal-omega, một kết quả của Young [@young1954], thừa số tốt nhất và bán kính phổ tương ứng là
$$ \omega_{\mathrm{opt}} = \frac{2}{1 + \sin(\pi/N)} , \qquad \rho = \omega_{\mathrm{opt}} - 1 . $$
Với $N = 32$, điều này cho $\rho = 0.9904$ với $\omega = 1$. Thừa số tốt nhất là $1.8215$, với $\rho = 0.8215$. Để chia sai số cho $10$ cần khoảng $239$ lượt quét với $\omega = 1$ và khoảng $12$ lượt với thừa số tốt nhất. Khoảng cách này tăng theo $N$: số lượt quét tăng như $N^2$ và như $N$.

::: check chk:plp-c1-link
1. Tính $\omega_{\mathrm{opt}}$ với $N = 100$. Cần khoảng bao nhiêu lượt quét để chia sai số cho $10$?
2. Nguyên lý cực đại cho $|E| \le \frac{\tau}{8}$. Điều này diễn đạt khẳng định nào về ma trận $A$?
:::
