---
title: "Không gian các hàm có băng tần giới hạn"
source: content/C6-signal-processing/02-sampling/03-smpl-space.md
source_hash: "6c68c508"
translator: agent
reviewed_by: ""
---

Điện áp của một micrô chứa các âm trên $\frac F2$, và phép lấy mẫu gập chúng vào băng tần. Nên loại bỏ chúng trước khi lấy mẫu, hay cứ để chúng gập rồi hy vọng? Hình học của một [[hilbert-space|không gian Hilbert]] cho câu trả lời chính xác.

## Một hệ trực chuẩn

Gọi $\mathcal{B}_F$ là tập mọi $f \in L^2(\mathbb{R})$ có băng tần giới hạn trong $[-\frac F2, \frac F2]$. Ta luôn lấy dạng liên tục của chúng. [[plancherel-theorem|Định lý Plancherel]] biến $\mathcal{B}_F$ thành không gian mọi hàm trong $L^2(\mathbb{R})$ bằng $0$ ở ngoài $J = [-\frac F2, \frac F2]$. Không gian đó đóng, nên $\mathcal{B}_F$ là một không gian con đóng của $L^2(\mathbb{R})$.

::: theorem thm:smpl-orthonormal (Hệ trực chuẩn gồm các hàm sinc đã dời) {lean="none: Mathlib has no Paley-Wiener space B_F of band-limited functions, so the complete orthonormal system of moved sinc functions has no statement there"}
Các hàm $\varphi_n(t) = \sqrt F \operatorname{sinc}(Ft - n)$, $n \in \mathbb{Z}$, tạo thành một hệ trực chuẩn đầy đủ của $\mathcal{B}_F$. Với $f \in \mathcal{B}_F$, các hệ số là các mẫu:
$$ \langle \varphi_n, f \rangle = \frac{1}{\sqrt F}\, f(n/F) . $$ {#eq:smpl-coefficient}
:::

::: proof
Biến đổi ngược của $F^{-1/2}\, e^{-2\pi i n\xi/F}\, \mathbf{1}_J(\xi)$ là $\varphi_n$, theo tích phân của một hàm mũ trên $J$. Vậy hàm này là $\hat\varphi_n$. Với $\xi = \frac{F\omega}{2\pi}$, các hàm $\hat\varphi_n$ trở thành hệ $e^{-in\omega}$ trên $[-\pi, \pi]$, sai khác thừa số $F^{-1/2}$, và $d\xi$ trở thành $\frac{F}{2\pi} d\omega$. Hệ đó đầy đủ và trực chuẩn đối với độ đo $\frac{1}{2\pi} d\omega$ (@thm:hilb-trig-complete). Vậy các $\hat\varphi_n$ là một hệ trực chuẩn đầy đủ của $L^2(J)$. Theo @thm:plch-plancherel, phép biến đổi giữ nguyên tích trong và ánh xạ $\mathcal{B}_F$ lên $L^2(J)$, nên các $\varphi_n$ là một hệ như vậy của $\mathcal{B}_F$. Hệ số $\langle \varphi_n, f \rangle$ bằng $F^{-1/2} \int_J \hat f(\xi)\, e^{2\pi i n \xi/F} \, d\xi$, và theo @eq:psum-band-inverse số này bằng $F^{-1/2} f(\frac nF)$.
:::

Vậy các mẫu là các tọa độ của $f$ trong một hệ trực chuẩn. Chúng không phụ thuộc lẫn nhau: mọi dãy có tổng bình phương hữu hạn là danh sách mẫu của đúng một hàm trong $\mathcal{B}_F$.

## Bộ lọc lý tưởng

::: definition def:smpl-prefilter (Bộ lọc lý tưởng đặt trước phép lấy mẫu) {lean="none: Mathlib has the Fourier transform on L^2 as an isometry, but the band projection P_F needs a cut off by an indicator inside L^2 between two transforms, which the Lean files do not define"}
Gọi $P_F$ là ánh xạ đưa $f \in L^2(\mathbb{R})$ đến hàm có biến đổi $\hat f(\xi)\, \mathbf{1}_{[-F/2, F/2]}(\xi)$. Một bộ lọc được áp dụng trước khi lấy mẫu ở tốc độ $F$, để loại bỏ hoặc làm yếu các tần số trên $\frac F2$, là một **bộ lọc chống chồng phổ**, và $P_F$ là bộ lọc lý tưởng loại này.
:::

::: proposition prop:smpl-prefilter (Xấp xỉ tốt nhất, và cái giá của sự gập) {lean="none: the best approximation and the folding error need the band projection P_F of def:smpl-prefilter with the Plancherel theorem on L^2, which the Lean files do not state"}
Cho $f \in L^2(\mathbb{R})$.

1. Với mọi $g \in \mathcal{B}_F$, $\lVert f - g \rVert^2 = \lVert f - P_F f \rVert^2 + \lVert P_F f - g \rVert^2$. Vậy $P_F f$ là hàm duy nhất của $\mathcal{B}_F$ gần $f$ nhất. Bình phương sai số của nó là $\int_{|\xi| > F/2} |\hat f(\xi)|^2 \, d\xi$, phần năng lượng nằm ngoài băng tần.
2. Cho $f$ còn liên tục và có $\sum_n |f(\frac nF)|^2 < \infty$. Khi đó chuỗi $Sf(t) = \sum_n f(\frac nF) \operatorname{sinc}(Ft - n)$ hội tụ trong $L^2(\mathbb{R})$ tới một hàm trong $\mathcal{B}_F$ có cùng các mẫu với $f$, và
$$ \lVert f - Sf \rVert^2 = \lVert f - P_F f \rVert^2 + \frac1F \sum_n \Big| f(n/F) - P_F f(n/F) \Big|^2 . $$ {#eq:smpl-alias-cost}
:::

::: proof
Với phần 1, biến đổi của $f - P_F f$ bằng $0$ trên $J$, còn biến đổi của $P_F f - g$ bằng $0$ ở ngoài $J$. Vậy hai hàm này trực giao, và định lý Pythagore cho đẳng thức. Công thức của sai số là định lý Plancherel.

Với phần 2, $Sf = \sum_n F^{-1/2} f(\frac nF)\, \varphi_n$. Theo @thm:smpl-orthonormal, chuỗi này hội tụ tới một hàm trong $\mathcal{B}_F$, và @eq:smpl-coefficient cho thấy các mẫu của hàm đó là $f(\frac nF)$. Dùng phần 1 với $g = Sf$. Hàm $P_F f - Sf$ thuộc $\mathcal{B}_F$, và các mẫu của nó là $P_F f(\frac nF) - f(\frac nF)$. Theo @eq:psum-sampling-energy, $\lVert P_F f - Sf \rVert^2$ bằng $\frac1F$ lần tổng bình phương độ lớn của các mẫu đó.
:::

Vậy lấy mẫu mà không có bộ lọc lý tưởng thì không bao giờ tốt hơn trong $L^2$. Nó chỉ tốt ngang bằng khi mọi mẫu của phần bị loại bỏ $f - P_F f$ đều bằng $0$. Số hạng thứ hai trong @eq:smpl-alias-cost là cái giá của sự gập.

::: example ex:smpl-prefilter (Một sóng chậm và một sóng nhanh)
Cho $f = p + h$ với $p(t) = e^{-\pi t^2/9} \cos(0.6 \pi t)$ và $h(t) = \frac12 e^{-\pi t^2/9} \cos(3.2 \pi t)$. Phần thứ nhất có các tần số gần $0.3$, phần thứ hai gần $1.6$. Ở tốc độ $F = 2$, bộ lọc giữ $p$ và loại bỏ $h$, với sai số dưới $0.0001$, nên sai số nhỏ nhất là $\lVert h \rVert$.

Khi không có bộ lọc, $h$ gập từ $1.6$ về $2 - 1.6 = 0.4$. Phần đã gập có năng lượng bằng năng lượng của $h$ và trực giao với nó. Vậy bình phương sai số là $2 \lVert h \rVert^2$, không kể sai số nhỏ vừa nói. Trong @fig:smpl-prefilter, hàm vẽ nét đứt đi qua mọi mẫu của $f$, và nó là hàm kém hơn.
:::

::: figure fig:smpl-prefilter {fig=c6-smpl-prefilter width=0.95}
(a) Hàm $f$ của @ex:smpl-prefilter (nét mảnh), hàm $P_F f$ do bộ lọc lý tưởng cho (nét liền), và hàm $Sf$ dựng từ các mẫu của $f$ (nét đứt). (b) Các sai số $f - P_F f$ (nét liền) và $f - Sf$ (nét đứt).
:::

Không thiết bị thật nào cắt đúng tại $\frac F2$. Một bộ lọc thật chuyển từ độ lợi $1$ xuống một độ lợi nhỏ trên một dải có bề rộng nào đó. Đĩa CD âm thanh có $\frac F2 = 22050$ Hz, và con người nghe được đến khoảng $20000$ Hz. Khoảng $2050$ Hz ở giữa là chỗ dành cho sự chuyển tiếp này.

::: check chk:smpl-space
1. Tính $\int \operatorname{sinc}(t) \operatorname{sinc}(t - 3) \, dt$ và $\int \operatorname{sinc}(2t)^2 \, dt$.
2. Cho $f \in L^2(\mathbb{R})$ liên tục, có $\hat f = 0$ trên $[-\frac F2, \frac F2]$ và có mọi mẫu bằng $0$. $P_F f$ và $Sf$ là gì?
:::
