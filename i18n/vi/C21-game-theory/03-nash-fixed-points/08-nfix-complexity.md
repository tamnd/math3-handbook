---
title: "Tính các điểm bất động"
source: content/C21-game-theory/03-nash-fixed-points/08-nfix-complexity.md
source_hash: "9d0edfea"
translator: agent
reviewed_by: ""
---

Chứng minh của @thm:nfix-sperner đếm các cửa, và phép đếm để lại một đường đi gồm các ô kết thúc tại một ô đủ nhãn. Nếu ta tìm được một đầu của đường đi, ta có thể đi dọc theo nó. Một chương trình có thể làm việc này cho một ánh xạ $f$ mà nó chỉ tính được giá trị.

::: definition def:nfix-approximate-fixed-point (Điểm bất động xấp xỉ) {lean="none: không dự định nối với Lean"}
Cho $f \colon K \to K$ và $\delta > 0$. Một điểm $x \in K$ là một **điểm bất động xấp xỉ** cấp $\delta$ của $f$ nếu $|f(x) - x|_\infty \le \delta$, trong đó $|z|_\infty = \max_i |z_i|$.
:::

## Một điểm xuất phát cho phép đi

Một đường đi qua các cửa bắt đầu tại một cửa trên mặt $v_n = 0$. Có thể có nhiều cửa như vậy, và để tìm một cửa ta có thể phải gán nhãn cho cả mặt. Cách thoát của Kuhn là thêm một lớp điểm có các nhãn cố định [@kuhn1968]. Ta dùng một dạng của cách này hợp với lưới của ta. Cho $n \ge 1$ và $k \ge 1$, và cho $\lambda$ là phép gán nhãn của Bước 1 của @thm:nfix-brouwer trên $V_k$. Trên $V_{k + 1}$, đặt
$$ \mu(w) = \lambda(w - e_n) \ \text{ if } w_n \ge 1 , \qquad \mu(w) = \max \operatorname{supp} w \ \text{ if } w_n = 0 . $$
Trong cả hai trường hợp $\mu(w) \in \operatorname{supp} w$, nên $\mu$ là một phép gán nhãn Sperner của $V_{k + 1}$. Nó có ba tính chất có ích.

1. Mặt $w_n = 0$ có đúng một cửa. Một ô đủ nhãn của mặt có một điểm có nhãn $0$, đó là đỉnh $(k + 1) e_0$. Theo @eq:nfix-near, các điểm khác của ô có $w_0 \ge k$, nên chúng nằm trong số các điểm $k e_0 + e_j$, $j = 1, \dots, n - 1$, với các nhãn $j$. $n$ điểm này lập thành một ô Kuhn của mặt, với gốc $(k, \dots, k)$ và hoán vị $(n - 1, \dots, 1)$, và ô đó đủ nhãn. Theo @lem:nfix-doors, phần 2, nó là cửa duy nhất trên mặt, và nó nằm trong đúng một ô Kuhn của $V_{k + 1}$. Theo @lem:nfix-kuhn-cells, phần 3, đó là ô với $z = (k, \dots, k)$ và $\pi = (n, n - 1, \dots, 1)$.
2. Một ô đủ nhãn của $\mu$ không có điểm nào với $w_n = 0$. Điểm có nhãn $n$ của ô có $n \in \operatorname{supp}(w - e_n)$, nên $w_n \ge 2$. Theo @eq:nfix-near, mọi điểm của ô có $w_n \ge 1$.
3. Một ô đủ nhãn của $\mu$ là một ô đủ nhãn của $\lambda$. Ánh xạ $w \mapsto w - e_n$ không làm thay đổi các tổng riêng $y_1, \dots, y_n$, và $w_n \ge 1$ nghĩa là $y_n \le k$. Vậy chuỗi của ô nằm trong $Y_k$, và nó mang các nhãn của $\lambda$.

::: algorithm alg:nfix-door-walk (Phép đi qua các cửa) {lean="none: thủ tục tính một ánh xạ thực bằng số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: một ánh xạ $f \colon \Delta_{n + 1} \to \Delta_{n + 1}$ mà ta tính được giá trị, với $n \ge 1$, và một cỡ lưới $k \ge 1$.
1. cho $C$ là ô Kuhn của $V_{k + 1}$ với $z = (k, \dots, k)$ và $\pi = (n, n - 1, \dots, 1)$, và cho $F$ là cửa của nó trên mặt $w_n = 0$
2. trong khi các nhãn $\mu$ của $C$ không phải là $0, 1, \dots, n$:
3. | cho $F'$ là cửa của $C$ khác $F$
4. | cho $C'$ là ô Kuhn khác đi qua $F'$, theo các quy tắc trong chứng minh của @lem:nfix-kuhn-cells; tính $\mu$ tại điểm mới của nó
5. | đặt $C = C'$ và $F = F'$
6. trả về các điểm $(w - e_n) / k$, $w \in C$
:::

::: proposition prop:nfix-door-walk (Phép đi qua các cửa đúng) {lean="none: không dự định nối với Lean"}
Cho $f \colon \Delta_{n + 1} \to \Delta_{n + 1}$ liên tục, và cho $\omega(t) = \sup \{ |f(x) - f(x')|_\infty : |x - x'|_\infty \le t \}$. Khi đó @alg:nfix-door-walk dừng sau nhiều nhất $n! (k + 1)^n$ bước, mỗi bước tính $f$ một lần. Nó trả về một ô đủ nhãn của $\lambda$, và mọi điểm $x$ của ô là một điểm bất động xấp xỉ cấp $\delta$ của $f$ với $\delta = n (1/k + \omega(1/k))$.
:::

::: proof
Lập một đồ thị. Các đỉnh của nó là các ô Kuhn của $V_{k + 1}$ có một cửa và thêm một đỉnh $O$, là bên ngoài. Hai ô được nối khi chúng có chung một cửa, và một ô được nối với $O$ khi nó có một cửa trên mặt $w_n = 0$. Theo tính chất 1, đỉnh $O$ có bậc $1$, và theo @lem:nfix-doors, một ô có bậc $1$ nếu nó đủ nhãn và bậc $2$ nếu không. Thuật toán đi từ $O$ dọc theo đồ thị này và không bao giờ quay lại. Nó không thể trở về một đỉnh đã thấy: đỉnh đầu tiên được thấy lại sẽ có ba cạnh trong phép đi, hoặc sẽ là $O$, đỉnh chỉ có một cạnh. Một ô Kuhn có $z \in \{ 0, \dots, k \}^n$, vì $z$ và $z + (1, \dots, 1)$ nằm trong $Y_{k + 1}$, nên có nhiều nhất $n! (k + 1)^n$ ô, và phép đi dừng. Nó dừng tại một đỉnh bậc $1$ khác $O$, là một ô đủ nhãn của $\mu$. Theo các tính chất 2 và 3, nó cho một ô đủ nhãn của $\lambda$.

Cho $x^i = u^i / k$ là các điểm của ô đó, với $\lambda(u^i) = i$, để $f_i(x^i) \le x^i_i$, và cho $x$ là một điểm bất kỳ của ô. Theo @eq:nfix-near, $|x - x^i|_\infty \le 1/k$, nên với mỗi $i$,
$$ f_i(x) - x_i \le f_i(x^i) + \omega(1/k) - x^i_i + 1/k \le \frac1k + \omega(1/k) = \frac{\delta}{n} . $$
Vì $\sum_i (f_i(x) - x_i) = 0$, cũng có $f_i(x) - x_i = -\sum_{j \ne i} (f_j(x) - x_j) \ge -n \cdot \delta / n = -\delta$. Vậy $|f(x) - x|_\infty \le \delta$.
:::

Theo @thm:uniform-continuity-rn, $f$ liên tục đều trên tập compact $\Delta_{n + 1}$, nên $\omega(t) \to 0$ khi $t \to 0$, và phép đi tìm được một điểm bất động xấp xỉ cấp $\delta$ với mọi $\delta > 0$. Nếu $|f(x) - f(x')|_\infty \le L |x - x'|_\infty$, thì $\omega(t) \le L t$ và $k = \lceil n (1 + L) / \delta \rceil$ là đủ. Gói `examples/C21/fixedpoint` chứa phép đi này, và @exr:nfix-door-walk-compute chạy nó.

## Phép tìm kiếm khó đến đâu?

Cận $n! (k + 1)^n$ tăng nhanh theo $n$, và với $n$ cố định nó tăng như $k^n$. Phép đi chỉ tính $f$ tại các điểm lưới, nên nó làm việc trong một mô hình truy vấn: một thuật toán chỉ biết về $f$ qua các giá trị của nó tại các điểm mà nó hỏi. Trong mô hình này, phép tìm kiếm khó trong trường hợp xấu nhất, như tên bài báo của Hirsch, Papadimitriou và Vavasis nói: "Exponential lower bounds for finding Brouwer fix points" [@hirschpapadimitriouvavasis1989]. Một bản tóm tắt sau đó cho các cận gần khít cho một dạng rời rạc của bài toán.

::: proposition prop:nfix-hpv (Các cận truy vấn, chỉ phát biểu) {lean="none: chỉ phát biểu"}
Với một hàm Brouwer rời rạc trên lưới $\{ 1, \dots, m \}^d$, độ phức tạp truy vấn tất định của việc tìm một điểm bất động là $\Theta(m^{d - 1})$, và độ phức tạp truy vấn ngẫu nhiên là $\Omega(m)^{d - 1}$ [@chenteng2007].
:::

Hai mô hình rời rạc khác nhau, nhưng các cận gần nhau. Trên một lưới cạnh $m$ trong số chiều $d$, mọi phương pháp có thể cần cỡ $m^{d - 1}$ truy vấn. Phép đi trên $V_k$ dùng nhiều nhất $n! (k + 1)^n$, cỡ $k^n$ với $n$ cố định. Với các trò chơi hữu hạn, ánh xạ có một mô tả ngắn, và câu hỏi trở thành một câu hỏi về các lớp độ phức tạp. Chương 4 xét câu hỏi này cho các trò chơi hai ma trận.

## Trò chơi Hex

Hex là một trò chơi trên một bàn cờ gồm các hình lục giác. Lấy các ô $\{ 1, \dots, m \}^2$, và cho $(a, b)$ và $(a', b')$ là kề nhau nếu $(a' - a, b' - b)$ là một trong các vectơ $(\pm 1, 0)$, $(0, \pm 1)$, $(1, 1)$ và $(-1, -1)$. Mỗi ô có nhiều nhất sáu ô kề, như trên một bàn cờ lục giác. Đen muốn có một chuỗi các ô đen kề nhau từ cột $a = 1$ đến cột $a = m$, và Trắng muốn có một chuỗi các ô trắng từ hàng $b = 1$ đến hàng $b = m$. @fig:nfix-hex vẽ một bàn cờ đã kín.

::: figure fig:nfix-hex {fig=c21-nfix-hex width=0.6}
Một bàn cờ Hex với $m = 7$, vẽ bằng các hình lục giác. Mỗi ô là đen hoặc trắng. Chuỗi có màu nhấn là một chuỗi các ô đen nối cạnh trái với cạnh phải.
:::

::: proposition prop:nfix-gale-hex (Trò chơi Hex và định lý Brouwer) {lean="none: không dự định nối với Lean"}
1. Nếu mỗi ô của bàn cờ là đen hoặc trắng, thì có một chuỗi đen từ cột $a = 1$ đến cột $a = m$, hoặc một chuỗi trắng từ hàng $b = 1$ đến hàng $b = m$.
2. Phần 1, với mọi $m$, kéo theo @thm:nfix-brouwer cho các ánh xạ liên tục từ hình vuông $[0, 1]^2$ vào chính nó.
:::

Phần 1 nói rằng Hex không có kết quả hòa. Tên bài báo của Gale nêu mối liên hệ này [@gale1979]. Các chứng minh của ta ở @exr:nfix-hex-no-draw và @exr:nfix-hex-brouwer. Chứng minh thứ nhất đi dọc theo biên giữa đen và trắng, gần giống như phép đi qua các cửa đi theo các cửa.

::: check chk:nfix-complexity
1. Với $n = 2$ và $k = 3$, ô xuất phát của @alg:nfix-door-walk là gì, và các nhãn $\mu$ của các điểm của nó trên mặt $w_2 = 0$ là gì?
2. Vì sao cận dưới của $|f_i(x) - x_i|$ phải trả thêm thừa số $n$?
:::
