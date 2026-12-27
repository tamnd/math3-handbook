---
title: "Bài tập"
source: content/F8-model-theory/02-compactness-uses/exercises.md
source_hash: "a1e8a95b"
translator: agent
reviewed_by: ""
---

::: exercise exr:cpct-coprime {level=1}
Nối hai số nguyên dương khác nhau nếu chúng không có ước nguyên tố chung.

1. Tìm một tập vô hạn trong đó mọi cặp đều được nối. Từ đó suy ra rằng đồ thị không có cách tô màu nào với hữu hạn màu.
2. Tìm một đồ thị con hữu hạn cần $k + 1$ màu.
3. Tìm một đồ thị không có tập vô hạn nào như vậy mà cũng không có cách tô màu nào với hữu hạn màu.
:::

::: exercise exr:cpct-five-cycle {level=1}
Lấy chu trình với các đỉnh $1, \dots, 5$.

1. Viết các câu trong chứng minh của @thm:cpct-de-bruijn-erdos với $k = 3$. Có bao nhiêu câu?
2. Chu trình này có bao nhiêu cách tô 3 màu?
3. Chỉ ra rằng các câu với $k = 2$ không có mô hình.
:::

::: exercise exr:cpct-two-orders {level=1}
Lấy thứ tự từ điển của $\mathbb{Z}^2$ và thứ tự với $\alpha = \sqrt{2}$ trong @ex:cpct-orders-z2.

1. Xếp $(0, 0)$, $(1, -1)$, $(0, 1)$, $(1, 0)$, $(-1, 2)$ theo thứ tự tăng, với cả hai thứ tự.
2. Thứ tự nào trong hai thứ tự ấy có phần tử dương nhỏ nhất?
3. Chỉ ra rằng tập các thứ tự bất biến của $\mathbb{Z}^2$ không đếm được.
:::

::: exercise exr:cpct-universal-axioms {level=1}
Nêu các tiên đề phổ dụng cho các thứ tự bộ phận, cho các đồ thị không có tam giác, và cho các đồ thị có một cách tô 2 màu. Trong trường hợp nào của ba trường hợp này, một danh sách hữu hạn là không đủ?
:::

::: exercise exr:cpct-marriage {level=2}
Mỗi chàng trai trong một tập vô hạn $B$ quen hữu hạn cô gái. Với mỗi $k$, bất kỳ $k$ chàng trai nào gộp lại cũng quen ít nhất $k$ cô gái.

1. Chứng minh trường hợp hữu hạn bằng quy nạp (đây là @thm:hall). Sau đó, bằng tính compact, cho mọi chàng trai cưới những cô gái khác nhau mà họ quen.
2. Giả sử $b_0$ quen mọi cô gái $g_1, g_2, \dots$, và $b_i$ chỉ quen $g_i$ với $i \geq 1$. Điều gì không còn đúng?
:::

::: exercise exr:cpct-tiles {level=2}
Một viên gạch là một hình vuông đơn vị với một màu ở mỗi cạnh. Các viên gạch không được xoay, và các cạnh chạm nhau phải có cùng màu.

1. Một tập hữu hạn các loại gạch lát được mỗi hình vuông gồm $n \times n$ ô. Dùng các vị từ để chỉ ra rằng tập ấy lát được mặt phẳng.
2. Tập ấy lát được một phần tư mặt phẳng. Nó có lát được mặt phẳng không?
3. Tìm một tập vô hạn các loại gạch lát được mỗi hình vuông, nhưng không lát được mặt phẳng.
:::

::: exercise exr:cpct-tree-path {level=2}
Một cây vô hạn có một gốc, và với mỗi $n$ chỉ có hữu hạn đỉnh cách gốc một khoảng $n$. Chứng minh bằng tính compact rằng có một đường đi vô hạn bắt đầu từ gốc. Nêu một cây vô hạn không có đường đi vô hạn.
:::

::: exercise exr:cpct-free-orderable {level=2}
Với $n \geq 1$, cho $F_n$ là nhóm tự do với $n$ phần tử sinh. Giả sử mọi nhóm trong danh sách $F_1, F_2, \dots$ đều sắp thứ tự được. Chỉ ra rằng mỗi nhóm tự do đều sắp thứ tự được.
:::

::: exercise exr:cpct-finite-degree {level=2}
Chỉ ra rằng không lý thuyết nào trong ngôn ngữ của đồ thị có các mô hình đúng là các đồ thị trong đó mỗi đỉnh có hữu hạn láng giềng. Điều gì thay đổi nếu mỗi đỉnh có nhiều nhất $d$ láng giềng, với một $d$ cố định?
:::

::: exercise exr:cpct-left-order {level=2}
Cho $K$ là nhóm trong @ex:cpct-klein, với các phần tử $(m, n)$. Cho $P$ chứa $(m, n)$ nếu $m > 0$, hoặc nếu $m = 0$ và $n > 0$. Cho $x < y$ nghĩa là $x^{-1}y \in P$. Chỉ ra rằng đây là một thứ tự tuyến tính và rằng $x < y$ kéo theo $ux < uy$. Tìm $x < y$ và $u$ có $yu < xu$.
:::

::: exercise exr:cpct-divisible {level=2}
Một nhóm abel là *chia được* nếu với mỗi $n \geq 1$, mỗi phần tử có dạng $ny$.

1. Chỉ ra rằng lý thuyết các nhóm chia được là quy nạp, nhưng không phải là phổ dụng trong $\{+, -, 0\}$.
2. Hợp của một xích các nhóm xoắn là một nhóm xoắn. Có lý thuyết nào có các mô hình đúng là các nhóm abel xoắn không?
:::

::: exercise exr:cpct-many-colors {level=2}
Tô các cặp số tự nhiên bằng vô hạn màu sao cho không tập ba phần tử nào là thuần nhất. Bước nào trong chứng minh của @cor:cpct-finite-ramsey thất bại khi có vô hạn màu?
:::

::: exercise exr:cpct-integers {level=2}
1. Chỉ ra rằng mỗi dãy không phân biệt được vô hạn trong $(\mathbb{Z}, +)$ là dãy hằng.
2. Chỉ ra rằng một mở rộng sơ cấp nào đó có một dãy không phân biệt được vô hạn gồm các phần tử khác nhau. Hiệu của hai phần tử của dãy ấy chia hết cho những số nguyên nào?
:::

::: exercise exr:cpct-no-universal {level=3}
Cho $\sigma$ là $\forall x \, R(x, f(x))$ và $\tau$ là $\forall x \, \exists y \, R(x, y)$. Chỉ ra rằng $\sigma \models \tau$, và rằng không câu phổ dụng nào là một câu nội suy.
:::

::: exercise exr:cpct-positive {level=3}
Một công thức *dương* được tạo thành từ các công thức nguyên tử chỉ bằng $\wedge$, $\vee$, $\forall$ và $\exists$. Một đồng cấu giữ các hàm và các hằng, và một công thức nguyên tử đúng thì vẫn đúng qua đồng cấu ấy.

1. Chỉ ra rằng một câu dương đúng thì vẫn đúng qua mọi đồng cấu toàn ánh.
2. Chỉ ra rằng lý thuyết các nhóm abel không xoắn không có các tiên đề dương.
3. Mỗi câu dương đúng trong $\mathfrak{M}$ cũng đúng trong $\mathfrak{N}$. Tìm một đồng cấu từ $\mathfrak{M}$ đến một mở rộng sơ cấp của $\mathfrak{N}$.
:::

::: exercise exr:cpct-upward {level=3}
Cho $\mathfrak{M}$ là một cấu trúc vô hạn và $\kappa \geq \lvert \mathcal{L} \rvert + \lvert M \rvert$. Chỉ ra rằng $\mathfrak{M}$ có một mở rộng sơ cấp cỡ $\kappa$ với $\kappa$ phần tử khác nhau ngoài $M$ tạo thành một dãy không phân biệt được trên $M$.
:::

::: exercise exr:cpct-lyndon {level=4}
Cho $\mathcal{L}_1 \cap \mathcal{L}_2 = \{P\}$ với một vị từ một ngôi $P$. Một câu với $\neg, \wedge, \vee, \forall, \exists$ là *$P$-dương* nếu mỗi $P$ trong câu đứng dưới một số chẵn phép phủ định. Cho $\sigma$ là một $\mathcal{L}_1$-câu $P$-dương, $\tau$ là một $\mathcal{L}_2$-câu, và $\sigma \models \tau$. Chứng minh rằng có một câu nội suy $P$-dương.

1. Chỉ ra rằng một câu $P$-dương đúng thì vẫn đúng khi tập $P$ lớn lên.
2. Cho $\theta$ là một câu nội suy bất kỳ, và giả sử không có câu nội suy $P$-dương nào. Tìm một mô hình $\mathfrak{N}$ của $\neg \theta$ và một mô hình $\mathfrak{M}$ của $\sigma$ sao cho $\mathfrak{N}$ thỏa mãn mỗi câu $P$-dương của $\{P\}$ đúng trong $\mathfrak{M}$. Làm cho cả hai mô hình đếm được.
3. So sánh cỡ của $P$ và của phần bù của nó trong hai mô hình. Tìm một song ánh $M \to N$ đưa $P^{\mathfrak{M}}$ vào $P^{\mathfrak{N}}$.
4. Tìm ra một mâu thuẫn.
:::

::: exercise exr:cpct-lean-coloring {level=2 lean=true}
Chứng minh @thm:cpct-de-bruijn-erdos trong Lean bằng định lý compact của Mathlib: nếu có `(G.induce (s : Set V)).Colorable k` với mỗi `s : Finset V`, thì có `G.Colorable k`. Dùng một ngôn ngữ với một hằng cho mỗi đỉnh và $k$ quan hệ một ngôi.
:::

## Cùng trao đổi

- Một người bạn nói: “Mỗi tập hữu hạn số tự nhiên có một phần tử lớn nhất, nên $\mathbb{N}$ cũng có.” Ở đây tính compact cho điều gì, và không cho điều gì?
- *Giảng lại.* Trình bày cách chọn các tập $X_i$ bằng mười hai lá bài và hai màu.
- Dự án: Tìm các chứng minh bằng tính compact trong các tập sách khác. Chứng minh nào trong số đó cho một cận?
