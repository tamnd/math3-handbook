---
title: "Các cây của một bản đồ"
source: content/D13-posets-lattices-matroids/10-matroid-duality-minors/01-mdm-opening.md
source_hash: "35bdf5de"
translator: agent
reviewed_by: ""
---

Lấy đồ thị phẳng đã vẽ $G$ của @sec:mtd-opening. Nó có các đỉnh $1, 2, 3, 4$ và năm cạnh
$$ a = 12, \quad b = 13, \quad c = 23, \quad d = 24, \quad e = 34 . $$
Vẽ nó như trong @fig:mdm-trees ở đầu chương, với cạnh $c$ thẳng đứng ở giữa. Hình vẽ có ba mặt: tam giác $abc$, tam giác $cde$ và mặt ngoài. Đặt một đỉnh mới trong mỗi mặt. Với mỗi cạnh của $G$, vẽ một cạnh mới cắt nó một lần và nối các đỉnh mới của hai mặt ở hai phía của nó. Kết quả là đồ thị đối ngẫu $G^{*}$ của D3 (@def:kur-dual). Nó có ba đỉnh và năm cạnh $a^{*}, \dots, e^{*}$. Hai cạnh $a^{*}, b^{*}$ nối đỉnh của tam giác $abc$ với đỉnh của mặt ngoài. Hai cạnh $d^{*}, e^{*}$ nối đỉnh của tam giác $cde$ với đỉnh của mặt ngoài. Cạnh $c^{*}$ nối các đỉnh của hai tam giác.

Bây giờ lấy một cây khung của $G$, chẳng hạn $\{a, c, e\}$, tức là đường đi $1, 2, 3, 4$. Còn lại hai cạnh, $b$ và $d$. Hãy xét các cạnh tương ứng $b^{*}$ và $d^{*}$ của chúng trong đồ thị đối ngẫu. Chúng nối đỉnh ngoài với cả hai tam giác, nên chúng tạo thành một cây khung của $G^{*}$. Đây không phải là ngẫu nhiên. Đồ thị $G$ có tám cây khung, và @sec:mtd-opening liệt kê chúng. Đồ thị đối ngẫu $G^{*}$ cũng có tám cây khung: đó là các cặp cạnh của nó, trừ các cặp song song $a^{*}b^{*}$ và $d^{*}e^{*}$, và $\binom{5}{2} - 2 = 8$. Với mỗi cây khung $T$ của $G$, các cạnh tương ứng với các cạnh nằm ngoài $T$ tạo thành một cây khung của $G^{*}$. Vậy ta được một song ánh giữa hai danh sách tám cây.

Theo ngôn ngữ của Chương 8, phần bù của các cơ sở của $M(G)$ là các cơ sở của $M(G^{*})$. Ở đây đồ thị đối ngẫu cần đến hình vẽ. Nhưng phần bù thì được định nghĩa cho mọi matroid, hoàn toàn không cần hình vẽ. Với mỗi matroid, phần bù của các cơ sở có lại tạo thành các cơ sở của một matroid không? @sec:mdm-dual chứng minh rằng có. Matroid mới này, matroid đối ngẫu, dẫn tới phần còn lại của chương. @sec:mdm-minors tạo ra các matroid nhỏ từ các matroid lớn, và @sec:mdm-planar dùng chúng để mô tả các đồ thị phẳng. @sec:mdm-representations, @sec:mdm-binary và @sec:mdm-fano-vamos hỏi những matroid nào đến từ các vectơ, và @sec:mdm-connected tách một matroid thành các mảnh không thể tách tiếp được nữa.

::: check chk:mdm-opening

1. Lấy cây khung $\{b, d, e\}$ của $G$. Những cạnh nào còn lại, và các cạnh tương ứng của chúng có tạo thành một cây khung của $G^{*}$ không?
2. Cạnh $c$ nằm trên hai tam giác của $G$. Cạnh $c^{*}$ nối hai đỉnh nào? Những cây khung nào của $G^{*}$ chứa $c^{*}$, và những cây khung nào của $G$ không chứa $c$?
3. Thêm vào $G$ một đỉnh $5$ và một cạnh $f = 45$. Trong đồ thị đối ngẫu, $f^{*}$ là gì? Những cây khung nào của đồ thị mới không chứa $f$?
:::
