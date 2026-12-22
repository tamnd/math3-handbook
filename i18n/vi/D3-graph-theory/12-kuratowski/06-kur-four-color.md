---
title: "Định lý bốn màu"
source: content/D3-graph-theory/12-kuratowski/06-kur-four-color.md
source_hash: "2b198e21"
translator: agent
reviewed_by: ""
---

D1 đã chứng minh rằng các đồ thị phẳng 5-tô màu được (@thm:five-color) và đã phát biểu rằng bốn màu là đủ (@thm:four-color). Mục này giải thích cách chứng minh định lý bốn màu được dựng lên: một danh sách các cấu hình mà mọi tam giác phân phải chứa, và một chứng minh rằng một phản ví dụ nhỏ nhất không chứa cấu hình nào trong số đó. Phần thứ nhất dùng một phương pháp đếm gọi là phóng điện. Phần thứ hai dùng xích Kempe (@def:col-kempe-chain) và một máy tính.

## Một phản ví dụ nhỏ nhất

Giả sử định lý bốn màu sai, và cho $G$ là một đồ thị phẳng không 4-tô màu được, với số đỉnh ít nhất có thể. Thêm cạnh vào $G$ cho đến khi nó là đồ thị phẳng cực đại. Một cách tô 4 màu của đồ thị lớn hơn sẽ tô màu $G$, nên đồ thị lớn hơn lại là một phản ví dụ nhỏ nhất. Do đó ta có thể lấy $G$ là một tam giác phân phẳng, với $n \ge 5$ đỉnh. Nó là 3-liên thông theo @prop:kur-triangulation-edges, và bậc nhỏ nhất $\delta$ của nó thỏa mãn $3 \le \delta \le 5$ theo @cor:col-degree-five.

Một đỉnh $v$ bậc 3 không thể xuất hiện: tô màu $G - v$ theo cách chọn $G$, và một trong bốn màu còn trống tại $v$. Một đỉnh bậc 4 cũng không thể xuất hiện. Chứng minh là lập luận xích Kempe của @thm:five-color với bốn đỉnh kề thay cho năm. Nếu các đỉnh kề $v_1, v_2, v_3, v_4$ theo thứ tự quanh $v$ dùng bốn màu, đổi màu trên xích từ $v_1$ hoặc trên xích từ $v_2$. Vậy $\delta = 5$. A. B. Kempe dừng lại ở bậc 5 năm 1879 [@kempe1879], và P. J. Heawood tìm ra lỗ hổng trong lập luận của ông năm 1890 [@heawood1890].

Các tam giác tách cũng bị loại trừ. Lập luận này là một ví dụ đầu tiên về một phép rút gọn.

::: proposition prop:kur-separating-triangle (Không có tam giác tách) {lean="none: needs the faces of plane triangulations"}
Trong một phản ví dụ nhỏ nhất $G$, mọi tam giác đều bao một mặt.
:::

::: proof
Cho $xyz$ là một tam giác không bao một mặt. Khi đó cả hai phía của tam giác đều chứa đỉnh, vì một phía không có đỉnh thì cũng không có cạnh và vì vậy là một mặt. Cho $G_1$ là tam giác cùng mọi thứ bên trong nó, và $G_2$ là tam giác cùng mọi thứ bên ngoài nó. Cả hai có ít đỉnh hơn $G$, nên cả hai có cách tô 4 màu. Tam giác nhận ba màu khác nhau trong mỗi cách tô. Đổi tên các màu của $G_2$ sao cho $x$, $y$ và $z$ nhận cùng các màu như trong $G_1$. Hai cách tô này cùng nhau tô màu $G$, một mâu thuẫn.
:::

G. D. Birkhoff mở rộng điều này năm 1913 cho các chu trình tách độ dài 4, và cho các chu trình tách độ dài 5 không bao quanh một đỉnh duy nhất [@birkhoff1913].

## Cấu hình

::: definition def:kur-configuration (Cấu hình khả quy và tập không tránh được) {lean="none: needs the faces of plane triangulations"}
Một **cấu hình** trong một tam giác phân phẳng $T$ là một chu trình $R$ của $T$, gọi là vành, cùng với các đỉnh và cạnh bên trong $R$ và bậc trong $T$ của các đỉnh trong này. Một cấu hình là một **cấu hình khả quy** nếu không có phản ví dụ nhỏ nhất nào cho định lý bốn màu chứa nó. Một tập cấu hình là một **tập không tránh được** nếu mọi tam giác phân phẳng có bậc nhỏ nhất 5 chứa một cấu hình trong tập đó.
:::

Một đỉnh bậc 4 với bốn đỉnh kề của nó làm vành là một cấu hình khả quy, như ta đã thấy. Một tập không tránh được gồm các cấu hình khả quy chứng minh định lý bốn màu: một phản ví dụ nhỏ nhất sẽ chứa một trong các cấu hình đó, và nó không thể chứa. Vậy chứng minh có hai nửa. Một nửa tìm một tập không tránh được, và nửa kia kiểm tra rằng mỗi cấu hình của tập đó là khả quy.

Để kiểm tra tính khả quy, ta lấy các cách tô 4 màu của vành $R$, sai khác một phép đổi tên các màu. Mỗi cách tô mà phần bên ngoài $R$ có thể ép buộc phải mở rộng được vào bên trong, có thể sau các phép đổi màu trên xích Kempe bên ngoài $R$. Một vành độ dài $k$ có $3^k + 3(-1)^k$ cách tô, nên một máy tính làm nửa này.

## Phóng điện

Nửa kia dựa trên một phép đếm. Gán cho mỗi đỉnh $v$ của một tam giác phân phẳng [điện tích]{.idx} $\deg(v) - 6$.

::: proposition prop:kur-charge-sum (Tổng điện tích) {lean="none: needs Euler's formula for plane triangulations"}
Trong một tam giác phân phẳng với $n$ đỉnh,
$$ \sum_{v} \bigl(\deg(v) - 6\bigr) = -12 . $$ {#eq:kur-charge}
:::

::: proof
Tổng các bậc là $2m = 2(3n - 6)$ theo @prop:kur-triangulation-edges, nên tổng là $6n - 12 - 6n = -12$.
:::

**Phóng điện** chuyển điện tích giữa các đỉnh theo các quy tắc cục bộ cố định, sao cho tổng vẫn là $-12$. Nếu các quy tắc để lại cho mọi đỉnh một điện tích ít nhất 0 trừ khi có mặt một cấu hình của một tập cho trước, thì tập này không tránh được. Đây là ví dụ đơn giản nhất, của P. Wernicke [@wernicke1904].

::: theorem thm:kur-wernicke (Định lý Wernicke) {lean="none: needs Euler's formula and a discharging argument on plane triangulations"}
Một tam giác phân phẳng có bậc nhỏ nhất 5 có một cạnh nối một đỉnh bậc 5 với một đỉnh bậc 5 hoặc 6.
:::

::: proof
Giả sử không có cạnh nào như vậy. Dùng một quy tắc: mỗi đỉnh có bậc ít nhất 7 gửi $1/5$ cho mỗi đỉnh kề bậc 5. @fig:kur-discharging cho thấy quy tắc này. Một đỉnh bậc 5 có điện tích $-1$, và cả năm đỉnh kề của nó có bậc ít nhất 7, nên nó nhận $5 \cdot 1/5$ và kết thúc với điện tích 0. Một đỉnh bậc 6 giữ điện tích 0.

Cho $v$ có bậc $d \ge 7$. Các đỉnh kề của nó nằm trên vòng liên kết của nó, một chu trình độ dài $d$, như trong chứng minh của @prop:kur-triangulation-edges. Hai đỉnh kề bậc 5 không bao giờ liên tiếp trên chu trình này, vì chúng sẽ được nối bởi một cạnh. Vậy $v$ có nhiều nhất $d/2$ đỉnh kề bậc 5, và nó kết thúc với điện tích ít nhất
$$ d - 6 - \frac{d}{10} = \frac{9d}{10} - 6 \ge \frac{63}{10} - 6 > 0 . $$
Mọi điện tích cuối cùng đều ít nhất 0, nhưng tổng của chúng là $-12$, một mâu thuẫn.
:::

::: figure fig:kur-discharging {fig=d3-kur-discharging width=0.8}
Quy tắc Wernicke. (a) Một đỉnh bậc 5, với điện tích $-1$, nhận $1/5$ từ mỗi đỉnh trong năm đỉnh kề có bậc ít nhất 7. (b) Một đỉnh bậc 7, với điện tích 1, gửi $1/5$ cho mỗi đỉnh trong ba đỉnh kề bậc 5 của nó, các đỉnh này không liên tiếp trên vòng liên kết của nó, và giữ lại $2/5$.
:::

Vậy đỉnh bậc 4, một cạnh giữa hai đỉnh bậc 5, và một cạnh giữa hai đỉnh bậc 5 và 6 tạo thành một tập không tránh được. Các chứng minh thật cần các cấu hình lớn hơn và nhiều quy tắc hơn nhiều.

## Các chứng minh

K. Appel và W. Haken hoàn thành chứng minh năm 1976 [@appel1977]. Họ dùng vài trăm quy tắc phóng điện và một tập không tránh được gồm 1936 cấu hình, và một máy tính kiểm tra tính khả quy của từng cấu hình. N. Robertson, D. Sanders, P. Seymour và R. Thomas đưa ra một chứng minh ngắn hơn trong cùng khung đó [@robertson1997].

::: theorem thm:kur-rsst (Một tập không tránh được gồm các cấu hình khả quy) {lean="none: a part of the proof of the four color theorem; its computer check is far too large for this library"}
Có một tập không tránh được gồm 633 cấu hình khả quy, mỗi cấu hình có một vành với nhiều nhất 14 đỉnh. Tập này được tìm với 32 quy tắc phóng điện.
:::

Cả hai nửa của chứng minh này được kiểm tra bởi các chương trình máy tính mà các tác giả đã công bố. Các mục tiếp theo chuyển sang các cách tô màu trên các mặt khác, nơi câu trả lời có một chứng minh ngắn, và sau đó tới chứng minh hình thức của định lý bốn màu.

Theo định lý Tait (@thm:ecol-tait), định lý bốn màu cũng nói rằng mọi đồ thị phẳng đã vẽ bậc ba không có cầu có một tô màu Tait. Đồ thị đối ngẫu của một phản ví dụ nhỏ nhất là một đồ thị bậc ba như vậy, vì các mặt của nó là tam giác.

::: check chk:kur-four-color
1. Vì sao một phản ví dụ nhỏ nhất không thể có đỉnh bậc 3?
2. Cho biết điện tích cuối cùng của một đỉnh bậc 8 có bốn đỉnh kề bậc 5 theo quy tắc Wernicke.
3. Khối hai mươi mặt có bậc nhỏ nhất 5. Nó có cạnh nào của @thm:kur-wernicke?
:::
