---
title: "Hệ đại diện"
source: content/D13-posets-lattices-matroids/08-matroid-axioms/07-mtd-transversals.md
source_hash: "af3c5b61"
translator: agent
reviewed_by: ""
---

Năm công nhân ứng tuyển vào ba nhiệm vụ, và mỗi công nhân làm được một số nhiệm vụ. Những nhóm công nhân nào có thể được giao các nhiệm vụ khác nhau? Mục này chứng minh rằng các nhóm đó là các tập độc lập của một matroid. Vậy thuật toán tham lam chọn được một nhóm công nhân tốt nhất theo giá trị của họ, mà không cần tìm kiếm qua các cách phân công.

## Hệ đại diện riêng phần

Cho $E$ là một tập hữu hạn và $A_1, \dots, A_m$ là các tập con của $E$; cùng một tập có thể xuất hiện nhiều lần trong danh sách. Dựng một [[bipartite-graph|đồ thị hai phía]] $\Delta$ với hai phần $E$ và $\{1, \dots, m\}$, và một cạnh giữa $e \in E$ và $i$ khi $e \in A_i$. Nhắc lại từ D1 rằng một [[matching|cặp ghép]] *phủ* một đỉnh khi đỉnh đó là đầu mút của một cạnh của cặp ghép, và trong trường hợp ngược lại đỉnh đó là *tự do* (@def:matching).

::: definition def:mtd-transversal (Hệ đại diện riêng phần và matroid hoành) {lean="none: Mathlib has no transversal matroids at commit fc4f59e577f; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Một tập $T \subseteq E$ là một *hệ đại diện riêng phần* của $(A_1, \dots, A_m)$ nếu có một đơn ánh $\tau : T \to \{1, \dots, m\}$ sao cho $t \in A_{\tau(t)}$ với mọi $t \in T$. Một cách tương đương, có một cặp ghép của $\Delta$ phủ mọi đỉnh của $T$. Một hệ đại diện riêng phần có $m$ phần tử là một *hệ đại diện phân biệt*. Một **matroid hoành** là một matroid mà các tập độc lập của nó là các hệ đại diện riêng phần của một họ các tập con nào đó của tập nền, hoặc một matroid đẳng cấu với một matroid như vậy.
:::

Hai dạng này khớp nhau: một ánh xạ $\tau$ cho cặp ghép gồm các cạnh $t\,\tau(t)$, và một cặp ghép phủ $T$ cho ánh xạ đưa $t$ đến đầu mút kia của cạnh chứa $t$. Ta có thể lấy cặp ghép có đúng $\lvert T \rvert$ cạnh, mỗi cạnh tại một đỉnh của $T$.

::: theorem thm:mtd-transversal (Edmonds và Fulkerson) {lean="none: Mathlib has no transversal matroids at commit fc4f59e577f; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Cho $A_1, \dots, A_m$ là các tập con của một tập hữu hạn $E$. Các hệ đại diện riêng phần của $(A_1, \dots, A_m)$ là các tập độc lập của một matroid trên $E$.
:::

::: proof
Tập rỗng là một hệ đại diện riêng phần, với cặp ghép rỗng. Một cặp ghép phủ $T$ thì phủ mọi tập con của $T$, nên (I2) đúng. Với (I3), cho $I$ và $J$ là các hệ đại diện riêng phần với $\lvert I \rvert < \lvert J \rvert$. Lấy một cặp ghép $M_I$ có $\lvert I \rvert$ cạnh phủ $I$, và một cặp ghép $M_J$ có $\lvert J \rvert$ cạnh phủ $J$. Trong phần $E$, các đỉnh mà $M_I$ phủ chính là các phần tử của $I$, và điều tương tự đúng với $M_J$ và $J$.

Gọi $H$ là đồ thị có tập cạnh $M_I \mathbin{\triangle} M_J$. Như trong chứng minh định lý Berge (@thm:berge), mỗi đỉnh có bậc nhiều nhất là 2 trong $H$. Vậy mỗi thành phần của $H$ là một đường đi hoặc một chu trình, và dọc theo một thành phần, các cạnh luân phiên thuộc $M_I$ và thuộc $M_J$. Vì $\lvert M_J \rvert > \lvert M_I \rvert$, tập $M_J \setminus M_I$ có nhiều cạnh hơn $M_I \setminus M_J$. Một chu trình có số cạnh của hai loại bằng nhau, và một đường đi có số cạnh của hai loại bằng nhau, hoặc loại này nhiều hơn loại kia một cạnh. Vậy có một thành phần của $H$ là một đường đi $P$ mà cạnh đầu và cạnh cuối thuộc $M_J \setminus M_I$, với số cạnh của $M_J$ nhiều hơn số cạnh của $M_I$ một cạnh.

Hai đầu mút của $P$ là tự do đối với $M_I$. Thật vậy, một đầu mút $u$ của $P$ có một cạnh của $M_J \setminus M_I$ trong $P$ và không có cạnh nào của $M_I \setminus M_J$. Một cạnh của $M_I \cap M_J$ tại $u$ sẽ là cạnh thứ hai của $M_J$ tại $u$, điều này không thể xảy ra. Vậy $P$ là một [[augmenting-path|đường tăng]] đối với $M_I$ (@def:augmenting-path). Nó có một số lẻ cạnh, nên hai đầu mút của nó nằm ở hai phần khác nhau của $\Delta$. Gọi $x$ là đầu mút nằm trong $E$. Nó được $M_J$ phủ và tự do đối với $M_I$, nên $x \in J \setminus I$. Theo @prop:match-switch, $M_I \mathbin{\triangle} E(P)$ là một cặp ghép. Cặp ghép này phủ mọi đỉnh mà $M_I$ phủ, và phủ cả hai đầu mút của $P$. Vậy nó phủ $I \cup \{x\}$, và $I \cup \{x\}$ là một hệ đại diện riêng phần.
:::

Định lý này là của Edmonds và Fulkerson [@edmondsfulkerson1965]. Trong cùng bài báo đó, họ chứng minh rằng các tập đỉnh mà một cặp ghép của một đồ thị bất kỳ phủ, không chỉ của một đồ thị hai phía, tạo thành một matroid; @exr:mtd-matching-matroid yêu cầu chứng minh điều đó. Các cơ sở của matroid hoành là các tập mà một cặp ghép cực đại của $\Delta$ phủ trong phần $E$, nên hạng của nó là kích thước $\nu(\Delta)$ của một cặp ghép cực đại.

## Một ví dụ với ba tập

::: example ex:mtd-three-sets (Một matroid hoành từ ba tập)
Cho $E = \{1, 2, 3, 4, 5\}$ và
$$ A_1 = \{1, 2\}, \qquad A_2 = \{2, 3, 4\}, \qquad A_3 = \{4, 5\} . $$
Một tập ba phần tử là một hệ đại diện riêng phần khi và chỉ khi có thể cho các phần tử của nó tương ứng với $1, 2, 3$ theo một thứ tự nào đó. Tập $\{1, 3, 5\}$ là một hệ đại diện riêng phần, với $1 \in A_1$, $3 \in A_2$, $5 \in A_3$. Tập $\{1, 2, 3\}$ thì không: các phần tử của nó chỉ nằm trong $A_1$ và $A_2$, và ba phần tử cần ba tập. Tương tự, các phần tử của $\{3, 4, 5\}$ chỉ nằm trong $A_2$ và $A_3$, nên tập này phụ thuộc. Mỗi tập bốn phần tử đều phụ thuộc, vì chỉ có ba tập $A_i$. Mỗi tập hai phần tử đều độc lập: ta kiểm tra mười cặp, chẳng hạn $1 \in A_1$, $2 \in A_2$ cho $\{1, 2\}$. Vậy hạng là 3, có tám cơ sở
$$ 124, \ 134, \ 234, \ 125, \ 135, \ 235, \ 145, \ 245 , $$
và các mạch là $123$, $345$ và $1245$. Ánh xạ $a \mapsto 1$, $b \mapsto 2$, $c \mapsto 3$, $d \mapsto 4$, $e \mapsto 5$ biến các mạch $abc$, $cde$, $abde$ của @sec:mtd-opening thành các mạch này. Vậy matroid của năm vectơ và của năm cạnh cũng là một matroid hoành.
:::

Bây giờ hãy đọc $A_i$ là tập các công nhân làm được nhiệm vụ $i$. Các công nhân $1, \dots, 5$ có giá trị $w_1 = 6$, $w_2 = 5$, $w_3 = 9$, $w_4 = 8$, $w_5 = 7$, và ta muốn một nhóm công nhân có các nhiệm vụ khác nhau và có tổng giá trị lớn nhất. Theo @thm:mtd-greedy, thuật toán tham lam tìm được nhóm đó. Thuật toán lấy công nhân 3, rồi công nhân 4. Nó loại công nhân 5, vì $\{3, 4, 5\}$ là một mạch. Nó lấy công nhân 1, và khi đó nhóm $\{1, 3, 4\}$ là một cơ sở, nên công nhân 2 bị loại. Giá trị là $6 + 9 + 8 = 23$. Tám cơ sở có các giá trị $19, 23, 22, 18, 22, 21, 21, 20$ theo thứ tự ở trên, nên không nhóm nào tốt hơn. Thuật toán tham lam chỉ thử xem một nhóm có ghép được với các nhiệm vụ hay không. Chính cách phân công, $1 \mapsto 1$, $3 \mapsto 2$, $4 \mapsto 3$, đến từ một phép tìm cặp ghép, như trong D1.

::: pitfall pit:mtd-transversal-sides (Matroid nằm ở phía nào)
Matroid của @thm:mtd-transversal nằm trên phần $E$ của $\Delta$, tức là trên các phần tử, không nằm trên các tập $A_i$. Các tập chỉ số mà một cặp ghép có thể phủ cũng tạo thành một matroid, đó là matroid hoành của họ $(\{ i : e \in A_i \})_{e \in E}$ trên $\{1, \dots, m\}$. Đây là hai matroid khác nhau trên hai tập nền khác nhau. Và bản thân các cặp ghép của $\Delta$, xem như các tập cạnh, nói chung không tạo thành một matroid (@ex:mtd-matchings-not).
:::

Không phải mọi matroid đều là matroid hoành. @exr:mtd-k4-not-transversal chỉ ra rằng matroid chu trình của $K_4$ không phải là matroid hoành. Theo chiều ngược lại, @exr:mtd-uniform-transversal và @exr:mtd-partition-transversal chỉ ra rằng các matroid đều của @sec:mtd-small và các matroid phân hoạch là matroid hoành.

::: check chk:mtd-transversals

1. Với $A_1 = \{1, 2\}$, $A_2 = \{1, 2\}$, $A_3 = \{3\}$ trên $E = \{1, 2, 3, 4\}$, tìm hạng, các phần tử khuyên và các phần tử song song của matroid hoành.
2. Trong @ex:mtd-three-sets, thay $A_3$ bằng $\{5\}$. Tìm các mạch mới.
3. Chạy thuật toán tham lam cho các công nhân với các giá trị $w_1 = 9$, $w_2 = 8$, $w_3 = 1$, $w_4 = 2$, $w_5 = 3$.
:::
