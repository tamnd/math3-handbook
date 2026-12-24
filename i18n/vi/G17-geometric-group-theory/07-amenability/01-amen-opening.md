---
title: "Biên so với thể tích"
source: content/G17-geometric-group-theory/07-amenability/01-amen-opening.md
source_hash: "6366f445"
translator: agent
reviewed_by: ""
---

Cho $G$ là một nhóm với một tập phần tử sinh hữu hạn $S$. Ta dùng đồ thị Cayley đơn của @sec:wmet-graph: hai đỉnh khác nhau $x$ và $y$ được nối bởi một cạnh nếu $y = xs$ hoặc $x = ys$ với một $s \in S$ nào đó. Với một tập hữu hạn $F$ các đỉnh, gọi $\partial F$ là tập các cạnh có một đầu mút trong $F$ và đầu mút kia ở ngoài. Ta nói rằng các cạnh này đi ra khỏi $F$, và ta so sánh số cạnh ấy với số đỉnh $|F|$.

::: example ex:amen-square (Một hình vuông trong lưới phẳng)
Cho $F$ là hình vuông gồm các điểm $(p, q) \in \mathbb{Z}^2$ với $0 \leq p, q < n$. Nó có $n^2$ điểm. Một cạnh đi ra khỏi $F$ thì cắt một trong bốn cạnh bên của hình vuông, và mỗi cạnh bên bị $n$ cạnh cắt qua. Vậy $|\partial F| = 4n$, và $|\partial F| / |F| = \frac4n$ nhỏ tùy ý.
:::

Trong cây của $F_2$, ta có thể đếm một lần cho tất cả các tập hữu hạn.

::: proposition prop:amen-tree-boundary (Biên trong cây)
Cho $F$ là một tập hữu hạn khác rỗng các đỉnh trong đồ thị Cayley của $F_2$ đối với cơ sở $a, b$. Giả sử $F$ gồm $c$ thành phần liên thông. Khi đó
$$ |\partial F| = 2|F| + 2c . $$
Nói riêng, một tập liên thông gồm $n$ đỉnh có đúng $2n + 2$ cạnh đi ra khỏi nó, dù hình dạng của nó thế nào.
:::

::: proof
Gọi $e$ là số cạnh có cả hai đầu mút trong $F$. Tập $F$ cùng với các cạnh này là một đồ thị không có đường đi khép kín, nên nó là hợp của $c$ cây. Một cây hữu hạn có số cạnh ít hơn số đỉnh một đơn vị. Vậy $e = |F| - c$. Mỗi đỉnh có bốn cạnh. Nếu ta đếm các cạnh tại mọi đỉnh của $F$, thì một cạnh bên trong $F$ được đếm hai lần và một cạnh của $\partial F$ được đếm một lần. Do đó $4|F| = 2e + |\partial F|$, và $|\partial F| = 4|F| - 2(|F| - c) = 2|F| + 2c$.
:::

Vậy trong $\mathbb{Z}^2$, một tập có thể có nhiều điểm và ít cạnh đi ra ngoài. Trong cây, tính trung bình trên mỗi đỉnh có nhiều hơn hai cạnh đi ra, và không cách chọn tập nào thay đổi được điều này.

Sự khác nhau này có nghĩa gì? Giả sử mỗi phần tử của một nhóm có một đồng xu. Mỗi phần tử đưa đồng xu của mình cho một phần tử khác cách nó không quá $k$ bước. Trong $F_2$, mỗi từ rút gọn $y \neq 1$ có thể đưa đồng xu của nó cho từ thu được khi bỏ chữ cái cuối. Sau đó mỗi đỉnh có ít nhất ba đồng xu. Trong $\mathbb{Z}^2$ điều này không thể xảy ra, với bất kỳ quy tắc nào và bất kỳ $k$ nào. Một hình vuông lớn chỉ nhận đồng xu từ một hình vuông lớn hơn một chút, và hình vuông này có quá ít đồng xu. Biên quyết định một nhóm có thể trở nên giàu bằng cách chuyển các đồng xu hay không.

Banach và Tarski đã dựng hai quả cầu từ một quả cầu, bằng một nhóm tự do gồm các phép quay (@thm:riem-banach-tarski). Những nhóm nào cho phép một điều như vậy, và những nhóm nào ngăn cấm nó? Ta sẽ thấy rằng các đồng xu, các nghịch lý, các độ đo bất biến và các biên đều cho cùng một đường ranh giới giữa hai lớp nhóm. Ở cuối chương, ta có thể đọc đường ranh giới này từ một số duy nhất, chuẩn của một toán tử.

::: check chk:amen-opening
1. Một tập $F$ gồm năm đỉnh trong cây của $F_2$ có $16$ cạnh đi ra khỏi nó. Tập $F$ có bao nhiêu thành phần liên thông?
2. Có bao nhiêu cạnh đi ra khỏi tập $\{ 0, 1, \dots, n - 1 \}$ trong $\mathbb{Z}$ với các phần tử sinh $1$ và $-1$? Có bao nhiêu cạnh đi ra khỏi nó với các phần tử sinh $\pm 1$ và $\pm 2$, khi $n \geq 2$?
3. Trong $\mathbb{Z}^2$, mỗi điểm đưa đồng xu của nó cho một điểm ở khoảng cách không quá $k$. Chứng tỏ rằng có một điểm nhận không quá một đồng xu.
:::
