---
title: "Xích"
source: content/F8-model-theory/01-structures-theories/05-mstr-chains.md
source_hash: "3bb6bb22"
translator: agent
reviewed_by: ""
---

Nhiều cấu trúc được dựng theo từng bước, và bước cuối cùng là một phép hợp. Mục này chỉ ra rằng phép hợp giữ nguyên chân trị của mọi công thức nếu mỗi bước đều sơ cấp. Một ví dụ cho thấy điều gì xảy ra khi các bước chỉ cho các cấu trúc đẳng cấu với nhau.

## Hợp của một xích

Cho $(I, <)$ là một thứ tự tuyến tính không rỗng. Một *xích* các $\mathcal{L}$-cấu trúc là một họ $(\mathfrak{M}_i)_{i \in I}$ sao cho $\mathfrak{M}_i \subseteq \mathfrak{M}_j$ với $i < j$. Nó là một **xích sơ cấp** nếu $\mathfrak{M}_i \preccurlyeq \mathfrak{M}_j$ với $i < j$. Các tập chỉ số thường gặp nhất là $\mathbb{N}$ và các số thứ tự, nhưng định lý dưới đây không cần một thứ tự tốt.

*Hợp* $\mathfrak{M} = \bigcup_{i \in I} \mathfrak{M}_i$ của một xích có miền $M = \bigcup_{i \in I} M_i$. Một bộ hữu hạn $a$ trong $M$ nằm trong một $M_i$ nào đó, vì các thành phần của nó nằm trong hữu hạn cấu trúc của xích, và một trong các cấu trúc này là lớn nhất. Giá trị $f(a)$ và chân trị của $R(a)$ trong $\mathfrak{M}$ được lấy như trong $\mathfrak{M}_i$. Chúng không phụ thuộc vào $i$, vì trong hai cấu trúc của xích luôn có một cấu trúc là cấu trúc con của cấu trúc kia. Một hằng có cùng giá trị trong mọi cấu trúc của xích. Vậy $\mathfrak{M}$ là một $\mathcal{L}$-cấu trúc, và $\mathfrak{M}_i \subseteq \mathfrak{M}$ với mỗi $i$.

::: theorem thm:mstr-elementary-chain (Hợp của một xích sơ cấp)
Cho $\mathfrak{M}$ là hợp của một xích sơ cấp $(\mathfrak{M}_i)_{i \in I}$.

1. Ta có $\mathfrak{M}_i \preccurlyeq \mathfrak{M}$ với mỗi $i \in I$.
2. Nếu $\mathfrak{N}$ là một cấu trúc sao cho $\mathfrak{M}_i \preccurlyeq \mathfrak{N}$ với mỗi $i \in I$, thì $\mathfrak{M} \preccurlyeq \mathfrak{N}$.
:::

::: lean thm:mstr-elementary-chain
:::

Một cách thử tự nhiên là cố định $i$ rồi quy nạp theo công thức. Cách này thất bại khi gặp lượng từ: nhân chứng trong $M$ có thể nằm ngoài $M_i$, và khi đó giả thiết về $\mathfrak{M}_i$ không nói gì. Vì thế phép quy nạp phải xét đồng thời mọi cấu trúc của xích.

::: proof
1. Ta chứng minh bằng quy nạp theo $\varphi(x)$ khẳng định sau: với mọi $i \in I$ và mọi bộ $a$ trong $M_i$, ta có $\mathfrak{M}_i \models \varphi(a)$ khi và chỉ khi $\mathfrak{M} \models \varphi(a)$. Với một công thức không có lượng từ, đó là @prop:fol-substructure-qf, vì $\mathfrak{M}_i \subseteq \mathfrak{M}$. Các bước cho các phép nối suy ra từ định nghĩa của chân lý. Một lượng từ phổ dụng được viết thành $\neg \exists \neg$. Vậy cho $\varphi(x)$ là $\exists y \, \psi(x, y)$, và giả sử khẳng định đúng cho $\psi$, đối với mọi cấu trúc của xích.

   Cho $\mathfrak{M}_i \models \exists y \, \psi(a, y)$. Khi đó $\mathfrak{M}_i \models \psi(a, b)$ với một $b \in M_i$ nào đó, nên $\mathfrak{M} \models \psi(a, b)$ theo giả thiết cho $\mathfrak{M}_i$. Ngược lại, cho $\mathfrak{M} \models \psi(a, b)$ với $b \in M$. Chọn $j \geq i$ sao cho $b \in M_j$. Theo giả thiết cho $\mathfrak{M}_j$, ta được $\mathfrak{M}_j \models \psi(a, b)$, nên $\mathfrak{M}_j \models \exists y \, \psi(a, y)$. Xích là sơ cấp, nên $\mathfrak{M}_i \models \exists y \, \psi(a, y)$.

2. Cho $a$ là một bộ trong $M$, và chọn $i$ sao cho $a$ nằm trong $M_i$. Theo phần 1 và theo giả thiết về $\mathfrak{N}$, công thức $\varphi(a)$ có cùng chân trị trong $\mathfrak{M}$, trong $\mathfrak{M}_i$ và trong $\mathfrak{N}$.
:::

Chứng minh chỉ dùng thứ tự tuyến tính để tìm một cấu trúc của xích chứa hữu hạn phần tử cho trước. Vậy định lý đúng cho mỗi họ cấu trúc không rỗng trong đó hai cấu trúc bất kỳ luôn nằm trong một cấu trúc thứ ba, với tư cách là các cấu trúc con sơ cấp. @exr:mstr-lean-chain xét trong Lean một họ như thế ở bên trong một cấu trúc.

## Các bước bị chia đôi

::: example ex:mstr-halved-steps (Các thứ tự có bước dài $2^{-n}$)
Với $n \geq 0$, gọi $2^{-n}\mathbb{Z}$ là tập các số $k / 2^n$ với $k \in \mathbb{Z}$, và đặt $\mathfrak{M}_n = (2^{-n}\mathbb{Z}, <)$. Khi đó $\mathfrak{M}_0 \subseteq \mathfrak{M}_1 \subseteq \mathfrak{M}_2 \subseteq \cdots$, và @fig:mstr-chain cho thấy một phần của các cấu trúc đầu tiên. Ánh xạ $x \mapsto 2^n x$ là một đẳng cấu từ $\mathfrak{M}_n$ lên $(\mathbb{Z}, <)$. Vậy mọi cấu trúc của xích đẳng cấu với nhau, và chúng thỏa mãn cùng các câu.

Không bước nào là sơ cấp. Các điểm $0$ và $2^{-n}$ kề nhau trong $\mathfrak{M}_n$, nên $\mathfrak{M}_n \models \nu(0, 2^{-n})$ với công thức $\nu$ của @ex:mstr-even-integers. Trong $\mathfrak{M}_{n + 1}$, điểm $2^{-n-1}$ nằm giữa hai điểm ấy.

Hợp $\mathfrak{M}$ là thứ tự của các số hữu tỉ *nhị phân hữu hạn*, tức là các phân số có mẫu là một lũy thừa của 2. Thứ tự này trù mật, vì $(p + q)/2$ là số nhị phân hữu hạn nếu $p$ và $q$ là các số nhị phân hữu hạn. Nó không có điểm đầu mút, và nó đếm được. Vậy theo định lý Cantor (@thm:dfn-cantor), nó đẳng cấu với $(\mathbb{Q}, <)$. Câu $\exists x \, \exists y \, \nu(x, y)$ đúng trong mỗi cấu trúc của xích và sai trong hợp.
:::

::: figure fig:mstr-chain {fig=f8-mstr-chain width=0.95}
Các điểm của $\mathbb{Z}$, $\frac{1}{2}\mathbb{Z}$, $\frac{1}{4}\mathbb{Z}$ và $\frac{1}{8}\mathbb{Z}$ trong đoạn từ 0 đến 2, và bên dưới chúng là hợp của mọi $2^{-n}\mathbb{Z}$. Trong mỗi hàng của bốn hàng trên, mỗi điểm có một điểm kề sau. Trong hợp, không điểm nào có điểm kề sau, và hàng dưới cùng chỉ có thể gợi ý điều này.
:::

Vậy trong định lý không thể thay “sơ cấp” bằng “đẳng cấu với nhau”. Hai thứ tự của @fig:mstr-opening là bước đầu tiên của xích này với tỉ lệ gấp đôi: khi chia cho 2, $2\mathbb{Z} \subseteq \mathbb{Z}$ trở thành $\mathbb{Z} \subseteq \frac{1}{2}\mathbb{Z}$.

Hợp của một xích không sơ cấp vẫn giữ một số câu. Chẳng hạn, hợp của một xích các thứ tự trù mật là trù mật, và hợp của một xích các nhóm là một nhóm (@exr:mstr-union-groups). Chương 2 tìm ra dạng chính xác của các câu luôn được giữ lại.

::: check chk:mstr-chains
1. Cho $I$ có một phần tử lớn nhất $m$. Hợp của xích $(\mathfrak{M}_i)_{i \in I}$ là gì?
2. Xích $(\mathbb{Q}, <) \subseteq (\mathbb{Q} \cup \{\sqrt{2}\}, <) \subseteq (\mathbb{R}, <)$ có phải là sơ cấp không?
3. Vì sao định lý không nói rằng $\mathfrak{M}$ có cùng cỡ với các cấu trúc của xích?
:::
