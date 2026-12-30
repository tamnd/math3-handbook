---
title: "Đồ thị phẳng"
source: content/D13-posets-lattices-matroids/10-matroid-duality-minors/04-mdm-planar.md
source_hash: "33fff928"
translator: agent
reviewed_by: ""
---

Một đồ thị phẳng đã vẽ liên thông có một đồ thị đối ngẫu, và theo @prop:mdm-plane-dual, đối ngẫu của matroid chu trình của nó lại là một matroid chu trình. Mục này chứng minh chiều ngược lại: nếu $M(G)^{*}$ là matroid chu trình của một đồ thị nào đó, thì $G$ là đồ thị phẳng. Vậy matroid $M(G)$ quyết định việc $G$ có phẳng hay không.

::: definition def:mdm-cographic (Matroid đối đồ thị) {lean="none: Mathlib has `Matroid.dual` but no cycle matroids of graphs; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Một matroid $M$ là *matroid đồ thị* nếu $M \cong M(H)$ với một đồ thị $H$ nào đó. Nó là một **matroid đối đồ thị** nếu $M^{*}$ là matroid đồ thị.
:::

Theo @sec:mdm-minors, mỗi minor của một matroid đồ thị là matroid đồ thị. Theo phần 1 của @prop:mdm-minors, $(M / C \setminus D)^{*} = M^{*} \setminus C / D$. Vậy mỗi minor của một matroid đối đồ thị cũng là matroid đối đồ thị.

::: lemma lem:mdm-connected-graph (Một thành phần là đủ) {lean="none: Mathlib has no cycle matroids of graphs; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Cho $H$ là một đồ thị có ít nhất một đỉnh. Khi đó tồn tại một đồ thị liên thông $H'$ thỏa mãn ba điều: $H'$ có cùng các cạnh như $H$, $M(H') = M(H)$, và số đỉnh của $H'$ là $r(M(H)) + 1$.
:::

::: proof
Chọn một đỉnh $v_i$ trong mỗi thành phần $H_i$ của $H$, và nhập mọi đỉnh $v_i$ thành một đỉnh $v$. Các cạnh giữ nguyên các đầu mút của chúng, với $v$ thay cho mỗi $v_i$. Đồ thị mới $H'$ liên thông. Một chu trình của $H$ vẫn là một chu trình của $H'$. Ngược lại, cho $C$ là một chu trình của $H'$. Một đường đi trong $H'$ rời $v$ để đi vào các đỉnh của $H_i$ thì ở lại trong số các đỉnh đó cho tới khi nó quay về $v$. Chu trình $C$ đi qua $v$ nhiều nhất một lần, nên mọi cạnh của nó nằm trong cùng một $H_i$, và $C$ là một chu trình của $H$. Vậy $M(H)$ và $M(H')$ có cùng các mạch, và $M(H') = M(H)$. Vì $H'$ liên thông, số đỉnh của nó là $r(M(H')) + 1$ theo @eq:mtd-graph-rank.
:::

Đối ngẫu phẳng cần một đồ thị liên thông, và phép đếm trong chứng minh tiếp theo cũng vậy. Bổ đề trên cho phép ta giả thiết điều đó.

::: theorem thm:mdm-planar (Đồ thị phẳng và đối ngẫu) {lean="none: needs planarity and graph minors, which Mathlib does not have"}
Một đồ thị $G$, có thể có khuyên và cạnh song song, là đồ thị phẳng khi và chỉ khi $M(G)^{*}$ là matroid đồ thị.
:::

Ý tưởng của chứng minh: nếu $G$ không phẳng, thì định lý Wagner cho một minor $K_5$ hoặc $K_{3,3}$. Đối ngẫu của matroid chu trình của minor đó sẽ là matroid đồ thị. Một phép đếm bậc chỉ ra rằng điều này không xảy ra.

::: proof
Trước hết giả sử $G$ là đồ thị phẳng. Vẽ mỗi thành phần $G_i$ của $G$ trong mặt phẳng, và cho $G_i^{*}$ là đồ thị đối ngẫu của nó (@def:kur-dual). Cho $H$ là hợp rời của các đồ thị $G_i^{*}$. Một thành phần không có cạnh nào cho một đồ thị đối ngẫu chỉ có một đỉnh và không có cạnh. Các cơ sở của $M(G)$ là các hợp $T = \bigcup T_i$ của các cây khung $T_i$ của các đồ thị $G_i$. Các cơ sở của $M(H)$ là các hợp của các cây khung của các đồ thị $G_i^{*}$. Theo @prop:mdm-plane-dual, các tập $(E_i \setminus T_i)^{*}$ chính là các cây khung của $G_i^{*}$, trong đó $E_i$ là tập cạnh của $G_i$. Vậy các cơ sở của $M(H)$ là các tập $(E \setminus T)^{*}$, và $M(H) \cong M(G)^{*}$ theo @thm:mdm-dual.

Bây giờ giả sử $M(G)^{*} \cong M(H)$ với một đồ thị $H$ nào đó, và giả sử $G$ không phẳng. Bỏ mọi khuyên của $G$, và trong mỗi lớp cạnh song song, bỏ mọi cạnh trừ một cạnh. Đồ thị nhận được $G'$ không có khuyên và không có cạnh song song, như trong D3. Nó không phẳng. Nếu không, ta lấy một hình vẽ của $G'$, vẽ mỗi khuyên thành một tam giác nhỏ gần đỉnh của nó, và vẽ mỗi cạnh song song sát bên cạnh mà nó song song. Như vậy ta được một hình vẽ của $G$. Theo định lý Wagner (@thm:kur-wagner), $G'$ có một minor $K$ là $K_5$ hoặc $K_{3,3}$.

*Bước 1: $M(K)$ là một minor của $M(G)$.* Cho $V_h$ là các tập nhánh của @def:kur-minor. Chọn một cây khung $T_h$ của mỗi $G'[V_h]$, và với mỗi cạnh $hk$ của $K$, chọn một cạnh của $G'$ giữa $V_h$ và $V_k$. Cho $C$ là hợp của các cây $T_h$, và cho $D$ là tập mọi cạnh của $G$ mà ta không chọn. Xóa $D$ khỏi $G$ và co $C$. Mỗi $V_h$ trở thành một đỉnh, và các cạnh đã chọn nối các đỉnh này như các cạnh của $K$. Các đỉnh nằm ngoài các tập nhánh vẫn là các đỉnh cô lập, và chúng không làm thay đổi matroid chu trình. Vậy $M(K) = M(G) / C \setminus D$ theo @sec:mdm-minors.

*Bước 2: $M(K)^{*}$ là matroid đồ thị.* Theo @prop:mdm-minors, $M(K)^{*} = M(G)^{*} \setminus C / D$, một minor của $M(H)$. Vậy nó là matroid đồ thị, và theo @lem:mdm-connected-graph, nó bằng $M(H')$ với một đồ thị liên thông $H'$ có $r(M(K)^{*}) + 1$ đỉnh. Theo phần 3 của @thm:mdm-dual, các mạch của $M(K)$ là các đối mạch của $M(K)^{*}$. Theo @prop:mdm-bonds, đó chính là các lát cắt tối tiểu của $H'$.

*Bước 3: một đỉnh có bậc nhỏ.* Cho $v$ là một đỉnh của $H'$, và cho $D_v$ là tập các cạnh tại $v$ không phải là khuyên. Vì $H'$ liên thông và có nhiều hơn một đỉnh, tập $D_v$ khác rỗng. Bỏ $D_v$ đi thì $v$ bị tách khỏi các đỉnh khác, nên $D_v$ chứa một lát cắt tối tiểu. Tập đó chứa một mạch của $M(K)$, nên $\lvert D_v \rvert$ ít nhất bằng độ dài của một chu trình ngắn nhất của $K$. Bậc của $v$ ít nhất bằng $\lvert D_v \rvert$, trong đó một khuyên được đếm hai lần.

*Bước 4: phép đếm.* Với $K = K_5$, matroid $M(K)$ có hạng 4 và 10 phần tử. Vậy $M(K)^{*}$ có hạng 6, và $H'$ có 7 đỉnh và 10 cạnh. Tổng các bậc bằng $2 \cdot 10 = 20 < 21 = 7 \cdot 3$, nên một đỉnh nào đó có bậc nhiều nhất là 2. Nhưng mỗi chu trình của $K_5$ có ít nhất 3 cạnh, trái với bước 3. Với $K = K_{3,3}$, matroid $M(K)$ có hạng 5 và 9 phần tử. Vậy $M(K)^{*}$ có hạng 4, và $H'$ có 5 đỉnh và 9 cạnh. Tổng các bậc bằng $18 < 20 = 5 \cdot 4$, nên một đỉnh nào đó có bậc nhiều nhất là 3. Nhưng $K_{3,3}$ là đồ thị hai phía, nên mỗi chu trình của nó có ít nhất 4 cạnh, trái với bước 3. Trong cả hai trường hợp ta có một mâu thuẫn, nên $G$ là đồ thị phẳng. @fig:mdm-k5 cho thấy các chu trình ngắn nhất và các cạnh tại một đỉnh.
:::

::: figure fig:mdm-k5 {fig=d13-mdm-k5 width=0.75}
Bên trái: $K_5$ với một chu trình ngắn nhất (đậm) và bốn cạnh tại một đỉnh (nét đứt). Bên phải: $K_{3,3}$ với một chu trình ngắn nhất (đậm) và ba cạnh tại một đỉnh (nét đứt). Các chu trình ngắn nhất lần lượt có 3 và 4 cạnh. Một đồ thị $H'$ với $M(H') = M(K_5)^{*}$ sẽ có 7 đỉnh, 10 cạnh, và ít nhất 3 cạnh tại mỗi đỉnh. Điều đó cần $7 \cdot 3 = 21$ đầu mút của cạnh, nhưng 10 cạnh chỉ có 20 đầu mút.
:::

Theo ngôn ngữ của matroid, @thm:mdm-planar nói rằng: một đồ thị là đồ thị phẳng khi và chỉ khi matroid chu trình của nó là matroid đối đồ thị. Chứng minh của định lý chỉ ra rằng $M(K_5)$ và $M(K_{3,3})$ là matroid đồ thị nhưng không là matroid đối đồ thị. Vậy các matroid đối ngẫu của chúng là matroid đối đồ thị nhưng không là matroid đồ thị.

Minor của đồ thị và minor của matroid có liên hệ với nhau, nhưng chúng không giống nhau. Bước 1 đúng với mọi đồ thị $K$ không có khuyên và không có cạnh song song. Nếu $K$ là một minor của $G$ theo nghĩa của D3, thì $M(K)$ là một minor của $M(G)$. Chiều ngược lại không đúng, vì matroid không xác định đồ thị. Một đường đi có ba cạnh và một hình sao có ba cạnh không đẳng cấu, nhưng cả hai đều có matroid $U_{3,3}$. Với các đồ thị đủ liên thông, matroid thực sự xác định đồ thị, và @exr:mdm-whitney chứng minh điều này.

::: check chk:mdm-planar

1. Chu trình $C_n$ có matroid $U_{n-1,n}$. Tìm một đồ thị $H$ với $M(H) = M(C_n)^{*}$.
2. Thực hiện phép đếm của bước 4 cho $K_4$ thay cho $K_5$. Vì sao không có mâu thuẫn?
3. Có phải mọi minor của $M(K_{3,3})^{*}$ đều là matroid đối đồ thị không? Có phải mọi minor của $M(K_{3,3})^{*}$ đều là matroid đồ thị không?
:::
