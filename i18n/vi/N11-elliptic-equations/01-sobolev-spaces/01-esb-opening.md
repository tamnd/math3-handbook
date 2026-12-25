---
title: "Một không gian có lỗ hổng"
source: content/N11-elliptic-equations/01-sobolev-spaces/01-esb-opening.md
source_hash: "a3cc04b8"
translator: agent
reviewed_by: ""
---

## Những năng lượng hội tụ

Với $u$ thuộc lớp $C^1$ trên $[-1, 1]$, đặt
$$ \lVert u \rVert_{H^1}^2 = \int_{-1}^1 u^2 \, dx + \int_{-1}^1 u'^2 \, dx . $$ {#eq:esb-first-norm}
Tích phân thứ hai, sai khác một hằng số nhân, là năng lượng đàn hồi của một sợi dây có hình dạng $u$. Đây là một chuẩn sinh bởi một tích trong. Mọi phương pháp của không gian Hilbert sẽ áp dụng được, nếu không gian này đầy đủ.

::: example ex:esb-corner (Một góc như một giới hạn)
Cho $u_k(x) = \sqrt{x^2 + k^{-2}}$ và $\varepsilon = \frac1k$. Khi đó $u_k' = \frac{x}{\sqrt{x^2 + \varepsilon^2}}$ và
$$ \int_{-1}^1 u_k'^2 \, dx = \int_{-1}^1 \Big( 1 - \frac{\varepsilon^2}{x^2 + \varepsilon^2} \Big) dx = 2 - 2\varepsilon \arctan \frac1\varepsilon . $$
Các năng lượng tiến tới $2$. Ta có $|u_k(x) - |x|| \le \varepsilon$. Các đạo hàm hội tụ tới dấu của $x$ trong $L^2(-1, 1)$, vì hiệu tiến tới $0$ khi $x \ne 0$ và không vượt quá $1$. Vậy $(u_k)$ là một dãy Cauchy theo chuẩn @eq:esb-first-norm.

Dãy này không có giới hạn trong $C^1[-1, 1]$. Một giới hạn $w$ sẽ thỏa mãn $\int (u_k - w)^2 \, dx \to 0$, nên $w(x) = |x|$ với mọi $x$, mà $|x|$ không có đạo hàm tại $0$.
:::

Không gian $C^1[-1, 1]$ với chuẩn này giống như tập các số hữu tỉ: có những dãy đáng lẽ hội tụ mà lại không hội tụ, vì giới hạn của chúng bị thiếu.

## Vì sao lỗ hổng này quan trọng

Hai bước trong lý thuyết của N7 và N9 hỏng trong một không gian không đầy đủ.

Bước thứ nhất là việc tìm một hàm có năng lượng nhỏ nhất. Một dãy có năng lượng tiến tới cận dưới đúng là một dãy Cauchy, như trong @thm:pne-weak. Nếu không gian không đầy đủ thì có thể không có hàm nào ở cuối dãy. Bước thứ hai là biểu diễn một phiếm hàm bị chặn bằng một phần tử của không gian (@thm:hilb-riesz-frechet). Điều này sai trong một không gian có lỗ hổng.

Ta cũng không thể nói rằng các hàm bị thiếu là không đáng kể. Cho thanh ở phần mở đầu có độ dẫn nhiệt $a(x) = 2$ khi $x < 0$ và $a(x) = 1$ khi $x > 0$, với các nhiệt độ $u(-1) = 0$ và $u(1) = 3$. Năng lượng là $\int_{-1}^1 a \, u'^2 \, dx$. Trạng thái cân bằng là $u = 1 + x$ ở bên trái và $u = 1 + 2x$ ở bên phải, với năng lượng $2 \cdot 1 + 1 \cdot 4 = 6$. Theo bất đẳng thức Cauchy-Schwarz, mọi hàm lớp $C^1$ với các giá trị này ở hai đầu có
$$ 9 = \Big( \int_{-1}^1 u' \, dx \Big)^2 \le \int_{-1}^1 \frac{dx}{a} \int_{-1}^1 a \, u'^2 \, dx = \frac32 \int_{-1}^1 a \, u'^2 \, dx . $$
Vậy năng lượng của nó ít nhất là $6$, và dấu bằng chỉ xảy ra khi $a u'$ là hằng số. Điều này không thể xảy ra với một $u'$ liên tục và khác $0$. Khi làm tròn góc, ta có thể khiến năng lượng thay đổi ít tùy ý, nên cận dưới đúng trên $C^1$ là $6$, và chỉ hàm có góc đạt được nó.

## Phải thêm những gì

Có thể dựng một không gian bổ sung đầy đủ từ các dãy Cauchy, nhưng ta muốn các phần tử của nó là hàm. Cho $(u_k)$ là một dãy Cauchy theo @eq:esb-first-norm. Vì $L^2$ đầy đủ nên $u_k \to u$ và $u_k' \to g$ trong $L^2(-1, 1)$. Vậy giới hạn là một cặp $(u, g)$, và $g$ cần đóng vai trò đạo hàm của $u$. Nếu $u$ không khả vi thì chúng liên hệ với nhau thế nào? Với một hàm thử $\varphi \in C_c^\infty(-1, 1)$, ta lấy tích phân từng phần rồi lấy giới hạn. Từ
$$ \int_{-1}^1 u_k \varphi' \, dx = -\int_{-1}^1 u_k' \varphi \, dx \qquad \text{ta được} \qquad \int_{-1}^1 u \varphi' \, dx = -\int_{-1}^1 g \varphi \, dx . $$ {#eq:esb-parts-limit}
Trong dòng này không còn đạo hàm nào của $u$, và đẳng thức này xác định $g$. Ta lấy nó làm định nghĩa của đạo hàm.

Bây giờ có hai ứng viên cho không gian đầy đủ: mọi giới hạn của các hàm trơn, và mọi cặp $(u, g)$ thỏa mãn @eq:esb-parts-limit. Trong chương này ta chọn ứng viên thứ hai, và chứng minh rằng nó trùng với ứng viên thứ nhất.

::: pitfall pit:esb-almost (Khả vi hầu khắp nơi là chưa đủ)
Hàm bậc thang bằng $0$ khi $x < 0$ và bằng $1$ khi $x > 0$ có đạo hàm $0$ tại mọi $x \ne 0$. Nếu ta lấy $0$ làm đạo hàm của nó thì nó không có năng lượng. Nhưng $\int u \varphi' \, dx = \int_0^1 \varphi' \, dx = -\varphi(0)$, và không hàm $g$ nào có $\int g \varphi \, dx = \varphi(0)$ với mọi $\varphi$. Bước nhảy không bị mất đi trong @eq:esb-parts-limit.
:::

::: check chk:esb-opening
1. Cho $v_k(x) = \frac1k \sin kx$ trên $(-1, 1)$. Dãy $v_k$ có hội tụ theo chuẩn @eq:esb-first-norm không?
2. Thanh có độ dẫn nhiệt $a = 3$ ở bên trái và $a = 1$ ở bên phải, $u(-1) = 0$ và $u(1) = 4$. Tìm nhiệt độ tại chỗ nối.
3. Hàm $g$ nào ứng với $u(x) = \max(x, 0)$ trong @eq:esb-parts-limit?
:::
