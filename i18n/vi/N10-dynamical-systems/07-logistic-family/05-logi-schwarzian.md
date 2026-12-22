---
title: Đạo hàm Schwarz
source: content/N10-dynamical-systems/07-logistic-family/05-logi-schwarzian.md
source_hash: "895b89f9"
translator: agent
reviewed_by: ""
---

Biểu đồ rẽ nhánh cho thấy nhiều nhất một chu trình hút với mỗi $\mu$, và nó tìm chu trình đó bằng cách theo dõi quỹ đạo của $\frac12$. Không điều nào trong hai điều này đúng với mọi ánh xạ trơn của một khoảng. Cả hai đều đúng với ánh xạ logistic, vì một tổ hợp nhất định các đạo hàm của nó là âm. Singer tìm ra tổ hợp này năm 1978 [@singer1978].

## Đạo hàm Schwarz

::: definition def:logi-schwarzian (Đạo hàm Schwarz)
Cho $f$ là một hàm $C^3$ trên một khoảng. Tại một điểm $x$ với $f'(x) \ne 0$, **đạo hàm Schwarz** của $f$ là
$$ S f(x) = \frac{f'''(x)}{f'(x)} - \frac32 \left( \frac{f''(x)}{f'(x)} \right)^2 . $$ {#eq:logi-schwarzian}
:::

Với ánh xạ logistic, $f_\mu'(x) = \mu (1 - 2x)$, $f_\mu'' = -2\mu$ và $f_\mu''' = 0$, nên
$$ S f_\mu(x) = -\frac32 \cdot \frac{4}{(1 - 2x)^2} = -\frac{6}{(1 - 2x)^2} < 0 $$
với $x \ne \frac12$, với mọi $\mu$. Mọi đa thức bậc ít nhất $2$ có đạo hàm chỉ có nghiệm thực đều có $S f < 0$ (@exr:logi-schwarzian-examples). Một ánh xạ Möbius $(ax + b)/(cx + d)$ có $S f = 0$, và $S f$ đo xem $f$ cách một ánh xạ như vậy bao xa.

Với $N = f''/f' = (\log |f'|)'$ định nghĩa trở thành
$$ S f = N' - \tfrac12 N^2 , $$ {#eq:logi-schwarzian-n}
vì $N' = f'''/f' - (f''/f')^2$. Dạng này làm cho phép tính tiếp theo ngắn gọn.

::: proposition prop:logi-schwarzian-composition (Đạo hàm Schwarz của một hàm hợp)
Cho $f$ và $g$ là $C^3$, và cho $f'(x) \ne 0$ và $g'(f(x)) \ne 0$. Khi đó
$$ S(g \circ f)(x) = S g(f(x)) \, f'(x)^2 + S f(x) . $$ {#eq:logi-composition}
Đặc biệt, nếu $S f < 0$ và $S g < 0$ ở mọi nơi chúng được xác định, thì $S(g \circ f) < 0$, và $S(f^n) < 0$ với mọi $n \ge 1$ tại các điểm mà $(f^n)' \ne 0$.
:::

::: proof
Cho $h = g \circ f$. Theo quy tắc dây chuyền (@thm:chain-rule), $\log |h'| = \log |g' \circ f| + \log |f'|$, và lấy đạo hàm cho
$$ N_h = (N_g \circ f) \, f' + N_f . $$
Lấy đạo hàm lần nữa, dùng $(N_g \circ f)' = (N_g' \circ f) f'$ và $f'' = N_f f'$:
$$ N_h' = (N_g' \circ f) \, f'^2 + (N_g \circ f) \, N_f f' + N_f' . $$
Ngoài ra $\frac12 N_h^2 = \frac12 (N_g \circ f)^2 f'^2 + (N_g \circ f) N_f f' + \frac12 N_f^2$. Trừ hai đẳng thức, các số hạng ở giữa triệt tiêu, và @eq:logi-schwarzian-n cho @eq:logi-composition. Nếu $S g < 0$ và $S f < 0$, cả hai số hạng ở vế phải đều âm. Khẳng định với $f^n$ suy ra bằng quy nạp, vì $(f^n)'(x) \ne 0$ có nghĩa là $f'$ không triệt tiêu tại $x, f(x), \ldots, f^{n-1}(x)$.
:::

@fig:logi-schwarzian cho thấy $S f_\mu$ và $S(f_\mu^2)$. Hàm thứ hai có ba đáy, tại ba điểm tới hạn của $f_\mu^2$: điểm $\frac12$, và hai điểm mà $f_\mu$ ánh xạ tới $\frac12$.

::: figure fig:logi-schwarzian {fig=n10-logi-schwarzian panels=2 width=1.0}
Đạo hàm Schwarz trên thang lôgarit, từ $-1$ xuống tới $-10^4$. (a) $S f_\mu(x) = -6/(1 - 2x)^2$, như nhau với mọi $\mu$: nó bằng $-6$ tại hai đầu và dần tới $-\infty$ tại $\frac12$. (b) $S(f_\mu^2)$ với $\mu = 3.2$, được tính theo @eq:logi-composition. Nó âm ở mọi nơi nó được xác định, và nó dần tới $-\infty$ tại ba điểm tới hạn của $f_\mu^2$.
:::

## Nguyên lý cực tiểu

Một đạo hàm Schwarz âm kiểm soát hình dạng của $|f'|$.

::: lemma lem:logi-minimum (Nguyên lý cực tiểu)
Cho $f$ là $C^3$ trên một khoảng $J$ với $f' \ne 0$ và $S f < 0$ trên $J$. Khi đó $|f'|$ không có cực tiểu địa phương trong phần trong của $J$. Đặc biệt, trên một khoảng đóng $[u, v] \subseteq J$ hàm $|f'|$ chỉ đạt giá trị nhỏ nhất của nó tại $u$ hoặc $v$.
:::

::: proof
Giả sử $f' > 0$ trên $J$; nếu không thì thay $f$ bằng $-f$, hàm này có cùng đạo hàm Schwarz. Cho $x$ là một điểm trong mà tại đó $f'$ có một cực tiểu địa phương. Khi đó $f''(x) = 0$, và $S f(x) = f'''(x)/f'(x) < 0$ cho $f'''(x) < 0$. Vậy theo tiêu chuẩn đạo hàm cấp hai $f'$ có một cực đại địa phương ngặt tại $x$, mâu thuẫn với cực tiểu địa phương.
:::

## Định lý Singer

Cho $\{ q_0, \ldots, q_{m-1} \}$ là một chu trình hút của một ánh xạ liên tục $f$ của $[0, 1]$, sao cho mỗi $q_j$ là một điểm bất động hút của $f^m$ (@def:orb-attracting-point). *Miền hút* của $q_j$ là tập các điểm $x$ với $f^{mn}(x) \to q_j$ khi $n \to \infty$. Nó mở, vì nó là hợp các nghịch ảnh qua $f^{mn}$ của một lân cận $U$ của $q_j$ như trong @def:orb-attracting-point. *Miền hút trực tiếp* của chu trình là hợp các thành phần của các miền hút này chứa các điểm $q_j$.

::: theorem thm:logi-singer (Định lý Singer)
Cho $f \colon [0, 1] \to [0, 1]$ là $C^3$ với hữu hạn điểm tới hạn và $S f < 0$ tại mọi điểm khác. Khi đó miền hút trực tiếp của mọi chu trình hút của $f$ chứa một điểm tới hạn của $f$, hoặc điểm $0$, hoặc điểm $1$.
:::

::: proof
Cho $\{ q_0, \ldots, q_{m-1} \}$ là một chu trình hút, với $q_{j+1} = f(q_j)$, và cho $W_j$ là thành phần của miền hút của $q_j$ chứa $q_j$. Giả sử không $W_j$ nào chứa một điểm tới hạn của $f$, hay $0$ hay $1$. Ánh xạ $f$ đưa miền hút của $q_j$ vào miền hút của $q_{j+1}$, và $f(W_j)$ liên thông và chứa $q_{j+1}$, nên $f(W_j) \subseteq W_{j+1}$, với $W_m = W_0$. Cho $g = f^m$ và $W = W_0 = (a, b)$, một khoảng mở vì nó tránh $0$ và $1$. Khi đó $g(W) \subseteq W$, và $g' \ne 0$ trên $W$ theo quy tắc dây chuyền, vì $W, f(W), \ldots, f^{m-1}(W)$ không chứa điểm tới hạn nào. Vậy $g$ đơn điệu ngặt trên $W$, và $S g < 0$ ở đó theo @prop:logi-schwarzian-composition.

Đầu mút $a$ không nằm trong miền hút của $q_0$, và $g(a) \in [a, b]$ do tính liên tục. Nếu $g(a)$ nằm trong $W$, thì do tính liên tục một lân cận của $a$ sẽ được ánh xạ vào $W$ và sẽ nằm trong miền hút, và thành phần $W$ sẽ lớn hơn. Vậy $g(a) \in \{ a, b \}$, và tương tự $g(b) \in \{ a, b \}$. Vì $g$ đơn điệu ngặt trên $[a, b]$, nó ánh xạ $\{ a, b \}$ lên chính nó. Cho $h = g^2$. Nó tăng trên $[a, b]$, giữ cố định $a$, $q_0$ và $b$, và $S h < 0$ trên $W$. Trên $(a, q_0)$ ta có $h(x) > x$: nếu không, theo @lem:logi-monotone, quỹ đạo của $x$ dưới $h$ sẽ giảm tới một điểm bất động trong $[a, x]$, trong khi nó dần tới $q_0$. Tương tự $h(x) < x$ trên $(q_0, b)$. Theo định lý giá trị trung bình có $u \in (a, q_0)$ với $h'(u) = 1$ và $v \in (q_0, b)$ với $h'(v) = 1$.

Vì $q_0$ hút dưới $h$, $h'(q_0) \le 1$, theo @prop:orb-repelling. Nếu $h'(q_0) < 1$, thì $h'$ đạt giá trị nhỏ nhất của nó trên $[u, v]$ tại một điểm trong. Nếu $h'(q_0) = 1$, thì hoặc giá trị nhỏ nhất nhỏ hơn $1$ và đạt tại một điểm trong, hoặc nó bằng $1$ và đạt tại $q_0$. Cả hai trường hợp đều mâu thuẫn với @lem:logi-minimum.
:::

Với ánh xạ logistic, định lý có hai hệ quả, chúng biện minh cho @alg:logi-diagram.

::: corollary cor:logi-one-cycle (Một chu trình hút)
Cho $1 < \mu \le 4$. Khi đó $f_\mu$ có nhiều nhất một chu trình hút, và nếu nó có một chu trình như vậy, miền hút trực tiếp của chu trình chứa $\frac12$, nên quỹ đạo của $\frac12$ dần tới chu trình.
:::

::: proof
Điểm bất động $0$ đẩy, vì $f_\mu'(0) = \mu > 1$. Miền hút trực tiếp của một chu trình hút không thể chứa $0$, vì khi đó $0$ sẽ bị hút về chu trình, mà $0$ là một điểm bất động đẩy. Nó cũng không thể chứa $1$, vì khi đó $f_\mu(1) = 0$ sẽ nằm trong miền hút trực tiếp. Vậy theo @thm:logi-singer nó chứa điểm tới hạn duy nhất $\frac12$. Các miền hút trực tiếp của hai chu trình hút khác nhau thì rời nhau, nên có nhiều nhất một chu trình hút.
:::

Tại $\mu = 4$ quỹ đạo của $\frac12$ là $\frac12, 1, 0, 0, \ldots$, kết thúc tại điểm bất động đẩy. Vậy $f_4$ hoàn toàn không có chu trình hút. Giả thiết $S f < 0$ là quan trọng. Một hàm tăng có thể cắt đường chéo ba lần, với độ dốc nhỏ hơn $1$, lớn hơn $1$ và nhỏ hơn $1$. Lấy một ánh xạ của $[0, 1]$ với $f(0) = f(1) = 0$, $f'(0) > 1$, một điểm tới hạn và một nhánh tăng như vậy. Điểm bất động hút phía dưới của nó nằm giữa hai điểm bất động đẩy, nên miền hút trực tiếp của nó không chứa điểm tới hạn cũng không chứa đầu mút nào của $[0, 1]$. Theo @thm:logi-singer đạo hàm Schwarz của nó dương tại một điểm nào đó. @exr:logi-convex chứng tỏ rằng $S f < 0$ có nghĩa là $1/\sqrt{|f'|}$ lồi.

::: check chk:logi-schwarzian
1. Tính $S f$ với $f(x) = e^x$ và với $f(x) = x^3$, $x > 0$.
2. Cho $f$ có $S f < 0$. Dấu của $S(f^3)$ tại một điểm $x$ mà $(f^3)'(x) \ne 0$ là gì?
3. Tại $\mu = 3.2$, điểm nào của $[0, 1]$ nằm trong miền hút trực tiếp của chu trình $2$ điểm theo @cor:logi-one-cycle?
:::
