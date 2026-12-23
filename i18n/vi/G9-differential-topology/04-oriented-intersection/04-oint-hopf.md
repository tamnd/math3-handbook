---
title: "Định lý Hopf về bậc"
source: content/G9-differential-topology/04-oriented-intersection/04-oint-hopf.md
source_hash: "73a58f1b"
translator: agent
reviewed_by: ""
---

Hai ánh xạ đồng luân vào $S^n$ có cùng bậc. Năm 1927 Hopf chứng minh rằng điều ngược lại cũng đúng, nên chỉ một số nguyên là đủ để phân loại [@hopf1927c]. Kế hoạch của chứng minh dễ phát biểu: đưa các không điểm của một ánh xạ vào một quả cầu, và cho chúng khử lẫn nhau ở đó.

## Di chuyển các điểm

::: lemma lem:oint-move-points (Di chuyển các điểm) {lean="none: Mathlib không có phát biểu như vậy cho đa tạp"}
Cho $N$ là một đa tạp liên thông có số chiều $n \geq 1$, không có biên. Cho $x_1, \dots, x_r$ là các điểm khác nhau của $N$, và $y_1, \dots, y_r$ là các điểm khác nhau của $N$. Giả sử $n \geq 2$ hoặc $r = 1$. Khi đó có một tập compact $K \subseteq N$ và một ánh xạ trơn $\Phi \colon [0, 1] \times N \to N$, $\phi_t = \Phi(t, \cdot)$, sao cho

1. mỗi $\phi_t$ là một vi phôi, $\phi_0$ là ánh xạ đồng nhất, và $\phi_t(x) = x$ với mọi $t$ và mọi $x \notin K$;
2. $\phi_1(x_i) = y_i$ với $i = 1, \dots, r$.
:::

::: proof
*Một điểm.* Ta nói $x$ có quan hệ với $y$ nếu có một họ như vậy với $\phi_1(x) = y$. Hai họ $\phi_t$ và $\psi_t$ có hợp thành $\psi_t \circ \phi_t$. Họ $\phi_t^{-1}$ trơn theo $(t, x)$, nhờ định lý hàm ngược cho $(t, x) \mapsto (t, \phi_t(x))$. Vậy đây là một quan hệ tương đương. Với mỗi điểm $\mathbf{v}$ gần $x = \mathbf{0}$ trong một bản đồ, chứng minh của @lem:pou-homogeneity cho họ $\phi_t(\mathbf{x}) = \mathbf{x} + t\beta(\mathbf{x})\mathbf{v}$ với một hàm bướu $\beta$. Đây là các vi phôi, là ánh xạ đồng nhất ở bên ngoài một tập compact, và $\phi_1(\mathbf{0}) = \mathbf{v}$. Vậy các lớp tương đương là các tập mở. Vì $N$ liên thông, chỉ có một lớp.

*Nhiều điểm, $n \geq 2$.* Ta di chuyển lần lượt từng điểm. Giả sử đã tìm được một họ có ánh xạ cuối cùng biến $x_j$ thành $y_j$ với mọi $j < i$, và cho $x'$ là ảnh của $x_i$. Tập $N' = N \setminus \{y_1, \dots, y_{i-1}\}$ chứa $x'$ và $y_i$, và nó liên thông theo @prop:trnv-complement, vì các điểm có đối chiều $n \geq 2$. Vậy có một họ trên $N'$ biến $x'$ thành $y_i$. Họ này là ánh xạ đồng nhất ở bên ngoài một tập con compact của $N'$. Do đó nó mở rộng được lên $N$ bằng ánh xạ đồng nhất, và nó giữ cố định $y_1, \dots, y_{i-1}$. Hãy lấy hợp thành của hai họ.
:::

Một họ như trong phần 1 là một phép đẳng luân có giá compact. Khi số chiều là $1$, bổ đề sai với hai điểm: một vi phôi của $\mathbb{R}$ đẳng luân với ánh xạ đồng nhất thì giữ nguyên thứ tự của các điểm.

## Định lý

Nếu $W$ là một đa tạp compact có định hướng, có số chiều $n + 1$, thì $\partial W$ có thể có nhiều thành phần. Bậc của một ánh xạ $\partial W \to S^n$ là số $I(f, \{y\})$, nên nó là tổng các bậc trên từng thành phần.

::: theorem thm:oint-hopf-degree (Định lý Hopf về bậc) {lean="none: Mathlib không có bậc của ánh xạ giữa các đa tạp"}
Cho $n \geq 1$.

1. Cho $W$ là một đa tạp compact liên thông có định hướng, có số chiều $n + 1$ và có biên. Một ánh xạ liên tục $f \colon \partial W \to S^n$ mở rộng được thành một ánh xạ liên tục $W \to S^n$ khi và chỉ khi $\deg f = 0$.
2. Cho $M$ là một đa tạp compact liên thông có định hướng, có số chiều $n$ và không có biên. Hai ánh xạ liên tục $f_0, f_1 \colon M \to S^n$ đồng luân với nhau khi và chỉ khi $\deg f_0 = \deg f_1$.
3. Với $M$ như trong phần 2, mỗi số nguyên là bậc của một ánh xạ $M \to S^n$ nào đó.
:::

Đây là **định lý Hopf về bậc**. Nếu $f$ mở rộng được thì $\deg f = 0$ theo @thm:oint-boundary. Phần còn lại của phần 1 có hai bước. Bước 1 là trường hợp quả cầu, bằng quy nạp theo $n$. @fig:oint-hopf cho thấy ý tưởng của cả hai bước với $n = 1$.

::: figure fig:oint-hopf {fig=g9-oint-hopf width=1}
(a) Bốn không điểm của một ánh xạ vào mặt phẳng đi vào một quả cầu. Các dấu của chúng có tổng $0$. (b) Ánh xạ $f$ trên quả cầu, với một không điểm cho mỗi dấu. Trên đường tròn, hướng của $f$ có bậc $0$. (c) Một ánh xạ $g$ không có không điểm và có cùng các giá trị trên đường tròn. Bên trong quả cầu ta thay $f$ bằng $g$.
:::

::: proof (Bước 1. Một ánh xạ $f \colon S^n \to S^n$ có bậc $0$ mở rộng được lên $D^{n+1}$)
Theo @prop:htpy-nullhomotopic-extends, điều này nói rằng $f$ đồng luân với một ánh xạ hằng.

*Trường hợp $n = 1$.* Cho $S^1$ là đường tròn đơn vị trong $\mathbb{C}$. Có một hàm liên tục $g \colon \mathbb{R} \to \mathbb{R}$ với $f(e^{is}) = e^{i g(s)}$, và $g(s + 2\pi) = g(s) + 2\pi d$ với một số nguyên $d$. Các ánh xạ $e^{i((1 - t) g(s) + t d s)}$ là một đồng luân từ $f$ đến $z \mapsto z^d$. Với $d \neq 0$, ánh xạ $z \mapsto z^d$ có $|d|$ nghịch ảnh của $1$, mỗi điểm có dấu của $d$, nên $\deg f = d$ với mọi $d$. Nếu $d = 0$ thì $z \mapsto z^d$ là ánh xạ hằng.

*Bước từ $n - 1$ đến $n$, với $n \geq 2$.* Theo @thm:trnv-whitney-approximation, ta có thể giả sử $f$ trơn. Theo @thm:pou-sard, nó có hai giá trị chính quy khác nhau $a$ và $b$. Nếu $f$ không nhận giá trị $a$ thì $f$ là một ánh xạ vào $S^n \setminus \{a\}$, một không gian co rút được, và ta đã chứng minh xong. Trong trường hợp còn lại, $f^{-1}(a)$ và $f^{-1}(b)$ hữu hạn, và $U = S^n \setminus f^{-1}(b)$ liên thông (@prop:trnv-complement). Chọn một quả cầu đóng $B$ trong một bản đồ của $U$. Theo @lem:oint-move-points, có một họ $\phi_t$ có giá compact trong $U$ sao cho $\phi_1$ đưa các điểm của $f^{-1}(a)$ vào phần trong của $B$. Ánh xạ $f \circ \phi_1^{-1}$ đồng luân với $f$. Vậy ta có thể giả sử rằng $f^{-1}(a)$ nằm trong phần trong của $B$, và rằng $f(B)$ không chứa $b$.

Đồng nhất $S^n \setminus \{b\}$ với $\mathbb{R}^n$ bằng một vi phôi bảo toàn định hướng và biến $a$ thành $\mathbf{0}$. Khi đó $f|_B$ là một ánh xạ $F \colon B \to \mathbb{R}^n$. Các không điểm của nó là các điểm của $f^{-1}(a)$, và các dấu của $\det dF$ tại chúng có tổng là $\deg f = 0$. Theo @lem:oint-direction, ánh xạ $F/|F| \colon \partial B \to S^{n-1}$ có bậc $0$. Theo trường hợp $n - 1$, nó mở rộng được thành một ánh xạ $u \colon B \to S^{n-1}$. Lấy một hàm liên tục $c \colon B \to (0, \infty)$ với $c = |F|$ trên $\partial B$. Khi đó $g = cu$ không có không điểm, và $g = F$ trên $\partial B$. Đồng luân $(1 - t)F + tg$ trong $\mathbb{R}^n$ là hằng theo $t$ trên $\partial B$. Vậy $f$ đồng luân với ánh xạ bằng $g$ trên $B$ và bằng $f$ ở bên ngoài $B$. Ánh xạ này không nhận giá trị $a$, nên nó đồng luân với một ánh xạ hằng.
:::

::: proof (Bước 2. Một ánh xạ $f \colon \partial W \to S^n$ có bậc $0$ mở rộng được lên $W$)
*Một mở rộng có không điểm.* Ta xem $f$ là một ánh xạ vào $\mathbb{R}^{n+1}$. Áp dụng định lý Tietze (@thm:ury-tietze) cho mỗi tọa độ, ta mở rộng được $f$ thành một ánh xạ liên tục $F \colon W \to \mathbb{R}^{n+1}$. Theo @prop:pou-cutoff, có một hàm trơn $\rho \colon W \to [0, 1]$ bằng $1$ tại nơi $|F| \leq 5/8$ và bằng $0$ tại nơi $|F| \geq 3/4$. Theo @thm:trnv-whitney-approximation và @thm:pou-sard, có một ánh xạ trơn $G \colon W \to \mathbb{R}^{n+1}$ với $|G - F| < 1/4$ và có $\mathbf{0}$ là giá trị chính quy. Đặt $F_1 = F + \rho (G - F)$. Trên $\partial W$ ta có $|F| = 1$, nên $F_1 = f$. Tại nơi $|F| \geq 5/8$ ta có $|F_1| > 3/8$. Tại nơi $|F| < 5/8$ ta có $F_1 = G$. Vậy $F_1$ có hữu hạn không điểm, tất cả nằm trong $W \setminus \partial W$. Nếu nó không có không điểm nào thì $F_1/|F_1|$ là mở rộng cần tìm.

*Đưa vào một quả cầu.* Đa tạp $W \setminus \partial W$ liên thông. Thật vậy, mỗi điểm của $\partial W$ có các lân cận nhỏ trong $W$ mà phần nằm ngoài $\partial W$ là liên thông, nên nếu tách được $W \setminus \partial W$ thành hai phần mở thì cũng tách được $W$. Số chiều của nó là $n + 1 \geq 2$. Theo @lem:oint-move-points, có một vi phôi $\phi$ của $W$, là ánh xạ đồng nhất ở gần $\partial W$, đưa mọi không điểm của $F_1$ vào phần trong của một quả cầu đóng $B$ trong một bản đồ. Đặt $F_2 = F_1 \circ \phi^{-1}$ và $u = F_2/|F_2|$. Ánh xạ $u$ xác định trên $W$ bỏ đi phần trong của $B$, và biên có định hướng của đa tạp này là $\partial W - \partial B$. Theo @thm:oint-boundary, $\deg u|_{\partial B} = \deg f = 0$. Theo Bước 1, ánh xạ $u|_{\partial B}$ mở rộng được lên $B$. Ghép với $u$ ở bên ngoài $B$, ta được một mở rộng của $f$ lên $W$.
:::

::: proof (Phần 2 và phần 3)
Lấy $W = [0, 1] \times M$, và cho $f$ bằng $f_0$ trên $\{0\} \times M$ và bằng $f_1$ trên $\{1\} \times M$. Một đồng luân từ $f_0$ đến $f_1$ là một mở rộng của $f$ lên $W$. Vì $\partial W = \{1\} \times M - \{0\} \times M$, ta có $\deg f = \deg f_1 - \deg f_0$. Vậy phần 2 là phần 1 cho đa tạp $W$ này.

Trong phần 3, cho $q = (\mathbf{0}, 1) \in S^n$ và cho $B \subset \mathbb{R}^n$ là quả cầu đơn vị đóng. Có một ánh xạ trơn $c \colon B \to S^n$ có dạng
$$ c(\mathbf{x}) = \Bigl( \sin(\pi s(|\mathbf{x}|)) \, \frac{\mathbf{x}}{|\mathbf{x}|}, \; -\cos(\pi s(|\mathbf{x}|)) \Bigr) , $$ {#eq:oint-collapse}
trong đó $s(r) = r$ ở gần $0$, $s' > 0$ trên $[0, 3/4)$ và $s = 1$ trên $[3/4, 1]$. Ánh xạ này bằng $q$ ở gần $\partial B$, và nó là một vi phôi từ quả cầu mở bán kính $3/4$ lên $S^n \setminus \{q\}$. Nếu cần thì sau một phép phản xạ của $B$, các định thức của nó có dấu mà ta muốn. Với $d \neq 0$, lấy $|d|$ quả cầu đóng rời nhau trong các bản đồ dương của $M$. Trên mỗi quả cầu, cho $f$ là một ánh xạ $c$ như vậy, với dấu của $d$, và cho $f = q$ ở bên ngoài các quả cầu. Khi đó $f$ trơn, và mỗi $y \neq q$ là một giá trị chính quy với $|d|$ điểm cùng dấu. Vậy $\deg f = d$. Với $d = 0$, lấy một ánh xạ hằng.
:::

::: example ex:oint-torus-sphere (Một ánh xạ mà các mặt cầu không nhìn thấy)
Cho $f \colon T^2 \to S^2$ là ánh xạ của phần 3 với $d = 1$. Cho $\alpha \colon S^k \to T^2$ là một ánh xạ liên tục, $k \geq 1$. Với $k = 1$, ánh xạ $f \circ \alpha$ đồng luân với một ánh xạ hằng vì $\pi_1(S^2)$ tầm thường. Với $k \geq 2$, ánh xạ $\alpha$ nâng được lên mặt phẳng, một không gian co rút được. Vậy $f \circ \alpha$ đồng luân với một ánh xạ hằng với mọi ánh xạ $\alpha$ từ một mặt cầu. Nhưng $\deg f = 1$, nên $f$ không đồng luân với một ánh xạ hằng. Theo định lý, bậc cho một song ánh từ tập các lớp đồng luân của ánh xạ $T^2 \to S^2$ lên tập các số nguyên.
:::

*Ta đã dùng định hướng ở chỗ nào?* Cho $M$ là một đa tạp compact liên thông, không có biên, nhưng không định hướng được. Khi đó không còn bậc nguyên nữa, và *hai ánh xạ $M \to S^n$ đồng luân với nhau khi và chỉ khi chúng có cùng bậc modulo $2$*. Một chiều là @thm:pou-mod2-degree. Sau đây là ý tưởng của chiều kia. Lấy $W = [0, 1] \times M$, với $n \geq 1$, và lặp lại Bước 2. Bây giờ $F_1$ có một số chẵn không điểm, cũng nhờ phép đếm đó theo modulo $2$. Một không điểm đi vào $B$ dọc theo một đường đi thì đến nơi với một dấu đối với định hướng của $B$. Hãy cho đường đi đó chạy thêm một vòng đảo ngược định hướng, khi đó không điểm đến nơi với dấu kia. Vậy ta có thể sắp xếp để một nửa số dấu là $+1$. Tổng là $0$, và chứng minh tiếp tục như trước.

::: check chk:oint-hopf
1. Ánh xạ xuyên tâm đối của $S^3$ có đồng luân với ánh xạ đồng nhất không? Còn ánh xạ xuyên tâm đối của $S^2$?
2. Cho $W$ là một đĩa có hai lỗ. Hãy cho một ánh xạ $\partial W \to S^1$ không phải là hằng trên bất kỳ thành phần nào và mở rộng được lên $W$.
3. Phép quy nạp dùng điều kiện $n - 1 \geq 1$ ở chỗ nào?
:::
