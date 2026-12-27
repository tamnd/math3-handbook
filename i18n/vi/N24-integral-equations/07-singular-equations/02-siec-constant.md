---
title: "Hệ số hằng trên một đường cong kín"
source: content/N24-integral-equations/07-singular-equations/02-siec-constant.md
source_hash: "0c2e6811"
translator: agent
reviewed_by: ""
---

Cho $\Gamma$ là một đường cong kín thuộc lớp $C^2$ như trong Chương 6, với miền trong $D$ ở bên trái. Gọi $S$ là toán tử Cauchy kỳ dị,
$$ (S\varphi)(t) = \frac{1}{\pi i} \operatorname{PV} \int_\Gamma \frac{\varphi(\tau)}{\tau - t} \, d\tau . $$
Cho $a$, $b$ và $f$ là các hàm trên $\Gamma$, và cho $k(t, \tau)$ là một nhân kỳ dị yếu. Một **phương trình tích phân kỳ dị** (singular integral equation) là một phương trình với hàm ẩn $\varphi$, có dạng
$$ a(t) \, \varphi(t) + b(t) \, (S\varphi)(t) + \int_\Gamma k(t, \tau) \, \varphi(\tau) \, d\tau = f(t) . $$ {#eq:siec-equation}
Trong mục này, $a$ và $b$ là các số, và $k = 0$.

## Vì sao các hằng số quyết định

Theo @thm:plem-boundary-values, mỗi mật độ có hai phần. Với các phép chiếu $P_+ = \frac12 (I + S)$ và $P_- = \frac12 (I - S)$, ta có $\varphi = P_+\varphi + P_-\varphi$, và $P_+ \varphi$ và $-P_-\varphi$ là các giới hạn của tích phân Cauchy $C\varphi$ từ phía trong và từ phía ngoài. Trên phần thứ nhất, $S$ là phép nhân với 1, và trên phần thứ hai, $S$ là phép nhân với $-1$. Vậy
$$ a\varphi + bS\varphi = (a + b) P_+\varphi + (a - b) P_-\varphi . $$ {#eq:siec-split}
Phương trình nhân một phần với $a + b$ và phần kia với $a - b$. Nếu cả hai số này đều khác 0, thì ta có thể chia.

::: theorem thm:siec-constant (Hệ số hằng) {lean="none: toán tử S không có trong thư viện; phần đại số của chứng minh là exr:siec-algebra-lean"}
Cho $X$ là $C^\alpha(\Gamma)$ với $0 < \alpha < 1$, hoặc $L^2(\Gamma)$, và cho $a, b \in \mathbb{C}$.

1. Nếu $a^2 \ne b^2$, thì với mỗi $f \in X$, phương trình $a\varphi + bS\varphi = f$ có đúng một nghiệm trong $X$, đó là
$$ \varphi = \frac{af - bSf}{a^2 - b^2} . $$ {#eq:siec-constant-solution}
2. Cho $a = b \ne 0$. Phương trình có nghiệm trong $X$ khi và chỉ khi $Sf = f$. Khi đó các nghiệm là $\varphi = \frac{1}{2a} f + \psi$ với mọi $\psi \in X$ thỏa mãn $S\psi = -\psi$.
3. Cho $a = -b \ne 0$. Phương trình có nghiệm trong $X$ khi và chỉ khi $Sf = -f$. Khi đó các nghiệm là $\varphi = \frac{1}{2a} f + \psi$ với mọi $\psi \in X$ thỏa mãn $S\psi = \psi$.

Trong các phần 2 và 3, phương trình thuần nhất có không gian nghiệm vô hạn chiều, và các vế phải phải thỏa mãn vô hạn điều kiện tuyến tính độc lập.
:::

::: proof
Toán tử $S$ biến $X$ vào $X$, bị chặn, và $S^2 = I$. Với $C^\alpha(\Gamma)$, các tính chất này là nội dung của @thm:plem-privalov và @thm:plem-boundary-values, còn với $L^2(\Gamma)$, đó là phần 1 của @thm:plem-l2.

*Phần 1.* Các số giao hoán với $S$, nên
$$ (aI - bS)(aI + bS) = (aI + bS)(aI - bS) = a^2 I - b^2 S^2 = (a^2 - b^2) I . $$ {#eq:siec-product}
Nếu $a\varphi + bS\varphi = f$, thì ta áp dụng $aI - bS$ và được @eq:siec-constant-solution. Ngược lại, tích thứ hai cho thấy $\varphi$ này là một nghiệm.

*Các phần 2 và 3.* Cho $a = b \neq 0$. Phương trình nói rằng $2a P_+\varphi = f$. Nếu phương trình có nghiệm, thì $f$ thuộc ảnh của $P_+$, nên $Sf = f$. Nếu $Sf = f$, thì $P_+ f = f$, và $\varphi = \frac{1}{2a} f$ là một nghiệm. Các nghiệm còn lại sai khác nghiệm này một phần tử của hạt nhân của $P_+$, tức là một $\psi$ với $S\psi = -\psi$. Với $a = -b$, ta đổi chỗ $P_+$ và $P_-$.

*Các số chiều.* Cho $z_0 \in D$. Các hàm $\tau^n$, $n \ge 0$, thỏa mãn $S\varphi = \varphi$, vì đó là giá trị biên của các hàm chỉnh hình trong $D$. Các hàm $(\tau - z_0)^{-n}$, $n \ge 1$, thỏa mãn $S\varphi = -\varphi$, vì chúng chỉnh hình ở miền ngoài với giới hạn 0 tại $\infty$. Cả hai họ đều độc lập tuyến tính. Vậy ảnh của $P_+$ và ảnh của $P_-$ đều vô hạn chiều. Trong phần 2, hạt nhân là ảnh của $P_-$. Điều kiện đối với $f$ là $P_-f = 0$, và không gian thương của $X$ theo ảnh của $P_+$ đẳng cấu với ảnh của $P_-$. Phần 3 cũng như vậy, với các dấu đổi chỗ cho nhau.
:::

Nếu $a^2 = b^2$, thì cả sự tồn tại lẫn tính duy nhất đều sai, và sai theo vô hạn chiều. Nếu $a^2 \ne b^2$, thì $aI + bS$ có một nghịch đảo bị chặn có cùng dạng. Khác với phương trình Fredholm $\varphi - \lambda K\varphi = f$, ở đây không có dãy các giá trị ngoại lệ: phổ của $S$ chỉ có hai điểm 1 và $-1$, và mỗi điểm là một trị riêng có bội vô hạn.

::: example ex:siec-constant (Hệ số hai và một)
Giả sử 0 nằm bên trong $\Gamma$. Ta giải
$$ 2\varphi + S\varphi = \tau^2 + \frac1\tau . $$
Ở đây $\tau^2$ là một giá trị biên từ phía trong, và $\frac1\tau$ là một giá trị biên từ phía ngoài, với giới hạn 0 tại $\infty$. Vậy $a + b = 3$ tác động lên số hạng thứ nhất và $a - b = 1$ tác động lên số hạng thứ hai:
$$ \varphi(\tau) = \frac{\tau^2}{3} + \frac1\tau . $$
Công thức @eq:siec-constant-solution cho cùng kết quả: $\frac13 \big( 2\tau^2 + \frac2\tau - \tau^2 + \frac1\tau \big)$. Nghiệm này là như nhau với mỗi đường cong bao quanh 0.
:::

::: example ex:siec-two-signs (Hệ số thực và hệ số ảo)
Với $a = 1$ và $b = i$, ta có $a^2 - b^2 = 2$, nên $\varphi + iS\varphi = f$ có nghiệm $\varphi = \frac12 (f - iSf)$. Nếu $a$ là số thực và $b \ne 0$ là số thuần ảo, thì $a^2 - b^2 = a^2 + |b|^2 > 0$, và phương trình luôn có đúng một nghiệm với mỗi vế phải. Trên đường thẳng thực, ta cũng có $S^2 = I$ (@prop:plem-line), và cũng công thức ấy đúng. Ở đó, phương trình $a\varphi(x) + \frac{c}{\pi} \operatorname{PV} \int_{\mathbb{R}} \frac{\varphi(t)}{t - x} \, dt = f(x)$ với các số thực $a$ và $c \neq 0$ thuộc trường hợp này, vì $\frac1\pi = \frac{i}{\pi i}$. Trên một khoảng, $S^2$ không phải là $I$, và Mục 7.5 cần một phương pháp khác.
:::

## Nhân Hilbert

Trên đường tròn đơn vị, ta có thể viết phương trình bằng các hàm thực của tham số. Với $f \in L^2(-\pi, \pi)$, gọi $Mf = \frac{1}{2\pi} \int_{-\pi}^\pi f(\sigma) \, d\sigma$ là trung bình của $f$, và đặt
$$ \mathcal{H}f = i(S - M)f , \qquad (\mathcal{H}f)(s) = \frac{1}{2\pi} \operatorname{PV} \int_{-\pi}^\pi f(\sigma) \cot \frac{\sigma - s}{2} \, d\sigma . $$ {#eq:siec-hilbert-kernel}
Công thức thứ hai là @eq:plem-circle-kernel, và công thức này đúng với các hàm $f$ thuộc lớp $C^\alpha$ có chu kỳ $2\pi$. Từ @eq:plem-circle, ta được
$$ \mathcal{H}e^{ins} = i \operatorname{sgn}(n) \, e^{ins} , \qquad \mathcal{H} \cos ns = -\sin ns , \qquad \mathcal{H} \sin ns = \cos ns \quad (n \ge 1) , \qquad \mathcal{H}1 = 0 . $$ {#eq:siec-hilbert-fourier}
Vậy $\mathcal{H}$ là một toán tử bị chặn trên $L^2(-\pi, \pi)$, và $\mathcal{H}^2 = -(I - M)$.

::: example ex:siec-hilbert-equation (Phương trình loại một)
Ta giải $\mathcal{H}\varphi = f$ trong $L^2(-\pi, \pi)$. Trung bình của $\mathcal{H}\varphi$ luôn bằng 0, nên
$$ \int_{-\pi}^\pi f(\sigma) \, d\sigma = 0 $$ {#eq:siec-mean-condition}
là một điều kiện cần. Nếu điều kiện này đúng, thì $\mathcal{H}(-\mathcal{H}f) = f - Mf = f$, nên $-\mathcal{H}f$ là một nghiệm. Nếu $\mathcal{H}\psi = 0$, thì $\psi = M\psi$ là hằng số. Vậy các nghiệm là
$$ \varphi(s) = c - \frac{1}{2\pi} \operatorname{PV} \int_{-\pi}^\pi f(\sigma) \cot \frac{\sigma - s}{2} \, d\sigma , \qquad c \in \mathbb{C} , $$ {#eq:siec-hilbert-inverse}
trong đó với các hàm Hölder $f$, tích phân này là tích phân của @eq:siec-hilbert-kernel, và trong trường hợp tổng quát, nó là ký hiệu của $\mathcal{H}f$. Có một điều kiện đối với $f$, và có một hằng số tự do. Kết quả này trông giống định lý luân phiên Fredholm với một hạt nhân có số chiều 1. Nhưng nhân ở đây là kỳ dị, và ta sẽ thấy rằng trên các đường cong khác và với các hệ số khác, hai số này không nhất thiết bằng nhau.
:::

::: pitfall pit:siec-first-kind (Loại một mà vẫn đặt chỉnh)
Phương trình $S\varphi = f$ không có số hạng $a\varphi$ ở ngoài tích phân, nên đây là một phương trình loại một. Với một toán tử compact, một phương trình như thế đặt không chỉnh: các sai số nhỏ của $f$ có thể làm $\varphi$ thay đổi nhiều tùy ý. Với $S$, điều này sai. Nghiệm là $\varphi = Sf$, và $S$ bị chặn. Ở đây, tính kỳ dị mạnh của nhân làm công việc mà số hạng $a\varphi$ làm trong một phương trình loại hai.
:::

::: check chk:siec-constant
1. Với những số $a$ nào thì $a\varphi + S\varphi = f$ có đúng một nghiệm trong $L^2(\Gamma)$ với mỗi $f$?
2. Giải $\varphi + iS\varphi = \tau$, trong đó 0 nằm bên trong $\Gamma$.
3. Vì sao toán tử $aI + bS$ với $a^2 \ne b^2$ và $b \neq 0$ không có dạng “một số nhân với $I$ cộng với một toán tử compact”?
:::
