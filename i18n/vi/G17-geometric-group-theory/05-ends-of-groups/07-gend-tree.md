---
title: "Cây cấu trúc"
source: content/G17-geometric-group-theory/05-ends-of-groups/07-gend-tree.md
source_hash: "1dc8a180"
translator: agent
reviewed_by: ""
---

Bây giờ ta dựng một cây từ các lát cắt lồng nhau. Mỗi lát cắt trở thành một cạnh. Phần khó là tìm các đỉnh.

Cho $\mathcal{E}$ là một tập khác rỗng các lát cắt của một đồ thị $X$ với ba tính chất sau.

1. Nếu $C \in \mathcal{E}$, thì $C^* \in \mathcal{E}$.
2. Hai lát cắt bất kỳ trong $\mathcal{E}$ lồng nhau.
3. Với $C, D \in \mathcal{E}$, chỉ có hữu hạn $E \in \mathcal{E}$ với $C \subseteq E \subseteq D$.

Một tập các lát cắt hẹp của $X$ luôn có tính chất thứ ba. Lấy một đường đi từ một đỉnh của $C$ đến một đỉnh của $D^*$. Nếu $C \subseteq E \subseteq D$, thì đường đi này chứa một cạnh của $\partial E$. Theo @lem:gend-finitely-many, chỉ có hữu hạn $E$ như vậy.

Ta xem $C$ như một mũi tên chỉ vào phía $C$, và xem $C^*$ như chính cạnh đó với mũi tên ngược lại. Khi nào hai mũi tên $C$ và $D$ chỉ vào cùng một đỉnh? Khi đó mỗi mũi tên hướng về phía mũi tên kia, nên $C^* \subseteq D$, và không có cạnh nào ở giữa chúng (@fig:gend-tree).

::: figure fig:gend-tree {fig=g17-gend-tree width=0.95}
Từ các lát cắt đến một cây. Bên trái: ba lát cắt lồng nhau $C, D, E$ có mũi tên chỉ vào cùng một vùng. Các tập $C^*$, $D^*$ và $E^*$ rời nhau, và không có lát cắt nào khác tách hai tập trong số đó. Bên phải: ba lát cắt là ba cạnh có một đỉnh chung.
:::

::: definition def:gend-structure-tree (Cây cấu trúc)
Với $C, D \in \mathcal{E}$, ta viết $C \approx D$ nếu $C = D$, hoặc nếu $C^* \subsetneq D$ và không có $E \in \mathcal{E}$ nào với $C^* \subsetneq E \subsetneq D$. Theo mệnh đề tiếp theo, đây là một quan hệ tương đương. Gọi $[C]$ là lớp của $C$. **Cây cấu trúc** $T(\mathcal{E})$ có các đỉnh là các lớp này. Nó có một cạnh cho mỗi cặp $\{ C, C^* \}$, và cạnh này nối $[C^*]$ với $[C]$.
:::

::: proposition prop:gend-structure-tree (Cây cấu trúc là một cây)
Quan hệ $\approx$ là một quan hệ tương đương trên $\mathcal{E}$, và $T(\mathcal{E})$ là một cây.
:::

::: proof
*Tính đối xứng.* Nếu $C^* \subsetneq D$, thì $D^* \subsetneq C$, và $C^* \subsetneq E \subsetneq D$ có cùng nghĩa với $D^* \subsetneq E^* \subsetneq C$. Vậy từ $C \approx D$ suy ra $D \approx C$.

*Tính bắc cầu.* Cho $C \approx D \approx E$ là ba lát cắt khác nhau. Vậy $C^* \subsetneq D$ và $E^* \subsetneq D$. Trước hết ta chứng tỏ $C^* \subsetneq E$. Một trong các góc của $C$ và $E$ rỗng.

- Nếu $C \cap E = \emptyset$, thì $C \subseteq E^* \subseteq D$. Cùng với $C^* \subseteq D$, điều này cho $D = V$, và điều này sai.
- Nếu $C^* \cap E = \emptyset$, thì $C^* \subseteq E^* \subsetneq D$. Không có gì nằm giữa $C^*$ và $D$, nên $E^* = C^*$ và $E = C$, và điều này sai. Trường hợp $C \cap E^* = \emptyset$ cũng như vậy.
- Vậy $C^* \cap E^* = \emptyset$, tức là $C^* \subseteq E$. Nếu $C^* = E$, thì $C = E^* \subseteq D$, và một lần nữa $D = V$.

Bây giờ giả sử $F \in \mathcal{E}$ thỏa mãn $C^* \subsetneq F \subsetneq E$. Một trong các góc của $F$ và $D$ rỗng.

- Nếu $F \subseteq D$, thì $C^* \subsetneq F \subseteq D$ cho $F = D$. Vậy $D \subseteq E$, và $E^* \subseteq D \subseteq E$, điều này sai. Nếu $D \subseteq F$, thì một lần nữa $E^* \subseteq D \subseteq F \subseteq E$.
- Các tập $F$ và $D$ đều chứa $C^* \neq \emptyset$, nên chúng không rời nhau.
- Nếu $F^* \subseteq D$, thì $E^* \subsetneq F^* \subseteq D$. Không có gì nằm giữa $E^*$ và $D$, nên $F^* = D$. Nhưng $C^*$ nằm trong $F$ và trong $D$, một mâu thuẫn.

Vậy $C \approx E$.

*Không có khuyên.* Nếu $C^* \approx C$, thì $C^* = C$ hoặc $C \subsetneq C$. Cả hai điều đều sai. Vậy mỗi cạnh có hai đầu mút khác nhau.

*Tính liên thông.* Mỗi đỉnh là đầu mút của một cạnh, nên ta nối hai cạnh. Ta có thể chọn tên $C, D$ của hai cạnh sao cho $C \subseteq D$, vì các lát cắt lồng nhau. Theo tính chất 3, có một dây chuyền $C = E_0 \subsetneq E_1 \subsetneq \cdots \subsetneq E_n = D$ trong $\mathcal{E}$ mà ta không thể chèn thêm lát cắt nào. Khi đó $E_i^* \approx E_{i+1}$ với mỗi $i$. Vậy cạnh của $E_i$ có đầu mút $[E_i^*] = [E_{i+1}]$ chung với cạnh của $E_{i+1}$.

*Không có đường đi khép kín.* Cho một đường đi chạy qua các cạnh $C_1, C_2, \dots, C_n$, mỗi cạnh là một mũi tên theo hướng của đường đi. Giả sử nó không quay lui ngay lập tức, nghĩa là $C_{i+1} \neq C_i^*$. Mũi tên $C_i$ kết thúc ở nơi $C_{i+1}$ bắt đầu, nên $C_i \approx C_{i+1}^*$ và $C_i \neq C_{i+1}^*$. Theo định nghĩa, $C_i^* \subsetneq C_{i+1}^*$, tức là $C_{i+1} \subsetneq C_i$. Vậy $C_1 \supsetneq C_2 \supsetneq \cdots \supsetneq C_n$. Nếu đường đi này khép kín, thì ta có thể đi vòng thêm một lần nữa và được $C_1 \supsetneq C_1$.
:::

Một tự đẳng cấu $g$ của $X$ với $g\mathcal{E} = \mathcal{E}$ tác động lên $T(\mathcal{E})$ bởi $g[C] = [gC]$. Nó *đảo* một cạnh nếu nó đổi chỗ hai đầu mút của cạnh đó. Một nhóm tác động *không đảo cạnh* nếu không có phần tử nào đảo một cạnh.

::: theorem thm:gend-structure-tree (Các nhóm có nhiều hơn một đầu tác động lên cây)
Cho $G$ là một nhóm hữu hạn sinh có nhiều hơn một đầu. Khi đó $G$ tác động không đảo cạnh lên một cây có các tính chất sau. Tất cả các cạnh tạo thành một quỹ đạo duy nhất, nhóm con ổn định của mỗi cạnh là hữu hạn, và không có đỉnh nào được $G$ cố định.
:::

::: proof
Cho $X$ là đồ thị Cayley đơn của $G$ với một tập phần tử sinh hữu hạn, và chọn một lát cắt $A \in \mathcal{M}$ nhờ @prop:gend-cuts-ends và @thm:gend-nested. Đặt
$$ \mathcal{E} = \{ gA : g \in G \} \cup \{ gA^* : g \in G \} . $$
Đây là một tập con của $\mathcal{M}$. Vậy các lát cắt của nó hẹp và lồng nhau, và $\mathcal{E}$ có ba tính chất trên. Nhóm tác động lên cây $T = T(\mathcal{E})$, và tất cả các cạnh cùng tạo thành một quỹ đạo.

*Các nhóm con ổn định.* Nếu $g$ đưa cạnh $\{ A, A^* \}$ đến chính nó, thì $g \, \partial A = \partial A$, và $g$ hoán vị tập hữu hạn gồm các đầu mút của các cạnh của $\partial A$. Vì $G$ tác động tự do trên các đỉnh của $X$, một điểm $x$ và ảnh $gx$ của nó xác định $g$. Vậy nhóm con ổn định này hữu hạn. Các nhóm con ổn định khác là các liên hợp của nó.

*Mỗi phía chứa các lát cắt nhỏ hơn.* Ta khẳng định rằng với mỗi $C \in \mathcal{E}$ có $D \in \mathcal{E}$ với $D \subsetneq C$. Chỉ cần chứng tỏ điều này cho $A$ và cho $A^*$, vì mỗi $C$ là một bản tịnh tiến của một trong hai tập đó. Chọn một tập hữu hạn liên thông $K$ chứa $1$ và các đầu mút của mọi cạnh của $\partial A$. Tập $A$ vô hạn, nên theo @lem:gend-translates có $g \in G$ với $gK \subseteq A$. Khi đó mọi cạnh của $\partial(gA)$ là các cạnh giữa các đỉnh của $A$. Tập $A^*$ liên thông và không chứa cạnh nào trong số đó, nên nó nằm trong $gA$ hoặc trong $gA^*$. Vậy một trong hai lát cắt $gA^*, gA$ nằm trong $A$. Ta gọi nó là $D$. Các cạnh biên của nó không rời $A$, nên $D \neq A$. Với $A^*$, ta dùng $h$ với $hK \subseteq A^*$.

*Không có đỉnh cố định của $T$.* Giả sử $G$ cố định đỉnh $v$ của $T$. Có một cạnh nào đó có đầu mút $v$. Tất cả các cạnh cùng tạo thành một quỹ đạo và $v$ được cố định, nên mỗi cạnh có đầu mút $v$. Chọn $C \in \mathcal{E}$ với $[C^*] = v$, và $D \in \mathcal{E}$ với $D \subsetneq C$. Theo tính chất 3, ta có thể chọn $D$ sao cho không có lát cắt nào của $\mathcal{E}$ nằm thực sự giữa $D$ và $C$. Khi đó $D^* \approx C$, nên $[D^*] = [C] \neq v$. Cạnh của $D$ cũng có đầu mút $v$, nên $[D] = v$. Các cạnh của $C$ và của $D$ nối cùng hai đỉnh của cây $T$, nên chúng là cùng một cạnh, và $D = C$ hoặc $D = C^*$. Điều này mâu thuẫn với $D \subsetneq C$.

*Việc đảo cạnh.* Nếu một phần tử $g$ đảo cạnh của $hA$, thì $g(hA) = hA^*$, và $h^{-1}gh$ đưa $A$ đến $A^*$. Nếu không có phần tử nào đưa $A$ đến $A^*$, thì $G$ tác động lên $T$ không đảo cạnh, và chứng minh đã xong.

Giả sử có một phần tử đưa $A$ đến $A^*$. Khi đó $\mathcal{E} = \{ gA : g \in G \}$. Gọi $T'$ là cây thu được từ $T$ khi ta đặt một đỉnh mới vào giữa mỗi cạnh. Các cạnh của $T'$ là các nửa cạnh của $T$. Nửa cạnh kết thúc tại $[C]$ thuộc về lát cắt $C$, nên các cạnh của $T'$ tương ứng với các lát cắt trong $\mathcal{E}$, và chúng tạo thành một quỹ đạo. Một phần tử đưa một nửa cạnh vào chính nó thì cũng đưa cả cạnh vào chính nó, nên các nhóm con ổn định hữu hạn. Không có phần tử nào đổi chỗ một đỉnh cũ và một đỉnh mới, nên không có cạnh nào bị đảo. Một đỉnh cũ không được $G$ cố định, như ta đã thấy. Nếu $G$ cố định một đỉnh mới, thì nó đưa một cạnh của $T$ vào chính nó. Nhưng nhóm con ổn định của một cạnh hữu hạn, còn $G$ vô hạn.
:::

Khẳng định cuối cùng là quan trọng, vì mọi nhóm đều tác động lên một hình sao và cố định tâm của nó. Từ tác động này, Chương 6 đọc ra cách $G$ được dán từ các nhóm con ổn định của các đỉnh, dọc theo nhóm con ổn định hữu hạn của một cạnh. Đây là định lý Stallings. @fig:gend-nested cho thấy một ví dụ.

::: figure fig:gend-nested {fig=g17-gend-nested width=0.95}
Nhóm $\mathbb{Z}/2 * \mathbb{Z}/3$. Bên trái: đồ thị Cayley của nó với các lát cắt hẹp qua các cạnh $c$. Bên phải: cây $T'$. Mỗi tam giác cho một đỉnh bậc $3$, và mỗi cạnh $c$ cho một đỉnh mới bậc $2$.
:::

::: example ex:gend-trees (Ba cây cấu trúc)
**Nhóm $\mathbb{Z}/2 * \mathbb{Z}/3$.** Các lát cắt hẹp là các phía của các cạnh $c$, và chúng tạo thành một quỹ đạo. Cho $C$ chỉ vào một tam giác. Khi đó $C \approx D$ khi và chỉ khi $D$ chỉ vào cùng tam giác đó. Vậy các đỉnh của $T$ là các tam giác, mỗi đỉnh có bậc $3$. Phần tử $c$ đổi chỗ hai đầu mút $1$ và $c$ của một cạnh, và do đó đổi chỗ hai phía. Ta cần $T'$, với các bậc $2$ và $3$ (@fig:gend-nested). Các nhóm con ổn định của các đỉnh của nó là các liên hợp của $\langle c \rangle$ và của $\langle u \rangle$, và các cạnh có nhóm con ổn định tầm thường.

**Đồ thị thang.** Với $\mathbb{Z} \times \mathbb{Z}/2$, các lát cắt $\{ x \geq n \}$ và các phần bù của chúng cho một đường thẳng. Nhóm tác động bằng các phép tịnh tiến, và nhóm con ổn định của mỗi cạnh và của mỗi đỉnh là nhân tử $\mathbb{Z}/2$.

**Nhóm tự do.** Tất cả các lát cắt hẹp của $F_2$ cùng nhau lại cho $T_4$, nhưng có hai quỹ đạo cạnh. Cách dựng của định lý lấy một quỹ đạo, chẳng hạn các lát cắt tại các cạnh $a$. Một mũi tên $C$ từ $g$ đến $ga$ chỉ vào tập liên thông gồm mọi đỉnh mà bạn có thể đến từ $ga$ dọc theo các cạnh $b$. Vậy các đỉnh của $T$ là các đường thẳng $g\langle b \rangle$, và mỗi đường thẳng được co lại thành một điểm. Tại mỗi điểm của đường thẳng có một cạnh $a$ kết thúc và một cạnh $a$ bắt đầu, nên $T$ có bậc vô hạn. Nhóm con ổn định của đỉnh $\langle b \rangle$ là nhóm con $\langle b \rangle$, và các cạnh có nhóm con ổn định tầm thường.
:::

Vậy cây này không nhất thiết hữu hạn địa phương, mặc dù đồ thị Cayley thì hữu hạn địa phương.

::: check chk:gend-tree
1. Cho $\mathcal{E}$ gồm các lát cắt $\{ x \geq n \}$ của $\mathbb{Z}$ và các phần bù của chúng. Những lát cắt nào thuộc lớp của $\{ x \geq 0 \}$?
2. Nhóm $D_\infty$ có các phần tử sinh $c, c'$ cấp $2$. Đồ thị Cayley của nó là một đường thẳng. Cây $T'$ có các bậc nào, nếu $A$ là một phía của một cạnh $c$?
3. Vì sao tác động của một nhóm hữu hạn lên một cây không bao giờ có dạng như trong @thm:gend-structure-tree?
:::
