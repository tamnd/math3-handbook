---
title: "Độ dài là một hàm Hardy"
source: content/F13-proof-theory/06-indp-unprovable/02-indp-cichon.md
source_hash: "7c704adb"
translator: agent
reviewed_by: ""
---

Một số hạng của dãy Goodstein có một số thứ tự và một cơ số. Trạng thái của máy trong @sec:ptot-hardy cũng có hai phần ấy, một mã $\alpha$ và một số $n$. Máy đi từ một mã giới hạn $\lambda$ đến $\lambda[n]$ và giữ nguyên $n$, còn khi đi từ $\alpha + 1$ đến $\alpha$ thì nó cộng 1 vào $n$. Dãy Goodstein cộng 1 vào cơ số trong mỗi bước. Hai quá trình ấy có đi trên cùng một con đường không?

## Một bước dưới kính lúp

Lấy bước đầu tiên từ 4. Trong cơ số 2, số thứ tự là $\omega^\omega$, và trong cơ số 3, số thứ tự là $\omega^2 \cdot 2 + \omega \cdot 2 + 2$. Bây giờ cho máy bắt đầu với mã $\omega^\omega$ và số 2:
$$ \omega^\omega \to \omega^3 \to \omega^2 \cdot 3 \to \omega^2 \cdot 2 + \omega \cdot 3 \to \omega^2 \cdot 2 + \omega \cdot 2 + 3 \to \omega^2 \cdot 2 + \omega \cdot 2 + 2 . $$ {#eq:indp-one-step}
Bốn bước đầu là các bước giới hạn với số 2. Bước cuối là một bước kế tiếp, và nó đổi số ấy thành 3. Máy đến được số thứ tự của số hạng tiếp theo, cùng với cơ số tiếp theo.

Vì sao cách này đúng? Hãy thay $\omega$ bằng 3 trong mọi mã của hàng trên, trừ mã cuối. Bạn được
$$ 3^3 , \quad 3^3 , \quad 3^2 \cdot 3 , \quad 3^2 \cdot 2 + 3 \cdot 3 , \quad 3^2 \cdot 2 + 3 \cdot 2 + 3 , $$
và mỗi giá trị trong số này là 27. Các bước giới hạn với số 2 chỉ viết lại số 27. Chúng tách một lũy thừa $3^{e + 1}$ thành ba lần $3^e$, giống như khi bạn làm phép trừ bằng giấy bút và phải mượn. Sau đó bước kế tiếp trừ đi 1. Vậy một bước của dãy là một đường đi gồm một số bước giới hạn, để chuẩn bị cho phép trừ, và một bước kế tiếp, để thực hiện phép trừ (@fig:indp-cichon).

::: figure fig:indp-cichon {fig=f13-indp-cichon width=0.95}
Một bước từ 4, nhìn theo hai cách. Hàng trên có các số hạng 4 trong cơ số 2 và 26 trong cơ số 3. Hàng dưới có đường đi từ $\omega^\omega$ với số 2. Dưới mỗi mã là giá trị của nó khi thay $\omega$ bằng 3. Giá trị này là 27 cho đến bước cuối, bước trừ đi 1.
:::

Với chứng minh tổng quát, ta cần một tên cho các giá trị này. Với một mã $\alpha$ và một số $c \ge 2$, gọi $v_c(\alpha)$ là số có được khi ta thay $\omega$ bằng $c$:
$$ v_c(0) = 0 , \qquad v_c(\omega^{\alpha_1} + \dots + \omega^{\alpha_k}) = c^{v_c(\alpha_1)} + \dots + c^{v_c(\alpha_k)} . $$ {#eq:indp-value}
Và gọi $K(\alpha)$ là hệ số lớn nhất trong $\alpha$, trong đó ta xét cả các số mũ, các số mũ của chúng, và cứ thế tiếp tục. Vậy $K(\omega^{\omega \cdot 4} \cdot 2 + 3) = 4$ và $K(0) = 0$. Các hệ số quyết định xem một mã có phải là biểu diễn di truyền của một số hay không: khi thay $\omega$ bằng $c$, mã $\omega \cdot 3$ trở thành một biểu diễn hợp lệ trong cơ số 4 mà không hợp lệ trong cơ số 3.

Theo định nghĩa, $v_b(o_b(m)) = m$ và $v_{b + 1}(o_b(m)) = B_b(m)$, và $K(o_b(m)) \le b - 1$. Cũng có một con đường quay lại:
$$ \text{nếu } K(\alpha) \le b - 1, \text{ thì } o_b(v_b(\alpha)) = \alpha . $$ {#eq:indp-back}
Ta chứng minh điều này bằng quy nạp theo chuẩn. Cho $\alpha = \omega^{\alpha_1} \cdot a_1 + \dots + \omega^{\alpha_k} \cdot a_k$ với $\alpha_1 > \dots > \alpha_k$ và $1 \le a_i \le b - 1$. Giả thiết đúng cho các số mũ, nên $o_b(v_b(\alpha_i)) = \alpha_i$. Vì $o_b$ tăng ngặt theo @lem:oar-hereditary, các số $v_b(\alpha_1), \dots, v_b(\alpha_k)$ cũng giảm dần. Vậy $v_b(\alpha) = b^{v_b(\alpha_1)} \cdot a_1 + \dots + b^{v_b(\alpha_k)} \cdot a_k$ được viết trong cơ số $b$ với các chữ số hợp lệ, và $o_b$ trả lại $\alpha$.

::: lemma lem:indp-step (Một bước của dãy là một đường đi) {lean="none: dự kiến làm trong math3-lean trên các mã của Chương 3"}
Cho $b \ge 2$ và $m \ge 1$, và gọi $m' = B_b(m) - 1$ là số hạng tiếp theo, đứng trong cơ số $b + 1$. Đường đi từ $o_b(m)$ với số $b$ đi qua các bước giới hạn đến một số thứ tự kế tiếp, và bước kế tiếp sau đó dẫn đến $o_{b + 1}(m')$. Vậy
$$ H_{o_b(m)}(b) = H_{o_{b + 1}(m')}(b + 1) . $$
:::

::: proof
Kế hoạch có ba bước: đường đi đến được một số thứ tự kế tiếp $\beta + 1$, các bước giới hạn không thay đổi giá trị $v_{b + 1}$, và các hệ số của $\beta$ vẫn đủ nhỏ để dùng @eq:indp-back.

*Bước 1.* Đặt $\alpha = o_b(m)$. Số thứ tự này khác 0, vì $m \ge 1$. Một bước giới hạn không bao giờ dẫn đến 0, và một đường đi là hữu hạn. Vậy các bước giới hạn từ $\alpha$ dừng lại ở một số thứ tự kế tiếp $\beta + 1$.

*Bước 2.* Với mỗi số thứ tự giới hạn $\lambda$, ta có $v_{b + 1}(\lambda[b]) = v_{b + 1}(\lambda)$. Ta dùng quy nạp theo chuẩn. Gọi $\omega^\delta$ là số hạng cuối của $\lambda$. Các số hạng khác không thay đổi. Nếu $\delta = \eta + 1$ thì $\omega^\delta$ được thay bằng $\omega^\eta \cdot (b + 1)$, và với $e = v_{b + 1}(\eta)$, giá trị của cả hai là $(b + 1)^{e + 1}$. Nếu $\delta$ là giới hạn thì $\omega^\delta$ được thay bằng $\omega^{\delta[b]}$, và $v_{b + 1}(\delta[b]) = v_{b + 1}(\delta)$ theo giả thiết quy nạp.

Vậy $v_{b + 1}(\beta + 1) = v_{b + 1}(\alpha) = B_b(m)$, và $v_{b + 1}(\beta) = B_b(m) - 1 = m'$.

*Bước 3.* Cho $\gamma + \omega^\delta$ là một tổng chuẩn với $K(\gamma) \le b$ và $K(\delta) \le b$. Ta khẳng định: *các bước giới hạn với số $b$ dẫn từ tổng này đến một số thứ tự kế tiếp $\beta + 1$ với $K(\beta) \le b$.* Ta dùng quy nạp theo số thứ tự $\delta$, cho mọi $\gamma$ cùng một lúc.

Nếu $\delta = 0$ thì $\beta = \gamma$. Cho $\delta > 0$. Ta viết $\delta$ thành một tổng chuẩn $\delta = \gamma_1 + \omega^{\delta_1}$. Khi đó $\delta_1 < \delta$, nên theo giả thiết quy nạp, các bước giới hạn dẫn từ $\delta$ đến một số thứ tự kế tiếp $\eta + 1$ với $K(\eta) \le b$. Chừng nào số mũ còn là giới hạn, một bước từ $\gamma + \omega^\delta$ là một bước trong số mũ. Vậy $\gamma + \omega^\delta$ đi đến $\gamma + \omega^{\eta + 1}$, và bước tiếp theo dẫn đến
$$ \gamma + \omega^\eta \cdot (b + 1) = \gamma' + \omega^\eta \quad \text{với} \quad \gamma' = \gamma + \omega^\eta \cdot b . $$
Mọi số mũ của $\gamma$ đều ít nhất bằng $\delta$, và $\delta > \eta$. Vậy hệ số của $\omega^\eta$ trong $\gamma'$ là $b$ chứ không lớn hơn, và $K(\gamma') \le b$. Giả thiết quy nạp cho $\eta < \delta$ và $\gamma'$ cho ta điều đã khẳng định.

Bây giờ áp dụng khẳng định này cho $\alpha = o_b(m)$, trong đó $K(\alpha) \le b - 1$. Ta được $K(\beta) \le b$. Theo @eq:indp-back cho cơ số $b + 1$, ta có $\beta = o_{b + 1}(v_{b + 1}(\beta)) = o_{b + 1}(m')$.

Cuối cùng, ta theo dõi hàm Hardy. Hàm này không thay đổi dọc theo các bước giới hạn với số $b$, và $H_{\beta + 1}(b) = H_\beta(b + 1)$. Vậy $H_\alpha(b) = H_\beta(b + 1)$.
:::

Điều kiện $m \ge 1$ là cần thiết. Với $m = 0$, dãy đã kết thúc, và không có đường đi nào từ mã 0.

## Cơ số cuối

Ta cũng cần các dãy Goodstein với các cơ số bắt đầu khác. *Dãy bắt đầu từ $m$ trong cơ số $b$* có số hạng đầu là $m$ trong cơ số $b$ và tiếp tục theo cùng quy tắc ấy. Theo @thm:oar-goodstein, dãy này kết thúc. Cơ số cuối của nó là cơ số của số hạng đầu tiên bằng 0, và số bước là cơ số cuối trừ đi $b$.

::: theorem thm:indp-cichon (Độ dài của một dãy Goodstein) {lean="none: dự kiến làm trong math3-lean trên các mã của Chương 3"}
Cho $b \ge 2$ và $m \ge 0$. Cơ số cuối của dãy bắt đầu từ $m$ trong cơ số $b$ là $H_{o_b(m)}(b)$.

Nói riêng, cơ số cuối của dãy Goodstein bắt đầu từ $m$ là $H_{o_2(m)}(2)$, và số bước của dãy là $H_{o_2(m)}(2) - 2$.
:::

::: proof
Gọi $B$ là cơ số cuối. Với $c = b, b + 1, \dots, B$, gọi $g_c$ là số hạng trong cơ số $c$, nên $g_b = m$ và $g_B = 0$. Với $c < B$, ta có $g_c \ge 1$, và @lem:indp-step nói rằng $H_{o_c(g_c)}(c) = H_{o_{c + 1}(g_{c + 1})}(c + 1)$. Vậy mọi giá trị này bằng nhau, và
$$ H_{o_b(m)}(b) = H_{o_B(0)}(B) = H_0(B) = B . $$
:::

Không vế nào của đẳng thức cần đến vế kia trong định nghĩa của mình. Ở vế trái có một phép đệ quy trên các số thứ tự. Ở vế phải có một trò chơi với các số, hoàn toàn không cần số thứ tự nào. Định lý này là của Cichon [@cichon1983], và nhờ nó, chứng minh về tính không chứng minh được trong mục tiếp theo trở nên ngắn.

::: example ex:indp-last-bases (Các cơ số cuối)
Theo @thm:ptot-hardy, $H_{\gamma + \xi}(n) = H_\gamma(H_\xi(n))$ với các tổng chuẩn, và $H_{\omega^\alpha} = F_\alpha$. Với $H_k(n) = n + k$ và $H_\omega(n) = 2n + 1$, ta được cơ số cuối cho mỗi số bắt đầu nhỏ.

| Số bắt đầu $m$ | $o_2(m)$ | Cơ số cuối $H_{o_2(m)}(2)$ |
| --- | --- | --- |
| 0 | $0$ | $2$ |
| 1 | $1$ | $3$ |
| 2 | $\omega$ | $5$ |
| 3 | $\omega + 1$ | $H_\omega(3) = 7$ |
| 4 | $\omega^\omega$ | $F_\omega(2) = F_3(2) = 3 \cdot 2^{402\,653\,211} - 1$ |
| 5 | $\omega^\omega + 1$ | $F_\omega(3) = F_4(3)$ |
| 6 | $\omega^\omega + \omega$ | $F_\omega(5) = F_6(5)$ |
| 7 | $\omega^\omega + \omega + 1$ | $F_\omega(7) = F_8(7)$ |
| 8 | $\omega^{\omega + 1}$ | $F_{\omega + 1}(2)$ |
| 19 | $\omega^{\omega^\omega} + \omega + 1$ | $F_{\omega^\omega}(7)$ |
| 100 | $\omega^{\omega^\omega + \omega} + \omega^{\omega^\omega + 1} + \omega^\omega$ | $F_{\omega^\omega + \omega}(F_{\omega^\omega + 1}(F_\omega(2)))$ |

Với $m = 19$, ta đã dùng $19 = 2^{2^2} + 2 + 1$ và $H_{\omega + 1}(2) = 7$. Từ 4 trở đi, các giá trị trong bảng vượt ra ngoài mọi số mà ta có thể tính được, trừ giá trị đầu tiên trong số đó.
:::

Định lý này cũng trả lời các câu hỏi về chặng đường ở giữa. Khi nào thì số thứ tự của dãy bắt đầu từ 4 bằng $\omega^2$? Đường đi từ $(\omega^\omega, 2)$ đi qua $(\omega^3, 2)$ đến $(\omega^2 \cdot 3, 2)$. Theo phần 1 của @thm:ptot-hardy, số ứng với mã $\omega^2 \cdot 2$ là $F_2(2) = 23$, và số ứng với $\omega^2$ là $F_2(23) = 402\,653\,183$. Đây là các cơ số trong mục trước.

::: pitfall pit:indp-start-with-base (Số đóng vai cơ số)
Hàm Hardy nhận cơ số làm đối số, và dãy Goodstein bắt đầu với cơ số 2. Vậy với mỗi số bắt đầu $m$, cơ số cuối là một giá trị tại đối số 2. Số bắt đầu đi vào công thức qua số thứ tự. Khi $m$ tăng, số thứ tự tăng còn đối số giữ nguyên.
:::

Nhận xét cuối này cho ta biết phải làm gì tiếp theo. Trong Chương 5, một hàm tăng quá nhanh đối với $\mathsf{PA}$ nếu nó chạy dọc theo các tháp $e_n$ và cũng có $n$ làm đối số. Ở đây đối số luôn là 2. Ta cần các số bắt đầu $m$ có số thứ tự là các tháp và có dãy trước hết làm cho cơ số lớn hơn $n$.

::: check chk:indp-cichon

1. Đi từ số hạng 60 trong cơ số 5 đến số hạng tiếp theo bằng một đường đi, như trong @eq:indp-one-step. Có bao nhiêu bước giới hạn? Có bao nhiêu bước giới hạn cho số hạng 41 trong cơ số 4?
2. Mã nào trong các mã $\omega^3 \cdot 2 + 1$, $\omega^\omega$ và $\omega^{\omega \cdot 2}$ có dạng $o_2(m)$ với một số $m$ nào đó?
3. Tính $H_{o_3(4)}(3)$ theo hai cách: từ hệ thống phân cấp, và từ dãy bắt đầu từ 4 trong cơ số 3.
4. Bước 3 của chứng minh dùng điều kiện “các số mũ của $\gamma$ lớn hơn $\eta$” ở chỗ nào?
:::
