---
title: Đại số liên thuộc
source: content/D2-combinatorics/09-mobius-inversion/03-mob-incidence-algebra.md
source_hash: "eb285810"
translator: agent
reviewed_by: ""
---

Một hàm hai biến trên một tập sắp thứ tự hữu hạn, nhận giá trị 0 khi biến thứ nhất không nằm dưới biến thứ hai, là một ma trận vuông có nhiều số không. Nếu các phần tử được liệt kê sao cho mỗi phần tử đứng sau các phần tử nằm dưới nó, thì ma trận là tam giác trên. Tích của hai ma trận như vậy lại có dạng này, và các tổng trong tích chạy trên các đoạn. Mục này biến các nhận xét đó thành một đại số.

## Các hàm trên đoạn

::: definition def:mob-incidence-algebra (Đại số liên thuộc)
Cho $P$ là một tập sắp thứ tự hữu hạn địa phương. **Đại số liên thuộc** $I(P)$ là tập các hàm $f$ gán một số hữu tỉ $f(s, t)$ cho mỗi cặp $s \le t$ trong $P$. Hai hàm được cộng theo từng giá trị, và tích chập của chúng là
$$ (f g)(s, t) = \sum_{s \le u \le t} f(s, u) \, g(u, t) . $$ {#eq:mob-convolution}
:::

::: lean def:mob-incidence-algebra
:::

Tổng trong @eq:mob-convolution chạy trên đoạn $[s, t]$, là một tập hữu hạn, nên $f g$ lại thuộc $I(P)$. Tích chập có tính kết hợp: cả $(f g) h$ và $f (g h)$ đều cho tại $(s, t)$ tổng các $f(s, u) g(u, v) h(v, t)$ trên các cặp $s \le u \le v \le t$. Nó phân phối đối với phép cộng, và nói chung không giao hoán. Hàm
$$ \delta(s, t) = \begin{cases} 1 & \text{nếu } s = t, \\ 0 & \text{nếu } s < t \end{cases} $$
thỏa mãn $\delta f = f \delta = f$ với mọi $f$, nên nó là phần tử đơn vị của $I(P)$.

Với một tập sắp thứ tự hữu hạn, liệt kê các phần tử thành $s_1, \dots, s_N$ sao cho $s_i < s_j$ kéo theo $i < j$. Một danh sách như vậy tồn tại: đặt trước một phần tử tối tiểu, rồi một phần tử tối tiểu của phần còn lại, và cứ thế. Khi đó một hàm $f \in I(P)$ là ma trận $N \times N$ có phần tử $f(s_i, s_j)$ khi $s_i \le s_j$ và 0 trong các trường hợp còn lại. Ma trận này là tam giác trên, và theo @eq:mob-convolution tích chập chính là [[matrix-product|tích ma trận]] của A1. Vậy $I(P)$ là một đại số các ma trận tam giác trên với một mẫu số không cố định.

## Hàm zeta

::: definition def:mob-zeta (Hàm zeta)
**Hàm zeta** của một tập sắp thứ tự hữu hạn địa phương $P$ là hàm $\zeta \in I(P)$ với $\zeta(s, t) = 1$ với mọi $s \le t$.
:::

::: lean def:mob-zeta
:::

Ma trận của $\zeta$ có số 1 ở mọi chỗ mà thứ tự cho phép. Các lũy thừa của nó đếm các xích. Một đa xích từ $s$ đến $t$ có độ dài $k$ là một dãy $s = u_0 \le u_1 \le \dots \le u_k = t$, trong đó cho phép lặp lại.

::: proposition prop:mob-zeta-powers (Các lũy thừa của hàm zeta) {lean="none: thư viện này chỉ có bình phương của hàm zeta, chưa có các lũy thừa tổng quát"}
Cho $s \le t$ trong một tập sắp thứ tự hữu hạn địa phương, và cho $k \ge 1$.

1. $\zeta^k(s, t)$ là số các đa xích $s = u_0 \le u_1 \le \dots \le u_k = t$. Đặc biệt $\zeta^2(s, t)$ là số phần tử của $[s, t]$.
2. $(\zeta - \delta)^k(s, t)$ là số các xích $s = u_0 < u_1 < \dots < u_k = t$.
:::

::: proof
Theo @eq:mob-convolution và quy nạp theo $k$, $f^k(s, t)$ là tổng các $f(u_0, u_1) f(u_1, u_2) \cdots f(u_{k-1}, u_k)$ trên các đa xích độ dài $k$ từ $s$ đến $t$. Với $f = \zeta$ mỗi số hạng bằng 1. Với $f = \zeta - \delta$ mỗi số hạng bằng 1 khi mọi bước đều ngặt và bằng 0 trong trường hợp còn lại. Một đa xích $s \le u \le t$ độ dài 2 là một cách chọn $u \in [s, t]$.
:::

## Các hàm khả nghịch

::: theorem thm:mob-incidence-inverse (Các hàm khả nghịch) {lean="none: thư viện này chỉ có nghịch đảo của hàm zeta, chưa có tiêu chuẩn cho một hàm bất kỳ"}
Cho $P$ là một tập sắp thứ tự hữu hạn địa phương và $f \in I(P)$. Khi đó $f$ có nghịch đảo trong $I(P)$ khi và chỉ khi $f(s, s) \ne 0$ với mọi $s \in P$. Nghịch đảo $g$ là duy nhất, với $f g = g f = \delta$, và các giá trị của nó suy ra từ $g(s, s) = 1/f(s, s)$ và
$$ g(s, t) = -\frac{1}{f(s, s)} \sum_{s < u \le t} f(s, u) \, g(u, t) \quad \text{với } s < t . $$ {#eq:mob-inverse}
:::

::: proof
Nếu $f g = \delta$, thì $f(s, s) g(s, s) = (f g)(s, s) = 1$, nên $f(s, s) \ne 0$.

Bây giờ giả sử $f(s, s) \ne 0$ với mọi $s$. Định nghĩa $g(s, t)$ bằng @eq:mob-inverse, quy nạp theo số phần tử của $[s, t]$. Vế phải chỉ dùng các $g(u, t)$ với $[u, t] \subset [s, t]$, đã được định nghĩa. Phương trình @eq:mob-inverse nói rằng $(f g)(s, t) = 0$ với $s < t$, và $g(s, s) = 1/f(s, s)$ nói rằng $(f g)(s, s) = 1$. Vậy $f g = \delta$. Tương tự, một hệ thức truy hồi ở phía trái cho một $h$ với $h f = \delta$. Khi đó $h = h (f g) = (h f) g = g$, nên $g$ là nghịch đảo hai phía. Nếu $g'$ là một nghịch đảo khác, thì $g' = g' (f g) = (g' f) g = g$.
:::

Với một tập sắp thứ tự hữu hạn, định lý là một sự kiện của A1 nhìn từ góc mới: một ma trận tam giác trên khả nghịch khi và chỉ khi đường chéo của nó không có số không, và nghịch đảo lại là tam giác trên. Điểm mới là nghịch đảo có cùng mẫu số không, nên nó nằm trong $I(P)$, và công thức áp dụng được cho các tập sắp thứ tự vô hạn.

::: example ex:mob-zeta-d12 (Ma trận zeta của các ước của 12)
Liệt kê các ước của 12 thành $1, 2, 3, 4, 6, 12$. Khi đó $\zeta$ là ma trận bên trái của @fig:mob-incidence-matrix. Nghịch đảo của nó, ma trận bên phải, được tính từng hàng từ @eq:mob-inverse với $f = \zeta$. Mục sau đặt tên cho nó.
:::

::: figure fig:mob-incidence-matrix {fig=d2-mob-incidence-matrix width=1.0}
Hàm zeta và nghịch đảo của nó trên các ước của 12, dưới dạng ma trận $6 \times 6$ với các hàng và cột theo thứ tự $1, 2, 3, 4, 6, 12$. Các phần tử nằm ngoài các đoạn bằng 0 và được để trống. Các phần tử tô màu của nghịch đảo là các giá trị $\mu(1, d)$, các số Möbius cổ điển $1, -1, -1, 0, 1, 0$.
:::

::: check chk:mob-incidence
1. Tính $\zeta^2(1, 12)$ và $(\zeta - \delta)^2(1, 12)$ trong $D_{12}$, và liệt kê các xích mà số thứ hai đếm.
2. Cho $P$ là xích $C_n$. $\zeta^k(0, n)$ bằng bao nhiêu?
3. Trên xích $C_n$, cho $f(i, i) = 1$, $f(i, i + 1) = -1$ và $f(i, j) = 0$ với $j \ge i + 2$. Kiểm tra rằng $\zeta f = \delta$.
:::
