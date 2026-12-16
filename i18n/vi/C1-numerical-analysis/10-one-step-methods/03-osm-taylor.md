---
title: Phương pháp Taylor
source: content/C1-numerical-analysis/10-one-step-methods/03-osm-taylor.md
source_hash: "2b75a1bb"
translator: agent
reviewed_by: ""
---

Phương pháp Euler là [[taylor-polynomial|đa thức Taylor]] bậc 1 của nghiệm: $y(t + h) \approx y(t) + h y'(t)$, với $y'(t) = f(t, y(t))$. Một đa thức Taylor bậc cao hơn cho một phương pháp bậc cao hơn, nếu ta tính được các đạo hàm cấp cao của $y$ từ $f$.

## Đạo hàm dọc theo một nghiệm

Cho $y$ là nghiệm của $y' = f(t, y)$, và cho $f$ có các đạo hàm riêng liên tục. Theo quy tắc dây chuyền,
$$ y'' = \frac{\partial f}{\partial t} + \frac{\partial f}{\partial y} \, f , $$
trong đó $\partial f / \partial y$ là ma trận Jacobi, và mọi hàm được lấy tại $(t, y(t))$. Tổng quát, định nghĩa các hàm $f^{[k]}$ trên $[t_0, T] \times \mathbb{R}^{n}$ bởi
$$ f^{[0]} = f , \qquad f^{[k + 1]} = \frac{\partial f^{[k]}}{\partial t} + \frac{\partial f^{[k]}}{\partial y} \, f . $$ {#eq:osm-total-derivative}
Khi đó $y^{(k + 1)}(t) = f^{[k]}(t, y(t))$, theo quy nạp và quy tắc dây chuyền: nếu $y^{(k + 1)} = f^{[k]}(t, y)$, thì $y^{(k + 2)} = \partial_t f^{[k]} + (\partial_y f^{[k]}) \, y'$, và $y' = f$.

::: definition def:osm-taylor (Phương pháp Taylor)
**Phương pháp Taylor** bậc $p$ là phương pháp một bước với
$$ \Phi(t, y; h) = \sum_{k = 1}^{p} \frac{h^{k - 1}}{k!} f^{[k - 1]}(t, y) , \qquad y_{n + 1} = y_n + h f(t_n, y_n) + \frac{h^{2}}{2} f^{[1]}(t_n, y_n) + \dots + \frac{h^{p}}{p!} f^{[p - 1]}(t_n, y_n) . $$ {#eq:osm-taylor}
:::

Với $p = 1$, đó là phương pháp Euler.

::: proposition prop:osm-taylor-order (Bậc của phương pháp Taylor)
Nếu $f$ có các đạo hàm riêng liên tục mọi cấp đến $p$ trên $[t_0, T] \times \mathbb{R}^{n}$, thì phương pháp Taylor bậc $p$ có bậc $p$.
:::

::: proof
Nghiệm $y$ có $p + 1$ đạo hàm liên tục, với $y^{(k)} = f^{[k - 1]}(t, y)$. Theo định lý Taylor với phần dư Lagrange (@thm:taylor-lagrange), với mỗi thành phần $i$
$$ y_i(t_n + h) = \sum_{k = 0}^{p} \frac{h^{k}}{k!} y_i^{(k)}(t_n) + \frac{h^{p + 1}}{(p + 1)!} y_i^{(p + 1)}(\xi_i) . $$
Tổng đến $k = p$ bằng $y_i(t_n) + h \Phi_i(t_n, y(t_n); h)$. Vậy $\lvert \tau_{n + 1} \rvert \le h^{p + 1} \max \lvert y^{(p + 1)} \rvert / (p + 1)!$ theo chuẩn max, và giá trị lớn nhất trên khoảng compact $[t_0, T]$ là hữu hạn.
:::

Ví dụ: với $y' = y^{2}$, ta có $f^{[1]} = 2 y \cdot y^{2} = 2 y^{3}$, và theo quy nạp $f^{[k]} = (k + 1)! \, y^{k + 2}$. Phương pháp Taylor bậc $p$ là
$$ y_{n + 1} = y_n + h y_n^{2} + h^{2} y_n^{3} + \dots + h^{p} y_n^{p + 1} . $$
Từ $y_0 = 1$ với $h = 0.1$, phương pháp bậc 2 cho $y_1 = 1.11$ và phương pháp bậc 4 cho $y_1 = 1.1111$. Nghiệm $1/(1 - t)$ có $y(0.1) = 1.1111\ldots$, nên các sai số địa phương là $1.1 \cdot 10^{-3}$ và $1.1 \cdot 10^{-5}$, gần $h^{3}$ và $h^{5}$.

## Vì sao phương pháp Taylor ít được dùng

Với phương trình vô hướng, đạo hàm tiếp theo đã dài:
$$ f^{[2]} = f_{tt} + 2 f_{ty} f + f_{yy} f^{2} + f_y (f_t + f_y f) . $$
Số số hạng tăng nhanh theo $k$, và với một hệ, mỗi số hạng là một vectơ được dựng từ các ma trận Jacobi và các tenxơ đạo hàm cấp cao của $f$. Vì vậy một chương trình cho phương pháp Taylor bậc cao cần mã cho các đạo hàm này. Nó không làm việc được với một hộp đen chỉ trả về $f(t, y)$, mà đó lại là thứ phần lớn các chương trình cung cấp.

Có một cách tránh các công thức. [Vi phân tự động]{.idx} tính các hệ số Taylor của $y(t_n + s) = \sum_{k} a_k s^{k}$ trực tiếp từ chương trình tính $f$, bằng các quy tắc cho tổng, tích và các hàm thông dụng [@griewank2008]. Với $y' = y^{2}$, quy tắc cho tích cho
$$ (k + 1) \, a_{k + 1} = \sum_{j = 0}^{k} a_j a_{k - j} , \qquad a_0 = y_n , $$
nên các hệ số đến bậc $p$ tốn $O(p^{2})$ phép toán, và không cần công thức nào cho $f^{[k]}$. Các phương pháp Taylor bậc 20 hoặc 30 tính theo cách này được dùng ở nơi cần độ chính xác cao, chẳng hạn cho các quỹ đạo dài trong cơ học thiên thể, và trong các phương pháp khoảng để chứng minh các cận cho nghiệm. Với phần lớn các bài toán, các phương pháp Runge-Kutta của mục tiếp theo đạt bậc cao chỉ với các giá trị của $f$.

::: check chk:osm-taylor
1. Viết phương pháp Taylor bậc 2 cho $y' = -y + t$.
2. Với $y' = y$, chứng minh rằng phương pháp Taylor bậc $p$ cho $y_{n + 1} = (1 + h + \dots + h^{p}/p!) \, y_n$.
3. Với $y' = y^{2}$, tính $a_3$ từ hệ thức truy hồi và so sánh với $f^{[2]} / 3!$.
:::
