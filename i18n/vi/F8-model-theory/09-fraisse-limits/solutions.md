---
title: "Lời giải"
source: content/F8-model-theory/09-fraisse-limits/solutions.md
source_hash: "0fbd6aaf"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:frai-opening
1. Các đỉnh $1$ và $2$. Ta có $6 = 110$ trong hệ nhị phân, nên trong các đỉnh nhỏ hơn $6$, các điểm kề là $1$ và $2$. Số $7 = 111$ có chữ số $0$ ở vị trí $2^6$, nên $7$ không phải là một điểm kề.
2. Cho trước $n$ đỉnh, ta đưa tất cả các đỉnh ấy vào $U$ và cho $V$ rỗng. Một nhân chứng được nối với từng đỉnh trong đó và không phải là một đỉnh trong số đó. Vậy có một đỉnh nằm ngoài mỗi tập hữu hạn.
3. Tỉ lệ ấy là $(1 - 2^{-1})^{11 - 1} = 2^{-10} = 1/1024$ đối với một cách chọn $U$ và $V$.
:::

::: answer chk:frai-age
1. Đó là lớp các tập hữu hạn với một quan hệ tương đương có nhiều nhất hai lớp. Mỗi cấu trúc như vậy nhúng được vào, vì cả hai lớp đều vô hạn, và một cấu trúc con chỉ gặp nhiều nhất hai lớp ấy.
2. “Không”. Đồ thị có hai đỉnh và một cạnh không có đỉnh nào có bậc $0$, nhưng cấu trúc con có một đỉnh của nó thì có một đỉnh như vậy.
3. Một nhóm con chứa $1$ thì chứa $1 + 1 + \dots + 1 = n$ và $-n$ với mỗi $n \geq 0$. Vậy nhóm con ấy là $\mathbb{Z}$.
:::

::: answer chk:frai-theorem
1. “Không”. Ánh xạ $1 \mapsto 0$ là một đẳng cấu giữa hai cấu trúc con có một phần tử. Một tự đẳng cấu $g$ với $g(1) = 0$ sẽ chuyển $0 < 1$ thành một phần tử $g(0) < 0$, và không có phần tử nào như vậy.
2. Nếu $n + k \geq 1$, thì $(n + k + 1)/2 \geq 1$, nên $\pi(n, k) \geq n + k \geq n$. Nếu $n = k = 0$, thì $\pi(0, 0) = 0$.
3. Các ánh xạ trong chứng minh có miền xác định là các cấu trúc con. Nếu ngôn ngữ có ký hiệu hằng, thì tập rỗng không phải là một cấu trúc con, và cấu trúc con nhỏ nhất được sinh bởi các hằng. Phần 2 cho một phép nhúng của $\langle n_0 \rangle$, và cách này dùng được trong mọi ngôn ngữ.
:::

::: answer chk:frai-examples
1. Giả sử $b_1 < a$ trong $\mathfrak{B}_1$ và $a < b_2$ trong $\mathfrak{B}_2$. Trong một thứ tự bộ phận, tính bắc cầu buộc $b_1 < b_2$. Cấu trúc hợp nhất tự do để $b_1$ và $b_2$ không có quan hệ với nhau, nên cấu trúc ấy không phải là một thứ tự bộ phận.
2. Đó là ánh xạ duy nhất từ $X$ vào một tập có một điểm. Ánh xạ này là toàn ánh vì $X$ khác rỗng.
3. Các đồ thị không có đồ thị con đầy đủ có $2$ đỉnh là các đồ thị không có cạnh. Giới hạn là một tập vô hạn đếm được không có cạnh.
:::

::: answer chk:frai-theory
1. Có một cấu trúc $\mathfrak{A}$ có một phần tử, và có hai cấu trúc $\mathfrak{B}$ có hai phần tử chứa $\mathfrak{A}$: phần tử mới lớn hơn hoặc nhỏ hơn phần tử cũ. Nếu bỏ đi các literal đúng trong mọi thứ tự tuyến tính, các tiên đề là $\forall x_1 \, \exists y \, (x_1 < y)$ và $\forall x_1 \, \exists y \, (y < x_1)$.
2. Có ba kiểu, cho bởi $x_1 < x_2$, $x_1 = x_2$, và $x_2 < x_1$.
3. Chứng minh ấy dùng việc các tập hữu hạn $A_0$, $\{b\}$ và $A_0 \cup \{b\}$ là các cấu trúc con, nên chúng thuộc tuổi của $\mathfrak{N}_1$. Nếu có ký hiệu hàm, các tập này sẽ phải đóng đối với các hàm.
:::

::: answer chk:frai-random-graph
1. Ở đây $m = 3$, và $z = 2^3 + 2^2 = 12$.
2. “Không”. Với $V = \{v\}$, nhân chứng phải là một đỉnh khác $v$ và không được nối với $v$, nhưng mọi đỉnh khác đều được nối với $v$.
3. Các số lẻ tạo thành một bản sao của $\mathfrak{R}$. Với các tập hữu hạn rời nhau $U, V$ gồm các số lẻ, cho $m \geq 1$ là một số lớn hơn mọi phần tử của chúng, và đặt $z = 1 + 2^m + \sum_{u \in U} 2^u$. Vì $0 \notin U$, các chữ số nhị phân của $z$ bằng $1$ ở đúng các vị trí $2^0$, $2^m$ và $2^u$ với $u \in U$. Vậy $z$ là số lẻ, nằm ngoài $U \cup V$, được nối với mỗi $u \in U$ và không được nối với $v \in V$ nào. Các số chẵn không tạo thành một bản sao. Đỉnh $0$ được nối với $j$ khi và chỉ khi $j$ lẻ, nên $0$ không có điểm kề nào trong các số chẵn, và ở đó tiên đề mở rộng với $U = \{0\}$ và $V$ rỗng là sai.
:::

::: answer chk:frai-zero-one
1. Giá trị ấy là $1/8$. Trong $8$ đồ thị trên $\{1, 2, 3\}$, chỉ đồ thị đầy đủ có một tam giác.
2. Số ấy dần tới $1$. Câu này đúng trong $\mathfrak{R}$: các tiên đề mở rộng với $k = 0$ và $l = 1, 2, 3, 4$ lần lượt cho năm đỉnh sao cho giữa hai đỉnh bất kỳ trong đó không có cạnh.
3. “Có”. Đồ thị này là giới hạn của các đồ thị hữu hạn không có cạnh. Theo @thm:frai-theory, lý thuyết của nó là $T_{\mathcal{K}}$ đối với lớp này. Một câu đúng trong đồ thị này là hệ quả của hữu hạn tiên đề của $T_{\mathcal{K}}$, và một đồ thị hữu hạn đủ lớn không có cạnh thỏa mãn các tiên đề ấy.
:::

::: answer chk:frai-automorphisms
1. Có ba quỹ đạo, theo @prop:frai-orbits: các cặp có $x_1 < x_2$, các cặp có $x_1 = x_2$, và các cặp có $x_2 < x_1$.
2. Trên $[0, 1]$, ánh xạ này là $x \mapsto 3x$, nên $g(1/2) = 3/2$. Trên miền $x \geq 1$, ánh xạ này là $x \mapsto x + 2$, nên $g(2) = 4$.
3. “Có”: đồ thị ấy là $m K_r$ với $m = 2$ và $r = 3$. Đường đi có ba đỉnh thì không siêu thuần nhất: ánh xạ từ một đầu mút tới đỉnh ở giữa là một đẳng cấu giữa hai cấu trúc con có một đỉnh, còn một tự đẳng cấu bảo toàn số điểm kề.
:::

::: answer chk:frai-computing
1. Trong hệ nhị phân, $40 = 101000$. Các chữ số ở vị trí $2^3$ và $2^5$ bằng $1$, còn các chữ số ở vị trí $2^0$ và $2^1$ bằng $0$. Vậy $40$ được nối với $3$ và $5$, không được nối với $0$ và $1$, và $40 \notin \{0, 1, 3, 5\}$.
2. Khi đó $U \cup V$ chứa cả $13$ đỉnh, và không còn đỉnh nào để làm nhân chứng.
3. Các số chính phương là $1, 4, 9, 16 = 3, 25 = 12, 36 = 10$, tức là các số $1, 3, 4, 9, 10, 12$.
:::

## Bài tập

::: solution exr:frai-integers
Một cấu trúc con của $(\mathbb{Z}, <)$ là một tập với thứ tự của $\mathbb{Z}$, nên nó là một thứ tự tuyến tính. Mỗi thứ tự tuyến tính hữu hạn có $n$ phần tử đẳng cấu với $\{1, \dots, n\} \subseteq \mathbb{Z}$. Vậy tuổi ấy là lớp tất cả các thứ tự tuyến tính hữu hạn.

Thứ tự $(\mathbb{Z}, <)$ không phải là giới hạn. Giới hạn của lớp này là $(\mathbb{Q}, <)$ theo @ex:frai-orders, và $\mathbb{Z}$ không có tính chất mở rộng. Đặt $\mathfrak{A} = \{a < c\}$, đặt $\mathfrak{B} = \{a < b < c\}$, và đặt $f(a) = 0$ và $f(c) = 1$. Một phép mở rộng sẽ chuyển $b$ thành một số nguyên nằm thực sự giữa $0$ và $1$.
:::

::: solution exr:frai-neighbors
Với $i < 5$, đỉnh $i$ được nối với $5$ khi chữ số của $5 = 101$ ở vị trí $2^i$ bằng $1$, tức là với $i = 0$ và $i = 2$. Với $j > 5$, đỉnh $j$ được nối với $5$ khi chữ số của $j$ ở vị trí $2^5 = 32$ bằng $1$. Chữ số này là số dư của $\lfloor j/32 \rfloor$ theo môđun $2$. Vậy các điểm kề của $5$ là $0$, $2$, và các số $j = 64 t + s$ với $t \geq 0$ và $32 \leq s \leq 63$: đó là các số $32, \dots, 63$, rồi $96, \dots, 127$, và cứ tiếp tục như vậy.
:::

::: solution exr:frai-four-vertices
Cho $G$ là một đồ thị siêu thuần nhất có $4$ đỉnh. Với hai đỉnh $u$ và $w$, ánh xạ $u \mapsto w$ là một đẳng cấu giữa hai cấu trúc con có một đỉnh. Ánh xạ này mở rộng được thành một tự đẳng cấu, và tự đẳng cấu ấy chuyển tập các điểm kề của $u$ lên tập các điểm kề của $w$. Vậy mọi đỉnh có cùng số điểm kề là $d$. Với $d = 0$ và $d = 3$, ta được đồ thị không có cạnh và đồ thị đầy đủ. Với $d = 1$, các cạnh phủ mỗi đỉnh đúng một lần, nên $G$ là hai cạnh rời nhau. Với $d = 2$, phần bù có $d = 1$, nên phần bù là hai cạnh rời nhau, và $G$ là phần bù $C_4$ của đồ thị ấy: phần bù của các cạnh $ab$ và $cd$ là chu trình $a, c, b, d$.

Ngược lại, các đồ thị này siêu thuần nhất. Trong đồ thị không có cạnh và trong đồ thị đầy đủ, mỗi đơn ánh giữa hai tập con là một đẳng cấu, và nó mở rộng được thành một song ánh của tập đỉnh; song ánh ấy là một tự đẳng cấu. Hai cạnh rời nhau tạo thành $2 K_2$, và đồ thị này siêu thuần nhất theo Mục 9.8. Phần bù của một đồ thị siêu thuần nhất cũng siêu thuần nhất, và điều này cho $C_4$.

Đường đi $a, b, c, d$ không siêu thuần nhất. Đỉnh $a$ của nó có một điểm kề còn $b$ có hai, nên ánh xạ $a \mapsto b$ không mở rộng được.
:::

::: solution exr:frai-sets
Một $\mathcal{L}$-cấu trúc là một tập, và một phép nhúng là một đơn ánh. Một tập con của một tập hữu hạn thì hữu hạn, nên tính chất di truyền đúng. Có đúng một lớp đẳng cấu cho mỗi cỡ, nên có đếm được lớp đẳng cấu. Để chứng minh tính chất hợp nhất, cho $\mathfrak{A} \subseteq \mathfrak{B}_1, \mathfrak{B}_2$ với $B_1 \cap B_2 = A$ sau khi đổi tên các phần tử. Khi đó $B_1 \cup B_2$ là một tập hữu hạn chứa cả hai. Với $A$ rỗng, lập luận này cũng cho tính chất nhúng chung.

Giới hạn là một tập đếm được có tuổi chứa các tập có mọi cỡ hữu hạn, nên giới hạn là một tập vô hạn đếm được. Thật vậy, một tập vô hạn đếm được có tính chất mở rộng: một đơn ánh từ một tập hữu hạn $A$ mở rộng được lên mọi tập hữu hạn $B \supseteq A$, vì có vô hạn điểm không thuộc ảnh.
:::

::: solution exr:frai-equivalence
Một cấu trúc con của một tập với một quan hệ tương đương có quan hệ hạn chế, và quan hệ này lại là một quan hệ tương đương, nên tính chất di truyền đúng. Với mỗi $n$, có hữu hạn cấu trúc trên $\{1, \dots, n\}$, nên có đếm được lớp đẳng cấu.

Để chứng minh tính chất hợp nhất, cho $\mathfrak{A} \subseteq \mathfrak{B}_1$ và $\mathfrak{A} \subseteq \mathfrak{B}_2$ với $B_1 \cap B_2 = A$. Cho $Q_i$ là tập các lớp của $\mathfrak{B}_i$. Hai lớp khác nhau của $\mathfrak{A}$ nằm trong hai lớp khác nhau của $\mathfrak{B}_i$, vì quan hệ của $\mathfrak{A}$ là quan hệ hạn chế. Vậy các lớp của $\mathfrak{A}$ tạo thành một tập $Q_A$ có đơn ánh tự nhiên vào $Q_1$ và vào $Q_2$. Ta dán $Q_1$ và $Q_2$ dọc theo $Q_A$ thành một tập $Q$, sao cho $Q_1, Q_2 \subseteq Q$ và $Q_1 \cap Q_2 = Q_A$. Cho $q(b)$ là lớp của $b$ trong $Q_1$ với $b \in B_1$ và trong $Q_2$ với $b \in B_2$; với $b \in A$, cả hai cách đều cho lớp của $b$ trong $Q_A$. Trên $C = B_1 \cup B_2$, đặt $x \sim y$ nếu $q(x) = q(y)$. Đây là một quan hệ tương đương, và trên $B_i$ nó trùng với quan hệ của $\mathfrak{B}_i$, vì $Q_i \subseteq Q$. Trường hợp $A$ rỗng cho tính chất nhúng chung.

Giới hạn là một tập đếm được với một quan hệ tương đương có vô hạn lớp, mỗi lớp đều vô hạn. Cho $a_1, \dots, a_n$ là các phần tử của giới hạn và cho $\mathfrak{A}$ là cấu trúc con trên các phần tử ấy. Ta áp dụng tính chất mở rộng cho $\mathfrak{A}$ và cho $\mathfrak{A}$ thêm một phần tử mới thuộc lớp của $a_1$; tính chất này cho một phần tử mới trong lớp ấy. Làm như vậy với một phần tử mới thuộc một lớp mới, ta được một lớp mới. Vậy mỗi lớp đều vô hạn, và có vô hạn lớp.

Ngược lại, cho $\mathfrak{E}$ là một cấu trúc như vậy. Cho $\mathfrak{A} \subseteq \mathfrak{B}$ hữu hạn và $f \colon \mathfrak{A} \to \mathfrak{E}$ là một phép nhúng. Ta thêm từng phần tử của $B \setminus A$ một, và gọi $D$ là miền xác định hiện tại. Nếu phần tử mới $b$ thuộc lớp của một $d \in D$ nào đó, ta ánh xạ $b$ tới một phần tử thuộc lớp của $f(d)$ và nằm ngoài $f(D)$; có một phần tử như vậy, vì lớp này vô hạn. Nếu không, ta ánh xạ $b$ tới một phần tử của một lớp không gặp $f(D)$. Vậy $\mathfrak{E}$ có tính chất mở rộng. Tuổi của $\mathfrak{E}$ là $\mathcal{K}$: với $\mathfrak{B} \in \mathcal{K}$ khác rỗng, ta chuyển một phần tử của $B$ tới một phần tử bất kỳ của $E$ rồi mở rộng. Theo phần 3 của @lem:frai-extension-homogeneous, $\mathfrak{E}$ đẳng cấu với giới hạn.
:::

::: solution exr:frai-complement
Cho $\overline{\mathfrak{R}}$ là phần bù. Cho $U$ và $V$ là hai tập đỉnh hữu hạn rời nhau. Theo tính chất mở rộng của $\mathfrak{R}$ đối với $V$ và $U$, có $z \notin U \cup V$ mà trong $\mathfrak{R}$ được nối với mỗi đỉnh của $V$ và không được nối với đỉnh nào của $U$. Trong $\overline{\mathfrak{R}}$, đỉnh $z$ được nối với mỗi đỉnh của $U$ và không được nối với đỉnh nào của $V$. Vậy $\overline{\mathfrak{R}}$ là một đồ thị đếm được có tính chất mở rộng, và đồ thị ấy đẳng cấu với $\mathfrak{R}$ theo @thm:frai-random-graph.
:::

::: solution exr:frai-change
Cho $W$ là tập hữu hạn các đỉnh bị bỏ đi, cho $P$ là tập hữu hạn các cặp bị thay đổi, và cho $G$ là kết quả. Cho $F$ là hợp của $W$ và tập các đỉnh của các cặp thuộc $P$; tập này hữu hạn. Cho $U$ và $V$ là hai tập hữu hạn rời nhau gồm các đỉnh của $G$. Trong $\mathfrak{R}$, ta dùng tiên đề mở rộng cho hai tập $U$ và $V \cup (F \setminus U)$; hai tập này rời nhau. Tiên đề ấy cho một đỉnh $z \notin U \cup V \cup F$ được nối với mỗi đỉnh của $U$ và không được nối với đỉnh nào của $V$. Vì $z \notin W$, đỉnh này là một đỉnh của $G$. Vì $z$ không thuộc cặp nào của $P$, các cạnh của $z$ trong $G$ là các cạnh của $z$ trong $\mathfrak{R}$. Vậy $z$ là một nhân chứng trong $G$. Đồ thị $G$ đếm được và có tính chất mở rộng, nên $G \cong \mathfrak{R}$.
:::

::: solution exr:frai-tournaments
Một cấu trúc con của một giải đấu là một giải đấu, nên tính chất di truyền đúng. Ngôn ngữ hữu hạn, nên có đếm được lớp đẳng cấu.

Để chứng minh tính chất hợp nhất, cho $\mathfrak{A} \subseteq \mathfrak{B}_1, \mathfrak{B}_2$ với $B_1 \cap B_2 = A$. Trên $C = B_1 \cup B_2$, ta giữ các cung của $\mathfrak{B}_1$ và của $\mathfrak{B}_2$; các cung này khớp nhau trên $A$. Với $b_1 \in B_1 \setminus A$ và $b_2 \in B_2 \setminus A$, đặt $b_1 \to b_2$. Mỗi cặp phần tử khác nhau của $C$ nằm trong $B_1$, nằm trong $B_2$, hoặc là một cặp $\{b_1, b_2\}$ như vậy, và cặp ấy nhận đúng một cung. Vậy $C$ là một giải đấu, và $\mathfrak{B}_1$, $\mathfrak{B}_2$ là các cấu trúc con của nó. Với $A$ rỗng, lập luận này cho tính chất nhúng chung.

Cấu trúc hợp nhất tự do không cho cung nào giữa $b_1$ và $b_2$. Trong một giải đấu, giữa hai phần tử khác nhau bất kỳ luôn có một cung, nên cấu trúc hợp nhất tự do không phải là một giải đấu khi cả $B_1 \setminus A$ và $B_2 \setminus A$ đều khác rỗng.
:::

::: solution exr:frai-posets
Cho $\mathfrak{Q}$ là một thứ tự bộ phận đếm được. Mỗi cấu trúc con hữu hạn sinh của $\mathfrak{Q}$ là một thứ tự bộ phận hữu hạn, nên $\operatorname{Age}(\mathfrak{Q})$ nằm trong lớp $\mathcal{K}$ các thứ tự bộ phận hữu hạn. Giới hạn $\mathfrak{P}$ có tính chất mở rộng đối với $\mathcal{K}$. Theo phần 2 của @lem:frai-extension-homogeneous, $\mathfrak{Q}$ nhúng được vào $\mathfrak{P}$. Một phép nhúng giữa các thứ tự bộ phận là một đẳng cấu lên ảnh của nó, và ảnh ấy là một cấu trúc con.
:::

::: solution exr:frai-degree
Cho $\mathfrak{A}$ là một đỉnh $a$. Cho $\mathfrak{B}_1$ là một tam giác $a, b, c$, và cho $\mathfrak{B}_2$ là đường đi $d, a, e$, trong đó $d$ và $e$ không được nối với nhau. Trong cả hai đồ thị, mỗi đỉnh có nhiều nhất $2$ điểm kề. Giả sử $\mathfrak{C}$ thuộc lớp này và $g_1 \colon \mathfrak{B}_1 \to \mathfrak{C}$, $g_2 \colon \mathfrak{B}_2 \to \mathfrak{C}$ là hai phép nhúng trùng nhau tại $a$. Đỉnh $g_1(a) = g_2(a)$ có nhiều nhất hai điểm kề. Cả cặp $g_1(b), g_1(c)$ và cặp $g_2(d), g_2(e)$ đều là hai điểm kề khác nhau của đỉnh ấy, nên $\{g_1(b), g_1(c)\} = \{g_2(d), g_2(e)\}$. Phép nhúng $g_1$ giữ cạnh $bc$, nên hai đỉnh này được nối với nhau. Phép nhúng $g_2$ giữ cặp không kề $de$, nên hai đỉnh này không được nối với nhau. Đây là một mâu thuẫn.
:::

::: solution exr:frai-not-pseudofinite
Câu nói rằng $<$ là một thứ tự tuyến tính và mỗi phần tử có một phần tử lớn hơn nó là đúng trong $\mathbb{Q}$. Một thứ tự tuyến tính hữu hạn có một phần tử lớn nhất, vì các cấu trúc khác rỗng. Vậy câu này không có mô hình hữu hạn, và $(\mathbb{Q}, <)$ không phải là giả hữu hạn.

Cho $\sigma$ là hội của các tiên đề của đại số Boole, của $0 \neq 1$, và của câu nói rằng bên dưới mỗi $x \neq 0$ có $y$ với $0 \neq y \neq x$ và $y \leq x$. Câu này đúng trong đại số không có nguyên tử. Một đại số Boole hữu hạn với $0 \neq 1$ có một nguyên tử: ta chọn một phần tử khác $0$ sao cho số phần tử khác $0$ bên dưới nó là nhỏ nhất. Vậy $\sigma$ không có mô hình hữu hạn.
:::

::: solution exr:frai-diameter
Không dùng logic. Cho $n \geq 2$. Nếu hai đỉnh khác nhau bất kỳ có một điểm kề chung, thì đồ thị liên thông và có đường kính nhiều nhất là $2$. Một đồ thị không có tính chất này không thỏa mãn tiên đề mở rộng với $k = 2$ và $l = 0$. Theo @lem:frai-count với $m = 2$, tỉ lệ các đồ thị ấy nhiều nhất là $f(n, 2)$, và giá trị này dần tới $0$.

Dùng logic. Cho $\sigma$ là câu $\forall x \, \forall y \, (x \neq y \to \exists z \, (E(x, z) \wedge E(z, y)))$. Câu này đúng trong $\mathfrak{R}$ theo tiên đề mở rộng với $k = 2$ và $l = 0$. Theo @thm:frai-zero-one, $\mu_n(\sigma) \to 1$. Mỗi đồ thị hữu hạn thỏa mãn $\sigma$ đều liên thông và có đường kính nhiều nhất là $2$.
:::

::: solution exr:frai-names
Một cấu trúc là một đồ thị trên $\{1, \dots, n\}$ với $a = 1$ và $b = 2$. Câu $E(a, b)$ đúng khi $\{1, 2\}$ là một cạnh, và điều này xảy ra ở đúng một nửa số đồ thị, với mỗi $n \geq 2$. Phép thay đổi cặp $\{1, 2\}$ đổi chỗ các đồ thị có cạnh này và các đồ thị không có cạnh này. Vậy tỉ lệ ấy là $1/2$ với mỗi $n \geq 2$.

Bước không còn dùng được là tính đầy đủ. Các tiên đề của đồ thị và các tiên đề mở rộng không nói gì về $a$ và $b$. Đồ thị ngẫu nhiên với tên cho hai đỉnh được nối với nhau và đồ thị ngẫu nhiên với tên cho hai đỉnh không được nối với nhau đều là mô hình. Vậy cả $E(a, b)$ lẫn $\neg E(a, b)$ đều không phải là hệ quả của các tiên đề này, và từ tính compact ta không được một tập hữu hạn tiên đề nào kéo theo câu này hay câu kia.
:::

::: solution exr:frai-aut-rationals
*Phần 1.* Cho $g \in L$ sao cho $g(x) = x$ với mọi $x < c$. Khi đó ta cũng có $g^{-1}(x) = x$ với mọi $x < c$, và nếu $g' \in L$ là ánh xạ đồng nhất bên dưới $c'$, thì $g g'$ là ánh xạ đồng nhất bên dưới $\min(c, c')$. Vậy $L$ là một nhóm con. Với $h \in G$ và $x < h(c)$, ta có $h^{-1}(x) < c$, nên $h g h^{-1}(x) = h(h^{-1}(x)) = x$. Vì $h(c)$ hữu tỉ, $h g h^{-1} \in L$, và $L$ là chuẩn tắc. Lập luận ấy cũng đúng cho $R$, và $B = L \cap R$ là chuẩn tắc vì là giao của các nhóm con chuẩn tắc.

Bây giờ ta dùng @prop:frai-extend-automorphism. Với $a = (0, 1, 2)$ và $b = (0, 1/2, 2)$, mệnh đề cho $g_B$ với $g_B(x) = x$ khi $x \leq 0$ và khi $x \geq 2$, và $g_B(1) = 1/2$. Vậy $g_B \in B$ và $B \neq \{1\}$. Với $a = (0, 1)$ và $b = (0, 2)$, mệnh đề cho $g_L$ với $g_L(x) = x$ khi $x \leq 0$ và $g_L(x) = x + 1$ khi $x \geq 1$, nên $g_L \in L \setminus R$. Với $a = (0, 1)$ và $b = (-1, 1)$, mệnh đề cho $g_R \in R \setminus L$. Phép tịnh tiến $x \mapsto x + 1$ không thuộc $L$ và cũng không thuộc $R$. Vậy $B \subsetneq L$, $B \subsetneq R$, $L \neq R$, và $L, R \neq G$.

*Phần 2.* Cho $g \in G$, và chọn một số hữu tỉ $d > \max(0, g(0))$. Định nghĩa $r$ bởi $r(x) = g(x)$ với $x \leq 0$, bởi $r(x) = g(0) + (d - g(0)) x / d$ với $0 \leq x \leq d$, và bởi $r(x) = x$ với $x \geq d$. Mảnh thứ nhất ánh xạ $(-\infty, 0] \cap \mathbb{Q}$ lên $(-\infty, g(0)] \cap \mathbb{Q}$, vì $g$ là một song ánh tăng. Như trong chứng minh của @prop:frai-extend-automorphism, mảnh thứ hai ánh xạ $[0, d] \cap \mathbb{Q}$ lên $[g(0), d] \cap \mathbb{Q}$, còn mảnh thứ ba là ánh xạ đồng nhất trên $[d, \infty) \cap \mathbb{Q}$. Vậy $r \in G$, và $r \in R$. Đặt $l = g r^{-1}$. Với $y \leq g(0)$, ta có $r^{-1}(y) = g^{-1}(y)$, nên $l(y) = y$. Do đó $l \in L$ và $g = l r$.
:::

::: solution exr:frai-metric
Một cấu trúc của lớp này là một tập hữu hạn với một hàm $d$ từ các cặp điểm khác nhau tới các số hữu tỉ dương, với $d(x, y) = d(y, x)$ và với bất đẳng thức tam giác. Một tập con của một không gian như vậy cũng là một không gian như vậy, nên tính chất di truyền đúng. Một cấu trúc trên $\{1, \dots, n\}$ được xác định bởi hữu hạn số hữu tỉ, nên có đếm được lớp đẳng cấu.

*Tính chất nhúng chung.* Cho $\mathfrak{B}_1$ và $\mathfrak{B}_2$ rời nhau, và cho $M$ là một số hữu tỉ không nhỏ hơn $1$ và không nhỏ hơn đường kính của cả hai. Đặt $d(b_1, b_2) = M$ với $b_1 \in B_1$ và $b_2 \in B_2$. Với một tam giác có $x, y \in B_1$ và $z \in B_2$, ta có $d(x, y) \leq M + M = d(x, z) + d(z, y)$ và $d(x, z) = M \leq d(x, y) + d(y, z)$. Các tam giác nằm trong một phần là các tam giác cũ.

*Tính chất hợp nhất.* Cho $A$ khác rỗng và $B_1 \cap B_2 = A$. Với $b_1 \in B_1 \setminus A$ và $b_2 \in B_2 \setminus A$, đặt $d(b_1, b_2) = \min_{a \in A} (d(b_1, a) + d(a, b_2))$. Đây là một số hữu tỉ dương. Trước hết, với mọi $x \in B_1$ và $y \in B_2$,
$$ d(x, y) = \min_{a \in A} \big( d(x, a) + d(a, y) \big) . \quad (\ast) $$
Với $x, y \notin A$, đây là định nghĩa. Nếu $x \in A$, thì số hạng ứng với $a = x$ cho $d(x, y)$, và mỗi số hạng đều không nhỏ hơn $d(x, y)$ theo bất đẳng thức tam giác trong $\mathfrak{B}_2$. Trường hợp $y \in A$ cũng như vậy.

Bây giờ cho $x, y, z \in C = B_1 \cup B_2$; ta chỉ ra rằng $d(x, z) \leq d(x, y) + d(y, z)$. Nếu cả ba điểm nằm trong một $B_i$, thì đây là bất đẳng thức cũ. Do sự đối xứng giữa $B_1$ và $B_2$, còn lại hai trường hợp.

1. Trường hợp $x, z \in B_1$ và $y \in B_2 \setminus A$. Chọn $a, a' \in A$ sao cho $(\ast)$ cho $d(x, y) = d(x, a) + d(a, y)$ và $d(y, z) = d(y, a') + d(a', z)$. Trong $\mathfrak{B}_2$, ta có $d(a, y) + d(y, a') \geq d(a, a')$. Vậy $d(x, y) + d(y, z) \geq d(x, a) + d(a, a') + d(a', z) \geq d(x, z)$ trong $\mathfrak{B}_1$.
2. Trường hợp $x \in B_1$ và $z \in B_2$. Nếu $y \in B_1$, chọn $a$ với $d(y, z) = d(y, a) + d(a, z)$. Khi đó $d(x, y) + d(y, z) \geq d(x, a) + d(a, z) \geq d(x, z)$ theo $(\ast)$. Nếu $y \in B_2$, lập luận cũng như vậy, với vai trò của $x$ và $z$ đổi cho nhau.

Vậy $C$ thuộc lớp này, và $C$ chứa $\mathfrak{B}_1$ và $\mathfrak{B}_2$ dưới dạng các cấu trúc con. Lớp này là một lớp Fraïssé. Ngôn ngữ của lớp này vô hạn, nên lý thuyết của Mục 9.5 không áp dụng được. Với mỗi cỡ, số tiên đề mở rộng sẽ không còn hữu hạn, và kiểu của hai điểm được xác định bởi một trong vô hạn khoảng cách.
:::

::: solution exr:frai-hrushovski
Nếu $G$ không có đỉnh nào, ta lấy $H = G$. Nếu không, $k \geq 1$, và mỗi $F_v$ có $k - \deg(v) \geq 1$ điểm, nên tập này khác rỗng. Mỗi $c(v)$ có $\deg(v) + (k - \deg(v)) = k$ phần tử.

*Bước 2.* Cho $v \neq w$. Các tập $F_v$ và $F_w$ rời nhau và không chứa cạnh nào, nên $c(v) \cap c(w)$ gồm các cạnh vừa tại $v$ vừa tại $w$. Giao này là $\{vw\}$ nếu $v$ và $w$ được nối với nhau, và rỗng nếu không. Nói riêng, $F_v \subseteq c(v) \setminus c(w)$, nên $c(v) \neq c(w)$ và $c$ là đơn ánh. Hơn nữa, $c(v)$ và $c(w)$ có giao khác rỗng khi và chỉ khi $v$ và $w$ được nối với nhau, nên $c$ là một đẳng cấu lên một đồ thị con cảm sinh của $H$. Đồ thị $H$ hữu hạn, vì $\Omega$ hữu hạn.

*Bước 3.* Cho $p$ là một đẳng cấu từ đồ thị con cảm sinh trên $A$ lên đồ thị con cảm sinh trên $B = p(A)$. Cho $E_A$ và $E_B$ lần lượt là tập các cạnh bên trong $A$ và bên trong $B$. Với $v \in A$, đặt $R_v = c(v) \setminus E_A$; tập này gồm các cạnh từ $v$ tới các đỉnh nằm ngoài $A$, và các điểm của $F_v$. Với $w \in B$, đặt $R'_w = c(w) \setminus E_B$. Vì $p$ là một đẳng cấu, số điểm kề của $v$ trong $A$ bằng số điểm kề của $p(v)$ trong $B$, nên $|R_v| = |R'_{p(v)}|$.

Các tập $R_v$ với $v \in A$ đôi một rời nhau: một cạnh thuộc $R_v \cap R_{v'}$ sẽ là cạnh $v v'$, và cạnh này thuộc $E_A$. Các tập $R'_w$ cũng vậy. Định nghĩa $\pi_0$ trên $E_A$ bởi $\pi_0(v u) = p(v) p(u)$; đây là một song ánh lên $E_B$, vì $p$ là một đẳng cấu. Trên mỗi $R_v$, cho $\pi_0$ là một song ánh bất kỳ lên $R'_{p(v)}$. Khi đó $\pi_0$ là một song ánh từ $D = E_A \cup \bigcup_v R_v$ lên $D' = E_B \cup \bigcup_w R'_w$. Các tập $\Omega \setminus D$ và $\Omega \setminus D'$ có cùng cỡ, nên $\pi_0$ mở rộng được thành một hoán vị $\pi$ của $\Omega$. Với $v \in A$,
$$ \pi(c(v)) = \pi_0(\text{các cạnh thuộc } E_A \text{ tại } v) \cup \pi_0(R_v) = (\text{các cạnh thuộc } E_B \text{ tại } p(v)) \cup R'_{p(v)} = c(p(v)) . $$

Đặt $\alpha(S) = \pi(S)$ với mỗi tập con $S$ có $k$ phần tử của $\Omega$. Đây là một song ánh của tập đỉnh của $H$, và $S \cap T \neq \emptyset$ khi và chỉ khi $\pi(S) \cap \pi(T) \neq \emptyset$. Vậy $\alpha$ là một tự đẳng cấu của $H$, và $\alpha(c(v)) = c(p(v))$ với mỗi $v \in A$. Ta đồng nhất $G$ với ảnh $c(G)$ của nó; khi đó $\alpha$ mở rộng $p$.
:::

::: solution exr:frai-directed
*Phần 1.* Mỗi cặp đỉnh khác nhau của $F_n$ có đúng một cung, nên $F_n$ là một giải đấu. Cho $a < b < c$. Cung giữa $a$ và $c$ đi lên, tức là $a \to c$, trừ khi $c = a + 1$ hoặc $\{a, c\} = \{0, n - 1\}$. Ta tìm các tam giác vòng $\{a, b, c\}$.

1. Nếu $b = a + 1$ và $c = a + 2$, thì các cung là $b \to a$, $c \to b$ và $a \to c$. Đây là một tam giác vòng.
2. Nếu $b = a + 1$ và $c > a + 2$, thì $b \to a$ và $b \to c$. Đây không phải là một tam giác vòng.
3. Nếu $b > a + 1$ và $c = b + 1$, thì $c \to b$, và $a \to b$. Đây không phải là một tam giác vòng.
4. Nếu $b > a + 1$ và $c > b + 1$, thì $a \to b$ và $b \to c$. Tam giác này là một tam giác vòng khi và chỉ khi $c \to a$, tức là khi $a = 0$ và $c = n - 1$.

Vậy các tam giác vòng là các tập $\{i, i + 1, i + 2\}$ với $0 \leq i \leq n - 3$ và các tập $\{0, b, n - 1\}$ với $2 \leq b \leq n - 3$. Các đỉnh $0$ và $n - 1$ nằm trong $1 + (n - 4) = n - 3$ tam giác vòng. Các đỉnh $1$ và $n - 2$ nằm trong $2$ tam giác vòng. Mỗi đỉnh $b$ khác nằm trong ba tam giác loại thứ nhất và một tam giác loại thứ hai, tức là trong $4$ tam giác vòng.

Cho $f \colon F_n \to F_m$ là một phép nhúng với $8 \leq n < m$. Phép nhúng này chuyển các tam giác vòng thành các tam giác vòng, một cách đơn ánh, nên số tam giác vòng chứa $f(v)$ không ít hơn số tam giác vòng chứa $v$. Hai đầu mút của $F_n$ nằm trong $n - 3 \geq 5$ tam giác vòng, còn trong $F_m$ chỉ có hai đầu mút nằm trong nhiều hơn $4$ tam giác vòng. Vậy $\{f(0), f(n - 1)\} = \{0, m - 1\}$. Vì $n - 1 \to 0$, và trong $F_m$ cung tương ứng là $m - 1 \to 0$, ta được $f(0) = 0$ và $f(n - 1) = m - 1$.

Trong $F_m$, các đỉnh $x$ với $x \to i$ là: với $i = 0$, các đỉnh $1$ và $m - 1$; với $1 \leq i \leq m - 2$, các đỉnh $x < i - 1$ và đỉnh $x = i + 1$. Trong $F_n$ có $1 \to 0$, nên $f(1) \to 0$, và $f(1) \neq m - 1$. Vậy $f(1) = 1$. Giả sử $f(j) = j$ với mọi $j \leq i$, trong đó $1 \leq i \leq n - 3$. Trong $F_n$ có $i + 1 \to i$, nên $f(i + 1) \to i$ trong $F_m$. Các đỉnh $x < i - 1$ đã là ảnh của các đỉnh khác, và $m - 1$ cũng vậy. Vậy $f(i + 1) = i + 1$. Theo quy nạp, $f(n - 2) = n - 2$. Nhưng $n - 1 \to n - 2$ trong $F_n$, còn trong $F_m$ cung giữa $n - 2$ và $m - 1$ đi lên, vì $n - 2 < m - 2$. Điều này mâu thuẫn với việc $f$ là một phép nhúng.

*Phần 2.* Một cấu trúc con của một đồ thị định hướng là một đồ thị định hướng, và nếu $F_n$ nhúng được vào một cấu trúc con, thì $F_n$ nhúng được vào cả cấu trúc. Vậy $\mathcal{K}_S$ có tính chất di truyền. Ngôn ngữ hữu hạn, nên có đếm được lớp đẳng cấu. Cho $\mathfrak{A} \subseteq \mathfrak{B}_1, \mathfrak{B}_2$ thuộc $\mathcal{K}_S$ với $B_1 \cap B_2 = A$, và cho $\mathfrak{C}$ là cấu trúc hợp nhất tự do: các cung của $\mathfrak{C}$ là các cung của $\mathfrak{B}_1$ và của $\mathfrak{B}_2$. Đây là một đồ thị định hướng. Giả sử $F_n$ với $n \in S$ nhúng được vào $\mathfrak{C}$, với ảnh $T$. Giữa hai đỉnh bất kỳ của $T$ có một cung, và không cung nào nối $B_1 \setminus A$ với $B_2 \setminus A$. Vậy $T \subseteq B_1$ hoặc $T \subseteq B_2$, và điều này không thể xảy ra. Vậy $\mathfrak{C} \in \mathcal{K}_S$. Với $A$ rỗng, lập luận này cho tính chất nhúng chung.

*Phần 3.* Cho $\mathfrak{M}_S$ là giới hạn của $\mathcal{K}_S$; giới hạn này siêu thuần nhất và có tuổi $\mathcal{K}_S$. Cho $S \neq S'$, chẳng hạn $n \in S \setminus S'$. Khi đó $F_n \notin \mathcal{K}_S$. Mặt khác, $F_n \in \mathcal{K}_{S'}$: một phép nhúng của $F_m$ vào $F_n$ với $m \in S'$ đòi hỏi $m \leq n$, và $m \neq n$, nên $m < n$, và phần 1 loại trừ trường hợp này. Vậy hai tuổi khác nhau và $\mathfrak{M}_S \not\cong \mathfrak{M}_{S'}$. Có $2^{\aleph_0}$ tập $S$. Có nhiều nhất $2^{\aleph_0}$ đồ thị định hướng trên $\mathbb{N}$, vì mỗi đồ thị như vậy là một tập con của $\mathbb{N}^2$. Vậy có đúng $2^{\aleph_0}$ đồ thị định hướng đếm được siêu thuần nhất, sai khác một đẳng cấu.
:::

::: solution exr:frai-paley-three
Các lũy thừa của số nguyên tố $q < 50$ với $q \equiv 1 \pmod{4}$ là $5, 9, 13, 17, 25, 29, 37, 41, 49$. Chương trình tìm thấy tính chất mở rộng cho $3$ trong $P_{29}$, $P_{37}$, $P_{41}$ và $P_{49}$, và không tìm thấy tính chất này trong các đồ thị nhỏ hơn. Vậy $P_{29}$ là đồ thị nhỏ nhất. Cận cho $f(29, 3) = \binom{29}{3} \cdot 8 \cdot (7/8)^{26} \approx 908$, và giá trị này lớn hơn $1$ rất nhiều. Phép đếm không nói gì về $29$ đỉnh; nó chỉ cho các đồ thị có tính chất này từ $111$ đỉnh trở lên. Đồ thị Paley nhỏ hơn nhiều so với cỡ mà phép đếm cần.
:::
