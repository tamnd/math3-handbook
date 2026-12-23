---
title: "Jet"
source: content/G9-differential-topology/02-transversality/07-trnv-jets.md
source_hash: "b752152c"
translator: agent
reviewed_by: ""
---

Điểm tới hạn của một hàm là một điều kiện đặt lên đạo hàm của nó. Để đưa các đạo hàm về vị trí tổng quát, ta gom chúng vào một đa tạp và làm cho một ánh xạ vào đa tạp này trở thành hoành.

## Một hình trong trường hợp một chiều

Cho $f \colon \mathbb{R} \to \mathbb{R}$ là một hàm trơn. 1-jet của nó là đường cong $x \mapsto (x, f(x), f'(x))$ trong không gian $\mathbb{R}^3$ với các tọa độ $x$, $y$, $p$. Hàm này có một điểm tới hạn ở nơi đường cong gặp mặt phẳng $p = 0$. Vận tốc là $(1, f'(x), f''(x))$. Vậy đường cong hoành với mặt phẳng tại một điểm tới hạn khi và chỉ khi $f''(x) \neq 0$. Với $f(x) = x^3$, đường cong $(x, x^3, 3x^2)$ tiếp xúc với mặt phẳng. Với $x^3 - \varepsilon x$, đường cong cắt mặt phẳng hai lần nếu $\varepsilon > 0$, và không cắt lần nào nếu $\varepsilon < 0$.

Không phải mọi đường cong $(x, y(x), p(x))$ đều là một 1-jet: nó phải thỏa mãn $p = y'$. Nếu ta đẩy đường cong của $x^3$ bằng @thm:trnv-homotopy, nó trở thành hoành, nhưng có thể không còn là 1-jet của một hàm nào. Ta phải đẩy hàm chứ không đẩy đường cong.

## Đa tạp các jet

::: definition def:trnv-jet (Jet) {lean="none: một định nghĩa của chương này; Mathlib không có đa tạp các jet"}
Cho $f$ và $g$ là các ánh xạ trơn vào $N$ trên các lân cận của $x \in M$. Chúng có cùng $r$-jet tại $x$ nếu $f(x) = g(x)$ và, trong các bản đồ tại $x$ và $f(x)$, mọi đạo hàm riêng của $f$ và $g$ đến cấp $r$ bằng nhau tại $x$. Lớp của $f$ là **jet của một ánh xạ** $f$ cấp $r$ tại $x$, hay $r$-jet của nó, viết là $j^r f(x)$. Tập tất cả các $r$-jet tại mọi điểm của $M$ là $J^r(M, N)$.
:::

Theo quy tắc dây chuyền, định nghĩa này không phụ thuộc vào các bản đồ. Trên một cặp bản đồ của $M$ và $N$, một $r$-jet được cho bởi $x$, bởi $y = f(x)$ và bởi các hệ số của một đa thức Taylor có $n$ thành phần và không có số hạng hằng. Một đa thức bậc không vượt quá $r$ của $m$ biến có $\binom{m + r}{r}$ hệ số. Vậy $J^r(M, N)$ có các bản đồ với
$$ \dim J^r(M, N) = m + n \binom{m + r}{r} $$ {#eq:trnv-jet-dimension}
tọa độ. Khi đổi sang các bản đồ mới của $M$ và $N$, ta lấy hợp của đa thức Taylor với các đa thức Taylor của hai phép đổi tọa độ rồi cắt bỏ phần sau bậc $r$. Các hệ số mới là các đa thức của các hệ số cũ, có hệ số là các hàm trơn của $x$ và $y$. Vậy phép đổi này trơn, và $J^r(M, N)$ là một đa tạp. Đa tạp này là Hausdorff: các jet có $(x, y)$ khác nhau được tách trong $M \times N$, và các jet có cùng $(x, y)$ nằm trong một bản đồ. Nó thỏa tiên đề đếm được thứ hai, vì có đếm được cặp bản đồ phủ nó.

Ta có $J^0(M, N) = M \times N$. Một 1-jet là một bộ ba $(x, y, L)$ với một ánh xạ tuyến tính $L \colon T_xM \to T_yN$, và $\dim J^1(M, N) = m + n + mn$. Trong các bản đồ, $j^r f$ gồm các đạo hàm của $f$, nên nó là một ánh xạ trơn $M \to J^r(M, N)$.

## Định lý hoành cho jet

**Định lý hoành cho jet** nói rằng một thay đổi nhỏ của $f$ làm cho $j^r f$ hoành với một đa tạp con cho trước.

::: theorem thm:trnv-jet (Định lý hoành cho jet) {lean="none: Mathlib có jet của chuỗi lũy thừa hình thức, nhưng không có đa tạp các jet"}
Cho $M$ là một đa tạp compact không có biên, cho $r \geq 0$, và cho $Z_1, Z_2, \dots$ là hữu hạn hoặc đếm được đa tạp con của $J^r(M, N)$, đóng hoặc không đóng. Cho $f \colon M \to N$ là một ánh xạ trơn, $q \geq 0$ và $\delta > 0$. Khi đó có một ánh xạ trơn $g$, đồng luân trơn với $f$, với $d_q(f, g) < \delta$ và $j^r g \pitchfork Z_i$ với mỗi $i$.

Nếu $Z$ là một đa tạp con và là một tập con đóng của $J^r(M, N)$ thì các ánh xạ $g$ với $j^r g \pitchfork Z$ tạo thành một tập mở trong tôpô $C^{r+1}$.
:::

::: proof
*Kế hoạch.* Các đa thức bậc $r$ có thể thay đổi các đạo hàm đến cấp $r$ tại một điểm theo mọi cách. Vì vậy ta đẩy $f$ bằng các đa thức, và họ tất cả các $r$-jet là một phép ngập.

*Họ ánh xạ.* Cho $N \subseteq \mathbb{R}^K$ là một tập con đóng, với phép co rút $\rho \colon U \to N$. Cho $j \colon M \to \mathbb{R}^a$ là một phép nhúng. Gọi $\mathcal{P}$ là không gian vectơ các ánh xạ đa thức $\mathbb{R}^a \to \mathbb{R}^K$ có bậc không vượt quá $r$. Vì $M$ compact, trong $\mathcal{P}$ có một quả cầu mở $B$ quanh $0$ sao cho $f(x) + p(j(x)) \in U$ với mọi $x \in M$ và $p \in B$. Đặt
$$ f_p = \rho \circ (f + p \circ j) \colon M \to N , \qquad G(x, p) = j^r f_p(x) . $$ {#eq:trnv-jet-family}

*Ánh xạ $G \colon M \times B \to J^r(M, N)$ là một phép ngập.* Cho $\sigma \colon J^r(M, N) \to M$ là ánh xạ đưa một jet tại $x$ tới $x$. Khi đó $\sigma(G(x, p)) = x$. Vậy chỉ cần chứng tỏ rằng với $x$ cố định, ánh xạ $p \mapsto G(x, p)$ là một phép ngập vào thớ $\sigma^{-1}(x)$. Ánh xạ này là hợp của hai bước.

- Bước thứ nhất đưa $p$ tới $r$-jet của $f + p \circ j$ tại $x$. Vì $dj_x$ đơn ánh, có $m$ tọa độ của $j$ tạo thành một bản đồ của $M$ ở gần $x$. Các đa thức của $m$ tọa độ này cho ta mọi đa thức Taylor bậc không vượt quá $r$ tại $x$. Vậy ánh xạ từ $p$ tới $r$-jet của $p \circ j$ là tuyến tính và toàn ánh, còn việc cộng thêm $f$ chỉ là một phép tịnh tiến.
- Bước thứ hai đưa $r$-jet của một ánh xạ $u$ có đích là $U$ tới $r$-jet của $\rho \circ u$. Trong các bản đồ mà $\rho$ là một phép chiếu tuyến tính, bước này bỏ đi một số hệ số. Vậy nó là một phép ngập.

*Kết thúc.* Vì $G$ là một phép ngập, nó hoành với mỗi $Z_i$. Theo @thm:trnv-parametric, với hầu hết mọi $p \in B$ ta có $j^r f_p \pitchfork Z_i$ với mọi $i$. Khi $p \to 0$ ta có $d_q(f_p, f) \to 0$, nên ta có thể lấy $g = f_p$ với một $p$ đủ nhỏ. Đồng luân là $f_{h(t)p}$ với hàm bậc thang trơn $h$.

*Tập mở.* Theo @thm:msrd-whitney, hãy nhúng $J^r(M, N)$ thành một tập con đóng của một không gian Euclid. Trong các bản đồ của $M$ và $N$, ánh xạ $j^r g$ vào không gian này là một hàm trơn của $x$ và của các đạo hàm của $g$ đến cấp $r$. Trên các tập compact, hàm này và các đạo hàm cấp một của nó liên tục đều, như trong phần sau @def:trnv-c1-topology. Vậy nếu $d_{r+1}(g, g')$ nhỏ thì $d_1(j^r g, j^r g')$ nhỏ. Bây giờ áp dụng @thm:trnv-stability cho các ánh xạ $M \to J^r(M, N)$.
:::

Khi $M$ không compact, các ánh xạ với $j^r g \pitchfork Z$ vẫn tạo thành một [[residual-set|tập phần dư]] và trù mật trong tôpô mạnh [@hirsch1976, Chương 3].

::: check chk:trnv-jets
1. Hãy tìm $\dim J^2(\mathbb{R}^2, \mathbb{R})$ và gọi tên các tọa độ.
2. Tập con nào của $J^2(\mathbb{R}, \mathbb{R})$ mô tả các điểm với $f' = f'' = 0$, và đối chiều của nó là bao nhiêu? Với các hàm trên đường tròn, @thm:trnv-jet nói gì về các điểm như vậy?
3. Vì sao trong chứng minh với $r = 1$, các phép đẩy hằng $p$ là không đủ?
:::
