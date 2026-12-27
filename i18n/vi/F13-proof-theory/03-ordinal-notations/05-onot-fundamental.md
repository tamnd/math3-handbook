---
title: "Các bước đi xuống"
source: content/F13-proof-theory/03-ordinal-notations/05-onot-fundamental.md
source_hash: "0af6b022"
translator: agent
reviewed_by: ""
---

Trong trò chơi tự do, người chơi lựa chọn. Với một chương trình, hay với một công thức mô tả trò chơi, một quy tắc cố định thì tốt hơn: trạng thái $\alpha$ và một số $n$ xác định trạng thái tiếp theo. Từ một số thứ tự kế tiếp $\alpha + 1$, trạng thái tiếp theo là $\alpha$. Với một số thứ tự giới hạn như $\omega^\omega$, trong các số thứ tự nhỏ hơn nó không có số thứ tự lớn nhất, nên ta phải cố định một số thứ tự nhỏ hơn cho mỗi $n$. Mục này đưa ra một cách chọn cho mọi số thứ tự giới hạn dưới $\varepsilon_0$, và phần còn lại của cuốn sách dùng cách chọn này. Sau đó mục này trả lời một câu hỏi: trên đường đi xuống, ta gặp những mã nào?

## Một dãy cho mỗi số thứ tự giới hạn

Mỗi mã $\alpha \ne 0$ có một số hạng cuối. Viết $\alpha = \gamma + \omega^\delta$, trong đó $\omega^\delta$ là số hạng cuối và $\gamma$ là tổng của các số hạng còn lại. Nếu $\delta = 0$ thì số hạng cuối là $1$, và $\alpha = \gamma + 1$ là một số thứ tự kế tiếp. Nếu $\delta > 0$ thì $\alpha$ là một số thứ tự giới hạn, và ta gọi $\alpha$ là một *mã giới hạn*.

::: definition def:onot-fundamental-sequence (Dãy cơ bản) {lean="none: dự kiến làm trong math3-lean với một kiểu riêng cho các mã"}
Cho $\lambda = \gamma + \omega^\delta$ là một mã có số hạng cuối $\omega^\delta$ và $\delta > 0$. **Dãy cơ bản** của $\lambda$ là dãy các mã $\lambda[0], \lambda[1], \lambda[2], \dots$ với
$$ \lambda[n] = \gamma + \omega^\delta[n], \qquad \omega^{\eta + 1}[n] = \omega^\eta \cdot (n + 1), \qquad \omega^\delta[n] = \omega^{\delta[n]} \; \text{ nếu } \delta \text{ là số thứ tự giới hạn.} $$ {#eq:onot-fundamental}
Một *bước với số* $n$ đi từ $\alpha + 1$ tới $\alpha$, và từ một số thứ tự giới hạn $\lambda$ tới $\lambda[n]$. Không có bước nào đi từ $0$. *Đường đi* từ $\alpha$ với số $n$ là dãy các mã bắt đầu bằng $\alpha$ và tiếp tục bằng các bước với số $n$.
:::

Quy tắc thứ ba là một phép đệ quy theo số mũ, và số mũ có ít ký hiệu $\omega$ hơn. Các tổng trong định nghĩa là các mã: mỗi số mũ của $\gamma$ ít nhất là $\delta$, còn các số mũ trong $\omega^\delta[n]$ nhỏ hơn $\delta$, như phần 1 của @lem:onot-norm-step chỉ ra. Ta cũng viết $(\alpha + 1)[n] = \alpha$ và $0[n] = 0$, để $\alpha[n]$ có nghĩa với mỗi mã. @fig:onot-fundamental có bốn ví dụ.

::: figure fig:onot-fundamental {fig=f13-onot-fundamental width=1.0}
Các phần tử đầu tiên của bốn dãy cơ bản, của $\omega^2$, $\omega^2 + \omega$, $\omega^\omega$ và $\omega^{\omega + 1}$. Chỉ số hạng cuối của mã thay đổi. Nếu số mũ của số hạng này là một số thứ tự kế tiếp, dãy lặp lại một lũy thừa nhỏ hơn. Nếu số mũ ấy là một số thứ tự giới hạn, dãy tiếp tục ở bên trong số mũ.
:::

::: example ex:onot-fundamental (Vài phần tử)
Ta có $\omega = \omega^{0 + 1}$, nên $\omega[n] = \omega^0 \cdot (n + 1) = n + 1$. Khi đó $\omega^\omega[n] = \omega^{\omega[n]} = \omega^{n + 1}$, và $\omega^{\omega^\omega}[2] = \omega^{\omega^3}$. Với một mã có nhiều số hạng hơn, $(\omega^\omega + \omega^2 \cdot 2)[1] = \omega^\omega + \omega^2 + \omega \cdot 2$.
:::

Những cuốn sách khác lấy $\omega^{\eta + 1}[n] = \omega^\eta \cdot n$. Khi đó $\omega[0] = 0$. Với cách chọn của chúng tôi, mỗi dãy bắt đầu muộn hơn một vị trí. Điều này làm cho một số công thức của Chương 5 ngắn hơn, và làm thay đổi giá trị của các hàm ở chương đó. Vì vậy hãy so sánh các quy ước trước khi bạn so sánh các số lấy từ hai cuốn sách.

## Một đường đi gặp những gì

Lấy $\omega^2$ và $n = 2$. Đường đi bắt đầu bằng $\omega^2$, $\omega \cdot 3$, $\omega \cdot 2 + 3$, $\omega \cdot 2 + 2$, và cứ thế tiếp tục: đó là @eq:onot-thirteen. Đường đi này nhảy qua $\omega \cdot 2 + 7$, và nó gặp $\omega + 3$. Các mã mà nó bỏ qua là các mã dài.

::: lemma lem:onot-norm-step (Đường đi gặp mọi mã ngắn) {lean="none: dự kiến làm trong math3-lean với một kiểu riêng cho các mã"}
Cho $\lambda$ là một mã có giá trị là số thứ tự giới hạn, cho $\alpha$ và $\beta$ là các mã, và cho $n \in \mathbb{N}$.

1. Ta có $\lambda[n] < \lambda[n + 1] < \lambda$.
2. Nếu $\beta < \lambda$ và $N(\beta) \le n$ thì $\beta < \lambda[n]$.
3. Mỗi đường đi từ $\alpha$ đều hữu hạn và kết thúc bằng $0$. Nếu $\beta < \alpha$ và $N(\beta) \le n$ thì đường đi từ $\alpha$ với số $n$ gặp $\beta$.
:::

::: proof
Viết $\lambda = \gamma + \omega^\delta$ với số hạng cuối $\omega^\delta$.

*Phần 1.* Ta dùng quy nạp theo $N(\lambda)$. Nếu $\delta = \eta + 1$ thì $\omega^\eta \cdot (n + 1) < \omega^\eta \cdot (n + 2) < \omega^{\eta + 1}$ theo @def:onot-code. Nếu $\delta$ là một số thứ tự giới hạn thì giả thiết quy nạp cho ta $\delta[n] < \delta[n + 1] < \delta$, và các lũy thừa của $\omega$ có cùng thứ tự. Trong cả hai trường hợp, hãy đặt $\gamma$ vào phía trước. Các số hạng của $\gamma$ trùng nhau, và thứ tự giữ nguyên.

*Phần 2.* Ta lại dùng quy nạp theo $N(\lambda)$. Giả sử $\beta < \lambda$ và $N(\beta) \le n$.

Nếu $\beta \le \gamma$ thì $\beta \le \gamma < \gamma + \omega^\delta[n] = \lambda[n]$, vì $\omega^\delta[n] > 0$.

Giả sử $\beta > \gamma$. Ta khẳng định rằng mã $\beta$ bắt đầu bằng tất cả các số hạng của $\gamma$. Nếu không phải như vậy thì chỗ khác nhau đầu tiên của $\beta$ và $\gamma$ là một vị trí mà $\gamma$ vẫn còn số hạng, và vì $\beta > \gamma$ nên số mũ của $\beta$ ở vị trí đó lớn hơn. Khi đó cũng vị trí ấy cho thấy $\beta > \gamma + \omega^\delta = \lambda$, và ta có mâu thuẫn. Vậy $\beta = \gamma + \rho$, trong đó $\rho \ne 0$ là phần còn lại của mã. Gọi $\xi$ là số mũ đầu tiên của $\rho$. Nếu $\xi \ge \delta$ thì $\beta \ge \lambda$. Vậy $\xi < \delta$. Mọi số hạng của $\rho$ có số mũ nhiều nhất là $\xi$. Có nhiều nhất $n$ số hạng, vì mỗi số hạng có một ký hiệu $\omega$ và $N(\rho) \le N(\beta) \le n$. Ta cũng có $N(\xi) < N(\rho) \le n$.

- Giả sử $\delta = \eta + 1$. Khi đó $\xi \le \eta$, và $\rho$ có nhiều nhất $n$ số hạng, với các số mũ nhiều nhất là $\eta$. Vậy $\rho \le \omega^\eta \cdot n < \omega^\eta \cdot (n + 1) = \omega^\delta[n]$.
- Giả sử $\delta$ là một số thứ tự giới hạn. Chuẩn của $\delta$ nhỏ hơn chuẩn của $\lambda$, và ta có $\xi < \delta$ và $N(\xi) \le n$. Giả thiết quy nạp cho ta $\xi < \delta[n]$. Số mũ đầu tiên của $\rho$ nhỏ hơn $\delta[n]$, nên $\rho < \omega^{\delta[n]} = \omega^\delta[n]$.

Trong cả hai trường hợp, ta có $\beta = \gamma + \rho < \gamma + \omega^\delta[n] = \lambda[n]$.

*Phần 3.* Mỗi bước đi tới một mã nhỏ hơn, theo phần 1. Không có dãy giảm vô hạn các mã (@thm:onot-order-type), nên đường đi kết thúc, và nó chỉ có thể kết thúc ở $0$. Giả sử $\beta < \alpha$ và $N(\beta) \le n$. Nếu đường đi đang ở một mã $\zeta > \beta$ thì mã tiếp theo vẫn ít nhất là $\beta$. Với $\zeta = \zeta' + 1$, điều này đúng vì $\beta \le \zeta'$. Với một số thứ tự giới hạn $\zeta$, điều này đúng theo phần 2. Vậy đường đi không bao giờ nhảy từ phía trên $\beta$ xuống phía dưới $\beta$. Nó bắt đầu ở phía trên $\beta$ và kết thúc ở $0 \le \beta$, nên nó gặp $\beta$.
:::

Phần 2 nói rằng các $\lambda[n]$ đến gần $\lambda$ tùy ý: mỗi $\beta < \lambda$ đều nhỏ hơn $\lambda[N(\beta)]$. Vậy $\lambda$ là cận trên nhỏ nhất của dãy cơ bản của nó. Cận trong bổ đề gần như là cận tốt nhất. Nếu $N(\beta) \le n + 1$ thì $\rho$ có nhiều nhất $n + 1$ số hạng, và $N(\xi) \le n$. Cùng chứng minh đó cho ta $\beta \le \lambda[n]$, và đường đi vẫn gặp $\beta$. Với $N(\beta) = n + 2$, điều này có thể không còn đúng: đường đi từ $\omega$ đi tới $n + 1$ và không bao giờ gặp $n + 2$. Một chương trình đã kiểm tra phần 2 cho tất cả 447 cặp mã $\beta < \lambda$ có chuẩn nhiều nhất là 5, với $\lambda$ là số thứ tự giới hạn, và cho mỗi $n$ từ $N(\beta)$ đến 8.

Một số lớn hơn cho ta một đường đi ít nhất cũng dài bằng đường đi cũ, và đường đi mới gặp ít nhất cũng nhiều mã như thế. Đường đi từ $\alpha$ với số $n + 1$ gặp mỗi mã mà đường đi với số $n$ gặp. Điều này không suy ra từ bổ đề, vì các mã trên một đường đi có thể dài. @exr:onot-walks chứng minh điều này, và Chương 5 dùng nó.

## Đường đi từ $\omega^\omega$

::: example ex:onot-walk (Từ $\omega^\omega$ với $n = 2$)
Bước đầu tiên thay $\omega$ trong số mũ bằng $3$. Sau bước này chỉ còn các số mũ hữu hạn. Khi đó mỗi bước lấy đi số hạng cuối $\omega^{i + 1}$ và đặt vào $\omega^i \cdot 3$. Đây là trò chơi của @sec:onot-opening với ba hộp mới, khi người chơi luôn lấy một hộp ở mức nhỏ nhất. Vậy đường đi có $1 + M_3(3) = 1 + (1 + 3 \cdot 13) = 41$ bước. Nó bắt đầu bằng
$$ \omega^\omega, \quad \omega^3, \quad \omega^2 \cdot 3, \quad \omega^2 \cdot 2 + \omega \cdot 3, \quad \omega^2 \cdot 2 + \omega \cdot 2 + 3, \quad \omega^2 \cdot 2 + \omega \cdot 2 + 2, \quad \dots $$
Theo @lem:onot-norm-step, đường đi gặp mọi mã có chuẩn nhiều nhất là 2, và các mã đó là $\omega$, $2$, $1$ và $0$. Nó còn gặp nhiều mã khác, chẳng hạn $\omega^2 + 1$ sau 27 bước và $\omega^2$ sau 28 bước (@fig:onot-walk). Nó không gặp $\omega \cdot 3 + 1$, một mã có chuẩn 7.
:::

::: figure fig:onot-walk {fig=f13-onot-walk width=1.0}
Đường đi từ $\omega^\omega$ với số $2$: 41 bước, xếp thành các hàng từ trái sang phải. Khung đậm đánh dấu các mã có chuẩn nhiều nhất là $2$. @lem:onot-norm-step bảo đảm rằng đường đi gặp các mã này.
:::

Với các số $0$, $1$, $2$ và $3$, đường đi từ $\omega^\omega$ có $3$, $8$, $41$ và $342$ bước. Từ $\omega^{\omega^\omega}$, đường đi với $n = 2$ có $11\,732\,075\,878\,616$ bước. Một chương trình đã tìm ra số này mà không thực hiện đường đi dài như thế: mỗi số hạng $\omega^\delta$ cần cùng một số bước dù nó đứng ở đâu, nên các độ dài ứng với các số hạng được tính lần lượt từng cái một. Đây là khởi đầu của Chương 5, nơi số $n$ cũng tăng trong khi đi. Chương 6 cho thấy rằng các dãy Goodstein và các trận đấu với con hydra là những đường đi như vậy.

::: check chk:onot-fundamental

1. Tính $(\omega^{\omega^2} + \omega^\omega)[3]$ và $\omega^{\omega^2 \cdot 2}[1]$.
2. Những mã nào có chuẩn nhiều nhất là $3$ nằm dưới $\omega^2$? Hãy tìm chúng trên đường đi từ $\omega^2$ với $n = 3$.
3. Chứng minh của phần 3 dùng việc mỗi bước đi tới một mã nhỏ hơn ở chỗ nào?
:::
