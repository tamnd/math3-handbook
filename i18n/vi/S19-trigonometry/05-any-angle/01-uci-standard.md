---
title: "Góc quay"
source: content/S19-trigonometry/05-any-angle/01-uci-standard.md
source_hash: "c5a46aa9"
translator: agent
reviewed_by: ""
---

Kim phút của đồng hồ quay được $360^\circ$ trong một giờ, và $720^\circ$ trong hai giờ. Một con vít mà bạn vặn ngược lại một phần tư vòng thì quay được $90^\circ$ theo chiều kia. Trong các ví dụ này, góc là một lượng quay, có chiều. Một góc của tam giác không bao giờ lớn hơn $180^\circ$, nhưng một lượng quay có thể là bao nhiêu độ cũng được. Trong mục này, ta đặt những góc như vậy lên mặt phẳng tọa độ.

## Vị trí chuẩn

Ta đo mọi góc từ một tia cố định, đó là chiều dương của trục $x$. Một tia gốc tại gốc tọa độ quay quanh gốc tọa độ, xuất phát từ tia này và dừng lại ở một tia khác.

::: definition def:uci-standard (Góc ở vị trí chuẩn)
Một góc ở **vị trí chuẩn** khi đỉnh của nó là gốc tọa độ $O$ và nó xuất phát từ chiều dương của trục $x$. Tia dương của trục $x$ là cạnh đầu của góc. Tia mà phép quay dừng lại là cạnh cuối của góc. Một góc dương quay ngược chiều kim đồng hồ, và một góc âm quay theo chiều kim đồng hồ.
:::

Quy ước về dấu là quy ước của S12, trong đó phép quay một góc dương là ngược chiều kim đồng hồ (@def:mov-turn). @fig:uci-standard vẽ ba góc ở vị trí chuẩn. Góc $120^\circ$ quay ngược chiều kim đồng hồ, vượt qua chiều dương của trục $y$ và dừng lại ở góc phần tư thứ hai. Góc $-45^\circ$ quay theo chiều kim đồng hồ và dừng lại ở góc phần tư thứ tư. Góc $405^\circ$ quay trọn một vòng rồi quay thêm $45^\circ$.

::: figure fig:uci-standard {fig=s19-uci-standard width=1}
Ba góc ở vị trí chuẩn: (a) $120^\circ$, (b) $-45^\circ$, (c) $405^\circ = 360^\circ + 45^\circ$. Cạnh đầu là tia dương của trục $x$, và mũi tên chỉ phép quay đến cạnh cuối.
:::

Một góc ở vị trí chuẩn “nằm trong” một góc phần tư khi cạnh cuối của nó nằm trong góc phần tư đó. Vậy $120^\circ$ nằm trong góc phần tư thứ hai, và $-45^\circ$ nằm trong góc phần tư thứ tư. Khi cạnh cuối nằm trên một trục, như với $0^\circ$, $90^\circ$, $180^\circ$ và $270^\circ$, góc không nằm trong góc phần tư nào. Ta gọi những góc này là các góc nằm trên trục.

## Các góc có cùng cạnh cuối

Các góc $45^\circ$ và $405^\circ$ dừng lại trên cùng một tia. Các góc $-45^\circ$ và $315^\circ$ cũng vậy: quay theo chiều kim đồng hồ $45^\circ$ thì dừng ở cùng chỗ với quay ngược chiều kim đồng hồ $315^\circ$, vì $45 + 315 = 360$.

::: definition def:uci-coterminal (Góc cùng cạnh cuối)
Hai góc ở vị trí chuẩn là hai **góc cùng cạnh cuối** khi chúng có cùng một cạnh cuối.
:::

::: proposition prop:uci-coterminal (Hai góc cùng cạnh cuối hơn kém nhau một số nguyên vòng)
Hai góc $\alpha$ và $\beta$ có cùng cạnh cuối khi và chỉ khi $\beta = \alpha + k \cdot 360^\circ$ với một số nguyên $k$.
:::

::: proof
Một vòng quay trọn, $360^\circ$ hoặc $-360^\circ$, đưa mỗi tia trở về chính nó. Vậy nếu $\beta = \alpha + k \cdot 360^\circ$ thì góc $\beta$ là góc $\alpha$ tiếp theo bởi $|k|$ vòng quay trọn, và nó dừng lại trên cùng một tia.

Ngược lại, cho $\alpha$ và $\beta$ có cùng cạnh cuối, và đặt $\gamma = \beta - \alpha$. Quay một góc $\alpha$ rồi quay tiếp một góc $\gamma$ là quay một góc $\beta$. Vậy phép quay góc $\gamma$ đưa cạnh cuối của $\alpha$ về chính nó. Chia $\gamma$ cho 360 có dư: $\gamma = k \cdot 360^\circ + \rho$ với $k$ nguyên và $0 \le \rho < 360^\circ$. Các vòng quay trọn không làm tia di chuyển, nên phép quay góc $\rho$ cũng đưa tia về chính nó. Một phép quay với góc nằm hẳn giữa $0^\circ$ và $360^\circ$ đưa mỗi tia gốc tại gốc tọa độ thành một tia khác. Vậy $\rho = 0$, và $\beta = \alpha + k \cdot 360^\circ$.
:::

Mỗi góc có đúng một góc cùng cạnh cuối với nó trong khoảng $0^\circ \le \theta < 360^\circ$. Để tìm góc đó, hãy cộng hoặc trừ $360^\circ$ cho đến khi kết quả nằm trong khoảng này.

::: example ex:uci-coterminal (Tìm các góc cùng cạnh cuối)
(a) $1000^\circ = 2 \cdot 360^\circ + 280^\circ$, nên $1000^\circ$ có cùng cạnh cuối với $280^\circ$, và nó nằm trong góc phần tư thứ tư.

(b) $-200^\circ + 360^\circ = 160^\circ$, nên $-200^\circ$ nằm trong góc phần tư thứ hai.

(c) Các góc cùng cạnh cuối với $60^\circ$ là $\ldots, -660^\circ, -300^\circ, 60^\circ, 420^\circ, 780^\circ, \ldots$. Chỉ có $60^\circ$ nằm giữa $0^\circ$ và $360^\circ$.
:::

::: pitfall pit:uci-negative-quadrant (Góc âm bị đặt sai góc phần tư)
Góc $-120^\circ$ không nằm trong góc phần tư thứ hai. Nó quay theo chiều kim đồng hồ từ tia dương của trục $x$, vượt qua tia âm của trục $y$, và dừng lại ở góc phần tư thứ ba. Góc cùng cạnh cuối với nó nằm giữa $0^\circ$ và $360^\circ$ là $-120^\circ + 360^\circ = 240^\circ$, điều này xác nhận kết luận trên. Hãy vẽ phép quay trước khi gọi tên góc phần tư.
:::

## Quay và đếm vòng

Một góc ở vị trí chuẩn ghi lại nhiều hơn cạnh cuối của nó. Bánh xe ở @fig:uci-opening quay $30^\circ$ hoặc quay $390^\circ$ thì ghế đều dừng ở cùng một chỗ. Nhưng trong trường hợp thứ hai, ghế đã đi thêm một vòng. Đối với vị trí của ghế, chỉ cạnh cuối là quan trọng. Vì vậy mọi thứ trong chương này phụ thuộc vào một điểm trên cạnh cuối, như sin và côsin sau này, đều nhận cùng một giá trị tại các góc cùng cạnh cuối.

::: example ex:uci-clock (Kim phút)
Lúc 3:00, kim phút của đồng hồ chỉ số 12. Ta đặt tâm đồng hồ tại gốc tọa độ và số 3 trên tia dương của trục $x$, nên kim bắt đầu ở góc $90^\circ$. Mỗi phút, kim quay $6^\circ$ theo chiều kim đồng hồ, tức là quay một góc $-6^\circ$. Lúc 3:25, kim đã quay một góc $-150^\circ$, và nó ở vị trí $90^\circ - 150^\circ = -60^\circ$. Góc này nằm trong góc phần tư thứ tư, và kim chỉ số 5. Lúc 5:25, kim đã quay thêm hai vòng trọn, tổng cộng một góc $-870^\circ$, và nó lại chỉ số 5.
:::

::: check chk:uci-standard
1. Mỗi góc sau nằm trong góc phần tư nào: $200^\circ$, $-30^\circ$, $480^\circ$, $-400^\circ$?
2. Hãy tìm góc nằm giữa $0^\circ$ và $360^\circ$ có cùng cạnh cuối với $-1000^\circ$.
3. Hai góc $-75^\circ$ và $645^\circ$ có cùng cạnh cuối không? Hãy nêu lý do.
:::
