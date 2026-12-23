---
title: "Tính ổn định"
source: content/D7-extremal-combinatorics/01-turan-stability/05-tstb-stability.md
source_hash: "60e1335b"
translator: agent
reviewed_by: ""
---

Sau khi xóa các cạnh như trong @sec:tstb-furedi, đồ thị là đồ thị $r$-phần, và nó vẫn có gần $t_r(n)$ cạnh. Vậy các phần phải có kích thước gần bằng nhau, và gần như mọi cạnh giữa các phần phải có mặt. Trong mục này, ta biến điều đó thành một phát biểu về khoảng cách đến $T_r(n)$.

## Khoảng cách giữa hai đồ thị

::: definition def:tstb-edit-distance (Khoảng cách chỉnh sửa)
Cho $G$ và $H$ là các đồ thị trên cùng tập đỉnh $V$. **Khoảng cách chỉnh sửa của đồ thị** $G$ và $H$ là
$$ \lvert E(G) \mathbin{\triangle} E(H) \rvert , $$
tức là số cặp đỉnh là cạnh trong đúng một trong hai đồ thị. Với một đồ thị $G$ trên $n$ đỉnh, khoảng cách từ $G$ đến $T_r(n)$ là khoảng cách chỉnh sửa nhỏ nhất giữa $G$ và một đồ thị trên $V$ đẳng cấu với $T_r(n)$.
:::

Vậy khoảng cách chỉnh sửa đếm số cạnh mà ta phải thêm hoặc xóa để đi từ đồ thị này đến đồ thị kia. Nó thỏa mãn bất đẳng thức tam giác, vì một cặp khác nhau giữa $G$ và $H$ thì khác nhau giữa $G$ và $F$ hoặc giữa $F$ và $H$. Nó không quá $\binom{n}{2}$, và ta so sánh nó với $n^2$.

::: example ex:tstb-edit ($K_{4,6}$ và $K_{5,5}$)
Cả hai đồ thị có 10 đỉnh. Cho $K_{4,6}$ có các phía $A$ với 4 đỉnh và $B$ với 6 đỉnh. Nếu chuyển một đỉnh $b$ từ $B$ sang $A$, ta được một bản sao của $K_{5,5}$. Để làm điều này, ta xóa 4 cạnh tại $b$ và thêm 5 cạnh từ $b$ đến phần còn lại của $B$. Khoảng cách chỉnh sửa của hai đồ thị này là 9. Không có bản sao nào của $K_{5,5}$ gần hơn. Cho một bản sao có ở một phía $a$ đỉnh của $A$ và $5 - a$ đỉnh của $B$. Số cạnh chung của nó với $K_{4,6}$ là $a(a + 1) + (4 - a)(5 - a) = 2a^2 - 8a + 20 \le 20$ với $0 \le a \le 4$. Vậy khoảng cách ít nhất là $24 + 25 - 2 \cdot 20 = 9$.
:::

Vậy một đồ thị chỉ kém $T_2(n)$ một cạnh vẫn có thể có khoảng cách vào khoảng $n$. Số cạnh chỉ là một thước đo thô của khoảng cách, và định lý sau cho biết nó thô đến mức nào.

## Định lý ổn định

::: theorem thm:tstb-stability (Tính ổn định, Erdős và Simonovits)
Cho $r \ge 1$. Với mỗi $\varepsilon > 0$ có một $\delta > 0$ chỉ phụ thuộc vào $r$ và $\varepsilon$ với tính chất sau. Với mọi $n \ge 1$, mỗi đồ thị trên $n$ đỉnh không chứa $K_{r+1}$ và có ít nhất $t_r(n) - \delta n^2$ cạnh đều có khoảng cách không quá $\varepsilon n^2$ đến $T_r(n)$. Có thể lấy $\delta = \min\left( \frac{\varepsilon}{6}, \frac{\varepsilon^2}{2r} \right)$.
:::

Đây là **định lý ổn định** cho các đồ thị đầy đủ. @fig:tstb-stability cho thấy định lý nói gì với $r = 3$.

::: figure fig:tstb-stability {fig=d7-tstb-stability width=0.6}
Một đồ thị gần $T_3(12)$, có 12 đỉnh, 42 cạnh và không chứa $K_4$; đồ thị Turán có 48 cạnh. Ba phần được tô nền và có 5, 4 và 3 đỉnh. Mỗi cạnh trong hai cạnh vẽ đậm nằm bên trong một phần, và bảy đường nét đứt là các cặp đỉnh thuộc hai phần khác nhau mà không phải là cạnh. Các cạnh khác được vẽ mảnh.
:::

::: proof
Kế hoạch: định lý Füredi cho một đồ thị $r$-phần gần $G$. Ta đếm số ít cặp đỉnh mà tại đó $G$ khác đồ thị $r$-phần đầy đủ $H$ trên cùng các phần đó. Sau đó ta chứng minh rằng kích thước của các phần gần bằng nhau, nên ta được một bản sao của $T_r(n)$ từ $H$ khi chuyển vài đỉnh sang các phần khác.

Cho $G$ có $n$ đỉnh, không chứa $K_{r+1}$ và có $t_r(n) - t$ cạnh với $0 \le t \le \delta n^2$. Lấy các phần của @eq:tstb-parts, thêm các phần rỗng cho đến khi có $r$ phần, và cho $H$ là đồ thị $r$-phần đầy đủ với các phần này. Cho $e(H) = t_r(n) - s$, và gọi $i$ là số cạnh của $G$ nằm bên trong các phần. Theo @prop:tur-edge-count, $s \ge 0$, và @eq:tstb-inner nói rằng $e(G) + i \le e(H)$. Đây là
$$ i + s \le t . $$ {#eq:tstb-i-plus-s}

*Bước 1: từ $G$ đến $H$.* Ta xóa $i$ cạnh nằm bên trong các phần. Đồ thị còn lại là một đồ thị con của $H$ với $e(G) - i$ cạnh, nên còn thiếu $e(H) - e(G) + i = t - s + i$ cạnh. Vậy khoảng cách chỉnh sửa của $G$ và $H$ là $i + (t - s + i) \le t + 2i \le 3t$.

*Bước 2: kích thước của các phần.* Cho $a_1 \ge a_2 \ge \dots \ge a_r$ là kích thước các phần của $H$, và cho $b_1 \ge \dots \ge b_r$ là các kích thước đối với $T_r(n)$. Với $n = qr + p$ và $0 \le p < r$, ta có $b_j = q + 1$ khi $j \le p$ và $b_j = q$ khi $j > p$. Cho $d_j = a_j - b_j$, vậy $\sum_j d_j = 0$. Một đồ thị $r$-phần đầy đủ với kích thước các phần $a_j$ có $\frac{1}{2}(n^2 - \sum_j a_j^2)$ cạnh. Do đó
$$ 2s = \sum_j a_j^2 - \sum_j b_j^2 = \sum_j d_j^2 + 2 \sum_j b_j d_j = \sum_j d_j^2 + 2 \sum_{j \le p} d_j , $$
trong đó bước cuối dùng $\sum_j q\, d_j = 0$. Tổng cuối cùng không âm. Thật vậy, giả sử $a_1 + \dots + a_p < p(q + 1)$. Khi đó $a_p \le q$, nên mọi kích thước đứng sau đều không quá $q$. Vậy tổng mọi kích thước nhỏ hơn $p(q + 1) + (r - p) q = n$, mâu thuẫn. Vậy $\sum_j d_j^2 \le 2s$.

*Bước 3: từ $H$ đến $T_r(n)$.* Ta chuyển các đỉnh từ các phần có $d_j > 0$ sang các phần có $d_j < 0$ cho đến khi mọi kích thước đều đúng. Số đỉnh được chuyển là
$$ M = \frac{1}{2} \sum_j \lvert d_j \rvert \le \frac{1}{2} \sqrt{r \sum_j d_j^2} \le \sqrt{\frac{rs}{2}} , $$
theo bất đẳng thức Cauchy-Schwarz. Một cặp đỉnh chỉ có thể thay đổi trạng thái nếu một trong hai đỉnh được chuyển. Vậy có nhiều nhất $M(n - 1)$ cặp thay đổi, và khoảng cách chỉnh sửa của $H$ và bản sao mới của $T_r(n)$ nhỏ hơn $Mn$, hoặc bằng 0.

*Kết thúc.* Vì $s \le t \le \delta n^2$, khoảng cách từ $G$ đến $T_r(n)$ không quá
$$ 3t + n \sqrt{\frac{rs}{2}} \le \left( 3 \delta + \sqrt{\frac{r \delta}{2}} \right) n^2 . $$ {#eq:tstb-explicit}
Với $\delta \le \frac{\varepsilon}{6}$, số hạng thứ nhất không quá $\frac{\varepsilon}{2}$, và với $\delta \le \frac{\varepsilon^2}{2r}$, số hạng thứ hai không quá $\frac{\varepsilon}{2}$.
:::

Bình phương của $\varepsilon$ trong $\delta$ là cần thiết với $r \geq 2$: trong $K_{k + c,\, k - c}$ với $n = 2k$ chỉ thiếu $c^2$ cạnh, nhưng khoảng cách đến $K_{k,k}$ vào khoảng $cn$. @exr:tstb-stability-k4 xét điều này cho ba phần.

Erdős và Simonovits chứng minh định lý cho mỗi đồ thị bị cấm $F$, với $r + 1$ là sắc số của nó, và với $o(n^2)$ thay cho $\varepsilon n^2$ [@simonovits1968]. Chương 5 suy ra trường hợp tổng quát từ @thm:tstb-stability.

## Các đồ thị không có tam giác và không phải là đồ thị hai phía

Với tam giác, ta có thể nói chính xác. Cận sau đây cho biết khi nào một đồ thị không có tam giác phải là đồ thị hai phía.

::: proposition prop:tstb-nonbipartite (Đồ thị tốt nhất không phải là đồ thị hai phía)
Cho $G$ là một đồ thị có $n$ đỉnh, không có tam giác và không phải là đồ thị hai phía. Khi đó $n \ge 5$, và $G$ có nhiều nhất $\left\lfloor \frac{(n-1)^2}{4} \right\rfloor + 1$ cạnh.
:::

::: proof
Kế hoạch: từ mỗi đỉnh nằm ngoài một chu trình lẻ ngắn nhất $C$ có nhiều nhất hai cạnh đến $C$, và phần còn lại của đồ thị thỏa mãn cận Mantel.

Theo @thm:bipartite-odd-cycle, có một chu trình lẻ. Cho $C$ là một chu trình lẻ ngắn nhất, có độ dài $\ell$. Vì $G$ không có tam giác, $n \ge \ell \ge 5$. Chu trình $C$ không có dây cung, và mỗi đỉnh nằm ngoài $C$ có nhiều nhất hai láng giềng trên $C$; cả hai điều này được chỉ ra trong chứng minh của @thm:tur-andrasfai. Cho $p = n - \ell$. Theo @thm:tur-mantel, có nhiều nhất $p^2/4$ cạnh giữa $p$ đỉnh nằm ngoài $C$. Vậy
$$ e(G) \le \ell + 2p + \frac{p^2}{4} = \frac{(p + 4)^2}{4} + \ell - 4 = \frac{(n - \ell + 4)^2}{4} + \ell - 4 . $$
Gọi $f(\ell)$ là vế phải. Với $5 \le \ell \le n - 1$
$$ f(\ell) - f(\ell + 1) = \frac{2(n - \ell + 4) - 1}{4} - 1 \ge \frac{9}{4} - 1 > 0 , $$
nên $f(\ell) \le f(5) = \frac{(n-1)^2}{4} + 1$. Số cạnh là một số nguyên, và điều này cho phép làm tròn xuống.
:::

Đồ thị có 21 cạnh trong @sec:tstb-opening cho thấy cận này đạt được với $n = 10$. @exr:tstb-best-nonbipartite làm điều này với mỗi $n \ge 5$. Ta có $\lfloor \frac{n^2}{4} \rfloor - \lfloor \frac{(n-1)^2}{4} \rfloor = \lfloor \frac{n}{2} \rfloor$. Vì vậy một đồ thị không có tam giác là đồ thị hai phía nếu nó thiếu không quá $\lfloor \frac{n}{2} \rfloor - 2$ cạnh so với giá trị lớn nhất.

Brouwer tìm ra số tương tự cho mọi $r$. Ta phát biểu định lý của ông mà không chứng minh [@brouwer1981; @kangpikhurko2005]. Cho $r \ge 2$ và $n \ge 2r + 1$. Một đồ thị trên $n$ đỉnh không chứa $K_{r+1}$ và không phải là đồ thị $r$-phần có nhiều nhất $t_r(n) - \lfloor \frac{n}{r} \rfloor + 1$ cạnh, và cận này đạt được. Với $r = 2$, đây là @prop:tstb-nonbipartite.

## Tam giác trong một đồ thị ở xa đồ thị hai phía

Bổ đề tiếp theo đi theo chiều ngược lại. Nếu phải xóa nhiều cạnh của một đồ thị thì đồ thị đó có nhiều tam giác, ngay cả khi số cạnh của nó ở dưới $n^2/4$ một chút. Chứng minh xóa các cạnh tại mỗi đỉnh theo cùng cách như cách dựng của @sec:tstb-majorization. Chương 12 dùng bổ đề này để chứng minh rằng hầu hết các đồ thị không có tam giác đều gần với đồ thị hai phía.

::: lemma lem:tstb-far (Ở xa đồ thị hai phía thì có tam giác)
Cho $G$ là một đồ thị có $n \ge 1$ đỉnh và $m$ cạnh, và cho $D \ge 0$ là một số sao cho phải xóa ít nhất $D$ cạnh để $G$ trở thành đồ thị hai phía. Gọi $t(v)$ là số tam giác chứa đỉnh $v$. Khi đó với mỗi đỉnh $v$
$$ 2 t(v) \ge D - m + \sum_{u \in N(v)} d(u) , $$ {#eq:tstb-far-vertex}
và $G$ có ít nhất $\dfrac{n}{6} \left( m + D - \dfrac{n^2}{4} \right)$ tam giác.
:::

::: proof
Kế hoạch: với mỗi đỉnh $v$, ta chia tập đỉnh thành $N(v)$ và phần còn lại. Có ít nhất $D$ cạnh nằm bên trong hai phía, và đa số chúng nằm trong phần còn lại, trừ khi $v$ thuộc nhiều tam giác. Sau đó ta lấy tổng theo mọi $v$.

Cố định $v$ và cho $R = V \setminus N(v)$. Nếu xóa mọi cạnh bên trong $N(v)$ và mọi cạnh bên trong $R$ thì còn lại một đồ thị hai phía. Vậy $D \le e(N(v)) + e(R)$. Một cạnh bên trong $N(v)$ tạo thành một tam giác với $v$, nên $e(N(v)) = t(v)$. Trong tổng $\sum_{u \in N(v)} d(u)$, mỗi cạnh giữa $N(v)$ và $R$ được đếm một lần, và mỗi cạnh bên trong $N(v)$ được đếm hai lần. Vậy số cạnh có một đầu mút trong $N(v)$ là $\sum_{u \in N(v)} d(u) - t(v)$, và
$$ e(R) = m - \sum_{u \in N(v)} d(u) + t(v) . $$ {#eq:tstb-rest}
Hai giá trị này cho $D \le 2t(v) + m - \sum_{u \in N(v)} d(u)$, tức là @eq:tstb-far-vertex.

Bây giờ gọi $T$ là số tam giác, vậy $\sum_v t(v) = 3T$. Trong tổng kép $\sum_v \sum_{u \in N(v)} d(u)$, số hạng $d(u)$ xuất hiện một lần cho mỗi láng giềng $v$ của $u$, nên tổng này là $\sum_u d(u)^2$. Theo bất đẳng thức Cauchy-Schwarz và @thm:handshake, nó ít nhất là $(2m)^2/n$. Ta cộng @eq:tstb-far-vertex theo mọi $v$:
$$ 6T \ge n(D - m) + \frac{4m^2}{n} . $$
Từ $\left( \frac{2m}{n} - \frac{n}{2} \right)^2 \ge 0$, ta được $\frac{4m^2}{n^2} \ge 2m - \frac{n^2}{4}$. Vậy $6T \ge n \left( D - m + 2m - \frac{n^2}{4} \right) = n \left( m + D - \frac{n^2}{4} \right)$.
:::

::: example ex:tstb-far (Hai đồ thị có 10 đỉnh)
Với $K_{5,5}$ thêm một cạnh, $m = 26$ và $D = 1$. Bổ đề cho ít nhất $\frac{10}{6}(26 + 1 - 25) = 3.33\ldots$ tam giác, nên có ít nhất 4 tam giác, và giá trị đúng là 5. Với đồ thị thổi phồng của chu trình 5 đỉnh, $m = 20$ và $D = 4$. Cận là $\frac{10}{6}(24 - 25) < 0$, đúng như phải xảy ra với một đồ thị không có tam giác.
:::

Với một đồ thị không có tam giác, bổ đề nói rằng $D \le \frac{n^2}{4} - m$. Vì $D$ và $m$ là các số nguyên, $D \le \lfloor \frac{n^2}{4} \rfloor - m$. Đây là định lý Füredi với $r = 2$.

::: check chk:tstb-stability
1. Tìm khoảng cách từ $K_{1,3}$ đến $T_2(4)$.
2. Cho $r = 2$ và $\varepsilon = 0.02$. Với các số này, @thm:tstb-stability cho $\delta$ nào? Với $n = 1000$, có thể thiếu bao nhiêu cạnh?
3. Một đồ thị có 100 đỉnh và 2450 cạnh, và không thể xóa 100 cạnh để nó trở thành đồ thị hai phía. Chứng minh rằng nó có ít nhất 850 tam giác.
:::
