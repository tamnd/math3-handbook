---
title: Hệ cưỡng bức
source: content/N4-ordinary-differential-equations/02-linear-systems/05-lsys-forced.md
source_hash: "c5095bcf"
translator: agent
reviewed_by: ""
---

Một lực tác động từ bên ngoài thêm một số hạng $\mathbf{b}(t)$ vào hệ. Theo @sec:lsys-systems, ta chỉ cần một nghiệm riêng của $\mathbf{x}' = A\mathbf{x} + \mathbf{b}(t)$, và phương pháp của Chương 1 cho một phương trình tuyến tính cho ta nghiệm đó. Ở đó, nghiệm của $x' = ax + b(t)$ đến từ thừa số tích phân $e^{-at}$. Với các hệ, thừa số này là ma trận $e^{-tA}$.

## Biến thiên hằng số

::: theorem thm:lsys-variation-constants (Biến thiên hằng số)
Cho $A$ là một ma trận thực cỡ $n \times n$, cho $\mathbf{b}$ liên tục trên một khoảng $J$, và cho $t_0 \in J$ và $\mathbf{x}_0 \in \mathbb{R}^n$. Nghiệm duy nhất của $\mathbf{x}' = A\mathbf{x} + \mathbf{b}(t)$ trên $J$ với $\mathbf{x}(t_0) = \mathbf{x}_0$ là
$$ \mathbf{x}(t) = e^{(t - t_0)A}\mathbf{x}_0 + \int_{t_0}^{t} e^{(t - s)A}\mathbf{b}(s) \, ds . $$ {#eq:lsys-variation}
:::

::: proof
Tích phân của một hàm vectơ được lấy theo từng phần tử. Cho $\mathbf{x}$ là một nghiệm bất kỳ và đặt $\mathbf{z}(t) = e^{-tA}\mathbf{x}(t)$. Theo quy tắc đạo hàm của tích và @prop:lsys-exp-derivative,
$$ \mathbf{z}'(t) = -Ae^{-tA}\mathbf{x}(t) + e^{-tA}\big(A\mathbf{x}(t) + \mathbf{b}(t)\big) = e^{-tA}\mathbf{b}(t) . $$
Vế phải liên tục, nên theo định lý cơ bản của giải tích, áp dụng cho từng phần tử, $\mathbf{z}(t) = \mathbf{z}(t_0) + \int_{t_0}^{t} e^{-sA}\mathbf{b}(s) \, ds$. Nhân với $e^{tA}$, dùng $\mathbf{z}(t_0) = e^{-t_0 A}\mathbf{x}_0$ và @eq:lsys-group, rồi đưa ma trận hằng $e^{tA}$ vào trong tích phân: đó là @eq:lsys-variation. Vậy mọi nghiệm đều có dạng này. Ngược lại, hàm @eq:lsys-variation thỏa $e^{-tA}\mathbf{x}(t) = e^{-t_0 A}\mathbf{x}_0 + \int_{t_0}^{t} e^{-sA}\mathbf{b}(s) \, ds$, có đạo hàm là $e^{-tA}\mathbf{b}(t)$; đọc ngược phép tính ở trên cho thấy $\mathbf{x}$ là một nghiệm.
:::

Tên gọi đến từ một cách khác để tìm công thức. Các nghiệm của hệ thuần nhất là $e^{tA}\mathbf{c}$ với một vectơ hằng $\mathbf{c}$. Hãy thử $\mathbf{x}(t) = e^{tA}\mathbf{c}(t)$ với một vectơ $\mathbf{c}$ thay đổi. Khi đó $\mathbf{x}' = A\mathbf{x} + e^{tA}\mathbf{c}'$, và $\mathbf{x}$ là một nghiệm đúng khi $\mathbf{c}' = e^{-tA}\mathbf{b}$. Đây là phương pháp **biến thiên hằng số**, và @eq:lsys-variation là kết quả của nó. Chương 5 dùng cùng ý tưởng này cho hệ số biến thiên.

Công thức có thể đọc như một tổng các đáp ứng. Trong một khoảng thời gian ngắn $[s, s + ds]$, lực thêm vectơ nhỏ $\mathbf{b}(s) \, ds$ vào trạng thái. Sau đó hệ chạy tự do, và đến thời điểm $t$ cú đẩy nhỏ này đã trở thành $e^{(t - s)A}\mathbf{b}(s) \, ds$. Nghiệm cộng chuyển động tự do từ $\mathbf{x}_0$ với tác động của mọi cú đẩy.

## Đáp ứng với một lực bậc thang

Cho lực là một vectơ hằng $\mathbf{b}$ từ thời điểm $0$ trở đi, và cho $A$ khả nghịch. Khi đó tích phân trong @eq:lsys-variation với $t_0 = 0$ là
$$ \int_0^t e^{(t - s)A}\mathbf{b} \, ds = \int_0^t e^{uA} \, du \ \mathbf{b} = A^{-1}(e^{tA} - I)\mathbf{b} , $$
vì đạo hàm của $A^{-1}e^{uA}$ là $e^{uA}$. Vậy
$$ \mathbf{x}(t) = e^{tA}(\mathbf{x}_0 + A^{-1}\mathbf{b}) - A^{-1}\mathbf{b} . $$ {#eq:lsys-step}
Hằng $\mathbf{x}_\ast = -A^{-1}\mathbf{b}$ là điểm cân bằng của hệ cưỡng bức, nơi $A\mathbf{x}_\ast + \mathbf{b} = \mathbf{0}$, và @eq:lsys-step nói rằng $\mathbf{x} - \mathbf{x}_\ast$ là nghiệm của hệ tự do. Nếu mọi trị riêng của $A$ có phần thực âm thì $e^{tA} \to 0$ và mọi nghiệm dần tới điểm cân bằng mới. Với một lò xo bị kéo bởi một lực hằng $f$, điểm cân bằng là vị trí bị kéo giãn $y = f/k$, và vật nặng dừng lại ở đó, sau vài lần dao động nếu ma sát nhỏ. @sec:lsys-laplace tính lại đáp ứng này cho một mạch điện.

## Lực tuần hoàn

Bây giờ cho lực là tuần hoàn, $\mathbf{b}(t) = \cos(\omega t)\mathbf{c}$ với một vectơ thực $\mathbf{c}$ và $\omega > 0$. Làm việc với $e^{i\omega t}\mathbf{c}$, có phần thực là $\mathbf{b}$, sẽ dễ hơn, và ta tìm một nghiệm cùng dạng, $\mathbf{x}(t) = e^{i\omega t}\mathbf{p}$ với một vectơ phức $\mathbf{p}$. Vì $\mathbf{x}' = i\omega e^{i\omega t}\mathbf{p}$, đây là một nghiệm của $\mathbf{x}' = A\mathbf{x} + e^{i\omega t}\mathbf{c}$ đúng khi
$$ (i\omega I - A)\mathbf{p} = \mathbf{c} . $$
Nếu $i\omega$ không phải là một trị riêng của $A$ thì ma trận $i\omega I - A$ khả nghịch, và $\mathbf{p} = (i\omega I - A)^{-1}\mathbf{c}$. Phần thực của một nghiệm phức của một hệ thực là một nghiệm thực, với lực là phần thực của lực ban đầu. Vậy:

::: proposition prop:lsys-periodic (Đáp ứng tuần hoàn)
Nếu không có trị riêng nào của $A$ có dạng $ik\omega$ với $k$ nguyên thì $\mathbf{x}' = A\mathbf{x} + \cos(\omega t)\mathbf{c}$ có đúng một nghiệm với chu kỳ $2\pi/\omega$, cụ thể là
$$ \mathbf{x}_p(t) = \operatorname{Re}\big( e^{i\omega t}(i\omega I - A)^{-1}\mathbf{c} \big) . $$ {#eq:lsys-periodic}
Nếu mọi trị riêng của $A$ có phần thực âm thì mọi nghiệm tiến tới $\mathbf{x}_p$ khi $t \to \infty$.
:::

::: proof
Ta đã chỉ ra rằng $\mathbf{x}_p$ là một nghiệm, và nó có chu kỳ $2\pi/\omega$. Mọi nghiệm khác có dạng $\mathbf{x}_p + e^{tA}\mathbf{y}_0$. Nếu nó tuần hoàn với cùng chu kỳ thì hiệu $e^{tA}\mathbf{y}_0$ cũng vậy, và $e^{(2\pi/\omega)A}\mathbf{y}_0 = \mathbf{y}_0$. Khi đó $\mathbf{y}_0$ bằng không hoặc là một vectơ riêng của $e^{(2\pi/\omega)A}$ ứng với trị riêng $1$. Các trị riêng của $e^{TA}$ là các số $e^{T\lambda}$ với $\lambda$ chạy qua các trị riêng của $A$, vì với dạng Jordan $J$ của $A$, ma trận $e^{TJ}$ là ma trận tam giác với các số này trên đường chéo. Với $T = 2\pi/\omega$, $e^{T\lambda} = 1$ nghĩa là $\lambda = ik\omega$ với một số nguyên $k$, điều ta đã loại trừ. Vậy $\mathbf{y}_0 = \mathbf{0}$. Với khẳng định cuối, $e^{tA}\mathbf{y}_0 \to \mathbf{0}$ khi mọi trị riêng có phần thực âm, theo @eq:lsys-jordan-exp.
:::

Công thức @eq:lsys-periodic chỉ cần $i\omega$ không phải là một trị riêng. Điều kiện mạnh hơn phục vụ tính duy nhất: chẳng hạn nếu $A$ có trị riêng $0$ thì có thể cộng một nghiệm hằng của hệ tự do vào $\mathbf{x}_p$.

Khi hệ ổn định, nghiệm do đó tách thành một [thành phần quá độ]{.idx}, phần $e^{tA}\mathbf{y}_0$ tắt dần, và [trạng thái dừng]{.idx} $\mathbf{x}_p$ được lực duy trì. Trạng thái dừng không phụ thuộc vào giá trị ban đầu. Sau một thời gian dài, hệ quên mất nó bắt đầu từ đâu và đi theo lực, với tần số của lực chứ không phải tần số của chính nó. @fig:lsys-forced cho thấy điều này với một lò xo có giảm chấn.

::: figure fig:lsys-forced {fig=n4-lsys-forced width=0.9}
Lò xo có giảm chấn $y'' + 0.4y' + y = \cos 1.5t$ với $y(0) = 2$ và $y'(0) = 0$ (nét liền), và trạng thái dừng của nó (nét đứt, màu nhấn). Hiệu của chúng, thành phần quá độ, giảm như $e^{-0.2t}$, và sau $t \approx 25$ nghiệm đi theo trạng thái dừng, với chu kỳ $2\pi/1.5$ của lực.
:::

::: example ex:lsys-forced-spring (Trạng thái dừng của một lò xo)
Với $y'' + cy' + \omega_0^2 y = \cos \omega t$, ta có thể bỏ qua hệ và tìm $y = \operatorname{Re}(Ye^{i\omega t})$ với một số phức $Y$. Thay vào ta được $(-\omega^2 + ic\omega + \omega_0^2)Y = 1$, nên
$$ Y = \frac{1}{\omega_0^2 - \omega^2 + ic\omega}, \qquad |Y| = \frac{1}{\sqrt{(\omega_0^2 - \omega^2)^2 + c^2\omega^2}} . $$ {#eq:lsys-amplitude}
Trạng thái dừng là $|Y|\cos(\omega t - \varphi)$, với độ trễ pha $\varphi$ là argument của $\omega_0^2 - \omega^2 + ic\omega$. Với @fig:lsys-forced, $\omega_0 = 1$, $c = 0.4$ và $\omega = 1.5$ cho $|Y| = 1/\sqrt{1.5625 + 0.36} = 0.721$. Biên độ @eq:lsys-amplitude là chủ đề của @sec:lsys-order-n.
:::

::: check chk:lsys-forced
1. Giải $x' = -x + 1$ với $x(0) = 0$ bằng @eq:lsys-variation, và so sánh với Chương 1.
2. Với $\mathbf{x}' = A\mathbf{x} + \mathbf{b}$, $\mathbf{b}$ hằng và $A$ ổn định, giới hạn của $\mathbf{x}(t)$ là gì?
3. Tại sao @prop:lsys-periodic loại trừ trường hợp $i\omega$ là một trị riêng? Hãy cho một ví dụ với $n = 2$ trong đó không có nghiệm tuần hoàn nào.
:::
