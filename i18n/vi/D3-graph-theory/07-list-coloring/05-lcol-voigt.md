---
title: "Giới hạn của định lý"
source: content/D3-graph-theory/07-list-coloring/05-lcol-voigt.md
source_hash: "dbde24f1"
translator: agent
reviewed_by: ""
---


Định lý Thomassen cho các danh sách kích thước 5 với đồ thị phẳng, và định lý bốn màu cho 4 màu khi mọi danh sách bằng nhau. Liệu các danh sách kích thước 4 có đủ không? Năm 1993, Voigt đã chỉ ra rằng không [@voigt1993]. Ví dụ của bà có 238 đỉnh. Ta đưa ra một ví dụ nhỏ hơn, dựng từ một khối ghép theo kiểu của Gutner [@gutner1996].

## Một đồ thị phẳng không 4-chọn được

::: theorem thm:lcol-voigt (Định lý Voigt) {lean="none: needs an explicit planar graph with many vertices and a proof that it is planar"}
Tồn tại một đồ thị phẳng không 4-chọn được.
:::

Chứng minh ghép nhiều bản sao của một đồ thị phẳng đã vẽ nhỏ, gọi là khối ghép. Khối ghép có hai đỉnh $u$ và $v$ trên mặt ngoài của nó, và nó không có cách tô màu nào khi $u$ và $v$ có hai màu cho trước. @fig:lcol-voigt cho thấy khối ghép đó.

::: figure fig:lcol-voigt {fig=d3-lcol-voigt width=0.9}
Khối ghép cho các màu $a$ và $b$. Hai tam giác $x_1 x_2 x_3$ và $y_1 y_2 y_3$ được vẽ đậm. Mỗi đỉnh hiển thị danh sách của nó. Khi $u$ có màu $a$ và $v$ có màu $b$, đỉnh $w$ nhận 1 hoặc 2. Với $w = 1$, tam giác bên trái chỉ còn các màu 3 và 4, và với $w = 2$, tam giác bên phải chỉ còn 5 và 6.
:::

::: proof
Cho $a$ và $b$ là hai màu không thuộc $\{1, \dots, 6\}$. Khối ghép $G_{a,b}$ có các đỉnh $u, v, w, x_1, x_2, x_3, y_1, y_2, y_3$ và các cạnh sau:

- các tam giác $x_1 x_2 x_3$ và $y_1 y_2 y_3$;
- $w$ nối với $u$, $v$, $x_1$, $x_3$, $y_1$ và $y_3$;
- $u$ nối với $x_1$, $x_2$, $y_1$ và $y_2$;
- $v$ nối với $x_2$, $x_3$, $y_2$ và $y_3$.

Hình vẽ trong @fig:lcol-voigt cho thấy nó là đồ thị phẳng, với $u$ và $v$ trên mặt ngoài. Danh sách của bảy đỉnh khác $u$ và $v$ có kích thước 4:
$$ L(w) = \{a, b, 1, 2\}, \quad L(x_1) = \{a, 1, 3, 4\}, \quad L(x_2) = \{a, b, 3, 4\}, \quad L(x_3) = \{b, 1, 3, 4\}, $$
và $L(y_i)$ là $L(x_i)$ với 1, 3, 4 được thay bằng 2, 5, 6.

Ta chỉ ra rằng không có $L$-tô màu nào của $G_{a,b}$ cho $u$ màu $a$ và $v$ màu $b$. Đỉnh $w$ kề với $u$ và $v$, nên màu của nó là 1 hoặc 2. Cho nó là 1. Đỉnh $x_1$ kề với $u$ và $w$, nên nó không thể nhận $a$ hay 1. Đỉnh $x_2$ kề với $u$ và $v$, nên nó không thể nhận $a$ hay $b$. Đỉnh $x_3$ kề với $v$ và $w$, nên nó không thể nhận $b$ hay 1. Như vậy cả ba đỉnh của tam giác $x_1 x_2 x_3$ đều phải nhận màu từ $\{3, 4\}$, và điều này không thể. Nếu $w$ có màu 2, cùng lập luận đó đúng với tam giác $y_1 y_2 y_3$ và các màu 5 và 6.

Bây giờ cho $P = \{7, 8, 9, 10\}$. Với mỗi cặp có thứ tự trong 12 cặp $(a, b)$ gồm hai màu khác nhau từ $P$, lấy một bản sao của $G_{a,b}$. Dán cả 12 bản sao tại $u$ và tại $v$, và thêm cạnh $uv$. Kết quả $H$ có $2 + 12 \cdot 7 = 86$ đỉnh. Nó là đồ thị phẳng: vẽ mỗi bản sao trong một miền riêng của nó giữa $u$ và $v$, các miền nằm cạnh nhau, và vẽ cạnh $uv$ trong một miền nữa. Cho $u$ và $v$ danh sách $P$, và cho các đỉnh khác của mỗi bản sao danh sách của chúng từ khối ghép.

Mọi danh sách của $H$ có kích thước 4. Trong một $L$-tô màu của $H$, hai đỉnh kề nhau $u$ và $v$ nhận hai màu khác nhau $a$ và $b$ từ $P$. Khi đó bản sao của $G_{a,b}$ không có cách tô màu nào, như ta đã chỉ ra. Vậy $H$ không 4-chọn được.
:::

Một phép tìm kiếm trong `examples/D3/listcolor` xác nhận rằng khối ghép không có cách tô màu nào với $u = a$ và $v = b$, nhưng có một cách tô màu với $u = b$ và $v = a$. Vì vậy $H$ cần một bản sao cho mỗi cặp có thứ tự.

## Các đồ thị không có tam giác

Đồ thị $H$ có nhiều tam giác, và lập luận cần đến chúng: mỗi khối ghép kết thúc bằng một tam giác với hai màu. Các đồ thị phẳng không có tam giác có ít cạnh hơn, và chúng cần các danh sách ngắn hơn. Kratochvíl và Tuza đã ghi nhận cận sau [@kratochvil1994].

::: proposition prop:lcol-triangle-free (Các đồ thị phẳng không có tam giác) {lean="none: needs Euler's formula for plane graphs, which Mathlib does not have"}
Mọi đồ thị phẳng không có tam giác đều 4-chọn được.
:::

::: proof
Cho $H$ là một đồ thị con của một đồ thị như vậy. Nó là đồ thị phẳng và không có tam giác. Ta chỉ ra rằng $H$ có một đỉnh bậc nhiều nhất 3. Lấy một thành phần liên thông của $H$. Nếu nó có nhiều nhất hai đỉnh, các bậc của nó nhiều nhất là 1. Trái lại, @prop:planar-edge-bound cho $m \le 2n - 4$ với nó, nên tổng các bậc của nó nhiều nhất là $4n - 8 < 4n$, và có một đỉnh bậc nhiều nhất 3. Vậy đồ thị là 3-suy biến (@def:vcol-degenerate), số tô màu của nó nhiều nhất là 4, và @prop:lcol-choice-bounds cho khẳng định.
:::

Voigt cũng tìm ra một đồ thị phẳng không có tam giác mà không 3-chọn được, nên cận 4 không thể cải thiện. Theo định lý Grötzsch, các đồ thị này 3-tô màu được, nên ở đây một lần nữa các danh sách cần nhiều màu hơn.

## Định hướng và định lý Alon-Tarsi

Một đồ thị phẳng hai phía không có tam giác, nên nó 4-chọn được. Một phương pháp thứ ba cho các danh sách kích thước 3 với nó. Phương pháp này dùng các đồ thị có hướng (@def:kcon-directed-graph).

::: definition def:lcol-orientation (Định hướng)
Một **định hướng** của một đồ thị $G$ là một đồ thị có hướng $D$ trên $V(G)$ có, với mỗi cạnh $uv$ của $G$, đúng một trong hai cung $uv$ và $vu$, và không có cung nào khác. Ta viết $\deg^{+}_D(v)$ cho bậc ra của $v$ trong $D$.
:::

::: lean def:lcol-orientation
:::

Cận $\operatorname{ch}(G) \le \operatorname{col}(G)$ của @prop:lcol-choice-bounds dùng một thứ tự của các đỉnh, và mỗi đỉnh chỉ thấy các đỉnh đứng trước. Một định hướng là một công cụ tổng quát hơn. Định hướng mỗi cạnh từ đầu mút đứng sau tới đầu mút đứng trước. Khi đó $\deg^{+}_D(v)$ là số láng giềng đứng trước, và các danh sách kích thước $\deg^{+}_D(v) + 1$ là đủ. Một định hướng xuất phát từ một thứ tự không có chu trình có hướng nào. Alon và Tarsi đã tìm ra một điều kiện cho phép có chu trình có hướng [@alon1992].

Một [đồ thị con Euler]{.idx} của $D$ là một tập $F$ các cung trong đó mỗi đỉnh là đuôi của số cung bằng số cung mà nó là đầu. Tập rỗng là một đồ thị con như vậy. Gọi $F$ là chẵn hay lẻ tùy theo $|F|$ chẵn hay lẻ.

::: theorem thm:lcol-alon-tarsi (Định lý Alon-Tarsi) {lean="none: Mathlib has the Combinatorial Nullstellensatz, but the graph polynomial and the count of Eulerian subgraphs are a long proof"}
Cho $D$ là một định hướng của $G$, và cho số đồ thị con Euler chẵn của $D$ khác số đồ thị con Euler lẻ. Cho $L$ là một phép gán danh sách với $|L(v)| > \deg^{+}_D(v)$ với mọi đỉnh $v$. Khi đó $G$ có một $L$-tô màu.
:::

Chứng minh nghiên cứu đa thức $\prod (x_u - x_v)$ lấy trên các cung $uv$ của $D$. Ta không trình bày nó ở đây; nó nằm trong [@alon1992].

Nếu $D$ không có chu trình có hướng nào, thì tập rỗng là đồ thị con Euler duy nhất của nó. Có một đồ thị con chẵn và không có đồ thị con lẻ nào, và định lý lại cho cận tham lam. Với một đồ thị hai phía, mọi đồ thị con Euler là hợp của các chu trình có hướng không có cung chung, và mỗi chu trình có độ dài chẵn. Vậy mọi đồ thị con Euler đều chẵn, không có đồ thị con lẻ nào, và định lý áp dụng được cho mọi định hướng.

::: corollary cor:lcol-planar-bipartite (Các đồ thị phẳng hai phía) {lean="none: needs Euler's formula for plane graphs and the Alon-Tarsi theorem"}
Mọi đồ thị phẳng hai phía đều 3-chọn được.
:::

::: proof
Cho $G$ là đồ thị phẳng và hai phía. Theo đoạn vừa rồi, chỉ cần tìm một định hướng với $\deg^{+}_D(v) \le 2$ với mọi đỉnh. Một đồ thị con có $n'$ đỉnh có ít hơn $2n'$ cạnh. Để thấy điều này, áp dụng @prop:planar-edge-bound cho mỗi thành phần liên thông có ít nhất ba đỉnh, thành phần đó không có tam giác, và lưu ý rằng một thành phần nhỏ hơn có nhiều nhất một cạnh. Như vậy mọi tập $S$ khác rỗng các cạnh gặp nhiều hơn $|S|/2$ đỉnh. Bây giờ cho mỗi đỉnh hai chỗ. Theo @thm:hall, có một cặp ghép gửi mỗi cạnh tới một chỗ tại một trong hai đầu mút của nó, và ta định hướng mỗi cạnh ra xa đầu mút đó. @exr:lcol-planar-bipartite yêu cầu các chi tiết.
:::

::: check chk:lcol-voigt
1. Trong khối ghép, cho $u$ màu $b$ và $v$ màu $a$. Hãy tìm một $L$-tô màu.
2. Vì sao đồ thị $H$ cần cạnh $uv$?
3. Chứng minh rằng chu trình độ dài 4 có một định hướng với các bậc ra nhiều nhất là 1, và dùng định lý Alon-Tarsi để chỉ ra rằng nó 2-chọn được.
:::
