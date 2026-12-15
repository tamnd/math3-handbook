---
title: "Hai cỗ máy nối tiếp nhau"
source: content/S17-functions-and-graphs/05-composite-functions/01-fcomp-row.md
source_hash: "7b8ec6a1"
translator: agent
reviewed_by: ""
---

Cỗ máy của @fig:fcomp-opening có hai phần. Phần thứ nhất $f$ cộng thêm 3, và phần thứ hai $g$ bình phương. Đầu ra của $f$ là đầu vào của $g$. Trong mục này ta đặt tên cho dãy cỗ máy này và cho nó một tập xác định.

## Hàm hợp

::: definition def:fcomp-composition (Hàm hợp)
Cho $f$ và $g$ là các hàm số. Hàm hợp $g \circ f$ là hàm số có quy tắc
$$ (g \circ f)(x) = g\big(f(x)\big). $$
Tập xác định của nó là tập tất cả các $x$ thuộc tập xác định của $f$ sao cho $f(x)$ thuộc tập xác định của $g$.
:::

Ta đọc $g \circ f$ là “$g$ sau $f$”. Hàm số $g \circ f$ là một **hàm hợp**, và phép toán tạo ra nó từ $f$ và $g$ là phép lấy hàm hợp. Hàm số $f$ là hàm số bên trong, và $g$ là hàm số bên ngoài. Hàm số bên trong tác động trước, mặc dù ta viết nó ở bên phải. Thứ tự này đến từ công thức $g(f(x))$: đầu vào $x$ đi vào $f$ trước, và $f(x)$ đi vào $g$.

Tập xác định trong định nghĩa chứa đúng những đầu vào mà cả hai cỗ máy đều làm việc được. Số $x$ phải đi vào được $f$, và đầu ra $f(x)$ phải đi vào được $g$. Khi $f$ và $g$ có tập xác định $\mathbb{R}$, hàm hợp $g \circ f$ cũng có tập xác định $\mathbb{R}$.

::: example ex:fcomp-formulas (Hàm hợp từ công thức)
Cho $f(x) = x + 3$ và $g(x) = x^2$. Khi đó
$$ (g \circ f)(x) = g(x + 3) = (x + 3)^2, \qquad (f \circ g)(x) = f(x^2) = x^2 + 3. $$
Với $x = 2$, hàm thứ nhất cho $25$ và hàm thứ hai cho $7$. Để tính $g(x + 3)$, ta đặt toàn bộ biểu thức $x + 3$ vào chỗ của biến trong quy tắc của $g$. Dấu ngoặc quanh $x + 3$ là cần thiết.
:::

Một quy tắc như $g(x) = x^2$ dùng chữ $x$ làm chỗ giữ chỗ. Quy tắc nói “bình phương đầu vào”, và tên của đầu vào không quan trọng. Vậy $g(u) = u^2$ và $g(t) = t^2$ mô tả cùng một hàm số. Khi ta lấy hàm hợp, chỗ giữ chỗ của $g$ nhận đầu ra của $f$.

## Hàm hợp từ bảng và mũi tên

Một hàm số trên một tập hữu hạn có thể được cho bằng một bảng hoặc bằng các mũi tên. Ta lấy hàm hợp của những hàm số như vậy với từng đầu vào một.

::: example ex:fcomp-arrows (Hàm hợp bằng mũi tên)
Cho $f$ và $g$ là các hàm số trên tập $\{1, 2, 3, 4\}$ với các giá trị sau.

| $x$ | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| $f(x)$ | 2 | 3 | 3 | 1 |
| $g(x)$ | 4 | 1 | 2 | 4 |

Với $g \circ f$, ta đi theo mũi tên của $f$ rồi theo mũi tên của $g$, như trong @fig:fcomp-arrows. Vậy $(g \circ f)(1) = g(2) = 1$, $(g \circ f)(2) = g(3) = 2$, $(g \circ f)(3) = g(3) = 2$ và $(g \circ f)(4) = g(1) = 4$. Theo thứ tự kia, $(f \circ g)(1) = f(4) = 1$, $(f \circ g)(2) = f(1) = 2$, $(f \circ g)(3) = f(2) = 3$ và $(f \circ g)(4) = f(4) = 1$.
:::

::: figure fig:fcomp-arrows {fig=s17-fcomp-arrows width=0.8}
Các mũi tên của $f$ (bên trái) và của $g$ (bên phải) trên tập $\{1, 2, 3, 4\}$. Để tìm $(g \circ f)(x)$, hãy đi theo một mũi tên của $f$ rồi một mũi tên của $g$.
:::

## Hàm hợp từ đồ thị

Khi $f$ và $g$ được cho bằng đồ thị, ta đọc $f(x)$ từ đồ thị của $f$. Rồi ta tìm số này trên trục $x$ của đồ thị của $g$, và đọc giá trị của $g$ ở đó.

::: example ex:fcomp-read (Đọc một hàm hợp từ đồ thị)
Các đồ thị của $f$ và $g$ trong @fig:fcomp-read gồm các đoạn thẳng. Đồ thị của $f$ đi qua $(0, 1)$, $(2, 3)$ và $(4, 2)$. Đồ thị của $g$ đi qua $(0, 4)$, $(2, 0)$ và $(4, 2)$.

Với $(g \circ f)(0)$, ta đọc được $f(0) = 1$. Trên đoạn thẳng của $g$ từ $(0, 4)$ tới $(2, 0)$, hệ số góc là $-2$, nên $g(1) = 2$. Vậy $(g \circ f)(0) = 2$. Tương tự, $(g \circ f)(4) = g(2) = 0$ và $(f \circ g)(2) = f(0) = 1$.
:::

::: figure fig:fcomp-read {fig=s17-fcomp-read width=1}
(a) Đồ thị của $f$. (b) Đồ thị của $g$. Đường nét đứt đọc ra $(g \circ f)(0)$: đi từ $x = 0$ lên tới đồ thị của $f$ cho $f(0) = 1$, và đi từ 1 trên trục của hình (b) tới đồ thị của $g$ cho $g(1) = 2$.
:::

## Các phép biến đổi của Chương 2 là các hàm hợp

Các phép biến đổi của Chương 2 thay đổi một hàm số bằng những cỗ máy đơn giản. Gọi $s_c(x) = x + c$ là cỗ máy cộng thêm $c$, và gọi $m_a(x) = ax$ là cỗ máy nhân với $a$.

::: proposition prop:fcomp-moves (Các phép biến đổi là các hàm hợp)
Cho $f$ là một hàm số, và cho $a$, $c$, $h$ và $k$ là các số. Với mọi $x$ mà các vế phải xác định:

1. $f(x) + k = (s_k \circ f)(x)$ và $a f(x) = (m_a \circ f)(x)$;
2. $f(x - h) = (f \circ s_{-h})(x)$ và $f(ax) = (f \circ m_a)(x)$.
:::

::: proof
Theo @def:fcomp-composition, $(s_k \circ f)(x) = s_k\big(f(x)\big) = f(x) + k$ và $(m_a \circ f)(x) = m_a\big(f(x)\big) = a f(x)$. Tương tự, $(f \circ s_{-h})(x) = f\big(s_{-h}(x)\big) = f(x - h)$ và $(f \circ m_a)(x) = f(ax)$.
:::

Vậy một phép biến đổi các đầu ra đặt một cỗ máy sau $f$, ở bên trái của $f$. Một phép biến đổi các đầu vào đặt một cỗ máy trước $f$, ở bên phải của $f$. Điều này giải thích một quy tắc của Chương 2. Một phép biến đổi các đầu ra tác động lên $y$ theo đúng hướng ta chờ đợi, vì nó tác động sau $f$. Một phép biến đổi các đầu vào tác động lên $x$ theo hướng ngược lại: cỗ máy $s_{-h}$ đến trước, và điểm cho giá trị cũ $f(p)$ bây giờ nằm tại $x = p + h$.

::: pitfall pit:fcomp-product (Hàm hợp không phải là phép nhân)
Hàm hợp $g \circ f$ không phải là tích của $g$ và $f$. Với $f(x) = x + 3$ và $g(x) = x^2$, hàm hợp là $(g \circ f)(x) = (x + 3)^2$, còn tích là $g(x) f(x) = x^2(x + 3)$. Tại $x = 1$, hàm thứ nhất cho 16 và hàm thứ hai cho 4.
:::

::: check chk:fcomp-row
1. Cho $f(x) = 2x - 5$ và $g(x) = x^2 + x$. Tìm $(g \circ f)(3)$, $(f \circ g)(3)$ và một công thức cho $g \circ f$.
2. Dùng bảng của @ex:fcomp-arrows để tìm $(f \circ f)(x)$ và $(g \circ g)(x)$ với $x = 1, 2, 3, 4$.
3. Dùng @fig:fcomp-read để tìm $(g \circ f)(2)$ và $(f \circ g)(4)$.
4. Viết $f(3x) - 1$ thành hàm hợp của $f$ với các cỗ máy $s_c$ và $m_a$.
:::
