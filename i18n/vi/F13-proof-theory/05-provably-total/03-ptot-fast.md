---
title: "Hệ thống phân cấp tăng nhanh"
source: content/F13-proof-theory/05-provably-total/03-ptot-fast.md
source_hash: "4e64aa7e"
translator: agent
reviewed_by: ""
---

Dãy hàm $F_0, F_1, F_2, \dots$ của @sec:ptot-opening có hai quy tắc: cộng 1 và lặp lại. Quy tắc thứ ba xuất hiện tại các số thứ tự giới hạn. Với một số thứ tự giới hạn $\lambda$, không có hàm nào đứng ngay trước $F_\lambda$. Nhưng $\lambda$ có một dãy cơ bản $\lambda[0] < \lambda[1] < \dots$ (@def:onot-fundamental-sequence), và ta để đầu vào $n$ chọn phần tử $\lambda[n]$.

::: definition def:ptot-fast-growing (Hệ thống phân cấp tăng nhanh) {lean="none: dự kiến làm trong math3-lean trên các mã của Chương 3, vì hàm của Mathlib lặp lại n lần"}
**Hệ thống phân cấp tăng nhanh** là họ các hàm $F_\alpha \colon \mathbb{N} \to \mathbb{N}$, mỗi mã $\alpha$ dưới $\varepsilon_0$ ứng với một hàm, với
$$ F_0(n) = n + 1 , \qquad F_{\alpha + 1}(n) = F_\alpha^{(n + 1)}(n) , \qquad F_\lambda(n) = F_{\lambda[n]}(n) \; \text{ với mã giới hạn } \lambda . $$ {#eq:ptot-fast}
Ở đây $f^{(k)}$ là $f$ được lặp lại $k$ lần, tức là $f^{(0)}(n) = n$ và $f^{(k + 1)}(n) = f(f^{(k)}(n))$.
:::

Đây là một phép đệ quy theo $\alpha$, vì $\alpha < \alpha + 1$ và $\lambda[n] < \lambda$. Các phần tử của các dãy cơ bản là những phần tử của Chương 3: $\omega[n] = n + 1$, $\omega^{\eta + 1}[n] = \omega^\eta \cdot (n + 1)$ và $\omega^\delta[n] = \omega^{\delta[n]}$ với $\delta$ là mã giới hạn, và trong một tổng chỉ số hạng cuối thay đổi. Vậy $F_\omega(n) = F_{n + 1}(n)$.

::: example ex:ptot-values (Các giá trị đầu tiên)
Theo @exr:ptot-formulas, $F_1(n) = 2n + 1$ và $F_2(n) = 2^{n + 1}(n + 1) - 1$. Vậy ta được các giá trị sau.

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| $F_0(n)$ | 1 | 2 | 3 | 4 | 5 | 6 |
| $F_1(n)$ | 1 | 3 | 5 | 7 | 9 | 11 |
| $F_2(n)$ | 1 | 7 | 23 | 63 | 159 | 383 |

Hàm $F_3(n)$ lặp lại $F_2$. Ta có $F_3(0) = F_2(0) = 1$ và $F_3(1) = F_2(F_2(1)) = F_2(7) = 2047$. Với $n = 2$ có ba lần lặp: $F_2(2) = 23$, rồi $F_2(23) = 402\,653\,183$, và sau đó
$$ F_3(2) = 402\,653\,184 \cdot 2^{402\,653\,184} - 1 = 3 \cdot 2^{402\,653\,211} - 1 , $$ {#eq:ptot-f3-of-2}
vì $402\,653\,184 = 3 \cdot 2^{27}$. Đây là một số có $121\,210\,695$ chữ số. Với $n = 3$, hai lần đầu trong bốn lần lặp cho ta $63$ và $F_2(63) = 2^{70} - 1$. Vậy $F_3(3)$ có nhiều hơn $2^{2^{70}}$ chữ số.

Tại $0$, mỗi hàm có giá trị 1: một bước kế tiếp chỉ lặp một lần, còn một bước giới hạn chuyển sang $\lambda[0]$, nên $F_\alpha(0) = F_0(0) = 1$. Với số thứ tự $\omega$, ta được $F_\omega(1) = F_2(1) = 7$ và $F_\omega(2) = F_3(2)$. Mọi giá trị khác $F_\alpha(n)$ với $\alpha \ge 3$ và $n \ge 1$ đều quá lớn để viết ra. Điều này bắt đầu ngay tại đối số 1, với $F_4(1) = F_3(2047)$ và $F_{\omega + 1}(1) = F_\omega(7) = F_8(7)$.
:::

@fig:ptot-fast cho thấy các lần lặp để tính $F_3(1)$, và @fig:ptot-table cho thấy đến đâu thì không còn viết ra được các giá trị nữa.

::: figure fig:ptot-fast {fig=f13-ptot-fast width=0.95}
Giá trị $F_3(1) = 2047$, được tách ra. Ở hàng trên, $F_2$ được áp dụng hai lần, trước hết vào 1 rồi vào 7. Ở hàng dưới, mỗi lần áp dụng $F_2$ là một dãy các lần áp dụng $F_1$. Có hai lần như vậy cho đầu vào 1 và tám lần cho đầu vào 7.
:::

::: figure fig:ptot-table {fig=f13-ptot-table width=0.95}
Giá trị của các hàm đầu tiên. Các ô sáng có nhiều nhất mười chữ số. Hai ô, ở đối số 2, chứa số có $121\,210\,695$ chữ số. Trong các ô tối, chính số các chữ số có nhiều hơn hai mươi chữ số.
:::

## Hàm nào lớn hơn?

Ta có thể nghĩ rằng $F_\beta(n) < F_\alpha(n)$ khi $\beta < \alpha$. Bảng trên nói rằng điều này sai với $n$ nhỏ. Ta có $3 < \omega$, nhưng $F_3(1) = 2047$ và $F_\omega(1) = 7$. Lý do là $F_\omega(1)$ bằng $F_2(1)$, vì $\omega[1] = 2$. Với đối số $n$, hàm $F_\alpha$ chỉ nhìn thấy các mã trên đường đi từ $\alpha$ với số $n$. Khi $\alpha = \omega$, mã 3 nằm trên đường đi này nếu $n \ge 2$.

Vậy sự so sánh đi dọc theo các đường đi. Ta viết $\alpha \to_n \beta$ nếu đường đi từ $\alpha$ với số $n$ gặp $\beta$. Điều này gồm cả trường hợp $\beta = \alpha$. Một tổng $\gamma + \xi$ của hai mã được gọi là *tổng chuẩn* nếu không có gì bị hấp thụ: một trong hai mã là 0, hoặc số mũ cuối của $\gamma$ lớn hơn hoặc bằng số mũ đầu của $\xi$.

::: lemma lem:ptot-walks (Các tính chất của đường đi) {lean="none: dự kiến làm trong math3-lean với một kiểu riêng cho các mã"}
Cho $n \in \mathbb{N}$.

1. Nếu $\xi \to_n \eta$ và $\gamma + \xi$ là tổng chuẩn thì $\gamma + \xi \to_n \gamma + \eta$. Ngoài ra, $\omega^\xi \to_n \omega^\eta$.
2. Ta có $\lambda[n + 1] \to_{n + 1} \lambda[n]$ với mỗi mã giới hạn $\lambda$.
3. Nếu $\beta < \alpha$ và $N(\beta) \le n$ thì $\alpha \to_n \beta$. Bước đưa đường đi đến $\beta$ là một bước từ $\beta + 1$ đến $\beta$.
:::

::: proof
Phần 1 và phần 2 là các phần từ 1 đến 3 của @exr:onot-walks. Sau đây là lý do, nói ngắn gọn.

1. Một bước chỉ thay đổi số hạng cuối của một mã. Vậy một đường đi từ $\xi$ trở thành một đường đi từ $\gamma + \xi$ nếu ta viết $\gamma$ trước mỗi mã của nó. Với lũy thừa, chỉ cần xét một bước từ $\xi$ đến $\eta$. Nếu $\xi$ là mã giới hạn thì việc chuyển sang $\omega^\xi[n] = \omega^{\xi[n]}$ cũng là một bước. Nếu $\xi = \eta + 1$ thì $\omega^\xi[n] = \omega^\eta \cdot (n + 1)$. Mỗi đường đi đều đến 0, nên theo khẳng định đầu, các số hạng cuối lần lượt mất đi, cho đến khi còn lại $\omega^\eta$.
2. Đặt $\lambda = \gamma + \omega^\delta$. Nếu $\delta = \eta + 1$ thì $\lambda[n + 1] = \lambda[n] + \omega^\eta$, và số hạng cuối mất đi như trước. Nếu $\delta$ là mã giới hạn thì $\delta[n + 1] \to_{n + 1} \delta[n]$ bằng quy nạp theo mã, và phần 1 cho ta khẳng định với $\omega^\delta$ và với $\lambda$.
3. Câu đầu là phần 3 của @lem:onot-norm-step. Giả sử bước cuối đi từ một mã giới hạn $\delta$ đến $\delta[n] = \beta$. Vì $\beta < \delta$ và $N(\beta) \le n$, phần 2 của @lem:onot-norm-step cho ta $\beta < \delta[n]$, và điều này không thể xảy ra. Vậy bước ấy bắt đầu tại $\beta + 1$.
:::

Ta nói rằng $g$ *trội hơn* $f$ nếu $f(n) < g(n)$ với mọi $n$ kể từ một số nào đó trở đi.

::: theorem thm:ptot-domination (Thứ tự của hệ thống phân cấp) {lean="none: dự kiến làm trong math3-lean trên các mã của Chương 3"}
Cho $\alpha$ và $\beta$ là các mã và $n \in \mathbb{N}$.

1. Ta có $F_\alpha(n) \ge n + 1$.
2. Ta có $F_\alpha(n) < F_\alpha(n + 1)$.
3. Nếu $\alpha \to_n \beta$ thì $F_\beta(n) \le F_\alpha(n)$.
4. Nếu $\beta < \alpha$ và $n \ge \max(1, N(\beta))$ thì $F_\beta(n) < F_\alpha(n)$.

Vậy $F_\alpha$ trội hơn $F_\beta$ với mọi $\beta < \alpha$.
:::

::: proof
Ta chứng minh các phần 1, 2 và 3 cùng một lúc, bằng quy nạp theo $\alpha$. Với $\alpha = 0$, cả ba phần đều rõ ràng.

*Số thứ tự kế tiếp.* Cho $\alpha = \gamma + 1$, và giả sử các khẳng định đúng với $\gamma$. Theo phần 1 cho $\gamma$, mỗi lần áp dụng $F_\gamma$ làm cho một số lớn lên. Vậy
$$ F_\alpha(n) = F_\gamma^{(n + 1)}(n) \ge F_\gamma(n) \ge n + 1 . $$ {#eq:ptot-succ-step}
Đây là phần 1. Nếu $n \ge 1$ thì có một lần áp dụng thứ hai, nên $F_\alpha(n) > F_\gamma(n)$. Với phần 2, ta dùng tính tăng ngặt của $F_\gamma^{(n + 1)}$, rồi thêm một lần áp dụng nữa:
$$ F_\alpha(n) = F_\gamma^{(n + 1)}(n) < F_\gamma^{(n + 1)}(n + 1) < F_\gamma^{(n + 2)}(n + 1) = F_\alpha(n + 1) . $$
Với phần 3, giả sử $\alpha \to_n \beta$ và $\beta \ne \alpha$. Bước đầu tiên dẫn đến $\gamma$, nên $\gamma \to_n \beta$. Theo phần 3 cho $\gamma$ và @eq:ptot-succ-step, $F_\beta(n) \le F_\gamma(n) \le F_\alpha(n)$.

*Số thứ tự giới hạn.* Cho $\alpha$ là một mã giới hạn, và giả sử các khẳng định đúng với mọi mã nhỏ hơn. Phần 1 đúng vì nó đúng với $\alpha[n]$. Nếu $\alpha \to_n \beta$ và $\beta \ne \alpha$ thì $\alpha[n] \to_n \beta$, nên $F_\beta(n) \le F_{\alpha[n]}(n) = F_\alpha(n)$. Đây là phần 3. Với phần 2, ta so sánh hai hàm khác nhau:
$$ F_\alpha(n) = F_{\alpha[n]}(n) < F_{\alpha[n]}(n + 1) \le F_{\alpha[n + 1]}(n + 1) = F_\alpha(n + 1) . $$ {#eq:ptot-limit-step}
Bất đẳng thức đầu là phần 2 cho $\alpha[n]$. Bất đẳng thức thứ hai là phần 3 cho $\alpha[n + 1]$, với $\alpha[n + 1] \to_{n + 1} \alpha[n]$ có được từ @lem:ptot-walks.

*Phần 4.* Theo phần 3 của @lem:ptot-walks, đường đi từ $\alpha$ với số $n$ gặp $\beta + 1$ rồi gặp $\beta$. Vậy $F_{\beta + 1}(n) \le F_\alpha(n)$. Ở trên ta đã thấy rằng $F_\beta(n) < F_{\beta + 1}(n)$ với $n \ge 1$.
:::

Ta chứng minh các phần cùng một lúc, vì phần 2 cho một mã giới hạn dùng phần 3 cho các mã nhỏ hơn. Bản thân phần 3 chỉ cần phần 1. Nói chung, không thể làm cho cận trong phần 4 nhỏ hơn. Với $\beta = 3$ và $\alpha = \omega$, ta có $N(\beta) = 3$. Tại $n = 1$, hàm $F_3$ lớn hơn, tại $n = 2$, hai hàm bằng nhau, và từ $n = 3$ trở đi, $F_\omega$ lớn hơn.

::: pitfall pit:ptot-other-sequences (Các dãy cơ bản có ảnh hưởng)
Chứng minh trên đã dùng một tính chất đặc biệt của các dãy cơ bản của ta, đó là $\lambda[n + 1] \to_{n + 1} \lambda[n]$. Một dãy tăng tới $\lambda$ không nhất thiết có tính chất này. Với $\omega \cdot 2$, hãy lấy dãy $0, 4, \omega, \omega + 1, \omega + 2, \dots$ với các vị trí $0, 1, 2, \dots$ Dãy này tăng ngặt tới $\omega \cdot 2$. Nhưng với hàm $G$ có $G(n) = F_{\lambda[n]}(n)$, ta được
$$ G(1) = F_4(1) = F_3(F_3(1)) = F_3(2047) , \qquad G(2) = F_\omega(2) = F_3(2) . $$
Vậy $G(1) > G(2)$, và $G$ không phải là hàm tăng. Có thể xảy ra những điều tệ hơn. Trong @exr:ptot-other-omega, một dãy mới cho $\omega$ làm cho $F_\omega$ lớn tùy ý. Khi bạn đọc thấy rằng một hàm “tăng như $F_\alpha$”, trước hết hãy tìm xem người ta dùng các dãy cơ bản nào và lặp lại bao nhiêu lần.
:::

## Các hàm đệ quy nguyên thủy

Các hàm đệ quy nguyên thủy đi xa đến đâu? Chúng ở dưới $F_\omega$, và các hàm $F_k$ với $k$ hữu hạn là đủ để chặn chúng.

::: proposition prop:ptot-primitive-recursive (Các hàm đệ quy nguyên thủy) {lean="none: dự kiến làm trong math3-lean trên các mã của Chương 3"}

1. Với mỗi hàm đệ quy nguyên thủy $f \colon \mathbb{N}^k \to \mathbb{N}$, có một số tự nhiên $m$ sao cho $f(x) < F_m(\max x)$ với mọi $x$ có $\max x \ge 1$.
2. Ta có $A(n, n) < F_\omega(n)$ với mọi $n \ge 1$, và $n \mapsto A(n, n)$ trội hơn mỗi $F_k$ với $k \in \mathbb{N}$.
3. Hàm $F_\omega$ tính được và không đệ quy nguyên thủy.
:::

::: proof
Trước hết ta chỉ ra rằng $A(m, n) \le F_m(n)$ với $n \ge 1$, bằng quy nạp theo $m$. Với $m = 0$, cả hai đều bằng $n + 1$. Các đẳng thức của @def:prec-ackermann nói rằng ta được $A(m + 1, n)$ từ 1 bằng $n + 1$ lần áp dụng hàm $A_m(y) = A(m, y)$. Mọi số gặp trong quá trình tính đều lớn hơn hoặc bằng 1. Vậy theo giả thiết quy nạp và phần 2 của @thm:ptot-domination,
$$ A(m + 1, n) = A_m^{(n + 1)}(1) \le F_m^{(n + 1)}(1) \le F_m^{(n + 1)}(n) = F_{m + 1}(n) . $$ {#eq:ptot-ackermann-bound}

1. Theo @thm:prec-ackermann-dominates, có một $m$ sao cho $f(x) < A(m, \max x)$ với mọi $x$. Khi $\max x \ge 1$, số này nhiều nhất bằng $F_m(\max x)$.
2. Với $n \ge 1$, $A(n, n) \le F_n(n) < F_{n + 1}(n) = F_\omega(n)$. Hàm $F_k$ đệ quy nguyên thủy, vì mỗi hàm có được từ hàm ngay trước bằng một phép đệ quy nguyên thủy. Vậy $F_k(n) < A(m, n)$ với một $m$ nào đó và với mọi $n$. Khi $n \ge m$, số này nhiều nhất bằng $A(n, n)$, vì $A$ tăng theo cả hai đối số (@prop:prec-ackermann-monotone).
3. Có một chương trình tính $F_{n + 1}(n)$, vì phép đệ quy của @eq:ptot-fast là một chương trình. Nếu $F_\omega$ đệ quy nguyên thủy thì phần 1 cho ta một $m$ sao cho $F_\omega(n) < F_m(n)$ với mọi $n \ge 1$. Nhưng $F_\omega(n) = F_{n + 1}(n) > F_m(n)$ với $n = m + 1$.
:::

Mệnh đề này chỉ đi theo một chiều. Một hàm chỉ có các giá trị 0 và 1 không nhất thiết đệ quy nguyên thủy, và thậm chí không nhất thiết tính được. Một ví dụ là hàm có giá trị 1 tại mã của các chương trình dừng trên chính mã của mình và có giá trị 0 tại những số khác. Sự tăng trưởng của các giá trị không nói gì về thời gian mà một chương trình cần để tìm ra chúng. Trong @sec:ptot-classification ta sẽ chặn thời gian chạy, và khi đó chiều “nếu” cũng đúng.

Vậy $\omega$ hàm đầu tiên của hệ thống phân cấp thuộc về các hàm đệ quy nguyên thủy, và $F_\omega$ đóng vai trò của hàm Ackermann. Sau hàm ấy, hệ thống phân cấp còn đi tiếp rất lâu. Các hàm $F_{\omega + 1}$, $F_{\omega \cdot 2}$, $F_{\omega^2}$, $F_{\omega^\omega}$ và $F_{\omega^{\omega^\omega}}$ đều tính được bằng cùng một chương trình ngắn @alg:ptot-hierarchy. Giá trị của chúng nằm ngoài tầm với, nhưng định nghĩa của chúng thì không, và một lý thuyết có thể chứng minh các tính chất của chúng.

::: check chk:ptot-fast

1. Tính $F_{\omega + 1}(0)$, và viết $F_{\omega + 1}(1)$ bằng một hàm $F_k$ có chỉ số hữu hạn.
2. Từ $n$ nào trở đi thì định lý cho ta $F_{\omega + 1}(n) < F_{\omega \cdot 2}(n)$?
3. Chứng minh của @thm:ptot-domination hỏng ở chỗ nào đối với hàm $G$ của @pit:ptot-other-sequences?
4. Phần nào của @prop:ptot-primitive-recursive cần điều kiện $n \ge 1$, và điều gì xảy ra tại 0?
:::
