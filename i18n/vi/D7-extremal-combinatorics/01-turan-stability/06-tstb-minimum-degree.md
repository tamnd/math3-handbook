---
title: "Khi bậc nhỏ nhất lớn"
source: content/D7-extremal-combinatorics/01-turan-stability/06-tstb-minimum-degree.md
source_hash: "37858fdc"
translator: agent
reviewed_by: ""
---

Một điều kiện về số cạnh vẫn cho phép có vài cạnh xấu: một đồ thị gần $T_r(n)$ có thể có một đỉnh với lân cận khác thường. Nếu mọi đỉnh đều có bậc lớn thì không có đỉnh nào như vậy, và khi đó ta không cần xóa cạnh nào cả. Với $r = 2$, đây là @thm:tur-andrasfai: một đồ thị không có tam giác với $\delta(G) > \frac{2n}{5}$ là đồ thị hai phía. Ở đây $\delta(G)$ là bậc nhỏ nhất của $G$. Mục này xét mọi $r$.

## Các đồ thị cho thấy cận là tốt nhất

Đồ thị thổi phồng của chu trình 5 đỉnh có bậc $\frac{2n}{5}$ và không phải là đồ thị hai phía. Với $r$ lớn hơn, ta nối đầy đủ nó với các tập độc lập. Đồ thị nối của hai đồ thị có tập đỉnh rời nhau gồm các cạnh của cả hai đồ thị và mọi cạnh giữa hai tập đỉnh.

::: example ex:tstb-join (Đồ thị nối của chu trình 5 đỉnh và các tập độc lập)
Cho $r \ge 2$ và $a \ge 1$. Lấy đồ thị thổi phồng của chu trình 5 đỉnh với các phần kích thước $a$, và $r - 2$ tập độc lập có kích thước $3a$. Nối đầy đủ hai đồ thị bất kỳ trong $r - 1$ đồ thị này. Đồ thị thu được $G$ có $n = 5a + 3a(r - 2) = (3r - 1)a$ đỉnh.

Một đỉnh của đồ thị thổi phồng có bậc $2a + 3a(r - 2) = (3r - 4)a$. Một đỉnh của một tập độc lập có bậc $5a + 3a(r - 3) = (3r - 4)a$. Vậy $\delta(G) = \frac{3r - 4}{3r - 1}\, n$.

Một đồ thị con đầy đủ có nhiều nhất 2 đỉnh trong đồ thị thổi phồng và nhiều nhất một đỉnh trong mỗi tập độc lập, nên không có $K_{r+1}$. Trong một cách tô màu đúng, các tập độc lập và đồ thị thổi phồng dùng các tập màu rời nhau, và đồ thị thổi phồng cần 3 màu. Vậy $G$ cần $r + 1$ màu và không phải là đồ thị $r$-phần. Với $r = 3$ và $a = 1$, đây là đồ thị trong @fig:tstb-minimum-degree, có 8 đỉnh và mọi bậc đều là $5 = \frac{5 \cdot 8}{8}$.
:::

::: figure fig:tstb-minimum-degree {fig=d7-tstb-minimum-degree width=0.9}
Đồ thị của @ex:tstb-join với $r = 3$. (a) Khi $a = 1$: chu trình 5 đỉnh trên các đỉnh $c_1, \dots, c_5$, vẽ sẫm, và ba đỉnh $z_1, z_2, z_3$ kề với cả năm đỉnh đó. Mỗi đỉnh có bậc 5. (b) Các kích thước với mọi $a$: năm tập kích thước $a$ xếp theo một chu trình và một tập độc lập kích thước $3a$. Một đường nối biểu diễn mọi cạnh giữa hai tập.
:::

Các tập độc lập có kích thước $3a$, vì khi đó cả hai loại đỉnh có cùng bậc. Với các tập có kích thước khác, một trong hai bậc trở nên nhỏ hơn so với $n$.

::: theorem thm:tstb-aes (Định lý Andrásfai-Erdős-Sós)
Cho $r \ge 2$, và cho $G$ là một đồ thị có $n \ge 1$ đỉnh, không chứa $K_{r+1}$ và có
$$ \delta(G) > \frac{3r - 4}{3r - 1}\, n . $$
Khi đó $G$ là đồ thị $r$-phần.
:::

Tên gọi **định lý Andrásfai-Erdős-Sós** được dùng cho phát biểu này với mọi $r \ge 2$ [@andrasfai1974]. Theo @ex:tstb-join, số $\frac{3r - 4}{3r - 1}$ là tốt nhất với mỗi $r$. Với $r = 2, 3, 4$, số đó là $\frac{2}{5}, \frac{5}{8}, \frac{8}{11}$.

## Chứng minh của Brandt

Chứng minh cho $r = 2$ trong D3 đếm các cạnh tại một chu trình lẻ ngắn nhất. Brandt tìm ra một cấu trúc làm được cùng việc đó với mọi $r$ [@brandt2003]. Cấu trúc này gồm hai đồ thị con đầy đủ trên $r - 1$ đỉnh, được gắn với nhau qua một tập ba đỉnh theo kiểu của chu trình 5 đỉnh.

::: proof
Kế hoạch: ta thêm cạnh cho đến khi $G$ là tối đại trong các đồ thị không chứa $K_{r+1}$. Nếu $G$ không phải là đồ thị đa phần đầy đủ, nó chứa ba đỉnh $v, w_1, w_2$ và hai đồ thị đầy đủ $S$ và $T$ ở một vị trí đặc biệt. Ta lấy vị trí có $S \cap T$ lớn nhất có thể. Khi đó, với mỗi đỉnh của $G$, có nhiều đỉnh của cấu hình này không kề với nó, và điều đó giới hạn bậc nhỏ nhất.

*Bước 1: một đồ thị tối đại.* Nếu có thể thêm một cạnh vào $G$ mà không tạo ra $K_{r+1}$, ta thêm cạnh đó. Bậc nhỏ nhất không giảm, và nếu đồ thị mới là đồ thị $r$-phần thì $G$ cũng vậy. Do đó ta có thể giả sử mọi cạnh mới đều tạo ra một $K_{r+1}$. Điều này có nghĩa là với hai đỉnh bất kỳ không kề nhau, lân cận chung của chúng chứa một đồ thị con đầy đủ trên $r - 1$ đỉnh.

Nếu quan hệ “bằng nhau hoặc không kề nhau” có tính bắc cầu thì nó là một quan hệ tương đương. Các lớp của nó là các tập độc lập, và hai đỉnh thuộc hai lớp khác nhau thì kề nhau. Vậy $G$ là đồ thị đa phần đầy đủ. Nó có nhiều nhất $r$ phần, vì nó không chứa $K_{r+1}$, và chứng minh kết thúc.

*Bước 2: cấu hình.* Bây giờ giả sử quan hệ đó không bắc cầu. Khi đó có các đỉnh $v, w_1, w_2$ sao cho $w_1 w_2$ là một cạnh, còn $v$ không kề với $w_1$ và cũng không kề với $w_2$. Theo Bước 1, có các đồ thị con đầy đủ $S$ và $T$ trên $r - 1$ đỉnh sao cho $S$ nằm trong $N(v) \cap N(w_1)$ và $T$ nằm trong $N(v) \cap N(w_2)$. Vậy bốn tập
$$ S \cup \{v\}, \quad S \cup \{w_1\}, \quad T \cup \{v\}, \quad T \cup \{w_2\} $$ {#eq:tstb-four-cliques}
tạo thành các đồ thị con đầy đủ trên $r$ đỉnh. Với $r = 2$, đây là một chu trình 5 đỉnh $v, s, w_1, w_2, t$. Trong mọi cách chọn $(v, w_1, w_2, S, T)$ có các tính chất này, ta lấy một cách mà $k = \lvert S \cap T \rvert$ lớn nhất có thể. Nếu $S = T$ thì $S \cup \{w_1, w_2\}$ tạo thành một $K_{r+1}$. Vậy $k \le r - 2$.

Đặt $W = \{v, w_1, w_2\} \cup S \cup T$. Các đỉnh $v, w_1, w_2$ không thuộc $S \cup T$: chẳng hạn $w_1 \notin T$ vì $w_1$ không kề với $v$. Vậy $\lvert W \rvert = 3 + 2(r - 1) - k = 2r + 1 - k$.

*Bước 3: một đỉnh kề với cả tập $S \cap T$.* Gọi $x$ là một đỉnh bất kỳ của $G$ kề với mọi đỉnh của $S \cap T$. Ta khẳng định rằng có ít nhất 3 đỉnh của $W$ không kề với $x$. Ở đây, nếu $x$ nằm trong $W$ thì $x$ được tính là không kề với chính nó.

Giả sử có nhiều nhất 2 đỉnh của $W$ không kề với $x$. Vì $G$ không chứa $K_{r+1}$, mỗi tập trong @eq:tstb-four-cliques chứa một đỉnh không kề với $x$, và đỉnh này không thuộc $S \cap T$. Hai tập $(S \setminus T) \cup \{w_1\}$ và $(T \setminus S) \cup \{w_2\}$ rời nhau. Vậy mỗi tập chứa đúng một đỉnh không kề với $x$, gọi lần lượt là $y$ và $z$, và $x$ kề với mọi đỉnh khác của $W$. Nói riêng, $x$ kề với $v$. Các tập $S \cup \{v\}$ và $T \cup \{v\}$ cũng phải có một đỉnh không kề với $x$, nên $y \in S \setminus T$ và $z \in T \setminus S$. Do đó $x$ kề với $v$, với $w_1$ và với $w_2$.

Đặt $S' = (S \setminus \{y\}) \cup \{x\}$ và $T' = (T \setminus \{z\}) \cup \{x\}$. Cả hai tập đều tạo thành đồ thị con đầy đủ trên $r - 1$ đỉnh, kể cả khi $x = y$ hoặc $x = z$. Mọi đỉnh của $S'$ kề với $v$ và $w_1$, và mọi đỉnh của $T'$ kề với $v$ và $w_2$. Vậy $(v, w_1, w_2, S', T')$ là một cách chọn như trong Bước 2. Nhưng $S' \cap T'$ chứa $S \cap T$ và $x$, và $x \notin S \cap T$ vì $x$ kề với mọi đỉnh của $S \cap T$. Điều này mâu thuẫn với cách chọn $k$, và khẳng định được chứng minh.

*Bước 4: phép đếm.* Gọi $X$ là tập các đỉnh kề với cả tập $S \cap T$. Với mỗi đỉnh của $S \cap T$, có nhiều nhất $n - \delta(G)$ đỉnh không kề với nó, nên có nhiều nhất $k(n - \delta(G))$ đỉnh nằm ngoài $X$. Một đỉnh trong $X$ có nhiều nhất $\lvert W \rvert - 3$ láng giềng trong $W$. Một đỉnh nằm ngoài $X$ có nhiều nhất $\lvert W \rvert - 1$ láng giềng trong $W$. Ta đếm các cặp gồm một đỉnh của $W$ và một láng giềng của đỉnh đó, và viết $\delta$ thay cho $\delta(G)$:
$$ \lvert W \rvert\, \delta \le \sum_{y \in W} d(y) \le (\lvert W \rvert - 3)\, n + 2 k (n - \delta) . $$
Với $\lvert W \rvert = 2r + 1 - k$, điều này trở thành
$$ (2r + 1 + k)\, \delta \le (2r - 2 + k)\, n , \qquad \text{nên} \qquad \delta \le \left( 1 - \frac{3}{2r + 1 + k} \right) n . $$ {#eq:tstb-brandt}
Vế phải tăng theo $k$, và $k \le r - 2$. Vậy $\delta \le \left( 1 - \frac{3}{3r - 1} \right) n = \frac{3r - 4}{3r - 1}\, n$. Điều này mâu thuẫn với điều kiện về $\delta(G)$.
:::

Với đồ thị của @ex:tstb-join khi $r = 3$ và $a = 1$, cấu hình trong chứng minh là cả đồ thị trừ hai đỉnh. Ta lấy $v = c_1$, $w_1 = c_3$, $w_2 = c_4$, $S = \{c_2, z_1\}$ và $T = \{c_5, z_1\}$. Ở đây $k = 1 = r - 2$ và $\lvert W \rvert = 6$. Cận @eq:tstb-brandt là $\delta \le \frac{5}{8} \cdot 8 = 5$, và đẳng thức xảy ra.

::: pitfall pit:tstb-mean-degree (Bậc trung bình là không đủ)
Điều kiện nói về bậc nhỏ nhất, không phải về bậc trung bình. Cho $n \ge 5$, và lấy $K_{p,q}$ với $p = \lfloor \frac{n-1}{2} \rfloor$ và $q = \lceil \frac{n-1}{2} \rceil$. Xóa một cạnh $xy$, và nối một đỉnh mới $w$ với $x$ và $y$, như trong @sec:tstb-opening. Đồ thị này không có tam giác và có $\lfloor \frac{(n-1)^2}{4} \rfloor + 1$ cạnh, nên bậc trung bình của nó gần $\frac{n}{2}$ với $n$ lớn. Nhưng nó có một chu trình 5 đỉnh, nên nó không phải là đồ thị hai phía. Nguyên nhân là đỉnh $w$ có bậc 2.
:::

## Định lý và tính ổn định

Định lý cho một con đường thứ hai đến tính ổn định. Cho $G$ không chứa $K_{r+1}$ và có $t_r(n) - \delta n^2$ cạnh với $\delta$ nhỏ. Ta lần lượt xóa từng đỉnh có bậc nhỏ. Có thể chứng minh rằng chỉ ít đỉnh bị xóa và phần còn lại thỏa mãn điều kiện của @thm:tstb-aes, nên phần còn lại đúng là một đồ thị $r$-phần. Ta không viết ra chi tiết của bước này. Trước tiên dọn sạch một đồ thị, rồi dùng một định lý chính xác: đó là một cách làm thường gặp trong lý thuyết đồ thị cực trị.

::: check chk:tstb-minimum-degree
1. Một đồ thị có 20 đỉnh không chứa $K_5$, và mọi bậc của nó đều ít nhất là 15. Chứng minh rằng nó là đồ thị 4-phần.
2. Cấu hình $(v, w_1, w_2, S, T)$ trong chu trình 5 đỉnh là gì, và @eq:tstb-brandt nói gì?
3. Vì sao chứng minh của định lý cần $r \ge 2$? Phát biểu có đúng với $r = 1$ không?
:::
