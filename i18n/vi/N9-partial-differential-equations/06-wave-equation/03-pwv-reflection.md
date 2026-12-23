---
title: "Các đầu của một dây"
source: content/N9-partial-differential-equations/06-wave-equation/03-pwv-reflection.md
source_hash: "8528f42f"
translator: agent
reviewed_by: ""
---

## Phương pháp phản xạ

Một dây trên nửa đường thẳng $x \ge 0$ có một đầu cố định tại $x = 0$. Khi $x \ge ct$, công thức d'Alembert dùng dữ kiện trên $[x - ct, x + ct] \subseteq [0, \infty)$ và cho nghiệm. Khi $x < ct$, công thức đòi giá trị của $g$ và $h$ tại các điểm âm, nơi không có dây. Ta thác triển dữ kiện sao cho đầu dây đứng yên nhờ tính đối xứng. Một hàm $\varphi$ trên $\mathbb{R}$ với $\varphi(-x) = -\varphi(x)$ là hàm lẻ, và nghiệm ứng với dữ kiện lẻ là lẻ theo $x$. Vậy nghiệm bằng $0$ tại $x = 0$.

::: proposition prop:pwv-reflection (Các đầu cố định) {lean="none: needs the uniqueness of the solution of the wave equation with fixed ends, which Mathlib does not have"}
Cho $c > 0$.

1. Cho $g$ lớp $C^2$ và $h$ lớp $C^1$ trên $[0, \infty)$. Bài toán
$$ u_{tt} = c^2 u_{xx} \ (x > 0, \, t > 0), \quad u(x, 0) = g(x), \quad u_t(x, 0) = h(x), \quad u(0, t) = 0 $$ {#eq:pwv-half-line}
có một nghiệm lớp $C^2$ trên $[0, \infty) \times [0, \infty)$ khi và chỉ khi
$$ g(0) = 0 , \qquad h(0) = 0 , \qquad g''(0) = 0 . $$ {#eq:pwv-corner}
Khi đó có đúng một nghiệm. Nghiệm được cho bởi @eq:pwv-dalembert khi $x \ge ct$, và khi $0 \le x \le ct$ bởi
$$ u(x, t) = \frac{g(ct + x) - g(ct - x)}{2} + \frac{1}{2c} \int_{ct - x}^{ct + x} h(y) \, dy . $$ {#eq:pwv-reflected}
2. Cho $L > 0$, và cho $g \in C^2([0, L])$ và $h \in C^1([0, L])$. Cùng bài toán đó trên $[0, L]$ với $u(0, t) = u(L, t) = 0$ có một nghiệm lớp $C^2$ trên $[0, L] \times [0, \infty)$ khi và chỉ khi $g$, $h$ và $g''$ bằng $0$ tại cả hai đầu. Khi đó có đúng một nghiệm. Nghiệm là @eq:pwv-dalembert ứng với các thác triển lẻ tuần hoàn chu kỳ $2L$ của $g$ và $h$. Nghiệm thỏa mãn $u\big( x, t + \frac{2L}{c} \big) = u(x, t)$.
:::

::: proof
*Các điều kiện là cần.* Cho $u$ là một nghiệm lớp $C^2$ đến tận biên. Vì $u(0, t) = 0$ với mọi $t \ge 0$, ta cũng có $u_t(0, t) = 0$ và $u_{tt}(0, t) = 0$. Tại $t = 0$ điều này cho $g(0) = 0$, $h(0) = 0$ và $c^2 g''(0) = c^2 u_{xx}(0, 0) = u_{tt}(0, 0) = 0$. Điều tương tự đúng tại $L$.

*Các điều kiện là đủ.* Giả sử @eq:pwv-corner đúng, và cho $\tilde g$ và $\tilde h$ là các thác triển lẻ. Vì $g(0) = 0$, hàm $\tilde g$ liên tục. Đạo hàm của nó là thác triển chẵn của $g'$, hàm này liên tục và khả vi từ cả hai phía tại $0$ với cùng giá trị $\pm g''(0) = 0$. Đạo hàm cấp hai là thác triển lẻ của $g''$, hàm này liên tục vì $g''(0) = 0$. Vậy $\tilde g \in C^2(\mathbb{R})$, và tương tự $\tilde h \in C^1(\mathbb{R})$. Cho $u$ là nghiệm của @thm:pwv-dalembert ứng với các dữ kiện này. Khi đó $-u(-x, t)$ là một nghiệm với cùng dữ kiện, và theo tính duy nhất nó bằng $u(x, t)$. Do đó $u(0, t) = 0$. Khi $0 \le x \le ct$ ta có $\tilde g(x - ct) = -g(ct - x)$, và tích phân của $\tilde h$ trên $[x - ct, ct - x]$ bằng $0$. Đây chính là @eq:pwv-reflected.

*Tính duy nhất.* Cho $u$ là một nghiệm lớp $C^2$ trên $[0, \infty) \times [0, \infty)$, và thác triển nó bởi $u(-x, t) = -u(x, t)$. Vì $u$, $u_t$, $u_{tt}$ và $u_{xx} = c^{-2}u_{tt}$ bằng $0$ tại $x = 0$, các thác triển lẻ của chúng liên tục. Các đạo hàm $u_x$ và $u_{xt}$ có thác triển chẵn, và các thác triển này liên tục. Vậy hàm đã thác triển thuộc lớp $C^2$ trên $\mathbb{R} \times [0, \infty)$, và là nghiệm của phương trình với dữ kiện $\tilde g$ và $\tilde h$. Theo @thm:pwv-dalembert, chỉ có một hàm như vậy.

*Trường hợp khoảng.* Thác triển là lẻ đối với $0$, và vì tuần hoàn chu kỳ $2L$ nên nó cũng lẻ đối với $L$. Ba bước trên không đổi, với cả hai đầu. Khi $t$ tăng thêm $\frac{2L}{c}$, các giá trị của $\tilde g$ không thay đổi. Khoảng lấy tích phân dài thêm một chu kỳ ở mỗi đầu, và tích phân của hàm lẻ $\tilde h$ trên một chu kỳ bằng $0$. Vậy $u$ không thay đổi.
:::

Nếu các điều kiện không thỏa mãn, công thức vẫn cho nghiệm suy rộng với dữ kiện có $g(0) = 0$. Khuyết tật bắt đầu tại góc và truyền vào trong dây. Với $c = 1$, $g(x) = x^2$ và $h = 0$, công thức cho $u = x^2 + t^2$ khi $x \ge t$ và $u = 2xt$ khi $x \le t$. Hai hàm này có cùng giá trị và cùng các đạo hàm cấp một trên đường thẳng $x = t$. Nhưng tại đó $u_{xx}$ nhảy từ $2$ xuống $0$.

Trong @fig:pwv-reflection, một xung chạy tới đầu cố định rồi quay lại với chiều lộn ngược. Trên toàn đường thẳng, đây là cuộc gặp của hai sóng. Xung rời khỏi nửa đường thẳng, và ảnh gương của nó với dấu ngược lại đi vào. Khi chúng gặp nhau, tại mỗi thời điểm chúng triệt tiêu nhau tại $x = 0$.

::: figure fig:pwv-reflection {fig=n9-pwv-reflection width=0.9}
Một xung $u = \big( 1 - (x + t - 4)^2 \big)_+^3$ chạy sang trái với tốc độ $1$ và bị phản xạ tại đầu cố định $x = 0$. Các đường cong nét đứt mảnh khi $x < 0$ biểu diễn ảnh gương.
:::

Nếu đầu dây có thể trượt tự do theo phương vuông góc với trục thì không có lực nào tác động ở đó, và $u_x(0, t) = 0$. Khi đó thác triển chẵn là thác triển đúng, và xung quay lại với cùng dấu (@exr:pwv-free-end).

## Một dây được gảy tại tám thời điểm

::: example ex:pwv-plucked (Một dây với hai đầu cố định)
Cho $L = 1$ và $c = 1$. Dây được kéo lên độ cao $1$ tại $x = \frac14$ và bắt đầu từ trạng thái nghỉ, nên $h = 0$ và
$$ g(x) = 4x \ \text{ với } 0 \le x \le \tfrac14 , \qquad g(x) = \tfrac43 (1 - x) \ \text{ với } \tfrac14 \le x \le 1 . $$
Khi đó $u(x, t) = \frac12 \big( \tilde g(x + t) + \tilde g(x - t) \big)$ với thác triển lẻ $\tilde g$ chu kỳ $2$. Chẳng hạn với $x = \frac12$ và $t = 1$, ta có $\tilde g(\frac32) = -g(\frac12) = -\frac23$ và $\tilde g(-\frac12) = -\frac23$. Vậy $u = -\frac23$. Dưới đây là các độ cao tại tám thời điểm.

| $t$ | $0$ | $\frac14$ | $\frac12$ | $\frac34$ | $1$ | $\frac54$ | $\frac32$ | $\frac74$ |
|---|---|---|---|---|---|---|---|---|
| $x = \frac14$ | $1$ | $\frac13$ | $-\frac13$ | $-\frac13$ | $-\frac13$ | $-\frac13$ | $-\frac13$ | $\frac13$ |
| $x = \frac12$ | $\frac23$ | $\frac23$ | $0$ | $-\frac23$ | $-\frac23$ | $-\frac23$ | $0$ | $\frac23$ |
| $x = \frac34$ | $\frac13$ | $\frac13$ | $\frac13$ | $-\frac13$ | $-1$ | $-\frac13$ | $\frac13$ | $\frac13$ |

Tại $t = 2$, dây lại có hình dạng ban đầu. Tại $t = 1$, dây có hình dạng này quay quanh điểm giữa của nó, $u(x, 1) = -g(1 - x)$. Góc bây giờ ở tại $x = \frac34$, phía dưới trục.
:::

Góc của $g$ tách thành hai góc có độ mạnh bằng một nửa, chạy xa nhau với tốc độ $1$. Giữa chúng, độ dốc là trung bình của $4$ và $-\frac43$, tức là $\frac43$. Đây là đoạn thẳng ở giữa trong @fig:pwv-opening. Khi một góc tới một đầu dây, nó quay ngược lại.

Chu kỳ $\frac{2L}{c}$ như nhau với mọi hình dạng và mọi độ mạnh của cú kéo. Vậy dây có một cao độ duy nhất, và hình dạng $g$ chỉ quyết định âm sắc. Chương 7 viết $u$ thành tổng của các sóng dừng $\sin \frac{m\pi x}{L} \cos \frac{m\pi ct}{L}$ với $m = 1, 2, \dots$ và tìm độ mạnh của chúng từ $g$.

::: check chk:pwv-reflection
1. Hàm $g(x) = \sin x$, $h(x) = \cos x$ trên $[0, \infty)$ vi phạm điều kiện nào trong @eq:pwv-corner? Vì sao không thể có nghiệm lớp $C^2$?
2. Trong @ex:pwv-plucked, hãy tìm $u(\frac14, \frac18)$.
3. Một dây dài $L$ có $g = 0$. Hãy tìm một thời điểm $t > 0$ tại đó $u(\cdot, t) = 0$ với mọi vận tốc ban đầu $h$.
:::
