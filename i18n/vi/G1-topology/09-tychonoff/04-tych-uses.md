---
title: Ứng dụng
source: content/G1-topology/09-tychonoff/04-tych-uses.md
source_hash: "8091d5d8"
translator: agent
reviewed_by: ""
---

Định lý Tychonoff biến một họ các bài toán hữu hạn thành một không gian compact. Nếu mỗi phần hữu hạn của một bài toán có một lời giải thì các tập đóng gồm các lời giải có tính chất giao hữu hạn, và tính compact cho một điểm nằm trong mọi tập đó. Mục này đưa ra ba ví dụ của phương pháp.

## Các khối lập phương Cantor và khối lập phương Hilbert

::: definition def:tych-cantor-cube (Khối lập phương Cantor)
Với một tập $J$, **khối lập phương Cantor** $\{ 0, 1 \}^J$ là tích của các bản sao của không gian rời rạc $\{ 0, 1 \}$, mỗi bản sao cho một $j \in J$.
:::

::: lean def:tych-cantor-cube
:::

Một điểm của $\{ 0, 1 \}^J$ là một hàm $J \to \{ 0, 1 \}$, tức là hàm chỉ thị của một tập con của $J$. Một tập mở cơ sở cố định các giá trị tại hữu hạn điểm của $J$.

::: theorem thm:tych-cantor-cube (Các khối lập phương Cantor)
Mỗi khối lập phương Cantor là một không gian Hausdorff compact. Khối lập phương $\{ 0, 1 \}^{\mathbb{N}}$ đồng phôi với tập Cantor $C$, qua ánh xạ $h(a) = \sum_{k \ge 0} 2 a_k 3^{-(k + 1)}$.
:::

::: lean thm:tych-cantor-cube
:::

Khẳng định thứ nhất suy ra từ @thm:tych-tychonoff và @prop:tych-hausdorff-product. Với khẳng định thứ hai, $h$ là một song ánh lên $C$ theo @prop:cpt-cantor-digits. Nó liên tục, vì $n$ tọa độ đầu của $a$ xác định $h(a)$ với sai số $3^{-n}$. Một song ánh liên tục từ một không gian compact lên một không gian Hausdorff là một phép đồng phôi (@thm:tcpt-homeomorphism). @exr:tych-cantor-set yêu cầu các chi tiết, và @fig:tych-cantor-cube minh họa ánh xạ này.

::: figure fig:tych-cantor-cube {fig=g1-tych-cantor-cube width=0.9}
Cây nhị phân của các từ gồm các chữ số 0 và 1, và các khoảng ở bước thứ tư của tập Cantor. Đường đi $0, 1, 1, 0$ được tô màu dẫn tới khoảng được tô màu. Một tập mở cơ sở của $\{ 0, 1 \}^{\mathbb{N}}$ cố định bốn tọa độ đầu được gửi tới phần của $C$ nằm trong một khoảng có độ dài $3^{-4}$.
:::

Cùng phương pháp đó áp dụng được cho khối lập phương $[0, 1]^{\mathbb{N}}$, là compact theo @thm:tych-tychonoff. Khối lập phương Hilbert $H$ của @def:cpt-hilbert-cube là tập các $x \in \ell^2$ với $0 \le x_n \le 1/n$ với $n \ge 1$. Ánh xạ $t \mapsto (t_n / n)_{n \ge 1}$ từ $[0, 1]^{\{ 1, 2, \dots \}}$ lên $H$ là một song ánh. Nó liên tục: cho $\varepsilon > 0$, chọn $N$ với $\sum_{n > N} n^{-2} < \varepsilon^2 / 2$. Khi đó khoảng cách giữa hai ảnh nhỏ hơn $\varepsilon$ khi $N$ tọa độ đầu của chúng sai khác nhau ít hơn $\varepsilon / \sqrt{2N}$. Theo @thm:tcpt-homeomorphism, nó là một phép đồng phôi. Vậy tôpô tích trên $[0, 1]^{\mathbb{N}}$ đến từ một mêtric, và tính compact của $H$ trong N3 là một trường hợp của định lý Tychonoff. Chương 10 hỏi những không gian nào có một tôpô đến từ một mêtric.

## Tô màu các đồ thị vô hạn

Một đồ thị $G$ có một tập $V$ các đỉnh và một tập các cạnh, mỗi cạnh là một cặp hai đỉnh khác nhau. Một cách tô bằng $k$ màu của $G$ là một ánh xạ $c \colon V \to \{ 1, \dots, k \}$ với $c(u) \ne c(v)$ với mỗi cạnh $uv$. Với một tập $F$ các đỉnh, đồ thị con trên $F$ có các cạnh của $G$ với cả hai đầu mút trong $F$. Năm 1951, N. G. de Bruijn và P. Erdős đã chứng minh rằng các đồ thị vô hạn không mang lại trở ngại mới nào [@debruijn1951].

::: theorem thm:tych-de-bruijn-erdos (Định lý de Bruijn và Erdős)
Cho $G$ là một đồ thị và $k \ge 1$. Nếu đồ thị con trên mỗi tập hữu hạn các đỉnh có một cách tô bằng $k$ màu thì $G$ có một cách tô bằng $k$ màu.
:::

::: proof
Trang bị cho $\{ 1, \dots, k \}$ tôpô rời rạc. Không gian $X = \{ 1, \dots, k \}^V$ gồm mọi ánh xạ $V \to \{ 1, \dots, k \}$ là compact theo @thm:tych-tychonoff. Với một tập hữu hạn $F$ các đỉnh, cho $C_F$ là tập các ánh xạ có thu hẹp lên $F$ là một cách tô màu của đồ thị con trên $F$. Việc $c \in C_F$ hay không chỉ phụ thuộc vào hữu hạn giá trị $c(v)$ với $v \in F$. Vậy $C_F$ là một hợp của các tập mở cơ sở, và phần bù của nó cũng vậy: $C_F$ đóng. Nó khác rỗng, vì một cách tô màu của đồ thị con trên $F$ mở rộng được lên $V$ bằng các giá trị tùy ý bên ngoài $F$. Với các tập hữu hạn $F_1, \dots, F_n$, ta có $C_{F_1 \cup \dots \cup F_n} \subseteq C_{F_1} \cap \dots \cap C_{F_n}$, nên các tập $C_F$ có tính chất giao hữu hạn. Theo @thm:tcpt-fip, có một $c$ nằm trong mọi tập đó. Với mỗi cạnh $uv$, $c \in C_{\{ u, v \}}$ cho $c(u) \ne c(v)$. Vậy $c$ là một cách tô bằng $k$ màu của $G$.
:::

::: lean thm:tych-de-bruijn-erdos
:::

@fig:tych-colouring cho thấy một đồ thị mà định lý áp dụng được. Cách tô màu của nó dễ tìm bằng tay, nhưng với một đồ thị có không đếm được đỉnh thì không có phương pháp từng bước nào, và tính compact làm thay công việc đó.

::: figure fig:tych-colouring {fig=g1-tych-colouring width=0.95}
Một dải vô hạn các tam giác. Các đồ thị con hữu hạn của nó có các cách tô bằng 3 màu, nên theo định lý, cả dải có một cách tô như vậy. Các màu được vẽ thành một chấm đặc có màu, một chấm đen và một chấm rỗng. Khung nét đứt đánh dấu một tập hữu hạn $F$ các đỉnh; cách tô màu của dải nằm trong tập đóng $C_F$.
:::

Các tích của các không gian compact cho những kết quả khác cùng loại. Trong giải tích hàm, Tập N7 chứng minh định lý Banach-Alaoglu: hình cầu đơn vị đóng của không gian đối ngẫu của một không gian định chuẩn là compact với tôpô yếu-$*$. Chứng minh của nó đặt hình cầu này thành một tập con đóng của một tích các đoạn compact, mỗi đoạn cho một vectơ của không gian.

## Định lý compact của logic {#sec:tych-link-f2 link=F2}

F2 đã chứng minh [[propositional-compactness|định lý compact]]: một tập $\Gamma$ các [[propositional-formula|công thức mệnh đề]] là [[satisfiable-formula|thỏa được]] khi nó [[finitely-satisfiable|khả thỏa hữu hạn]]. Phương pháp của mục này cho một chứng minh với mọi tập $P$ các [[propositional-variable|biến mệnh đề]], với kích thước bất kỳ. Một [[truth-assignment|phép gán chân trị]] là một điểm của khối lập phương Cantor $\{ 0, 1 \}^P$. Một công thức $\varphi$ có hữu hạn biến, nên việc một phép gán có thỏa mãn $\varphi$ hay không chỉ phụ thuộc vào hữu hạn tọa độ. Vậy tập $M(\varphi)$ các phép gán thỏa mãn $\varphi$ là vừa mở vừa đóng. Nếu $\Gamma$ khả thỏa hữu hạn thì các tập đóng $M(\varphi)$ với $\varphi \in \Gamma$ có tính chất giao hữu hạn. Khối lập phương compact theo @thm:tych-cantor-cube, nên có một phép gán nằm trong mọi tập đó và thỏa mãn $\Gamma$.

::: check chk:tych-uses
1. Tập con nào của $\mathbb{N}$ có hàm chỉ thị nằm trong tập mở cơ sở của $\{ 0, 1 \}^{\mathbb{N}}$ cố định $a_0 = 1$ và $a_2 = 0$? Hãy cho hai tập.
2. Trong chứng minh của @thm:tych-de-bruijn-erdos, tại sao $C_F$ khác rỗng?
3. Chu trình có ba đỉnh không có cách tô bằng 2 màu. Với $k = 2$, tập $C_F$ nào là rỗng đối với nó?
:::
