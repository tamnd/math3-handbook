---
title: "Đồ thị chim cu"
source: content/D15-randomized-algorithms/03-randomized-hashing/04-hash-cuckoo-graph.md
source_hash: "16c6a8ef"
translator: agent
reviewed_by: ""
---

Pagh và Rodler tìm ra một bảng động có thời gian tra cứu $O(1)$ trong trường hợp xấu nhất và phép chèn đơn giản [@paghrodler2004]. Nó dùng hai bảng $T_1$ và $T_2$, mỗi bảng gồm $r$ ô, và hai hàm băm $h_1, h_2 \colon U \to \{0, \dots, r - 1\}$. Mỗi khóa $x$ ở trong ô $h_1(x)$ của $T_1$ hoặc trong ô $h_2(x)$ của $T_2$, và mỗi ô chứa nhiều nhất một khóa. Một phép tra cứu $x$ chỉ đọc hai ô này. Mục này hỏi khi nào có thể đặt một tập khóa theo cách đó.

::: definition def:hash-cuckoo-graph (Đồ thị chim cu) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Cho $S$ là một tập khóa hữu hạn, và cho $h_1, h_2 \colon S \to \{0, \dots, r - 1\}$. **Đồ thị chim cu** của $S$ là [[multigraph|đa đồ thị]] [[bipartite-graph|hai phía]] với $2r$ đỉnh $(1, i)$ và $(2, i)$ với $0 \le i \le r - 1$, và với một cạnh cho mỗi khóa $x \in S$. Cạnh của $x$ nối $(1, h_1(x))$ và $(2, h_2(x))$. Đỉnh $(j, i)$ ứng với ô $i$ của $T_j$.
:::

Hai khóa có $h_1(x) = h_1(y)$ và $h_2(x) = h_2(y)$ cho hai cạnh song song. Một cách đặt chọn một đầu của mỗi cạnh, tức là ô của khóa, và nó hợp lệ nếu không đỉnh nào được chọn hai lần. Vậy nó là một định hướng của các cạnh trong đó mỗi đỉnh có nhiều nhất một cạnh đi vào.

@fig:hash-cuckoo-graph cho thấy một đồ thị chim cu với $r = 5$ và các khóa $A, \dots, F$. Ở đây
$$ (h_1, h_2)(A, B, C, D, E, F) = \bigl((0,1), (0,2), (1,1), (1,3), (0,1), (1,2)\bigr) . $$
Các khóa $A, \dots, E$ tạo thành một [[connected-component|thành phần]] với $5$ đỉnh và $5$ cạnh, và khóa $F$ vẽ nét đứt thêm cạnh thứ sáu.

::: figure fig:hash-cuckoo-graph {fig=d15-hash-cuckoo-graph width=0.5}
Đồ thị chim cu của sáu khóa với $r = 5$. Cột bên trái là $T_1$ và cột bên phải là $T_2$, ô $0$ ở trên cùng. Các khóa từ $A$ đến $E$ tạo thành một thành phần với $5$ đỉnh và $5$ cạnh, và chu trình duy nhất của nó do hai cạnh song song $A$ và $E$ tạo ra. Khóa $F$ vẽ nét đứt sẽ cho $6$ cạnh trên cùng $5$ đỉnh đó. Các ô vẽ bằng vòng tròn rỗng không có cạnh nào.
:::

::: proposition prop:hash-cuckoo-placeable (Khi nào đặt được các khóa) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Các khóa của $S$ có một cách đặt hợp lệ đúng khi mỗi thành phần liên thông của đồ thị chim cu có số cạnh nhiều nhất bằng số đỉnh.
:::

::: proof
Giả sử có một cách đặt hợp lệ, và cho $K$ là một thành phần với $e$ cạnh và $v$ đỉnh. Mỗi cạnh của $K$ trỏ tới một đỉnh của $K$, và không đỉnh nào nhận hai cạnh. Vậy $e \le v$.

Ngược lại, giả sử mỗi thành phần $K$ có $e \le v$. Một đồ thị liên thông với $v$ đỉnh có ít nhất $v - 1$ cạnh, nên $e = v - 1$ hoặc $e = v$. Nếu $e = v - 1$ thì $K$ là một cây. Chọn một gốc, và định hướng mỗi cạnh ra xa gốc. Khi đó mỗi đỉnh khác gốc nhận đúng cạnh đi từ cha của nó, và gốc không nhận cạnh nào. Nếu $e = v$ thì $K$ có đúng một chu trình $Z$, vì một cây khung của $K$ bỏ lại đúng một cạnh. Bỏ các cạnh của $Z$ thì còn lại các cây, mỗi cây gắn với $Z$ tại một đỉnh. Định hướng các cạnh của $Z$ quanh chu trình theo một chiều, và định hướng các cạnh của mỗi cây ra xa đỉnh của nó trên $Z$. Khi đó mỗi đỉnh của $Z$ nhận một cạnh của $Z$, và mỗi đỉnh khác nhận cạnh đi từ cha của nó. Trong cả hai trường hợp, không đỉnh nào nhận hai cạnh.
:::

Trong @fig:hash-cuckoo-graph, ta đặt được các khóa $A, \dots, E$, và khi có thêm $F$ thì không. Một thành phần có nhiều cạnh hơn đỉnh chứa một đồ thị chứng kiến nhỏ. Một đồ thị theta gồm hai đỉnh được nối bởi ba đường đi không có đỉnh trong chung. Một đồ thị quả tạ gồm hai chu trình không có đỉnh chung, được nối bởi một đường đi, hoặc hai chu trình có đúng một đỉnh chung. Cả hai loại đều có số cạnh nhiều hơn số đỉnh đúng một. Với $F$, đồ thị chứng kiến là một đồ thị theta: các đỉnh $(1, 0)$ và $(2, 1)$ được nối bởi các đường đi $A$, $E$ và $B, F, C$.

::: lemma lem:hash-cuckoo-witness (Các đồ thị chứng kiến của sự thất bại) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Cho $K$ là một đa đồ thị liên thông không có khuyên, cho $T$ là một cây khung của $K$, và cho $e_1 \ne e_2$ là các cạnh của $K$ không nằm trong $T$. Khi đó $T \cup \{e_1, e_2\}$ chứa một đồ thị theta hoặc một đồ thị quả tạ có chứa $e_1$.
:::

::: proof
Với $j = 1, 2$, gọi $C_j$ là chu trình tạo bởi $e_j$ và đường đi của $T$ giữa hai đầu của $e_j$. Nếu $C_1$ và $C_2$ không có đỉnh chung, gọi $P$ là một đường đi ngắn nhất trong $T$ từ một đỉnh của $C_1$ tới một đỉnh của $C_2$. Không đỉnh trong nào của $P$ nằm trên $C_1$ hay $C_2$, nên $C_1 \cup P \cup C_2$ là một đồ thị quả tạ.

Trong trường hợp còn lại, $C_1$ và $C_2$ có một đỉnh chung. Cạnh $e_2$ không nằm trên $C_1$, vì $C_1$ gồm $e_1$ và các cạnh của $T$. Từ $e_2$, đi dọc theo $C_2$ theo cả hai chiều cho đến khi gặp đỉnh đầu tiên của $C_1$. Việc này cho một đường đi $P \subseteq C_2$ chứa $e_2$, với hai đầu $u$ và $w$ trên $C_1$ và không có đỉnh trong nào trên $C_1$. Nếu $u \ne w$ thì $C_1$ gồm hai đường đi từ $u$ tới $w$, và $P$ là đường đi thứ ba, nên $C_1 \cup P$ là một đồ thị theta. Nếu $u = w$ thì $P = C_2$ và $C_2$ chỉ gặp $C_1$ tại $u$, nên $C_1 \cup C_2$ là một đồ thị quả tạ. Trong mọi trường hợp, đồ thị này chứa $C_1$, nên nó chứa $e_1$.
:::

Từ đây trở đi, $h_1$ và $h_2$ là ngẫu nhiên hoàn toàn: $2n$ giá trị $h_1(x)$ và $h_2(x)$, với $x \in S$, độc lập và phân phối đều trên $\{0, \dots, r - 1\}$. Ta viết $q = n/r$, nên $q \le 1/(1 + \varepsilon) < 1$ nếu $r \ge (1 + \varepsilon)n$. Một đường đi độ dài $\ell$ trong đồ thị chim cu là một dãy các khóa khác nhau $x_1, \dots, x_\ell$ và các đỉnh khác nhau $w_0, \dots, w_\ell$ sao cho cạnh của $x_j$ nối $w_{j-1}$ và $w_j$.

::: lemma lem:hash-cuckoo-paths (Đường đi và đồ thị chứng kiến đều hiếm) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Cho $S$ có $n$ khóa, cho $h_1$ và $h_2$ là ngẫu nhiên hoàn toàn, và cho $q = n/r$.

1. Với các đỉnh cố định $w$ và $w'$ và $\ell \ge 1$, xác suất để có một đường đi độ dài $\ell$ từ $w$ tới $w'$ nhiều nhất là $q^\ell/r$. Với $w = w'$, cùng cận đó đúng cho một chu trình độ dài $\ell$ qua $w$.
2. Cố định một khóa $x \in S$, và lấy điều kiện theo các giá trị $h_1(x)$ và $h_2(x)$. Với một đỉnh $w$ là một hàm của các giá trị này, xác suất có điều kiện để có một đường đi độ dài $\ell$ bắt đầu tại $w$ và không dùng $x$ nhiều nhất là $q^\ell$.
3. Nếu $r \ge (1 + \varepsilon)n$, xác suất để có một thành phần của đồ thị chim cu có nhiều cạnh hơn đỉnh nhiều nhất là
$$ \frac{2}{r}\sum_{s \ge 1} s^2 q^s = \frac{2q(1 + q)}{r(1 - q)^3} \le \frac{2(2 + \varepsilon)(1 + \varepsilon)}{\varepsilon^3 r} . $$
4. Nếu $r \ge (1 + \varepsilon)n$ thì với mỗi khóa cố định $x \in S$, xác suất để thành phần chứa cạnh của $x$ có nhiều cạnh hơn đỉnh nhiều nhất là
$$ \frac{2}{r^2}\sum_{s \ge 1} s^4 q^{s-1} = \frac{2(1 + 11q + 11q^2 + q^3)}{r^2(1 - q)^5} \le \frac{48(1 + \varepsilon)^5}{\varepsilon^5 r^2} . $$
:::

::: proof
Cả bốn phần dùng cận hợp (@thm:union-bound) trên các danh sách khóa và đỉnh. Cố định các khóa khác nhau $x_1, \dots, x_k$ và một danh sách các đầu cho trước cho các cạnh của chúng, với mỗi khóa một đỉnh ở mỗi phía. Mỗi khóa có các đầu cho trước của nó với xác suất $r^{-2}$, vì $h_1$ và $h_2$ phải nhận các giá trị cho trước. Các khóa độc lập, nên tất cả chúng có các đầu cho trước với xác suất $r^{-2k}$. Một cạnh cho trước nằm trong cùng một phía có xác suất $0$, và điều này chỉ có lợi.

*Phần 1.* Một đường đi độ dài $\ell$ từ $w$ tới $w'$ được xác định bởi các khóa $x_1, \dots, x_\ell$, nhiều nhất $n^\ell$ danh sách, và các đỉnh trong $w_1, \dots, w_{\ell-1}$. Hai phía xen kẽ nhau dọc theo đường đi, nên phía của mỗi đỉnh trong được xác định bởi phía của $w$, và có nhiều nhất $r^{\ell-1}$ danh sách các đỉnh trong. Vậy xác suất nhiều nhất là $n^\ell r^{\ell-1} r^{-2\ell} = q^\ell/r$. Một chu trình qua $w$ là trường hợp $w' = w$.

*Phần 2.* Khi biết $h_1(x)$ và $h_2(x)$, đỉnh $w$ cố định, và các giá trị của các khóa khác vẫn độc lập và phân phối đều. Lần này đầu $w_\ell$ cũng tự do, nên có nhiều nhất $n^\ell r^\ell$ danh sách, và xác suất nhiều nhất là $n^\ell r^\ell r^{-2\ell} = q^\ell$.

*Phần 3.* Áp dụng @lem:hash-cuckoo-witness cho một cây khung của một thành phần có $e \ge v + 1$, cây này bỏ lại $e - v + 1 \ge 2$ cạnh. Ta thấy đồ thị chứa một đồ thị theta hoặc một đồ thị quả tạ. Một đồ thị như vậy với $s$ cạnh có $s - 1$ đỉnh. Ta mô tả nó bằng một hình dạng, rồi bằng các khóa và các đỉnh. Một đồ thị theta có ba đường đi độ dài $a, b, c \ge 1$ với $a + b + c = s$, nên có $\binom{s-1}{2}$ hình dạng. Một đồ thị quả tạ có hai chu trình độ dài $a, b \ge 1$ và một đường đi độ dài $c \ge 0$ với $a + b + c = s$, nên có $\binom{s}{2}$ hình dạng. Tổng cộng có $\binom{s-1}{2} + \binom{s}{2} = (s - 1)^2$ hình dạng cỡ $s$. Khi biết hình dạng, ta liệt kê các cạnh và các đỉnh của nó theo một thứ tự cố định. Ta chọn các khóa theo nhiều nhất $n^s$ cách, chọn phía của đỉnh đầu tiên theo $2$ cách, việc này xác định mọi phía, và chọn các đỉnh theo nhiều nhất $r^{s-1}$ cách. Vậy xác suất để có một đồ thị chứng kiến cỡ $s$ nhiều nhất là
$$ (s - 1)^2 \cdot 2 n^s r^{s-1} r^{-2s} \le \frac{2}{r} s^2 q^s . $$
Lấy tổng theo $s$ và dùng $\sum_{s \ge 1} s^2 q^s = q(1 + q)/(1 - q)^3$ cho cận thứ nhất. Hàm này của $q$ tăng trên $(0, 1)$. Tại $q = 1/(1 + \varepsilon)$ ta có $1 - q = \varepsilon/(1 + \varepsilon)$, và giá trị là $(2 + \varepsilon)(1 + \varepsilon)/\varepsilon^3$.

*Phần 4.* Gọi $K$ là thành phần chứa cạnh của $x$, với $e \ge v + 1$. Ta tìm một đồ thị con liên thông $H'$ của $K$ chứa $x$ và có số cạnh nhiều hơn số đỉnh đúng một. Nếu $x$ không phải là một cầu của $K$ thì $K$ bỏ đi cạnh của $x$ vẫn liên thông và có một cây khung $T$. Khi đó $x$ và ít nhất một cạnh nữa không nằm trong $T$, và @lem:hash-cuckoo-witness với $e_1 = x$ cho một đồ thị theta hoặc một đồ thị quả tạ $H' \ni x$. Nếu $x$ là một cầu, lấy một đồ thị chứng kiến $H$ bất kỳ trong $K$. Nếu $x \in H$, đặt $H' = H$. Nếu không, $H$ nằm ở một bên của cầu. Gọi $Q$ là một đường đi ngắn nhất ở bên đó từ $H$ tới đầu của $x$ ở đó. Khi đó $H' = H \cup Q \cup \{x\}$ thêm vào $H$ số cạnh bằng số đỉnh, vì đầu kia của $x$ nằm ở bên kia.

Vậy $H'$ hoặc là một đồ thị chứng kiến cỡ $s$ chứa $x$, hoặc là một đồ thị chứng kiến cỡ $j \le s - 1$ cùng với một đuôi gồm $s - j$ cạnh kết thúc bằng cạnh của $x$. Số hình dạng nhiều nhất là $s(s - 1)^2$ trong trường hợp thứ nhất, tính cả vị trí của $x$. Nó nhiều nhất là $\sum_{j=2}^{s-1} (j - 1)^2 (j - 1)$ trong trường hợp thứ hai, tính cả hình dạng của $H$ và đỉnh mà đuôi bắt đầu. Tổng này là $\bigl((s - 2)(s - 1)/2\bigr)^2 \le s^4/4$, và $s(s - 1)^2 \le s^3 \le \frac{3}{4}s^4$ với $s \ge 2$. Vậy có nhiều nhất $s^4$ hình dạng. Khóa $x$ cố định, nên ta chỉ chọn $s - 1$ khóa, theo nhiều nhất $n^{s-1}$ cách. Với $2r^{s-1}$ cách chọn các đỉnh, xác suất cho cỡ $s$ nhiều nhất là
$$ s^4 \cdot 2 n^{s-1} r^{s-1} r^{-2s} = \frac{2}{r^2} s^4 q^{s-1} . $$
Tổng là $\sum_{s \ge 1} s^4 q^{s-1} = (1 + 11q + 11q^2 + q^3)/(1 - q)^5$. Tử số của nó nhiều nhất là $24$, và $(1 - q)^{-5} \le (1 + \varepsilon)^5/\varepsilon^5$.
:::

Các dạng đóng của hai chuỗi suy ra từ $\sum_{s \ge 0} q^s = 1/(1 - q)$ bằng cách lấy đạo hàm và nhân với $q$. Phần 3 nói rằng ta đặt được cả $n$ khóa với xác suất $1 - O(1/n)$. Đây là bậc đúng: ba khóa có chung cả hai ô đã tạo thành một đồ thị chứng kiến, và điều này xảy ra với xác suất có bậc $1/n$ (@exr:hash-cuckoo-tight). Phần 4 nhỏ hơn một thừa số $1/r$, vì cạnh của một khóa cho trước phải nằm trong đồ thị chứng kiến, và mục sau cần điều này.

::: pitfall pit:hash-cuckoo-placeable (Đặt được không có nghĩa là dễ chèn)
@prop:hash-cuckoo-placeable nói khi nào có một cách đặt, chứ không nói rằng thuật toán chèn của mục sau tìm được nó nhanh. Thuật toán đó cũng có thể bỏ cuộc và băm lại, dù có một cách đặt.
:::

::: check chk:hash-cuckoo-graph

1. Trong @fig:hash-cuckoo-graph, thành phần của $D$ có bao nhiêu cạnh và bao nhiêu đỉnh khi không có $F$, và khi có $F$?
2. Hãy cho một định hướng hợp lệ cho một chu trình độ dài $4$ có thêm một cạnh treo ở một trong các đỉnh của nó.
3. Vì sao các cận của @lem:hash-cuckoo-paths cần $q < 1$?
:::
