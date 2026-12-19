---
title: "Tính chẵn lẻ"
source: content/D11-olympiad-combinatorics/02-invariants/02-ivt-parity.md
source_hash: "38a24877"
translator: agent
reviewed_by: ""
---

Bất biến đơn giản nhất là một tính chẵn lẻ: một số đếm hay một tổng lấy theo môđun 2. Một nước đi thay đổi một số đếm một lượng chẵn thì giữ nguyên tính chẵn lẻ của nó, và nhiều nước đi làm điều đó mà không hề được thiết kế để làm vậy.

## Những chiếc cốc trên bàn

Bảy chiếc cốc úp ngược trên bàn. Một nước đi lật đúng hai chiếc cốc. Sau một số nước đi, có thể cả bảy chiếc cốc đều đứng ngửa không?

Cho $u$ là số cốc đứng ngửa. Một nước đi lật hai cốc. Nếu cả hai đều đang ngửa, $u$ giảm 2; nếu cả hai đều đang úp, $u$ tăng 2; nếu mỗi chiếc một kiểu, $u$ giữ nguyên. Vậy $u$ theo môđun 2 là một bất biến. Lúc đầu $u = 0$, và ở đích $u = 7$, một số lẻ. Theo @prop:ivt-unreachable, không thể đạt tới đích.

Thay đổi nước đi: bây giờ nó lật đúng ba cốc. Khi đó $u$ thay đổi một lượng $-3$, $-1$, $1$ hoặc $3$, và tính chẵn lẻ của nó thay đổi ở mọi nước đi, nên tính chẵn lẻ không còn là một bất biến. Thật ra bây giờ có thể đạt tới đích. Đánh số các cốc từ 1 tới 7 và lật các cốc $\{1, 2, 3\}$, rồi $\{1, 4, 5\}$, rồi $\{1, 6, 7\}$. Cốc 1 được lật ba lần và mọi cốc khác được lật một lần, nên mọi cốc đều được lật một số lẻ lần và cuối cùng đứng ngửa.

Đây là khuôn mẫu của chương này. Một bất biến phù hợp chứng minh rằng không thể đạt tới một đích; khi không có bất biến nào cấm đích đó, ta đi tìm các nước đi.

## Bổ đề bắt tay như một bất biến

Bổ đề bắt tay của D1, @thm:handshake, nói rằng các bậc của một đồ thị cộng lại bằng hai lần số cạnh. Một trong các hệ quả của nó, @thm:odd-degree-even, nói rằng mọi đồ thị có một số chẵn đỉnh có [[vertex-degree|bậc]] lẻ. Đây là một chứng minh bằng bất biến.

Xây dựng đồ thị từ các đỉnh của nó, ban đầu không có cạnh nào, và thêm các cạnh lần lượt từng cạnh. Cho $q$ là số đỉnh có bậc lẻ. Lúc đầu $q = 0$. Thêm một cạnh $uv$ làm tăng bậc của $u$ và $v$ thêm 1 và không thay đổi các bậc khác. Mỗi đỉnh $u$ và $v$ chuyển từ lẻ sang chẵn hoặc từ chẵn sang lẻ, nên $q$ thay đổi một lượng $-2$, $0$ hoặc $+2$. Tính chẵn lẻ của $q$ là một bất biến của quá trình “thêm một cạnh”, nên $q$ chẵn với mọi đồ thị.

Chứng minh thay một phép đếm bằng một quá trình xây dựng đối tượng từng bước một. Cùng mẹo này dùng được cho nhiều mệnh đề về các đối tượng hữu hạn: xây dựng đối tượng, và theo dõi một đại lượng trong quá trình xây dựng.

## Những ngọn đèn trên một hàng

Mười ngọn đèn đứng thành một hàng, được đánh số từ 1 tới 10, và tất cả đều tắt. Một nước đi chọn ba ngọn đèn kề nhau, $k$, $k + 1$ và $k + 2$, và bật hoặc tắt mỗi ngọn: một ngọn đèn đang sáng thì tắt, và một ngọn đèn đang tắt thì sáng. Ta có thể đạt tới trạng thái trong đó đèn 1 sáng và mọi đèn khác tắt không?

Số đèn đang sáng thay đổi một lượng lẻ ở mỗi nước đi, nên tính chẵn lẻ của nó không phải là một bất biến. Hãy nhìn kỹ hơn vào ba ngọn đèn của một nước đi. Các số $k$, $k + 1$, $k + 2$ của chúng cho ba số dư 0, 1 và 2 khi chia cho 3, mỗi số dư một lần. Vậy hãy xếp các ngọn đèn vào ba [[residue-class|lớp đồng dư]] theo môđun 3, như các sắc màu trong @fig:ivt-lamps. Cho $c_0$, $c_1$ và $c_2$ là số đèn đang sáng trong ba lớp.

::: figure fig:ivt-lamps {fig=d11-ivt-lamps}
Mười ngọn đèn, được tô màu theo số dư của số hiệu của chúng khi chia cho 3. Một hình tròn tô đặc là một ngọn đèn đang sáng. Nước đi bật hoặc tắt các đèn 4, 5 và 6, mỗi sắc màu một đèn, nên mỗi số đếm trong ba số đếm đèn sáng thay đổi 1.
:::

Một nước đi bật hoặc tắt một đèn của mỗi lớp, nên mỗi số $c_0$, $c_1$, $c_2$ thay đổi $\pm 1$. Cả ba tính chẵn lẻ cùng thay đổi, và tính chẵn lẻ của $c_0 + c_1$ và $c_1 + c_2$ không thay đổi.

::: proposition prop:ivt-lamps (Đèn được bật tắt theo bộ ba)
Trong một hàng $n \ge 3$ ngọn đèn, được đánh số từ 1 tới $n$, cho một nước đi bật hoặc tắt ba ngọn đèn kề nhau. Khi đó $c_0 + c_1$ và $c_1 + c_2$ theo môđun 2 là các bất biến. Nói riêng, nếu lúc đầu mọi đèn đều tắt, không có dãy nước đi nào kết thúc với đúng một ngọn đèn sáng.
:::

::: proof
Khẳng định thứ nhất đã được chỉ ra ở trên. Lúc đầu cả ba số đếm đều bằng 0. Với đúng một ngọn đèn sáng, một số đếm bằng 1 và các số đếm khác bằng 0, và khi đó $c_0 + c_1$ hoặc $c_1 + c_2$ là số lẻ, tùy theo cặp nào chứa lớp của ngọn đèn đang sáng. Theo @prop:ivt-unreachable, không thể đạt tới trạng thái đó.
:::

::: lean prop:ivt-lamps
:::

Bất biến là một cặp tính chẵn lẻ, không phải một số. Điều này thường gặp: khi một tính chẵn lẻ thất bại, vài tính chẵn lẻ của các phần của trạng thái có thể cùng nhau làm được việc. Mục 6 chỉ ra rằng cặp này nói lên toàn bộ câu chuyện: mọi trạng thái của hàng đèn có cả hai tổng đều chẵn đều có thể đạt tới.

::: check chk:ivt-parity
1. Một con mã bắt đầu trên một ô của bàn cờ và đi 25 nước. Nó có thể trở lại ô đầu tiên của nó không?
2. Với tám chiếc cốc úp ngược và một nước đi lật ba cốc, chứng minh rằng số nước đi để làm mọi cốc đứng ngửa phải là số chẵn. Sau đó tìm bốn nước đi làm được điều đó.
3. Trong một hàng 5 ngọn đèn, tất cả đều tắt, với các nước đi của @prop:ivt-lamps, bạn có thể đạt tới trạng thái với các đèn 1 và 5 sáng và các đèn khác tắt không?
:::
