---
title: "Một hàm điều hòa từ các giá trị trên biên"
source: content/N24-integral-equations/05-boundary-integral-equations/01-layr-opening.md
source_hash: "a2b83fca"
translator: agent
reviewed_by: ""
---

Gọi $\Omega$ là miền bên trong elip $\Gamma$ gồm các điểm $\gamma(t) = (2 \cos t, \sin t)$. Trên $\Gamma$ có một hàm $f$ cho trước, chẳng hạn
$$ f(x) = e^{x_1} \cos x_2 , \qquad x = (x_1, x_2) \in \Gamma . $$
Ta tìm hàm $u$ liên tục trên $\Omega \cup \Gamma$, điều hòa trong $\Omega$ và bằng $f$ trên $\Gamma$. Trong ví dụ này ta biết câu trả lời: $e^{x_1} \cos x_2$ là phần thực của $e^{x_1 + i x_2}$, nên hàm này điều hòa trên cả mặt phẳng, và đó chính là $u$. Ta làm như thể không biết điều này, và chỉ dùng công thức để đo sai số.

**Ý tưởng.** Với một điểm $y$ cố định, hàm $\log |x - y|$ điều hòa theo $x \neq y$. Đạo hàm của hàm này đối với $y$, theo một hướng cố định bất kỳ, cũng điều hòa theo $x$. Gọi $n(y)$ là vectơ pháp tuyến đơn vị của $\Gamma$ tại $y$ hướng ra ngoài $\Omega$. Khi đó hàm
$$ \frac{(x - y) \cdot n(y)}{2 \pi |x - y|^2} , \qquad x \neq y , $$ {#eq:layr-opening-kernel}
điều hòa theo $x$, và mỗi tổng của các hàm như vậy với $y$ trên $\Gamma$ cũng điều hòa. Ta lấy tổng trên mọi điểm của $\Gamma$, với một mật độ $\varphi$ mà ta sẽ chọn sau:
$$ u(x) = \int_\Gamma \frac{(x - y) \cdot n(y)}{2 \pi |x - y|^2} \, \varphi(y) \, ds(y) , \qquad x \in \Omega . $$ {#eq:layr-opening-u}
Hàm này điều hòa trong $\Omega$ với mỗi $\varphi$ liên tục. Còn phải chọn $\varphi$ sao cho $u$ có các giá trị $f$ trên biên.

**Phương trình.** Đặt $x = \gamma(t)$ trên $\Gamma$ và $y = \gamma(\tau)$. Với $ds(y) = |\gamma'(\tau)| \, d\tau$, nhân của @eq:layr-opening-u khi đó là
$$ \frac{(\gamma(t) - \gamma(\tau)) \cdot n(\gamma(\tau)) \, |\gamma'(\tau)|}{2 \pi |\gamma(t) - \gamma(\tau)|^2} = - \frac{1}{\pi \, (5 - 3 \cos(t + \tau))} , $$ {#eq:layr-opening-ellipse}
như ta chỉ ra trong @ex:layr-opening. Nhân này không có điểm kỳ dị tại $t = \tau$. Ta có thể nghĩ rằng $u$ tiến tới tích phân với nhân này khi $x$ tiến tới $\gamma(t)$ từ phía trong. Điều này sai: có thêm một số hạng $-\frac12 \varphi$. @sec:layr-double chứng minh điều đó. Vậy điều kiện $u = f$ trên $\Gamma$ là phương trình
$$ - \frac12 \varphi(t) - \int_0^{2\pi} \frac{\varphi(\tau)}{\pi \, (5 - 3 \cos(t + \tau))} \, d\tau = f(t) , \qquad 0 \le t \le 2\pi , $$ {#eq:layr-opening-equation}
trong đó $\varphi(t)$ và $f(t)$ là các giá trị tại $\gamma(t)$. Đây là một phương trình loại hai có nhân trơn.

**Tính bằng số.** Lấy $N$ tham số $t_j = \frac{2\pi j}{N}$ và thay tích phân bằng tổng có các trọng số bằng nhau $\frac{2\pi}{N}$. Quy tắc với các bước bằng nhau này chính là công thức hình thang cho một hàm có chu kỳ $2\pi$. Ta được $N$ phương trình tuyến tính cho $N$ số $\varphi_j \approx \varphi(t_j)$:
$$ - \frac12 \varphi_i - \frac2N \sum_{j=0}^{N-1} \frac{\varphi_j}{5 - 3 \cos(t_i + t_j)} = f(t_i) , \qquad i = 0, \dots, N - 1 . $$ {#eq:layr-opening-system}
Cũng quy tắc ấy, áp dụng vào @eq:layr-opening-u, cho $u(x)$. Bảng sau cho các sai số $|u_N - u|$ tại hai điểm, trong đó $u_N$ là giá trị tính từ $N$ nút.

| $N$ | sai số tại $(.5, .3)$ | sai số tại $(1.9, 0)$ |
| --- | --- | --- |
| 8 | $2.7 \cdot 10^{-3}$ | 7.8 |
| 16 | $2.7 \cdot 10^{-3}$ | 2.2 |
| 32 | $3.8 \cdot 10^{-6}$ | .32 |
| 64 | $1.6 \cdot 10^{-11}$ | $8.5 \cdot 10^{-3}$ |
| 128 | nhỏ hơn $10^{-14}$ | $6.4 \cdot 10^{-6}$ |

Tại $(.5, .3)$, nơi $u = 1.5751$, 32 phương trình cho sai số $3.8 \cdot 10^{-6}$. Không có lưới nào ở bên trong elip. Để có nghiệm tại một điểm, ta chỉ cần tính một tổng có $N$ số hạng. Sai số nhỏ với $N = 8$ là ngẫu nhiên: với $N = 8, 10, 12, 14, 16$, các sai số kèm dấu lần lượt là $-.0027$, $-.013$, $.012$, $-.0067$ và $.0027$.

Cột thứ hai xấu hơn nhiều. Điểm $(1.9, 0)$ cách $\Gamma$ một khoảng $.1$, và ở gần điểm này, nhân của @eq:layr-opening-u có một đỉnh nhọn cao và hẹp. Các số $\varphi_j$ vẫn tốt, nhưng tổng cuối cùng không nhìn thấy đỉnh nhọn này. Mục 12.7 khắc phục điều này.

::: example ex:layr-opening (Nhân trên một elip)
Cho $\gamma(t) = (a \cos t, b \sin t)$ với $a \ge b > 0$. Tích của pháp tuyến hướng ra ngoài với $|\gamma'(\tau)|$ là $(b \cos \tau, a \sin \tau)$. Đặt $\delta = \frac{t - \tau}{2}$ và $\sigma = \frac{t + \tau}{2}$. Các công thức cho hiệu của hai cosin và của hai sin cho
$$ \gamma(t) - \gamma(\tau) = 2 \sin \delta \, (- a \sin \sigma, \; b \cos \sigma) . $$
Tích vô hướng với pháp tuyến ấy là $2ab \sin \delta \, (\cos \sigma \sin \tau - \sin \sigma \cos \tau) = -2ab \sin \delta \sin(\sigma - \tau) = -2ab \sin^2 \delta$, vì $\sigma - \tau = \delta$. Hơn nữa
$$ |\gamma(t) - \gamma(\tau)|^2 = 4 \sin^2 \delta \, (a^2 \sin^2 \sigma + b^2 \cos^2 \sigma) = 2 \sin^2 \delta \, \big( a^2 + b^2 - (a^2 - b^2) \cos 2\sigma \big) . $$
Thừa số $\sin^2 \delta$ được giản ước, và nhân là
$$ - \frac{ab}{2\pi \, \big( a^2 + b^2 - (a^2 - b^2) \cos(t + \tau) \big)} . $$ {#eq:layr-ellipse-kernel}
Với $a = 2$ và $b = 1$, đây là @eq:layr-opening-ellipse. Với $a = b$, nhân này là hằng số $-\frac{1}{4\pi}$.
:::

Các mục tiếp theo giải thích số hạng $-\frac12 \varphi$ và chỉ ra rằng phương trình có nghiệm với mỗi $f$ và với mỗi đường cong trơn. Sau đó ta ra bên ngoài đường cong, và lấy thông lượng qua biên làm hàm cho trước.

::: check chk:layr-opening
1. Viết ra hệ @eq:layr-opening-system với $N = 2$ và giải hệ ấy với $f = 1$. Quy tắc cho giá trị nào của $u(0)$?
2. Chỉ ra rằng $\int_0^{2\pi} \frac{d\tau}{5 - 3 \cos(t + \tau)} = \frac\pi2$. Hằng số $\varphi$ nào là nghiệm của @eq:layr-opening-equation với $f = 1$?
3. Giả sử $\Gamma$ là một đường tròn và $y$ cố định. Với những điểm $x$ nào thì nhân @eq:layr-opening-kernel dương?
:::
