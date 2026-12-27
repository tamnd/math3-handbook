---
title: "Ba bài toán nhỏ"
source: content/N24-integral-equations/08-riemann-hilbert/01-rhpr-opening.md
source_hash: "d3f5edd5"
translator: agent
reviewed_by: ""
---

Cho $\Gamma$ là đường tròn đơn vị. Ta tìm một hàm $\Phi$ chỉnh hình với $|z| < 1$ và với $|z| > 1$, liên tục cho đến tận đường tròn ở mỗi phía, và bị chặn ở vô cực. Trên đường tròn, $\Phi^+$ là giới hạn từ phía trong, và $\Phi^-$ là giới hạn từ phía ngoài. Ở phía trong, $\Phi$ có một chuỗi lũy thừa. Ở phía ngoài, hàm này có một chuỗi theo $\frac1z$:
$$ \Phi(z) = \sum_{n \ge 0} a_n z^n \quad (|z| < 1) , \qquad \Phi(z) = \sum_{n \le 0} b_n z^n \quad (|z| > 1) . $$ {#eq:rhpr-two-series}
Vậy $\Phi^+$ có các hệ số Fourier $a_n$ với $n \ge 0$ và 0 với $n < 0$. Các hệ số Fourier của $\Phi^-$ là $b_n$ với $n \le 0$ và 0 với $n > 0$.

::: example ex:rhpr-three (Ba bài toán trên đường tròn)
*Bài toán thứ nhất: $\Phi^+(t) = t \, \Phi^-(t)$.* Ta so sánh các hệ số của $t^n$. Với $n \ge 2$, ta được $a_n = 0$. Với $n = 1$ và $n = 0$, ta được $a_1 = b_0$ và $a_0 = b_{-1}$. Với $n < 0$, ta được $0 = b_{n-1}$. Đặt $c_0 = a_0$ và $c_1 = a_1$, các nghiệm là
$$ \Phi(z) = c_0 + c_1 z \quad \text{ở phía trong} , \qquad \Phi(z) = c_1 + \frac{c_0}{z} \quad \text{ở phía ngoài} . $$ {#eq:rhpr-first}
Có hai hằng số tự do.

*Bài toán thứ hai: $\Phi^+(t) = t^{-1} \, \Phi^-(t)$.* Với $n \ge 0$, ta được $a_n = b_{n+1} = 0$, nên $\Phi = 0$ ở phía trong. Khi đó $\Phi^- = t\Phi^+ = 0$, và $\Phi = 0$ ở cả phía ngoài. Chỉ có 0 là nghiệm.

*Bài toán thứ ba: $\Phi^+(t) = t^{-2} \, \Phi^-(t) + g(t)$*, trong đó $g$ là một hàm liên tục Hölder cho trước với các hệ số Fourier $g_n$. Với $n \ge 0$, ta được $a_n = b_{n+2} + g_n = g_n$. Với $n = -1$, ta được $0 = b_1 + g_{-1}$, và vì $b_1 = 0$, đây là điều kiện
$$ g_{-1} = 0 , \qquad \text{tức là} \quad \int_\Gamma g(\tau) \, d\tau = 0 . $$ {#eq:rhpr-one-condition}
Với $n \le -2$, ta được $b_{n+2} = -g_n$. Vậy nếu $g$ thỏa mãn điều kiện này, thì có đúng một nghiệm. Chẳng hạn, $g(t) = 2t + \frac{5}{t^2}$ cho $\Phi(z) = 2z$ ở phía trong và $\Phi(z) = -5$ ở phía ngoài. Với $g(t) = \frac1t$, bài toán không có nghiệm.
:::

Khi $t$ chạy một vòng trên đường tròn, $t$ quay một vòng quanh 0 theo chiều dương, $t^{-1}$ quay một vòng theo chiều ngược lại, và $t^{-2}$ quay hai vòng theo chiều ngược lại. Số hằng số tự do trừ đi số điều kiện là 2 trong bài toán thứ nhất, 0 trong bài toán thứ hai và $-1$ trong bài toán thứ ba.

| Hệ số | Số vòng quanh 0 | Số hằng số tự do | Số điều kiện đối với $g$ | Hiệu |
| --- | --- | --- | --- | --- |
| $t$ | 1 | 2 | 0 | 2 |
| $t^{-1}$ | $-1$ | 0 | 0 | 0 |
| $t^{-2}$ | $-2$ | 0 | 1 | $-1$ |

Ở mỗi hàng, hiệu bằng số vòng cộng 1. Đây không phải là tình cờ, và kết quả này không phụ thuộc vào đường tròn.

## Bài toán

Như trong Chương 6, $\Gamma$ là một đường cong kín thuộc lớp $C^2$ có miền trong $D$ ở bên trái.

::: definition def:rhpr-problem (Bài toán Riemann-Hilbert) {lean="none: thư viện không có giá trị biên trên một đường cong kín"}
Cho $G$ và $g$ là các hàm liên tục trên $\Gamma$, và giả sử $G(t) \ne 0$ với mọi $t$. **Bài toán Riemann-Hilbert** với *hệ số* $G$ và *vế phải* $g$ là bài toán tìm một hàm $\Phi$ có các tính chất sau.

1. Hàm $\Phi$ chỉnh hình trên $\mathbb{C} \setminus \Gamma$.
2. Hạn chế của $\Phi$ trên $D$ có một mở rộng liên tục lên $D \cup \Gamma$, với các giá trị $\Phi^+$ trên $\Gamma$. Ở miền ngoài, $\Phi$ cũng có một mở rộng liên tục đến $\Gamma$, với các giá trị $\Phi^-$.
3. Với mọi $t \in \Gamma$
$$ \Phi^+(t) = G(t) \, \Phi^-(t) + g(t) . $$ {#eq:rhpr-problem}
4. Hàm $\Phi$ *có bậc hữu hạn ở vô cực*: có các số $M$ và $n \ge 0$ sao cho $|\Phi(z)| \le M |z|^n$ với mọi $|z|$ đủ lớn.

Với $g = 0$, bài toán là *thuần nhất*.
:::

Trong chương này, một *nghiệm* luôn có bốn tính chất ấy. Trong nhiều bài toán, người ta đòi hỏi nhiều hơn ở vô cực. Hàm $\Phi$ *bị chặn ở vô cực* nếu tính chất 4 đúng với $n = 0$. Khi đó $\Phi(\frac1w)$ có một điểm kỳ dị bỏ được tại $w = 0$ (@thm:laur-riemann-removable), nên giới hạn $\Phi(\infty)$ tồn tại. Lớp thứ ba gồm các nghiệm có $\Phi(\infty) = 0$. Ba lớp này có số nghiệm khác nhau. Vậy mỗi lần đếm dưới đây đều nói rõ đang đếm trong lớp nào.

Với $G = 1$, đây là bài toán của Chương 6, $\Phi^+ - \Phi^- = g$. Nếu $g \in C^\alpha(\Gamma)$ với $0 < \alpha < 1$, thì tích phân Cauchy $Cg$ là một nghiệm có giới hạn 0 tại $\infty$ (@thm:plem-sokhotski-plemelj). Đó là nghiệm duy nhất có giới hạn này, theo phần 4 của @thm:plem-boundary-values.

Giả thiết $G(t) \ne 0$ với mọi $t$ là điều kiện cốt yếu. @exr:rhpr-zero cho thấy điều gì hỏng tại một không điểm. Tên gọi trong các tài liệu không thống nhất: một số cuốn sách gọi @eq:rhpr-problem là bài toán Riemann hoặc bài toán Hilbert. Trong cuốn sách này, *bài toán Hilbert* là bài toán của @sec:rhpr-hilbert.

::: check chk:rhpr-opening
1. Những nghiệm nào của $\Phi^+ = t\Phi^-$ thỏa mãn $\Phi(\infty) = 0$?
2. Tìm mọi nghiệm của $\Phi^+ = t^{-1}\Phi^-$ sao cho $|\Phi(z)| \le M|z|$ với $|z|$ đủ lớn.
3. Giải $\Phi^+ = t^{-2}\Phi^- + g$ với $g(t) = t^3 - \frac{1}{t^3}$, trong đó $\Phi$ bị chặn ở vô cực.
:::
