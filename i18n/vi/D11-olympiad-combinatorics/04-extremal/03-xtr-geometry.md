---
title: "Các đối tượng cực hạn trong hình học"
source: content/D11-olympiad-combinatorics/04-extremal/03-xtr-geometry.md
source_hash: "97b39413"
translator: agent
reviewed_by: ""
---

Một tập hữu hạn các điểm trong mặt phẳng cho hữu hạn cặp, tam giác và đường thẳng. Vậy có một cặp điểm gần nhau nhất, một tam giác có diện tích lớn nhất, một điểm thấp nhất và một điểm xa nhất về bên trái. Mỗi thứ này là một ứng viên cho bước 1 của nguyên lý cực hạn. Mục này dùng cặp gần nhau nhất hai lần, đầu tiên trong một câu đố và sau đó trong định lý ở phần mở đầu chương.

## Cặp gần nhau nhất

::: example ex:xtr-pie (Trận ném bánh)
Một số lẻ người đứng trên một cánh đồng, và khoảng cách giữa hai người bất kỳ đều khác nhau. Khi có hiệu lệnh, mỗi người ném một chiếc bánh vào người gần mình nhất. Chứng minh rằng có ít nhất một người không bị ném trúng.
:::

Ta chứng minh điều này bằng quy nạp theo số lẻ $n$ người. Với $n = 1$ không ai ném, và người duy nhất trên cánh đồng vẫn khô ráo. Cho $n \ge 3$, và cho $A$ và $B$ là cặp gần nhau nhất, ở khoảng cách nhỏ nhất trong tất cả. Khi đó $B$ gần $A$ nhất và $A$ gần $B$ nhất, nên $A$ và $B$ ném vào nhau. Có hai trường hợp.

- Một người khác ném vào $A$ hoặc vào $B$. Khi đó $A$ và $B$ cùng nhận ít nhất ba trong $n$ chiếc bánh, và $n - 2$ người còn lại nhận nhiều nhất $n - 3$ chiếc. Vậy một người trong số họ không bị ném trúng.
- Không ai khác ném vào $A$ hoặc $B$. Khi đó $n - 2$ người còn lại ném lẫn nhau, mỗi người vào người gần nhất trong nhóm nhỏ hơn. Vì $n - 2$ lẻ, giả thiết quy nạp cho một người trong nhóm nhỏ hơn không bị ném trúng.

@fig:xtr-closest-pair vẽ bảy người. Cặp gần nhau nhất ném vào nhau, và ba người vẫn khô ráo.

::: figure fig:xtr-closest-pair {fig=d11-xtr-closest-pair}
Bảy người trên một cánh đồng, với mọi khoảng cách đều khác nhau. Mỗi mũi tên đi từ một người tới người gần nhất. Cặp gần nhau nhất, ở góc dưới bên trái, ném vào nhau. Ba chấm rỗng không nhận chiếc bánh nào.
:::

Cặp gần nhau nhất là đối tượng đúng vì nó là một cặp mà phần còn lại của cánh đồng không thể làm xáo trộn. Hai thành viên của nó là mục tiêu của nhau, bất kể những người khác làm gì, và bài toán thu nhỏ đi hai người.

## Các đường thẳng qua hai điểm

Với một điểm $P$ và một đường thẳng $\ell$, khoảng cách $d(P, \ell)$ là khoảng cách nhỏ nhất từ $P$ tới một điểm của $\ell$. Nó đạt được tại chân $Q$ của đường vuông góc hạ từ $P$ xuống $\ell$, và nó bằng $0$ chỉ khi $P$ nằm trên $\ell$. Với một tập hữu hạn $S$ các điểm, một đường thẳng chứa ít nhất hai điểm của $S$ là một đường thẳng của $S$. Một đường thẳng của $S$ chứa đúng hai điểm của $S$ là một đường thẳng thường.

::: theorem thm:xtr-sylvester-gallai (Định lý Sylvester-Gallai)
Cho $S$ là một tập hữu hạn các điểm trong mặt phẳng, không cùng nằm trên một đường thẳng. Khi đó $S$ có một đường thẳng thường.
:::

Trước chứng minh, đây là một số khởi đầu sai. Một cặp điểm gần nhau nhất không dùng được: đường thẳng qua nó có thể chứa một điểm thứ ba ở xa hơn. Một đường thẳng của $S$ có ít điểm của $S$ nhất là thứ ta muốn, nhưng không gì cho ta biết ít nhất là 2. Lựa chọn của Kelly đo một điểm so với một đường thẳng. Xét mọi cặp $(P, \ell)$ trong đó $\ell$ là một đường thẳng của $S$ và $P$ là một điểm của $S$ không nằm trên $\ell$. Vì các điểm không cùng nằm trên một đường thẳng, có ít nhất một cặp như vậy, và có hữu hạn cặp. Lấy một cặp có khoảng cách $d(P, \ell)$ nhỏ nhất. Trong @fig:xtr-opening cặp này là trọng tâm và đường thẳng qua hai trung điểm, ở khoảng cách $\frac56$.

::: proof
Cho $(P, \ell)$ có khoảng cách nhỏ nhất trong mọi cặp như vậy, và cho $Q$ là chân đường vuông góc hạ từ $P$ xuống $\ell$. Giả sử $\ell$ chứa ít nhất ba điểm của $S$. Điểm $Q$ cắt $\ell$ thành hai nửa đường thẳng đóng, và mỗi điểm trong ba điểm nằm trên một trong hai nửa đó, nên hai trong số các điểm nằm trên cùng một nửa đường thẳng. Gọi chúng là $A$ và $B$, với $B$ gần $Q$ hơn; có thể $B = Q$. Cho $m$ là đường thẳng qua $P$ và $A$. Nó là một đường thẳng của $S$, và $B$ không nằm trên nó, vì $m$ chỉ cắt $\ell$ tại $A$.

Các điểm của đoạn thẳng từ $Q$ tới $A$ tiến gần hơn tới đường thẳng $m$ khi chúng di chuyển về phía $A$, nơi khoảng cách bằng 0. Vậy $d(B, m) \le d(Q, m)$. Tam giác $PQA$ vuông tại $Q$, và $d(Q, m)$ là đường cao của nó ứng với cạnh $PA$. Hai lần diện tích tam giác là $|PQ| \cdot |QA| = |PA| \cdot d(Q, m)$, nên
$$ d(Q, m) = |PQ| \cdot \frac{|QA|}{|PA|} < |PQ| , $$
vì $|QA| < |PA|$. Tổng hợp lại, $d(B, m) < |PQ| = d(P, \ell)$, và cặp $(B, m)$ gần hơn $(P, \ell)$. Điều này mâu thuẫn với cách chọn $(P, \ell)$. Vậy $\ell$ chứa đúng hai điểm của $S$.
:::

@fig:xtr-kelly vẽ cả hai trường hợp của chứng minh. Bên trái, $B$ nằm ngặt giữa $Q$ và $A$; bên phải, $B$ là chân $Q$. Trong cả hai, đoạn đậm ngắn từ $B$ tới $m$ ngắn hơn $PQ$.

::: figure fig:xtr-kelly {fig=d11-xtr-kelly}
Bước của chứng minh của Kelly. Trái: đường thẳng $\ell$ chứa ba điểm $C$, $B$, $A$, và $B$ nằm giữa chân $Q$ và $A$. Phải: $B$ là chân $Q$. Trong cả hai hình, khoảng cách từ $B$ tới đường thẳng $m = PA$ nhỏ hơn $|PQ|$.
:::

Chứng minh dùng hai sự thật của mặt phẳng thực: khoảng cách, và thứ tự của các điểm trên một đường thẳng, cho phép ta tìm hai điểm ở cùng một phía của $Q$. Cả hai đều cần thiết. Trong mặt phẳng số phức có chín điểm sao cho mọi đường thẳng qua hai trong số chúng đều chứa một điểm thứ ba, @exr:xtr-hesse. Vậy định lý là một sự thật về các số thực, và không chứng minh nào có thể tránh chúng.

Định lý có một dạng đếm, do de Bruijn và Erdős. Một tập gồm $n \ge 3$ điểm, không cùng nằm trên một đường thẳng, có ít nhất $n$ đường thẳng. Chứng minh bằng quy nạp, và bước quy nạp bỏ đi một điểm của một đường thẳng thường, @exr:xtr-de-bruijn-erdos.

## Các lựa chọn cực hạn khác

Một tam giác có diện tích lớn nhất là đối tượng đúng cho nhiều câu hỏi về diện tích, như trong @exr:xtr-area-four. Một điểm thấp nhất của một tập, hoặc một điểm xa nhất về bên trái, nằm trên biên của đa giác lồi nhỏ nhất chứa tập đó. Từ nó, mọi điểm khác nằm trong một nửa mặt phẳng, nên chúng có thể được sắp xếp theo góc, như trong @exr:xtr-polygon.

::: check chk:xtr-geometry
1. Với bốn người ở bốn góc của một hình chữ nhật dài và hẹp, các khoảng cách không khác nhau hết. Dịch chuyển mọi người một chút để chúng khác nhau, và kiểm tra rằng ai cũng có thể bị ném trúng.
2. Tìm các đường thẳng thường của bốn đỉnh của một hình vuông cùng với tâm của nó.
3. Trong chứng minh của @thm:xtr-sylvester-gallai, vì sao $(B, m)$ là một trong các cặp mà lựa chọn được thực hiện trong số đó?
:::
