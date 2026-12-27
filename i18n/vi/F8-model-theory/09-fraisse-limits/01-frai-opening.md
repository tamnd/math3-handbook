---
title: "Một đồ thị từ các đồng xu"
source: content/F8-model-theory/09-fraisse-limits/01-frai-opening.md
source_hash: "c659e0c8"
translator: agent
reviewed_by: ""
---

Trong chương này, một *đồ thị* là một tập đỉnh cùng với một quan hệ đối xứng $E$ mà không đỉnh nào có quan hệ ấy với chính nó. Đó là một cấu trúc cho ngôn ngữ có một vị từ hai ngôi $E$. Một cấu trúc con của một đồ thị là một đồ thị con cảm sinh: nó giữ lại mọi cạnh giữa các đỉnh của nó.

## Đồng xu

Cho các đỉnh là các số tự nhiên $0, 1, 2, \dots$. Với mỗi cặp $i < j$, ta tung một đồng xu, và ta nối $i$ với $j$ nếu đồng xu hiện mặt ngửa. Hai người làm việc này sẽ được hai đồ thị khác nhau. Sau đây là một tính chất mà trong thực tế ta có thể coi là cả hai đồ thị đều có.

*Tính chất (\*).* Với hai tập đỉnh hữu hạn rời nhau $U$ và $V$ bất kỳ, có một đỉnh $z \notin U \cup V$ được nối với mỗi đỉnh của $U$ và không được nối với đỉnh nào của $V$.

Vì sao một đồ thị tạo bằng đồng xu lại có tính chất (*)? Ta sẽ đếm chứ không nói về xác suất. Cố định hai tập $U$ và $V$ có tổng cộng $k$ đỉnh, và xét các đồ thị với các đỉnh $0, 1, \dots, n - 1$, trong đó $n > k$ và $U \cup V$ gồm toàn các đỉnh này. Có $2^{\binom{n}{2}}$ đồ thị như thế, mỗi tập gồm các cặp đỉnh cho một đồ thị. Một đỉnh $z$ nằm ngoài $U \cup V$ là nhân chứng cho $U$ và $V$ đối với đúng một trong $2^k$ cách chọn các cạnh từ $z$ đến $U \cup V$. Các cặp nối những đỉnh $z$ khác nhau với $U \cup V$ là những cặp khác nhau, nên các cách chọn là tự do và độc lập với nhau. Do đó, số đồ thị không có nhân chứng nào nhỏ hơn $n$ là
$$ 2^{\binom{n}{2}} \left( 1 - 2^{-k} \right)^{n - k} . $$
Tỉ lệ của chúng trong tất cả các đồ thị là $(1 - 2^{-k})^{n - k}$, và tỉ lệ này dần tới $0$ khi $n$ tăng. Vậy trong hầu hết mọi đồ thị hữu hạn lớn, cặp $(U, V)$ đã cố định này có một nhân chứng. Mục 9.7 đếm cho mọi cặp cùng một lúc.

Nói theo ngôn ngữ xác suất, một đồ thị tạo bằng đồng xu có tính chất (*) với xác suất 1; tập sách này không dùng ngôn ngữ ấy, và không chứng minh nào trong chương này cần đến nó.

Một đồ thị hữu hạn không bao giờ có tính chất (*): hãy lấy $U$ là tập tất cả các đỉnh và $V$ là tập rỗng. Khi đó không có đỉnh nào nằm ngoài $U$. Vậy tính chất này nói về các đồ thị vô hạn, còn phép đếm nói rằng các đồ thị hữu hạn lớn tiến gần đến tính chất ấy.

## Vì sao hai đồ thị như thế đẳng cấu với nhau

Cho $\mathfrak{G}$ và $\mathfrak{G}'$ là hai đồ thị đếm được có tính chất (*). Ta xây dựng một đẳng cấu theo từng bước. Giả sử $p$ là một đẳng cấu giữa hai đồ thị con cảm sinh hữu hạn, và cho $a$ là một đỉnh của $\mathfrak{G}$ không thuộc miền xác định của $p$. Gọi $D$ là miền xác định của $p$, gọi $U$ là tập các điểm kề của $a$ trong $D$, và đặt $V = D \setminus U$. Theo tính chất (*) trong $\mathfrak{G}'$, có một đỉnh $b$ nằm ngoài $p(D)$, được nối với mọi đỉnh của $p(U)$ và không được nối với đỉnh nào của $p(V)$. Khi đó $p \cup \{(a, b)\}$ lại là một đẳng cấu giữa hai đồ thị con cảm sinh hữu hạn. Theo chiều ngược lại, ta cũng làm như vậy. Liệt kê cả hai tập đỉnh rồi làm luân phiên: ở các bước chẵn, thêm đỉnh đầu tiên của $\mathfrak{G}$ chưa thuộc miền xác định; ở các bước lẻ, thêm đỉnh đầu tiên của $\mathfrak{G}'$ chưa thuộc tập giá trị. Hợp của các ánh xạ này là một đẳng cấu. Đây chính là phương pháp tiến lùi của F2 (@lem:dfn-extension), và Mục 9.6 viết lại nó một cách đầy đủ.

Vậy có đúng một đồ thị đếm được có tính chất (*), sai khác một đẳng cấu. Ta gọi nó là *đồ thị ngẫu nhiên* $\mathfrak{R}$; nó còn được gọi là đồ thị Rado. Mục 9.6 nêu định nghĩa bằng ngôn ngữ của chương này.

## Các chữ số nhị phân

Có một đồ thị có tính chất (*) mà không cần đến đồng xu. Ta lại lấy các số tự nhiên làm các đỉnh. Với $i < j$, nối $i$ với $j$ nếu chữ số nhị phân của $j$ ở vị trí $2^i$ là $1$. Ta gọi đồ thị này là *đồ thị chữ số*. Chẳng hạn $5 = 2^2 + 2^0$, nên $5$ được nối với $0$ và $2$, và nó không có điểm kề nào khác nhỏ hơn $5$. @fig:frai-digits cho thấy các đỉnh từ $0$ đến $7$.

::: figure fig:frai-digits {fig=f8-frai-digits width=0.72}
Đồ thị chữ số trên các đỉnh từ $0$ đến $7$, mỗi đỉnh đi kèm các chữ số nhị phân của nó. Đồ thị này có mười hai cạnh $01$, $03$, $05$, $07$, $12$, $13$, $16$, $17$, $24$, $25$, $26$ và $27$. Hình vẽ bỏ qua các đỉnh lớn hơn; đỉnh $3$ không có thêm điểm kề nào trong các đỉnh từ $4$ đến $7$, nhưng nó được nối với đỉnh $8 + 3 = 11$ chẳng hạn.
:::

::: example ex:frai-digits-witness (Một nhân chứng trong đồ thị chữ số)
Đặt $U = \{0, 1\}$ và $V = \{2\}$. Một nhân chứng $z$ phải có chữ số $1$ ở các vị trí $2^0$ và $2^1$, và chữ số $0$ ở vị trí $2^2$, nếu $z > 2$. Số $3 = 11_2$ thỏa mãn các yêu cầu này, và nó là nhân chứng nhỏ nhất. Một quy tắc luôn dùng được là
$$ z = 2^m + \sum_{u \in U} 2^u , $$
trong đó $m$ lớn hơn mỗi phần tử của $U \cup V$. Ở đây $m = 3$ cho $z = 11 = 1011_2$, cũng là một nhân chứng. Mục 9.6 chứng minh rằng quy tắc này luôn dùng được, nên đồ thị chữ số đẳng cấu với các đồ thị tạo bằng đồng xu.
:::

Đồ thị tạo bằng đồng xu và đồ thị chữ số trông khác nhau, và trong đồ thị thứ hai không có chút ngẫu nhiên nào. Đẳng cấu giữa chúng không tường minh: nó đến từ phương pháp tiến lùi. Phần còn lại của chương hỏi xem những cấu trúc nào khác cũng xuất hiện theo cách này, từ các mảnh hữu hạn của chúng.

::: check chk:frai-opening

1. Những đỉnh nào nhỏ hơn $8$ được nối với $6$ trong đồ thị chữ số?
2. Vì sao một đồ thị có tính chất (*) có vô hạn đỉnh?
3. Trong phép đếm ở trên, với $k = 1$ và $n = 11$, các đồ thị không có nhân chứng chiếm tỉ lệ bao nhiêu?

:::
