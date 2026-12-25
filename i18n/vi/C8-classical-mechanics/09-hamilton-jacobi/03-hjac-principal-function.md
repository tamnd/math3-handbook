---
title: "Tác dụng như một hàm của điểm cuối"
source: content/C8-classical-mechanics/09-hamilton-jacobi/03-hjac-principal-function.md
source_hash: "cedd4ee1"
translator: agent
reviewed_by: ""
---

Phương trình Hamilton-Jacobi có một nghiệm mang ý nghĩa trực tiếp. Đó là tác dụng của Chương 3, tính dọc theo các chuyển động thật và được xem như một hàm của điểm cuối [@landau1976, Chapter VII], [@arnold1989, §46].

## Hàm chính Hamilton

Cho $L(q, v, t)$ là một Lagrangian siêu chính quy (@def:hmec-hyperregular) trên một tập mở các vị trí trong $\mathbb{R}^n$, và cho $H$ là hàm Hamilton của nó. Cố định một điểm xuất phát $(q_0, t_0)$. Chuyển động từ $q_0$ được xác định bởi động lượng đầu $p_0$ của nó. Vị trí của nó tại thời điểm $t$ là một hàm trơn của $p_0$ và $t$.

::: definition def:hjac-principal-function (Hàm chính Hamilton)
Cho $V$ là một tập mở các điểm $(q, t)$ với $t > t_0$. Với mỗi $(q, t) \in V$ cho $\gamma_{q, t}$ là một chuyển động trên $[t_0, t]$ từ $q_0$ đến $q$ mà động lượng đầu là một hàm trơn của $(q, t)$. **Hàm chính Hamilton** của họ này là
$$ \mathcal{S}(q, t) = \int_{t_0}^tL\bigl( \gamma_{q, t}(s), \gamma_{q, t}'(s), s \bigr)\,ds . $$ {#eq:hjac-principal}
:::

::: lean def:hjac-principal-function
:::

Trong Chương 3 chữ $S$ chỉ tác dụng của một đường cong bất kỳ (@def:varp-action). Ở đây chỉ các chuyển động được chấp nhận, và $\mathcal{S}$ là một hàm trên $V$, không phải trên một không gian các đường cong.

Khi nào có một họ như vậy? Nếu đạo hàm của điểm cuối $q$ theo $p_0$ khả nghịch tại một chuyển động, thì @thm:inverse-function cho một họ ở gần nó. Với các thời gian ngắn, điều này xảy ra. Thật vậy $q = q_0 + (t - t_0)\,\partial H/\partial p(q_0, p_0, t_0) + O((t - t_0)^2)$, và điều tương tự đúng cho các đạo hàm theo $p_0$, đều trên các tập compact của $p_0$. Ma trận $\partial^2H/\partial p^2$ khả nghịch, vì $L$ là siêu chính quy. Vậy đạo hàm của $q$ khả nghịch với $t - t_0 > 0$ nhỏ. Tại chính $t = t_0$ mọi chuyển động đều ở $q_0$, và $\mathcal{S}$ có một điểm kỳ dị ở đó.

::: theorem thm:hjac-principal-function (Hàm chính là nghiệm của phương trình)
Trên $V$ hàm $\mathcal{S}$ là trơn, và
$$ d\mathcal{S} = p\,dq - H\,dt , $$ {#eq:hjac-dprincipal}
trong đó $p$ là động lượng cuối của $\gamma_{q, t}$, và $H$ được lấy tại $(q, p, t)$. Vậy $\mathcal{S}$ là nghiệm của phương trình Hamilton-Jacobi @eq:hjac-time.
:::

::: lean thm:hjac-principal-function
:::

Bạn chứng minh điều này trong @exr:hjac-principal-function. Công thức cho $\partial\mathcal{S}/\partial q$ đến từ biến phân thứ nhất (@thm:varp-first-variation) với một điểm cuối di động. Với một chuyển động, tích phân trong @eq:varp-first-variation-parts là $0$, và chỉ còn lại số hạng ở đầu cuối $L_v \cdot h = p \cdot h$.

::: example ex:hjac-principal-free (Hai hàm chính)
Cho $m = 1$ và $t_0 = 0$.

- Với hạt tự do, chuyển động đến $(q, t)$ có vận tốc không đổi $(q - q_0)/t$, nên $\mathcal{S} = \lvert q - q_0 \rvert^2/(2t)$. Khi đó $\partial\mathcal{S}/\partial q = (q - q_0)/t$ là động lượng, và $-\partial\mathcal{S}/\partial t = \lvert q - q_0 \rvert^2/(2t^2)$ là năng lượng.
- Với dao động tử $H = \frac12(p^2 + \nu^2q^2)$, chuyển động với $q(0) = q_0$ và $q(t) = q$ tồn tại và duy nhất với $0 < \nu t < \pi$, và
$$ \mathcal{S}(q, t) = \frac{\nu}{2\sin\nu t}\Bigl( (q^2 + q_0^2)\cos\nu t - 2qq_0 \Bigr) . $$ {#eq:hjac-principal-oscillator}
Với $q_0 = 0$ và $q = \nu = 1$ đây là giá trị $\frac12\cot t$ của @ex:varp-oscillator.
:::

## Nơi các chuyển động cắt nhau

Tại $\nu t = \pi$ công thức @eq:hjac-principal-oscillator không còn dùng được. Các chuyển động từ $q_0$ là $q(t) = q_0\cos\nu t + \frac{p_0}\nu\sin\nu t$, và tại $t = \pi/\nu$ tất cả chúng ở tại $-q_0$, với mọi $p_0$ (@fig:hjac-principal). Đến điểm này có vô số chuyển động, còn đến mọi điểm khác tại thời điểm này thì không có chuyển động nào. Vậy ở đó $\mathcal{S}$ không xác định như một hàm của $q$. Trong Chương 3 cũng thời điểm này xuất hiện như đầu cuối của khoảng mà trên đó tác dụng có một cực tiểu (@prop:varp-short-minimum).

::: figure fig:hjac-principal {fig=c8-hjac-principal width=0.85}
Các chuyển động của dao động tử với $\nu = 1$ từ $q_0 = \frac12$ tại $t = 0$, với các động lượng đầu từ $-2$ đến $2$. Giữa trục $q$ và đường thẳng nét đứt, mỗi điểm $(q, t)$ nằm trên đúng một chuyển động. Tại $t = \pi$ mọi chuyển động gặp nhau ở $q = -\frac12$.
:::

## Các đặc trưng

Ta cũng có thể xuất phát với các giá trị đầu bất kỳ $S(q, t_0) = \sigma(q)$. Cho mỗi điểm $q$ xuất phát với động lượng $p = \partial\sigma/\partial q$ và chuyển động theo các phương trình Hamilton, và cho $S$ tăng dọc theo chuyển động với tốc độ $p \cdot q' - H = L$. Chừng nào ánh xạ từ điểm xuất phát $q$ đến vị trí tại thời điểm $t$ là một vi phôi, cách này cho một giá trị tại mỗi điểm, và kết quả là nghiệm của @eq:hjac-time. Các chuyển động là các đặc trưng của phương trình đạo hàm riêng. Vậy các phương trình Hamilton và phương trình Hamilton-Jacobi là hai dạng của một bài toán [@evans2010, Section 3.3].

## Hàm đặc trưng

Cho $L$ và $H$ không phụ thuộc $t$, và cho $t_0 = 0$. Khi đó ta có thể hỏi về chuyển động từ $q_0$ đến $q$ với một năng lượng $E$ cho trước thay cho một thời gian cho trước.

::: definition def:hjac-characteristic-function (Hàm đặc trưng Hamilton)
Giả sử $\partial^2\mathcal{S}/\partial t^2 \ne 0$ tại một điểm của $V$. Gần điểm đó, giải $-\partial\mathcal{S}/\partial t(q, t) = E$ để được $t = t(q, E)$. **Hàm đặc trưng Hamilton** là
$$ W(q, E) = \mathcal{S}(q, t(q, E)) + E\,t(q, E) . $$ {#eq:hjac-characteristic}
:::

::: lean def:hjac-characteristic-function
:::

Số $E = -\partial\mathcal{S}/\partial t$ là năng lượng của chuyển động, theo @eq:hjac-dprincipal. Vậy $W$ được tạo từ $-\mathcal{S}$ bằng cùng bước đã tạo $H$ từ $L$, bây giờ trong cặp $(t, E)$. Từ $dW = d\mathcal{S} + E\,dt + t\,dE$ ta được
$$ dW = p\,dq + t\,dE , \qquad \text{nên} \qquad H\Bigl( q, \frac{\partial W}{\partial q} \Bigr) = E , \qquad \frac{\partial W}{\partial E} = t . $$ {#eq:hjac-dw}
Dọc theo chuyển động $L + H = p \cdot q'$, và do đó $W = \int_0^tp \cdot q'\,ds$. Đây là tác dụng rút gọn của @def:varp-reduced-action, lấy dọc theo chuyển động.

::: example ex:hjac-characteristic-free (Hạt tự do)
Với $\mathcal{S} = \lvert q - q_0 \rvert^2/(2t)$ năng lượng là $E = \lvert q - q_0 \rvert^2/(2t^2)$. Vậy $t = \lvert q - q_0 \rvert/\sqrt{2E}$, và $W = \sqrt{2E}\,\lvert q - q_0 \rvert$. Đạo hàm của nó theo $E$ là $\lvert q - q_0 \rvert/\sqrt{2E} = t$.
:::

::: pitfall pit:hjac-three-s (Ba hàm)
Một hàm sinh $S(q, P)$ có thể là hàm bất kỳ thỏa mãn @eq:hjac-mixed. Một tích phân đầy đủ là một hàm sinh đồng thời là nghiệm của phương trình Hamilton-Jacobi. Hàm chính $\mathcal{S}(q, t)$ là một nghiệm riêng lẻ, và nó thuộc về một điểm xuất phát.
:::

::: check chk:hjac-principal
1. Tính $\mathcal{S}(q, t)$ cho một hạt tự do có khối lượng $m$, và kiểm tra @eq:hjac-time.
2. Kiểm tra từ @eq:hjac-principal-oscillator rằng $\partial\mathcal{S}/\partial q$ là động lượng cuối của chuyển động.
3. Với dao động tử có $\nu = 1$, $q_0 = \frac12$, có bao nhiêu chuyển động đi từ $q_0$ đến $q$ trong thời gian $\frac{3\pi}2$?
:::
