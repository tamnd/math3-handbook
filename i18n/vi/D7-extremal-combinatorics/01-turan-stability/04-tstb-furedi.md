---
title: "Chỉ xóa ít cạnh"
source: content/D7-extremal-combinatorics/01-turan-stability/04-tstb-furedi.md
source_hash: "8f5a9a33"
translator: agent
reviewed_by: ""
---

Cho $G$ là một đồ thị không chứa $K_{r+1}$ và có $t_r(n) - t$ cạnh. Ta thực hiện cách dựng của @sec:tstb-majorization. Nếu ta xóa các cạnh của $G$ nằm bên trong các phần $V_i$ thì đồ thị còn lại là đồ thị $r$-phần. Có bao nhiêu cạnh như vậy? @fig:tstb-furedi cho thấy các cạnh này ở một đồ thị trên 10 đỉnh với hai phần. Năm 2015, Füredi nhận ra rằng chỉ cần xem lại bất đẳng thức @eq:tstb-greedy là trả lời được câu hỏi [@furedi2015].

::: figure fig:tstb-furedi {fig=d7-tstb-furedi width=0.8}
Đồ thị thổi phồng của chu trình 5 đỉnh với các phần kích thước 2, và hai phần mà cách dựng tìm được. Ở đây $x_1$ có bậc 4, nên $\lvert V_1 \rvert = 6$ và $\lvert V_2 \rvert = 4$. Bốn cạnh vẽ đậm nằm bên trong $V_1$, và không có cạnh nào nằm bên trong $V_2$. Tất cả 16 cạnh vẽ mảnh giữa hai phần tạo thành một đồ thị hai phía.
:::

::: theorem thm:tstb-furedi (Định lý Füredi về việc xóa cạnh)
Cho $r \ge 1$ và $t \ge 0$ là các số nguyên, và cho $G$ là một đồ thị có $n$ đỉnh, không chứa $K_{r+1}$ và có $t_r(n) - t$ cạnh. Khi đó $G$ trở thành đồ thị $r$-phần sau khi xóa không quá $t$ cạnh.
:::

::: proof
Kế hoạch: ta cộng bất đẳng thức @eq:tstb-greedy theo mọi đỉnh của một phần, rồi theo mọi phần. Ở vế trái, các cạnh nằm bên trong các phần được đếm hai lần và mọi cạnh khác được đếm một lần.

Lấy các phần $V_1, \dots, V_k$ và các tập $U_0 \supseteq U_1 \supseteq \dots \supseteq U_k = \emptyset$ của @eq:tstb-parts, trong đó $k \le r$. Gọi $e(V_i)$ là số cạnh của $G$ nằm bên trong $V_i$, và gọi $e(V_i, U_i)$ là số cạnh giữa $V_i$ và $U_i$. Vì $U_{i-1} = V_i \cup U_i$, tổng của $\lvert N(v) \cap U_{i-1} \rvert$ theo $v \in V_i$ là $2 e(V_i) + e(V_i, U_i)$. Vậy @eq:tstb-greedy cho
$$ 2 e(V_i) + e(V_i, U_i) \le \lvert V_i \rvert \, \lvert U_i \rvert . $$ {#eq:tstb-part-sum}
Bây giờ cộng bất đẳng thức này với $i = 1, \dots, k$. Một cạnh của $G$ nằm bên trong một phần $V_i$, hoặc nó nối $V_i$ với một phần đứng sau, là một tập con của $U_i$. Vậy $\sum_i (e(V_i) + e(V_i, U_i)) = e(G)$. Ở vế phải, $\sum_i \lvert V_i \rvert \, \lvert U_i \rvert = e(H)$, là số cạnh của đồ thị đa phần đầy đủ $H$ với các phần $V_i$. Ta được
$$ e(G) + \sum_i e(V_i) \le e(H) \le t_r(n) , $$ {#eq:tstb-inner}
trong đó bước cuối là @prop:tur-edge-count. Vậy có nhiều nhất $t_r(n) - e(G) = t$ cạnh nằm bên trong các phần. Ta xóa chúng.
:::

Với $t = 0$, định lý nói rằng $G$ là đồ thị $r$-phần có $t_r(n)$ cạnh, nên $G = T_r(n)$. Với $t < 0$ không có đồ thị nào như vậy, theo định lý Turán.

::: example ex:tstb-furedi-pentagon (Đồ thị thổi phồng của chu trình 5 đỉnh)
Cho $G$ là đồ thị thổi phồng của chu trình 5 đỉnh với các phần kích thước 2, vậy $n = 10$, $r = 2$ và $e(G) = 20 = t_2(10) - 5$. Định lý nói rằng xóa 5 cạnh là đủ. Cách dựng cho $\lvert V_1 \rvert = 6$ và $\lvert V_2 \rvert = 4$, và @eq:tstb-inner là $20 + 4 \le 24 \le 25$. Nó tìm được 4 cạnh nằm bên trong các phần. Đây là số chính xác các cạnh phải xóa, theo @ex:tstb-pentagon.
:::

Định lý đúng với mọi $n$, và trong đó không có hằng số nào chưa biết. Nhưng cận $t$ có đúng độ lớn không? Ta hãy so sánh với các ví dụ của @sec:tstb-opening. Với $n$ chẵn và $5 \mid n$, một đồ thị không có tam giác và có $\frac{n^2}{5}$ cạnh cho cận $t = \frac{n^2}{4} - \frac{n^2}{5} = \frac{n^2}{20}$. Với đồ thị thổi phồng của chu trình 5 đỉnh, phải xóa $\frac{n^2}{25}$ cạnh. Vậy với số cạnh này, cận không quá $\frac{5}{4}$ lần giá trị đúng. Gần giá trị lớn nhất, cận này yếu hơn: với $t$ nhỏ, xóa ít hơn nhiều so với $t$ cạnh là đủ. Trong khoảng $0 \le t \le \lfloor n/2 \rfloor - 2$ và với $r = 2$, không phải xóa cạnh nào, như mục tiếp theo sẽ chứng minh.

::: check chk:tstb-furedi
1. Một đồ thị có 12 đỉnh, không chứa $K_4$ và có 45 cạnh. Xóa bao nhiêu cạnh thì chắc chắn nó trở thành đồ thị 3-phần?
2. Chứng minh dùng giả thiết $G$ không chứa $K_{r+1}$ ở đâu?
3. Cho $G$ là một đồ thị có $n$ đỉnh, không có tam giác và có bậc lớn nhất $\Delta$. Chứng minh rằng xóa $\Delta(n - \Delta) - e(G)$ cạnh là đủ để nó trở thành đồ thị hai phía.
:::
