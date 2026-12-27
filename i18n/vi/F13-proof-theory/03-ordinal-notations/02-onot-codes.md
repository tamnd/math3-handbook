---
title: "Các mã"
source: content/F13-proof-theory/03-ordinal-notations/02-onot-codes.md
source_hash: "862953b2"
translator: agent
reviewed_by: ""
---

Số thứ tự $\omega^\omega + \omega \cdot 2$ là một tập vô hạn. Tên của nó là một xâu gồm vài ký hiệu. Trong F3, mỗi số thứ tự dưới $\varepsilon_0$ đã có một tên như vậy: viết số thứ tự ở dạng chuẩn Cantor, rồi viết các số mũ ở dạng chuẩn Cantor, và cứ thế tiếp tục. Các số mũ nhỏ hơn số thứ tự đang viết, nên quá trình này kết thúc (@prop:oar-epsilon-zero). Bây giờ ta bắt đầu từ đầu kia. Ta lấy chính các tên làm đối tượng, định nghĩa một thứ tự trên chúng mà không nhắc gì đến số thứ tự, rồi chứng minh rằng thứ tự này là thứ tự của các số thứ tự.

## Biểu thức và mã

Trong một dạng chuẩn, ta viết mỗi số hạng đúng bằng số lần nó xuất hiện, nên $\omega \cdot 3$ trở thành $\omega + \omega + \omega$. Khi đó một tên chỉ có một loại thành phần, đó là các số mũ của nó.

::: definition def:onot-code (Các mã dưới $\varepsilon_0$) {lean="none: dự kiến làm trong math3-lean với một kiểu riêng cho các mã"}

1. Một *biểu thức* là một tổng hữu hạn
$$ \omega^{a_1} + \omega^{a_2} + \dots + \omega^{a_k} $$
với $k \ge 0$, trong đó $a_1, \dots, a_k$ là các biểu thức. Chúng là các *số mũ* của biểu thức đó. Tổng với $k = 0$ được viết là $0$.
2. Cho $a$ có các số mũ $a_1, \dots, a_k$, và cho $b$ có các số mũ $b_1, \dots, b_l$. Nếu có một vị trí $i \le \min(k, l)$ với $a_i \ne b_i$, hãy lấy vị trí đầu tiên như thế. Khi đó $a < b$ nếu $a_i < b_i$, và $b < a$ nếu $b_i < a_i$. Nếu không có vị trí nào như thế thì $a < b$ nếu $k < l$, còn $b < a$ nếu $l < k$, và $a = b$ nếu $k = l$.
3. Trong **hệ ký hiệu số thứ tự** dưới $\varepsilon_0$, một ký hiệu số thứ tự, gọi tắt là một *mã*, là một biểu thức có các số mũ đều là mã và thỏa mãn $a_1 \ge a_2 \ge \dots \ge a_k$.
:::

Mỗi phần là một phép đệ quy. Các số mũ của một biểu thức chứa ít ký hiệu $\omega$ hơn biểu thức đó, nên phần thứ nhất dựng mỗi biểu thức trong hữu hạn bước, bắt đầu từ $0$. Để so sánh $a$ và $b$, ta so sánh các số mũ của $a$ với các số mũ của $b$, và tổng số ký hiệu trong hai số mũ được so sánh thì ít hơn. Vì vậy phép so sánh kết thúc. Phép so sánh cho đúng một trong ba câu trả lời $a < b$, $a = b$ và $b < a$, và $a = b$ có nghĩa là hai biểu thức là một.

Ta dùng các dạng viết gọn: $1$ thay cho $\omega^0$, còn $\omega$ thay cho $\omega^1$, rồi $\omega^a \cdot n$ thay cho $n$ số hạng bằng nhau, và $n$ thay cho $1 \cdot n$. Vậy $\omega^2 + \omega \cdot 3 + 1$ là dạng viết gọn của
$$ \omega^{\omega^0 + \omega^0} + \omega^{\omega^0} + \omega^{\omega^0} + \omega^{\omega^0} + \omega^0 . $$
Một biểu thức cũng là một cây hữu hạn. Gốc ứng với cả biểu thức. Gốc có một nhánh cho mỗi số mũ, từ trái sang phải theo thứ tự của tổng, và ở cuối mỗi nhánh là cây của số mũ ấy. @fig:onot-codes cho thấy bốn mã. Cây của $0$ chỉ gồm gốc.

::: figure fig:onot-codes {fig=f13-onot-codes width=0.95}
Bốn mã dưới dạng cây: $3$, $\omega + 2$, $\omega^2 + \omega$ và $\omega^{\omega + 1}$. Mỗi đỉnh trừ gốc ứng với một ký hiệu $\omega$, và phần cây phía trên một đỉnh là số mũ của ký hiệu $\omega$ này.
:::

::: example ex:onot-codes (Các mã và các biểu thức không phải là mã)
Biểu thức $\omega^{\omega^2 + 1} + \omega^3$ là một mã: các số mũ là $\omega^2 + 1$ và $3$, cả hai đều là mã, và $\omega^2 + 1 > 3$. Biểu thức $1 + \omega$ có các số mũ $0$ và $1$, và chúng tăng, nên nó không phải là mã. Biểu thức $\omega^{1 + \omega} + 1$ cũng không phải là mã. Các số mũ của chính nó, $1 + \omega$ và $0$, thì giảm, nhưng $1 + \omega$ không phải là mã.
:::

## So sánh

Phần 2 của định nghĩa là một chương trình.

::: algorithm alg:onot-compare (So sánh hai biểu thức) {lean="none: dự kiến làm trong math3-lean với một kiểu riêng cho các mã"}
Đầu vào: các biểu thức $a$ và $b$ với các số mũ $a_1, \dots, a_k$ và $b_1, \dots, b_l$. Đầu ra: $<$, $=$ hoặc $>$.

1. Với $i = 1, 2, \dots, \min(k, l)$, so sánh $a_i$ và $b_i$ bằng chính thuật toán này. Nếu câu trả lời là $<$ hoặc $>$ thì trả về câu trả lời đó.
2. Trả về kết quả so sánh hai số $k$ và $l$.
:::

::: example ex:onot-compare (Một phép so sánh)
So sánh $a = \omega^{\omega^2 + 1} + \omega^3$ và $b = \omega^{\omega^2 + 1} + \omega^2 \cdot 5$, như trong @fig:onot-compare. Các số mũ thứ nhất đều là $\omega^2 + 1$. Các số mũ thứ hai là $3 = 1 + 1 + 1$ và $2 = 1 + 1$. Hai số mũ này trùng nhau ở cả hai vị trí mà chúng cùng có, và $3$ có thêm một số hạng. Vậy $2 < 3$, và $b < a$. Mã $b$ có sáu số hạng còn $a$ có hai số hạng, nhưng thuật toán không bao giờ đến chỗ so sánh 2 với 6.
:::

::: figure fig:onot-compare {fig=f13-onot-compare width=0.95}
Các cây của $\omega^{\omega^2 + 1} + \omega^3$ và $\omega^{\omega^2 + 1} + \omega^2 \cdot 5$. Các nhánh thứ nhất bằng nhau. Các nhánh thứ hai khác nhau, và đỉnh được đánh dấu ở bên trái không có đỉnh tương ứng ở bên phải. Chính đỉnh này quyết định kết quả.
:::

## Các mã là các số thứ tự dưới $\varepsilon_0$

Một biểu thức trở thành một số thứ tự nếu ta đọc các ký hiệu trong biểu thức đó như các phép toán của F3. *Giá trị* $o(a)$ của biểu thức $a$ được cho bởi
$$ o(0) = 0, \qquad o(\omega^{a_1} + \dots + \omega^{a_k}) = \omega^{o(a_1)} + \dots + \omega^{o(a_k)} . $$ {#eq:onot-value}
Bên trái là một biểu thức, còn bên phải là một tổng và các lũy thừa của các số thứ tự.

::: theorem thm:onot-order-type (Thứ tự của các mã) {lean="none: dự kiến làm trong math3-lean với một kiểu riêng cho các mã"}
Với các mã $a$ và $b$:

1. ta có $a < b$ khi và chỉ khi $o(a) < o(b)$, và $a = b$ khi và chỉ khi $o(a) = o(b)$;
2. ta có $o(a) < \varepsilon_0$, và mỗi số thứ tự dưới $\varepsilon_0$ là giá trị của đúng một mã.

Vậy các mã với thứ tự của @def:onot-code là một tập được sắp thứ tự tốt có kiểu $\varepsilon_0$.
:::

::: proof
Ta cần một tính chất của các số thứ tự. Nếu $\xi < \omega^\gamma$ và $\eta < \omega^\gamma$ thì $\xi + \eta < \xi + \omega^\gamma = \omega^\gamma$, theo phần 3 của @prop:oar-add-laws và @lem:oar-absorb. Vậy một tổng hữu hạn các số thứ tự nhỏ hơn $\omega^\gamma$ cũng nhỏ hơn $\omega^\gamma$.

*Phần 1.* Chỉ cần chỉ ra rằng $a < b$ kéo theo $o(a) < o(b)$. Khi đó $b < a$ kéo theo $o(b) < o(a)$, và $a = b$ kéo theo $o(a) = o(b)$. Ở mỗi phía có đúng một trong ba trường hợp xảy ra, nên các phép kéo theo này đảo ngược được.

Ta dùng quy nạp theo tổng số ký hiệu $\omega$ trong $a$ và $b$. Giả sử $a < b$, với các số mũ $a_1, \dots, a_k$ và $b_1, \dots, b_l$.

*Trường hợp 1: $a_j = b_j$ với $j \le k$, và $k < l$.* Khi đó $o(b) = o(a) + \sigma$, trong đó $\sigma$ là tổng các lũy thừa ứng với $b_{k + 1}, \dots, b_l$. Vì $\sigma > 0$ nên $o(b) > o(a)$.

*Trường hợp 2: $a_j = b_j$ với $j < i$, và $a_i < b_i$.* Gọi $\delta$ là tổng của $i - 1$ lũy thừa đầu tiên, là phần chung của $a$ và $b$. Khi đó $o(a) = \delta + \rho$, trong đó $\rho$ là tổng các lũy thừa ứng với $a_i, \dots, a_k$. Vì $a$ là một mã, ta có $a_j \le a_i < b_i$ với $j \ge i$. Hai mã bằng nhau có giá trị bằng nhau, còn với các mã nhỏ hơn thì ta áp dụng giả thiết quy nạp. Vậy $o(a_j) \le o(a_i) < o(b_i)$. Mỗi số hạng của $\rho$ nhỏ hơn $\omega^{o(b_i)}$, nên $\rho$ cũng nhỏ hơn số thứ tự đó. Do đó
$$ o(a) = \delta + \rho < \delta + \omega^{o(b_i)} \le o(b) . $$

*Phần 2.* Với khẳng định thứ nhất, ta dùng quy nạp theo mã $a$. Nhắc lại rằng $\varepsilon_0$ là cận trên nhỏ nhất của dãy $e_0 = \omega$, $e_{n + 1} = \omega^{e_n}$ (@eq:oar-epsilon-zero). Mã $a$ có hữu hạn số mũ và các giá trị của chúng nhỏ hơn $\varepsilon_0$, nên tất cả các giá trị này nhỏ hơn một $e_n$ chung. Khi đó mỗi số hạng của $o(a)$ nhỏ hơn $\omega^{e_n}$, và tổng cũng vậy. Do đó $o(a) < e_{n + 1} < \varepsilon_0$.

Ta chứng minh bằng [[transfinite-induction|quy nạp siêu hạn]] rằng mỗi $\alpha < \varepsilon_0$ là một giá trị. Với $\alpha = 0$, lấy mã $0$. Giả sử $\alpha > 0$, với dạng chuẩn $\omega^{\beta_1} \cdot c_1 + \dots + \omega^{\beta_m} \cdot c_m$. Theo phần 2 của @prop:oar-epsilon-zero, ta có $\beta_i < \alpha$. Vậy theo giả thiết quy nạp, ta có $\beta_i = o(b_i)$ với một mã $b_i$. Từ $\beta_1 > \dots > \beta_m$ và phần 1, ta được $b_1 > \dots > b_m$. Vậy
$$ \omega^{b_1} \cdot c_1 + \dots + \omega^{b_m} \cdot c_m $$
là một mã, và giá trị của mã này là $\alpha$. Theo phần 1, không mã nào khác có giá trị này.

Vậy $o$ là một song ánh từ tập các mã lên tập các số thứ tự dưới $\varepsilon_0$, và nó bảo toàn thứ tự.
:::

Chứng minh đã dùng việc các số mũ của một mã không tăng. Điều kiện này không chỉ cần cho tính duy nhất.

::: pitfall pit:onot-falling (Mọi biểu thức)
Thứ tự của @def:onot-code so sánh mọi biểu thức, kể cả những biểu thức không phải là mã. Trên tập mọi biểu thức, nó vẫn là một thứ tự tuyến tính, nhưng không phải là một thứ tự tốt:
$$ \omega > 1 + \omega > 1 + 1 + \omega > 1 + 1 + 1 + \omega > \dots $$
Hãy so sánh hai biểu thức đầu tiên. Số mũ đầu tiên của $\omega$ là $1$, còn số mũ đầu tiên của $1 + \omega$ là $0$. Biểu thức thứ hai và biểu thức thứ ba trùng nhau ở vị trí thứ nhất và khác nhau theo cùng cách ấy ở vị trí thứ hai. Mọi biểu thức này đều có giá trị là $\omega$. Vì vậy một chương trình làm việc với các mã phải kiểm tra rằng đầu vào của nó là một mã.
:::

## Hai cách đọc một tên

Từ đây ta dùng các chữ Hy Lạp $\alpha, \beta, \gamma$ cho các mã, và ta cũng viết $\alpha$ cho giá trị $o(\alpha)$. Theo định lý trên, cách viết này không gây hại gì cho thứ tự. Ta nói “mã” khi cần đến đối tượng hữu hạn, chẳng hạn khi một máy đọc nó. Ta nói “số thứ tự” khi chỉ có vị trí trong thứ tự là quan trọng.

@fig:onot-line cho thấy các mã đầu tiên đứng ở đâu. Các số thứ tự $e_0 = \omega$, $e_1 = \omega^\omega$, $e_2 = \omega^{\omega^\omega}$ và cứ thế tiếp tục, đều là giá trị của các mã, và chứng minh trên đã chỉ ra rằng mỗi mã nhỏ hơn một trong các số thứ tự ấy. Số thứ tự $\varepsilon_0$ không phải là giá trị của một mã nào.

::: figure fig:onot-line {fig=f13-onot-line width=1.0}
Các số thứ tự đến $\varepsilon_0$. Hình không vẽ theo tỉ lệ: mỗi phần giữa hai tháp được đánh dấu có kiểu thứ tự là tháp ở đầu bên phải của phần đó. Các tháp $e_0, e_1, e_2, \dots$ đến gần $\varepsilon_0$ tùy ý, còn chính $\varepsilon_0$ thì không có mã.
:::

::: check chk:onot-codes

1. Viết $\omega^{\omega + 1} + 2$ mà chỉ dùng các ký hiệu $0$, $+$ và $\omega$ có số mũ.
2. Trong các biểu thức $\omega + \omega^2$, $\omega^\omega + \omega^\omega$, $\omega^{\omega + \omega^2}$, những biểu thức nào là mã?
3. Mã nào lớn hơn, $\omega^\omega \cdot 7 + \omega^5$ hay $\omega^{\omega + 1}$? Thuật toán quyết định ở vị trí nào?
4. Chứng minh của trường hợp 2 cần việc $a$ là một mã ở chỗ nào?
:::
