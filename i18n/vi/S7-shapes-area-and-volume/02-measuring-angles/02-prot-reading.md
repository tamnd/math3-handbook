---
title: Đọc thước đo góc
source: content/S7-shapes-area-and-volume/02-measuring-angles/02-prot-reading.md
source_hash: "55537056"
translator: agent
reviewed_by: ""
---

Thước kẻ đo độ dài bằng xăng-ti-mét. Một **thước đo góc** là một dụng cụ đo góc bằng độ. Phần lớn thước đo góc là một nửa hình tròn bằng nhựa trong. Trong bài này, bạn học cách đọc một cái thước đo góc.

## Các phần của thước đo góc

Hãy nhìn @fig:prot-parts. Mép thẳng ở dưới có một đường kẻ, là đường chuẩn. Ở chính giữa đường chuẩn có một vạch nhỏ, là vạch tâm. Trên phần lớn các thước đo góc, dọc theo mép cong có một vạch ở mỗi độ, và một vạch dài hơn ở mỗi $10^\circ$.

::: figure fig:prot-parts {fig=s7-prot-parts width=0.95}
Một thước đo góc. Vòng số ngoài bắt đầu từ 0 ở bên trái. Vòng số trong bắt đầu từ 0 ở bên phải. Ở cùng một vạch, hai vòng số chỉ 80 và 100. Vạch tâm nằm ở chính giữa đường chuẩn.
:::

Thước đo góc có hai vòng số. Vòng số ngoài đếm từ 0 ở đầu bên trái lên đến 180 ở đầu bên phải. Vòng số trong đếm theo chiều ngược lại, từ 0 ở đầu bên phải lên đến 180 ở đầu bên trái. Vậy mỗi vạch có hai số, và hai số đó luôn cộng lại được 180. Ở vạch trong hình, bạn đọc được 80 và 100, và $80 + 100 = 180$.

Vì sao lại có hai vòng số? Một góc có thể mở về bên phải hoặc về bên trái. Với hai vòng số, bạn đo được cả hai loại mà không cần lật ngược thước đo góc.

## Đo trong ba bước

Để đo một góc, hãy làm theo ba bước.

1. Đặt vạch tâm lên [[vertex-of-angle|đỉnh]] của góc.
2. Xoay thước đo góc sao cho đường chuẩn nằm trên một cạnh.
3. Tìm số 0 nằm trên cạnh đó. Đi theo vòng số của số 0 đó lên đến cạnh kia, và đọc số ở đó.

::: example ex:prot-read-fifty (Một góc mở về bên phải)
Hãy nhìn @fig:prot-read (a). Một cạnh nằm trên đường chuẩn và chỉ về bên phải. Số 0 ở phía đó thuộc vòng số trong. Đi theo vòng số trong lên từ 0: 10, 20, 30, 40, 50. Cạnh kia cắt vòng số ở 50. Vậy góc là $50^\circ$.
:::

::: figure fig:prot-read {fig=s7-prot-read width=1}
(a) Góc mở ra từ một cạnh ở bên phải. Đọc vòng số trong: $50^\circ$. (b) Góc mở ra từ một cạnh ở bên trái. Đọc vòng số ngoài: $35^\circ$.
:::

::: example ex:prot-read-thirtyfive (Một góc mở về bên trái)
Trong @fig:prot-read (b), cạnh nằm trên đường chuẩn chỉ về bên trái. Số 0 ở phía đó thuộc vòng số ngoài. Đi theo vòng số ngoài: 10, 20, 30, rồi thêm 5 vạch nhỏ nữa. Góc là $35^\circ$.
:::

::: pitfall pit:prot-wrong-ring (Đọc nhầm vòng số)
Ben đo góc của @fig:prot-read (a) và nói $130^\circ$. Bạn ấy đã đọc vòng số ngoài, vòng bắt đầu từ đầu kia của đường chuẩn. Đáp án của bạn ấy không thể đúng: góc này nhỏ hơn một góc vuông, nên nó là góc nhọn, và một góc nhọn nhỏ hơn $90^\circ$. Hãy luôn nói “nhọn” hay “tù” trước khi đọc. Khi đó, nếu đọc nhầm vòng số, bạn sẽ được một đáp án mà bạn thấy ngay là sai.
:::

## Khi các cạnh ngắn

Đôi khi các cạnh của một góc dừng lại trước khi chạm tới các con số. Khi đó, hãy dùng thước kẻ vẽ cạnh dài thêm, như trong @fig:prot-extend. Một cạnh dài hơn không làm thay đổi góc, như bạn đã thấy trong câu chuyện mở đầu.

::: figure fig:prot-extend {fig=s7-prot-extend width=0.7}
Các cạnh của góc ngắn. Một cạnh được vẽ dài thêm, bằng nét đứt, cho đến khi nó cắt vòng số ở 70. Góc là $70^\circ$.
:::

::: pitfall pit:prot-off-centre (Đỉnh không nằm trên vạch tâm)
Kim đặt mép thước đo góc lên cạnh, nhưng đỉnh nằm cách vạch tâm 1 cm về bên trái. Bạn ấy đọc được $62^\circ$ cho một góc $55^\circ$. Thước đo góc đo các lượng quay quanh vạch tâm của nó. Nếu đỉnh nằm ở chỗ khác, số đọc được sẽ sai. Hãy đặt vạch tâm lên đỉnh trước, rồi xoay thước đo góc quanh điểm đó.
:::

## Các góc không nằm ở cuối trang giấy

Một góc có thể hướng về bất kỳ phía nào trên trang giấy. Khi đó, hãy xoay thước đo góc, hoặc xoay trang giấy, cho đến khi đường chuẩn nằm trên một cạnh. Các bước vẫn không thay đổi. Nhiều trẻ chỉ đo các góc có một cạnh nằm dọc theo mép dưới của trang giấy. Hãy luyện tập với các góc hướng lên trên, xuống dưới và sang bên.

::: check chk:prot-reading
1. Ở một vạch, vòng số ngoài của một thước đo góc chỉ 25. Vòng số trong chỉ bao nhiêu?
2. Một cạnh nằm trên đường chuẩn và chỉ về bên trái. Bạn đọc vòng số nào?
3. Lan đọc được $140^\circ$ cho một góc nhỏ hơn một góc vuông. Bạn ấy đã làm sai điều gì, và góc đó là bao nhiêu?
:::
