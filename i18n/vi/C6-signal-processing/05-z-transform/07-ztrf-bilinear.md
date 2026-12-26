---
title: "Từ mạch điện đến bộ lọc đệ quy"
source: content/C6-signal-processing/05-z-transform/07-ztrf-bilinear.md
source_hash: "65248210"
translator: agent
reviewed_by: ""
---

Mạch điện của Mục 1.8 có bình phương độ lợi $\frac{1}{1 + \Omega^2}$ với $\Omega = 2\pi RC\,\xi$. Hàm này giảm chậm: tại gấp đôi tần số nửa công suất nó vẫn còn $\frac15$. Năm 1930 S. Butterworth tìm một bộ lọc phẳng khi $\Omega < 1$ và nhỏ khi $\Omega > 1$, và ông dùng bình phương độ lợi $\frac{1}{1 + \Omega^{2N}}$. Mục này biến bộ lọc của ông thành một bộ lọc đệ quy.

## Bộ lọc của Butterworth

Trong thời gian liên tục, một bộ lọc ghép từ hữu hạn cuộn dây, tụ điện và điện trở có đáp ứng tần số $G(i\Omega)$, trong đó $G$ là một hàm hữu tỉ của một biến phức $s$. Với mạch gồm một điện trở và một tụ điện, $G(s) = \frac{1}{1 + s}$ khi lấy $RC$ làm đơn vị thời gian (@prop:ltis-rc). Bộ lọc ổn định và nhân quả khi $G$ bị chặn tại $\infty$ và mọi cực điểm của nó nằm trong nửa mặt phẳng $\operatorname{Re} s < 0$, vì một cực điểm $s_k$ cho một đáp ứng $e^{s_k t}$ với $t \ge 0$.

::: definition def:ztrf-butterworth (Bộ lọc Butterworth)
**Bộ lọc Butterworth** bậc $N \ge 1$ với tần số cắt $\Omega_c > 0$ là hàm hữu tỉ $G(s) = \frac{1}{Q(s)}$, trong đó $Q$ là một đa thức thực bậc $N$ với $Q(0) = 1$ và với mọi nghiệm nằm trong $\operatorname{Re} s < 0$, và
$$ |G(i\Omega)|^2 = \frac{1}{1 + (\Omega/\Omega_c)^{2N}} \qquad (\Omega \in \mathbb{R}) . $$ {#eq:ztrf-butterworth}
:::

::: lean def:ztrf-butterworth
:::

::: proposition prop:ztrf-butterworth (Các cực điểm của bộ lọc Butterworth) {lean="none: the poles of the Butterworth filter come from the roots of 1 + (s / i Omega)^(2N) and the factorization of its left half plane part, which Mathlib does not give as a short proof"}
(a) Có đúng một hàm $G$ như vậy. Với $\theta_k = \frac{(2k-1)\pi}{2N}$, các cực điểm của nó là
$$ s_k = \Omega_c\, (-\sin\theta_k + i\cos\theta_k) , \qquad k = 1, \dots, N , $$ {#eq:ztrf-butterworth-poles}
đó là $N$ điểm cách đều nhau một góc $\frac{\pi}{N}$ trên nửa bên trái của đường tròn $|s| = \Omega_c$.

(b) $|G(i\Omega)|$ giảm từ $1$ tại $\Omega = 0$ xuống $\frac{1}{\sqrt2}$ tại $\Omega_c$ rồi xuống $0$. Các đạo hàm từ cấp một đến cấp $2N - 1$ của $|G(i\Omega)|^2$ triệt tiêu tại $\Omega = 0$.
:::

Chứng minh là @exr:ztrf-butterworth. Như trong Mục 5.6, ta chọn một nửa số nghiệm: đa thức $1 + (s/(i\Omega_c))^{2N}$ có $2N$ nghiệm trên một đường tròn, đối xứng qua trục ảo, và $Q$ lấy nửa bên trái. Các cực điểm $s_k$ và $s_{N+1-k}$ liên hợp với nhau. Chúng cùng nhau cho thừa số thực $s^2 + 2\Omega_c \sin\theta_k\, s + \Omega_c^2$, và với $N$ lẻ cực điểm ở giữa cho $s + \Omega_c$.

## Một ánh xạ từ hình tròn đến nửa mặt phẳng

Một [[mobius-transformation|phép biến đổi Möbius]] đưa nửa mặt phẳng của các mạch điện ổn định vào hình tròn đơn vị của các bộ lọc đệ quy ổn định. **Biến đổi song tuyến tính** thay $s$ bằng $\frac{z-1}{z+1}$.

::: proposition prop:ztrf-bilinear (Biến đổi song tuyến tính) {lean="none: thư viện này chỉ có ánh xạ ngược và ảnh của đĩa, chưa có đường tròn và hàm truyền"}
Cho $\beta(z) = \dfrac{z - 1}{z + 1}$ với $z \ne -1$.

(a) $\beta$ là một song ánh từ $\mathbb{C} \setminus \{-1\}$ lên $\mathbb{C} \setminus \{1\}$ với ánh xạ ngược $s \mapsto \frac{1+s}{1-s}$. Nó đưa $|z| < 1$ vào $\operatorname{Re} s < 0$, đường tròn bỏ đi điểm $-1$ vào trục ảo, và $|z| > 1$ vào $\operatorname{Re} s > 0$ bỏ đi điểm $1$. Khi $z \to -1$ thì $|\beta(z)| \to \infty$.

(b) $\beta(e^{i\omega}) = i\tan\frac\omega2$ với $|\omega| < \pi$.

(c) Cho $G = P/Q$ là một hàm hữu tỉ với $\deg P \le \deg Q = N$ và mọi cực điểm nằm trong $\operatorname{Re} s < 0$. Khi đó $H(z) = G(\beta(z))$ là hàm truyền của một bộ lọc đệ quy ổn định dùng nhiều nhất $N + 1$ hệ số của đầu vào và nhiều nhất $N$ đầu ra cũ, và $\hat h(\omega) = G(i\tan\frac\omega2)$ với $|\omega| < \pi$.
:::

Chứng minh là @exr:ztrf-bilinear. Nó bắt đầu từ $\operatorname{Re}\beta(z) = \frac{|z|^2 - 1}{|z + 1|^2}$. Vậy tính ổn định được giữ nguyên, và bậc không tăng. Toàn bộ trục $-\infty < \Omega < \infty$ được đưa vào $-\pi < \omega < \pi$, mỗi điểm đúng một lần, nhưng nó bị uốn theo $\Omega = \tan\frac\omega2$ (@fig:ztrf-bilinear). Điểm $\Omega = \infty$ được đưa đến $\omega = \pi$. Vậy muốn có tần số cắt $\omega_c$, hãy thiết kế $G$ với $\Omega_c = \tan\frac{\omega_c}{2}$.

::: figure fig:ztrf-bilinear {fig=c6-ztrf-bilinear width=1}
Biến đổi song tuyến tính. (a) Nửa mặt phẳng $\operatorname{Re} s < 0$ với các đường thẳng $\operatorname{Re} s = -0.25, -0.5, -1$ (nét đứt) và $\operatorname{Im} s = \pm 0.5, \pm 1$ (nét liền), và hai cực điểm của bộ lọc Butterworth bậc 2 với $\Omega_c = 1$ (dấu chéo). (b) Ảnh của chúng trong hình tròn đơn vị. (c) Tần số $\Omega = \tan\frac\omega2$ (nét liền) và tiếp tuyến $\frac\omega2$ của nó tại $0$ (nét đứt).
:::

Với một thừa số có tử $q$, sau khi nhân với $(1 + z^{-1})^2$ ta được
$$ \frac{q}{s^2 + ps + q} = \frac{q}{d} \cdot \frac{(1 + z^{-1})^2}{1 - \frac{2(1-q)}{d} z^{-1} + \frac{1 - p + q}{d} z^{-2}} , \qquad d = 1 + p + q . $$ {#eq:ztrf-bilinear-section}

::: algorithm alg:ztrf-bilinear (Một bộ lọc đệ quy thông thấp Butterworth)
1. đầu vào: bậc $N$ và tần số cắt $\omega_c$ với $0 < \omega_c < \pi$.
2. Đặt $\Omega_c = \tan\frac{\omega_c}{2}$.
3. với $k = 1, \dots, \lfloor N/2 \rfloor$: áp dụng @eq:ztrf-bilinear-section với $p = 2\Omega_c \sin\frac{(2k-1)\pi}{2N}$ và $q = \Omega_c^2$.
4. Nếu $N$ lẻ, thêm thừa số $\frac{\Omega_c}{1 + \Omega_c} \cdot (1 + z^{-1}) \big/ \big( 1 - \frac{1 - \Omega_c}{1 + \Omega_c} z^{-1} \big)$.
5. đầu ra: các thừa số, mỗi thừa số là một bộ lọc đệ quy bậc nhiều nhất là 2.
:::

::: example ex:ztrf-butterworth (Bậc 2 và bậc 4)
Cho $N = 2$ và $\omega_c = \frac\pi2$. Khi đó $\Omega_c = \tan\frac\pi4 = 1$, $p = 2\sin\frac\pi4 = \sqrt2$, $q = 1$ và $d = 2 + \sqrt2$. Các hệ số ở tử là $\frac{1}{2+\sqrt2} = 0.292893$, $0.585786$ và $0.292893$. Mẫu là $1 + 0 \cdot z^{-1} + 0.171573\, z^{-2}$, với $0.171573 = \frac{2 - \sqrt2}{2 + \sqrt2} = 3 - 2\sqrt2$.

Bây giờ cho tần số cắt là 1000 Hz với 8000 mẫu mỗi giây, nên $\omega_c = \frac\pi4$ và $\Omega_c = \tan\frac\pi8 = \sqrt2 - 1$. Một âm 2000 Hz còn mạnh bao nhiêu sau một bộ lọc bậc 4? Ở đó $\Omega = \tan\frac\pi4 = 1$, và $\Omega/\Omega_c = \sqrt2 + 1$. Bình phương độ lợi là $\frac{1}{1 + (\sqrt2+1)^8} = \frac{1}{1155}$, tức là $-30.6$ dB so với độ lợi tại $0$.
:::

::: check chk:ztrf-bilinear
1. Biến đổi mạch điện $G(s) = \frac{\Omega_c}{s + \Omega_c}$ với $\Omega_c = 1$. Bạn được bộ lọc đệ quy nào? Độ lợi của nó tại $\omega = \pi$ là bao nhiêu?
2. $\beta$ đưa các điểm $z = 1$, $0$, $i$ đến đâu?
3. Một bộ lọc Butterworth bậc $N$ với $\Omega_c = 1$ phải có bình phương độ lợi không quá $10^{-4}$ tại $\Omega = 2$. $N$ phải lớn bao nhiêu?
:::
