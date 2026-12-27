---
title: "Tổng quên đi thứ tự"
source: content/F13-proof-theory/03-ordinal-notations/03-onot-natural-sum.md
source_hash: "3bee22f3"
translator: agent
reviewed_by: ""
---

Hai ván chơi của @sec:onot-opening diễn ra trên hai cái bàn, với các trạng thái $\alpha$ và $\beta$. Ta muốn có một số thứ tự cho cả hai ván, và số thứ tự này phải giảm mỗi khi một trong hai ván có một nước đi. Tổng $\alpha + \beta$ của F3 có dùng được cho việc này không? Giả sử bàn thứ nhất có một hộp ở mức 0 và bàn thứ hai có một hộp ở mức 1. Khi đó $\alpha + \beta = 1 + \omega = \omega$. Người chơi lấy hộp duy nhất của bàn thứ nhất. Bây giờ tổng là $0 + \omega = \omega$. Đã có một nước đi, mà số thứ tự không thay đổi.

Tổng thông thường đặt một thứ tự sau một thứ tự khác, và một thứ tự dài hấp thụ một thứ tự ngắn đứng trước nó. Hai cái bàn thì không có trước có sau. Nếu ta đẩy chúng lại với nhau, ta được một cái bàn có tất cả các hộp.

## Định nghĩa

::: definition def:onot-natural-sum (Tổng tự nhiên) {lean="none: dự kiến làm trong math3-lean với một kiểu riêng cho các mã"}
Cho $\alpha = \omega^{\alpha_1} + \dots + \omega^{\alpha_k}$ và $\beta = \omega^{\beta_1} + \dots + \omega^{\beta_l}$ là các mã. **Tổng tự nhiên** $\alpha \oplus \beta$ của chúng là mã có các số mũ là $\alpha_1, \dots, \alpha_k, \beta_1, \dots, \beta_l$, được sắp lại sao cho chúng không tăng.
:::

Các số mũ bằng nhau được giữ lại đúng bằng số lần chúng xuất hiện, nên tổng tự nhiên có $k + l$ số hạng. Cùng quy tắc ấy, với các dạng chuẩn của F3, định nghĩa $\alpha \oplus \beta$ cho mọi số thứ tự. Ta chỉ cần điều này trong @sec:onot-multisets, và các chứng minh của mục này cũng đúng cho mọi số thứ tự. F3 đã dùng ký hiệu $\oplus$ cho một thứ khác, đó là tổng của hai thứ tự (@def:oar-ordered-sum). Trong cuốn sách này, ký hiệu ấy luôn có nghĩa là tổng tự nhiên.

Ta cũng đọc được tổng thông thường từ các mã. Một số hạng $\omega^{\alpha_i}$ với $\alpha_i < \beta_1$ bị $\omega^{\beta_1}$ hấp thụ (@lem:oar-absorb). Vậy với $\beta \ne 0$
$$ \alpha + \beta = \omega^{\alpha_1} + \dots + \omega^{\alpha_i} + \omega^{\beta_1} + \dots + \omega^{\beta_l}, $$ {#eq:onot-ordinary-sum}
trong đó $i$ là vị trí cuối cùng có $\alpha_i \ge \beta_1$, và $i = 0$ nếu không có vị trí nào như thế. Đây là @alg:oar-add, cho các mã không có hệ số.

::: example ex:onot-sums (Hai loại tổng)
Đặt $\alpha = \omega^2 + \omega \cdot 3 + 1$ và $\beta = \omega^\omega + \omega \cdot 2$. Các số mũ là $2, 1, 1, 1, 0$ và $\omega, 1, 1$. Khi được sắp chung lại, chúng là $\omega, 2, 1, 1, 1, 1, 1, 0$, như trong @fig:onot-natural-sum. Vậy
$$ \begin{aligned} \alpha \oplus \beta &= \omega^\omega + \omega^2 + \omega \cdot 5 + 1, \\ \alpha + \beta &= \omega^\omega + \omega \cdot 2, \\ \beta + \alpha &= \omega^\omega + \omega^2 + \omega \cdot 3 + 1 . \end{aligned} $$
Trong $\alpha + \beta$, toàn bộ $\alpha$ bị mất, vì mỗi số mũ của $\alpha$ đều nhỏ hơn $\omega$. Trong $\beta + \alpha$, hai số hạng $\omega$ của $\beta$ bị mất, vì chúng đứng trước $\omega^2$.
:::

::: figure fig:onot-natural-sum {fig=f13-onot-natural-sum width=0.9}
Tổng tự nhiên của $\omega^2 + \omega \cdot 3 + 1$ và $\omega^\omega + \omega \cdot 2$. Hai cột ở bên trái và ở bên phải đã được sắp, và mỗi lần, cột ở giữa lấy số hạng lớn hơn trong hai số hạng tiếp theo. Không số hạng nào bị mất.
:::

## Đếm các số hạng

Một mã là một danh sách đã sắp, nên mã được xác định bởi số lần xuất hiện của mỗi số mũ. Gọi $m_\alpha(\xi)$ là số các số hạng $\omega^\xi$ trong $\alpha$. Định nghĩa nói rằng
$$ m_{\alpha \oplus \beta}(\xi) = m_\alpha(\xi) + m_\beta(\xi) \quad \text{với mọi } \xi . $$ {#eq:onot-count-sum}
Ta cũng đọc được thứ tự từ các số này.

::: lemma lem:onot-count (So sánh bằng cách đếm) {lean="none: dự kiến làm trong math3-lean với một kiểu riêng cho các mã"}
Giả sử $\alpha \ne \beta$, và gọi $\xi$ là số mũ lớn nhất có $m_\alpha(\xi) \ne m_\beta(\xi)$. Khi đó $\alpha < \beta$ khi và chỉ khi $m_\alpha(\xi) < m_\beta(\xi)$.
:::

::: proof
Có một $\xi$ như vậy, vì chỉ có hữu hạn số mũ xuất hiện và $\alpha \ne \beta$. Giả sử $m_\alpha(\xi) < m_\beta(\xi)$. Các số mũ lớn hơn $\xi$ xuất hiện với số lần như nhau trong $\alpha$ và $\beta$. Vậy hai danh sách đã sắp trùng nhau ở các vị trí của những số mũ này, và ở $m_\alpha(\xi)$ vị trí tiếp theo, là các vị trí có số mũ $\xi$. Ở vị trí ngay sau đó, $\beta$ có $\xi$ thêm một lần nữa. Cũng ở vị trí ấy, $\alpha$ có một số mũ nhỏ hơn, hoặc $\alpha$ đã hết. Trong cả hai trường hợp, $\alpha < \beta$ theo @def:onot-code. Nếu $m_\alpha(\xi) > m_\beta(\xi)$ thì cùng lập luận đó cho ta $\beta < \alpha$.
:::

::: proposition prop:onot-natural-sum (Các luật của tổng tự nhiên) {lean="none: dự kiến làm trong math3-lean với một kiểu riêng cho các mã"}
Với mọi mã $\alpha$, $\beta$ và $\gamma$:

1. ta có $\alpha \oplus \beta = \beta \oplus \alpha$, $(\alpha \oplus \beta) \oplus \gamma = \alpha \oplus (\beta \oplus \gamma)$ và $\alpha \oplus 0 = \alpha$;
2. nếu $\beta < \gamma$ thì $\alpha \oplus \beta < \alpha \oplus \gamma$ và $\beta \oplus \alpha < \gamma \oplus \alpha$;
3. nếu $\alpha \oplus \beta = \alpha \oplus \gamma$ thì $\beta = \gamma$;
4. nếu $\alpha < \omega^\gamma$ và $\beta < \omega^\gamma$ thì $\alpha \oplus \beta < \omega^\gamma$.
:::

::: proof

1. Theo @eq:onot-count-sum, hai vế có cùng các số đếm, vì phép cộng các số tự nhiên có các luật này. Hai mã có cùng các số đếm là cùng một danh sách đã sắp.
2. Gọi $\xi$ là số mũ lớn nhất mà tại đó các số đếm của $\beta$ và $\gamma$ khác nhau. Theo @lem:onot-count, ta có $m_\beta(\xi) < m_\gamma(\xi)$. Cộng $m_\alpha$ vào hai vế. Các số đếm của $\alpha \oplus \beta$ và $\alpha \oplus \gamma$ trùng nhau tại các số mũ lớn hơn $\xi$, còn tại $\xi$ thì số đếm thứ nhất nhỏ hơn. Vậy $\alpha \oplus \beta < \alpha \oplus \gamma$ theo @lem:onot-count. Khẳng định thứ hai suy ra từ phần 1.
3. Nếu $\beta \ne \gamma$ thì một trong hai mã nhỏ hơn mã kia, và phần 2 cho ta hai tổng khác nhau.
4. Một mã $\delta \ne 0$ với số mũ đầu tiên $\delta_1$ thì nhỏ hơn $\omega^\gamma$ khi và chỉ khi $\delta_1 < \gamma$. Với $\delta_1 < \gamma$, vị trí đầu tiên quyết định. Nếu $\delta_1 \ge \gamma$ thì $\delta \ge \omega^\gamma$, vì $\omega^\gamma$ chỉ có một số hạng. Vậy $\alpha$ và $\beta$ chỉ có các số mũ nhỏ hơn $\gamma$, và các số mũ của $\alpha \oplus \beta$ cũng chính là các số mũ đó.
:::

Vậy trò chơi trên hai bàn được gán số thứ tự $\alpha \oplus \beta$, và theo phần 2, mỗi nước đi trên mỗi bàn đều làm số thứ tự này nhỏ đi. Chương 4 dùng điều này cho một phép suy dẫn kết thúc bằng một phép cắt. Một phép suy dẫn như vậy có hai phần với các chiều cao $\alpha$ và $\beta$, và một bước rút ngắn một trong hai phần cũng phải làm giảm chiều cao của toàn bộ phép suy dẫn.

Tổng thông thường chỉ có một phần của các luật này. Nó có tính kết hợp, và nó tăng ngặt ở bên phải: nếu $\beta < \gamma$ thì $\alpha + \beta < \alpha + \gamma$ (@prop:oar-add-laws). Nó không giao hoán, vì $1 + \omega = \omega < \omega + 1$. Nó không tăng ngặt ở bên trái, vì $0 < 1$ nhưng $0 + \omega = 1 + \omega$. Phần 4 cũng đúng cho tổng thông thường, như ta đã thấy trong chứng minh của @thm:onot-order-type. Hai tổng được so sánh trong @exr:onot-sum-below và @exr:onot-sums-equal: ta có $\alpha + \beta \le \alpha \oplus \beta$, và hai tổng bằng nhau khi và chỉ khi không có gì bị hấp thụ.

::: pitfall pit:onot-not-continuous (Giới hạn)
Tổng tự nhiên không tương thích với giới hạn. Các số $n$ tăng dần tới $\omega$, và các tổng $1 \oplus n = n + 1$ cũng tăng dần tới $\omega$, nhưng $1 \oplus \omega = \omega + 1$. Với tổng thông thường, $1 + \omega$ là cận trên nhỏ nhất của mọi $1 + n$, theo phần 7 của @prop:oar-add-laws. Tổng thông thường được định nghĩa bằng các cận trên nhỏ nhất. Tổng tự nhiên thì đếm các mảnh.
:::

::: check chk:onot-natural-sum

1. Tính $(\omega^3 + \omega) \oplus (\omega^3 + 2)$ và cả hai tổng thông thường.
2. Với $\beta < \gamma$, ta có $\alpha \oplus \beta < \alpha \oplus \gamma$ không, nếu $\alpha$ lớn hơn $\gamma$ rất nhiều? Phần nào của chứng minh cho biết điều đó?
3. Tìm $\alpha$ và $\beta$ với $\alpha + \beta = \beta + \alpha$ và $\alpha + \beta < \alpha \oplus \beta$, hoặc giải thích vì sao không có hai mã nào như vậy.
:::
