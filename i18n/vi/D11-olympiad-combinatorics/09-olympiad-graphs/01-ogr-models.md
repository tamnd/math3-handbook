---
title: "Mô hình hóa bằng đồ thị"
source: content/D11-olympiad-combinatorics/09-olympiad-graphs/01-ogr-models.md
source_hash: "ce36d944"
translator: agent
reviewed_by: ""
---

Một bài toán Olympic về đồ thị hiếm khi nói “đồ thị”. Nó nói về những người quen nhau, các thành phố có chuyến bay, những người chơi gặp nhau hoặc các ủy ban có chung thành viên. Bước đầu tiên là một lựa chọn: những gì là đỉnh, và quan hệ nào cho các cạnh. Một lựa chọn tốt biến bài toán thành một câu hỏi về bậc, đường đi hoặc chu trình, và D1 có công cụ cho những câu hỏi này. Một lựa chọn kém che giấu cấu trúc. Mục này trình bày bước đó trên bốn bài toán.

## Đỉnh, cạnh và bậc

Một [[simple-graph|đồ thị]] có một tập đỉnh và một tập cạnh, và mỗi cạnh nối hai đỉnh khác nhau. [[vertex-degree|Bậc]] $\deg(v)$ của một đỉnh $v$ là số cạnh tại $v$. Bổ đề bắt tay (@thm:handshake) đếm theo hai cách các cặp gồm một đỉnh và một cạnh tại đỉnh đó:
$$ \sum_{v} \deg(v) = 2e , $$ {#eq:ogr-handshake}
trong đó $e$ là số cạnh. Vậy tổng các bậc là số chẵn, và số đỉnh bậc lẻ là số chẵn (@thm:odd-degree-even). Tính chẵn lẻ này thường là toàn bộ lời giải.

::: example ex:ogr-nine-people (Chín người, mỗi người ba bạn)
Trong một bữa tiệc, có thể nào mỗi người trong chín người quen đúng ba người khác không? Lấy mọi người làm đỉnh và nối hai người quen nhau. Mỗi bậc sẽ bằng 3, và tổng các bậc sẽ là $9 \cdot 3 = 27$. Tổng này lẻ, nên @eq:ogr-handshake loại trừ điều đó. Mỗi người trong chín người có thể quen đúng bốn người khác: xếp họ ngồi quanh một bàn tròn, và cho mỗi người quen hai người ngồi cạnh ở mỗi bên.
:::

Các đỉnh không nhất thiết là con người. Đôi khi con người là các cạnh.

::: example ex:ogr-committees (Các ủy ban có chung một thành viên)
Một câu lạc bộ có năm ủy ban. Hai ủy ban bất kỳ có đúng một thành viên chung, và mỗi thành viên ở trong đúng hai ủy ban. Câu lạc bộ có bao nhiêu thành viên? Lấy các ủy ban làm đỉnh, và vẽ một cạnh cho mỗi thành viên, giữa hai ủy ban của thành viên đó. Hai ủy ban có chung đúng một thành viên, nên hai đỉnh bất kỳ được nối bởi đúng một cạnh. Đồ thị là [[complete-graph|đồ thị đầy đủ]] $K_5$, và câu lạc bộ có $\binom{5}{2} = 10$ thành viên. Mỗi ủy ban có $\deg(v) = 4$ thành viên. Với $k$ ủy ban, cùng mô hình cho $\binom{k}{2}$ thành viên và $k - 1$ thành viên trong mỗi ủy ban.
:::

Nếu lấy các thành viên làm đỉnh, điều kiện thứ hai chỉ nói rằng mỗi thành viên nằm trong hai trong năm tập, và phép đếm khó thấy hơn. Trong mô hình lấy các ủy ban làm đỉnh, mỗi điều kiện của bài toán là một tính chất của đồ thị.

## Bốn quân mã

Câu đố tiếp theo đã có từ nhiều thế kỷ. Các nước đi của nó trông rối rắm trên bàn cờ, và một đồ thị gỡ rối chúng.

::: example ex:ogr-knights (Bốn quân mã trên một bàn cờ nhỏ)
Trên một bàn cờ ba nhân ba ô, hai quân mã trắng đứng ở hai góc trên và hai quân mã đen ở hai góc dưới, như ở bên trái của @fig:ogr-model. Một nước đi đưa một quân mã theo nước đi của quân mã đến một ô trống. Cần bao nhiêu nước đi để đổi chỗ các quân mã trắng và các quân mã đen?
:::

Lấy chín ô làm đỉnh, và nối hai ô cách nhau một nước đi của quân mã. Một quân mã ở ô giữa $(1, 1)$ không có nước đi nào ở lại trên bàn cờ, nên ô giữa là một đỉnh không có cạnh. Mỗi ô trong tám ô bên ngoài có đúng hai nước đi của quân mã, và các nước đi tạo thành một chu trình:
$$ (0, 0) \to (1, 2) \to (2, 0) \to (0, 1) \to (2, 2) \to (1, 0) \to (0, 2) \to (2, 1) \to (0, 0) . $$
Bên phải của @fig:ogr-model vẽ chu trình này thành một hình bát giác đều. Đánh số các ô của nó là $0, 1, \dots, 7$ theo thứ tự này. Các quân mã đen đứng ở $0$ và $2$, và các quân mã trắng ở $4$ và $6$.

::: figure fig:ogr-model {fig=d11-ogr-model}
Trái: bàn cờ với các quân mã trắng (rỗng) ở hai góc trên và các quân mã đen (đặc) ở hai góc dưới. Các đường thẳng nối tâm của các ô cách nhau một nước đi của quân mã. Phải: cùng đồ thị đó vẽ thành một chu trình tám ô. Các quân mã đứng cách một ô, theo thứ tự đen, đen, trắng, trắng.
:::

Trên chu trình, một nước đi đưa một quân mã đến một ô bên cạnh, và chỉ khi ô đó trống. Vậy hai quân mã không bao giờ vượt qua nhau, và thứ tự của bốn quân mã quanh chu trình không bao giờ thay đổi. Gọi các quân mã là $k_1, k_2, k_3, k_4$, tại các ô $0, 2, 4, 6$. Cuối cùng, các quân mã đen $k_1$ và $k_2$ đứng tại các ô $4$ và $6$. Thứ tự quanh chu trình vẫn là $k_1, k_2, k_3, k_4$, nên $k_1$ kết thúc tại $4$, $k_2$ tại $6$, $k_3$ tại $0$ và $k_4$ tại $2$. Mỗi quân mã đi bốn ô quanh chu trình, khoảng cách lớn nhất trên một chu trình độ dài 8. Vậy cần ít nhất $4 \cdot 4 = 16$ nước đi.

Mười sáu nước đi là đủ. Đưa $k_4$ tiến một ô, từ $6$ đến $7$, rồi $k_3$ từ $4$ đến $5$, rồi $k_2$ và sau đó $k_1$. Mỗi quân mã đi vào một ô mà quân mã phía trước vừa rời đi một nước trước đó. Bốn vòng như vậy đưa mọi quân mã tiến bốn ô. Chương trình đứng sau @fig:ogr-model xác nhận cả hai cận bằng một phép tìm kiếm theo chiều rộng. Trong 420 vị trí của hai quân mã trắng và hai quân mã đen trên các ô bên ngoài, 280 vị trí đạt được, và việc đổi chỗ cần 16 nước đi.

## Hai bước là đủ

Mô hình cuối cùng của mục này mang hương vị cực hạn. Viết $\delta(G)$ cho bậc nhỏ nhất của một đồ thị $G$.

::: proposition prop:ogr-close (Một lần đổi máy bay)
Một quốc gia có $n \ge 2$ thành phố. Mỗi thành phố có chuyến bay thẳng, theo cả hai chiều, đến ít nhất $(n - 1)/2$ thành phố khác. Khi đó hai thành phố bất kỳ được nối bởi một chuyến bay thẳng hoặc bởi một lộ trình với đúng một lần đổi máy bay.
:::

::: proof
Lấy các thành phố làm đỉnh và các chuyến bay thẳng làm cạnh, nên $\delta(G) \ge (n - 1)/2$. Cho $u$ và $v$ là hai thành phố không có chuyến bay thẳng. Các láng giềng của $u$ và các láng giềng của $v$ nằm trong số $n - 2$ thành phố còn lại, vì $u$ và $v$ không phải là láng giềng của nhau. Gộp lại, chúng có ít nhất $(n - 1)/2 + (n - 1)/2 = n - 1 > n - 2$ phần tử. Theo nguyên lý chuồng bồ câu, có một thành phố $w$ là láng giềng của cả hai. Lộ trình $u \to w \to v$ có một lần đổi máy bay.
:::

::: lean prop:ogr-close
:::

Cận này không thể hạ xuống nhiều. Với $n$ chẵn, chia các thành phố thành hai nhóm gồm $n/2$ thành phố, với chuyến bay thẳng giữa hai thành phố bất kỳ cùng nhóm và không có chuyến bay nào giữa hai nhóm. Mỗi thành phố có $n/2 - 1$ chuyến bay, và không có lộ trình nào nối hai nhóm. Theo ngôn ngữ của D1, @prop:ogr-close nói rằng đồ thị là [[connected-graph|liên thông]] và hai đỉnh bất kỳ cách nhau nhiều nhất 2.

Cùng kiểu đếm đó chứng minh một sự kiện từ D1: trong mỗi đồ thị có $n \ge 2$ đỉnh, có hai đỉnh cùng bậc (@exr:graph-same-degree). Cả hai chứng minh đều so sánh số giá trị có thể có với số đối tượng phải nhận các giá trị đó.

::: check chk:ogr-models
1. Có thể nào mỗi người trong bảy người quen đúng ba người khác không? Còn với tám người thì sao?
2. Trong @ex:ogr-committees với sáu ủy ban, câu lạc bộ có bao nhiêu thành viên, và mỗi ủy ban có bao nhiêu người?
3. Trong @ex:ogr-knights, hai ô nào ở cạnh ô $(0, 0)$ trên chu trình? Vì sao không quân mã nào từng đứng ở ô giữa?
4. Chu trình $C_6$ có sáu đỉnh, mỗi đỉnh bậc 2. Tìm hai đỉnh cách nhau 3. Vì sao điều này không mâu thuẫn với @prop:ogr-close?
:::
