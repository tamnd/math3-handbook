---
title: Tích phân Fourier
source: content/N5-complex-analysis/06-residues/05-res-fourier.md
source_hash: "ed79a0e6"
translator: agent
reviewed_by: ""
---

Các tích phân dạng $\int_{-\infty}^{\infty} f(x) e^{iax} \, dx$ với $a$ thực là các tích phân Fourier. Phần thực và phần ảo của chúng cho các tích phân với $\cos ax$ và $\sin ax$. Với $a > 0$ và $z = x + iy$ trong nửa mặt phẳng trên, $|e^{iaz}| = e^{-ay} \le 1$, nên nhân tử này có ích trên nửa đường tròn $S_R$. Mục này chứng tỏ rằng khi đó chỉ cần $f$ giảm như $\frac{1}{|z|}$ là đủ.

## Bổ đề Jordan

Chứng minh dựa trên bất đẳng thức
$$ \sin \theta \ge \frac{2\theta}{\pi} , \qquad 0 \le \theta \le \frac{\pi}{2} . $$ {#eq:res-sine-chord}
Hàm sin lõm trên $[0, \frac{\pi}{2}]$, nên đồ thị của nó nằm trên dây cung từ $(0, 0)$ tới $(\frac{\pi}{2}, 1)$, như @fig:res-jordan cho thấy.

::: figure fig:res-jordan {fig=n5-res-jordan width=0.55}
Đồ thị của $\sin \theta$ trên $[0, \pi]$ và dây cung $\frac{2\theta}{\pi}$ trên $[0, \frac{\pi}{2}]$, cùng ảnh đối xứng của nó trên $[\frac{\pi}{2}, \pi]$. Khoảng cách lớn nhất tại $\theta = \arccos \frac{2}{\pi} \approx 0.881$, nơi nó vào khoảng $0.211$.
:::

::: theorem thm:res-jordan-lemma (Bổ đề Jordan)
Cho $a > 0$, và cho $f$ liên tục trên $S_R$ với $M(R) = \max_{S_R} |f|$. Khi đó
$$ \Big| \int_{S_R} f(z) e^{iaz} \, dz \Big| \le \frac{\pi}{a} M(R) . $$ {#eq:res-jordan}
Đặc biệt, nếu $M(R) \to 0$ khi $R \to \infty$, thì tích phân dần tới $0$.
:::

::: proof
Trên $S_R$, $z = R e^{i\theta}$, $|e^{iaz}| = e^{-aR \sin \theta}$ và $|dz| = R \, d\theta$. Hàm dưới dấu tích phân đối xứng qua $\theta = \frac{\pi}{2}$. Theo @lem:cint-modulus-integral và @eq:res-sine-chord,
$$ \Big| \int_{S_R} f(z) e^{iaz} \, dz \Big| \le M(R) \, 2 \int_0^{\pi/2} e^{-aR \sin \theta} R \, d\theta \le 2 M(R) \int_0^{\pi/2} e^{-2aR\theta/\pi} R \, d\theta = \frac{\pi}{a} M(R) \big( 1 - e^{-aR} \big) . $$
Nhân tử cuối cùng nhỏ hơn $1$.
:::

::: lean thm:res-jordan-lemma
:::

Đây là **bổ đề Jordan**. Ước lượng theo độ dài cho cận $\pi R M(R)$, và bổ đề Jordan bỏ đi nhân tử $R$. Lý do là $e^{iaz}$ nhỏ trên phần lớn cung, và chỉ có môđun gần $1$ ở gần hai đầu của cung.

::: example ex:res-cauchy-fourier (Tích phân của $\cos ax/(1 + x^2)$)
Cho $a > 0$ và $f(z) = \frac{e^{iaz}}{1 + z^2}$. Cực điểm duy nhất trong nửa mặt phẳng trên là $i$, với thặng dư $\frac{e^{-a}}{2i}$. Trên $S_R$, nhân tử $\frac{1}{1 + z^2}$ không vượt quá $\frac{1}{R^2 - 1}$, nên tích phân trên cung dần tới $0$. Do đó
$$ \int_{-\infty}^{\infty} \frac{e^{iax}}{1 + x^2} \, dx = 2\pi i \cdot \frac{e^{-a}}{2i} = \pi e^{-a} . $$
Phần thực cho $\int_{-\infty}^{\infty} \frac{\cos ax}{1 + x^2} \, dx = \pi e^{-a}$. Phần ảo bằng $0$, vì phần sin là hàm lẻ. Tích phân là hàm chẵn theo $a$, nên giá trị của nó là $\pi e^{-|a|}$ với mọi $a$ thực.
:::

Ta không lấy tích phân chính $\frac{\cos az}{1 + z^2}$. Trong nửa mặt phẳng trên $\cos az = \frac12 (e^{iaz} + e^{-iaz})$, và số hạng thứ hai tăng như $e^{ay}$. Trong xác suất, kết quả này nói rằng mật độ Cauchy $\frac{1}{\pi(1 + x^2)}$ có hàm đặc trưng $e^{-|a|}$.

## Chu tuyến có vết lõm

Hàm dưới dấu tích phân $\frac{\sin x}{x}$ liên tục trên $\mathbb{R}$ nếu ta cho nó giá trị $1$ tại $0$. Hàm $\frac{e^{iz}}{z}$, mà ta cần cho bổ đề Jordan, có một cực điểm tại $0$ trên đường thẳng. Ta đi vòng quanh cực điểm trên một nửa đường tròn nhỏ. **Chu tuyến có vết lõm** là đường cong đóng
$$ [-R, -\varepsilon] + (-T_\varepsilon) + [\varepsilon, R] + S_R , $$
trong đó $T_\varepsilon$ là nửa trên của $C(0, \varepsilon)$ từ $\varepsilon$ tới $-\varepsilon$, sao cho $-T_\varepsilon$ chạy theo chiều kim đồng hồ từ $-\varepsilon$ tới $\varepsilon$. @fig:res-indented cho thấy nó. Cực điểm nằm bên ngoài miền mà đường cong bao quanh.

::: figure fig:res-indented {fig=n5-res-indented width=0.6}
Chu tuyến có vết lõm cho $\frac{e^{iz}}{z}$ với $\varepsilon = 0.3$ và $R = 2$: đoạn $[-R, -\varepsilon]$, nửa đường tròn nhỏ phía trên $0$ chạy theo chiều kim đồng hồ, đoạn $[\varepsilon, R]$ và nửa đường tròn lớn $S_R$. Cực điểm $0$ nằm bên ngoài đường cong đóng, đường cong này bao quanh một nửa hình vành khăn.
:::

::: lemma lem:res-small-arc (Một nửa đường tròn quanh một cực điểm đơn)
Cho $f$ có một cực điểm đơn tại $c$ với thặng dư $b$, và đặt $T_\varepsilon(t) = c + \varepsilon e^{it}$, $0 \le t \le \pi$. Khi đó $\int_{T_\varepsilon} f(z) \, dz \to \pi i b$ khi $\varepsilon \to 0$.
:::

::: proof
Gần $c$, $f(z) = \frac{b}{z - c} + g(z)$ với $g$ chỉnh hình, nên $|g| \le K$ trên một đĩa nhỏ quanh $c$. Số hạng thứ nhất cho $\int_0^\pi \frac{b}{\varepsilon e^{it}} \, i \varepsilon e^{it} \, dt = \pi i b$. Số hạng thứ hai cho nhiều nhất là $\pi \varepsilon K$, theo ước lượng theo độ dài.
:::

::: lean lem:res-small-arc
:::

Một nửa đường tròn thu được một nửa thặng dư. @exr:res-small-arc xử lý các cung với các góc khác.

::: proposition prop:res-dirichlet-integral (Tích phân Dirichlet) {lean="none: the Dirichlet integral is not in Mathlib; the proof with an indented contour is long"}
$$ \int_0^\infty \frac{\sin x}{x} \, dx = \lim_{R \to \infty} \int_0^R \frac{\sin x}{x} \, dx = \frac{\pi}{2} . $$
:::

::: proof
Hàm $\frac{e^{iz}}{z}$ chỉnh hình trên $U = \mathbb{C} \setminus \{0\}$. Chu tuyến có vết lõm nằm trong nửa mặt phẳng trên đóng và tránh $0$, nên tia đi từ $0$ xuống dọc theo trục ảo âm không cắt nó. Do đó $0$ nằm trong thành phần liên thông không bị chặn của phần bù, và chỉ số quanh $0$ bằng $0$ (@thm:cint-index-integer). Theo @thm:cint-general,
$$ \int_{-R}^{-\varepsilon} \frac{e^{ix}}{x} \, dx - \int_{T_\varepsilon} \frac{e^{iz}}{z} \, dz + \int_\varepsilon^R \frac{e^{ix}}{x} \, dx + \int_{S_R} \frac{e^{iz}}{z} \, dz = 0 . $$
Phép đổi biến $x \mapsto -x$ biến tích phân thứ nhất thành $-\int_\varepsilon^R \frac{e^{-ix}}{x} \, dx$. Vậy tích phân thứ nhất và thứ ba cộng lại là $\int_\varepsilon^R \frac{e^{ix} - e^{-ix}}{x} \, dx = 2i \int_\varepsilon^R \frac{\sin x}{x} \, dx$. Theo @lem:res-small-arc, số hạng thứ hai dần tới $-\pi i$ khi $\varepsilon \to 0$. Theo bổ đề Jordan với $M(R) = \frac1R$, số hạng thứ tư dần tới $0$ khi $R \to \infty$. Vậy $2i \int_0^\infty \frac{\sin x}{x} \, dx - \pi i = 0$.
:::

Tích phân hội tụ, nhưng không hội tụ tuyệt đối, vì $\int_0^\infty \frac{|\sin x|}{x} \, dx$ phân kỳ. Ở đây định lý thặng dư cho cả sự hội tụ lẫn giá trị.

## Một hình chữ nhật và hàm Gauss

Riêng định lý Cauchy đã dời được một đường lấy tích phân. Hàm Gauss $e^{-x^2}$ có tích phân $\sqrt\pi$ trên $\mathbb{R}$ theo N1 (@thm:gaussian-integral), và một hình chữ nhật dời tích phân này sang một đường thẳng song song.

::: proposition prop:res-gaussian-fourier (Biến đổi Fourier của hàm Gauss)
Với mỗi $\xi$ thực,
$$ \int_{-\infty}^{\infty} e^{-x^2} e^{-i\xi x} \, dx = \sqrt\pi \, e^{-\xi^2/4} . $$ {#eq:res-gaussian-fourier}
:::

::: proof
Đặt $b = \frac{\xi}{2}$, và lấy tích phân hàm nguyên $e^{-z^2}$ quanh hình chữ nhật với các đỉnh $-R$, $R$, $R + ib$ và $-R + ib$ của @fig:res-rectangle. Theo định lý Cauchy (@thm:cint-cauchy-disc), tích phân bằng $0$. Trên cạnh ở độ cao $b$, $z = x + ib$ và
$$ e^{-z^2} = e^{-x^2 + b^2 - 2ibx} = e^{b^2} e^{-x^2} e^{-i\xi x} . $$
Trên các cạnh thẳng đứng $z = \pm R + it$ với $t$ giữa $0$ và $b$, và $|e^{-z^2}| = e^{-R^2 + t^2} \le e^{-R^2 + b^2}$. Các cạnh này có độ dài $|b|$, nên các tích phân của chúng dần tới $0$. Cạnh trên chạy từ phải sang trái, và do đó
$$ \int_{-R}^{R} e^{-x^2} \, dx - e^{b^2} \int_{-R}^{R} e^{-x^2} e^{-i\xi x} \, dx \to 0 . $$
Tích phân thứ nhất dần tới $\sqrt\pi$, và $e^{-b^2} = e^{-\xi^2/4}$.
:::

::: lean prop:res-gaussian-fourier
:::

::: figure fig:res-rectangle {fig=n5-res-rectangle width=0.6}
Hình chữ nhật với các đỉnh $\pm R$ và $\pm R + ib$, ở đây với $R = 3$ và $b = 0.8$, chạy ngược chiều kim đồng hồ. Trên các cạnh thẳng đứng $|e^{-z^2}| \le e^{-R^2 + b^2} \approx 2.3 \cdot 10^{-4}$. Tích phân dọc cạnh trên bằng $e^{b^2} \approx 1.896$ nhân với tích phân Fourier của hàm Gauss tại $\xi = 2b = 1.6$.
:::

Như vậy biến đổi Fourier biến hàm Gauss thành một hàm Gauss, một sự kiện mà N8 dùng ngay từ đầu. Phần thực của @eq:res-gaussian-fourier là $\int_{-\infty}^{\infty} e^{-x^2} \cos \xi x \, dx = \sqrt\pi \, e^{-\xi^2/4}$.

::: check chk:res-fourier
1. Dùng bổ đề Jordan để chặn $\big| \int_{S_R} \frac{e^{2iz}}{z + i} \, dz \big|$ với $R > 1$.
2. Tại sao chứng minh của @prop:res-dirichlet-integral dùng $\frac{e^{iz}}{z}$ mà không dùng $\frac{\sin z}{z}$?
3. Tính $\int_{-\infty}^{\infty} e^{-x^2} \cos 2x \, dx$.
:::
