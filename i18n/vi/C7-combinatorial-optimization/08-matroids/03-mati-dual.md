---
title: "Matroid đối ngẫu và minor"
source: content/C7-combinatorial-optimization/08-matroids/03-mati-dual.md
source_hash: "24eff522"
translator: agent
reviewed_by: ""
---

Đồ thị đầy đủ $K_4$ có sáu cạnh, và một cây khung có ba cạnh. Vậy phần bù của một cây khung cũng có ba cạnh. Lấy đường đi $12, 23, 34$. Phần bù $13, 14, 24$ của nó là đường đi $3, 1, 4, 2$, nên đó lại là một cây khung. Bây giờ lấy hình sao $12, 13, 14$. Phần bù $23, 24, 34$ của nó là một tam giác. Có 20 tập gồm ba cạnh. Bốn tập trong số đó là tam giác, và 16 tập còn lại là cây khung. Vậy các phần bù của các cây khung là mọi tập gồm ba cạnh, trừ bốn hình sao.

Các phần bù này là các cơ sở của một matroid. Đó là một sự kiện tổng quát, và nó cho mỗi matroid một matroid đi kèm.

## Matroid đối ngẫu

::: theorem thm:mati-dual (Matroid đối ngẫu) {lean="none: Mathlib có matroid đối ngẫu dưới tên Matroid.dual, với phép toán M✶"}
Cho $M$ là một matroid trên $E$ với hàm hạng $r$. Các tập $E \setminus B$, trong đó $B$ là một cơ sở của $M$, là các cơ sở của một matroid $M^*$ trên $E$. Nó được gọi là **matroid đối ngẫu** của $M$. Hàm hạng của nó là
$$ r^*(S) = \lvert S \rvert + r(E \setminus S) - r(E) , $$ {#eq:mati-dual-rank}
và $(M^*)^* = M$.
:::

::: proof
Ta gọi $I \subseteq E$ là *đối độc lập* (co-independent) nếu $E \setminus I$ chứa một cơ sở của $M$. Ta chứng minh ba tiên đề cho các tập này. Tập rỗng đối độc lập, và mỗi tập con của một tập đối độc lập cũng vậy.

Với tiên đề trao đổi, gọi $I$ và $J$ là hai tập đối độc lập với $\lvert I \rvert < \lvert J \rvert$. Gọi $B'$ là một cơ sở trong $E \setminus J$. Tập $B' \setminus I$ độc lập. Vì $E \setminus I$ chứa một cơ sở, ta có thể mở rộng $B' \setminus I$ bên trong $E \setminus I$ thành một cơ sở $B$. Giả sử $J \setminus I \subseteq B$. Các tập $J \setminus I$ và $B' \setminus I$ rời nhau, và $B' \cap I \subseteq I \setminus J$. Vậy
$$ \lvert B \rvert \ge \lvert J \setminus I \rvert + \lvert B' \setminus I \rvert \ge \lvert J \setminus I \rvert + \lvert B' \rvert - \lvert I \setminus J \rvert > \lvert B' \rvert , $$
và điều này không thể xảy ra với hai cơ sở. Vậy có một phần tử $e \in J \setminus I$ với $e \notin B$. Khi đó $B \subseteq E \setminus (I + e)$, và $I + e$ đối độc lập.

Vậy các tập đối độc lập tạo thành một matroid $M^*$. Một tập đối độc lập khi và chỉ khi nó nằm trong một tập $E \setminus B$ nào đó, và mọi tập $E \setminus B$ có cùng kích thước. Vậy chúng là các cơ sở của $M^*$. Lấy phần bù hai lần, ta lại được các cơ sở của $M$.

Để tính hạng, lấy $S \subseteq E$. Các tập con đối độc lập lớn nhất của $S$ là các tập $S \setminus B$ có $\lvert S \cap B \rvert$ nhỏ nhất có thể. Ta có $\lvert S \cap B \rvert = r(E) - \lvert B \setminus S \rvert$, và $\lvert B \setminus S \rvert \le r(E \setminus S)$. Dấu bằng có thể xảy ra: hãy mở rộng một tập con độc lập tối đại của $E \setminus S$ thành một cơ sở. Vậy giá trị nhỏ nhất của $\lvert S \cap B \rvert$ là $r(E) - r(E \setminus S)$, và từ đó có @eq:mati-dual-rank.
:::

::: example ex:mati-k4-dual (Một matroid là đối ngẫu của chính nó)
Đặt cho mỗi cạnh của $K_4$ tên của cạnh đối diện: $12$ và $34$ đổi chỗ cho nhau, $13$ và $24$ cũng vậy, và $14$ và $23$ cũng vậy. Hình sao $12, 13, 14$ trở thành $34, 24, 23$, và đây là một tam giác. Các cơ sở của matroid đối ngẫu là mọi tập gồm ba cạnh, trừ các hình sao. Với các tên mới, đó là mọi tập gồm ba cạnh, trừ các tam giác. Vậy $M(K_4)^*$ là $M(K_4)$ với các tên khác cho các phần tử.

Hãy kiểm tra công thức của hạng với hình sao $S = \{12, 13, 14\}$. Phần còn lại là một tam giác có hạng 2, nên $r^*(S) = 3 + 2 - 3 = 2$. Hình sao là một mạch của matroid đối ngẫu.
:::

Một phần tử không nằm trong cơ sở nào là một phần tử khuyên. Một phần tử nằm trong *mỗi* cơ sở là một phần tử khuyên của $M^*$, và ta gọi nó là một [phần tử đối khuyên]{.idx} (coloop). Trong một đồ thị, các phần tử đối khuyên là các cầu. Các mạch của $M^*$ là các tập có phần tử chung với mỗi cơ sở của $M$ và không có tập con thực sự nào như vậy. Trong một đồ thị liên thông, đó là các tập cạnh tối tiểu mà khi bỏ đi thì đồ thị không còn liên thông, như hình sao ở trên.

## Đồ thị phẳng đã vẽ

Với một đồ thị phẳng đã vẽ, ta có thể vẽ được matroid đi kèm này. Nhắc lại đồ thị đối ngẫu $G^*$ của một đồ thị phẳng đã vẽ, liên thông $G$ (@def:kur-dual): nó có một đỉnh trong mỗi mặt của $G$, và ứng với mỗi cạnh $e$ của $G$, nó có một cạnh $e^*$ cắt ngang $e$. @fig:mati-dual cho thấy một ví dụ.

::: figure fig:mati-dual {fig=c7-mati-dual width=0.75}
Một đồ thị phẳng đã vẽ (nét liền, đỉnh tròn) và đồ thị đối ngẫu của nó (nét đứt, đỉnh vuông, một trong các đỉnh này ở bên ngoài). Các cạnh nét liền đậm là một cây khung $T$. Các cạnh nét đứt đậm cắt ngang các cạnh không thuộc $T$, và chúng tạo thành một cây khung của đồ thị đối ngẫu.
:::

Đồ thị này có 5 đỉnh, 7 cạnh và 4 mặt. Cây khung có 4 cạnh, và 3 cạnh còn lại bị một cây khung của đồ thị đối ngẫu cắt ngang. Không mặt nào bị tách rời, vì $T$ không có chu trình nào có thể bao quanh nó.

::: proposition prop:mati-planar-dual (Đối ngẫu của một đồ thị phẳng đã vẽ) {lean="none: cần các mặt của hình vẽ phẳng, mà Mathlib không có"}
Cho $G$ là một đồ thị phẳng đã vẽ, liên thông, với đồ thị đối ngẫu $G^*$. Một tập cạnh $T$ là một cây khung của $G$ khi và chỉ khi các cạnh $e^*$ với $e \notin T$ tạo thành một cây khung của $G^*$. Vậy $M(G)^*$ là matroid $M(G^*)$, với tên $e$ đặt cho $e^*$.
:::

::: proof
Gọi $n$ là số đỉnh, $m$ là số cạnh và $f$ là số mặt của $G$, nên $n - m + f = 2$ (@thm:euler-formula). Với một tập cạnh $T$, đặt $T' = \{e^* : e \notin T\}$. Ta cần hai sự kiện.

*Nếu $T$ là một cây khung, thì $T'$ không có chu trình.* Một chu trình trong $T'$ là một đường gấp khúc khép kín trong mặt phẳng. Nó cắt ngang một cạnh $e$ nào đó của $G$ đúng một lần, nên hai đầu của $e$ nằm ở hai phía khác nhau của nó (@thm:col-jordan). Cây $T$ có một đường đi giữa hai đầu này. Đường đi ấy phải cắt đường gấp khúc, nhưng các cạnh của $T'$ chỉ gặp những cạnh của $G$ không thuộc $T$.

*Nếu $T'$ là một cây khung của $G^*$, thì $T$ không có chu trình.* Lập luận vẫn như vậy, với hai vai trò đổi chỗ cho nhau. Một chu trình trong $T$ là một đường gấp khúc khép kín, và một cạnh $e^*$ cắt ngang nó có hai đầu ở hai phía khác nhau. Cây $T'$ nối hai đầu ấy mà không cắt cạnh nào của $T$.

Bây giờ ta đếm. Nếu $T$ là một cây khung, thì $T'$ có $m - (n - 1) = f - 1$ cạnh và không có chu trình. Đồ thị $G^*$ có $f$ đỉnh, nên $T'$ là một cây khung (@prop:tree-forest-edges). Ngược lại, nếu $T'$ là một cây khung của $G^*$, thì $T$ có $m - (f - 1) = n - 1$ cạnh và không có chu trình, nên nó là một cây khung của $G$. Vậy các cơ sở của $M(G)^*$ là các cơ sở của $M(G^*)$.
:::

Một cầu của $G$ có cùng một mặt ở cả hai bên, nên nó trở thành một khuyên của $G^*$, đúng như phải thế. Đồ thị $K_4$ có một hình vẽ phẳng với một tam giác ở ngoài và một đỉnh ở giữa, và đồ thị đối ngẫu của hình này lại là $K_4$. Với một đồ thị không phẳng, matroid đối ngẫu vẫn tồn tại, nhưng nó không phải là matroid của một đồ thị. Whitney đã chứng minh điều này, và ta không cần đến nó [@oxley2011].

## Minor

Điều gì xảy ra với một matroid khi ta bỏ bớt phần tử? Có hai cách. Trong một đồ thị, ta có thể xóa một cạnh, hoặc nhập hai đầu của nó thành một đỉnh.

::: definition def:mati-minor (Phép xóa và phép co)
Cho $M$ là một matroid trên $E$ với hàm hạng $r$, và cho $S \subseteq E$.

1. *Phép xóa* cho $M \setminus S$, là matroid trên $E \setminus S$ có các tập độc lập là các tập độc lập của $M$ không có phần tử nào trong $S$.
2. Chọn một tập con độc lập tối đại $K$ của $S$. *Phép co* cho $M / S$, là matroid trên $E \setminus S$ trong đó $I$ độc lập khi và chỉ khi $I \cup K$ độc lập trong $M$.

Một **minor của matroid** là một matroid mà ta nhận được từ một matroid cho trước bằng các phép xóa và các phép co.
:::

Với phép xóa, các tiên đề là rõ ràng, và hàm hạng của nó là $r$ trên các tập con của $E \setminus S$. Với phép co, ta phải chứng minh rằng việc chọn $K$ nào không quan trọng.

::: lemma lem:mati-contraction (Phép co) {lean="none: Mathlib có phép co dưới tên Matroid.contract"}
Kết quả $M / S$ của phép co là một matroid, nó không phụ thuộc vào cách chọn $K$, và hàm hạng của nó là
$$ r_{M / S}(I) = r(I \cup S) - r(S) \qquad (I \subseteq E \setminus S) . $$ {#eq:mati-contraction-rank}
:::

::: proof
Lấy $I \subseteq E \setminus S$. Mở rộng $K$ bên trong $I \cup S$ thành một tập độc lập $K \cup I'$ có $r(I \cup S)$ phần tử. Vì $K$ tối đại trong $S$, ta có $I' \subseteq I$ và $\lvert I' \rvert = r(I \cup S) - r(S)$. Tập $I'$ độc lập trong $M / S$. Một tập con lớn hơn $I''$ của $I$ không thể độc lập trong $M / S$, vì khi đó $K \cup I''$ sẽ là một tập con độc lập của $I \cup S$ có nhiều hơn $r(I \cup S)$ phần tử. Vậy tập con lớn nhất của $I$ độc lập trong $M / S$ có $r(I \cup S) - r(S)$ phần tử. Số này không phụ thuộc vào $K$, và $I$ độc lập khi và chỉ khi số này bằng $\lvert I \rvert$.

Với tiên đề trao đổi, gọi $I, J$ là hai tập độc lập trong $M / S$ với $\lvert I \rvert < \lvert J \rvert$. Khi đó $I \cup K$ và $J \cup K$ độc lập trong $M$, và có thể thêm vào $I \cup K$ một phần tử $e$ của $J \cup K$ không thuộc $I \cup K$. Phần tử này nằm trong $J \setminus I$. Các tiên đề còn lại là rõ ràng.
:::

Nếu $e$ không phải là phần tử khuyên, thì $K = \{e\}$, và $r_{M/e}(I) = r(I + e) - 1$. Ta cần dạng này trong Mục 8.5. Nếu $e$ là một phần tử khuyên, thì $K = \emptyset$, và $M / e = M \setminus e$. Ở đây và về sau, ta viết $e$ thay cho $\{e\}$ sau các dấu này.

Tính đối ngẫu đổi chỗ hai phép toán: $(M \setminus S)^* = M^* / S$. Chứng minh là một phép tính với hai công thức của hạng (@exr:mati-dual-minors). Với một đồ thị phẳng đã vẽ, ta có thể nhìn thấy điều này: khi ta xóa một cạnh, hai mặt trở thành một.

::: check chk:mati-dual
1. Đối ngẫu của matroid đều $U_{k,n}$ là gì?
2. Tính $r^*(\{b, h\})$ cho matroid của đồ thị mở đầu. Câu trả lời nói gì về đỉnh 4?
3. Tìm các cơ sở của $M / a$ với $M$ là matroid của một tam giác có các cạnh $a, b, c$.
4. Chứng minh rằng $r(E) + r^*(E) = \lvert E \rvert$. Bạn được công thức nào cho một đồ thị phẳng đã vẽ, liên thông?
:::
