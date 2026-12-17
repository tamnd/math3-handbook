---
title: Một tam giác từ ba cạnh
source: content/S12-geometry-and-transformations/03-ruler-and-compass/02-ruc-three-sides.md
source_hash: "9bd39628"
translator: agent
reviewed_by: ""
---

Hai người làm vườn ở phần mở đầu đã dựng một tam giác từ ba độ dài. Trên giấy, bạn làm điều tương tự với compa thay cho dây, và bạn tìm ra ba độ dài nào không tạo thành tam giác nào cả.

## Ba cạnh, ba bước

Giả sử bạn muốn có một tam giác với các cạnh 6 cm, 5 cm và 4 cm. @fig:ruc-sss-steps cho thấy các bước.

::: figure fig:ruc-sss-steps {fig=s12-ruc-sss-steps width=0.95}
(a) Vẽ cạnh AB dài 6 cm. (b) Vẽ một cung tâm A bán kính 5 cm. (c) Vẽ một cung tâm B bán kính 4 cm. Hai cung cắt nhau tại C. Nối C với A và với B.
:::

::: example ex:ruc-sss (Một tam giác với các cạnh 6 cm, 5 cm và 4 cm)
Bước 1. Vẽ một đường thẳng, đánh dấu một điểm $A$ trên nó, và sao chép độ dài 6 cm từ $A$ dọc theo đường thẳng. Gọi đầu mút là $B$.

Bước 2. Mở compa 5 cm. Đặt mũi nhọn tại $A$ và vẽ một cung phía trên đường thẳng.

Bước 3. Mở compa 4 cm. Đặt mũi nhọn tại $B$ và vẽ một cung cắt cung thứ nhất. Gọi giao điểm là $C$.

Bước 4. Vẽ các đoạn thẳng $AC$ và $BC$.

Vì sao cách này đúng: $C$ nằm trên đường tròn tâm $A$ bán kính 5 cm, nên $AC = 5$ cm. Nó cũng nằm trên đường tròn tâm $B$ bán kính 4 cm, nên $BC = 4$ cm. Và $AB = 6$ cm theo Bước 1.
:::

Hãy đo các góc của tam giác của bạn bằng thước đo góc. Bạn sẽ được khoảng $83^\circ$, $56^\circ$ và $41^\circ$, và ba góc có tổng bằng $180^\circ$, như Chương 2 đã chứng minh cho mọi tam giác.

Hai đường tròn cắt nhau hai lần: một lần phía trên đường thẳng $AB$ và một lần phía dưới. @fig:ruc-two-triangles cho thấy cả hai giao điểm, $C$ và $C'$.

::: figure fig:ruc-two-triangles {fig=s12-ruc-two-triangles width=0.55}
Hai cung cắt nhau tại C phía trên AB và tại C' phía dưới AB. Các tam giác ABC và ABC' có cùng ba cạnh. Nếu bạn gấp tờ giấy theo AB, tam giác này nằm chồng lên tam giác kia.
:::

Nếu bạn gấp tờ giấy theo đường thẳng $AB$, điểm $C'$ rơi vào $C$, và hai tam giác chồng khít lên nhau. Vì vậy giao điểm thứ hai cho cùng một tam giác ở một vị trí mới. Chương 4 gọi việc gấp như vậy là một phép lật, và Chương 5 chứng minh rằng hai tam giác có cùng ba cạnh thì luôn có cùng các góc. Vì vậy ba độ dài xác định hình dạng và kích thước của một tam giác.

## Phép dựng hình đầu tiên của Euclid

Nhà toán học Hy Lạp Euclid đã viết cuốn *Cơ sở* cách đây khoảng 2300 năm. Phép dựng hình đầu tiên của nó dựng một tam giác có ba cạnh bằng nhau trên một đoạn thẳng cho trước [@joyce1996c]. @fig:ruc-equilateral cho thấy phép dựng đó.

::: figure fig:ruc-equilateral {fig=s12-ruc-equilateral width=0.6}
Đường tròn tâm A đi qua B và đường tròn tâm B đi qua A cắt nhau tại C. Ba cạnh AB, BC và CA có cùng độ dài, bằng bán kính của cả hai đường tròn.
:::

::: proposition prop:ruc-equilateral (Một tam giác đều trên một đoạn thẳng)
Cho $AB$ là một đoạn thẳng. Vẽ đường tròn tâm $A$ đi qua $B$ và đường tròn tâm $B$ đi qua $A$, và gọi $C$ là một điểm mà chúng cắt nhau. Khi đó tam giác $ABC$ là tam giác đều.
:::

::: proof
Điểm $C$ nằm trên đường tròn tâm $A$ bán kính $AB$. Vì vậy $AC = AB$. Điểm $C$ cũng nằm trên đường tròn tâm $B$ bán kính $BA$. Vì vậy $BC = BA$. Do đó $AC$, $BC$ và $AB$ đều có độ dài $AB$, và tam giác $ABC$ là tam giác đều.
:::

Chứng minh chỉ dùng định nghĩa của đường tròn, hai lần. Với @prop:ruc-equilateral, bạn có một góc $60^\circ$ mà không cần thước đo góc, vì mỗi góc của một tam giác đều bằng $60^\circ$. Chương 2 chứng minh điều này, và @sec:ruc-perpendiculars dùng nó.

## Khi không có tam giác

Bây giờ hãy thử các độ dài 2 cm, 3 cm và 6 cm. Vẽ $AB = 6$ cm, một cung tâm $A$ bán kính 2 cm, và một cung tâm $B$ bán kính 3 cm. Hai cung không bao giờ gặp nhau, như trong @fig:ruc-no-triangle (a). Hai cạnh ngắn cộng lại dài 5 cm, và chúng không thể vươn qua 6 cm.

::: figure fig:ruc-no-triangle {fig=s12-ruc-no-triangle width=0.9}
(a) Với AB = 6 cm và các bán kính 2 cm và 3 cm, hai đường tròn không gặp nhau. (b) Với AB = 7 cm và các bán kính 3 cm và 4 cm, hai đường tròn tiếp xúc nhau tại một điểm T của đoạn thẳng AB.
:::

Tiếp theo hãy thử 3 cm, 4 cm và 7 cm. Các đường tròn tâm $A$ và tâm $B$ tiếp xúc nhau tại một điểm $T$, và $T$ nằm trên đoạn thẳng $AB$, như trong @fig:ruc-no-triangle (b). Ba điểm $A$, $T$ và $B$ nằm trên một đường thẳng. Đó là một đoạn thẳng 7 cm có một điểm nằm trên nó, không phải một tam giác.

Hai phép thử này gợi ý một quy tắc: đi thẳng thì ngắn hơn đi vòng. Ta thừa nhận sự kiện tiếp theo là một sự kiện cơ bản của hình học, không chứng minh, như nhiều sách giáo khoa vẫn làm.

::: proposition prop:ruc-shortest-path (Đường đi ngắn nhất, một sự kiện cơ bản)
Trong mọi đường đi từ một điểm $A$ đến một điểm $B$, đoạn thẳng $AB$ là ngắn nhất. Mọi đường đi khác, chẳng hạn một đường đi qua một điểm không nằm trên đoạn thẳng $AB$, đều dài hơn.
:::

::: theorem thm:ruc-triangle-inequality (Bất đẳng thức tam giác)
Trong mọi tam giác $ABC$,
$$AB < AC + CB, \qquad AC < AB + BC, \qquad BC < BA + AC.$$
Mỗi cạnh ngắn hơn tổng của hai cạnh còn lại.
:::

::: proof
Ta chứng minh $AB < AC + CB$. Hai phần còn lại suy ra theo cùng cách, với các chữ cái theo thứ tự khác. Đi từ $A$ đến $C$ theo một đường thẳng, rồi từ $C$ đến $B$. Đây là một đường đi từ $A$ đến $B$ có độ dài $AC + CB$. Điểm $C$ là một đỉnh của tam giác, nên nó không nằm trên đoạn thẳng $AB$. Theo @prop:ruc-shortest-path, đường đi qua $C$ dài hơn $AB$. Vì vậy $AB < AC + CB$.
:::

Khẳng định của @thm:ruc-triangle-inequality là **bất đẳng thức tam giác**.

Khi bạn kiểm tra ba độ dài, bạn không cần kiểm tra cả ba phần. Chỉ cần kiểm tra độ dài lớn nhất là đủ.

::: proposition prop:ruc-longest-test (Kiểm tra cạnh dài nhất)
Cho $a$, $b$ và $c$ là ba độ dài, và $c$ là độ dài lớn nhất trong số đó. Nếu $c < a + b$, thì cũng có $a < b + c$ và $b < a + c$.
:::

::: proof
Vì $c$ là độ dài lớn nhất, $a \le c$, và $c < b + c$ vì $b$ lớn hơn $0$. Vì vậy $a < b + c$. Tương tự, $b \le c < a + c$.
:::

Euclid cũng đã dựng một tam giác từ ba độ dài, trong Quyển I, Mệnh đề 22, và ông đòi hỏi cùng điều kiện này [@joyce1996c]. Để dựng được, hai đường tròn phải cắt nhau. Euclid lấy điều này từ hình vẽ và không nói ra. Ta thừa nhận nó là một sự kiện cơ bản thứ hai.

::: proposition prop:ruc-circles-cross (Khi nào hai đường tròn cắt nhau, một sự kiện cơ bản)
Cho hai đường tròn có bán kính $r$ và $s$, và cho $d$ là khoảng cách giữa hai tâm của chúng. Nếu $d < r + s$, và $d$ lớn hơn hiệu của $r$ và $s$, thì hai đường tròn cắt nhau tại hai điểm, mỗi điểm nằm ở một phía của đường thẳng đi qua hai tâm.
:::

Với sự kiện này, phép kiểm tra cạnh dài nhất cho ta biết chính xác khi nào một tam giác tồn tại.

::: proposition prop:ruc-sss-exists (Ba độ dài tạo thành một tam giác)
Cho $a$, $b$ và $c$ là các độ dài, và $c$ là độ dài lớn nhất. Có một tam giác với ba cạnh này nếu $c < a + b$, và không có tam giác nào như vậy nếu $c \ge a + b$.
:::

Nếu $c \ge a + b$, một tam giác với các cạnh này sẽ vi phạm @thm:ruc-triangle-inequality, nên không có tam giác nào. Nếu $c < a + b$, hãy vẽ $AB = c$ và các đường tròn tâm $A$ và tâm $B$ với bán kính $b$ và $a$. Khoảng cách $c$ giữa hai tâm nhỏ hơn $a + b$. Nó cũng lớn hơn hiệu của $a$ và $b$, vì $c$ là độ dài lớn nhất. Vì vậy theo @prop:ruc-circles-cross hai đường tròn cắt nhau, và phép dựng của @ex:ruc-sss thực hiện được.

::: example ex:ruc-test-lengths (Những độ dài nào tạo thành một tam giác?)
Kiểm tra các độ dài 4 cm, 7 cm và 10 cm. Độ dài lớn nhất là 10 cm, và $4 + 7 = 11$. Vì $10 < 11$, có một tam giác.

Kiểm tra 4 cm, 6 cm và 10 cm. Độ dài lớn nhất là 10 cm, và $4 + 6 = 10$. Vì 10 không nhỏ hơn 10, không có tam giác nào. Hai đường tròn tiếp xúc nhau trên đoạn thẳng, như trong @fig:ruc-no-triangle (b).
:::

::: pitfall pit:ruc-any-three (Không phải ba độ dài nào cũng tạo thành tam giác)
Một học sinh nói rằng ba que bất kỳ đều tạo thành một tam giác nếu bạn ép chúng lại với nhau đủ mạnh. Các que dài 5 cm, 2 cm và 1 cm cho thấy sai lầm này. Hai que ngắn cộng lại chỉ dài 3 cm, và khoảng hở 2 cm vẫn còn đó. Vì vậy hai người làm vườn ở phần mở đầu không thể làm một luống hoa với các cạnh 5 m, 2 m và 1 m.
:::

::: check chk:ruc-three-sides
1. Bộ nào trong các bộ sau tạo thành một tam giác: 3, 5 và 7 cm; 2, 4 và 6 cm; 1, 1 và 1 cm?
2. Một tam giác có hai cạnh 5 cm và 8 cm. Cạnh thứ ba có thể dài 2 cm không? Có thể dài 12 cm không?
3. Trong @prop:ruc-equilateral, vì sao $AC = AB$?
:::
