---
title: "Phương trình loại một"
source: content/N24-integral-equations/01-volterra-equations/06-volt-first-kind.md
source_hash: "fd362282"
translator: agent
reviewed_by: ""
---

Bây giờ hàm ẩn chỉ đứng dưới dấu tích phân:
$$ \int_0^t k(t, s) \, u(s) \, ds = f(t) , \qquad 0 \le t \le T . $$ {#eq:volt-first-kind}
Đây là một [[volterra-first-kind|phương trình Volterra loại một]]. Với $k = 1$, ta lấy đạo hàm và tìm được $u = f'$. Cùng ý tưởng ấy dùng được cho các nhân khác, nếu $k$ khác 0 trên đường chéo.

Gọi $\partial_1 k$ là đạo hàm của $k(t, s)$ theo $t$. Ta nói rằng đạo hàm này liên tục trên $\Delta$ nếu nó tồn tại với $0 \le s \le t \le T$, $s < T$, và thác triển được thành một hàm liên tục trên $\Delta$. Tại $t = s$ đó là đạo hàm bên phải, và tại $t = T$ đó là đạo hàm bên trái.

::: theorem thm:volt-first-kind (Phương trình loại một) {lean="none: Mathlib không có phương trình Volterra"}
Cho $k$ và $\partial_1 k$ liên tục trên $\Delta$, và cho $k(t, t) \ne 0$ với mọi $t \in [0, T]$.

1. Cho $f \in C^1[0, T]$ với $f(0) = 0$. Khi đó @eq:volt-first-kind có đúng một nghiệm $u \in C[0, T]$. Đó là nghiệm của phương trình loại hai
$$ u(t) + \int_0^t \frac{\partial_1 k(t, s)}{k(t, t)} \, u(s) \, ds = \frac{f'(t)}{k(t, t)} . $$ {#eq:volt-first-to-second}
2. Cho $f$ liên tục tuyệt đối trên $[0, T]$ với $f(0) = 0$. Khi đó @eq:volt-first-kind có đúng một nghiệm $u \in L^1(0, T)$. Đó là nghiệm của @eq:volt-first-to-second trong $L^1(0, T)$.
3. Với mỗi $u \in L^1(0, T)$, hàm $Ku$ liên tục tuyệt đối, và $(Ku)(0) = 0$. Vậy các điều kiện đối với $f$ trong phần 2 là cần thiết.
:::

::: proof
Trước hết ta lấy đạo hàm của $Ku$ với $u \in L^1(0, T)$. Với $s \le t$, ta có $k(t, s) = k(s, s) + \int_s^t \partial_1 k(x, s) \, dx$. Thay đẳng thức này vào $Ku$ và đổi thứ tự lấy tích phân theo định lý Fubini:
$$ (Ku)(t) = \int_0^t k(s, s) u(s) \, ds + \int_0^t \int_0^x \partial_1 k(x, s) \, u(s) \, ds \, dx = \int_0^t \Big( k(x, x) u(x) + (K_1 u)(x) \Big) \, dx , $$ {#eq:volt-differentiate}
trong đó $K_1$ có nhân $\partial_1 k$. Hàm trong ngoặc thuộc $L^1(0, T)$. Vậy $Ku$ liên tục tuyệt đối, bằng 0 tại 0, và $(Ku)'(t) = k(t, t) u(t) + (K_1 u)(t)$ với hầu khắp $t$. Phần 3 được chứng minh.

Cho $f$ liên tục tuyệt đối với $f(0) = 0$. Với hai hàm liên tục tuyệt đối có cùng giá trị tại 0, chúng bằng nhau khi và chỉ khi các đạo hàm của chúng bằng nhau hầu khắp nơi (@thm:ldiff-ftc). Vậy với $u \in L^1(0, T)$, phương trình $Ku = f$ đúng khi và chỉ khi $k(t, t) u + K_1 u = f'$ hầu khắp nơi. Hàm $k(t, t)$ liên tục và khác 0, nên ta có thể chia cho hàm này, và ta được @eq:volt-first-to-second. Phương trình ấy có nhân $-\partial_1 k(t, s) / k(t, t)$ liên tục trên $\Delta$, và có vế phải thuộc $L^1(0, T)$. Theo @thm:volt-resolvent, phương trình có đúng một nghiệm trong $L^1(0, T)$. Đó là phần 2. Với $f \in C^1[0, T]$, vế phải liên tục, và nghiệm cũng vậy. Đó là phần 1.
:::

::: example ex:volt-cosine (Nhân cos(t - s))
Giải $\int_0^t \cos(t - s) u(s) \, ds = f(t)$ với $f \in C^1[0, T]$ và $f(0) = 0$. Ở đây $k(t, t) = 1$ và $\partial_1 k = -\sin(t - s)$, nên @eq:volt-first-to-second là $u(t) = f'(t) + \int_0^t \sin(t - s) \, u(s) \, ds$. Nhân giải của $\sin(t - s)$ là $r = t - s$. Để kiểm tra, ta tính $\int_0^y \sin(y - x) \, x \, dx = y - \sin y$, và đó chính là $r = k + k \circ r$. Vậy $u(t) = f'(t) + \int_0^t (t - s) f'(s) \, ds = f'(t) + \int_0^t f(s) \, ds$. Với $f(t) = \sin t$, nghiệm là $\cos t + 1 - \cos t = 1$, và đẳng thức $\int_0^t \cos(t - s) \, ds = \sin t$ là đúng.
:::

## Khi nhân triệt tiêu trên đường chéo

Nếu không có điều kiện $k(t, t) \ne 0$, cả sự tồn tại lẫn tính duy nhất đều có thể không còn.

*Nhiều điều kiện hơn đối với $f$.* Cho $k(t, s) = t - s$. Theo chứng minh của @prop:volt-from-ode, $(Ku)'' = u$ và $(Ku)(0) = (Ku)'(0) = 0$ với $u \in C[0, T]$. Vậy $Ku = f$ có nghiệm trong $C[0, T]$ khi và chỉ khi $f \in C^2[0, T]$ và $f(0) = f'(0) = 0$. Nghiệm là $u = f''$. Có hai điều kiện tại 0 thay vì một, và nghiệm ứng với một sai số $\varepsilon (1 - \cos nt)$ là $\varepsilon n^2 \cos nt$. @fig:volt-first-kind so sánh hai nhân với cùng một $f$.

::: figure fig:volt-first-kind {fig=n24-volt-first-kind width=1}
(a) Dữ kiện $f(t) = \frac{t^2}{2} + 0.01 \sin^2 10t$. Gợn sóng có độ cao 0.01. (b) Nghiệm của $Ku = f$ với $k = 1$. Gợn sóng có độ cao 0.1. (c) Nghiệm với $k(t, s) = t - s$, theo một thang khác. Gợn sóng có độ cao 2, và nó che khuất hàm hằng 1 ứng với $\frac{t^2}{2}$.
:::

*Không có tính duy nhất.* Cho $k(t, s) = t - 2s$, nên $k(t, t) = 0$ tại đúng một điểm $t = 0$. Khi đó $\int_0^t (t - 2s) \, ds = 0$ với mọi $t$. Vậy $u = 1$ là một nghiệm ứng với $f = 0$, và với nhân này không nghiệm nào của @eq:volt-first-kind là duy nhất.

*Một nhân kỳ dị.* Nếu $k(t, s) = (t - s)^{-\alpha}$ với $0 < \alpha < 1$, thì nhân không có giá trị trên đường chéo. Abel đã giải phương trình này bằng một ý tưởng khác, và Chương 4 bắt đầu từ đó.

::: check chk:volt-first-kind
1. Giải $\int_0^t e^{t - s} u(s) \, ds = t$.
2. Với những $f$ nào thì $\int_0^t (1 + t - s) u(s) \, ds = f(t)$ có nghiệm $u \in L^1(0, T)$? Viết phương trình loại hai tương ứng.
3. Với $k(t, s) = t - 2s$, viết phương trình $k(t, t) u + K_1 u = f'$ và chia cho $k(t, t)$. Giả thiết nào của @thm:volt-resolvent không được thỏa mãn?
:::
