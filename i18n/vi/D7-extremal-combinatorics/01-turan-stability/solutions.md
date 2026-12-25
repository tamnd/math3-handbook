---
title: "Lời giải"
source: content/D7-extremal-combinatorics/01-turan-stability/solutions.md
source_hash: "4315a761"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tstb-opening
1. Với 9 cạnh chỉ có $K_{3,3}$, theo định lý Mantel. Một đồ thị trên 6 đỉnh không có tam giác và không phải là đồ thị hai phía có nhiều nhất $\lfloor \frac{25}{4} \rfloor + 1 = 7$ cạnh. Vậy với 8 cạnh, đồ thị là đồ thị hai phía, và hai phía của nó thỏa mãn $k(6 - k) \ge 8$. Nó là $K_{2,4}$, hoặc là $K_{3,3}$ bỏ đi một cạnh.
2. Phải xóa $a^2 = 9$ cạnh. Đồ thị có 15 đỉnh và $5 \cdot 9 = 45$ cạnh, còn $\lfloor \frac{225}{4} \rfloor = 56$.
3. Lấy $K_{3,3}$, xóa một cạnh $xy$, và nối một đỉnh mới $w$ với $x$ và $y$. Đồ thị này có $9 - 1 + 2 = 10$ cạnh và không có tam giác. Với một cạnh $x'y'$ trong phần còn lại, $w\,x\,y'\,x'\,y$ là một chu trình 5 đỉnh.
:::

::: answer chk:tstb-supersaturation
1. Ở đây $\lfloor \frac{64}{4} \rfloor + 1 = 17$. Đồ thị có một tam giác. Ta xóa một cạnh của tam giác này, và còn lại 17 cạnh, nên còn lại ít nhất 4 tam giác. Vậy định lý Rademacher cho ít nhất $4 + 1 = 5$ tam giác. Bất đẳng thức Moon và Moser cho $\frac{18}{3} \left( \frac{4 \cdot 18}{8} - 8 \right) = 6$, tốt hơn trong trường hợp này.
2. Đồ thị $T_3(6)$ có $n = 6$, $m = 12$ và $2 \cdot 2 \cdot 2 = 8$ tam giác. Vế trái là $\frac{8}{12} = \frac{2}{3}$. Vế phải là $\frac{1}{3} \left( \frac{4 \cdot 12}{6} - 6 \right) = \frac{2}{3}$.
3. Từ $\frac{1}{2} \left( 1 - \frac{1}{x} \right) = 0.3$ ta được $\frac{1}{x} = 0.4$, nên $x = 2.5$. Với $r = 2$, cận là $\left( \frac{n}{2.5} \right)^3 \cdot \frac{2.5 \cdot 1.5 \cdot 0.5}{6} = 0.02\, n^3$.
:::

::: answer chk:tstb-majorization
1. Ta có $N(b) = \{a, c\}$, nên $V_1 = \{b, d\}$ và $U_1 = \{a, c\}$. Không có cạnh nào bên trong $\{a, c\}$, nên $V_2 = \{a, c\}$. Đồ thị $H$ là chu trình 4 đỉnh $a\,b\,c\,d$. Nó có cạnh mới $ad$.
2. Một đồ thị không chứa $K_2$ thì không có cạnh nào. Khi đó $V_1 = V$, và $H$ không có cạnh nào. Định lý nói rằng $0 \ge 0$ với mỗi bậc.
3. Tập $V_1$ có $n - \Delta$ đỉnh, vì $x_1$ có $\Delta$ láng giềng. Với $r = 2$, đồ thị $H$ là $K_{n - \Delta, \Delta}$, nên $e(G) \le e(H) = \Delta(n - \Delta)$.
:::

::: answer chk:tstb-furedi
1. Ta có $t_3(12) = 48$, nên $t = 3$, và xóa không quá 3 cạnh thì đồ thị trở thành đồ thị 3-phần.
2. Ở số phần. Các đỉnh $x_1, x_2, \dots$ đôi một kề nhau, nên có nhiều nhất $r$ đỉnh như vậy. Khi đó $H$ là đồ thị $r$-phần và có nhiều nhất $t_r(n)$ cạnh.
3. Theo @eq:tstb-inner, $\sum_i e(V_i) \le e(H) - e(G)$. Ở đây $V_1$ có $n - \Delta$ đỉnh và $V_2$ có $\Delta$ đỉnh, hoặc không có $V_2$ khi $\Delta = 0$. Vậy $e(H) = \Delta(n - \Delta)$, và ta xóa các cạnh nằm bên trong các phần.
:::

::: answer chk:tstb-stability
1. Đồ thị $T_2(4)$ là một chu trình 4 đỉnh. Tâm của $K_{1,3}$ có bậc 2 trong mỗi bản sao của chu trình 4 đỉnh, nên có nhiều nhất 2 cạnh chung, và có thể đạt được 2 cạnh. Khoảng cách là $3 + 4 - 2 \cdot 2 = 3$.
2. Định lý cho $\delta = \min \left( \frac{0.02}{6}, \frac{0.0004}{4} \right) = 0.0001$. Với $n = 1000$, có thể thiếu $0.0001 \cdot 10^6 = 100$ cạnh.
3. Phải xóa ít nhất $D = 101$ cạnh. @lem:tstb-far cho ít nhất $\frac{100}{6}(2450 + 101 - 2500) = \frac{100 \cdot 51}{6} = 850$ tam giác.
:::

::: answer chk:tstb-minimum-degree
1. Ở đây $r = 4$, và $\frac{3r - 4}{3r - 1}\, n = \frac{8}{11} \cdot 20 = 14.5\ldots < 15$. Vậy ta áp dụng được @thm:tstb-aes.
2. Gọi chu trình 5 đỉnh là $1, 2, 3, 4, 5$. Khi đó $v = 1$, $w_1 = 3$, $w_2 = 4$, $S = \{2\}$ và $T = \{5\}$. Ở đây $k = 0$, và @eq:tstb-brandt nói rằng $\delta \le \left( 1 - \frac{3}{5} \right) n = \frac{2n}{5}$.
3. Chứng minh dùng $0 \le k \le r - 2$, điều không thể xảy ra với $r = 1$. Phát biểu vẫn đúng với $r = 1$: một đồ thị không chứa $K_2$ thì không có cạnh nào, nên nó là đồ thị 1-phần.
:::

::: answer chk:tstb-bipartite-distance
1. Định lý cho $\min \left( 30, 60 - \frac{4 \cdot 3600}{400} \right) = \min(30, 24) = 24$. Giả thuyết cho $\frac{400}{25} = 16$.
2. Gọi chu trình 5 đỉnh là $0, 1, 2, 3, 4$, và cho 5 kề với 0. Có $m = 6$ cạnh, và các bậc của $0, \dots, 5$ là $3, 2, 2, 2, 2, 1$. Với $e(R_v) = 6 - \sum_{u \in N(v)} d(u)$, ta được $1, 1, 2, 2, 1, 3$. Trung bình là $\frac{10}{6}$, và cận của định lý là $6 - \frac{4 \cdot 36}{36} = 2$.
3. Hiệu là $\frac{n^2}{4} - 2m + \frac{4m^2}{n^2} = \left( \frac{n}{2} - \frac{2m}{n} \right)^2 \ge 0$. Hai số chỉ bằng nhau khi $m = \frac{n^2}{4}$. Vậy với $r = 2$, @thm:tstb-efps ít nhất cũng tốt bằng @thm:tstb-furedi, nếu ta làm tròn cả hai cận xuống số nguyên.
:::

::: answer chk:tstb-computing
1. Gọi chu trình 5 đỉnh là $0, 1, 2, 3, 4$, và cho 5 kề với 0. Khi đó $x_1 = 0$ có bậc 3, $V_1 = \{0, 2, 3\}$ và $U = \{1, 4, 5\}$. Không có cạnh nào bên trong $U$, nên $V_2 = \{1, 4, 5\}$. Có một cạnh nằm bên trong một phần, đó là cạnh $23$.
2. Chúng tạo thành một đồ thị con đầy đủ. Nếu có $k$ đỉnh như vậy thì $G$ chứa $K_k$. Có thể có một đồ thị con đầy đủ lớn hơn, vì cách chọn là tham lam.
3. Một phân hoạch thành hai phía không thay đổi khi ta đổi chỗ hai phía cho nhau. Vậy ta có thể cố định phía của một đỉnh, ở đây là đỉnh $n - 1$.
:::

## Bài tập

::: solution exr:tstb-turan-plus-edge
Cho cạnh $xy$ nối hai đỉnh của cùng một phần của $K_{4,4}$. Mỗi tam giác phải chứa $xy$, vì $K_{4,4}$ không có tam giác nào, và đỉnh thứ ba là một đỉnh bất kỳ trong 4 đỉnh của phần kia. Vậy có 4 tam giác. Cận của Rademacher là $\lfloor 8/2 \rfloor = 4$. Bất đẳng thức Moon và Moser cho $\frac{17}{3} \left( \frac{4 \cdot 17}{8} - 8 \right) = \frac{17}{6} = 2.83\ldots$, nên có ít nhất 3 tam giác.

Trong $T_3(9)$ mỗi phần có 3 đỉnh. Một đồ thị con đầy đủ trên 4 đỉnh phải chứa cạnh mới, và một đỉnh của mỗi phần trong hai phần còn lại. Có $3 \cdot 3 = 9$ đồ thị con như vậy.
:::

::: solution exr:tstb-five-vertices
Nếu đồ thị không phải là đồ thị hai phía thì chu trình lẻ ngắn nhất của nó có độ dài 5, vì không có tam giác. Chu trình này có đủ cả 5 đỉnh và 5 cạnh, nên đồ thị là chu trình 5 đỉnh. Chỉ cần xóa một cạnh để nó trở thành đồ thị hai phía.

Nếu đồ thị là đồ thị hai phía thì hai phía của nó có 1 và 4 đỉnh, hoặc 2 và 3 đỉnh. Trong trường hợp thứ nhất có nhiều nhất 4 cạnh. Trong trường hợp thứ hai đồ thị là $K_{2,3}$ bỏ đi một trong 6 cạnh của nó. Mọi cạnh này đều có vai trò như nhau, nên đây chỉ là một đồ thị. Ta không phải xóa cạnh nào.
:::

::: solution exr:tstb-prism
Cả hai đồ thị đều có 9 cạnh. Xét một bản sao của $K_{3,3}$ trên các đỉnh của lăng trụ, có hai phía là $A$ và $B$. Mỗi tam giác trong hai tam giác của lăng trụ có hai đỉnh ở cùng một phía, nên nó có một cạnh không thuộc bản sao này. Vậy có nhiều nhất $9 - 2 = 7$ cạnh chung, và khoảng cách ít nhất là $9 + 9 - 2 \cdot 7 = 4$.

Lấy $A = \{1, 2', 3'\}$ và $B = \{2, 3, 1'\}$. Các cạnh của lăng trụ nằm bên trong hai phía là $2'3'$ và $23$. Vậy có 7 cạnh chung, và khoảng cách bằng 4.
:::

::: solution exr:tstb-23-edges
Theo @thm:tstb-furedi, xóa $25 - 23 = 2$ cạnh là đủ. @thm:tstb-efps cho $23 - \frac{4 \cdot 529}{100} = 1.84$, nên xóa 1 cạnh là đủ. Theo @prop:tstb-nonbipartite, một đồ thị trên 10 đỉnh không có tam giác và không phải là đồ thị hai phía có nhiều nhất $\lfloor \frac{81}{4} \rfloor + 1 = 21$ cạnh. Vậy đồ thị đã cho là đồ thị hai phía, và ta không phải xóa cạnh nào.
:::

::: solution exr:tstb-dense-conjecture
Đặt $c = m/n^2 \ge \frac{1}{5}$. Theo @thm:tstb-efps, xóa không quá $(c - 4c^2)\, n^2$ cạnh là đủ. Hàm số $c - 4c^2$ có đạo hàm $1 - 8c < 0$ trong khoảng này, nên nó không vượt quá giá trị của nó tại $\frac{1}{5}$, và giá trị đó là $\frac{1}{5} - \frac{4}{25} = \frac{1}{25}$. Hàm số giảm ngặt, nên chỉ với $m = \frac{n^2}{5}$ ta mới được đúng con số $\frac{n^2}{25}$.
:::

::: solution exr:tstb-rademacher-sharp
1. Gọi $X$ là phần lớn hơn của $T_2(n)$, có $\lceil n/2 \rceil$ đỉnh, và gọi $Y$ là phần kia. Chọn $x \in X$ và nối nó với $q$ đỉnh khác của $X$. Điều này làm được khi $q \le \lceil n/2 \rceil - 1$. Các cạnh mới tạo thành một hình sao, và không có tam giác nào bên trong $X$. Không tam giác nào có hai đỉnh trong $Y$. Vậy mỗi tam giác gồm một cạnh mới và một đỉnh của $Y$, và có $q \lfloor n/2 \rfloor$ tam giác. Với $n \ge 3$, ta được phép lấy $q = 1$, và khi đó có $\lfloor n/2 \rfloor$ tam giác.
2. Cạnh mới tạo thành một tam giác với mỗi đỉnh của phần lớn hơn, nên có $\lceil n/2 \rceil = \lfloor n/2 \rfloor + 1$ tam giác. Con số này lớn hơn giá trị nhỏ nhất một đơn vị.
3. Đồ thị $K_{2,2,2} = T_3(6)$ có 12 cạnh và $2 \cdot 2 \cdot 2 = 8 < 9$ tam giác.
:::

::: solution exr:tstb-moon-moser-edges
1. Với $s = 2$, bất đẳng thức là $\frac{k_3}{m} \ge \frac{1}{3} \left( \frac{4m}{n} - n \right)$. Vậy $k_3 \ge \frac{m(4m - n^2)}{3n}$.
2. Với $s = 2$, các tập $C$ là các đỉnh đơn lẻ, và $a(C)$ là bậc. Cận dưới cho $P$ dùng bất đẳng thức Cauchy-Schwarz cho các bậc, và đẳng thức xảy ra khi và chỉ khi mọi bậc bằng nhau. Cận trên dùng việc mỗi đỉnh không kề đồng thời với cả hai đầu mút của một cạnh $A$ cho nhiều nhất một tập $B$ ghép cặp với $A$. Đẳng thức xảy ra khi và chỉ khi mỗi đỉnh như vậy nằm ngoài $A$ đều kề với một đầu mút của $A$. Bất đẳng thức cuối cùng trở thành đẳng thức khi và chỉ khi ở cả hai cận đều có đẳng thức.
3. Trong một đồ thị đa phần đầy đủ có các phần cùng kích thước, mọi bậc đều bằng nhau. Hai đầu mút của một cạnh nằm trong hai phần khác nhau, nên mỗi đỉnh khác kề với ít nhất một trong hai đầu mút đó. Bây giờ cho $G$ thỏa mãn hai điều kiện của phần 2. Giả sử $u$ và $v$ không kề nhau, $v$ và $w$ không kề nhau, và $u \ne w$. Nếu $uw$ là một cạnh thì $v$ phải kề với một trong hai đầu mút của nó. Vậy $u$ và $w$ không kề nhau. Do đó quan hệ “bằng nhau hoặc không kề nhau” là một quan hệ tương đương, và $G$ là đồ thị đa phần đầy đủ. Một đỉnh trong một phần có $p$ đỉnh có bậc $n - p$, nên mọi phần có cùng kích thước. Có ít nhất 2 phần vì $m \ge 1$.
:::

::: solution exr:tstb-majorizing-graphs
1. Mọi bậc đều là 2, nên $x_1$ có thể là một đỉnh $i$ bất kỳ. Khi đó $U_1 = \{i - 1, i + 1\}$, lấy theo modulo 5, không có cạnh nào, và $H$ là đồ thị hai phía đầy đủ có hai phía là $\{i - 1, i + 1\}$ và ba đỉnh còn lại. Năm cách chọn $i$ cho năm tập hai đỉnh khác nhau, nên có 5 đồ thị. Tất cả đều đẳng cấu với $K_{2,3}$.
2. Mọi bậc trong $G$ đều là 1. Mọi bậc trong $K_{1,3}$ và trong $K_{2,2}$ đều ít nhất là 1, nên mỗi bản sao của một trong hai đồ thị này đều trội hơn $G$ về bậc. Trong cách dựng, $x_1$ có bậc 1, nên $V_1$ có 3 đỉnh và $H \cong K_{1,3}$. Đồ thị $K_{2,2}$ không xuất hiện.
3. Bậc lớn nhất là 2. Nó xuất hiện tại ba đỉnh của tam giác và tại đỉnh giữa của đường đi. Nếu $x_1$ là đỉnh giữa thì $U_1$ gồm hai đầu mút của đường đi, không có cạnh nào. Vậy $H = K_{4,2}$ có 8 cạnh. Nếu $x_1$ nằm trong tam giác thì $U_1$ gồm hai đỉnh kề nhau, và chúng cho hai phần. Vậy $H = K_{4,1,1}$ có $4 + 4 + 1 = 9$ cạnh.
:::

::: solution exr:tstb-best-nonbipartite
1. Lấy $K_{p,q}$ với $p = \lfloor \frac{n-1}{2} \rfloor$ và $q = \lceil \frac{n-1}{2} \rceil$. Vì $n \ge 5$, cả hai số đều ít nhất là 2. Xóa một cạnh $xy$, thêm một đỉnh mới $w$, và nối nó với $x$ và $y$. Có $n$ đỉnh và $pq - 1 + 2 = \lfloor \frac{(n-1)^2}{4} \rfloor + 1$ cạnh. Một tam giác sẽ phải chứa $w$, $x$ và $y$, nhưng $x$ và $y$ không kề nhau. Chọn $x' \ne x$ ở phía của $x$ và $y' \ne y$ ở phía của $y$. Khi đó $w\,x\,y'\,x'\,y$ là một chu trình 5 đỉnh, nên đồ thị không phải là đồ thị hai phía.
2. Số cạnh là $1 \cdot 2 + 2 \cdot 2 + 2 \cdot 2 + 2 \cdot 1 + 1 \cdot 1 = 13$, và $\lfloor \frac{49}{4} \rfloor + 1 = 13$. Mỗi bậc là tổng kích thước của hai tập kề bên: $1 + 2 = 3$, $1 + 2 = 3$, $2 + 2 = 4$, $2 + 1 = 3$ và $2 + 1 = 3$. Vậy bậc nhỏ nhất là 3. Trong đồ thị của phần 1, đỉnh $w$ có bậc 2.
:::

::: solution exr:tstb-pentagon-clique
1. Một đồ thị con đầy đủ có nhiều nhất 2 đỉnh trong chu trình 5 đỉnh và nhiều nhất $r - 2$ đỉnh trong phần còn lại, nên không có $K_{r+1}$. Một cách tô màu đúng dùng ít nhất 3 màu trên chu trình 5 đỉnh và $r - 2$ màu khác trên $K_{r-2}$, nên $G$ không phải là đồ thị $r$-phần. Một đỉnh của chu trình 5 đỉnh có bậc $2 + (r - 2) = r$. Một đỉnh của $K_{r-2}$ có bậc $n - 1 = r + 2$. Vậy $\delta(G)/n = \frac{r}{r + 3}$. Với $r = 2$, tỉ số này là $\frac{2}{5} = \frac{3r - 4}{3r - 1}$. Với $r \ge 3$ nó nhỏ hơn, vì $(3r - 4)(r + 3) - r(3r - 1) = 6r - 12 > 0$.
2. Đặt $\beta = b/a$. Khi đó $n = (5 + (r - 2) \beta)\, a$. Hai loại đỉnh có bậc lần lượt là $(2 + (r - 2) \beta)\, a$ và $(5 + (r - 3) \beta)\, a$. Chia cho $n$, ta được
$$ 1 - \frac{3}{5 + (r - 2) \beta} \qquad \text{và} \qquad 1 - \frac{\beta}{5 + (r - 2) \beta} . $$
Số thứ nhất tăng theo $\beta$. Số thứ hai giảm, vì $\frac{\beta}{5 + (r - 2) \beta} = \frac{1}{5/\beta + r - 2}$ tăng. Với $\beta = 3$, cả hai số đều là $1 - \frac{3}{3r - 1} = \frac{3r - 4}{3r - 1}$. Với $\beta \ne 3$, một trong hai số nhỏ hơn giá trị này, và $\delta(G)/n$ cũng vậy.
3. Khi thay các tập độc lập bằng các đỉnh đơn lẻ, ta có $b = 1$, và $b = 3a$ là không thể. Với $r \ge 3$, tỉ số $\delta(G)/n$ khi đó nhỏ hơn con số trong @thm:tstb-aes, và với $a$ lớn nó gần $\frac{2}{5}$. Các tập có kích thước $3a$ cho đúng con số này.
:::

::: solution exr:tstb-large-cut
1. Một hình sao chỉ có một cách chia thành hai phía: tâm ở một phía và các lá ở phía kia. Với mỗi $W_i$, chọn với xác suất $\frac{1}{2}$ phía nào sang bên trái và phía nào sang bên phải, một cách độc lập với nhau cho mọi $i$. Một đỉnh đơn lẻ sang bên trái hoặc sang bên phải. Mỗi cạnh trong $f$ cạnh nằm bên trong một tập $W_i$ nối hai bên với nhau. Một cạnh giữa hai tập khác nhau nối hai bên với xác suất $\frac{1}{2}$, theo tính độc lập. Vậy kỳ vọng của số cạnh giữa bên trái và bên phải là $f + \frac{m - f}{2} = \frac{m + f}{2}$. Có một cách chọn cho ít nhất số cạnh này (@prop:dp-first-moment).
2. Ta dùng quy nạp theo $n$. Với $n = 1$, lấy một đỉnh đơn lẻ. Cho $n \ge 2$, và lấy một cây khung có gốc cùng một lá $x$ ở khoảng cách lớn nhất đến gốc. Gọi $y$ là đỉnh cha của $x$. Mọi đỉnh con của $y$ đều là lá, vì một đỉnh con của một đỉnh con của $y$ sẽ xa gốc hơn $x$. Nếu có hai đỉnh con của $y$ kề nhau trong $G$, ta lấy chúng làm tập $W_1$, và đó là một hình sao có một cạnh. Nếu không, cho $W_1$ gồm $y$ và mọi đỉnh con của nó. Khi đó $G[W_1]$ là một hình sao với tâm $y$. Trong cả hai trường hợp, phần còn lại của cây liên thông hoặc rỗng. Nếu nó không rỗng, ta dùng giả thiết quy nạp cho đồ thị trên phần còn lại.
3. Một hình sao có $w \ge 2$ đỉnh có $w - 1 \ge \frac{w}{2}$ cạnh. Có nhiều nhất một đỉnh không nằm trong hình sao nào, nên $f \ge \frac{n - 1}{2}$. Theo phần 1, có một đồ thị con hai phía với ít nhất $\frac{m}{2} + \frac{n - 1}{4}$ cạnh. Với $K_n$ và $n$ lẻ, con số này là $\frac{n(n - 1)}{4} + \frac{n - 1}{4} = \frac{(n - 1)(n + 1)}{4}$. Đây là tích của $\frac{n-1}{2}$ và $\frac{n+1}{2}$, và không đồ thị hai phía nào trên $n$ đỉnh có nhiều cạnh hơn.
:::

::: solution exr:tstb-compute-distance
Gọi `Table(n)`, hoặc duyệt các đồ thị của `TriangleFree(n)` và lấy giá trị lớn nhất của `Distance` với mỗi số cạnh $m$.

| $n$ | giá trị lớn nhất của số cạnh phải xóa | với các $m$ này | $\lfloor n^2/25 \rfloor$ |
| --- | --- | --- | --- |
| 1 đến 4 | 0 | mọi $m$ | 0 |
| 5 | 1 | 5 | 1 |
| 6 | 1 | 5 đến 7 | 1 |
| 7 | 1 | 5 đến 10 | 1 |
| 8 | 2 | 10 đến 12 | 2 |
| 9 | 2 | 10 đến 16 | 3 |

Giả thuyết đúng với tất cả các $n$ này. Với $n = 9$, nó cho phép $\frac{81}{25} = 3.24$, nhưng không đồ thị nào phải xóa 3 cạnh. Với các $n$ khác, phần nguyên của $\frac{n^2}{25}$ đạt được. Với $n \ge 5$, số $m$ lớn nhất mà giá trị này dương là $\lfloor \frac{(n-1)^2}{4} \rfloor + 1$, đúng như @prop:tstb-nonbipartite nói.
:::

::: solution exr:tstb-lean-five
Hàm `turanNumber` được định nghĩa qua số cạnh của một đồ thị trên một kiểu hữu hạn, nên Lean có thể tính nó bằng `decide`. Định lý Turán cho cận với `Fintype.card V`, và ta thay số này bằng 5.

```lean
import Mathlib.Combinatorics.SimpleGraph.Extremal.Turan

open SimpleGraph Finset

/-- The Turán graph `T₂(5)` has 6 edges. -/
example : turanNumber 5 2 = 6 := by decide

/-- A graph on 5 vertices with no triangle has at most 6 edges. -/
example {V : Type*} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (hV : Fintype.card V = 5) (h : G.CliqueFree 3) : #G.edgeFinset ≤ 6 := by
  have bound : #G.edgeFinset ≤ turanNumber (Fintype.card V) 2 :=
    CliqueFree.card_edgeFinset_le h
  rw [hV] at bound
  have six : turanNumber 5 2 = 6 := by decide
  omega
```
:::

::: solution exr:tstb-majorization-equality
1. Cho $G$ là chặt, và gọi $H$ là đồ thị của @thm:tstb-degree-majorization. Nó là đồ thị $r$-phần và trội hơn $G$ về bậc, nên nó có cùng các bậc với $G$, và khi đó $H = G$. Vậy $G$ là đồ thị đa phần đầy đủ với nhiều nhất $r$ phần khác rỗng. Giả sử có ít hơn $r$ phần. Nếu một phần có ít nhất 2 đỉnh, ta tách nó thành hai phần khác rỗng. Đồ thị đa phần đầy đủ thu được có nhiều nhất $r$ phần, nó trội hơn $G$ về bậc, và một số bậc lớn hơn, mâu thuẫn. Vậy mọi phần đều có một đỉnh, và $G = K_n$ với $n < r$.
2. Gọi $V(v)$ là phần của $G$ chứa $v$, nên $d_G(v) = n - \lvert V(v) \rvert$. Cho $H$ là một đồ thị $r$-phần trội hơn $G$ về bậc, và cố định một phân hoạch của $V$ thành nhiều nhất $r$ tập độc lập khác rỗng của $H$. Với $W(v)$ như trong gợi ý, $d_H(v) \le n - \lvert W(v) \rvert$. Vậy $\lvert W(v) \rvert \le \lvert V(v) \rvert$ với mỗi $v$. Các đỉnh của một tập $W$ đóng góp $\lvert W \rvert \cdot \frac{1}{\lvert W \rvert} = 1$ vào tổng trong gợi ý, nên
$$ r \ge \sum_v \frac{1}{\lvert W(v) \rvert} \ge \sum_v \frac{1}{\lvert V(v) \rvert} = r . $$
Vậy $\lvert W(v) \rvert = \lvert V(v) \rvert$ với mỗi $v$, và $d_H(v) \le n - \lvert V(v) \rvert = d_G(v)$. Cùng với $d_H(v) \ge d_G(v)$, ta được các bậc bằng nhau.
3. Cho $r = 2$, và cho $G$ và $H$ là các chu trình 4 đỉnh $1\,2\,3\,4$ và $1\,3\,2\,4$. Cả hai là các bản sao của $K_{2,2}$ với mọi bậc bằng 2. Theo phần 2, $G$ là chặt, và $H \neq G$ vì chỉ $H$ có cạnh $13$.
:::

::: solution exr:tstb-stability-k4
1. Với $r = 3$, định lý cho phép lấy $\delta = \min \left( \frac{\varepsilon}{6}, \frac{\varepsilon^2}{6} \right)$, và đó là $\frac{\varepsilon^2}{6}$ khi $\varepsilon \le 1$. Với $\varepsilon = 0.1$ và $n = 600$, nó cho phép thiếu $\frac{0.01}{6} \cdot 360\,000 = 600$ cạnh, còn $t_3(600) = 120\,000$.
2. Đồ thị $H$ có $\frac{1}{2}(n^2 - (k + a)^2 - k^2 - (k - a)^2) = \frac{1}{2}(n^2 - 3k^2) - a^2$ cạnh, và số hạng thứ nhất là $t_3(n)$. Gọi $A_1, A_2, A_3$ là các phần của $H$ theo thứ tự này, gọi $B_1, B_2, B_3$ là các phần của một bản sao của $T_3(n)$, và đặt $x_{ij} = \lvert A_i \cap B_j \rvert$. Khoảng cách chỉnh sửa cũng là số cặp đỉnh không phải là cạnh trong đúng một trong hai đồ thị. Trong cả hai đồ thị, các cặp không phải là cạnh chỉ nằm bên trong các phần, nên khoảng cách đó là
$$ \sum_i \binom{\lvert A_i \rvert}{2} + 3 \binom{k}{2} - 2 \sum_{i,j} \binom{x_{ij}}{2} = 3k^2 + a^2 - \sum_{i,j} x_{ij}^2 . $$
Các số hạng bậc 1 triệt tiêu, vì các số $\lvert A_i \rvert$, các số $\lvert B_j \rvert$ và các số $x_{ij}$ đều có tổng là $n$. Các số $x_{1j}$ có tổng là $k + a$, và mỗi số không vượt quá $k$. Nếu có hai số trong đó nằm hẳn giữa 0 và $k$, ta có thể chuyển 1 đơn vị từ số nhỏ hơn sang số lớn hơn, và tổng các bình phương tăng lên. Vậy $\sum_j x_{1j}^2 \le k^2 + a^2$. Ta cũng có $\sum_j x_{2j}^2 \le k^2$ và $\sum_j x_{3j}^2 \le (k - a)^2$. Do đó khoảng cách chỉnh sửa ít nhất là $3k^2 + a^2 - k^2 - a^2 - k^2 - (k - a)^2 = 2ak - a^2$. Đẳng thức xảy ra khi ta chuyển $a$ đỉnh từ $A_1$ sang $A_3$.
3. Cho $\alpha$ là một số hữu tỉ với $9 \varepsilon < \alpha < 1$. Chọn $k \ge 1$ sao cho $a = \alpha k$ là một số nguyên. Khoảng cách từ $H$ đến $T_3(n)$ là $(2 \alpha - \alpha^2) k^2 > \alpha k^2 > 9 \varepsilon k^2 = \varepsilon n^2$. Vì $H$ không chứa $K_4$ và định lý đúng với $\delta$, đồ thị $H$ thiếu nhiều hơn $\delta n^2$ cạnh. Vậy $\alpha^2 k^2 > 9 \delta k^2$, tức là $\delta < \frac{\alpha^2}{9}$. Điều này đúng với mỗi $\alpha > 9 \varepsilon$ thuộc loại này, nên $\delta \le \frac{81 \varepsilon^2}{9} = 9 \varepsilon^2$.
:::

::: solution exr:tstb-turan-plus-one
1. Một đồ thị con đầy đủ trên $r + 1$ đỉnh có hai đỉnh trong cùng một phần, nên nó chứa cạnh mới. Nó có một đỉnh trong mỗi phần của $r - 1$ phần còn lại, và mỗi phần này có $\frac{n}{r}$ đỉnh.
2. Vì $n$ chia hết cho $r$, ta có $t_r(n) = \left( 1 - \frac{1}{r} \right) \frac{n^2}{2}$ theo @prop:tur-edge-count. Vậy $\frac{1}{x} \cdot \frac{n^2}{2} = \frac{1}{r} \cdot \frac{n^2}{2} - 1$, và từ đó ta có công thức. Từ $n \ge 2r$ ta được $\frac{2}{n^2} \le \frac{1}{2r^2} < \frac{1}{r}$. Vậy $0 < \frac{1}{x} < \frac{1}{r}$ và $x > r$.
3. Cận của @cor:tstb-many-cliques là
$$ \frac{n^{r+1}}{(r+1)!} \prod_{j=1}^{r} \left( 1 - \frac{j}{x} \right) . $$
Với $j < r$, nhân tử ít nhất là $1 - \frac{j}{r} = \frac{r - j}{r}$. Với $j = r$, nhân tử là $1 - r \left( \frac{1}{r} - \frac{2}{n^2} \right) = \frac{2r}{n^2}$. Tích ít nhất là $\frac{(r-1)!}{r^{r-1}} \cdot \frac{2r}{n^2}$. Vậy
$$ k_{r+1}(G) \ge \frac{n^{r+1}}{(r+1)!} \cdot \frac{(r-1)!}{r^{r-1}} \cdot \frac{2r}{n^2} = \frac{2}{r + 1} \left( \frac{n}{r} \right)^{r-1} . $$
Với $r = 2$, con số này là $\frac{2}{3} \cdot \frac{n}{2} = \frac{n}{3}$ tam giác. Định lý Rademacher cho con số tốt nhất $\frac{n}{2}$. Với mỗi $r$ và mọi $n$ đủ lớn chia hết cho $r$, đồ thị của phần 1 có số $K_{r+1}$ nhỏ nhất [@lovaszsimonovits1983]. Ở đây ta không chứng minh điều này.
:::

::: solution exr:tstb-pentagon-map
1. Giả sử $G$ không phải là đồ thị hai phía, và gọi $C$ là một chu trình lẻ ngắn nhất, có độ dài $\ell \ge 5$. Mỗi đỉnh của $G$ có nhiều nhất hai láng giềng trên $C$, như trong chứng minh của @prop:tstb-nonbipartite. Vậy tổng các bậc trên $C$ không vượt quá $2n$, và $\ell \cdot \frac{3n}{8} < 2n$. Điều này cho $\ell < \frac{16}{3}$, nên $\ell = 5$. Một đồ thị hai phía có một đồng cấu đến chu trình 5 đỉnh: cho một phía đến 1 và phía kia đến 2. Vậy ta cho $v_1 \dots v_5$ là một chu trình 5 đỉnh trong $G$.
2. Gọi $x$ là một đỉnh của $G$. Các đỉnh của chu trình kề với $x$ đôi một không kề nhau. Vậy có nhiều nhất hai đỉnh như vậy, và nếu có hai thì chúng có dạng $v_{i-1}, v_{i+1}$. Do đó các tập $A_i$ rời nhau, và một đỉnh của $B$ có nhiều nhất một láng giềng trên chu trình. Tổng các bậc của $v_1, \dots, v_5$ không vượt quá $2(n - \lvert B \rvert) + \lvert B \rvert$ và lớn hơn $\frac{15n}{8}$, nên $\lvert B \rvert < \frac{n}{8}$. Các đỉnh của $A_i$ không kề với $v_{i+2}$ và cũng không kề với $v_{i+3}$. Hai đỉnh này kề nhau, nên lân cận của chúng rời nhau, và hai lân cận có tổng cộng hơn $\frac{6n}{8}$ đỉnh. Vậy $\lvert A_i \rvert < \frac{n}{4}$. Hai đỉnh của $A_i$ có láng giềng chung $v_{i+1}$, và một đỉnh của $A_i$ cùng một đỉnh của $A_{i+2}$ cũng vậy. Các đỉnh có láng giềng chung thì không kề nhau. Vậy chỉ còn lại các cạnh giữa $A_i$ và $A_{i+1}$.
3. Gọi $x$ là một đỉnh. Các mục của danh sách kề với $x$ đôi một không kề nhau. Có nhiều nhất hai mục trong số đó thuộc $v_1, \dots, v_5$. Đỉnh $b$ kề với $a_1$ và $a_2$. Vậy nếu $x$ kề với nhiều hơn một đỉnh trong $b, a_1, a_2$ thì nó kề với $a_1$ và $a_2$ mà không kề với $b$. Đỉnh $a_1$ kề với $v_5$ và $v_2$, còn $a_2$ kề với $v_1$ và $v_3$. Trong trường hợp này, trên chu trình $x$ chỉ có thể kề với $v_4$. Vậy trong mỗi trường hợp $x$ kề với nhiều nhất 3 mục. Điều này vẫn đúng nếu một đỉnh xuất hiện hai lần trong danh sách. Do đó tổng các bậc của 8 mục không vượt quá $3n$. Nhưng tổng đó lớn hơn $8 \cdot \frac{3n}{8} = 3n$, mâu thuẫn. Điều tương tự đúng với $A_i$ và $A_{i+1}$ với mỗi $i$.
4. Cho $b \in B$. Nó có hơn $\frac{3n}{8} - \frac{n}{8} = \frac{n}{4}$ láng giềng nằm ngoài $B$, nên các láng giềng này không cùng nằm trong một tập $A_j$. Theo phần 3, trong các tập có láng giềng của $b$ không có hai tập nào liên tiếp. Trong ba chỉ số bất kỳ của năm chỉ số luôn có hai chỉ số liên tiếp, nên có đúng hai tập như vậy, là $A_{i-1}$ và $A_{i+1}$. Đặt $f(b) = i$, và đặt $f(a) = i$ với $a \in A_i$. Khi đó một cạnh giữa $b$ và một đỉnh nằm ngoài $B$ được đưa đến hai số liên tiếp, và theo phần 2 một cạnh nằm ngoài $B$ cũng vậy.

   Cho $bb'$ là một cạnh có cả hai đầu mút trong $B$, và giả sử $f(b)$ và $f(b')$ không liên tiếp. Khi đó chúng bằng nhau hoặc cách nhau 2, và trong cả hai trường hợp có một tập $A_j$ chứa cả láng giềng của $b$ và láng giềng của $b'$. Ta đánh số chu trình sao cho $f(b) = 1$ và $j = 2$. Vậy $b$ có các láng giềng $b_2 \in A_2$ và $b_5 \in A_5$, và $b'$ có một láng giềng $b'_2 \in A_2$. Xét danh sách $b, b', b'_2, v_1, b_5, b_2, v_3, v_4$. Năm mục đầu tạo thành một hành trình đóng $b\,b'\,b'_2\,v_1\,b_5\,b$, và $x$ kề với nhiều nhất hai mục trong số đó, vì không có hai mục liên tiếp nào cùng kề với $x$. Ba mục cuối tạo thành một đường đi $b_2\,v_3\,v_4$, nên $x$ kề với nhiều nhất hai mục trong số đó, và chỉ kề với hai mục khi chúng là $b_2$ và $v_4$. Trong trường hợp này $x$ không kề với $b$, $v_1$ và $b_5$, vì $b_2$ kề với $b$ và $v_1$, còn $v_4$ kề với $b_5$. Hai mục $b'$ và $b'_2$ kề nhau, nên $x$ kề với nhiều nhất một trong hai mục đó. Vậy trong mỗi trường hợp $x$ kề với nhiều nhất 3 mục. Ta gặp lại mâu thuẫn như trong phần 3.
5. Mọi bậc đều là $3 = \frac{3 \cdot 8}{8}$. Gọi $f$ là một đồng cấu đến chu trình 5 đỉnh. Các đỉnh $i, i + 1, \dots, i + 4$ tạo thành một chu trình 5 đỉnh. Ảnh của nó là một hành trình đóng gồm 5 bước, mỗi bước là $+1$ hoặc $-1$ theo modulo 5. Tổng các bước là số lẻ, nằm giữa $-5$ và $5$, và chia hết cho 5, nên mọi bước bằng nhau. Vậy $f(j + 1) - f(j)$ là như nhau với $j = i, \dots, i + 3$. Điều này đúng với mỗi $i$, nên đó là cùng một số $\pm 1$ với mọi $j$ theo modulo 8. Khi đó tổng của 8 bước quanh chu trình ngoài là $\pm 8$, không chia hết cho 5, mâu thuẫn.
:::

::: solution exr:tstb-book
1. Mỗi tam giác có 3 cạnh, nên nó được đếm 3 lần trong $\sum_e t_e$. Tổng $\sum_{e = uv} t_e(d(u) + d(v))$ chạy qua mọi cặp gồm một tam giác và một cạnh của nó. Trong một tam giác, mỗi đỉnh nằm trên hai cạnh, nên mỗi tam giác đóng góp $2(d(x) + d(y) + d(z))$. Tổng của $d(x) + d(y) + d(z)$ trên mọi tam giác là $\sum_v t(v) d(v) = S$.
2. Cho một đỉnh $w$ kề với $j$ trong ba đỉnh $x, y, z$. Nó đóng góp $j$ vào vế trái. Vào vế phải nó đóng góp $1 + \binom{j}{2}$, tức là $1, 1, 2, 4$ với $j = 0, 1, 2, 3$. Vậy vế phải không nhỏ hơn. Lấy tổng trên mọi tam giác, ta được $S \le nT + \sum_e t_e^2$, vì $t_e$ xuất hiện trong $t_e$ tam giác.
3. Nhân tử thứ nhất không âm theo cách chọn $b$. Với $e = uv$, có đúng $t_e$ đỉnh kề với cả hai đầu mút, nên có $d(u) + d(v) - t_e$ đỉnh kề với ít nhất một đầu mút. Con số này không vượt quá $n$, nên nhân tử thứ hai không âm.
4. Tổng $\sum_{e = uv} (d(u) + d(v))$ là $\sum_v d(v)^2$. Theo phần 1, tổng trong phần 3 là
$$ b \left( nm + 3T - \sum_v d(v)^2 \right) - 3nT - \sum_e t_e^2 + 2S . $$
Theo phần 2, tổng này không vượt quá $b \left( nm - \sum_v d(v)^2 \right) + 3bT - nT + \sum_e t_e^2$. Vì $t_e \le b$, ta có $\sum_e t_e^2 \le 3bT$. Kết quả là $b \left( nm - \sum_v d(v)^2 \right) + (6b - n) T$, và nó không nhỏ hơn tổng trong phần 3, tổng này lại không âm.
5. Theo bất đẳng thức Cauchy-Schwarz, $\sum_v d(v)^2 \ge \frac{4m^2}{n} > nm$, vì $4m > n^2$. Đồ thị có một tam giác, nên $b \ge 1$, và số hạng thứ nhất trong phần 4 là số âm. Vậy $(6b - n) T > 0$, và $b > \frac{n}{6}$.
:::
