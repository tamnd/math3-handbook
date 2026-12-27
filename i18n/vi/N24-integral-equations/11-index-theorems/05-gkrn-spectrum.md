---
title: "Phổ"
source: content/N24-integral-equations/11-index-theorems/05-gkrn-spectrum.md
source_hash: "189373a5"
translator: agent
reviewed_by: ""
---

Định lý chỉ số tìm được mọi $\lambda$ mà $T(a) - \lambda$ là một toán tử Fredholm. Để tìm phổ, ta còn phải biết khi nào $T(a) - \lambda$ khả nghịch. Hạt nhân của một toán tử tổng quát có chỉ số 0 có thể khác $\{0\}$. Một bổ đề của Lewis Coburn loại trừ điều này cho các toán tử Toeplitz.

## Một trong hai hạt nhân bằng 0

::: lemma lem:gkrn-coburn (Bổ đề Coburn) {lean="none: dựa trên thm:tplz-log-integrable"}
Cho $a \in L^\infty(\mathbb{T})$ và $a \ne 0$. Khi đó $\ker T(a) = \{0\}$ hoặc $\ker T(a)^* = \{0\}$.
:::

::: proof
Cho $f \in \ker T(a)$ và $g \in \ker T(a)^* = \ker T(\overline{a})$, và giả sử $f \ne 0$ và $g \ne 0$. Ta chỉ ra rằng $a = 0$. Hàm $\varphi = a f \overline{g}$ thuộc $L^1(\mathbb{T})$.

Từ $P(af) = 0$, ta biết rằng $af$ chỉ có các hệ số với chỉ số âm. Vậy $\overline{af} = z u$ với $u \in H^2$, và $\overline{\varphi} = (zu) \, g$ là tích của hai hàm trong $H^2$. Theo @lem:tplz-products, hệ số có chỉ số 0 của hàm này là $(zu)(0) \, g(0) = 0$, và các hệ số có chỉ số âm bằng 0. Vậy $\varphi$ có $\varphi_n = 0$ với mọi $n \ge 0$.

Từ $P(\overline{a} g) = 0$, ta cũng được $\overline{\overline{a} g} = a \overline{g} = z v$ với $v \in H^2$. Vậy $\varphi = f \cdot zv$ có $\varphi_n = 0$ với mọi $n \le 0$.

Do đó mọi hệ số Fourier của $\varphi$ đều bằng 0, và $\varphi = 0$ hầu khắp nơi (@thm:fser-uniqueness). Theo @thm:tplz-log-integrable, $f$ và $g$ khác 0 hầu khắp nơi. Vậy $a = 0$ hầu khắp nơi.
:::

Kết quả này là **bổ đề Coburn**. Ký hiệu không cần liên tục. Chứng minh dùng hai vectơ của hai hạt nhân cho hai nửa các hệ số của $a f \overline g$. Nhờ $f$ mà một nửa bằng 0, và nhờ $g$ mà nửa kia bằng 0.

Vậy một toán tử Toeplitz mà là toán tử Fredholm chỉ có nhiều nhất một trong hai trở ngại. Hoặc nó là đơn ánh, hoặc ảnh của nó là cả không gian. Khi đó chỉ số của nó cho cả hai số chiều:
$$ \dim \ker T(a) = \max(\operatorname{ind} T(a), 0) , \qquad \operatorname{codim} \operatorname{ran} T(a) = \max(-\operatorname{ind} T(a), 0) . $$ {#eq:gkrn-both-dimensions}

## Phổ ứng với một ký hiệu liên tục

::: theorem thm:gkrn-spectrum (Phổ của một toán tử Toeplitz) {lean="none: dựa trên thm:gkrn-gohberg-krein"}
Cho $a \in C(\mathbb{T})$.

1. Toán tử $T(a)$ khả nghịch khi và chỉ khi $a$ không có không điểm trên $\mathbb{T}$ và $\operatorname{wind} a = 0$.
2. Phổ của $T(a)$ là
$$ \sigma(T(a)) = a(\mathbb{T}) \, \cup \, \{ \lambda \in \mathbb{C} \setminus a(\mathbb{T}) : \operatorname{wind}(a - \lambda) \ne 0 \} . $$ {#eq:gkrn-spectrum}
3. Cho $\lambda \notin a(\mathbb{T})$ và $\kappa = \operatorname{wind}(a - \lambda)$. Nếu $\kappa < 0$, thì $\lambda$ là một trị riêng của $T(a)$ với $|\kappa|$ vectơ riêng độc lập, và $T(a) - \lambda$ là toàn ánh. Nếu $\kappa > 0$, thì $T(a) - \lambda$ là đơn ánh, và ảnh của nó đóng, có đối chiều $\kappa$.
:::

::: proof
1. Nếu $T(a)$ khả nghịch, thì nó là một toán tử Fredholm có chỉ số 0. Theo @thm:gkrn-gohberg-krein, $a$ không có không điểm, và $\operatorname{wind} a = 0$. Ngược lại, giả sử $a$ có các tính chất này. Khi đó $T(a)$ là một toán tử Fredholm có chỉ số 0, và theo @eq:gkrn-both-dimensions, nó là đơn ánh và toàn ánh. Một toán tử bị chặn và song ánh có nghịch đảo bị chặn (@thm:omap-bounded-inverse).

2. Đây là phần 1 cho ký hiệu $a - \lambda$, vì $T(a) - \lambda = T(a - \lambda)$.

3. Chỉ số của $T(a - \lambda)$ là $-\kappa$. Ta dùng @eq:gkrn-both-dimensions, và dùng @lem:fred-closed-range cho ảnh.
:::

Phổ là đường cong cùng với các lỗ của nó được lấp đầy, trừ các lỗ mang số 0. Kết quả này làm cho @thm:tplz-hartman-wintner chính xác hơn với các ký hiệu liên tục: phổ chứa đường cong và là tập con của bao lồi của đường cong, và bây giờ ta biết những điểm nào ở giữa hai tập ấy thuộc phổ. Với một ký hiệu thực, đường cong là một đoạn được đi qua đi lại. Không có điểm nào có số vòng quấn khác 0, và ta lại được @cor:tplz-real-symbol cho các ký hiệu liên tục. Với một ký hiệu thuộc $H^\infty$, các số này không bao giờ âm, và các điểm của những lỗ được lấp đầy là các giá trị $a(z)$ với $|z| < 1$ không nằm trên đường cong.

::: example ex:gkrn-ellipse (Một elip cùng với phía trong của nó)
Cho $a(z) = z + \frac{1}{4z}$. Tại $z = e^{i\theta}$, ta có
$$ a(e^{i\theta}) = \tfrac54 \cos\theta + \tfrac34 \, i \sin\theta . $$ {#eq:gkrn-ellipse}
Đường cong là một elip có các bán trục $\frac54$ và $\frac34$ và các tiêu điểm $\pm 1$. Nó quay một vòng quanh mỗi điểm phía trong theo chiều dương. Vậy $\sigma(T(a))$ là elip cùng với phía trong của nó. Với $\lambda$ ở phía trong, $T(a) - \lambda$ là đơn ánh và có một điều kiện. Toán tử liên hợp có ký hiệu $\frac1z + \frac z4$, và $\overline{\lambda}$ là một trị riêng của toán tử này.

Các ma trận hữu hạn $T_n(a)$ có số 1 ở phía dưới đường chéo và số $\frac14$ ở phía trên. Với $\Delta = \operatorname{diag}(1, 2, 4, \dots, 2^{n-1})$, ma trận $\Delta^{-1} \, T_n(a) \, \Delta$ có số $\frac12$ ở cả hai chỗ. Vậy $T_n(a)$ có các trị riêng của ma trận đối xứng với số $\frac12$ ở hai đường chéo bên cạnh. Các trị riêng này là
$$ \lambda_j = \cos \frac{j\pi}{n+1} , \qquad j = 1, \dots, n , $$ {#eq:gkrn-ellipse-eigenvalues}
và ma trận đối xứng ấy có các vectơ riêng $\big( \sin \frac{jl\pi}{n+1} \big)_{l = 1}^n$. Mọi trị riêng của mọi ma trận hữu hạn đều nằm trên đoạn thẳng từ $-1$ đến $1$ nối hai tiêu điểm. Còn phổ của $T(a)$ là một miền có diện tích (@fig:gkrn-spectrum, bên trái).
:::

::: figure fig:gkrn-spectrum {fig=n24-gkrn-spectrum width=0.95}
Phổ của $T(a)$ là đường cong cùng với các miền được tô màu. Các dấu chấm là 40 trị riêng của $T_{40}(a)$. Bên trái: $a(z) = z + \frac{1}{4z}$. Bên phải: $a(z) = z^2 + \frac{1}{2z}$. Các con số là các số vòng quấn của $a - \lambda$.
:::

## Các điểm còn lại ở đâu?

Các ma trận $T_n(a)$ là các góc của $T(a)$, và $T_n(a) P_n f \to T(a) f$ với mỗi $f$, trong đó $P_n$ giữ lại $n$ hệ số đầu của $f$ và thay các hệ số khác bằng 0. Mặc dù vậy, các trị riêng của chúng không đến gần phần lớn các điểm của phổ. Trong @ex:gkrn-ellipse, số $\lambda = \frac i2$ thuộc phổ của $T(a)$, còn các ma trận $T_n(a) - \lambda$ đều khả nghịch. Khi $n$ tăng, phải có một đại lượng trở nên xấu đi, và đó là độ lớn của các ma trận nghịch đảo.

| $\lVert (T_n(a) - \lambda)^{-1} \rVert$ | $n = 10$ | $n = 20$ | $n = 40$ |
| --- | --- | --- | --- |
| $\lambda = \frac i2$, ở trong elip | 21.37 | 183.8 | 12749 |
| $\lambda = i$, ở ngoài | 2.703 | 3.366 | 3.764 |
| $\lambda = \frac32 i$, ở ngoài | 1.206 | 1.289 | 1.320 |

Bảng này được tính bằng hàm `InverseNorm` của `examples/N24/index`. Ở trong elip, chuẩn tăng 69.4 lần từ $n = 20$ đến $n = 40$. Lý do là một vectơ của hạt nhân. Các không điểm của $a - \frac i2$ là $\frac{1 \pm \sqrt5}{4} i$, với môđun 0.809 và 0.309. Hạt nhân của toán tử liên hợp chứa một vectơ thuộc $H^2$ có các hệ số giảm như $0.809^j$. Lấy $n$ hệ số đầu tiên của nó, ta được một vectơ $x$ với $\lVert (T_n(a) - \lambda)^* x \rVert$ có cấp $0.809^n$. Vậy chuẩn của ma trận nghịch đảo tăng ít nhất như $1.236^n$, và $1.236^{20} = 69.3$.

::: pitfall pit:gkrn-finite-spectrum (Trị riêng của các góc)
Để tính phổ của một toán tử, tính các trị riêng của những góc lớn của ma trận là chưa đủ. Với các toán tử Toeplitz tự liên hợp, cách này dùng được (@sec:tplz-eigenvalues), nhưng với ký hiệu $z + \frac{1}{4z}$, nó tìm được một đoạn thẳng thay cho một miền. Các số $\lambda$ có $\lVert (T_n(a) - \lambda)^{-1} \rVert$ lớn cho ta thấy miền này. Chúng tạo thành *giả phổ* của ma trận.
:::

Với các ký hiệu có chỉ số 0, tình hình rất tốt. Nếu $a$ liên tục và $T(a)$ khả nghịch, thì các ma trận $T_n(a)$ khả nghịch với $n$ đủ lớn, và chuẩn của các nghịch đảo vẫn bị chặn (@exr:gkrn-finite-section). Đây là phương pháp cắt hữu hạn của @sec:whop-finite-section cho các toán tử Toeplitz.

::: check chk:gkrn-spectrum
1. Tìm phổ của $T(z + z^{-1})$ và của $T(2z)$.
2. Đường cong của một ký hiệu có hình số tám. Một vòng được đi theo chiều dương và vòng kia được đi theo chiều âm. Phổ của $T(a)$ là gì, và các trị riêng của toán tử này ở đâu?
3. Cho $a \in C(\mathbb{T})$, và giả sử hạt nhân của $T(a)$ có hai vectơ độc lập. Bạn nói được gì về ảnh của $T(a)$ nếu $a$ không có không điểm trên $\mathbb{T}$?
:::
