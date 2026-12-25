---
title: "Bài tập"
source: content/N11-elliptic-equations/05-maximum-principles/exercises.md
source_hash: "2d372edc"
translator: agent
reviewed_by: ""
---

$U$ là một tập con mở khác rỗng của $\mathbb{R}^n$, và $L$ là toán tử @eq:emx-operator. Nếu không nói gì khác, các nghiệm thuộc lớp $C^2$ trên $U$ và liên tục trên $\bar U$.

::: exercise exr:emx-ellipse {level=1}
Cho $U$ là hình elip $\frac{x^2}{a^2} + \frac{y^2}{b^2} < 1$. Hãy tìm nghiệm của $-\Delta u = 1$ trong $U$ với $u = 0$ trên $\partial U$, và giá trị lớn nhất của nó. Giới hạn khi $a \to \infty$ và $b$ cố định là gì?
:::

::: exercise exr:emx-signs {level=1}
Cho $U$ là hình cầu đơn vị trong $\mathbb{R}^n$, và cho $u$ là một nghiệm với $u = 0$ trên $\partial U$. Với những phương trình nào sau đây thì @thm:emx-weak cho $u = 0$?

1. $-\Delta u + 3u = 0$
2. $\Delta u + u = 0$
3. $-\Delta u + x_1 u = 0$
4. $\Delta u - |x|^2 u = 0$
5. $-\Delta u + u^3 = 0$

Với các phương trình còn lại, hãy dùng @exr:emx-narrow.
:::

::: exercise exr:emx-not-unique {level=1}
Hãy cho hai nghiệm của $-\Delta u - u = 0$ với $u = 0$ trên $\partial U$, trước hết trong một hình vuông trong mặt phẳng và sau đó trong một hình cầu trong $\mathbb{R}^3$. Với hình cầu, hãy thử $\frac{\sin |x|}{|x|}$.
:::

::: exercise exr:emx-two-domains {level=1}
Cho $U$ bị chặn, và cho $V \subset U$ là mở. Cho $-\Delta u = 1$ trong $U$ và $-\Delta v = 1$ trong $V$, với $u = 0$ trên $\partial U$ và $v = 0$ trên $\partial V$. Hãy chứng tỏ rằng $v \le u$ trong $V$. Hãy dùng điều này và hai đĩa để chặn $u(0)$ từ cả hai phía với hình vuông $U = (-1, 1)^2$.
:::

::: exercise exr:emx-narrow {level=2}
Cho $U$ bị chặn với $0 < x_1 < d$ trong $U$. Cho $A$ và $c$ bị chặn, $b = 0$ và $c \ge -\gamma$ với $\gamma > 0$.

1. Cho $d < \pi \sqrt{a_0 / \gamma}$. Hãy chứng tỏ bằng một hàm cosin rằng $Lu \le 0$ trong $U$ và $u \le 0$ trên $\partial U$ kéo theo $u \le 0$ trong $U$.
2. Cho $L = -\Delta - \gamma$ và $d > \pi / \sqrt \gamma$. Hãy tìm một $U$ bị chặn trong dải $0 < x_1 < d$ mà với nó điều này sai.
:::

::: exercise exr:emx-strip {level=2}
Cho $S = \{ x \in \mathbb{R}^n : 0 < x_1 < d \}$ với $n \ge 2$. Cho $u$ *bị chặn* với $-\Delta u \le 0$ trong $S$ và $u \le 0$ trên $\partial S$. Hãy chứng tỏ rằng $u \le 0$ trong $S$. Hãy dùng một hàm điều hòa dương và lớn ở nơi $|x|$ lớn. Sau đó hãy chứng tỏ rằng không thể bỏ giả thiết bị chặn.
:::

::: exercise exr:emx-corner {level=2}
1. Cho $U = \{ x_1 > 0, x_2 > 0, |x| < 1 \}$ và $u = -x_1 x_2$. Khi đó $u$ điều hòa với $u < u(0)$ trong $U$. Hãy chứng tỏ rằng @eq:emx-hopf sai tại $x_0 = 0$ với mọi vectơ đơn vị $\nu$ sao cho $-t\nu \in U$ với $t > 0$ nhỏ.
2. Hãy làm điều tương tự cho một hình quạt có góc $\omega \in (0, 2\pi)$ và một hàm $-r^\alpha \sin \alpha \theta$. Với những $\omega$ nào thì giới hạn trong @eq:emx-hopf dương?
:::

::: exercise exr:emx-cubic {level=2}
Cho $U$ bị chặn, và cho $f$ bị chặn trên $U$ và $g$ liên tục trên $\partial U$. Hãy chứng tỏ rằng bài toán $-\Delta u + u^3 = f$ trong $U$, $u = g$ trên $\partial U$ có nhiều nhất một nghiệm. Hãy chứng tỏ thêm rằng $|u| \le \max \big( \max |g|, \, \sup |f|^{1/3} \big)$. Vì sao cận này có thể đúng mà không phụ thuộc vào kích thước của $U$?
:::

::: exercise exr:emx-large-drift {level=2}
Cho $U$ bị chặn với $|x_1| < R$ trong $U$. Cho $|b| \le \beta$ với $\beta > 0$, và cho $-\Delta u + b \cdot \nabla u = f$ trong $U$ với $u = 0$ trên $\partial U$ và $|f| \le 1$.

1. Hãy dùng một bội của $e^{kR} - e^{k x_1}$ với $k = 2 \beta$ để chứng tỏ $|u| \le \frac{1}{2\beta^2} ( e^{4\beta R} - 1 )$.
2. Giả sử $b_1 \ge \beta_1 > 0$ trong $U$. Hãy chứng tỏ rằng $|u| \le \frac{2R}{\beta_1}$. Hãy so sánh với @ex:emx-outward.
:::

::: exercise exr:emx-touching {level=3}
Cho $U$ liên thông.

1. Cho $u \ge 0$ với $Lu \ge 0$, các hệ số bị chặn và $c$ có dấu bất kỳ, và cho $u(x_1) = 0$ với một số $x_1 \in U$. Hãy suy ra $u = 0$ từ trường hợp $c \ge 0$ của @thm:emx-strong.
2. Cho $f(x, s, p)$ thuộc lớp $C^1$ trên $U \times \mathbb{R} \times \mathbb{R}^n$, và cho $u \le v$ là hai nghiệm của $-\Delta u = f(x, u, \nabla u)$. Hãy chứng tỏ rằng $u = v$, hoặc $u < v$ trong $U$.
3. Cho $n = 1$. Định lý nào về phương trình vi phân thường cho phần 2, và còn cho kết quả mạnh hơn?
:::

::: exercise exr:emx-convex-direction {level=3}
Cho $U$ bị chặn, đối xứng qua mặt phẳng $x_1 = 0$ và lồi theo hướng $x_1$: cùng với hai điểm $x, y$ chỉ khác nhau ở tọa độ thứ nhất, $U$ chứa đoạn thẳng nối chúng. Cho $f$ là Lipschitz trên các khoảng bị chặn. Cho $u$ thuộc lớp $C^2$ trên $\bar U$ với $-\Delta u = f(u)$ và $u > 0$ trong $U$, và $u = 0$ trên $\partial U$. Hãy chứng tỏ rằng $u$ đối xứng theo $x_1$, và $\partial_1 u < 0$ với $x_1 > 0$. Các chỏm không nhất thiết liên thông.
:::

::: exercise exr:emx-serrin {level=3}
Cho $n \ge 2$, và cho $U$ bị chặn và liên thông với một biên thuộc lớp $C^2$. Cho $u$ thuộc lớp $C^2$ trên $\bar U$ với $-\Delta u = 1$ trong $U$, $u = 0$ và $\partial_\nu u = -\kappa$ trên $\partial U$, trong đó $\kappa$ là một hằng số. Serrin chứng minh rằng $U$ là một hình cầu. Hãy di chuyển mặt phẳng $x_1 = \lambda$ từ bên phải sang. Cho $\Sigma_\lambda'$ là ảnh gương của chỏm $\Sigma_\lambda = U \cap \{ x_1 > \lambda \}$. Bạn có thể dùng sự kiện sau: ảnh này còn nằm trong $U$ cho tới một $\lambda^*$ đầu tiên. Ở đó (a) $\bar \Sigma_{\lambda^*}'$ chạm vào $\partial U$ tại một điểm với $x_1 < \lambda^*$, hoặc (b) mặt phẳng trực giao với $\partial U$ tại một điểm nào đó.

1. Đặt $w(x) = u(x^{\lambda^*}) - u(x)$ trong chỏm. Hãy chứng tỏ rằng $w$ điều hòa và $w \ge 0$. Trong mỗi thành phần của chỏm, $w > 0$ hoặc $w = 0$.
2. Hãy chứng tỏ bằng bổ đề Hopf rằng trong trường hợp (a), $w = 0$ trong một thành phần nào đó.
3. Trong trường hợp (b), cho điểm đó là $0$, $\lambda^* = 0$, và cho $U$ là $\{ x_n > \psi(x') \}$ ở gần $0$ với $\nabla \psi(0) = 0$. Hãy chứng tỏ rằng mọi đạo hàm cấp một và cấp hai của $w$ đều bằng $0$ tại $0$. Nếu $w > 0$ trong thành phần tại $0$, hãy so sánh $w$ với $x_1 \big( e^{-k|x - y|^2} - e^{-kr^2} \big)$ trong một nửa của một vành, $y = r e_n$, và tìm ra $w(t, 0, \dots, 0, t) \ge \varepsilon t^2$ với $\varepsilon > 0$. Đây là một mâu thuẫn.
4. Hãy kết luận rằng $U$ đối xứng qua mặt phẳng $x_1 = \lambda^*$, và sau đó rằng $U$ là một hình cầu.
:::

::: exercise exr:emx-logistic-unique {level=3}
Cho $U$ bị chặn và liên thông, và cho $\mu > \lambda_1$.

1. Hãy chứng tỏ rằng @eq:emx-logistic chỉ có một nghiệm yếu $u \ge 0$, $u \ne 0$. Trước hết hãy so sánh một nghiệm với $u_{\max}$ từ @thm:emx-iteration cho cặp $0$, $1$. Sau đó hãy lấy mỗi nghiệm làm hàm thử trong phương trình của nghiệm kia.
2. Cho $u_\mu$ là nghiệm này. Hãy chứng tỏ rằng $\int_U u_\mu \varphi_1 \, dx \le \big( 1 - \frac{\lambda_1}{\mu} \big) \int_U \varphi_1 \, dx$. Điều gì xảy ra khi $\mu \to \lambda_1$?
:::

::: exercise exr:emx-cube {level=3}
Cho $Q = \{ |x_i| < d, \ i = 1, \dots, n \}$, và cho $-\Delta u = f$ trong $Q$ với $|u| \le M$ và $|f| \le F$. Hãy chứng tỏ rằng
$$ |\partial_n u(0)| \le \frac{n}{d} \, M + \frac d2 \, F . $$
Hãy xét $\varphi(x) = \frac12 \big( u(x', x_n) - u(x', -x_n) \big)$ trong nửa $x_n > 0$ của hình lập phương. Hãy so sánh nó với $\frac{M}{d^2} \big( |x'|^2 + x_n ( nd - (n-1) x_n ) \big) + \frac F2 x_n (d - x_n)$.
:::

::: exercise exr:emx-gidas {level=4 source=gidas1979}
Bài báo của Gidas, Ni và Nirenberg không chỉ xét các hình cầu. Cho $f$ là Lipschitz trên các khoảng bị chặn.

1. Cho $A = \{ \rho < |x| < R \}$, và cho $u$ thuộc lớp $C^2$ trên $\bar A$ với $-\Delta u = f(u)$ và $u > 0$ trong $A$, và $u = 0$ khi $|x| = R$. Không có giả thiết nào khi $|x| = \rho$. Hãy chứng tỏ rằng đạo hàm theo bán kính của $u$ âm với $\frac{\rho + R}2 \le |x| < R$. Nghiệm trong @fig:emx-annulus (b) có giá trị lớn nhất ở đâu?
2. Cho $f(r, s)$ liên tục, giảm theo $r$ theo nghĩa rộng, và Lipschitz theo $s$ với cùng một hằng số cho mọi $r \in [0, R]$ và $s$ trong một khoảng bị chặn. Hãy chứng minh @thm:emx-moving-planes cho $-\Delta u = f(|x|, u)$.
:::

::: exercise exr:emx-sliding {level=4 source=berestyckinirenberg1991}
Berestycki và Nirenberg cũng trượt một hàm thay cho việc phản xạ nó. Cho $\omega \subset \mathbb{R}^{n-1}$ bị chặn, mở và liên thông, và $U = (-a, a) \times \omega$. Cho $f$ là Lipschitz trên $[-1, 1]$. Cho $u$ và $v$ thuộc lớp $C^2$ trên $\bar U$ với $-\Delta u = f(u)$, $-\Delta v = f(v)$ và $-1 < u, v < 1$ trong $U$. Giả sử chúng có cùng các giá trị biên: $-1$ khi $x_1 = -a$, $1$ khi $x_1 = a$, và trên $(-a, a) \times \partial \omega$ là một hàm tăng theo $x_1$ theo nghĩa rộng.

1. Với $0 < \tau < 2a$ đặt $w_\tau(x) = u(x + \tau e_1) - v(x)$ trên $(-a, a - \tau) \times \omega$. Hãy chứng tỏ rằng $w_\tau \ge 0$ với mọi $\tau$. Hãy bắt đầu với $\tau$ gần $2a$.
2. Hãy kết luận rằng $u = v$, và $u(x_1, y)$ tăng ngặt theo $x_1$.
:::

::: exercise exr:emx-first-mu {level=2 compute=true}
Hãy chạy phép lặp đơn điệu cho $-\Delta u = \mu u (1 - u)$ từ nghiệm trên $1$ với $K = \mu$, trên khoảng $(0, 1)$ và trên hình vuông đơn vị. Với $\mu$ nhỏ, các hàm lặp tiến tới $0$. Hãy tìm bằng phương pháp chia đôi $\mu$ đầu tiên mà với nó điều này không xảy ra. Hãy dùng `FirstMu` của `examples/N11/maximum`. Hãy so sánh với $\lambda_1$ của miền và của lưới. Chương trình dừng khi giá trị lớn nhất nhỏ hơn $0.001$. Điều này làm thay đổi câu trả lời bao nhiêu?
:::

::: exercise exr:emx-lean-maximum {level=2 lean=true}
Hãy chứng minh trong Lean: nếu $u$ thuộc lớp $C^2$ trên $(0, 1)$ với $-u'' < 0$ ở đó, thì $u$ không có cực đại địa phương trong $(0, 1)$. Hãy dùng tiêu chuẩn đạo hàm cấp hai của Mathlib cho một *cực tiểu* địa phương.
:::

## Thảo luận

- Những chứng minh nào của chương này xét một điểm, và những chứng minh nào xét một tập có độ đo dương? Mỗi loại cần những tính chất nào của $u$?
- "Bài toán có tính đối xứng, nên nghiệm có tính đối xứng." Hãy cho một ví dụ mà điều này sai, và nói @thm:emx-moving-planes bổ sung điều gì.
- Dự án: phủ một hình vuông bằng các điểm lưới và cố định các giá trị ở biên. Hãy thay mỗi giá trị bên trong bằng trung bình của bốn điểm kề nó, lặp đi lặp lại, bằng tay hoặc trong một bảng tính. Hãy bắt đầu một lần từ phía dưới và một lần từ phía trên. Khi nào thì hai bảng khớp nhau tới hai chữ số?
