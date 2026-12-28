---
title: "Từ một bảng đến một định lý"
source: content/N23-special-functions-asymptotics-approximation/10-laplace-transform/01-lopc-opening.md
source_hash: "1a641adb"
translator: agent
reviewed_by: ""
---

## Đọc ngược một bảng

N4 giải một phương trình như $y' + 2y = 2$ với $y(0) = 0$ theo ba bước. [[laplace-transform|Biến đổi Laplace]] đưa phương trình về $(s + 2) Y(s) = \frac2s$. Đại số cho $Y(s) = \frac1s - \frac{1}{s + 2}$. Sau đó, trong bảng, $\frac1s$ đứng cạnh hàm 1 và $\frac{1}{s + 2}$ đứng cạnh $e^{-2t}$, nên $y(t) = 1 - e^{-2t}$.

Bước cuối cùng đọc bảng từ phải sang trái. Việc này chỉ hợp lệ nếu không có hàm nào khác có cùng biến đổi. Nếu ta thay đổi $y$ tại điểm $t = 3$ thì không có tích phân nào của $y$ thay đổi, nên biến đổi vẫn như cũ. Vậy hai hàm khác nhau có thể có cùng một biến đổi. Chúng có thể khác nhau trên cả một khoảng, hoặc trên một tập có độ đo dương hay không? Và nếu một biến đổi không có trong bảng thì làm thế nào để tìm hàm của nó?

Chương này trả lời cả hai câu hỏi. Ta làm việc với lớp hàm rộng nhất mà đối với chúng tích phân có nghĩa ở gần mỗi điểm hữu hạn.

::: definition def:lopc-transform (Biến đổi của một hàm khả tích địa phương) {lean="none: Mathlib có biến đổi Mellin nhưng không có biến đổi Laplace dưới dạng một giới hạn của các tích phân trên [0, T]"}
Một hàm $f \colon [0, \infty) \to \mathbb{C}$ là *khả tích địa phương* nếu hàm này đo được và $\int_0^T |f(t)| \, dt < \infty$ với mỗi $T > 0$. Cho $f$ là một hàm khả tích địa phương, và cho $s \in \mathbb{C}$. Nếu giới hạn
$$ F(s) = \mathcal{L}f(s) = \lim_{T \to \infty} \int_0^T e^{-st} f(t) \, dt $$ {#eq:lopc-transform}
tồn tại trong $\mathbb{C}$, ta nói rằng biến đổi *hội tụ* tại $s$. Nếu $\int_0^\infty e^{-t \operatorname{Re} s} |f(t)| \, dt < \infty$, biến đổi *hội tụ tuyệt đối* tại $s$.
:::

Hội tụ tuyệt đối kéo theo hội tụ. N4 đòi hỏi $f$ liên tục từng khúc với $|f(t)| \le M e^{\alpha t}$, và $s > \alpha$ thực (@def:lsys-laplace). Khi đó biến đổi hội tụ tuyệt đối, và cả hai định nghĩa cho cùng một số. Các hàm như $t^{-1/2}$ hay $\ln t$ là mới, vì chúng không bị chặn ở gần 0. Ta viết $\int_0^\infty e^{-st} f(t) \, dt$ cho giới hạn trong @eq:lopc-transform, kể cả ở những chỗ sự hội tụ không phải là tuyệt đối.

## Một điểm hội tụ cho một nửa mặt phẳng

Một chuỗi lũy thừa hội tụ tại một điểm thì hội tụ trong một đĩa. Đối với tích phân Laplace, một nửa mặt phẳng thay cho đĩa. Lý do là như nhau: ở đó ta lấy tổng từng phần, còn ở đây ta lấy tích phân từng phần.

Giả sử biến đổi hội tụ tại $s_0$, và đặt
$$ \rho(t) = \int_t^\infty e^{-s_0 u} f(u) \, du . $$ {#eq:lopc-rest}
Hàm này liên tục, tiến tới 0 khi $t \to \infty$, và $\rho' = -e^{-s_0 t} f(t)$ hầu khắp nơi. Với $w = s - s_0$ và $0 \le T < T'$, ta được
$$ \int_T^{T'} e^{-st} f(t) \, dt = e^{-wT} \rho(T) - e^{-wT'} \rho(T') - w \int_T^{T'} e^{-wt} \rho(t) \, dt . $$ {#eq:lopc-parts}
Ở đây tích phân từng phần là hợp lệ, vì $\rho$ và $e^{-wt}$ liên tục tuyệt đối trên $[T, T']$, và do đó tích của chúng cũng vậy (@thm:ldiff-ftc cho phần thực và phần ảo). Công thức chỉ chứa các giá trị của $\rho$, và các giá trị này nhỏ. Bản thân hàm $f$ không còn xuất hiện nữa.

Với $0 < \delta < \frac\pi2$, gọi $S_\delta$ là hình quạt đóng gồm $s_0$ và mọi $s \ne s_0$ có $|\operatorname{Arg}(s - s_0)| \le \frac\pi2 - \delta$. @fig:lopc-half-plane cho thấy hình quạt này.

::: figure fig:lopc-half-plane {fig=n23-lopc-half-plane width=0.75}
Mặt phẳng của $s$ đối với một hàm có hoành độ hội tụ $\sigma_c = 0$ và hoành độ hội tụ tuyệt đối $\sigma_a = 1$, như trong @ex:lopc-abscissa. Biến đổi hội tụ trong cả phần nhạt lẫn phần đậm, và hội tụ tuyệt đối trong phần đậm. Từ một điểm hội tụ $s_0$, hình quạt $S_\delta$ mở về bên phải. Hai cạnh của hình quạt tạo góc $\delta$ với đường thẳng đứng đi qua $s_0$.
:::

::: theorem thm:lopc-abscissa (Nửa mặt phẳng hội tụ) {lean="none: Mathlib không có biến đổi Laplace nào chỉ hội tụ có điều kiện"}
Cho $f$ khả tích địa phương trên $[0, \infty)$, và giả sử biến đổi của $f$ hội tụ tại $s_0 \in \mathbb{C}$.

1. Biến đổi hội tụ tại mỗi $s$ có $\operatorname{Re} s > \operatorname{Re} s_0$. Với mỗi $\delta \in (0, \frac\pi2)$, sự hội tụ là đều trong $S_\delta$, và $F$ liên tục trên $S_\delta$.
2. Hàm $F$ chỉnh hình trong nửa mặt phẳng $\operatorname{Re} s > \operatorname{Re} s_0$, và ở đó
$$ F^{(n)}(s) = \int_0^\infty (-t)^n e^{-st} f(t) \, dt \qquad (n = 0, 1, 2, \dots) , $$ {#eq:lopc-derivative}
trong đó tích phân là một giới hạn như trong @eq:lopc-transform.
:::

::: proof
*Hội tụ đều.* Đặt $r_T = \sup_{t \ge T} |\rho(t)|$. Khi đó $r_T \to 0$ khi $T \to \infty$. Với $s \in S_\delta$ và $w = s - s_0 \ne 0$, ta có $\operatorname{Re} w \ge |w| \sin \delta > 0$. Tích phân cuối cùng trong @eq:lopc-parts có môđun không vượt quá $r_T / \operatorname{Re} w$. Vậy
$$ \Big| \int_T^{T'} e^{-st} f(t) \, dt \Big| \le 2 r_T + \frac{|w|}{\operatorname{Re} w} \, r_T \le \Big( 2 + \frac{1}{\sin \delta} \Big) r_T . $$ {#eq:lopc-uniform}
Với $w = 0$, cận này cũng đúng. Vế phải không phụ thuộc $s$ hay $T'$ và tiến tới 0. Theo tiêu chuẩn Cauchy, các tích phân trên $[0, T]$ hội tụ đều trong $S_\delta$. Mỗi điểm có $\operatorname{Re} s > \operatorname{Re} s_0$ thuộc một $S_\delta$ nào đó.

*Các tích phân trên $[0, T]$.* Đặt $F_T(s) = \int_0^T e^{-st} f(t) \, dt$. Chuỗi $e^{-st} = \sum_k \frac{(-t)^k}{k!} s^k$ hội tụ đều với $0 \le t \le T$, nên $F_T(s) = \sum_k \frac{s^k}{k!} \int_0^T (-t)^k f(t) \, dt$ với mỗi $s$. Do đó $F_T$ là một hàm nguyên. Ta lấy đạo hàm chuỗi lũy thừa này $n$ lần và lại dùng chuỗi của hàm mũ: $F_T^{(n)}(s) = \int_0^T (-t)^n e^{-st} f(t) \, dt$. Nói riêng, $F_T$ liên tục, nên giới hạn đều $F$ của $F_T$ trên $S_\delta$ cũng liên tục.

*Giới hạn.* Mỗi tập con compact của nửa mặt phẳng $\operatorname{Re} s > \operatorname{Re} s_0$ là tập con của một $S_\delta$ nào đó. Vậy $F_T \to F$ đều địa phương khi $T \to \infty$. Theo định lý Weierstrass (@thm:cif-weierstrass), $F$ chỉnh hình và $F_T^{(n)}(s) \to F^{(n)}(s)$ với mỗi $n$. Đây chính là @eq:lopc-derivative.
:::

Với $T = 0$ và $T' \to \infty$, @eq:lopc-parts trở thành một công thức cho $F$ với một tích phân hội tụ tuyệt đối. Ta viết công thức này qua
$$ \Phi(t) = \int_0^t e^{-s_0 u} f(u) \, du = \rho(0) - \rho(t) . $$ {#eq:lopc-phi}
Vì $w \int_0^\infty e^{-wt} \rho(0) \, dt = \rho(0)$,
$$ F(s) = (s - s_0) \int_0^\infty e^{-(s - s_0) t} \, \Phi(t) \, dt \qquad (\operatorname{Re} s > \operatorname{Re} s_0) . $$ {#eq:lopc-by-parts}
Hàm $\Phi$ liên tục và bị chặn. Vì vậy ta thường có thể thay một biến đổi hội tụ kém bằng biến đổi của một hàm liên tục bị chặn.

::: remark rem:lopc-bounded (Chỉ cần các tích phân bị chặn)
Giả sử ta chỉ biết rằng $\Phi$ trong @eq:lopc-phi bị chặn, đối với một $s_0$ nào đó mà tại đó biến đổi không nhất thiết hội tụ. Tích phân từng phần với $\Phi$ thay cho $-\rho$ cho $\int_0^T e^{-st} f(t) \, dt = e^{-wT} \Phi(T) + w \int_0^T e^{-wt} \Phi(t) \, dt$. Với $\operatorname{Re} w > 0$, biểu thức này hội tụ khi $T \to \infty$. Vậy biến đổi hội tụ với $\operatorname{Re} s > \operatorname{Re} s_0$, và @eq:lopc-by-parts đúng.
:::

## Hai hoành độ

Gọi $\sigma_c$ là cận dưới đúng của mọi $\operatorname{Re} s$ sao cho biến đổi hội tụ tại $s$, với $\sigma_c = \infty$ nếu không có $s$ nào như vậy. Theo định lý, biến đổi hội tụ với $\operatorname{Re} s > \sigma_c$ và phân kỳ với $\operatorname{Re} s < \sigma_c$. Số $\sigma_c \in [-\infty, \infty]$ là **hoành độ hội tụ của biến đổi Laplace**. Trên đường thẳng $\operatorname{Re} s = \sigma_c$, mọi điều đều có thể xảy ra, như trên đường tròn hội tụ của một chuỗi lũy thừa.

Sự hội tụ tuyệt đối chỉ phụ thuộc $\operatorname{Re} s$, và truyền từ $s_0$ sang mọi $s$ có $\operatorname{Re} s \ge \operatorname{Re} s_0$. *Hoành độ hội tụ tuyệt đối* $\sigma_a$ là cận dưới đúng của phần thực của các $s$ mà tại đó biến đổi hội tụ tuyệt đối. Vậy $\sigma_c \le \sigma_a$. Đối với một chuỗi lũy thừa, hai số này sẽ bằng nhau. Đối với một tích phân Laplace, chúng có thể khác nhau.

::: example ex:lopc-abscissa (Hai nửa mặt phẳng)
Cho $f(t) = e^t \cos(e^t)$. Hàm này dao động ngày càng nhanh trong khi tăng dần về độ lớn. Ta khẳng định rằng $\sigma_c = 0$ và $\sigma_a = 1$.

Phép thế $u = e^t$ cho
$$ \int_0^T e^{-st} f(t) \, dt = \int_1^{e^T} u^{-s} \cos u \, du . $$ {#eq:lopc-example-u}

*Hội tụ tuyệt đối.* Đặt $\sigma = \operatorname{Re} s$. Tích phân $\int_1^\infty u^{-\sigma} |\cos u| \, du$ hữu hạn với $\sigma > 1$. Với $\sigma = 1$, ta dùng $|\cos u| \ge \cos^2 u = \frac12 (1 + \cos 2u)$. Tích phân của $\frac{1}{2u}$ trên $[1, \infty)$ là vô hạn, còn $\int_1^U \frac{\cos 2u}{u} \, du$ luôn bị chặn. Vậy tích phân là vô hạn với $\sigma = 1$, và $\sigma_a = 1$.

*Hội tụ.* Ta lấy tích phân từng phần:
$$ \int_1^U u^{-s} \cos u \, du = U^{-s} \sin U - \sin 1 + s \int_1^U u^{-s-1} \sin u \, du . $$ {#eq:lopc-example-parts}
Với $\sigma > 0$, số hạng đầu tiến tới 0, và tích phân ở vế phải hội tụ tuyệt đối. Vậy biến đổi hội tụ với $\sigma > 0$. Bây giờ cho $s = iy$. Tích phân từng phần lần thứ hai cho thấy tích phân ở vế phải vẫn hội tụ khi $U \to \infty$. Nhưng $U^{-iy} \sin U$ không có giới hạn: biểu thức này bằng 0 với $U = k\pi$, và có môđun bằng 1 với $U = (k + \frac12) \pi$. Vậy biến đổi phân kỳ tại mỗi điểm của đường thẳng $\operatorname{Re} s = 0$, và $\sigma_c = 0$.

Tuy vậy, $F$ không có điểm kỳ dị nào trên đường thẳng này. Vế phải của @eq:lopc-example-parts với $U = \infty$ là $F(s) = -\sin 1 + s \int_1^\infty u^{-s-1} \sin u \, du$. Theo @eq:lopc-example-u, với $\sin u$ thay cho $\cos u$, tích phân này là một biến đổi, và biến đổi ấy hội tụ với $\sigma > -1$. Vậy $F$ có một thác triển chỉnh hình lên $\operatorname{Re} s > -1$, và sau nhiều bước nữa, lên toàn bộ $\mathbb{C}$. Ví dụ, $F(1) = \int_1^\infty \frac{\cos u}{u} \, du = -0.337404$ với sáu chữ số.
:::

::: pitfall pit:lopc-no-singularity (Đường thẳng hội tụ không nhất thiết có điểm kỳ dị)
Trên đường tròn hội tụ của một chuỗi lũy thừa luôn có một điểm kỳ dị của tổng. Đối với một tích phân Laplace, điều này sai, như @ex:lopc-abscissa cho thấy. Vì vậy ta không thể đọc ra $\sigma_c$ từ công thức của $F$. Phần thực lớn nhất của một điểm kỳ dị chỉ là một cận dưới của $\sigma_c$.
:::

::: check chk:lopc-opening
1. Tìm $\sigma_c$ và $\sigma_a$ đối với $f(t) = e^{3t}$, đối với $f(t) = e^{-t^2}$ và đối với $f(t) = e^{t^2}$.
2. Biến đổi của $f$ hội tụ tại $s_0 = 2 + 5i$. Trong các điểm $3$, $2$, $1 + 5i$, biến đổi phải hội tụ tại những điểm nào?
3. Biến đổi của $f(t) = \frac{\sin t}{t}$ hội tụ tại 0 nhưng không hội tụ tuyệt đối ở đó. Trong trường hợp này, @eq:lopc-by-parts với $s_0 = 0$ là gì, và công thức ấy nói gì về $F(s)$ khi $s \to 0+$?
:::
