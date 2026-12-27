---
title: "Lời giải"
source: content/F13-proof-theory/03-ordinal-notations/solutions.md
source_hash: "e418921a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:onot-opening

1. Ta có $M_2(2) = 1 + 2 \cdot (1 + 2 \cdot 1) = 7$.
2. “Có”. Nước đi đầu tiên đặt vào 99 hộp mức 0. Sau đó còn 99 nước đi nữa.
3. “Không”. Người chơi có thể lấy ra một hộp mức 1 và đặt vào một hộp mức 1, lặp đi lặp lại. Trong ví dụ, số $c_i$ không nhất thiết giảm nữa, vì nước đi có thể đặt lại các hộp mức $i$.
:::

::: answer chk:onot-codes

1. Đó là $\omega^{\omega^{\omega^0} + \omega^0} + \omega^0 + \omega^0$.
2. Chỉ có biểu thức thứ hai. Trong $\omega + \omega^2$ các số mũ tăng. Trong $\omega^{\omega + \omega^2}$ số mũ không phải là mã.
3. Mã $\omega^{\omega + 1}$ lớn hơn. Thuật toán quyết định ở vị trí đầu tiên, vì $\omega < \omega + 1$. Thừa số 7 và phần còn lại không có vai trò gì.
4. Chứng minh cần $a_j \le a_i$ với $j \ge i$. Nếu không có điều này, một số hạng sau của $a$ có thể lớn hơn $\omega^{o(b_i)}$. Với $a = 1 + \omega^2$ và $b = \omega$, các số mũ đầu tiên là $0 < 1$, nên $a < b$ theo định nghĩa, nhưng giá trị của $a$ là $\omega^2$.
:::

::: answer chk:onot-natural-sum

1. Tổng tự nhiên là $\omega^3 \cdot 2 + \omega + 2$. Các tổng thông thường là $(\omega^3 + \omega) + (\omega^3 + 2) = \omega^3 \cdot 2 + 2$ và $(\omega^3 + 2) + (\omega^3 + \omega) = \omega^3 \cdot 2 + \omega$.
2. “Có”, theo phần 2 của @prop:onot-natural-sum. Chứng minh của phần này cộng số đếm $m_\alpha(\xi)$ vào cả hai vế, và $\alpha$ lớn thế nào cũng không quan trọng.
3. Có những mã như vậy. Lấy $\alpha = \beta = \omega + 1$. Khi đó $\alpha + \beta = \beta + \alpha = \omega \cdot 2 + 1$, vì số 1 của số hạng thứ nhất bị hấp thụ. Tổng tự nhiên là $\omega \cdot 2 + 2$.
:::

::: answer chk:onot-norm

1. Ta có $N(\omega \cdot 2) = 4$, nên mỗi số hạng trong ba số hạng đầu có chuẩn 5. Tổng cộng $15 + 2 + 4 = 21$.
2. Số $3$ là một gốc có ba nhánh. Mã $\omega + 1$ là một gốc có một nhánh dài 2 cạnh và thêm một nhánh nữa. Mã $\omega^2$ là một gốc có một nhánh, và nhánh này tách làm hai. Mã $\omega^\omega$ là một cây không rẽ nhánh dài 3 cạnh.
3. “Không”. Mã $1 + \omega = \omega$ có chuẩn 2, còn $N(1) + N(\omega) = 3$.
:::

::: answer chk:onot-fundamental

1. Đó là $\omega^{\omega^2} + \omega^4$ và $\omega^{\omega^2 + \omega \cdot 2}$.
2. Đó là $0, 1, 2, 3, \omega$ và $\omega + 1$. Đường đi xuất phát từ $\omega^2$, đi tới $\omega \cdot 4$ và về sau tới $\omega + 4$. Từ đó trở đi, đường đi là $\omega + 3, \omega + 2, \omega + 1, \omega, 4, 3, 2, 1, 0$. Cả sáu mã đều nằm trên đường đi.
3. Việc này được dùng hai lần. Đường đi hữu hạn vì nó giảm trong một thứ tự tốt. Và đường đi kết thúc ở $0$, mà $0$ không lớn hơn $\beta$. Vậy trên đường đi có mã đầu tiên không lớn hơn $\beta$, và phần 2 chỉ ra rằng mã đó là $\beta$.
:::

::: answer chk:onot-arithmetic

1. Phần tử đầu tiên là 3, số của mã $2$. Phần còn lại là 1, số của mã $1$. Vậy biểu thức là $\omega^2 + 1$.
2. Công thức này có $\forall x$, $\forall y$ và $\forall z$ với cận $k$. Trong $\mathsf{PRA}$, một công thức có lượng từ bị chặn tương đương với một đẳng thức có một ký hiệu hàm (@lem:hilp-indicator và phần viết sau nó), và $\mathsf{PRA}$ có quy nạp cho các đẳng thức.
3. “Không”. Công thức này có các lượng từ $\forall i$ và $\exists j$ không có cận. Trong bổ đề, không có phép quy nạp nào của $\mathsf{PRA}$ được dùng cho $D$. Lý thuyết $T$ nhận thêm tiên đề $\mathrm{TI}(\varepsilon_0, D)$.
4. Với mỗi $\alpha$ có một chứng minh khác, và các chứng minh ngày càng dài. Một chứng minh của $\mathrm{TI}(\varepsilon_0, A)$ sẽ là một chứng minh hữu hạn duy nhất cho mọi mã cùng một lúc.
:::

::: answer chk:onot-pathological

1. Ta được $7 \sqsubset 6 \sqsubset 5 \sqsubset 4 \sqsubset 0 \sqsubset 1 \sqsubset 2 \sqsubset 3$.
2. Chứng minh chia trường hợp ở bên trong $\mathsf{PRA}$: các số đang xét là tốt hoặc xấu. Mỗi trường hợp cho ta khẳng định. Lý thuyết $\mathsf{PRA}$ chỉ cần biết rằng một trong các trường hợp xảy ra, không cần biết đó là trường hợp nào.
3. Nó kéo theo $\mathrm{Con}_{\mathsf{ZFC}}$. Nếu $\mathsf{ZFC}$ phi mâu thuẫn thì kiểu là $\omega$. Nếu không, thứ tự này không phải là một thứ tự tốt.
:::

::: answer chk:onot-multisets

1. Hộp $6$ có thể được thay bằng $\{2, 3\}$, $\{2, 2\}$ hoặc $\{3, 3\}$. Một hộp $2$ hoặc $3$ có thể được thay bằng $\{1, 1\}$, còn một hộp $1$ thì chỉ được lấy ra, không có gì thay vào. Vậy mỗi hộp $2$ hoặc $3$ gây ra nhiều nhất $1 + 2 = 3$ nước đi, và hộp $6$ gây ra nhiều nhất $1 + 3 + 3 = 7$ nước đi. Một ván chơi như vậy là $\{6\}$, $\{2, 3\}$, $\{1, 1, 3\}$, $\{1, 3\}$, $\{3\}$, $\{1, 1\}$, $\{1\}$, $\emptyset$.
2. Thứ tự của các số nguyên không bị chặn dưới tốt. Ván chơi $\{0\}, \{-1\}, \{-2\}, \dots$ không kết thúc.
3. Trong trường hợp thứ hai của bước 1. Các phần tử mới được thêm từng phần tử một, và sau hữu hạn bước thì tất cả đã có mặt. Với vô hạn phần tử mới thì định lý sai: hãy thay $1$ bằng vô hạn bản sao của $0$.
:::

::: answer chk:onot-computing

1. Có năm lời gọi. Lời gọi thứ nhất yêu cầu so sánh các số mũ đầu tiên, $2$ và $2$. Lời gọi thứ hai này so sánh $0$ với $0$ hai lần. Sau đó lời gọi thứ nhất so sánh các số mũ thứ hai, $0$ và $1$. Lời gọi cuối cùng này quyết định theo độ dài, và kết quả là $-1$.
2. Hai phép tổng cần phép so sánh, và phép tích cũng cần, vì nó dùng tổng thông thường. Chuẩn và bước không cần phép so sánh.
3. Các số mũ của $\omega + 2$ là $1, 0, 0$. Số mũ thứ nhất cho $\omega^{1 + 1} = \omega^2$, và mỗi số mũ còn lại cộng thêm $\omega + 1$. Vậy kết quả là $\omega^2 + (\omega + 1) + (\omega + 1) = \omega^2 + \omega \cdot 2 + 1$.
:::

## Bài tập

::: solution exr:onot-level-three
Theo @eq:onot-moves, các số ứng với các mức $0, 1, 2, 3$ là $1, 3, 7$ và $15$. Vậy có 15 nước đi. Các trạng thái đầu tiên là
$$ \begin{gathered} \omega^3, \quad \omega^2 \cdot 2, \quad \omega^2 + \omega \cdot 2, \quad \omega^2 + \omega + 2, \quad \omega^2 + \omega + 1, \\ \omega^2 + \omega, \quad \omega^2 + 2, \quad \omega^2 + 1, \quad \omega^2, \quad \omega \cdot 2 . \end{gathered} $$
:::

::: solution exr:onot-sort
Ta có $\omega^5 \cdot 9 + \omega^4 < \omega^\omega < \omega^\omega + \omega^5 < \omega^\omega \cdot 2 < \omega^{\omega + 3} \cdot 2 < \omega^{\omega \cdot 2}$. Các số mũ đầu tiên là $5$, $\omega$ (ba lần), $\omega + 3$ và $\omega \cdot 2$. Với ba mã có số mũ đầu tiên là $\omega$, phần còn lại quyết định: $0 < \omega^5 < \omega^\omega$.
:::

::: solution exr:onot-add
Ta có $\alpha \oplus \beta = \omega^{\omega + 1} \cdot 3 + \omega^3 + \omega^2 \cdot 2 + \omega + 3$. Với $\alpha + \beta$, các số hạng của $\alpha$ nhỏ hơn $\omega^{\omega + 1}$ bị hấp thụ, nên $\alpha + \beta = \omega^{\omega + 1} \cdot 3 + \omega^3 + \omega$. Tương tự, $\beta + \alpha = \omega^{\omega + 1} \cdot 3 + \omega^2 \cdot 2 + 3$.
:::

::: solution exr:onot-tower-norm
Ta có $N(\omega^{\omega^\omega}) = 4$ và $N(\omega^2) = 3$, nên chuẩn là 7. Cây có một gốc với hai nhánh. Nhánh thứ nhất là một đoạn không rẽ nhánh có bốn đỉnh. Nhánh thứ hai là một đỉnh có hai lá ở phía trên. Mã lớn nhất có chuẩn 7 là tháp gồm bảy ký hiệu $\omega$ khi viết không dùng các dạng viết gọn, và mã nhỏ nhất là số $7$.

Sau đây là lý do cho khẳng định tổng quát, bằng quy nạp theo $n$. Một mã có chuẩn $n$ có các số mũ với chuẩn nhiều nhất là $n - 1$. Theo giả thiết quy nạp, số mũ đầu tiên không lớn hơn tháp gồm $n - 1$ ký hiệu, vì các tháp thấp hơn thì nhỏ hơn. Nếu số mũ này bằng tháp ấy thì không còn số hạng nào khác. Số $n$ là mã nhỏ nhất, vì số duy nhất có chuẩn $n$ là $n$, và mọi mã khác có chuẩn $n$ đều vô hạn.
:::

::: solution exr:onot-sum-below
So sánh các số đếm trong $\alpha + \beta$ và $\alpha \oplus \beta$. Theo @eq:onot-ordinary-sum, tổng $\alpha + \beta$ có mọi số hạng của $\beta$ và một phần các số hạng của $\alpha$. Vậy $m_{\alpha + \beta}(\xi) \le m_{\alpha \oplus \beta}(\xi)$ với mỗi $\xi$. Nếu mọi số đếm trùng nhau thì hai mã bằng nhau. Nếu không, tại $\xi$ lớn nhất có hai số đếm khác nhau, $\alpha + \beta$ có số đếm nhỏ hơn, và $\alpha + \beta < \alpha \oplus \beta$ theo @lem:onot-count.

Khẳng định thứ hai là hiển nhiên với $\beta = 0$. Giả sử $\beta \ne 0$, và gọi $\gamma$ là phần của $\alpha$ không bị hấp thụ. Vậy các số mũ của $\alpha + \beta$ là $\gamma_1, \dots, \gamma_i, \beta_1, \dots, \beta_l$ với $\gamma_j \ge \beta_1$. Ở mỗi vị trí $j \le l$, danh sách này có một phần tử ít nhất bằng $\beta_j$: đó là một số mũ $\gamma_j \ge \beta_1 \ge \beta_j$, hoặc là $\beta_{j - i} \ge \beta_j$. Danh sách này ít nhất cũng dài bằng danh sách của $\beta$. Vậy $\beta \le \alpha + \beta$ theo @def:onot-code.
:::

::: solution exr:onot-sums-equal
Theo @eq:onot-ordinary-sum, tổng $\alpha + \beta$ có $i + l$ số hạng, trong đó $i$ là số các số mũ $\alpha_j \ge \beta_1$. Tổng tự nhiên có $k + l$ số hạng. Nếu hai tổng bằng nhau thì $i = k$, nên $\alpha_k \ge \beta_1$. Nếu $\alpha_k \ge \beta_1$ thì không số hạng nào bị hấp thụ, và danh sách $\alpha_1, \dots, \alpha_k, \beta_1, \dots, \beta_l$ đã được sắp sẵn. Vậy hai tổng bằng nhau.

Nếu $\beta + \alpha$ cũng bằng tổng tự nhiên thì $\beta_l \ge \alpha_1$. Kết hợp lại, ta được $\alpha_1 \ge \alpha_k \ge \beta_1 \ge \beta_l \ge \alpha_1$. Vậy mọi số mũ bằng nhau, tức là $\alpha = \omega^\xi \cdot k$ và $\beta = \omega^\xi \cdot l$. Trong trường hợp này cả ba mã đều là $\omega^\xi \cdot (k + l)$.
:::

::: solution exr:onot-natural-product

1. Các số mũ của $\omega + 1$ là $1$ và $0$. Các tổng của hai số mũ như vậy là $2, 1, 1, 0$. Vậy $(\omega + 1) \otimes (\omega + 1) = \omega^2 + \omega \cdot 2 + 1$. Tích thông thường là $(\omega + 1) \cdot \omega + (\omega + 1) = \omega^2 + \omega + 1$.
2. Ta có $\alpha_i \oplus \beta_j = \beta_j \oplus \alpha_i$, nên hai tích có cùng các số mũ. Với luật thứ hai, các số mũ của $\beta \oplus \gamma$ là các số mũ của $\beta$ và các số mũ của $\gamma$, được đếm gộp lại. Vậy ở cả hai vế, các số mũ là tất cả các $\alpha_i \oplus \beta_j$ và tất cả các $\alpha_i \oplus \gamma_j$.
3. Gọi $\xi$ là số mũ lớn nhất có các số đếm trong $\beta$ và $\gamma$ khác nhau. Theo @lem:onot-count, nó xuất hiện nhiều lần hơn trong $\gamma$. Gọi $\sigma$ là mã gồm mọi số hạng của $\beta$ có số mũ ít nhất là $\xi$. Khi đó $\beta = \sigma \oplus \beta'$ và $\gamma = \sigma \oplus \omega^\xi \oplus \gamma'$, trong đó mọi số mũ của $\beta'$ nhỏ hơn $\xi$. Các số mũ của $\alpha \otimes \beta'$ là $\alpha_i \oplus \beta'_j < \alpha_1 \oplus \xi$, theo phần 2 của @prop:onot-natural-sum. Vậy $\alpha \otimes \beta' < \omega^{\alpha_1 \oplus \xi} \le \alpha \otimes \omega^\xi$. Theo phần 2 của bài tập này và @prop:onot-natural-sum,
$$ \alpha \otimes \beta = (\alpha \otimes \sigma) \oplus (\alpha \otimes \beta') < (\alpha \otimes \sigma) \oplus (\alpha \otimes \omega^\xi) \le \alpha \otimes \gamma . $$
:::

::: solution exr:onot-number-exponents

1. Mã $0$ nhỏ hơn $\omega^\omega$. Một mã $\alpha \ne 0$ nhỏ hơn $\omega^\omega$ khi và chỉ khi số mũ đầu tiên của nó nhỏ hơn $\omega$, như trong phần 4 của @prop:onot-natural-sum. Các mã nhỏ hơn $\omega$ là các số tự nhiên, và các số mũ khác không lớn hơn số mũ đầu tiên. Theo @thm:onot-order-type, các mã nhỏ hơn $\omega^\omega$ có giá trị là các số thứ tự nhỏ hơn $\omega^\omega$, theo cùng thứ tự. Vậy kiểu của chúng là $\omega^\omega$.
2. Với số mũ đầu tiên $m$, tập này có các mã $\omega^m < \omega^m + 1 < \omega^m + \omega < \dots < \omega^m + \omega^m$. Đó là $m + 2$ mã, và tất cả đứng trước các mã có số mũ đầu tiên $m + 1$. Vậy trong tập này, mỗi mã chỉ có hữu hạn mã nhỏ hơn nó. Tập này vô hạn. Kiểu của nó là $\omega$.
:::

::: solution exr:onot-finite-splits
Một mã được xác định bởi các số đếm của nó. Theo @eq:onot-count-sum, đẳng thức $\beta \oplus \gamma = \alpha$ có nghĩa là $m_\beta(\xi) + m_\gamma(\xi) = m_\alpha(\xi)$ với mỗi $\xi$. Vậy $m_\beta(\xi)$ có thể là bất kỳ số nào từ $0$ đến $m_\alpha(\xi)$, và nó xác định $m_\gamma(\xi)$. Số các cặp là tích của tất cả các số $m_\alpha(\xi) + 1$, lấy trên các số mũ $\xi$ của $\alpha$. Với $\omega^2 + \omega \cdot 3 + 1$, tích này là $2 \cdot 4 \cdot 2 = 16$. Với tổng thông thường, khẳng định sai, vì $n + \omega = \omega$ với mỗi số $n$.
:::

::: solution exr:onot-other-choice

1. Lấy $n = 3$ và $\beta = \omega^2$. Khi đó $N(\beta) = 3$, nhưng phần tử của dãy ở vị trí 3 là $\omega \cdot 2 < \omega^2$. Vậy phần 2 sai. Đường đi từ $\omega^\omega$ với số 3 đi tới $\omega \cdot 2$ ngay ở bước đầu tiên. Nó đã nhảy qua $\omega^2$ và không bao giờ gặp mã này. Vậy phần 3 sai.
2. Cho $\lambda$ là một mã giới hạn. Theo phần 3 của @prop:onot-trees, chỉ có hữu hạn mã $\beta < \lambda$ có $N(\beta) \le n$. Vì $\lambda$ là cận trên nhỏ nhất của dãy, mỗi mã đó nhỏ hơn một $\lambda[m]$ nào đó. Dãy này tăng, nên có một vị trí $m$ dùng được cho tất cả các mã đó. Lấy $g_\lambda(0)$ là một vị trí như vậy cho $n = 0$, và lấy $g_\lambda(n + 1)$ là một vị trí như vậy cho $n + 1$ mà còn lớn hơn $g_\lambda(n)$. Các dãy mới thỏa mãn phần 1 và phần 2. Chứng minh của phần 3 trong bài chỉ dùng phần 1, phần 2 và thứ tự tốt, nên phần 3 cũng đúng.
:::

::: solution exr:onot-norm-sums
Chuẩn là tổng của $1 + N(\xi)$ trên mọi số hạng $\omega^\xi$, mỗi số hạng được đếm đúng bằng số lần nó xuất hiện. Tổng tự nhiên giữ lại mọi số hạng của cả hai mã, nên các chuẩn cộng lại với nhau. Tổng thông thường mất các số hạng của $\alpha$ bị hấp thụ. Mỗi số hạng bị mất có chuẩn ít nhất là 1. Vậy $N(\alpha + \beta) \le N(\alpha) + N(\beta)$, và dấu bằng xảy ra khi và chỉ khi không số hạng nào bị mất. Theo @exr:onot-sums-equal, đây là trường hợp $\alpha + \beta = \alpha \oplus \beta$. Với câu hỏi cuối, lấy $\alpha = 3000$ và $\beta = \omega^\omega$. Khi đó $\alpha < \beta$, $N(\alpha) = 3000$ và $N(\beta) = 3$.
:::

::: solution exr:onot-walks

1. Chỉ cần xét một bước. Số hạng cuối của $\gamma + \xi$ là số hạng cuối của $\xi \ne 0$, nên bước này cho ta $\gamma + \xi[n]$. Vì $\xi[n] < \xi$, số mũ đầu tiên của $\xi[n]$ không lớn hơn số mũ đầu tiên của $\xi$. Vậy tổng mới có cùng tính chất, và lập luận này dùng lại được.
2. Ở đây cũng chỉ cần xét một bước. Nếu $\xi$ là mã giới hạn thì $\omega^\xi[n] = \omega^{\xi[n]}$ là một bước. Giả sử $\xi = \eta + 1$. Bước từ $\omega^\xi$ cho ta $\omega^\eta \cdot (n + 1)$. Theo phần 3 của @lem:onot-norm-step, ta có $\omega^\eta \to_n 0$. Vậy theo phần 1, $\omega^\eta \cdot (j + 1) \to_n \omega^\eta \cdot j$ với $j \ge 1$, và sau $n$ đường đi như vậy ta tới $\omega^\eta$.
3. Ta dùng quy nạp theo $N(\lambda)$. Viết $\lambda = \gamma + \omega^\delta$. Theo phần 1, chỉ cần chỉ ra $\omega^\delta[n + 1] \to_{n + 1} \omega^\delta[n]$. Nếu $\delta = \eta + 1$, điều này nói rằng $\omega^\eta \cdot (n + 2) \to_{n + 1} \omega^\eta \cdot (n + 1)$, và ta đã thấy điều đó trong phần 2. Nếu $\delta$ là mã giới hạn thì $\delta[n + 1] \to_{n + 1} \delta[n]$ theo giả thiết quy nạp, và phần 2 cho ta khẳng định.
4. Ta chỉ ra điều này cho mỗi bước của đường đi với $n$. Bước từ một số thứ tự kế tiếp không phụ thuộc vào số ấy. Với một mã giới hạn $\lambda$, ta có $\lambda \to_{n + 1} \lambda[n + 1] \to_{n + 1} \lambda[n]$ theo phần 3. Vậy đường đi với $n + 1$ lần lượt gặp mỗi mã của đường đi với $n$.
:::

::: solution exr:onot-count-codes
Các số đó là 719, 1842, 4766 và 12486. Hàm `Count` của gói dùng @eq:onot-trees. Nó xét các số mũ có chuẩn $0$, rồi các số mũ có chuẩn $1$, và cứ thế tiếp tục. Với mỗi $m \le n$, nó giữ số các mã có chuẩn $m$ chỉ dùng những số mũ đã xét cho đến lúc đó. Cách này không cần danh sách nào. Số các mã có chuẩn 100 có 45 chữ số. Không thể lập được một danh sách gồm nhiều mã đến như vậy.
:::

::: solution exr:onot-lean-compare
Tệp dưới đây đã được kiểm tra bằng Lean 4 và Mathlib, và không có `sorry` nào. Một biểu thức được lưu bằng số mũ đầu tiên và phần còn lại của nó, như trong @eq:onot-order-pra. Vậy một phép đệ quy làm công việc của cả hai bước của @alg:onot-compare. Phép toán `then` trên `Ordering` trả về câu trả lời thứ nhất nếu đó không phải là `eq`, và trả về câu trả lời thứ hai nếu đó là `eq`.

```lean
import Mathlib.Data.Ordering.Basic
import Mathlib.Tactic.Cases

/-- `zero` is `0`, and `cons a u` is `ω ^ a + u`: an expression as the list of its exponents. -/
inductive Expr
  | zero : Expr
  | cons : Expr → Expr → Expr
  deriving DecidableEq

namespace Expr

/-- The comparison: the first exponents decide, then the rest. -/
def cmp : Expr → Expr → Ordering
  | zero, zero => .eq
  | zero, cons _ _ => .lt
  | cons _ _, zero => .gt
  | cons a u, cons b v => (cmp a b).then (cmp u v)

/-- An expression is a code if the exponents are codes and do not go up. -/
def isCode : Expr → Bool
  | zero => true
  | cons a zero => a.isCode
  | cons a (cons b v) => a.isCode && (cons b v).isCode && cmp b a != .gt

def one : Expr := cons zero zero
def two : Expr := cons zero one
def three : Expr := cons zero two
/-- `ω ^ 2 + 1` -/
def e : Expr := cons two one
/-- `ω ^ (ω ^ 2 + 1) + ω ^ 3` -/
def left : Expr := cons e (cons three zero)
/-- `ω ^ (ω ^ 2 + 1) + ω ^ 2 * 5` -/
def right : Expr :=
  cons e (cons two (cons two (cons two (cons two (cons two zero)))))

example : left.isCode = true ∧ right.isCode = true := by decide
example : cmp right left = .lt := by decide
/-- `1 + ω` is no code. -/
example : (cons zero (cons one zero)).isCode = false := by decide

theorem cmp_eq (a b : Expr) : cmp a b = .eq ↔ a = b := by
  induction a generalizing b with
  | zero => cases b <;> simp [cmp]
  | cons a u iha ihu => cases b <;> simp [cmp, Ordering.then_eq_eq, iha, ihu]

theorem cmp_swap (a b : Expr) : (cmp a b).swap = cmp b a := by
  induction a generalizing b with
  | zero => cases b <;> rfl
  | cons a u iha ihu => cases b <;> simp [cmp, Ordering.swap_then, iha, ihu]

end Expr
```
:::

::: solution exr:onot-two-power

1. Ta có $2^{\omega + 5} = \omega^{\omega^0} \cdot 2^5 = \omega \cdot 32$. Với $\omega \cdot 32$ có 32 số mũ $1$, và mỗi số mũ cho $1^- = 0$, nên $\alpha' = 32$ và $2^{\omega \cdot 32} = \omega^{32}$. Với $\omega^2 + \omega \cdot 3 + 1$, ta được $\alpha' = \omega + 3$, nên lũy thừa là $\omega^{\omega + 3} \cdot 2$. Với $\omega^\omega + \omega \cdot 2$, số mũ $\omega$ giữ nguyên, nên $\alpha' = \omega^\omega + 2$ và lũy thừa là $\omega^{\omega^\omega + 2}$.
2. Mã $2^\alpha$ có $2^n$ số hạng, tất cả đều bằng $\omega^{\alpha'}$. Tổng tự nhiên của hai bản sao có $2^{n + 1}$ số hạng như vậy. Mã $\alpha + 1$ có cùng các số mũ $\alpha_i$ và có số $n + 1$. Vậy tổng này là $2^{\alpha + 1}$.
3. Nếu $1 \le \xi < \zeta$ thì $\xi^- < \zeta^-$. Điều này hiển nhiên với hai số và với hai số mũ vô hạn. Nếu $\xi$ là một số còn $\zeta$ thì không, thì $\xi^-$ là một số còn $\zeta^- = \zeta$ là vô hạn. Vậy việc so sánh các danh sách gồm tất cả các $\xi^-$ cho cùng câu trả lời như việc so sánh các danh sách số mũ $\xi$. Viết $\alpha = \alpha^\circ + n$ và $\beta = \beta^\circ + m$, trong đó $\alpha^\circ$ và $\beta^\circ$ có các số mũ ít nhất là 1. Giả sử $\alpha < \beta$. Nếu $\alpha^\circ = \beta^\circ$ thì $n < m$. Hai lũy thừa có cùng một số hạng, lần lượt $2^n$ lần và $2^m$ lần, và $2^n < 2^m$. Nếu $\alpha^\circ \ne \beta^\circ$ thì $\alpha^\circ < \beta^\circ$, vì các số hạng $\omega^0$ đứng ở cuối và là các số hạng nhỏ nhất. Vậy $\alpha' < \beta'$. Các số mũ đầu tiên quyết định, và $2^\alpha < 2^\beta$.
4. Trong phần này mọi ký hiệu là các phép toán trên các số thứ tự. Với $\xi \ge 1$, ta có $1 + \xi^- = \xi$. Ngoài ra $2^\omega$ là cận trên nhỏ nhất của tất cả các $2^n$ với $n < \omega$, nên $2^\omega = \omega$. Theo @prop:oar-exp-laws,
$$ 2^{\omega^\xi} = 2^{\omega^{1 + \xi^-}} = 2^{\omega \cdot \omega^{\xi^-}} = (2^\omega)^{\omega^{\xi^-}} = \omega^{\omega^{\xi^-}} . $$
Một lũy thừa có số mũ là một tổng là tích của các lũy thừa. Vậy $2^{o(\alpha)}$ là tích của $\omega^{\omega^{\alpha_1^-}}, \dots, \omega^{\omega^{\alpha_k^-}}$ và $2^n$. Tích này là $\omega^{\alpha'} \cdot 2^n$.
5. Hàm đưa số của $\alpha$ tới số của $2^\alpha$ là đệ quy nguyên thủy, theo các phép đệ quy của @prop:onot-arithmetization và hàm $2^n$ trên các số. Lý thuyết $\mathsf{PRA}$ chứng minh phần 2 và phần 3 cho mọi mã. Các chứng minh trên đây là những phép quy nạp trên các danh sách, với các số đếm và các phần tử đầu tiên. Phần 4 nói về các số thứ tự. Lý thuyết $\mathsf{PRA}$ không phát biểu được phần này, và Chương 4 không cần phần này ở bên trong $\mathsf{PRA}$.
:::

::: solution exr:onot-no-next
Số chẵn $2e$ sẽ đại diện cho chương trình $P_e$. Nếu $P_e$ dừng trên đầu vào $e$ thì phần tử kế tiếp sau $2e$ sẽ là một số lẻ chứa số bước. Nếu không, phần tử kế tiếp sẽ là một số không cho thấy điều gì như thế.

Cho $\pi$ là phép ghép cặp của @eq:rgm-pairing. Mỗi số lẻ là $2s + 1$ với $s = \pi(e, t)$ cho đúng một cặp $(e, t)$. Ta gán cho mỗi số một khóa, là một cặp số:

- khóa của $2e$ là $(e, 0)$;
- khóa của $2 \pi(e, t) + 1$ là $(e, 1)$ nếu $P_e$ dừng trên đầu vào $e$ sau đúng $t$ bước;
- khóa của $2s + 1$ là $(s, 2)$ trong mọi trường hợp còn lại.

Các khóa tính được, vì ta có thể chạy $P_e$ trong $t$ bước. Hai số không bao giờ có cùng khóa: một chương trình dừng sau nhiều nhất một số bước $t$. Đặt $x \sqsubset y$ nếu khóa của $x$ đứng trước khóa của $y$, so sánh trước hết theo thành phần thứ nhất rồi theo thành phần thứ hai. Đây là một thứ tự tuyến tính tính được. Với mỗi $e$ có ít nhất một và nhiều nhất ba khóa có thành phần thứ nhất $e$. Vậy thứ tự này có vô hạn phần tử, và trước mỗi phần tử chỉ có hữu hạn phần tử. Kiểu là $\omega$.

Giả sử có một chương trình tìm được phần tử kế tiếp. Giả sử số $e$ được cho trước. Chương trình này tính phần tử $y$ đứng ngay sau $2e$, và ta tính khóa của $y$. Nếu $P_e$ dừng trên $e$ thì có một số mang khóa $(e, 1)$, và số đó là $y$. Nếu không, khóa của $y$ không phải là $(e, 1)$. Vậy ta có thể quyết định tập $K$, và điều này mâu thuẫn với @thm:halt-halting.
:::

::: solution exr:onot-computable-types

1. Giả sử $(D, \sqsubset)$ có kiểu $\alpha$, và giả sử $\beta < \alpha$. Phép đẳng cấu với $\alpha$ đưa một phần tử $a \in D$ nào đó tới $\beta$. Vậy tập $D_a = \{x \in D : x \sqsubset a\}$ có kiểu $\beta$. Tập $D_a$ quyết định được, vì $a$ là một số cố định.
2. Gọi $D$ là tập các số của các mã, với thứ tự $\prec$. Cả hai đều đệ quy nguyên thủy theo @prop:onot-arithmetization, và kiểu là $\varepsilon_0$ theo @thm:onot-order-type. Để có một kiểu lớn hơn một lượng bằng 1, ta dời thứ tự này: đặt $D^+ = \{x + 1 : x \in D\} \cup \{0\}$, sắp các số $x + 1$ như các số $x$, và lấy $0$ làm phần tử lớn nhất. Đây là một thứ tự tốt tính được có kiểu $\varepsilon_0 + 1$.
3. Mỗi thứ tự tốt tính được do hai chương trình cho, và tập các cặp chương trình là đếm được. Vậy tập các kiểu cũng đếm được. Tập các số thứ tự đếm được thì không đếm được (@sec:wo-countable). Vậy có một số thứ tự đếm được không phải là kiểu như vậy. Gọi $\delta$ là số nhỏ nhất trong các số thứ tự đó. Tập rỗng có kiểu 0, nên $\delta \ne 0$. Nếu $\delta = \eta + 1$ thì $\eta$ là một kiểu, và cách dựng trong phần 2 cho ta kiểu $\eta + 1$. Vậy $\delta$ là một số thứ tự giới hạn. Theo phần 1, các kiểu là đúng các số thứ tự nhỏ hơn $\delta$.
:::

::: solution exr:onot-descent-back

1. Lấy $i \ge s$. Hai danh sách $M_i$ và $M_{i + 1}$ có chung $p - 1$ phần tử đầu tiên. Nếu $M_i$ không còn phần tử nào khác thì nó là phần đầu của $M_{i + 1}$, nên $M_i \le M_{i + 1}$. Điều này sai. Vậy mỗi $M_i$ với $i \ge s$ có một phần tử $x_i$ ở vị trí $p$. Từ $M_{i + 1} < M_i$ ta được $x_{i + 1} \le x_i$. Các phần tử này thay đổi mãi không thôi, nên $x_{i + 1} < x_i$ với vô hạn $i$. Hãy đi dọc theo dãy và viết ra mỗi phần tử nhỏ hơn phần tử ngay trước nó. Dãy này giảm trong $L$. Một chương trình với oracle là $(M_i)$ và thứ tự của $L$ tính được dãy này.
2. Ta dùng quy nạp theo $p$. Theo giả thiết quy nạp, $p - 1$ phần tử đầu tiên là $c_1, \dots, c_{p - 1}$ kể từ một giai đoạn nào đó. Như trong phần 1, kể từ đó các danh sách có một phần tử ở vị trí $p$. Nếu phần tử này thay đổi mãi không thôi thì ta có trường hợp của phần 1. Vậy nó là một số cố định $c_p$ kể từ một giai đoạn nào đó. Dãy này được định nghĩa bởi
$$ c_p = x \; \leftrightarrow \; \exists s \, \forall i \ge s \; \bigl( M_i \text{ có ít nhất } p \text{ phần tử, và phần tử ở vị trí } p \text{ là } x \bigr) . $$
Đây là một công thức của số học với dãy $(M_i)$ làm tham số, nên $c$ tồn tại theo tiên đề nội hàm số học.
3. Giả sử $M_i$ có $l$ phần tử. Theo phần 2 có một $j > i$ sao cho $M_j$ bắt đầu bằng $c_1, \dots, c_{l + 1}$. Ta có $M_j < M_i$. Nếu $M_i$ trùng với $c$ ở cả $l$ vị trí của nó thì nó là phần đầu của $M_j$, và $M_i < M_j$. Vậy có một vị trí đầu tiên $q_i \le l$ mà ở đó $M_i$ và $c$ khác nhau. Đó cũng là vị trí đầu tiên mà ở đó $M_i$ và $M_j$ khác nhau. Vì $M_j < M_i$, phần tử của $M_i$ lớn hơn. Với mỗi $p$, kể từ một giai đoạn nào đó, $p$ phần tử đầu tiên của $M_i$ là các phần tử của $c$, nên $q_i > p$ kể từ đó.
4. Các phần tử của mỗi $M_j$ không tăng, nên $c_1 \ge c_2 \ge \dots$ Xét $q = q_i \ge 2$. Phần tử của $M_i$ ở vị trí $q - 1$ là $c_{q - 1}$, còn phần tử ở vị trí $q$ lớn hơn $c_q$ và không lớn hơn $c_{q - 1}$. Vậy $c_{q - 1} > c_q$. Theo phần 3, điều này đúng với vô hạn vị trí $q$. Những phần tử của $c$ mà nhỏ hơn phần tử đứng ngay trước chúng tạo thành một dãy giảm trong $L$.
5. Dãy trong phần 4 được tính từ $c$ và thứ tự của $L$. Các phần tử ở vị trí $p$ hội tụ tới $c_p$, nên $c$ tính được theo giới hạn với oracle $(M_i)$. Theo bổ đề giới hạn (@thm:ahier-limit) với oracle này, $c$ tính được từ bước nhảy của $(M_i)$. Vậy một bước nhảy là đủ. Chứng minh chỉ ra, bằng tiên đề nội hàm số học: nếu $\omega^X$ có một dãy giảm mãi mãi thì $X$ có một dãy như vậy. Đây là mệnh đề “nếu $X$ là một thứ tự tốt thì $\omega^X$ là một thứ tự tốt”, trong đó một thứ tự tốt là một thứ tự tuyến tính không có dãy nào như vậy. Hirst chỉ ra rằng trên một lý thuyết nền yếu, mệnh đề này tương đương với tiên đề nội hàm số học [@hirst1994]. Vậy không thể tránh được bước nhảy này. Chương 11 có chứng minh của chiều ngược lại.
:::
