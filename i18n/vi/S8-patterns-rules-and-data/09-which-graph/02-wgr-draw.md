---
title: Vẽ một biểu đồ hình quạt tròn
source: content/S8-patterns-rules-and-data/09-which-graph/02-wgr-draw.md
source_hash: "f911c798"
translator: agent
reviewed_by: ""
---

Để vẽ một biểu đồ hình quạt tròn, bạn cần góc của mỗi hình quạt. Cả lớp 24 bạn lấp đầy một vòng đầy đủ $360^\circ$ (@sec:prot-degrees). Vậy mỗi bạn được $360^\circ \div 24 = 15^\circ$.

| Cách đi | Số bạn | Góc |
| --- | --- | --- |
| đi bộ | 12 | $12 \times 15^\circ = 180^\circ$ |
| xe buýt | 6 | $6 \times 15^\circ = 90^\circ$ |
| ô tô | 4 | $4 \times 15^\circ = 60^\circ$ |
| xe đạp | 2 | $2 \times 15^\circ = 30^\circ$ |
| tất cả | 24 | $360^\circ$ |

Hãy kiểm tra rằng các góc có tổng bằng $360^\circ$, như @prop:wgr-whole nói. Rồi vẽ lần lượt từng hình quạt bằng thước đo góc, như ở @fig:wgr-draw.

::: figure fig:wgr-draw {fig=s8-wgr-draw width=1}
Vẽ một biểu đồ hình quạt tròn theo ba bước. (a) Vẽ một hình tròn, và một đoạn thẳng từ tâm lên điểm cao nhất. (b) Đo $180^\circ$ từ đoạn thẳng đó, và vẽ hình quạt của các bạn đi bộ. (c) Đo tiếp từ đoạn thẳng vừa vẽ: $90^\circ$, rồi $60^\circ$. Hình quạt cuối cùng, $30^\circ$, là phần còn lại.
:::

1. Vẽ một hình tròn bằng com-pa, và đánh dấu tâm.
2. Vẽ một đoạn thẳng từ tâm lên điểm cao nhất của hình tròn.
3. Đặt thước đo góc lên đoạn thẳng này, đo góc thứ nhất, và vẽ cạnh của nó.
4. Đo mỗi góc tiếp theo từ đoạn thẳng bạn vừa vẽ.
5. Viết tên của mỗi hình quạt vào trong nó, hoặc bên cạnh nó.

Hình quạt cuối cùng là phần còn lại. Hãy đo cả nó nữa: nếu nó không bằng góc trong bảng của bạn, thì một trong các góc trước đó bị sai.

::: example ex:wgr-day (Một ngày 24 giờ)
Kim ngủ 9 giờ, ở trường 6 giờ, chơi 3 giờ và ăn uống 2 giờ. 4 giờ còn lại dành cho những việc khác. Một ngày có 24 giờ, nên mỗi giờ là $360^\circ \div 24 = 15^\circ$. Ngủ là $9 \times 15^\circ = 135^\circ$, ở trường là $90^\circ$, chơi là $45^\circ$, ăn uống là $30^\circ$ và những việc khác là $60^\circ$. @fig:wgr-day cho thấy một ngày của bạn ấy.
:::

::: figure fig:wgr-day {fig=s8-wgr-day width=0.5}
Một ngày 24 giờ của Kim. Mỗi giờ là một hình quạt $15^\circ$.
:::

::: pitfall pit:wgr-not-whole (Một tổng không phải là 360)
Ben có 20 bạn và cho mỗi bạn $10^\circ$. Các hình quạt của bạn ấy chỉ được $200^\circ$, và một phần của hình tròn bị bỏ trống. Góc cho mỗi bạn luôn là $360^\circ$ chia cho tổng thể: ở đây là $360^\circ \div 20 = 18^\circ$.
:::

::: check chk:wgr-draw
1. Một biểu đồ hình quạt tròn biểu diễn 36 bạn. Mỗi bạn được góc bao nhiêu?
2. Trong một lớp 30 bạn, 10 bạn thích mèo nhất. Góc của hình quạt của các bạn ấy là bao nhiêu?
3. Góc của ba hình quạt là $150^\circ$, $120^\circ$ và $70^\circ$. Chúng có làm thành một biểu đồ hình quạt tròn được không? Hãy nói vì sao.
:::
