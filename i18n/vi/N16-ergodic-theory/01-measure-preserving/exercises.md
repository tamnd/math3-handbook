---
title: "Bài tập"
source: content/N16-ergodic-theory/01-measure-preserving/exercises.md
source_hash: "eb565df0"
translator: agent
reviewed_by: ""
---

::: exercise exr:mps-square {level=1}
Ánh xạ $Tx = x^2$ có bảo toàn độ đo Lebesgue trên $[0, 1]$ không? Tìm hai độ đo xác suất trên $[0, 1]$ mà nó bảo toàn.
:::

::: exercise exr:mps-tent {level=1}
Chứng minh rằng ánh xạ lều $x \mapsto 1 - \lvert 1 - 2x \rvert$ trên $[0, 1]$ bảo toàn $m$.
:::

::: exercise exr:mps-words {level=1}
Tính độ đo của mọi tập trụ có độ dài $2$ của phép dịch Markov trong @ex:mps-markov. Vì sao $01$ và $10$ có cùng độ đo?
:::

::: exercise exr:mps-kernel {level=1}
Có bao nhiêu điểm của $\mathbb{T}^2$ đi tới $0$ qua ánh xạ của xuyến cho bởi ma trận với các hàng $(3, 1)$ và $(1, 1)$? Tìm các điểm đó.
:::

::: exercise exr:mps-increase {level=2}
Cho $T$ bảo toàn độ đo xác suất $\mu$, và cho $f : X \to \mathbb{R}$ đo được với $f \circ T \ge f$ hầu khắp nơi. Chứng minh rằng $f \circ T = f$ hầu khắp nơi. Hàm $f$ không nhất thiết khả tích.
:::

::: exercise exr:mps-factor-ergodic {level=2}
Chứng minh rằng một nhân tử của một hệ ergodic là ergodic. Một mở rộng của một hệ ergodic có ergodic không?
:::

::: exercise exr:mps-square-not-ergodic {level=2}
Tìm một hệ ergodic $(X, \mathcal{B}, \mu, T)$ sao cho $T^2$ không ergodic.
:::

::: exercise exr:mps-boole {level=2}
Đặt $Tx = x - \frac1x$ với số thực $x \ne 0$, và $T0 = 0$. Chứng minh rằng mỗi $y$ có hai nghịch ảnh $x, x' \neq 0$ với $x + x' = y$. Suy ra rằng $T$ bảo toàn độ đo Lebesgue trên $\mathbb{R}$.
:::

::: exercise exr:mps-translation {level=2}
Chứng minh rằng phép tịnh tiến của $\mathbb{T}^2$ theo $(\alpha_1, \alpha_2)$ là ergodic khi và chỉ khi $1, \alpha_1, \alpha_2$ độc lập tuyến tính trên $\mathbb{Q}$.
:::

::: exercise exr:mps-det-preimages {level=3}
Cho $A$ là một ma trận nguyên cỡ $d \times d$ với $\det A \ne 0$. Chứng minh rằng ánh xạ của xuyến cho bởi ma trận này nhận mỗi giá trị đúng $\lvert \det A \rvert$ lần.
:::

::: exercise exr:mps-interval-exchange {level=3}
Hãy cắt $[0, 1)$ thành ba khoảng có độ dài $a, b, c > 0$, theo thứ tự này từ trái sang, rồi đặt chúng lại theo một thứ tự khác bằng các phép tịnh tiến. Chứng minh rằng ánh xạ này bảo toàn $m$. Tìm một thứ tự khác với thứ tự cũ mà với nó ánh xạ không ergodic, ngay cả khi $a, b, c$ độc lập tuyến tính trên $\mathbb{Q}$.
:::

::: exercise exr:mps-extension-ergodic {level=3}
Chứng minh rằng mở rộng tự nhiên của một hệ chuẩn là ergodic khi và chỉ khi hệ đó là ergodic.
:::

::: exercise exr:mps-baker {level=3}
Chứng minh @prop:mps-baker.
:::

::: exercise exr:mps-piecewise-linear {level=3}
Cho $0 = t_0 < t_1 < \dots < t_n = 1$ và $I_i = (t_{i-1}, t_i)$. Trên mỗi $I_i$ cho $T$ là tuyến tính với hệ số góc $s_i \ne 0$, và cho $T$ biến $I_i$ lên hợp của một số khoảng trong các khoảng này, sai khác hữu hạn điểm. Chứng minh rằng $T$ bảo toàn một độ đo xác suất có mật độ là hằng trên mỗi $I_i$.
:::

::: exercise exr:mps-boole-ergodic {level=4 source=adlerweiss1973}
Cho $T$ là ánh xạ Boole của @exr:mps-boole. Chứng minh rằng một tập Borel $A \subseteq \mathbb{R}$ với $T^{-1}A = A$ thỏa mãn $m(A) = 0$ hoặc $m(\mathbb{R} \setminus A) = 0$. Gợi ý: với $z = x + iy$ mà $y > 0$ gọi $\omega_z$ là độ đo xác suất trên $\mathbb{R}$ có mật độ $\frac1\pi \cdot \frac{y}{(x - t)^2 + y^2}$. Chứng minh rằng $T_*\omega_z = \omega_{Tz}$ với $Tz = z - \frac1z$.
:::

::: exercise exr:mps-ulam-converges {level=4 source=li1976}
Cho $0 = t_0 < \dots < t_r = 1$, và cho $T$ là một ánh xạ của $[0, 1]$ thuộc lớp $C^2$ trên mỗi $[t_{i-1}, t_i]$, sau khi đổi các giá trị của nó tại các đầu mút, với $\lvert T' \rvert \ge \lambda > 2$. Giả sử trong các độ đo xác suất có mật độ, $T$ bảo toàn đúng một độ đo, và mật độ của nó là $\rho$. Cho $\rho_n \ge 0$ là một mật độ là hằng trên $n$ ô của phương pháp Ulam và không thay đổi sau một bước của phương pháp. Chứng minh rằng $\rho_n$ tồn tại và rằng $\lVert \rho_n - \rho \rVert_1 \to 0$.
:::

::: exercise exr:mps-beta {level=2 compute=true}
Tính mật độ bất biến của $x \mapsto \beta x \bmod 1$ với $\beta = 1.5$, $1.8$ và $\pi$ bằng phương pháp Ulam với $1024$ ô. So sánh mật độ này với biểu đồ tần suất của một quỹ đạo gồm $10^6$ điểm. Mật độ có những giá trị nào ở gần $0$ và ở gần $1$?
:::

::: exercise exr:mps-lean {level=2 lean=true}
Cho $T$ bảo toàn độ đo $\mu$. Hãy chứng minh trong Lean với Mathlib rằng $\mu(T^{-n}A) = \mu(A)$ với mọi $n$ và mọi $A$ đo được.
:::

## Cùng trao đổi

Một người bạn tính các quỹ đạo của ánh xạ nhân đôi trong số dấu phẩy động và nói rằng mọi quỹ đạo đều kết thúc tại $0$. Chương trình cho thấy điều gì, và nó không cho thấy điều gì? Một máy tính có hữu hạn bit có thể trả lời những câu hỏi nào về ánh xạ?
