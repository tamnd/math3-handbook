---
title: Chia cắt lồng nhau
source: content/C3-numerical-linear-algebra/08-sparse-direct/07-spm-nested-dissection.md
source_hash: "769d345f"
translator: agent
reviewed_by: ""
---

Chia cắt lồng nhau cắt đồ thị thành hai mảnh bằng một tập nhỏ các đỉnh, đánh số tập này sau cùng, và làm như vậy với mỗi mảnh. Trên lưới, khối lượng công việc của nó là tốt nhất có thể.

## Tập tách

::: definition def:spm-separator (Tập tách đỉnh)
Cho $G$ là một đồ thị với tập đỉnh $V$. Một **tập tách đỉnh** của $G$ là một tập $S \subseteq V$ sao cho $V \setminus S$ là hợp của hai tập rời nhau $V_1$ và $V_2$ không có cạnh nào giữa $V_1$ và $V_2$.
:::

::: lean def:spm-separator
:::

Cột giữa của lưới $k \times k$ là một tập tách gồm $k$ đỉnh với hai phần, mỗi phần gần $k^{2}/2$ đỉnh.

Đánh số $V_1$ trước, rồi $V_2$, rồi $S$. Khi đó ma trận và nhân tử của nó có các dạng khối

$$A = \begin{pmatrix} A_{11} & 0 & A_{13} \\ 0 & A_{22} & A_{23} \\ A_{31} & A_{32} & A_{33} \end{pmatrix}, \qquad L = \begin{pmatrix} L_{11} & 0 & 0 \\ 0 & L_{22} & 0 \\ L_{31} & L_{32} & L_{33} \end{pmatrix}.$$ {#eq:spm-separator-blocks}

Với $i \in V_2$ và $j \in V_1$, mọi đường đi từ $i$ tới $j$ đều đi qua $S$, nên $l_{ij} = 0$. Các khối $L_{11}$ và $L_{22}$ là các nhân tử của $A_{11}$ và $A_{22}$, và chúng có thể được tính cùng lúc. Chỉ $L_{33}$ là dày đặc, và nó nhỏ khi $S$ nhỏ.

::: definition def:spm-nested-dissection (Chia cắt lồng nhau)
**Chia cắt lồng nhau** sắp thứ tự một đồ thị như sau. Tìm một tập tách $S$ với các phần $V_1$ và $V_2$. Sắp thứ tự $V_1$ rồi $V_2$ bằng chia cắt lồng nhau, và cho các đỉnh của $S$ các số cuối cùng. Một đồ thị không có cạnh nào được sắp thứ tự theo cách bất kỳ.
:::

::: lean def:spm-nested-dissection
:::

A. George đưa ra phương pháp này năm 1973 [@george1973]. Quy tắc của ta cắt một hình chữ nhật của lưới bằng cột giữa của nó khi nó rộng ít nhất bằng chiều cao, và bằng hàng giữa của nó trong trường hợp còn lại.

::: algorithm alg:spm-nested-dissection (Chia cắt lồng nhau của một lưới)
1. thủ tục ND(hình chữ nhật $R$)
2. | nếu $R$ rỗng, trả về
3. | nếu $R$ rộng ít nhất bằng chiều cao, $S \leftarrow$ cột giữa của $R$; ngược lại $S \leftarrow$ hàng giữa
4. | ND(phần của $R$ trước $S$), ND(phần của $R$ sau $S$)
5. | đánh số tiếp theo cho các đỉnh của $S$
6. ND(toàn bộ lưới $k \times k$)
:::

@fig:spm-nd-grid cho thấy ba tầng đầu tiên trên lưới $15 \times 15$.

::: figure fig:spm-nd-grid {fig=c3-spm-nd-grid width=0.8}
Các tập tách của chia cắt lồng nhau trên lưới $15 \times 15$ ở ba tầng đầu tiên. Tầng 1 là cột giữa gồm 15 điểm, được đánh số sau cùng. Tầng 2 là các hàng giữa của hai nửa, mỗi hàng 7 điểm. Tầng 3 là các cột giữa của bốn hình vuông cạnh 7, lại mỗi cột 7 điểm. $15 + 14 + 28 = 57$ điểm này để lại 8 hình chữ nhật gồm 7 hàng và 3 cột, không có cạnh nào giữa hai hình trong số đó; các tầng tiếp theo cắt chúng tiếp.
:::

Cho $k = 2^{p} - 1$. Quy tắc cắt một hình vuông cạnh $m$ thành hai hình chữ nhật gồm $m$ hàng và $w = (m - 1)/2$ cột, và cắt các hình này thành các hình vuông cạnh $w$. Vậy ở tầng $\ell = 0, \dots, p - 1$ có $4^{\ell}$ hình vuông cạnh $2^{p-\ell} - 1$.

## Số đếm cho lưới

::: lemma lem:spm-nd-boundary (Phần lấp đầy của một tập tách) {lean="none: các hình chữ nhật của phép đệ quy và các tập biên của chúng được định nghĩa bởi quá trình chạy của thuật toán trên lưới, mà Mathlib không mô hình hóa"}
Cho $R$ là một hình chữ nhật của phép đệ quy, với tập tách $S$ của nó. Cho $B(R)$ là tập các điểm lưới bên ngoài $R$ có một điểm lân cận trong $R$. Nếu $j \in S$ và $l_{ij} \ne 0$ với $i > j$, thì $i \in S \cup B(R)$.
:::

::: proof
Các đỉnh của $R$ nhận các số liên tiếp, với các đỉnh của $S$ đứng cuối. Mọi điểm của $B(R)$ nằm trong tập tách của một hình chữ nhật lớn hơn, nên nó đứng sau mọi điểm của $R$. Lấy một đường đi lấp đầy từ $j$ tới $i$. Nếu nó rời khỏi $R$, đỉnh đầu tiên của nó bên ngoài $R$ nằm trong $B(R)$ và lớn hơn $j$, nên đó là $i$. Nếu không, $i \in R$ và $i > j$, nên $i \in S$.
:::

::: theorem thm:spm-nested-dissection-grid (Chia cắt lồng nhau của lưới) {lean="none: các cận đến từ các hệ thức truy hồi trên các hình chữ nhật của phép đệ quy, dựa trên lem:spm-nd-boundary, cũng chưa được phát biểu"}
Cho $k = 2^{p} - 1$, và cho $A$ là ma trận 5 điểm của lưới $k \times k$ theo thứ tự của @alg:spm-nested-dissection. Khi đó

$$\operatorname{nnz}(L) < 8 (k + 1)^{2} \log_2 (k + 1) \quad \text{và} \quad W < 75 (k + 1)^{3}.$$
:::

::: proof
Mỗi đỉnh nằm trong một tập tách của phép đệ quy. Theo @lem:spm-nd-boundary, cột của đỉnh thứ $t$ của một tập tách gồm $s$ đỉnh có $c_j \le s - t + 1 + \lvert B(R) \rvert$.

Lấy một hình vuông $R$ cạnh $m \ge 3$, và cho $w = (m - 1)/2$. Tập tách của nó có $m$ điểm, và $\lvert B(R) \rvert \le 4m$. Các cột này cho

$$\sum_{t=1}^{m} (m - t + 1 + 4m) = \frac{m(m + 1)}{2} + 4m^{2}.$$

Mỗi hình chữ nhật trong hai hình chữ nhật có một tập tách gồm $w$ điểm và một biên gồm nhiều nhất $2m + 2w$ điểm, chúng cho nhiều nhất $\frac{w(w + 1)}{2} + w(2m + 2w)$. Với $w = (m - 1)/2$, ba tập tách của hình vuông cho nhiều nhất

$$\frac{m(m + 1)}{2} + 4m^{2} + \frac{13m^{2} - 16m + 3}{4} = 7.75\, m^{2} - 3.5\, m + 0.75 < 7.75\, m^{2}.$$

Một hình vuông cạnh 1 là một đỉnh với nhiều nhất 4 điểm biên, cho $c_j \le 5 < 7.75$. Ở tầng $\ell$ có $4^{\ell}$ hình vuông cạnh $m_\ell = 2^{p-\ell} - 1 < 2^{p-\ell}$. Vậy

$$\operatorname{nnz}(L) < \sum_{\ell=0}^{p-1} 4^{\ell} \cdot 7.75 \cdot 4^{p-\ell} = 7.75\, p\, 4^{p} = 7.75 (k + 1)^{2} \log_2 (k + 1).$$

Với khối lượng công việc, một tập tách gồm $s$ điểm với biên $b$ cho $\sum_{t=1}^{s} (s - t + 1 + b)^{2} \le s(s + b)^{2}$. Với cột của hình vuông, số này không quá $m(5m)^{2} = 25 m^{3}$. Với mỗi hình chữ nhật, $s = w < m/2$ và $s + b \le 3w + 2m < 3.5 m$, cho ít hơn $\frac{m}{2} (3.5 m)^{2} = 6.125 m^{3}$. Vậy một hình vuông cho ít hơn $37.25\, m^{3}$, và một hình vuông cạnh 1 cho $25$. Khi đó

$$W < \sum_{\ell=0}^{p-1} 4^{\ell} \cdot 37.25 \cdot 8^{p-\ell} = 37.25 \cdot 8^{p} \sum_{\ell=0}^{p-1} 2^{-\ell} < 74.5 \cdot 8^{p} = 74.5 (k + 1)^{3}.$$
:::

Vậy chia cắt lồng nhau cho $O(n \log n)$ phần tử khác không và $O(n^{3/2})$ flop, so với $n^{3/2}$ và $n^{2}$ của thứ tự băng. Các số đếm chính xác cho thấy các hằng số của chứng minh khá rộng rãi:

| $k$ | $\operatorname{nnz}(L)$, chia cắt lồng nhau | $\operatorname{nnz}(L)$, thứ tự tự nhiên | $W$, chia cắt lồng nhau |
| --- | --- | --- | --- |
| 3 | 26 | 29 | 82 |
| 7 | 288 | 349 | 1,926 |
| 15 | 2,272 | 3,389 | 29,358 |
| 31 | 14,792 | 29,821 | 349,790 |
| 63 | 85,416 | 250,109 | 3,577,502 |
| 127 | 455,560 | 2,048,509 | 33,262,270 |
| 255 | 2,299,784 | 16,581,629 | 291,440,158 |

Với $k = 255$, số đếm là $4.4 (k + 1)^{2} \log_2 (k + 1)$ và khối lượng công việc là $17.4 (k + 1)^{3}$. Thứ tự tự nhiên có số phần tử khác không gấp 7.2 lần và khối lượng công việc gấp hơn 14 lần. @fig:spm-fill-growth vẽ hai số đếm này.

::: figure fig:spm-fill-growth {fig=c3-spm-fill-growth width=0.85}
Số phần tử khác không của $L$ cho lưới $k \times k$, $k = 3, 7, \dots, 255$, trên các thang lôgarit. Thứ tự tự nhiên cho đúng $k^{3} + k - 1$, một đường thẳng có hệ số góc 3. Chia cắt lồng nhau nằm dưới cận nét đứt $8 (k + 1)^{2} \log_2 (k + 1)$, với hệ số góc gần 2. Tỉ số của hai số đếm tăng từ 1.1 tại $k = 3$ tới 7.2 tại $k = 255$.
:::

Về khối lượng công việc, không thứ tự nào khác làm tốt hơn.

::: theorem thm:spm-hmr-lower (Hoffman, Martin và Rose) {lean="none: chứng minh là một lập luận tổ hợp trên các đồ thị khử của lưới với mọi cấp, mà bài chỉ phác thảo"}
Có một hằng số $c > 0$ sao cho với mọi $k$ và mọi thứ tự của lưới $k \times k$, phép phân tích Cholesky của ma trận 5 điểm tốn ít nhất $c k^{3}$ flop.
:::

Ta không chứng minh định lý này [@hoffmanmartinrose1973]. Ở một bước nào đó của mọi phép khử, vùng đã bị khử có một biên cỡ $k$ điểm. Biên này là một clique, nên một khối dày đặc cỡ này phải được phân tích (@exr:spm-hmr).

@fig:spm-orderings so sánh bốn thứ tự trên lưới $30 \times 30$. Bậc nhỏ nhất có ít phần tử khác không hơn, nhưng không có cận nào được chứng minh. Chia cắt lồng nhau cho các khối dày đặc lớn và một cây thấp.

::: figure fig:spm-orderings {fig=c3-spm-orderings width=0.95}
Cấu trúc của $L$ cho lưới $30 \times 30$, $n = 900$, theo bốn thứ tự, cùng với số phần tử khác không: tự nhiên 27,029, Cuthill-McKee ngược 19,315, bậc nhỏ nhất 10,351, chia cắt lồng nhau 13,699. Tam giác dưới của $A$ có 2,640 phần tử khác không. Mỗi khối $3 \times 3$ của $L$ chứa một phần tử khác không được vẽ thành một ô vuông.
:::

## Siêu nút và phương pháp đa mặt trước

Theo thứ tự của @fig:spm-etree (b), các cột 6 tới 9 của $L$ tạo thành một tam giác dưới đầy. Một **siêu nút** là một tập các cột liên tiếp của $L$ có khối đường chéo đầy và có các hàng bên dưới khối giống nhau. Một chương trình lưu nó thành một mảng dày đặc với một danh sách chỉ số hàng, và dùng các phép toán dày đặc nhanh trên nó.

**Phương pháp đa mặt trước** của I. S. Duff và J. K. Reid đi lên theo cây [@duffreid1983]. Với mỗi cột $j$, nó lập một ma trận mặt trước dày đặc cấp $c_j$ từ cột $j$ của $A$ và các ma trận cập nhật của các con. Một bước khử dày đặc cho cột $j$ của $L$ và ma trận cập nhật của $j$, một phần bù Schur cho cha.

## Ma trận không đối xứng và chọn trụ ngưỡng

Với một ma trận không đối xứng xác định dương, LU cần chọn trụ. **Chọn trụ ngưỡng** chấp nhận một ứng viên $a_{ij}$ của ma trận còn lại khi

$$\lvert a_{ij} \rvert \ge \tau \max_{s} \lvert a_{sj} \rvert$$

với một tham số $0 < \tau \le 1$, thường là $\tau = 0.1$. Trong các ứng viên này, nó lấy một ứng viên có tích Markowitz nhỏ. Mỗi nhân tử có độ lớn không quá $1/\tau$, nên một bước làm các phần tử tăng nhiều nhất $1 + 1/\tau$ lần. Cấu trúc của $L$ và $U$ bây giờ phụ thuộc vào các giá trị [@davis2006, Chapter 6].

## Đồ thị, cây và tập tách trong D1 {#sec:spm-link-d1 link=D1}

Khi $G(A)$ [[connected-graph|liên thông]] (@def:connected), cây khử là một [[tree|cây]] theo nghĩa của D1 (@def:tree). Một đường đi lấp đầy là một [[graph-path|đường đi]] (@def:path) với một điều kiện trên các đỉnh trong của nó. Các tầng của Cuthill-McKee là các tầng của [[breadth-first-search|tìm kiếm theo chiều rộng]] (@alg:bfs), các đỉnh ở khoảng cách $t$ từ đỉnh xuất phát (@thm:bfs-distance). Mỗi bước khử biến các đỉnh kề của một đỉnh thành một [[clique|clique]].

Lưới là một [[planar-graph|đồ thị phẳng]] (@def:plane-graph). R. J. Lipton và R. E. Tarjan đã chỉ ra rằng mọi đồ thị phẳng đều có các tập tách gồm khoảng $\sqrt{n}$ đỉnh, như lưới có.

::: proposition prop:spm-planar-separator (Định lý tập tách phẳng) {lean="none: định lý cần đồ thị phẳng và một thuật toán thời gian tuyến tính, và Mathlib không có đồ thị phẳng"}
Mọi đồ thị phẳng có $n$ đỉnh đều có một tập tách đỉnh $S$ với $\lvert S \rvert \le 2\sqrt{2}\sqrt{n}$ mà hai phần của nó mỗi phần có nhiều nhất $2n/3$ đỉnh. Một tập tách như vậy có thể được tìm trong $O(n)$ phép toán.
:::

Ta không chứng minh định lý này [@lipton1979]. Chứng minh của nó dùng một cây tìm kiếm theo chiều rộng và công thức Euler (@thm:euler-formula), và @exr:spm-planar phác thảo nó. Với định lý này, chia cắt lồng nhau cho $O(n \log n)$ phần tử khác không và $O(n^{3/2})$ flop trên mọi đồ thị phẳng. Trên các lưới ba chiều, nó cho $O(n^{4/3})$ phần tử khác không và $O(n^{2})$ flop (@exr:spm-prove-nd-grid).

::: check chk:spm-nested-dissection
1. Vì sao các khối $L_{11}$ và $L_{22}$ của @eq:spm-separator-blocks là các nhân tử Cholesky của $A_{11}$ và $A_{22}$?
2. Trong lưới $3 \times 3$, @alg:spm-nested-dissection chọn tập tách nào trước tiên, và tập tách nào tiếp theo?
3. Một siêu nút có 20 cột và 30 hàng bên dưới khối đường chéo của nó. Nó lưu bao nhiêu số?
:::
