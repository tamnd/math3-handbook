---
title: "Lời giải"
source: content/C7-combinatorial-optimization/04-flows-cuts/solutions.md
source_hash: "16e14e67"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fcut-opening
1. Nhóm B, E, H. Các con đường AB, AH, BC và DE đi ra khỏi nhóm, với $2 + 3 + 1 + 1 = 7$.
2. Số nhỏ nhất là 5, nên một trong hai số kia cũng phải bằng 5. Nhưng chúng là 6 và 8.
3. Mỗi số giảm 1. Hàng trở thành 6, 5, 2, 6, 2, 2, 6. Con đường DE thuộc mỗi lát cắt đã cho các số cũ.
:::

::: answer chk:fcut-program
1. Giá trị là $4 \cdot 0.4 + 2 \cdot 0.4 + 0 + 1 \cdot 0.6 + 3 \cdot 0.6 = 4.8$. Với $\theta \le 0.4$, lát cắt là $\{s\}$ với 6, còn ở trên mức đó là $\{s, a, b\}$ với 4. Quả thật $0.4 \cdot 6 + 0.6 \cdot 4 = 4.8$.
2. Với $\theta = 0$, tập $U_\theta$ rỗng. Nó không chứa $s$, nên nó không phải là một lát cắt $s$-$t$.
3. Nó chỉ có các chu trình. Mỗi đường đi từ $s$ đến $t$ sẽ cộng một lượng dương vào giá trị.
:::

::: answer chk:fcut-push-relabel
1. Bước 3 đẩy 2 đơn vị từ $a$ đến $t$. Khi đó $a$ không có lượng dư, và nó không được gán nhãn lại ở bước 4. Về sau $b$ gửi 3 đơn vị đến $t$, và còn lại một đơn vị. Đơn vị này đi qua đi lại giữa $b$ và $a$ và nâng cả hai lên, cho đến khi một trong hai đỉnh ở cao hơn $s$ và gửi nó về đó. Giá trị là $2 + 3 = 5$.
2. Một đường đi từ $s$ đến $t$ có thể có $n - 1$ cung. Với $h(s) = n - 1$, nó có thể đi xuống một bậc trên mỗi cung. Khi đó một hàm độ cao không loại trừ một đường đi trong $D_f$, và ta mất chứng chỉ.
3. Chỉ những đỉnh có lượng dư dương mới chắc chắn có đường đi quay về $s$ trong $D_f$. Đường đi như thế cho cận $h(v) \le 2n - 1$.
:::

::: answer chk:fcut-costs
1. Có. Gửi 2, 1 và 2 tấn từ P đến X, Y và Z, và 1 và 3 tấn từ Q đến Y và Z. Chi phí là $4 + 3 + 12 + 1 + 6 = 26$. Chính các giá ấy chứng minh điều này, vì các tuyến được dùng vẫn như cũ và QZ vẫn đầy.
2. Chu trình P, X, Q, Z, P có chi phí $2 - 4 + 2 - 6 = -6$. Mỗi cung đều còn chỗ trống.
3. Mỗi kế hoạch chở 9 tấn, mỗi tấn trên một tuyến, nên mỗi kế hoạch tốn thêm 9, và vẫn các kế hoạch ấy là tốt nhất. Trong một mạng có các đường đi dài hơn, điều này sai. Hãy lấy một cung từ $s$ đến $t$ với chi phí 5 và một đường đi có ba cung với chi phí 4. Sau khi thay đổi, các chi phí là 6 và 7.
:::

::: answer chk:fcut-successive
1. Tốn $2 \cdot 3 + 1 \cdot 4 = 10$. Các cung ra khỏi $s$ có các khả năng thông qua 2 và 2, nên nhiều nhất 4 đơn vị có thể ra khỏi $s$.
2. Tổng tốt nhất vẫn là 10. Lấy các số 2, 1, 0 cho các người thợ và 4, 3, 6 cho các việc. Cả chín hiệu đều nhiều nhất bằng số trong ô tương ứng, và $(4 + 3 + 6) - (2 + 1 + 0) = 10$.
3. Thứ nhất, $d(v)$ có thể là vô hạn, mà một thế phải là một số. Thứ hai, phép tìm kiếm có thể dừng ngay khi $t$ đã hoàn tất, vì không cần biết chính xác khoảng cách nào lớn hơn $d(t)$.
:::

::: answer chk:fcut-mean-cycle
1. Chu trình 1, 2, 3 có trung bình $-\frac23$, và chu trình 1, 2, 3, 4 có $-\frac24$. Vậy 1, 2, 3 đến trước với 2 đơn vị, rồi 1 đơn vị còn đi vừa một vòng theo chu trình kia. Chi phí là $2 \cdot (-2) + 1 \cdot (-2) = -6$.
2. Các cung $a$ và $\bar a$ có chi phí rút gọn đối nhau. Vậy nhiều nhất một trong hai chi phí đó là âm.
3. Mọi trung bình được nhân với 1000, nên vẫn có thể chọn các chu trình ấy, và lần chạy như cũ. Số $\varepsilon$ lớn gấp 1000 lần. Cận cho số vòng không phụ thuộc vào thừa số này.
:::

::: answer chk:fcut-gomory-hu
1. Đường đi là H, B, A, C, D, G với các nhãn 11, 7, 6, 3, 4. Vậy $\lambda(H, G) = 3$. Khi bỏ cạnh CD, phần chứa G là $\{D, F, G\}$, và đó là một lát cắt nhỏ nhất.
2. Chính $G$, với các khả năng thông qua của nó làm nhãn. Lát cắt nhỏ nhất giữa $x$ và $y$ lấy cạnh rẻ nhất trên đường đi giữa chúng. Một cạnh này cho hai phần của cây.
3. Con đường AH làm cho bất đẳng thức thứ nhất nghiêm ngặt. Hai đầu của nó thuộc $W \setminus U$ và $U \setminus W$. Con đường BC làm cho bất đẳng thức thứ hai nghiêm ngặt. Nó nối $U \cap W$ với các thị trấn ở ngoài cả hai nhóm. Các hiệu là $2 \cdot 3 = 6$ và $2 \cdot 1 = 2$.
:::

::: answer chk:fcut-global
1. Một thứ tự là F, G, D, C, A, H, B, E. Các khả năng thông qua đến tập là 4 cho G, 3 cho D, 2 cho C, 4 cho A, 3 cho H, 8 cho B và 9 cho E. Đỉnh cuối cùng cho lát cắt $\{E\}$ với 9, một lát cắt nhỏ nhất giữa B và E.
2. Mỗi đỉnh của đồ thị sau khi co là một lát cắt của $G$, nên khả năng thông qua của nó ít nhất là $u(\delta(U))$. Vì thế $u(\delta(U))$ nhiều nhất là phần $2/i$ của tổng khả năng thông qua.
3. Ta cần $28 \ln 100 = 128.9\dots$, nên 129 lần chạy là đủ.
:::

::: answer chk:fcut-computing
1. Tìm một thế chấp nhận được của $D_f$ bằng thuật toán Bellman-Ford, trong $O(nm)$ bước. Thế này tồn tại khi và chỉ khi luồng là rẻ nhất. Nếu không, thuật toán tìm được một chu trình âm.
2. Gấp $933259 / 256831 \approx 3.6$ lần.
3. Giá trị của luồng và khả năng thông qua của lát cắt. Bộ kiểm tra còn phải xét xem luồng có nằm trong giới hạn của các khả năng thông qua và có được bảo toàn hay không.
:::

## Bài tập

::: solution exr:fcut-dual-four
Bài toán đối ngẫu là tìm giá trị nhỏ nhất của $3 y_{sa} + y_{sb} + y_{ab} + 2 y_{at} + 3 y_{bt}$ với $y \ge 0$, $\pi(s) = 0$, $\pi(t) = 1$ và
$$ \pi(a) \le y_{sa}, \quad \pi(b) \le y_{sb}, \quad \pi(b) - \pi(a) \le y_{ab}, \quad 1 - \pi(a) \le y_{at}, \quad 1 - \pi(b) \le y_{bt} . $$
Luồng có 3 trên $sa$, 1 trên $sb$, 1 trên $ab$, 2 trên $at$ và 2 trên $bt$ có giá trị 4. Lát cắt $\{s\}$ có khả năng thông qua $3 + 1 = 4$, nên cả hai đều tối ưu.

Lát cắt $\{s, a\}$ cũng có khả năng thông qua $1 + 1 + 2 = 4$. Lấy trung bình của hai lát cắt: $\pi(a) = \frac12$, $\pi(b) = 1$ và $y = (\frac12, 1, \frac12, \frac12, 0)$. Giá trị là $\frac32 + 1 + \frac12 + 1 + 0 = 4$. Nghiệm này tối ưu, và nó không phải là một lát cắt.
:::

::: solution exr:fcut-preflow-not-flow
1. Ở đây $n = 3$. Lúc bắt đầu, 2 đơn vị được đưa đến $a$. Bước 1 gán nhãn lại $a$ lên độ cao 1, và bước 2 đẩy 1 đơn vị đến $t$. Bây giờ $at$ đầy, và $a$ không tới được $t$ trong $D_f$. Lát cắt $\{s, a\}$ có khả năng thông qua 1, và nó là nhỏ nhất, vì đã có 1 đơn vị đến nơi. Nhưng $a$ vẫn còn lượng dư 1. Tiền luồng chỉ trở thành một luồng sau khi $a$ lên đến độ cao 4 và gửi đơn vị này trở lại.
2. Cho $U$ là tập các đỉnh không tới được $t$. Nó chứa $s$, vì có một hàm độ cao, và nó không chứa $t$. Mọi đỉnh hoạt động đều thuộc $U$. Cho $a$ là một cung từ $U$ đến một đỉnh ở ngoài. Nếu $a$ còn chỗ trống, đuôi của nó sẽ tới được $t$. Vậy $f(a) = u(a)$. Cho $a$ là một cung đi vào $U$. Nếu $f(a) > 0$, cung ngược sẽ còn chỗ trống, và đuôi của cung ngược này, vốn thuộc $U$, sẽ tới được $t$. Vậy $f(a) = 0$. Tổng mọi lượng dư ở ngoài $U$ là $f(\delta^+(U)) - f(\delta^-(U)) = u(\delta^+(U))$. Ở ngoài $U$, chỉ $t$ có lượng dư khác 0. Do đó $\operatorname{ex}_f(t) = u(\delta^+(U))$. Bây giờ cho $W$ là một lát cắt $s$-$t$ bất kỳ. Các đỉnh ở ngoài $W$ không có lượng dư âm. Vậy
$$ \operatorname{ex}_f(t) \le \sum_{v \notin W} \operatorname{ex}_f(v) = f(\delta^+(W)) - f(\delta^-(W)) \le u(\delta^+(W)) . $$
Vậy $U$ là một lát cắt nhỏ nhất.
:::

::: solution exr:fcut-tree-cut
Một cây thì liên thông, nên mỗi lát cắt chứa một cạnh và tốn ít nhất là khả năng thông qua nhỏ nhất $q$. Nếu bạn bỏ một cạnh, cây rời ra thành hai phần, và lát cắt giữa chúng chỉ chứa cạnh này. Vậy $\lambda(G) = q$. Một lát cắt có hai cạnh trở lên tốn nhiều hơn $q$, vì mọi khả năng thông qua đều dương. Vậy các lát cắt cực tiểu toàn cục là các lát cắt gồm một cạnh có khả năng thông qua $q$, và số lát cắt đó bằng số cạnh như thế.
:::

::: solution exr:fcut-two-decompositions
Không có chu trình nào, và có bốn đường đi từ $s$ đến $t$: qua $a$ hoặc $b$, rồi qua $d$ hoặc $e$. Cho $x$ là lượng trên đường đi qua $a$ và $d$. Cung $ac$ mang 1, nên đường đi qua $a$ và $e$ có lượng $1 - x$. Cung $cd$ mang 1, nên đường đi qua $b$ và $d$ có $1 - x$. Khi đó đường đi qua $b$ và $e$ có $x$. Mỗi $x$ với $0 \le x \le 1$ cho một cách phân tích. Chỉ $x = 0$ và $x = 1$ cho các số nguyên. Trong cả hai trường hợp có hai đường đi với lượng 1.
:::

::: solution exr:fcut-lower-bounds
Viết $f = \ell + g$. Khi đó $0 \le g \le u - \ell$, và $g$ phải có các lượng cung cấp
$$ b(v) - \ell(\delta^+(v)) + \ell(\delta^-(v)) = b(v) + \operatorname{ex}_\ell(v) . $$
Tổng của chúng lại bằng 0. Chi phí là $c(f) = c(\ell) + c(g)$, và $c(\ell)$ cố định. Vậy $f$ rẻ nhất khi và chỉ khi $g$ rẻ nhất trong bài toán mới. Trong @eq:fcut-slack cho $g$, điều kiện $g(a) < u(a) - \ell(a)$ có nghĩa là $f(a) < u(a)$, và $g(a) > 0$ có nghĩa là $f(a) > \ell(a)$. Vậy quy tắc là
$$ c_\pi(a) \ge 0 \ \text{ nếu } f(a) < u(a) \quad \text{và} \quad c_\pi(a) \le 0 \ \text{ nếu } f(a) > \ell(a) . $$
:::

::: solution exr:fcut-shortest-path
Một đơn vị dọc theo một đường đi ngắn nhất là một luồng có giá trị 1 với chi phí $\delta(s, t)$. Bây giờ cho $f$ là một luồng bất kỳ có giá trị 1. Theo @thm:fcut-decomposition, nó là một tổng gồm các đường đi từ $s$ đến $t$ và các chu trình, với các lượng dương. Các lượng của các đường đi có tổng bằng 1, và mỗi đường đi tốn ít nhất $\delta(s, t)$. Mỗi chu trình tốn ít nhất 0. Vậy $c(f) \ge \delta(s, t)$.

Nếu $D$ có một chu trình âm $C$, hãy lấy một luồng có giá trị 1 và gửi thêm $x$ đơn vị đi một vòng theo $C$. Các khả năng thông qua là vô hạn, nên mỗi $x \ge 0$ đều được phép, và chi phí giảm không có cận dưới. Không có luồng rẻ nhất. Điều này đúng cả khi không đường đi nào từ $s$ đến $t$ gặp $C$.
:::

::: solution exr:fcut-vertex-capacities
Thay mỗi $v \ne s, t$ bằng hai đỉnh $v'$ và $v''$ với một cung từ $v'$ đến $v''$ có khả năng thông qua $w(v)$ và chi phí $q(v)$. Mọi cung trước đây đi vào $v$ bây giờ đi vào $v'$, và mọi cung trước đây đi ra khỏi $v$ bây giờ đi ra khỏi $v''$. Khả năng thông qua và chi phí của chúng giữ nguyên. Một luồng trong mạng mới cũng chính là một luồng trong $D$, trong đó cung $v'v''$ mang phần chạy qua $v$. Vậy các khả năng thông qua của đỉnh được giữ đúng, và các chi phí khớp nhau.

Nếu $k$ và mọi khả năng thông qua là số nguyên, thì mạng mới có dữ liệu nguyên. Có một luồng rẻ nhất, vì các khả năng thông qua là hữu hạn, miễn là có ít nhất một luồng có giá trị $k$. Theo điều thứ nhất ở cuối @sec:fcut-mean-cycle, một trong các luồng rẻ nhất là nguyên. Nếu cho phép khả năng thông qua vô hạn, ta còn phải loại trừ một chu trình âm gồm các cung vô hạn.
:::

::: solution exr:fcut-three-numbers
Nếu các số có được từ một đồ thị, thì lập luận sau @eq:fcut-ultra cho thấy rằng hai số nhỏ nhất trong mỗi ba số bằng nhau.

Bây giờ giả sử điều kiện đúng. Khi đó @eq:fcut-ultra đúng với mỗi ba đỉnh, dù số nào trong ba số là nhỏ nhất. Bằng quy nạp, $\lambda(x, y)$ ít nhất bằng số nhỏ nhất trên một đường đi bất kỳ từ $x$ đến $y$ trong đồ thị đầy đủ. Cho $T$ là một cây khung của đồ thị đầy đủ có tổng các số $\lambda$ trên các cạnh của nó là lớn nhất. Cho $q$ là số nhỏ nhất trên đường đi trong $T$ từ $x$ đến $y$. Vậy $\lambda(x, y) \ge q$. Nếu $\lambda(x, y) > q$, hãy đổi cạnh có số $q$ lấy cạnh $xy$. Ta được một cây khung có tổng lớn hơn, mâu thuẫn. Vậy $\lambda(x, y) = q$.

Lấy $T$ làm đồ thị, với các số trên các cạnh của nó làm khả năng thông qua. Một lát cắt giữa $x$ và $y$ chứa một cạnh của đường đi giữa chúng, và một cạnh có số $q$ đã đủ cho một lát cắt. Vậy lát cắt nhỏ nhất giữa $x$ và $y$ có khả năng thông qua $q = \lambda(x, y)$.
:::

::: solution exr:fcut-star
Một tập có $k$ đỉnh, $1 \le k \le n - 1$, cho lát cắt có khả năng thông qua $k(n - k)$. Ta có $k(n-k) - (n-1) = (k-1)(n-1-k) \ge 0$, và đẳng thức chỉ xảy ra với $k = 1$ và $k = n - 1$. Vậy $\lambda(x, y) = n - 1$ với mỗi cặp. Trong một cây Gomory-Hu, mỗi cạnh cho thấy một lát cắt có khả năng thông qua này. Vậy khi bỏ cạnh đó, một trong hai phần là một đỉnh đơn lẻ, và mỗi cạnh có một lá ở một đầu. Một cây có $n \ge 3$ đỉnh và có tính chất này là một hình sao: nếu có hai đỉnh, mỗi đỉnh có hai đỉnh kề trở lên, thì đường đi giữa chúng sẽ chứa một cạnh không có lá. Ngược lại, một hình sao với các nhãn $n - 1$ cho thấy một lát cắt nhỏ nhất ứng với mỗi cạnh. Vậy có đúng $n$ cây Gomory-Hu, mỗi tâm cho một hình sao.
:::

::: solution exr:fcut-machines
Các đỉnh là $s$, $t$ và hai đỉnh $i'$ và $i''$ cho mỗi công việc. Cung từ $i'$ đến $i''$ có cận dưới 1 và khả năng thông qua 1. Có các cung từ $s$ đến mỗi $i'$, từ mỗi $i''$ đến $t$, và từ $i''$ đến $j'$ nếu $b_i + r_{ij} \le a_j$, tất cả với khả năng thông qua 1. Một cung từ $t$ đến $s$ có chi phí 1 và có số công việc làm khả năng thông qua. Mọi chi phí khác bằng 0. Ta tìm một lưu thông rẻ nhất.

Mỗi công việc dùng một máy riêng thì cho một lưu thông, nên lưu thông tồn tại, và theo @exr:fcut-lower-bounds và @sec:fcut-mean-cycle có một lưu thông rẻ nhất là nguyên. Không kể cung $ts$, mạng không có chu trình, vì thời gian tiến về phía trước trên mỗi cung giữa các công việc. Vậy lưu thông không kể cung này là một tổng các đường đi từ $s$ đến $t$ với lượng 1. Mỗi đường đi là danh sách các công việc của một máy, và mỗi công việc nằm trên đúng một đường đi. Chi phí là số đường đi. Ngược lại, mỗi kế hoạch cho các máy cho một lưu thông.

Trong ví dụ, công việc 4 có thể theo sau công việc 1, vì $10 + 1 \le 11$. Công việc 3 không thể theo sau công việc 1, vì $11 > 10$, và công việc 4 không thể theo sau công việc 2, vì $12 > 11$. Vậy có nhiều nhất một cung giữa các công việc, và số nhỏ nhất là 3 máy.
:::

::: solution exr:fcut-planar
Cho $G' = G + e_0$. Vì $G$ liên thông, $e_0$ nằm trên một chu trình của $G'$, và do đó $F_1 \ne F_2$.

*Từ một lát cắt đến một đường đi.* Cho $U$ chứa $s$ và không chứa $t$, và cho $S$ là lát cắt của $U$ trong $G'$. Nó gồm $\delta(U)$ và $e_0$. Biên của một mặt là một hành trình đóng. Nó đổi giữa $U$ và phần bên ngoài một số chẵn lần. Vậy trong đồ thị gồm các cạnh đối ngẫu $e^*$, $e \in S$, mỗi đỉnh có bậc chẵn. Khi bỏ $e_0^*$, chỉ đúng $F_1^*$ và $F_2^*$ có bậc lẻ. Mỗi thành phần của một đồ thị có một số chẵn đỉnh bậc lẻ, nên cả hai thuộc cùng một thành phần. Do đó các cạnh đối ngẫu của $\delta(U)$ chứa một đường đi từ $F_1^*$ đến $F_2^*$. Độ dài của nó nhiều nhất là $u(\delta(U))$. Vậy khoảng cách nhiều nhất là $\lambda(s, t)$.

*Từ một đường đi đến một lát cắt.* Lấy một đường đi ngắn nhất từ $F_1^*$ đến $F_2^*$ không qua đỉnh nào hai lần, và khép kín nó bằng $e_0^*$. Đây là một đường cong đơn khép kín. Nó cắt $e_0$ đúng một lần, nên $s$ và $t$ nằm ở hai phía khác nhau của nó. Cho $U$ là tập các đỉnh ở phía của $s$. Một cạnh của $G$ từ $U$ đến một đỉnh ở ngoài thì cắt đường cong, nên cạnh đối ngẫu của nó nằm trên đường đi. Do đó $u(\delta(U))$ nhiều nhất là độ dài của đường đi, và $\lambda(s, t)$ nhiều nhất là khoảng cách.
:::

::: solution exr:fcut-random-st
Trong một lát cắt giữa $s$ và $t$, mỗi $v_i$ tốn 1 nếu nó ở phía của $s$, và 3 nếu nó ở phía của $t$. Vậy lát cắt nhỏ nhất có mọi $v_i$ ở phía của $s$. Nó là duy nhất, và khả năng thông qua của nó là $n - 2$.

Thuật toán chỉ trả về nó nếu không cạnh nào tại $t$ từng được chọn. Khi đó mỗi phép co đưa một $v_i$ vào nhóm của $s$. Khi còn lại $j$ đỉnh trong các $v_i$, các cạnh giữa $s$ và chúng có tổng khả năng thông qua là $3j$. Các cạnh tại $t$ có tổng là $n - 2$. Vậy bước tiếp theo là tốt với xác suất
$$ \frac{3j}{3j + (n - 2)} \le \frac{3j}{3j + j} = \frac34 . $$
Có $n - 2$ bước, với $j = n - 2, \dots, 1$, và tích nhiều nhất là $(3/4)^{n-2}$.

Lát cắt $\{v_i\}$ có khả năng thông qua 4, và $n - 2 \ge 5$. Vậy lát cắt giữa $s$ và $t$ không phải là lát cắt cực tiểu toàn cục, và định lý không nói gì về nó.
:::

::: solution exr:fcut-random-trees
Phép thử `TestRandomTrees` của gói chương trình tạo ra các đồ thị này. Một đồ thị liên thông khi và chỉ khi lát cắt cực tiểu toàn cục của nó có khả năng thông qua dương. Bảng sau cho kết quả với 1000 đồ thị liên thông có mười đỉnh.

| $p$ | số nhãn khác nhau, trung bình | một đỉnh đơn lẻ là lát cắt cực tiểu toàn cục |
| --- | --- | --- |
| 0.2 | 6.62 | 734 lần |
| 0.3 | 7.13 | 868 lần |
| 0.5 | 7.66 | 976 lần |

Nhiều nhất có thể có chín nhãn. Khi có nhiều cạnh hơn, các nhóm lớn hơn có nhiều cạnh ra bên ngoài, và chỗ yếu nhất gần như luôn là một đỉnh đơn lẻ.
:::

::: solution exr:fcut-lean-cut
Cả hai vế là các tổng trên mọi cặp có thứ tự $(v, x)$. Vậy chỉ cần so sánh các số hạng của một cặp. Có 16 trường hợp, tùy theo $v$ và $x$ có thuộc $U$ và có thuộc $W$ hay không. Trong mỗi trường hợp, khẳng định là một trong $0 \le 0$, $w \le w$, $2w \le 2w$ và $0 \le w$.

```lean
import Mathlib

variable {V : Type*} [Fintype V] [DecidableEq V]

/-- The sum of the weights of the ordered pairs that leave `U`. -/
def cut (w : V → V → ℝ) (U : Finset V) : ℝ :=
  ∑ v, ∑ x, if v ∈ U ∧ x ∉ U then w v x else 0

theorem cut_inter_add_cut_union (w : V → V → ℝ) (hw : ∀ v x, 0 ≤ w v x) (U W : Finset V) :
    cut w (U ∩ W) + cut w (U ∪ W) ≤ cut w U + cut w W := by
  simp only [cut, ← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun v _ => Finset.sum_le_sum fun x _ => ?_
  have := hw v x
  by_cases h1 : v ∈ U <;> by_cases h2 : v ∈ W <;> by_cases h3 : x ∈ U <;> by_cases h4 : x ∈ W <;>
    simp [h1, h2, h3, h4, this]
```

Nếu $w$ đối xứng và $w(v, x)$ là khả năng thông qua của mọi cạnh giữa $v$ và $x$, thì `cut w U` là $u(\delta(U))$.
:::

::: solution exr:fcut-fifo
Cho $\Phi$ là độ cao lớn nhất của một đỉnh hoạt động, và là 0 nếu không có đỉnh nào như thế. Lúc bắt đầu $\Phi = 0$. Trong một lượt, mỗi đỉnh được xử lý nhiều nhất một lần.

*Một lượt không có phép gán nhãn lại.* Mọi đỉnh hoạt động sau lượt này đều đã nhận một phép đẩy trong lượt. Một phép đẩy từ $v$ đi đến độ cao $h(v) - 1$. Vậy $\Phi$ giảm ít nhất 1. Nếu sau lượt không còn đỉnh nào hoạt động, điều này cũng đúng, vì một đỉnh hoạt động thực hiện phép đẩy có độ cao ít nhất là 1.

*Một lượt có các phép gán nhãn lại.* Cho $w$ là đỉnh hoạt động sau lượt này, với độ cao $\Phi$. Ở phép đẩy cuối cùng đến $w$, từ $v$, ta có $h(v) = h(w) + 1$, và về sau $w$ không được gán nhãn lại. Lúc bắt đầu lượt, $v$ đang hoạt động. Vậy $h(w)$ nhỏ hơn giá trị cũ của $\Phi$ cộng với phần tăng độ cao của $v$ trong lượt này. Do đó phần tăng của $\Phi$ nhiều nhất là tổng mọi phần tăng độ cao trong lượt.

Theo chứng minh của @thm:fcut-push-relabel, mỗi độ cao nhiều nhất là $2n - 1$, nên mọi phần tăng cộng lại nhỏ hơn $2n^2$. Có ít hơn $2n^2$ lượt có phép gán nhãn lại. Trong các lượt khác, $\Phi$ giảm ít nhất 1, mà tổng cộng nó tăng ít hơn $2n^2$. Vậy có ít hơn $2n^2$ lượt như thế, và tất cả có nhiều nhất $4n^2$ lượt.

Sau một phép đẩy không làm đầy cung, lượng dư của đỉnh bằng 0, và việc xử lý đỉnh đó kết thúc. Vậy mỗi lượt có nhiều nhất $n$ phép đẩy như thế, và mọi lượt cộng lại có nhiều nhất $4n^3$. Chứng minh của định lý đếm được $O(nm)$ bước cho các phép đẩy làm đầy, các phép gán nhãn lại và việc đi qua các danh sách. Tất cả là $O(nm + n^3)$.
:::

::: solution exr:fcut-tree-separation
Đa diện đòi hỏi $\lvert U \rvert - x(E[U]) \ge 1$ với mỗi tập $U$ khác rỗng. Đặt $p(v) = 1 - \frac12 x(\delta(v))$. Đẳng thức đã cho dẫn đến
$$ \lvert U \rvert - x(E[U]) = \sum_{v \in U} p(v) + \tfrac12 x(\delta(U)) . $$
Hãy dựng một mạng với các đỉnh của $G$ và hai đỉnh mới $s$ và $t$. Mỗi cạnh $e$ của $G$ trở thành hai cung ngược chiều nhau có khả năng thông qua $\frac12 x_e$. Nếu $p(v) \ge 0$, có một cung từ $v$ đến $t$ với khả năng thông qua $p(v)$. Nếu $p(v) < 0$, có một cung từ $s$ đến $v$ với khả năng thông qua $-p(v)$. Lát cắt $\{s\} \cup U$ có khả năng thông qua
$$ \tfrac12 x(\delta(U)) + \sum_{v \in U,\ p(v) \ge 0} p(v) + \sum_{v \notin U,\ p(v) < 0} (-p(v)) = \lvert U \rvert - x(E[U]) + q , $$
trong đó $q = \sum_{p(v) < 0} (-p(v))$ không phụ thuộc vào $U$.

Tập $U$ không được rỗng. Vậy với mỗi đỉnh $r$, hãy thêm một cung từ $s$ đến $r$ với khả năng thông qua lớn hơn tổng của mọi khả năng thông qua khác, và tính một lát cắt nhỏ nhất. Lát cắt này có $r$ thuộc $U$, và cung mới không được tính vào. Như vậy là $n$ lần tính. Nếu giá trị nhỏ nhất của $\lvert U \rvert - x(E[U])$ gặp được nhỏ hơn 1, thì tập $U$ của nó cho một bất đẳng thức bị vi phạm. Nếu không, $x$ thuộc đa diện.
:::

::: solution exr:fcut-alpha-cuts
Cho $\delta(U)$ là một lát cắt có khả năng thông qua nhiều nhất là $\alpha \lambda(G)$. Ở đây $\lambda(G) > 0$, vì $G$ liên thông. Khi đồ thị có $i > r$ đỉnh, mỗi đỉnh là một lát cắt của $G$ và có khả năng thông qua ít nhất là $\lambda(G)$. Vậy tổng khả năng thông qua ít nhất là $i \lambda(G)/2$, và bước tiếp theo phá hỏng $\delta(U)$ với xác suất nhiều nhất là $2\alpha/i = r/i$. Lát cắt sống sót cho đến khi còn $r$ đỉnh với xác suất ít nhất là
$$ \prod_{i=r+1}^{n} \frac{i - r}{i} = \frac{(n-r)!\, r!}{n!} = \binom nr^{-1} . $$
Bây giờ hãy chọn một trong $2^{r-1} - 1$ lát cắt của $r$ đỉnh cuối cùng, mỗi lát cắt với cùng xác suất. Vậy lát cắt cố định $\delta(U)$ là kết quả với xác suất ít nhất là $1/\bigl((2^{r-1} - 1)\binom nr\bigr)$. Các lát cắt khác nhau là các kết quả khác nhau, và tổng các xác suất nhiều nhất là 1. Vậy có nhiều nhất $(2^{r-1} - 1)\binom nr$ lát cắt như thế. Vì $2^{r-1} \le r!$, số này nhiều nhất là $r!\, \frac{n^r}{r!} = n^{2\alpha}$. Với $r = 2$, ta lại được @thm:fcut-karger.
:::

::: solution exr:fcut-hu
1. Cho $U$ tách cả hai cặp. Loại hàng thứ nhất phải đưa giá trị của nó qua $\delta(U)$, và loại thứ hai cũng vậy. Vậy tổng các giá trị nhiều nhất là $\sum_{e \in \delta(U)} (\lvert f_1(e) \rvert + \lvert f_2(e) \rvert) \le u(\delta(U))$.
2. Cho $\lambda_i = \lambda(s_i, t_i)$. Nếu $\lambda_1 \ge M$, thì $k_2 = 0$. Nếu không, $k_1 = \lambda_1 < M$, và ta chứng minh $M \le \lambda_1 + \lambda_2$. Cho $U$ là một lát cắt nhỏ nhất giữa $s_1$ và $t_1$. Nó không tách $s_2$ và $t_2$, vì khả năng thông qua của nó nhỏ hơn $M$. Lấy phần bù nếu cần, để có $s_2, t_2 \notin U$. Cho $W$ là một lát cắt nhỏ nhất giữa $s_2$ và $t_2$. Nếu nó tách $s_1$ và $t_1$, thì $M \le \lambda_2$. Nếu không, ta có thể giả sử $s_1, t_1 \notin W$. Khi đó $U \cup W$ tách cả hai cặp. Mỗi cạnh của $\delta(U \cup W)$ thuộc $\delta(U)$ hoặc thuộc $\delta(W)$. Vậy $M \le \lambda_1 + \lambda_2$.
3. Thay mỗi cạnh bằng hai cung ngược chiều nhau. Thêm một đỉnh phát $s$ với các cung đến $s_1$ có khả năng thông qua $k_1$ và đến $s_2$ có khả năng thông qua $k_2$, và một đỉnh thu $t$ với các cung từ $t_1$ có khả năng thông qua $k_1$ và từ $t_2$ có khả năng thông qua $k_2$. Ta chứng minh rằng mỗi lát cắt $\{s\} \cup U$ có khả năng thông qua ít nhất là $k_1 + k_2$. Các cung mới tại cặp $i$ góp 0 nếu $s_i \in U$ và $t_i \notin U$, và góp ít nhất $k_i$ trong mọi trường hợp khác. Nếu cả hai cặp góp ít nhất $k_i$, ta xong. Nếu chỉ cặp 1 góp 0, thì $u(\delta(U)) \ge \lambda_1 \ge k_1$, và cặp 2 góp $k_2$. Nếu chỉ cặp 2 góp 0, thì $u(\delta(U)) \ge \lambda_2 \ge k_2$ theo phần 2, và cặp 1 góp $k_1$. Nếu cả hai góp 0, thì $U$ tách cả hai cặp, và $u(\delta(U)) \ge M = k_1 + k_2$. Vậy có một luồng có giá trị $k_1 + k_2$. Nó làm đầy mọi cung mới. Hãy trừ đi phần chạy theo hai chiều ngược nhau trên cùng một cạnh. Ta được $f$ với $\lvert f(e) \rvert \le u(e)$. Trong chứng minh không có gì thay đổi nếu ta đổi chỗ hai tên $s_2$ và $t_2$, và như vậy ta được $g$.
4. Cho $f_1 = \frac12(f + g)$ và $f_2 = \frac12(f - g)$. Trong $f$, đỉnh $s_2$ gửi đi $k_2$, còn trong $g$ nó nhận $k_2$. Vậy $f_1$ đưa $k_1$ từ $s_1$ đến $t_1$, và cặp thứ hai triệt tiêu. Cũng như thế, $f_2$ đưa $k_2$ từ $s_2$ đến $t_2$, và cặp thứ nhất triệt tiêu. Với mỗi cạnh
$$ \lvert f_1(e) \rvert + \lvert f_2(e) \rvert = \max(\lvert f(e) \rvert, \lvert g(e) \rvert) \le u(e) . $$
Vậy ta đạt tới tổng $k_1 + k_2 = M$. Với các khả năng thông qua nguyên, $M$, $k_1$ và $k_2$ là số nguyên, và có thể chọn $f$ và $g$ nguyên. Vậy $f_1$ và $f_2$ là bội của $\frac12$.

   Các luồng nguyên là không đủ. Hãy lấy một chu trình $a, b, c, d$ và thêm bốn cạnh $s_1 a$, $s_2 b$, $t_1 c$, $t_2 d$, tất cả với khả năng thông qua 1. Với cả hai loại hàng, hãy gửi $\frac12$ theo mỗi phía của chu trình. Mỗi cạnh của chu trình đều đầy, và cả hai giá trị là 1. Vậy $M = 2$, vì nhiều nhất 1 đơn vị có thể ra khỏi mỗi đỉnh phát. Một luồng nguyên của loại hàng thứ nhất với giá trị 1 dùng cả hai cạnh của chu trình tại $b$ hoặc cả hai cạnh tại $d$. Khi đó loại hàng thứ hai không thể ra khỏi $b$ hoặc không thể đến $d$. Vậy các luồng nguyên chỉ đạt tới tổng 1.
:::
