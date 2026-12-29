---
title: "Tập độc lập và cơ sở"
source: content/D13-posets-lattices-matroids/08-matroid-axioms/02-mtd-independence.md
source_hash: "ea02cb4c"
translator: agent
reviewed_by: ""
---

Mục này biến ba luật của @sec:mtd-opening thành một định nghĩa. Mục này chứng minh rằng các vectơ và các cạnh của một đồ thị tuân theo ba luật đó, và chứng minh hệ quả đầu tiên: mọi cơ sở của một matroid có cùng kích thước, và hai cơ sở có thể trao đổi phần tử với nhau.

Trong chương này mọi matroid đều hữu hạn. Với một tập $A$ và một phần tử $e$, ta viết $A \cup \{e\}$ và $A \setminus \{e\}$, và $\lvert A \rvert$ là số phần tử của $A$.

## Định nghĩa

Nơi định nghĩa từ matroid là Mục 7.5 của D12. Ở đây ta nêu lại định nghĩa, ở dạng mà chương này dùng.

::: definition def:mtd-matroid (Matroid) {lean="none: Mathlib has the structure `Matroid` and the constructor `IndepMatroid.ofFinset`; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Một matroid $M$ là một cặp $(E, \mathcal{I})$ gồm một tập hữu hạn $E$ và một họ $\mathcal{I}$ các tập con của $E$ thỏa ba luật:

1. (I1) $\emptyset \in \mathcal{I}$;
2. (I2) nếu $J \in \mathcal{I}$ và $I \subseteq J$, thì $I \in \mathcal{I}$;
3. (I3) nếu $I, J \in \mathcal{I}$ và $\lvert I \rvert < \lvert J \rvert$, thì có một $e \in J \setminus I$ sao cho $I \cup \{e\} \in \mathcal{I}$.

Tập $E$ là *tập nền* của $M$. Các phần tử của $\mathcal{I}$ là các *tập độc lập*, và các tập con khác của $E$ là các *tập phụ thuộc*. Một tập độc lập tối đại, tức là một tập độc lập không nằm trong tập độc lập nào lớn hơn, là một *cơ sở* của $M$.
:::

Luật (I3) là *luật bổ sung*. Hai matroid $(E, \mathcal{I})$ và $(E', \mathcal{I}')$ là *đẳng cấu* nếu có một song ánh $\sigma : E \to E'$ biến $\mathcal{I}$ thành $\mathcal{I}'$. Trong @sec:mtd-opening, các vectơ và các cạnh cho hai matroid đẳng cấu, với song ánh giữ nguyên tên.

Mỗi tập $E$ có hai matroid không cần thêm dữ liệu nào; với $E = \emptyset$ hai matroid này trùng nhau. Trong *matroid tự do*, mọi tập con đều độc lập, và $E$ là cơ sở duy nhất. Trong *matroid tầm thường*, chỉ $\emptyset$ là độc lập, và $\emptyset$ là cơ sở duy nhất. Cả hai đều tuân theo ba luật: (I3) đúng trong matroid tầm thường vì không có hai tập độc lập nào có kích thước khác nhau.

## Vectơ

Các vectơ có thể lặp lại trong một danh sách, và một danh sách có một vectơ lặp lại là phụ thuộc. Vì vậy ta để một ánh xạ chọn các vectơ.

::: proposition prop:mtd-vectors (Matroid vectơ) {lean="none: Mathlib has no matroid of a family of vectors at commit fc4f59e577f; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Cho $\mathbb{K}$ là một trường, $V$ là một không gian vectơ trên $\mathbb{K}$, và $\varphi : E \to V$ là một ánh xạ trên một tập hữu hạn $E$. Gọi $A \subseteq E$ là độc lập nếu các vectơ $\varphi(e)$ với $e \in A$ đôi một khác nhau và độc lập tuyến tính. Các tập này là các tập độc lập của một matroid $M[\varphi]$ trên $E$.
:::

::: proof
Họ rỗng các vectơ là độc lập, nên (I1) đúng. Một họ con của một họ độc lập là độc lập, nên (I2) đúng. Với (I3), cho $I$ và $J$ độc lập với $\lvert I \rvert < \lvert J \rvert$. Giả sử không có $e \in J \setminus I$ nào làm cho $I \cup \{e\}$ độc lập. Gọi $W$ là [[span|bao tuyến tính]] của các vectơ $\varphi(i)$ với $i \in I$. Ta chỉ ra rằng $\varphi(e) \in W$ với mọi $e \in J$. Với $e \in I$, điều này rõ ràng. Cho $e \in J \setminus I$. Nếu $\varphi(e) = \varphi(i)$ với một $i \in I$ nào đó, thì $\varphi(e) \in W$. Nếu không, các vectơ của $I \cup \{e\}$ đôi một khác nhau và phụ thuộc. Khi đó vectơ $\varphi(e)$ nằm trong $W$, vì nếu không thì @prop:add-vector sẽ làm cho các vectơ của $I \cup \{e\}$ độc lập. Vậy $\lvert J \rvert$ vectơ độc lập $\varphi(e)$ với $e \in J$ nằm trong bao tuyến tính của $\lvert I \rvert$ vectơ $\varphi(i)$ với $i \in I$. Bổ đề trao đổi (@thm:exchange) cho $\lvert J \rvert \le \lvert I \rvert$, mâu thuẫn.
:::

Chứng minh chỉ dùng các quy tắc của một trường, nên nó đúng trên $\mathbb{Q}$, trên $\mathbb{R}$ và trên mọi trường hữu hạn $\mathbb{F}_p$. Thường gặp nhất là trường hợp $\varphi$ cho $e$ tương ứng với cột $e$ của một ma trận $A$ có $m$ hàng trên $\mathbb{K}$. Khi đó ta viết $M[A]$ cho matroid các cột của $A$. Một matroid đẳng cấu với một $M[A]$ nào đó trên $\mathbb{K}$ là *biểu diễn được trên* $\mathbb{K}$. Cùng một matroid có thể đến từ những vectơ khác nhau. Matroid của @eq:mtd-five-vectors cũng là matroid của năm cột $u_j - u_i$ của đồ thị trong @sec:mtd-opening.

## Đồ thị

Bây giờ cho $G$ là một đồ thị với một tập hữu hạn $V$ các đỉnh và một tập hữu hạn $E$ các cạnh, trong đó cho phép khuyên và cạnh song song: $G$ là một [[multigraph|đa đồ thị]]. Nhắc lại từ D1 rằng trong một đa đồ thị, một khuyên là một [[graph-cycle|chu trình]] độ dài 1, và hai cạnh song song tạo thành một chu trình độ dài 2 (@def:cycle và nhận xét sau nó). Một tập cạnh là một *rừng* nếu nó không chứa chu trình nào theo nghĩa này. Vậy một rừng không có khuyên và không có hai cạnh song song.

Để nối các cạnh với các vectơ, ta cho mỗi cạnh $e$ một thứ tự của hai đầu mút, chẳng hạn từ $v$ đến $w$, và đặt
$$ x_e = u_w - u_v \in \mathbb{K}^V , $$ {#eq:mtd-edge-vector}
trong đó $u_v$ là vectơ đơn vị của đỉnh $v$. Một khuyên có $v = w$ và $x_e = 0$. Các vectơ $x_e$ là các cột của một [[incidence-matrix|ma trận liên thuộc]] có hướng của $G$.

::: proposition prop:mtd-graphs (Matroid chu trình) {lean="none: Mathlib has no matroid of a graph at commit fc4f59e577f; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Cho $G$ là một đa đồ thị với tập cạnh $E$, và $\mathbb{K}$ là một trường. Một tập $A \subseteq E$ là một rừng khi và chỉ khi các vectơ $x_e$ của @eq:mtd-edge-vector với $e \in A$ đôi một khác nhau và độc lập tuyến tính trên $\mathbb{K}$. Vậy các rừng của $G$ là các tập độc lập của một matroid trên $E$. Matroid này là *matroid chu trình* $M(G)$. Nó không phụ thuộc vào thứ tự các đầu mút của các cạnh, cũng không phụ thuộc vào trường.
:::

::: proof
Trước hết cho $A$ chứa một chu trình $v_0, e_1, v_1, \dots, e_k, v_k = v_0$ với $k \ge 1$ cạnh khác nhau. Đặt $\varepsilon_i = 1$ nếu $e_i$ đi từ $v_{i-1}$ đến $v_i$ theo thứ tự đã chọn, và $\varepsilon_i = -1$ nếu không. Khi đó $\varepsilon_i x_{e_i} = u_{v_i} - u_{v_{i-1}}$, và
$$ \sum_{i=1}^{k} \varepsilon_i x_{e_i} = \sum_{i=1}^{k} \left( u_{v_i} - u_{v_{i-1}} \right) = u_{v_k} - u_{v_0} = 0 . $$
Đây là một hệ thức với các hệ số khác không, nên các vectơ của $A$ không độc lập. (Với $k = 1$, hệ thức nói rằng một khuyên có $x_e = 0$. Với $k = 2$, hai vectơ bằng nhau hoặc đối nhau.)

Tiếp theo cho các vectơ của $A$ phụ thuộc: hoặc có hai vectơ bằng nhau, hoặc có các hệ số $c_e$, không đồng thời bằng không, sao cho $\sum_{e \in A} c_e x_e = 0$. Hai vectơ bằng nhau cho một hệ thức $x_e - x_f = 0$, nên trong cả hai trường hợp ta có một hệ thức như vậy. Gọi $S$ là tập các cạnh có $c_e \neq 0$. Nếu $S$ chứa một khuyên, thì $A$ chứa một chu trình. Nếu không, xét tọa độ của một đỉnh $v$ trong hệ thức. Tọa độ đó là tổng các số $\pm c_e$ trên các cạnh $e \in S$ có một đầu mút tại $v$, và nó bằng không. Một tổng chỉ có một số hạng khác không thì không bằng không. Vậy mỗi đỉnh là đầu mút của một cạnh của $S$ thì là đầu mút của ít nhất hai cạnh của $S$. Lấy một đường đi $v_0, e_1, v_1, \dots, e_k, v_k$ có các cạnh trong $S$, các đỉnh khác nhau, và số cạnh $k \ge 1$ lớn nhất. Đỉnh $v_k$ là đầu mút của một cạnh $f \in S$ với $f \neq e_k$. Gọi $w$ là đầu mút kia của $f$. Nếu $w$ không nằm trên đường đi, thì đường đi sẽ dài thêm được với $f$. Vậy $w = v_i$ với $i < k$, và $v_i, e_{i+1}, \dots, e_k, v_k, f, v_i$ là một chu trình trong $S$ có độ dài $k - i + 1 \ge 2$. Trong cả hai trường hợp, $A$ chứa một chu trình.

Vậy các rừng chính là các tập độc lập của matroid vectơ $M[x]$ của @prop:mtd-vectors, và chúng tạo thành một matroid. Cách mô tả bằng rừng không dùng thứ tự các đầu mút, cũng không dùng trường.
:::

Chứng minh cũng cho một lý do trực tiếp cho (I3), không cần vectơ. Theo @prop:tree-forest-edges, một rừng có $m$ cạnh trên $n$ đỉnh của $G$ có $n - m$ thành phần. Nếu $\lvert I \rvert < \lvert J \rvert$ với hai rừng $I$ và $J$, thì $I$ có nhiều thành phần hơn $J$. Giả sử không có cạnh nào của $J$ nối hai thành phần của $I$. Khi đó mỗi thành phần của $J$ nằm trong một thành phần của $I$, và số thành phần của $I$ nhiều nhất bằng số thành phần của $J$, điều này sai. Vậy có một cạnh $e \in J$ nối hai thành phần của $I$. Cạnh này không thuộc $I$, và $I \cup \{e\}$ là một rừng.

Các cơ sở của $M(G)$ là các rừng tối đại. Nếu $G$ liên thông, chúng là các [[spanning-tree|cây khung]] của $G$ (@def:spanning-tree). Trong trường hợp tổng quát, một cơ sở là một cây khung trong mỗi [[connected-component|thành phần]] của $G$.

::: example ex:mtd-matchings-not (Một họ không phải là matroid)
Không phải mọi họ tuân theo (I1) và (I2) đều là matroid. Cho $G$ là đường đi có bốn đỉnh $1, 2, 3, 4$ và các cạnh $y = 12$, $x = 23$, $z = 34$. Một [[matching|cặp ghép]] là một tập cạnh không có đầu mút chung, và các cặp ghép của $G$ là năm tập của @eq:mtd-bad-list. Chúng chứa $\emptyset$, và một tập con của một cặp ghép là một cặp ghép. Nhưng (I3) không đúng với $I = \{x\}$ và $J = \{y, z\}$: cạnh $y$ có chung đầu mút $2$ với $x$, và $z$ có chung đầu mút $3$ với $x$. Vậy nói chung các cặp ghép của một đồ thị không tạo thành một matroid. Các tập *đỉnh* mà một cặp ghép phủ thì tạo thành một matroid, như @sec:mtd-transversals và @exr:mtd-matching-matroid chỉ ra.
:::

## Cơ sở và phép trao đổi

::: proposition prop:mtd-bases (Cơ sở) {lean="none: Mathlib has `Matroid.IsBase.exchange` and `Matroid.IsBase.ncard_eq_ncard_of_isBase`; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Cho $M$ là một matroid trên $E$, và $B_1$, $B_2$ là các cơ sở của $M$.

1. $\lvert B_1 \rvert = \lvert B_2 \rvert$. Mỗi tập độc lập nằm trong một cơ sở, nên nó có nhiều nhất $\lvert B_1 \rvert$ phần tử, và một tập độc lập có $\lvert B_1 \rvert$ phần tử là một cơ sở.
2. Với mỗi $e \in B_1 \setminus B_2$, có một $f \in B_2 \setminus B_1$ làm cho $(B_1 \setminus \{e\}) \cup \{f\}$ là một cơ sở.
3. Với mỗi $e \in B_1 \setminus B_2$, có một $f \in B_2 \setminus B_1$ làm cho $(B_2 \setminus \{f\}) \cup \{e\}$ là một cơ sở.
:::

::: proof
Phần 1. Nếu $\lvert B_1 \rvert < \lvert B_2 \rvert$, thì (I3) cho một $e \in B_2 \setminus B_1$ với $B_1 \cup \{e\}$ độc lập, và $B_1$ không tối đại. Vậy $\lvert B_1 \rvert \ge \lvert B_2 \rvert$, và do tính đối xứng, hai kích thước bằng nhau; gọi kích thước đó là $r$. Một tập độc lập $I$ không phải là cơ sở thì nằm trong một tập độc lập lớn hơn. Vì $E$ hữu hạn, sau hữu hạn bước ta đến một cơ sở chứa $I$. Vậy $\lvert I \rvert \le r$. Nếu $\lvert I \rvert = r$, thì cơ sở chứa $I$ cũng có $r$ phần tử, và cơ sở đó là $I$.

Phần 2. Tập $B_1 \setminus \{e\}$ độc lập theo (I2) và có $r - 1 < \lvert B_2 \rvert$ phần tử. Theo (I3), có một $f \in B_2 \setminus (B_1 \setminus \{e\})$ làm cho $(B_1 \setminus \{e\}) \cup \{f\}$ độc lập. Vì $e \notin B_2$, ta có $f \neq e$, nên $f \in B_2 \setminus B_1$. Tập mới độc lập và có $r$ phần tử, nên nó là một cơ sở theo phần 1.

Phần 3. Bắt đầu với $I_0 = (B_1 \cap B_2) \cup \{e\}$, tập này độc lập vì là tập con của $B_1$. Chừng nào $\lvert I_j \rvert < r = \lvert B_2 \rvert$, (I3) cho một phần tử của $B_2 \setminus I_j$ mà ta thêm vào để được $I_{j+1}$. Ta dừng với một tập độc lập $I$ có $r$ phần tử và $(B_1 \cap B_2) \cup \{e\} \subseteq I \subseteq B_2 \cup \{e\}$. Theo phần 1, nó là một cơ sở. Tập $B_2 \cup \{e\}$ có $r + 1$ phần tử, nên $I = (B_2 \cup \{e\}) \setminus \{f\}$ với một phần tử $f$. Ở đây $f \neq e$ vì $e \in I$, và $f \notin B_1 \cap B_2$ vì $B_1 \cap B_2 \subseteq I$. Vậy $f \in B_2 \setminus B_1$, và $I = (B_2 \setminus \{f\}) \cup \{e\}$.
:::

Kích thước chung của các cơ sở là *hạng* $r(M)$ của $M$. Với một matroid vectơ, hạng là số chiều của bao tuyến tính của mọi vectơ. Với một matroid chu trình, hạng là $n - c$, trong đó $n$ là số đỉnh và $c$ là số thành phần của $G$ (@prop:tree-forest-edges).

Phần 2 nói: bỏ $e$ khỏi $B_1$ và sửa lại bằng một phần tử của $B_2$. Phần 3 nói: đưa $e$ vào $B_2$ và sửa lại bằng cách bỏ một phần tử của $B_2$. Với các cây khung, phần 2 là bước trong D1 mà ở đó một cây mất một cạnh, tách thành hai phần, và một cạnh của cây kia nối hai phần đó lại. Phần 3 là bước mà ở đó một cạnh khép một chu trình với một cây (@prop:tree-exchange), và một cạnh của chu trình đó bị bỏ đi. @fig:mtd-exchange cho thấy cả hai bước với cùng một cặp $e$, $f$. Chứng minh của hai phần có thể cho những phần tử $f$ khác nhau. @exr:mtd-symmetric-exchange chỉ ra rằng luôn có một $f$ dùng được cho cả hai phần cùng lúc.

::: figure fig:mtd-exchange {fig=d13-mtd-exchange width=0.95}
Phép trao đổi trong hai cây khung của một đồ thị lưới có sáu đỉnh và bảy cạnh. Ô thứ nhất: cây $B_1$ (nét đậm) và cạnh $e \in B_1 \setminus B_2$. Ô thứ hai: cây $B_2$ (nét đậm) và cạnh $f \in B_2 \setminus B_1$. Ô thứ ba: $(B_1 \setminus \{e\}) \cup \{f\}$; bỏ $e$ cắt $B_1$ thành hai phần, và $f$ nối hai phần đó. Ô thứ tư: $(B_2 \setminus \{f\}) \cup \{e\}$; cạnh $e$ khép một chu trình với $B_2$, và $f$ nằm trên chu trình đó. Cả hai tập mới đều là cây khung.
:::

Một matroid được xác định bởi các cơ sở của nó: các tập độc lập là các tập con của các cơ sở. Ngược lại, một họ khác rỗng $\mathcal{B}$ các tập con của $E$ mà trong đó phần 2 đúng là họ các cơ sở của một matroid trên $E$. Ta chỉ dùng chiều đã chứng minh ở trên. Chiều ngược lại được chứng minh trong sách của Oxley [@oxley2011, Chapter 1], và cuốn sách này không chứng minh nó.

::: check chk:mtd-independence

1. Liệt kê các cơ sở của matroid của @sec:mtd-opening, và kiểm tra phần 3 của @prop:mtd-bases với $B_1 = abd$, $B_2 = bce$ và $e = a$.
2. Đồ thị có hai đỉnh và ba cạnh song song $p, q, s$ có những rừng nào? Mô tả matroid chu trình của nó.
3. Các cột của ma trận có các hàng $(1, 0, 1, 1)$ và $(0, 1, 1, 3)$ trên $\mathbb{F}_2$ và trên $\mathbb{Q}$ cho hai matroid trên bốn phần tử. Hai matroid đó có giống nhau không?
:::
