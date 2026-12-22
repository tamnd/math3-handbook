---
title: "Phép thay đổi tỉ lệ cho phép những gì"
source: content/N11-elliptic-equations/02-sobolev-embeddings/01-esm-opening.md
source_hash: "efca8d90"
translator: agent
reviewed_by: ""
---

## Một phép thử cho mọi bất đẳng thức

Giả sử có người khẳng định bất đẳng thức
$$ \lVert u \rVert_{L^q(\mathbb{R}^n)} \le C \lVert \nabla u \rVert_{L^p(\mathbb{R}^n)} \qquad\text{với mọi } u \in C_c^\infty(\mathbb{R}^n) , $$ {#eq:esm-claim}
với một hằng số $C$. Trước khi tìm cách chứng minh, ta hãy thử nó. Cho $u$ là một hàm thử khác $0$, và đặt $u_r(x) = u(rx)$ với $r > 0$. Khi $r > 1$, đồ thị bị ép về phía $0$. Phép đổi biến $y = rx$ cho
$$ \lVert u_r \rVert_{L^q} = r^{-n/q} \lVert u \rVert_{L^q} , \qquad \lVert \nabla u_r \rVert_{L^p} = r^{1 - n/p} \lVert \nabla u \rVert_{L^p} , $$ {#eq:esm-scaling}
vì $\nabla u_r(x) = r (\nabla u)(rx)$. Khẳng định trên phải đúng với mọi $u_r$ với cùng một $C$.

::: proposition prop:esm-scaling (Phép thay đổi tỉ lệ xác định số mũ)
Cho $1 \le p, q < \infty$, và giả sử @eq:esm-claim đúng với một hằng số $C$. Khi đó $p < n$ và
$$ \frac1q = \frac1p - \frac1n . $$ {#eq:esm-exponent-relation}
:::

::: proof
Lấy một hàm thử $u \ne 0$. Khi đó cũng có $\nabla u \ne 0$, vì $u$ không phải là hằng số. Áp dụng khẳng định trên cho $u_r$ và dùng @eq:esm-scaling, ta được $\lVert u \rVert_{L^q} \le C \, r^{1 - n/p + n/q} \, \lVert \nabla u \rVert_{L^p}$ với mọi $r > 0$. Nếu số mũ của $r$ dương, cho $r \to 0$. Nếu số mũ đó âm, cho $r \to \infty$. Trong cả hai trường hợp ta được $\lVert u \rVert_{L^q} = 0$, và điều này vô lý. Vậy $1 - \frac np + \frac nq = 0$. Đây là @eq:esm-exponent-relation, và $\frac1q > 0$ cho $p < n$.
:::

::: definition def:esm-sobolev-exponent (Số mũ Sobolev)
Cho $1 \le p < n$. **Số mũ Sobolev** của $p$ khi số chiều là $n$ là
$$ p^* = \frac{np}{n - p} , \qquad\text{nên}\qquad \frac{1}{p^*} = \frac1p - \frac1n . $$ {#eq:esm-pstar}
:::

Mỗi đạo hàm thuộc $L^p$ ứng với một bước $\frac1n$ trên thang các số $\frac1q$. Phần tăng thêm $p^* - p = \frac{p^2}{n - p}$ lớn khi $p$ gần $n$, và nhỏ khi số chiều lớn. @fig:esm-exponents vẽ $p^*$ với $n = 2$, $3$ và $4$.

::: figure fig:esm-exponents {fig=n11-esm-exponents width=0.8}
Số mũ $p^* = \frac{np}{n-p}$ như một hàm của $p$ với $n = 2, 3, 4$. Mỗi đường cong bắt đầu tại $(1, \frac{n}{n-1})$ và tiến tới $\infty$ tại $p = n$. Các điểm được đánh dấu ứng với $p = 2$: $2^* = 6$ khi $n = 3$, và $2^* = 4$ khi $n = 4$. Khi $n = 2$ và $p = 2$, không có $p^*$. Đường nét đứt là $q = p$.
:::

::: example ex:esm-three (Năng lượng hữu hạn trong không gian)
Cho $n = 3$ và $p = 2$. Khi đó $2^* = \frac{3 \cdot 2}{3 - 2} = 6$. Vậy bất đẳng thức duy nhất thuộc loại này cho năng lượng là
$$ \Big( \int_{\mathbb{R}^3} u^6 \, dx \Big)^{1/6} \le C \Big( \int_{\mathbb{R}^3} |\nabla u|^2 \, dx \Big)^{1/2} , $$
và mục sau sẽ chứng minh nó. Lũy thừa bậc sáu là lý do khiến phương trình $-\Delta u = u^5$ đặc biệt trong không gian ba chiều: $u^5$ là đạo hàm của $\frac16 u^6$.
:::

## Không có số mũ nào vượt quá số mũ Sobolev

Phép thay đổi tỉ lệ tạo ra một dãy hàm vi phạm một bất đẳng thức sai. Một hàm duy nhất cũng có thể làm được điều đó.

::: example ex:esm-power-sharp (Các lũy thừa của $|x|$)
Cho $1 \le p < n$ và $q > p^*$. Khi đó $\frac nq < \frac{n}{p^*} = \frac np - 1$, nên ta chọn được $a$ với $\frac nq < a < \frac np - 1$. Theo @prop:esb-powers, hàm $u(x) = |x|^{-a}$ thuộc $W^{1,p}(B_1)$, vì $(a + 1) p < n$. Nhưng $aq > n$, nên $u \notin L^q(B_1)$ theo @prop:cvar-power-integrable. Với $n = 3$, $p = 2$ và $q = 7$ thì có thể lấy $a = 0.45$, vì $\frac37 < 0.45 < \frac12$.
:::

Nếu ta cho phép cả chuẩn của $u$ ở vế phải thì có thể có thêm nhiều số mũ. Giả sử $\lVert u \rVert_{L^q} \le C ( \lVert u \rVert_{L^p} + \lVert \nabla u \rVert_{L^p} )$ với mọi hàm thử. Với $u_r$, bất đẳng thức này trở thành
$$ r^{-n/q} \lVert u \rVert_{L^q} \le C \big( r^{-n/p} \lVert u \rVert_{L^p} + r^{1 - n/p} \lVert \nabla u \rVert_{L^p} \big) . $$
Khi $r \to 0$, số hạng thứ nhất ở vế phải lớn hơn, và ta cần $q \ge p$. Khi $r \to \infty$, số hạng thứ hai lớn hơn, và ta cần $\frac1q \ge \frac1p - \frac1n$. Vậy các ứng viên là các số $q$ từ $p$ tới $p^*$. Điều kiện $q \ge p$ liên quan tới những hàm trải rộng trên một vùng lớn. Trên một tập bị chặn, nó biến mất. Điều kiện $q \le p^*$ liên quan tới các đỉnh hẹp. Nó vẫn còn trên mọi tập.

::: check chk:esm-opening
Với những $q$ nào thì $\lVert u \rVert_{L^q} \le C \lVert \nabla u \rVert_{L^1}$ có thể đúng với mọi hàm thử trên $\mathbb{R}^2$? @eq:esm-scaling nói gì về $\lVert u \rVert_{L^2} \le C \lVert \nabla u \rVert_{L^2}$ trên $\mathbb{R}^n$?
:::
