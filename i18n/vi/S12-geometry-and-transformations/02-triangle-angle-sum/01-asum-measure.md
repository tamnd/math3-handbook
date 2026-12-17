---
title: Đo, xé và hoài nghi
source: content/S12-geometry-and-transformations/02-triangle-angle-sum/01-asum-measure.md
source_hash: "78d410ec"
translator: agent
reviewed_by: ""
---

Ở S7, bạn đã gặp sự kiện các góc của một tam giác có tổng bằng $180^\circ$ (@prop:prot-triangle-sum). Bạn đã tìm ra nó theo ba cách. Trong mục này, ta hỏi mỗi cách cho ta biết được bao nhiêu.

## Ba cách từ S7

Cách thứ nhất, bạn đã đo. Lan, Ben và Kim đo các góc của ba tam giác và được các tổng $178^\circ$, $181^\circ$ và $180^\circ$. Cách thứ hai, bạn xé ba góc của một tam giác bằng giấy và đặt chúng cạnh nhau. Chúng lấp đầy một góc bẹt (@fig:prot-tear). Cách thứ ba, bạn vẽ qua một đỉnh một đường thẳng song song với cạnh đối diện và thấy hai hình chữ Z (@fig:prot-parallel).

Hai cách đầu là các phép thử. Một phép thử có thể cho thấy một khẳng định là sai, nhưng nó không thể cho thấy một khẳng định đúng với mọi tam giác.

- Một thước đo góc đọc chính xác đến khoảng một độ. Vì vậy ba góc đo được có thể lệch tổng cộng ba độ. Một tổng bằng $181^\circ$ không cho ta biết tổng thật là $180^\circ$ hay $181^\circ$.
- Có nhiều tam giác hơn số tam giác mà bất kỳ ai có thể vẽ. Mỗi phép thử mới cho thêm một tam giác, không bao giờ cho tất cả.
- Các góc xé ra không bao giờ khớp hoàn toàn, và mắt không thể thấy một khe hở nửa độ.

::: example ex:asum-measure-error (Một phép đo không nói lên điều gì)
Ben vẽ một tam giác và đo được $47^\circ$, $71^\circ$ và $63^\circ$. Tổng bằng $181^\circ$. Bạn ấy có thể nói rằng các góc của tam giác này có tổng bằng $181^\circ$ không?

Không. Mỗi số đọc có thể lệch tới một độ theo chiều này hoặc chiều kia. Vì vậy tổng thật nằm đâu đó trong khoảng từ $178^\circ$ đến $184^\circ$. Phép đo của bạn ấy phù hợp với $180^\circ$, và cũng phù hợp với $181^\circ$. Một phép đo không bao giờ phân định được giữa hai số gần nhau như vậy.
:::

## Một tam giác có ba góc vuông

Một hình vẽ có phải là một chứng minh không? Đây là một lý do để nghi ngờ điều đó. Bề mặt Trái Đất gần giống một quả cầu. Trên một quả cầu, đường ngắn nhất giữa hai điểm đi dọc theo một đường tròn lớn, chẳng hạn xích đạo hoặc một kinh tuyến. Các đường tròn lớn này là các đường thẳng của quả cầu.

Một máy bay xuất phát từ Bắc Cực $N$ và bay về phía nam dọc theo một kinh tuyến đến điểm $A$ trên xích đạo, như trong @fig:asum-ball. Ở đó nó rẽ một góc vuông và bay về phía đông dọc theo xích đạo, một phần tư vòng quanh Trái Đất, đến $B$. Tại $B$ nó lại rẽ một góc vuông và bay về phía bắc trở lại $N$. Đường bay là một tam giác có ba cạnh thẳng. Các góc của nó tại $A$ và $B$ là góc vuông. Hai kinh tuyến gặp nhau tại $N$ theo một phần tư vòng, nên góc tại $N$ cũng bằng $90^\circ$.

::: figure fig:asum-ball {fig=s12-asum-ball width=0.45}
Một tam giác trên quả cầu. Các cạnh của nó là hai kinh tuyến và một phần tư xích đạo. Cả ba góc đều là góc vuông, nên tổng các góc của nó bằng $270^\circ$.
:::

Các góc của tam giác này có tổng bằng $3 \times 90^\circ = 270^\circ$. Một tam giác nhỏ trên quả cầu, chẳng hạn một tam giác vẽ trên sân bóng đá, có tổng các góc chỉ lớn hơn $180^\circ$ một chút. Không phép đo nào trên sân thấy được sự chênh lệch đó. Vì vậy tổng các góc bằng $180^\circ$ không phải là một sự kiện về mọi mặt. Nó là một sự kiện về mặt phẳng, và chứng minh của nó phải dùng một sự kiện đúng trong mặt phẳng và sai trên quả cầu.

Chương 1 đã cho một sự kiện như vậy. Trên quả cầu, hai đường tròn lớn bất kỳ luôn cắt nhau, nên không có hai đường thẳng nào song song. Trong mặt phẳng, qua một điểm có đúng một đường thẳng song song với một đường thẳng cho trước (@thm:apl-one-parallel), và hai đường thẳng song song tạo ra các góc so le trong bằng nhau (@thm:apl-alternate). Chứng minh ở mục sau dùng hai sự kiện này.

## Lý do từ S7 đã ngầm thừa nhận điều gì

Cách thứ ba từ S7 là một lý do, không phải một phép thử. Nhưng nó đã ngầm thừa nhận ba sự kiện.

1. Có một đường thẳng qua $C$ song song với $AB$.
2. Hai góc nằm ở hai chỗ gấp của một chữ Z trên hai đường thẳng song song thì bằng nhau. Ở S7 bạn thấy điều này khi xoay một chữ Z bằng giấy nửa vòng.
3. Tại $C$, ba góc nằm cạnh nhau và lấp đầy một góc bẹt.

Chương 1 đã chứng minh sự kiện thứ nhất ở @thm:apl-one-parallel và sự kiện thứ hai ở @thm:apl-alternate, cả hai từ sự kiện cơ bản về đường thẳng song song. Sự kiện thứ ba là một sự kiện về vị trí của các điểm, và ta đọc nó từ hình vẽ. Trong cuốn sách này, ta thừa nhận những sự kiện về vị trí như vậy khi hình vẽ cho thấy chúng. S16 Hình học Euclid chứng minh chúng từ các tiên đề.

::: check chk:asum-measure
1. Lan đo các góc của một tam giác được $62^\circ$, $59^\circ$ và $61^\circ$. Bạn ấy nói: “Tổng bằng $182^\circ$, nên tam giác này là một ngoại lệ.” Bạn sẽ nói gì với Lan?
2. Kim xé các góc của 50 tam giác bằng giấy, và lần nào chúng cũng khớp trên một đường thẳng. Điều này có chứng minh được định lý về tổng các góc của tam giác không? Hãy nói vì sao.
3. Một tam giác trên quả cầu có hai góc vuông. Góc thứ ba của nó có bằng $0^\circ$ không? Hãy dùng @fig:asum-ball.
:::
