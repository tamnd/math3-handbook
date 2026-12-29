---
title: "Các nhóm có một thứ tự"
source: content/A14-lattices-universal-algebra/05-ordered-groups-holder/07-ogh-orderable.md
source_hash: "377596ce"
translator: agent
reviewed_by: ""
---

Một nhóm là sắp thứ tự được khi nó có một thứ tự toàn phần làm cho nó thành một nhóm sắp thứ tự. Tập F8 nghiên cứu các nhóm sắp thứ tự được. Ở đây ta tìm các nhóm abel sắp thứ tự được. Ta viết chúng theo lối cộng, nên điều kiện của @prop:ogh-torsion-free có dạng: $ng = 0$ với $n \ge 1$ cho $g = 0$. Ta gọi một nhóm có tính chất này là nhóm không xoắn.

::: theorem thm:ogh-levi (Các thứ tự của nhóm abel) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
Một [[abelian-group|nhóm abel]] $G$ là sắp thứ tự được khi và chỉ khi nó không xoắn.
:::

::: proof
Nếu $G$ có một thứ tự toàn phần được phép cộng bảo toàn, thì nó là một nhóm-l. Vậy nó không xoắn theo @prop:ogh-torsion-free.

Ngược lại, cho $G$ không xoắn. Trước hết ta dựng một không gian vectơ trên $\mathbb{Q}$ chứa $G$. Trên các cặp $(g, n)$ với $g \in G$ và $n \in \mathbb{Z} \setminus \{0\}$, hãy nghĩ tới $g/n$, và đặt $(g, n) \sim (h, q)$ khi $qg = nh$. Quan hệ này phản xạ và đối xứng. Cho $(g, n) \sim (h, q) \sim (k, l)$. Khi đó
$$ q(lg) = l(qg) = l(nh) = n(lh) = n(qk) = q(nk) . $$ {#eq:ogh-transitive}
Vậy $q(lg - nk) = 0$ với $q \ne 0$. Thay $q$ bằng $-q$ nếu $q < 0$. Khi đó tính không xoắn cho $lg = nk$. Vậy $\sim$ có tính bắc cầu.

Cho $V$ là tập các lớp, và viết $g/n$ cho lớp của $(g, n)$. Đặt
$$ \frac{g}{n} + \frac{h}{q} = \frac{qg + nh}{nq} , \qquad \frac{a}{b} \cdot \frac{g}{n} = \frac{ag}{bn} \quad (a/b \in \mathbb{Q}) . $$ {#eq:ogh-hull}
Nếu $g/n = g'/n'$, thì $n'q(qg + nh) - nq(qg' + n'h) = q^2 (n'g - ng') = 0$, nên tổng không phụ thuộc vào cách chọn $(g, n)$. Với tích, $g/n = g'/n'$ và $a/b = a'/b'$ cho $(bn')(ag) = (bn)(ag')$ và $(b'n)(ag) = (bn)(a'g)$. Vậy tích cũng không phụ thuộc vào các cách chọn. Các luật của một không gian vectơ trên $\mathbb{Q}$ suy ra từ các luật của $G$ sau khi khử mẫu số, như với [[field-of-fractions|trường các thương]] trong A4. Ánh xạ $\iota(g) = g/1$ là một đồng cấu, và $g/1 = 0/1$ cho $g = 0$, nên $\iota$ là đơn ánh.

Theo @thm:fld-basis-exists, $V$ có một cơ sở $B$; chứng minh dùng bổ đề Zorn, một dạng của tiên đề chọn. Theo @thm:cho-well-ordering, $B$ có một thứ tự toàn phần, chẳng hạn một thứ tự tốt; đây là lần dùng tiên đề chọn thứ hai. Với một nhóm $G$ đếm được, không gian $V$ đếm được, và một phép liệt kê $V$ cho một cơ sở và thứ tự của nó mà không cần tiên đề chọn. Mỗi $v \ne 0$ trong $V$ có một biểu diễn duy nhất $v = \sum_{b \in B} q_b b$ với hữu hạn hệ số khác không $q_b \in \mathbb{Q}$. Cho $b_0$ là $b$ nhỏ nhất thỏa mãn $q_b \ne 0$, và cho $P$ là tập các $v \ne 0$ thỏa mãn $q_{b_0} > 0$, cùng với $0$.

Ta kiểm tra các điều kiện của @prop:ogh-cone. Cho $v, w \in P$ khác không, với các phần tử cơ sở nhỏ nhất $b_0$ và $b_1$. Nếu $b_0 < b_1$, thì hệ số đầu tiên của $v + w$ là hệ số $q_{b_0} > 0$ của $v$. Nếu $b_0 = b_1$, thì nó là tổng của hai số dương. Trường hợp $b_1 < b_0$ giống như trường hợp thứ nhất. Vậy $v + w \in P$. Hệ số đầu tiên của $-v$ là $-q_{b_0}$. Vậy chỉ có đúng một trong hai phần tử $v$ và $-v$ nằm trong $P$ khi $v \ne 0$, điều này cho $P \cap (-P) = \{0\}$ và $P \cup (-P) = V$. Vậy $P$ là nón dương của một thứ tự toàn phần của $V$ được phép cộng bảo toàn.

Cuối cùng, đặt $g \le h$ trong $G$ khi $\iota(g) \le \iota(h)$ trong $V$. Vì $\iota$ là một đồng cấu đơn ánh, đây là một thứ tự toàn phần của $G$ được phép cộng bảo toàn.
:::

Thứ tự của $V$ là thứ tự từ điển của các hệ số, và thứ tự toàn phần nào của $B$ cũng dùng được vì mỗi giá đều hữu hạn. Levi phát biểu một dạng của định lý năm 1913, bằng ngôn ngữ của tính chia hết. Các phần tử nguyên của ông, tức là các $g$ thỏa mãn $\{g, 1\} = 1$, đóng vai trò của nón dương. Ước chung lớn nhất $\{a, b\}$ của ông đóng vai trò của phép giao [@levi1913, p. 226]. Satz 8 của ông xét một nhóm abel có các phần tử khác phần tử đơn vị đều có cấp vô hạn. Trong một nhóm như thế, có thể định nghĩa các phần tử nguyên sao cho hai phần tử bất kỳ có một ước chung lớn nhất [@levi1913, p. 231]. Ông xét các nhóm đếm được và thực hiện các lựa chọn của mình lần lượt từng cái một, nên ông không cần tiên đề chọn [@levi1913, pp. 227-228]. Clay và Rolfsen chứng minh định lý bằng một lập luận compact [@clayrolfsen2015, Theorems 1.44 and 1.47], và Tập F8 cũng vậy.

::: example ex:ogh-z3 (Một thứ tự trên ℤ³)
Trong $G = \mathbb{Z}^3$ ta có $V = \mathbb{Q}^3$. Lấy cơ sở $v_1 = (1, 0, 0)$, $v_2 = (1, 1, 0)$, $v_3 = (1, 1, 1)$, sắp thứ tự bởi $v_1 < v_2 < v_3$. Kiểm tra trực tiếp cho
$$ (x, y, z) = (x - y) v_1 + (y - z) v_2 + z v_3 . $$ {#eq:ogh-z3}
Với $u = (1, 0, -1)$, các hệ số là $(1, 1, -1)$. Vectơ cơ sở nhỏ nhất quyết định, nên $u > 0$, mặc dù hệ số cuối cùng là âm. Với $w = (0, 1, -5)$, các hệ số là $(-1, 6, -5)$, nên $w < 0$. Cơ sở chuẩn $(1, 0, 0) < (0, 1, 0) < (0, 0, 1)$ cho thứ tự từ điển của $\mathbb{Z}^3$, vì các hệ số của nó là các tọa độ. Trong thứ tự đó, $w > 0$. Vậy hai cơ sở cho hai thứ tự khác nhau.
:::

::: check chk:ogh-orderable

1. Trong $\mathbb{Z}^2$, lấy cơ sở $v_1 = (1, 1)$, $v_2 = (0, 1)$ với $v_1 < v_2$. Phần tử $(1, 0)$ có dương không?
2. Vì sao $\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$ không sắp thứ tự được?
:::
