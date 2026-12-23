---
title: "Trở lại với định lý Erdős-Stone"
source: content/D7-extremal-combinatorics/05-counting-removal/06-rmvl-erdos-stone.md
source_hash: "5dc11124"
translator: agent
reviewed_by: ""
---

Bổ đề chính quy biến một câu hỏi về các đồ thị thổi phồng thành một câu hỏi về các đồ thị nhỏ. Nếu các phần của một đồ thị đã được làm sạch chứa một clique thì đồ thị chứa một đồ thị thổi phồng lớn của clique này. Từ đó ta có một chứng minh khác cho định lý của Erdős và Stone (@thm:esst-erdos-stone). Ta nhắc lại định lý này: với $r \ge 1$, $t \ge 1$ và $\varepsilon > 0$, mọi đồ thị trên $n \ge n_0$ đỉnh có ít nhất $\left(1 - \frac{1}{r} + \varepsilon\right) \frac{n^2}{2}$ cạnh đều chứa $K_{r+1}(t)$. Chứng minh trong @sec:esst-blowup đã đếm nhiều clique. Ở đây chỉ cần một clique.

::: proof (Chứng minh thứ hai của @thm:esst-erdos-stone)
Ta có thể giả sử $\varepsilon \le 1$, vì không đồ thị nào có $\frac{n^2}{2}$ cạnh. Đồ thị $H = K_{r+1}(t)$ có $h = (r + 1)t$ đỉnh, và mỗi bậc là $\Delta = rt$. Đặt
$$ \rho = \frac{\varepsilon}{2} , \qquad \eta = \frac{1}{2 \Delta} \left( \frac{\varepsilon}{4} \right)^{\Delta} \le \frac{\varepsilon}{8} . $$
Khi đó $\rho - \eta \ge \frac{\varepsilon}{4}$, nên $(\rho - \eta)^{\Delta} \ge 2 \Delta \eta$. Đây là điều kiện @eq:rmvl-embedding-condition với $d = \rho$ và với $\eta$ thay cho $\varepsilon$.

Gọi $M$ là số mà @lem:rmvl-cleaning cho với $\eta$, và cho $n \ge n_0 = \lceil 2 M h / (\Delta \eta) \rceil$. Lấy phân hoạch và đồ thị $G'$ của bổ đề này với $\eta$ và $\rho$. Có không quá $\left( \eta + \frac{\rho}{2} \right) n^2 \le \frac{3 \varepsilon}{8} n^2$ cạnh bị xóa. Vậy $G'$ vẫn còn ít nhất $\left( 1 - \frac{1}{r} \right) \frac{n^2}{2} + \frac{\varepsilon}{8} n^2 > t_r(n)$ cạnh. Theo định lý Turán (@thm:tur-turan), $G'$ chứa một $K_{r+1}$. Các đỉnh của nó nằm trong $r + 1$ phần khác nhau $U_1, \dots, U_{r+1}$, và mọi cặp phần trong số đó đều $\eta$-chính quy trong $G$ với mật độ ít nhất $\rho$. Mỗi phần có ít nhất $\frac{n}{2M} \ge \frac{h}{\Delta \eta}$ đỉnh.

Bây giờ ta áp dụng @lem:rmvl-embedding. Cả $t$ đỉnh của lớp thứ $i$ của $K_{r+1}(t)$ đều được gán tập $U_i$. Bổ đề cho các đỉnh khác nhau tạo thành $K_{r+1}(t)$ trong $G$.
:::

Hai chứng minh dùng mật độ theo hai cách khác nhau. Chứng minh thứ nhất tìm ra một tỉ lệ dương trong tất cả các clique có thể có, rồi tìm một cấu trúc trong số đó. Chứng minh thứ hai tìm ra những chỗ mà ở đó các clique phải xuất hiện nhiều. Chứng minh thứ nhất cho các số $n_0$ tốt hơn rất nhiều.

## Tính ổn định cho mỗi đồ thị

Theo @thm:tstb-stability, ta biết rằng một đồ thị không chứa $K_{r+1}$ và có gần $t_r(n)$ cạnh thì gần đồ thị Turán. Điều này cũng đúng với mọi đồ thị bị cấm có sắc số $r + 1$. Bổ đề xóa bỏ đưa ta từ các clique đến các đồ thị tổng quát.

::: theorem thm:rmvl-stability (Tính ổn định cho một đồ thị bị cấm, Erdős và Simonovits)
Cho $H$ là một đồ thị có $\chi(H) = r + 1 \ge 2$. Với mỗi $\varepsilon > 0$ có $\delta > 0$ và $n_0$, phụ thuộc vào $H$ và $\varepsilon$, với tính chất sau. Mọi đồ thị không chứa $H$ trên $n \ge n_0$ đỉnh có ít nhất $t_r(n) - \delta n^2$ cạnh đều có khoảng cách không quá $\varepsilon n^2$ đến $T_r(n)$.
:::

@fig:rmvl-stability cho thấy kế hoạch trên một đồ thị nhỏ. Một đồ thị không chứa $H$ có ít bản sao của $K_{r+1}$. Vì vậy ta có thể phá hủy tất cả các bản sao đó bằng cách xóa ít cạnh, rồi áp dụng định lý đã biết.

::: figure fig:rmvl-stability {fig=d7-rmvl-stability width=1}
Ba bước với $H = C_5$ và $r = 2$, trên một đồ thị có 10 đỉnh. (a) Một đồ thị không chứa $C_5$, có 19 cạnh và một tam giác, vẽ đậm. (b) Việc xóa một cạnh phá hủy tam giác. Đồ thị mới là đồ thị hai phía có 18 cạnh. (c) Khi thêm 7 cạnh nét đứt, ta được $T_2(10) = K_{5,5}$. Vậy đồ thị đầu tiên có khoảng cách không quá 8 đến $T_2(10)$.
:::

::: proof
Đặt $h = v(H)$, và gọi $\delta_1$ là số mà @thm:tstb-stability cho với $r$ và $\frac{\varepsilon}{2}$. Ta đặt $\delta = \frac{\delta_1}{2}$ và $\varepsilon_1 = \min\left( \frac{\varepsilon}{2}, \frac{\delta_1}{2} \right)$. Gọi $\gamma$ là số mà bổ đề xóa bỏ đồ thị (@thm:rmvl-graph-removal) cho với $K_{r+1}$ và $\varepsilon_1$. Cho $G$ là một đồ thị không chứa $H$ trên $n$ đỉnh có ít nhất $t_r(n) - \delta n^2$ cạnh.

*Có ít clique.* Xét siêu đồ thị $(r+1)$-đều trên các đỉnh của $G$ có các cạnh là các tập đỉnh của những bản sao của $K_{r+1}$ trong $G$. Giả sử nó có ít nhất $\gamma n^{r+1}$ cạnh. Khi đó với $n$ lớn, theo @cor:esst-partite-zero, nó chứa siêu đồ thị $(r+1)$-phần đầy đủ có $h$ đỉnh trong mỗi lớp. Hai đỉnh thuộc hai lớp khác nhau nằm trong một cạnh chung, nên chúng kề nhau trong $G$. Vậy $G$ chứa $K_{r+1}(h)$. Một cách tô màu $H$ bằng $r + 1$ màu đặt $H$ vào trong $K_{r+1}(h)$, mâu thuẫn. Vậy $G$ có ít hơn $\gamma n^{r+1}$ bản sao của $K_{r+1}$.

*Xóa bỏ.* Theo @thm:rmvl-graph-removal, việc xóa không quá $\varepsilon_1 n^2$ cạnh biến $G$ thành một đồ thị $G_1$ không chứa $K_{r+1}$. Đồ thị này có ít nhất $t_r(n) - (\delta + \varepsilon_1) n^2 \ge t_r(n) - \delta_1 n^2$ cạnh.

*Tính ổn định cho clique.* Theo @thm:tstb-stability, đồ thị $G_1$ có khoảng cách không quá $\frac{\varepsilon}{2} n^2$ đến $T_r(n)$. Vậy $G$ có khoảng cách không quá $\left( \varepsilon_1 + \frac{\varepsilon}{2} \right) n^2 \le \varepsilon n^2$ đến $T_r(n)$.
:::

::: example ex:rmvl-octahedron (Gần đồ thị Turán mà vẫn có nhiều cạnh hơn)
Cho $H$ là khối bát diện $K_{2,2,2}$, với $\chi(H) = 3$ và $r = 2$. Theo @thm:esst-octahedron, có những đồ thị không chứa $H$ có $\frac{n^2}{4} + c n^{3/2}$ cạnh, với một hằng số $c > 0$. Theo @thm:rmvl-stability, mỗi đồ thị đó có khoảng cách $o(n^2)$ đến $T_2(n)$. Vậy một đồ thị cực trị cho khối bát diện gồm hai phần gần bằng nhau, cùng với gần như mọi cạnh giữa hai phần. Số cạnh thêm ở bên trong các phần là $o(n^2)$. Định lý tìm ra dạng thô của đồ thị, nhưng nó không nhìn thấy số hạng $n^{3/2}$.
:::

::: pitfall pit:rmvl-nearly (Gần cực trị không phải là cực trị)
Định lý nói rằng các đồ thị cực trị cho $H$ gần $T_r(n)$. Nó không nói rằng $T_r(n)$ là đồ thị cực trị. Với khối bát diện thì $T_r(n)$ không phải là đồ thị cực trị. Mục tiếp theo chỉ ra những đồ thị $H$ mà $T_r(n)$ là đồ thị cực trị.
:::

::: check chk:rmvl-erdos-stone
1. Chứng minh thứ hai của định lý Erdős và Stone dùng ở đâu việc $G'$ có nhiều hơn $t_r(n)$ cạnh, chứ không chỉ nhiều hơn $\frac{n^2}{4}$ cạnh?
2. @thm:rmvl-stability nói gì với một đồ thị hai phía $H$?
3. Vì sao đồ thị (a) của @fig:rmvl-stability không chứa $C_5$?
:::
