---
title: "Góc thấp nói gì"
source: content/A10-homological-algebra/08-spectral-sequences/05-spsq-five-term.md
source_hash: "09b71348"
translator: agent
reviewed_by: ""
---

Trong nhiều bài toán, ta không biết các vi phân, nhưng phần lớn các vị trí bằng $0$. Khi đó dạng của trang cho các dãy khớp. Mục này có ba dãy như vậy. Hai trong số đó đến từ các dãy khớp
$$ 0 \to E_\infty^{p,q} \to E_r^{p,q} \xrightarrow{\ d_r\ } E_r^{p+r,\,q-r+1} \to E_\infty^{p+r,\,q-r+1} \to 0 $$ {#eq:spsq-one-differential}
của một vi phân $d_r$, nếu từ trang $r$ trở đi không vi phân nào khác tại hai đầu của nó có thể khác không. Ta nối chúng với các dãy của các tầng của $H$.

## Năm số hạng

::: theorem thm:spsq-five-term (Dãy khớp năm số hạng) {lean="none: phát biểu dùng sự hội tụ của một dãy phổ về một giới hạn có lọc, mà Mathlib không có"}
Cho $E_2^{p,q} \Rightarrow H^{p+q}$ ở góc phần tư thứ nhất. Dãy
$$ 0 \to E_2^{1,0} \to H^1 \to E_2^{0,1} \xrightarrow{\ d_2\ } E_2^{2,0} \to H^2 $$ {#eq:spsq-five-term}
là khớp. Các cấu xạ khác $d_2$ là các cấu xạ cạnh.
:::

::: proof
Theo @prop:spsq-first-quadrant, $E_\infty^{1,0} = E_2^{1,0}$, và các vị trí $(0, 1)$ và $(2, 0)$ không thay đổi sau trang $3$. Vi phân $d_2\colon E_2^{0,1} \to E_2^{2,0}$ là vi phân duy nhất đi ra từ $(0, 1)$ hoặc đi đến $(2, 0)$ và có thể khác không. Không vi phân nào đi đến $(0, 1)$ từ bên trái, và không vi phân nào đi ra từ $(2, 0)$. Vậy @eq:spsq-one-differential cho nó là khớp. Theo @eq:spsq-first-quadrant-filtration có dãy khớp
$$ 0 \to E_\infty^{1,0} \to H^1 \to E_\infty^{0,1} \to 0 , $$
và $E_\infty^{2,0} \cong F^2H^2$ là một vật con của $H^2$. Vậy hạt nhân của $H^1 \to E_2^{0,1}$ là $E_2^{1,0}$, và ảnh của nó là $\ker d_2$. Hạt nhân của $E_2^{2,0} \to H^2$ là $\operatorname{im} d_2$.
:::

Đây là **dãy khớp năm số hạng**. @fig:spsq-five-term cho thấy góc này. Dãy dừng ở $H^2$, vì $H^2$ có thêm hai tầng nữa. @exr:spsq-seven-term tìm thêm hai số hạng.

::: figure fig:spsq-five-term {fig=a10-spsq-five-term width=0.95}
Góc thấp của trang $2$. Bậc toàn phần $1$ có hai vị trí, và $d_2$ là vi phân duy nhất chạm vào các vị trí của dãy.
:::

## Hai hàng

::: proposition prop:spsq-two-rows (Hai hàng) {lean="none: phát biểu dùng sự hội tụ của một dãy phổ về một giới hạn có lọc, mà Mathlib không có"}
Cho $E_2^{p,q} \Rightarrow H^{p+q}$ ở góc phần tư thứ nhất, và cho $s \geq 1$ sao cho $E_2^{p,q} = 0$ với $q \notin \{0, s\}$. Khi đó có một dãy khớp dài
$$ \cdots \to E_2^{n,0} \to H^n \to E_2^{n-s,s} \xrightarrow{\ d_{s+1}\ } E_2^{n+1,0} \to H^{n+1} \to \cdots . $$ {#eq:spsq-two-rows}
:::

::: proof
Một $d_r$ khác không phải đi từ hàng $s$ đến hàng $0$, nên $s - r + 1 = 0$ và $r = s + 1$. Vậy $E_{s+1} = E_2$ và $E_{s+2} = E_\infty$, và @eq:spsq-one-differential đúng với $d_{s+1}\colon E_2^{n-s,s} \to E_2^{n+1,0}$. Đường chéo của $H^n$ có hai vị trí $(n - s, s)$ và $(n, 0)$. Vậy
$$ 0 \to E_\infty^{n,0} \to H^n \to E_\infty^{n-s,s} \to 0 $$
là khớp. Nối các dãy này lại với mọi $n$. Ảnh của $H^n \to E_2^{n-s,s}$ là $E_\infty^{n-s,s} = \ker d_{s+1}$. Hạt nhân của $E_2^{n+1,0} \to H^{n+1}$ là hạt nhân của $E_2^{n+1,0} \to E_\infty^{n+1,0}$, bằng $\operatorname{im} d_{s+1}$. Hạt nhân của $H^n \to E_2^{n-s,s}$ là $E_\infty^{n,0}$, ảnh của $E_2^{n,0}$.
:::

@fig:spsq-two-rows cho thấy trường hợp $s = 2$.

::: figure fig:spsq-two-rows {fig=a10-spsq-two-rows width=0.95}
Một trang với các hàng $0$ và $2$. Chỉ $d_3$ có thể khác không. Đường đi có màu là một phần của dãy khớp dài: từ $E_2^{3,0}$ đến $H^3$, đến $E_2^{1,2}$, và qua $d_3$ đến $E_2^{4,0}$.
:::

::: example ex:spsq-two-rows (Từ câu trả lời đến trang)
Một dãy phổ ở góc phần tư thứ nhất gồm các không gian vectơ trên $K$ có hai hàng bằng nhau, $E_2^{p,0} \cong E_2^{p,2} \cong V^p$, và mọi hàng khác bằng $0$. Giới hạn của nó là $H^0 = K$, và $H^n = 0$ với $n > 0$. Các $V^p$ là gì?

Theo @eq:spsq-two-rows với $s = 2$, nhóm $E_2^{n,0} = V^n$ đứng giữa $E_2^{n-3,2} = V^{n-3}$ và $H^n$. Với $n = 0$ dãy cho $V^0 \cong H^0 = K$. Với $n = 1$ và $n = 2$ nhóm $V^{n-3}$ bằng $0$, nên $V^n$ là một không gian con của $H^n = 0$. Với $n \geq 3$ các số hạng $H^{n-1}$ và $H^n$ bằng $0$, nên $d_3\colon V^{n-3} \to V^n$ là một đẳng cấu. Vậy
$$ V^p \cong K \ \text{ với } \ p = 0, 3, 6, \dots , \qquad V^p = 0 \ \text{ với mọi giá trị khác của } p . $$
Một dãy phổ như vậy tồn tại. Theo phần cuối của chứng minh của @prop:spsq-adapted, một tổng trực tiếp của các cặp $x \mapsto y$ và một phần tử đơn lẻ cho dãy phổ đó.
:::

Vậy một giới hạn đã biết, ở đây là $0$ ở mọi bậc dương, quyết định các vi phân.

## Hai cột, và một phép đếm

::: proposition prop:spsq-two-columns (Hai cột) {lean="none: phát biểu dùng sự hội tụ của một dãy phổ về một giới hạn có lọc, mà Mathlib không có"}
Cho $E_2^{p,q} \Rightarrow H^{p+q}$ là một dãy phổ với $E_2^{p,q} = 0$ với $p \notin \{0, 1\}$. Với mọi $n$ có một dãy khớp
$$ 0 \to E_2^{1,n-1} \to H^n \to E_2^{0,n} \to 0 . $$ {#eq:spsq-two-columns}
:::

@exr:spsq-two-columns yêu cầu chứng minh. Định lý hệ số phổ dụng và định lý Künneth trong Chương 5 có dạng này, và Chương 9 tìm lại chúng theo cách này.

Nếu chỉ có hữu hạn vị trí khác không, và chúng là các không gian vectơ hữu hạn chiều, thì
$$ \sum_{p,q} (-1)^{p+q} \dim E_r^{p,q} = \sum_n (-1)^n \dim H^n $$ {#eq:spsq-euler}
với mỗi trang $r$ (@exr:spsq-euler). Vậy trang này xác định *đặc trưng Euler* của giới hạn, ngay cả khi không biết vi phân nào. Với phức của @sec:spsq-opening, @eq:spsq-euler cho $0$ trên mỗi trang.

::: check chk:spsq-five-term
1. Trong @eq:spsq-five-term, cho $H^1 = H^2 = 0$. Suy ra điều gì về $E_2$?
2. Viết ra @eq:spsq-two-rows với $s = 1$ và $n = 0, 1$. So sánh nó với dãy năm số hạng.
3. Trang $2$ ở góc phần tư thứ nhất có $\dim E_2^{0,0} = \dim E_2^{2,1} = 1$ và $\dim E_2^{0,2} = 2$, và mọi vị trí khác bằng $0$. Tìm số chiều của mọi $H^n$ trong mọi trường hợp có thể.
:::
