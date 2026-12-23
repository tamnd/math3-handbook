---
title: "Công thức d'Alembert"
source: content/N9-partial-differential-equations/06-wave-equation/02-pwv-dalembert.md
source_hash: "b6480a16"
translator: agent
reviewed_by: ""
---

## Sự tồn tại, tính duy nhất và sự phụ thuộc vào dữ kiện

Ta tìm $F$ và $G$ trong @eq:pwv-two-waves sao cho khớp với dữ kiện trên một dây vô hạn. Tại $t = 0$ ta cần $F + G = g$ và $c(F' - G') = h$. Điều kiện thứ hai cho $F - G = \frac1c H$ với một nguyên hàm $H$ của $h$. Do đó $F = \frac12 g + \frac{1}{2c} H$ và $G = \frac12 g - \frac{1}{2c} H$. Tổng của hai sóng là công thức của định lý sau.

::: theorem thm:pwv-dalembert (Công thức d'Alembert)
Cho $c > 0$, $g \in C^2(\mathbb{R})$ và $h \in C^1(\mathbb{R})$. Đặt
$$ u(x, t) = \frac{g(x + ct) + g(x - ct)}{2} + \frac{1}{2c} \int_{x - ct}^{x + ct} h(y) \, dy . $$ {#eq:pwv-dalembert}

1. Hàm $u$ thuộc lớp $C^2$ trên $\mathbb{R}^2$, và là nghiệm của $u_{tt} = c^2 u_{xx}$ với $u(x, 0) = g(x)$ và $u_t(x, 0) = h(x)$.
2. Cho $T > 0$. Trên $\mathbb{R} \times [0, T]$ không có nghiệm lớp $C^2$ nào khác với cùng dữ kiện này.
3. Cho $\tilde u$ là nghiệm ứng với dữ kiện $\tilde g \in C^2(\mathbb{R})$ và $\tilde h \in C^1(\mathbb{R})$. Khi đó với $0 \le t \le T$ và mọi $x$
$$ |u(x, t) - \tilde u(x, t)| \le \sup_{\mathbb{R}} |g - \tilde g| + T \sup_{\mathbb{R}} |h - \tilde h| . $$ {#eq:pwv-stability}
:::

::: lean thm:pwv-dalembert
:::

Đẳng thức @eq:pwv-dalembert là **công thức d'Alembert**. N8 có công thức này cho $c = 1$ (@prop:fpde-dalembert). Điều mới ở đây là ước lượng trên $[0, T]$ và, ở phần dưới, dữ kiện chỉ liên tục.

::: proof
*Phần 1.* Các hàm $F$ và $G$ ở trên thuộc lớp $C^2$, vì $H' = h$ thuộc lớp $C^1$. Vậy $u = F(x + ct) + G(x - ct)$ thuộc lớp $C^2$ và là nghiệm của phương trình. Tại $t = 0$ ta có $u = F + G = g$ và $u_t = c(F' - G') = H' = h$.

*Phần 2.* Gọi $w$ là hiệu của hai nghiệm. Hàm này thuộc lớp $C^2$ trên $\mathbb{R} \times [0, T]$ và là nghiệm của phương trình với $w = w_t = 0$ tại $t = 0$. Hàm $v = w_t + cw_x$ thuộc lớp $C^1$, và theo @eq:pwv-factors ta có $v_t - cv_x = 0$. Vậy đạo hàm của $s \mapsto v(x + ct - cs, s)$ bằng $0$ trên $[0, t]$, và
$$ v(x, t) = v(x + ct, 0) = w_t(x + ct, 0) + cw_x(x + ct, 0) = 0 . $$
Do đó $w_t + cw_x = 0$. Bây giờ đạo hàm của $s \mapsto w(x - ct + cs, s)$ bằng $0$, và $w(x, t) = w(x - ct, 0) = 0$.

*Phần 3.* Do tính tuyến tính, $u - \tilde u$ được cho bởi @eq:pwv-dalembert với $g - \tilde g$ và $h - \tilde h$. Trung bình của hai giá trị không vượt quá cận trên đúng. Khoảng lấy tích phân có độ dài $2ct$, nên số hạng thứ hai không vượt quá $\frac{2ct}{2c} \sup|h - \tilde h|$, và $t \le T$.
:::

Chứng minh tính duy nhất đi theo hai đường thẳng ngược về $t = 0$. Nó chỉ dùng nghiệm ở gần các đường thẳng này, nên không cần điều kiện nào về sự tăng của $u$ khi $|x|$ lớn. Thừa số $T$ trong phần 3 là cần thiết: với $g = 0$ và $h = 1$, nghiệm là $u = t$.

::: example ex:pwv-initial-speed (Vận tốc ban đầu bằng 1 trên một khoảng)
Cho $c = 1$ và $g = 0$, và cho $h = 1$ trên $[-1, 1]$ và $h = 0$ ở những chỗ khác. Công thức cho một nửa độ dài của phần $[x - t, x + t]$ nằm trong $[-1, 1]$. Khi $t < 1$, giá trị này là $u = t$ ở phần giữa $|x| \le 1 - t$. Khi $t \ge 1$ ta có
$$ u(x, t) = \begin{cases} 1 & \text{nếu } |x| \le t - 1 , \\ \frac12 (1 + t - |x|) & \text{nếu } t - 1 \le |x| \le t + 1 , \\ 0 & \text{nếu } |x| \ge t + 1 . \end{cases} $$
Chẳng hạn $u(3, 2) = 0$, $u(3, 3) = \frac12$ và $u(3, 4) = 1$. Dây tại $x = 3$ đứng yên cho đến thời điểm $2$, đi lên cho đến thời điểm $4$, rồi ở yên tại độ cao $1$. Nó không quay lại. Sau khi sóng đi qua, độ cao bằng $\frac12 \int_{\mathbb{R}} h$.
:::

## Dữ kiện không trơn

Vận tốc $h$ trong ví dụ này có bước nhảy, và hình dạng của một dây được gảy có một góc. Định lý không bao gồm những dữ kiện như vậy. Với chúng, công thức cho một nghiệm theo nghĩa nào?

::: proposition prop:pwv-generalized (Dữ kiện liên tục) {lean="none: Mathlib has no weak or generalized solutions of the wave equation with continuous data"}
Cho $g$ và $h$ liên tục trên $\mathbb{R}$, và cho $u$ xác định bởi @eq:pwv-dalembert với $t \ge 0$.

1. Cho $g_k \in C^2(\mathbb{R})$ và $h_k \in C^1(\mathbb{R})$ với $g_k \to g$ và $h_k \to h$, đều trên mỗi khoảng bị chặn. Khi đó các nghiệm $u_k$ ứng với các dữ kiện này dần tới $u$, đều trên mỗi tập con bị chặn của $\mathbb{R} \times [0, \infty)$.
2. Các hàm $g_k$ và $h_k$ như vậy tồn tại.
:::

::: proof
Với một điểm có $|x| \le R$ và $0 \le t \le T$, công thức chỉ dùng dữ kiện trên $I = [-R - cT, R + cT]$. Như trong phần 3 của định lý, tại đó $|u_k - u| \le \max_I |g_k - g| + T \max_I |h_k - h|$, và số này dần tới $0$. Với phần 2, gọi $g_k(x)$ là trung bình kép $k^2 \int_0^{1/k} \int_0^{1/k} g(x + y + z) \, dy \, dz$ và đặt $h_k(x) = k \int_0^{1/k} h(x + y) \, dy$. Các hàm này thuộc lớp $C^2$ và $C^1$. Chúng hội tụ đều trên các khoảng bị chặn, vì $g$ và $h$ liên tục đều trên các khoảng compact.
:::

Vậy $u$ là giới hạn của các nghiệm, và nó không phụ thuộc vào cách làm trơn dữ kiện. Ta gọi $u$ là *nghiệm suy rộng* ứng với dữ kiện $g$ và $h$. Hàm này liên tục và bằng $g$ tại $t = 0$, nhưng không nhất thiết có các đạo hàm trong phương trình. Ngay cả $u_t(x, 0) = h(x)$ cũng có thể sai tại một góc của $g$, vì $\frac{1}{2t}\big( g(x + ct) + g(x - ct) - 2g(x) \big)$ không nhất thiết dần tới $0$. Nếu $h$ bị chặn và có hữu hạn bước nhảy thì các tích phân vẫn hội tụ với các $h_k$ bị chặn thích hợp, và ta dùng cùng những từ ngữ đó.

## Miền phụ thuộc và miền ảnh hưởng

::: definition def:pwv-domains (Miền phụ thuộc, miền ảnh hưởng)
Cho $t > 0$. **Miền phụ thuộc** của điểm $(x, t)$ là khoảng $[x - ct, x + ct]$ của đường thẳng $t = 0$. **Miền ảnh hưởng** của một tập $K \subseteq \mathbb{R}$ của đường thẳng $t = 0$ là tập mọi điểm $(x, t)$ với $t \ge 0$ và $|x - y| \le ct$ với một $y \in K$ nào đó.
:::

::: lean def:pwv-domains
:::

@fig:pwv-domains vẽ cả hai. Giá trị $u(x, t)$ chỉ phụ thuộc vào dữ kiện trong miền phụ thuộc. Nếu $g$ và $h$ bằng $0$ bên ngoài $K$ thì $u = 0$ bên ngoài miền ảnh hưởng của $K$. Vậy không tín hiệu nào nhanh hơn $c$.

::: figure fig:pwv-domains {fig=n9-pwv-domains width=0.95}
Tốc độ là $c = 1$. (a) Miền phụ thuộc của $(3, 2)$ là $[1, 5]$. (b) Miền ảnh hưởng của $[1, 2]$ nằm giữa các đường thẳng $x = 1 - t$ và $x = 2 + t$.
:::

Tam giác trong phần (a) thuộc về điểm $(3, 2)$ theo một nghĩa mạnh hơn. Với mỗi điểm trong tam giác, miền phụ thuộc nằm trong $[1, 5]$. Vậy dữ kiện trên $[1, 5]$ xác định $u$ trên toàn bộ tam giác.

## Quy tắc hình bình hành

::: proposition prop:pwv-parallelogram (Quy tắc hình bình hành) {lean="none: needs the general solution F(x + ct) + G(x - ct) of the wave equation on an open set, which Mathlib does not have"}
Cho $W \subseteq \mathbb{R}^2$ mở và $u \in C^2(W)$. Khi đó $u$ là nghiệm của $u_{tt} = c^2 u_{xx}$ trên $W$ khi và chỉ khi
$$ u(x, t) + u\big( x + c(\alpha - \beta), \, t + \alpha + \beta \big) = u(x + c\alpha, \, t + \alpha) + u(x - c\beta, \, t + \beta) $$ {#eq:pwv-parallelogram}
với mọi $\alpha, \beta > 0$ và $(x, t)$ sao cho hình bình hành đóng có bốn đỉnh này nằm trong $W$.
:::

Các cạnh của hình bình hành là những đoạn của các đường thẳng $x \pm ct = \text{hằng số}$, như trong @fig:pwv-parallelogram. Với $u = F(x + ct)$, hai cặp đỉnh có giá trị bằng nhau, và quy tắc đúng. Điều đó cũng đúng với $G(x - ct)$. @exr:pwv-parallelogram yêu cầu chứng minh cả hai chiều.

::: figure fig:pwv-parallelogram {fig=n9-pwv-parallelogram width=0.6}
Quy tắc @eq:pwv-parallelogram với $c = 1$, $(x, t) = (2, 0.5)$, $\alpha = 1.5$ và $\beta = 1$. Tổng các giá trị tại hai điểm tô đặc bằng tổng tại hai điểm rỗng.
:::

Trong quy tắc không có đạo hàm nào, nên một hàm chỉ liên tục cũng có thể thỏa mãn nó. Các nghiệm suy rộng thỏa mãn quy tắc: nó chuyển qua giới hạn từ $u_k$. Ta lại dùng quy tắc này cho lược đồ nhảy cóc.

::: check chk:pwv-dalembert
1. Cho $c = 2$, $g(x) = x^2$ và $h(x) = x$. Tìm $u$, rồi kiểm tra phương trình và dữ kiện.
2. Dữ kiện bằng $0$ bên ngoài $[-1, 1]$, và $c = 1$. Dây tại $x = 10$ có thể chuyển động vào những thời điểm nào, nếu $h = 0$? Và nếu $h \ne 0$?
3. Dữ kiện $g$ của hai bài toán khác nhau không quá $0.01$, và dữ kiện $h$ khác nhau không quá $0.02$. Tại thời điểm $5$, hai nghiệm có thể cách nhau bao xa?
:::
