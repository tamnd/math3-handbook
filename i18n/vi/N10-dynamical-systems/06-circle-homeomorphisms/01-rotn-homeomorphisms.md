---
title: Các phép đồng phôi của đường tròn
source: content/N10-dynamical-systems/06-circle-homeomorphisms/01-rotn-homeomorphisms.md
source_hash: "cf7be72b"
translator: agent
reviewed_by: ""
---

Chương 1 đã cho thấy một ánh xạ của đường tròn có một phép nâng lên đường thẳng và một bậc nguyên. Mục này nghiên cứu các phép đồng phôi bậc $1$. Các phép nâng của chúng là các ánh xạ tăng của đường thẳng giao hoán với phép tịnh tiến một đoạn $1$. Ta gặp họ Arnold, mô hình của một bộ dao động bị đá, và góc Prüfer của N4 xét như một ánh xạ đường tròn.

## Phép nâng bậc một

Ta giữ các ký hiệu của @sec:orb-circle. Đường tròn là $\mathbb{S} = \mathbb{R}/\mathbb{Z}$, với phép chiếu $\pi \colon \mathbb{R} \to \mathbb{S}$. Một ánh xạ liên tục $f$ của đường tròn có một phép nâng $F$ với $\pi \circ F = f \circ \pi$ (@prop:orb-lift-exists), và $F(x + 1) = F(x) + \deg f$ (@def:orb-degree). Một phép đồng phôi có bậc $1$ hoặc $-1$, và phép phản xạ $x \mapsto -x$ có bậc $-1$.

::: definition def:rotn-circle-homeomorphism (Đồng phôi đường tròn)
Một **đồng phôi đường tròn** là một phép đồng phôi $f \colon \mathbb{S} \to \mathbb{S}$ có bậc $1$.
:::

Bậc $1$ nói rằng $f$ giữ nguyên hướng: khi $x$ đi một vòng quanh đường tròn theo chiều dương thì $f(x)$ cũng vậy. Mọi phép đồng phôi bậc $-1$ là một đồng phôi đường tròn hợp với phép phản xạ, nên ta mất ít khi chọn như vậy. Trong chương này cụm từ “đồng phôi đường tròn” luôn bao gồm điều kiện bậc $1$. Bổ đề tiếp theo mô tả các phép nâng.

::: lemma lem:rotn-lift (Phép nâng của đồng phôi đường tròn)
1. Cho $F$ là một phép nâng của một đồng phôi đường tròn $f$. Khi đó $F$ là một phép đồng phôi tăng của $\mathbb{R}$ với $F(x + 1) = F(x) + 1$. Với mọi số nguyên $n$ và $m$, ánh xạ $F^n$ là một phép nâng của $f^n$ và $F^n(x + m) = F^n(x) + m$.
2. Ngược lại, cho $F \colon \mathbb{R} \to \mathbb{R}$ liên tục và tăng, với $F(x + 1) = F(x) + 1$. Khi đó $F$ là phép nâng của một đồng phôi đường tròn.
:::

::: proof
1. Đẳng thức $F(x + 1) = F(x) + 1$ là @eq:orb-degree với $d = 1$. Giả sử $F(x) = F(y)$. Khi đó $f(\pi(x)) = f(\pi(y))$, nên $\pi(x) = \pi(y)$, và $y = x + k$ với một số nguyên $k$. Khi đó $F(y) = F(x) + k$, nên $k = 0$. Một ánh xạ liên tục một đối một của $\mathbb{R}$ thì đơn điệu chặt, theo định lý giá trị trung gian (@thm:intermediate-value). Vì $F(x + 1) > F(x)$, ánh xạ $F$ tăng. Nó dần tới $\pm\infty$ tại $\pm\infty$, nên nó là toàn ánh, và ánh xạ ngược của nó liên tục vì nó đơn điệu và toàn ánh. Từ $f \circ \pi \circ F^{-1} = \pi \circ F \circ F^{-1} = \pi$ ta được $\pi \circ F^{-1} = f^{-1} \circ \pi$, nên $F^{-1}$ là một phép nâng của $f^{-1}$. Hợp của các phép nâng là một phép nâng của hợp, và quy nạp cho ta các khẳng định về $F^n$.
2. Đặt $f(\pi(x)) = \pi(F(x))$. Định nghĩa này hợp lệ, vì $F(x + k) = F(x) + k$ với mọi số nguyên $k$. Ánh xạ này liên tục, vì $\pi$ liên tục và mở. Ánh xạ $F^{-1}$ có cùng các tính chất như $F$ và xác định ánh xạ ngược của $f$ theo cùng cách. Vậy $f$ là một phép đồng phôi có phép nâng $F$, và bậc của nó là $1$.
:::

Các phép nâng của $f$ là $F + k$ với $k \in \mathbb{Z}$. Với một phép nâng $F$ và mọi $n \ge 1$, hàm $F^n(x) - x$ có chu kỳ $1$, vì $F^n(x + 1) - (x + 1) = F^n(x) - x$. Nó đo điểm $x$ bị mang đi bao xa sau $n$ bước, tính trên đường thẳng, nên ta gọi nó là *độ dời* của $F^n$.

@fig:rotn-lift cho thấy phép nâng $F(x) = x + 0.2 + 0.1 \sin 2\pi x$. Đồ thị của nó là đồ thị của $x + 0.2$ thêm một gợn sóng tuần hoàn. Độ dời $F(x) - x$ lấy giá trị trong $[0.1, 0.3]$, nên ánh xạ đẩy mọi điểm về phía trước, ít nhất $0.1$ vòng và nhiều nhất $0.3$ vòng.

::: figure fig:rotn-lift {fig=n10-rotn-lift panels=2 width=1.0}
Một đồng phôi đường tròn và phép nâng của nó. (a) Phép nâng $F(x) = x + 0.2 + 0.1 \sin 2\pi x$ trên $[0, 2]$ cùng đường nét đứt $y = x$. Nó tăng, vì $F'(x) \ge 1 - 0.2\pi = 0.37$, và $F(x + 1) = F(x) + 1$. (b) Ánh xạ $f$ trên đường tròn, vẽ thành $F(x) \bmod 1$ trên $[0, 1)$, với một bước nhảy tại chỗ $F$ vượt qua $1$, ở $x = 0.8720$.
:::

Mọi phép quay $R_\alpha$, với phép nâng $x + \alpha$, là một đồng phôi đường tròn. Ánh xạ có phép nâng $x + a + b \sin 2\pi x$ cũng vậy khi $2\pi |b| \le 1$. Đạo hàm $1 + 2\pi b \cos 2\pi x$ của nó $\ge 0$ và triệt tiêu tại nhiều nhất một điểm trong mỗi khoảng có độ dài $1$, nên phép nâng tăng. Một đồng phôi đường tròn khả vi, có ánh xạ ngược khả vi, là một *vi phôi đường tròn*. Phép nâng của nó có $F' > 0$ ở mọi nơi.

## Họ Arnold

Một bộ dao động, như một tế bào tim, một đồng hồ quả lắc hay một con đom đóm, chạy qua chu trình của nó theo nhịp riêng. Gọi $x \in \mathbb{S}$ là pha của nó, tức phần chu trình nó đã đi được. Hãy đá bộ dao động vào những thời điểm đều đặn. Giữa hai cú đá pha tăng một lượng cố định $\omega$, và mỗi cú đá dời pha một lượng phụ thuộc vào pha tại lúc cú đá tới. Khi đó pha tại các cú đá tuân theo một ánh xạ đường tròn. Lựa chọn đơn giản nhất cho độ dời là một bội của $\sin 2\pi x$.

::: definition def:rotn-arnold-family (Họ Arnold)
Với $\omega \in \mathbb{R}$ và $0 \le K \le 1$, đặt
$$ F_{\omega, K}(x) = x + \omega + \frac{K}{2\pi} \sin 2\pi x . $$ {#eq:rotn-arnold}
Các ánh xạ đường tròn $f_{\omega, K}$ có các phép nâng này tạo thành **họ Arnold**.
:::

Đạo hàm $F_{\omega, K}'(x) = 1 + K \cos 2\pi x$ ít nhất là $1 - K \ge 0$. Nó chỉ triệt tiêu tại các điểm $x \equiv \frac12$, và chỉ khi $K = 1$. Vậy $F_{\omega, K}$ tăng, và theo @lem:rotn-lift mọi $f_{\omega, K}$ đều là một đồng phôi đường tròn. Với $K < 1$ đạo hàm dương và $f_{\omega, K}$ là một vi phôi. Với $K = 1$ ánh xạ ngược không khả vi tại ảnh của $\frac12$, nơi nó có hệ số góc vô hạn, và $f_{\omega, 1}$ là một phép đồng phôi chứ không phải một vi phôi. Với $K > 1$ phép nâng giảm gần $\frac12$, và ánh xạ không còn một đối một. Số $\omega$ chỉ có vai trò theo modulo $1$: $f_{\omega + 1, K} = f_{\omega, K}$, còn phép nâng tăng thêm $1$. Với $K = 0$ họ này là họ các phép quay.

Trung bình bộ dao động đi được bao nhiêu chu trình sau mỗi cú đá? Không có cú đá thì câu trả lời là $\omega$. Có cú đá thì đó là số quay của @sec:rotn-rotation-number. @sec:rotn-staircase cho thấy nó là một số hữu tỉ trên cả những khoảng của $\omega$: bộ dao động khóa theo nhịp của các cú đá.

## Góc Prüfer như một ánh xạ đường tròn

Các đồng phôi đường tròn cũng đến từ các phương trình vi phân. Cho $p > 0$ và $Q$ là các hàm liên tục có chu kỳ $T > 0$, và lấy góc Prüfer của một nghiệm của $(p y')' + Q y = 0$, như trong @def:strm-pruefer của N4. Nó là nghiệm của phương trình
$$ \theta' = \frac{\cos^2 \theta}{p(t)} + Q(t) \sin^2 \theta $$
của @eq:strm-pruefer, có vế phải với chu kỳ $\pi$ theo $\theta$ và chu kỳ $T$ theo $t$. Gọi $\Theta(s)$ là giá trị tại $t = T$ của nghiệm có $\theta(0) = s$, và đặt $F(x) = \Theta(\pi x)/\pi$.

Ánh xạ $F$ liên tục, vì nghiệm phụ thuộc liên tục vào giá trị ban đầu. Nó tăng: hai nghiệm không thể gặp nhau, do tính duy nhất, nên chúng giữ nguyên thứ tự, như trong @lem:strm-angle-comparison. Hàm $\theta + \pi$ là nghiệm của phương trình mỗi khi $\theta$ là nghiệm, nên $\Theta(s + \pi) = \Theta(s) + \pi$, và $F(x + 1) = F(x) + 1$. Theo @lem:rotn-lift, $F$ là phép nâng của một đồng phôi đường tròn, gọi là *ánh xạ Prüfer* của phương trình. Vì các hệ số có chu kỳ $T$, phép lặp $F^n$ gửi $\theta(0)/\pi$ tới $\theta(nT)/\pi$. Theo N4, nghiệm $y$ triệt tiêu đúng khi $\theta$ vượt qua một bội của $\pi$, và góc vượt qua mỗi mức như vậy theo chiều đi lên và chỉ một lần. Vậy số không điểm của $y$ trong $(0, nT]$ khác $(\theta(nT) - \theta(0))/\pi = F^n(x) - x$ không quá $1$. Ánh xạ Prüfer đếm số dao động của các nghiệm, và @exr:rotn-pruefer-zeros biến điều này thành số không điểm trung bình trên mỗi chu kỳ.

::: check chk:rotn-homeomorphisms
1. Trong các phép nâng $x + \frac12 \sin 2\pi x$, $x + \frac{1}{2\pi} \cos 2\pi x$ và $2x$, phép nào thuộc về một đồng phôi đường tròn?
2. Cho $F$ là một phép nâng của một đồng phôi đường tròn với $F(0) = 0.3$. Hỏi $F(2)$ và $F^{-1}(1.3)$ bằng bao nhiêu?
3. Với những $\omega$ nào thì ánh xạ $f_{\omega, 1}$ của họ Arnold gửi $0$ tới $0$?
:::
