---
title: Tích phân Fresnel
source: content/N5-complex-analysis/06-residues/08-res-fresnel.md
source_hash: "5bdfb706"
translator: agent
reviewed_by: ""
---

Các tích phân Fresnel $\int_0^\infty \cos(x^2) \, dx$ và $\int_0^\infty \sin(x^2) \, dx$ đến từ quang học của hiện tượng nhiễu xạ. Các hàm dưới dấu tích phân không dần tới $0$ khi $x \to \infty$, nhưng chúng dao động ngày càng nhanh, và các tích phân hội tụ. Một hình quạt với góc $\frac{\pi}{4}$ biến chúng thành tích phân Gauss. @exr:cint-fresnel đã phác thảo phép tính này, và ở đây ta trình bày nó đầy đủ.

## Hình quạt

Cho $R > 0$. Chu tuyến hình quạt chạy dọc $[0, R]$, rồi dọc cung $A_R(\theta) = R e^{i\theta}$ với $0 \le \theta \le \frac{\pi}{4}$, và quay về $0$ dọc tia đi qua $e^{i\pi/4}$, như trong @fig:res-sector. Trên tia $z = t e^{i\pi/4}$ ta có $z^2 = i t^2$, nên $e^{-z^2} = e^{-it^2} = \cos(t^2) - i \sin(t^2)$.

::: figure fig:res-sector {fig=n5-res-sector width=0.5}
Chu tuyến hình quạt với $R = 2$: đoạn $[0, R]$, cung từ $R$ tới $R e^{i\pi/4}$ và tia quay về $0$. Trên cung $|e^{-z^2}| = e^{-R^2 \cos 2\theta}$, bằng $e^{-4} \approx 0.018$ tại $\theta = 0$ và tăng lên $1$ tại $\theta = \frac{\pi}{4}$. Trên tia, $e^{-z^2}$ có môđun $1$.
:::

::: proposition prop:res-fresnel (Các tích phân Fresnel) {lean="none: the Fresnel integrals are not in Mathlib; the proof is long"}
$$ \int_0^\infty \cos(x^2) \, dx = \int_0^\infty \sin(x^2) \, dx = \frac12 \sqrt{\frac{\pi}{2}} = \sqrt{\frac{\pi}{8}} \approx 0.6267 . $$
:::

::: proof
Hàm $e^{-z^2}$ là hàm nguyên, nên tích phân của nó quanh hình quạt bằng $0$ theo định lý Cauchy (@thm:cint-cauchy-disc):
$$ \int_0^R e^{-x^2} \, dx + \int_{A_R} e^{-z^2} \, dz - e^{i\pi/4} \int_0^R e^{-it^2} \, dt = 0 . $$
Trên cung, $|e^{-z^2}| = e^{-R^2 \cos 2\theta}$. Hàm $\cos 2\theta$ lõm trên $[0, \frac{\pi}{4}]$, nên nó nằm trên dây cung của nó, $\cos 2\theta \ge 1 - \frac{4\theta}{\pi}$. Do đó
$$ \Big| \int_{A_R} e^{-z^2} \, dz \Big| \le \int_0^{\pi/4} e^{-R^2 (1 - 4\theta/\pi)} R \, d\theta = \frac{\pi}{4R} \big( 1 - e^{-R^2} \big) < \frac{\pi}{4R} . $$
Khi $R \to \infty$, tích phân thứ nhất dần tới $\frac{\sqrt\pi}{2}$ (@thm:gaussian-integral) và tích phân thứ hai dần tới $0$. Vậy số hạng thứ ba có giới hạn, và
$$ \int_0^\infty e^{-it^2} \, dt = \frac{\sqrt\pi}{2} e^{-i\pi/4} = \frac{\sqrt\pi}{2\sqrt2} (1 - i) . $$
Phần thực cho $\int_0^\infty \cos(t^2) \, dt$, và phần ảo cho $-\int_0^\infty \sin(t^2) \, dt$.
:::

Chứng minh cũng cho thấy các tích phân suy rộng hội tụ. Ta chọn hình quạt sao cho một cạnh mang tích phân đã biết và cạnh kia mang tích phân chưa biết. Riêng ước lượng theo độ dài không loại bỏ được cung, vì cận $\frac{\pi R}{4}$ của nó tăng lên. Hàm dưới dấu tích phân nhỏ trên phần lớn cung, như trong bổ đề Jordan.

## Khi nào phương pháp thất bại

Mỗi phương pháp của chương này có ba phần. Đó là một hàm của $z$ trùng với hàm dưới dấu tích phân trên đường thẳng, một đường cong đóng chứa đường thẳng, và các ước lượng loại bỏ phần còn lại của đường cong. Mỗi phần đều có thể thất bại.

- Hàm dưới dấu tích phân có thể không có mở rộng chỉnh hình hữu ích nào. Hàm $\frac{1}{1 + |x|^3}$ không phải là hạn chế lên đường thẳng của một hàm chỉnh hình, vì $|x|$ không phải. Tích phân của nó trên $\mathbb{R}$ bằng hai lần $\int_0^\infty \frac{dx}{1 + x^3}$, tích phân mà một hình quạt với góc $\frac{2\pi}{3}$ tính được (@exr:res-sector-cubic).
- Mở rộng có thể tăng lên khi rời khỏi đường thẳng. Hàm $\frac{\sin z}{z}$ là hàm nguyên, nhưng $|\sin z|$ tăng như $\frac12 e^{|y|}$, và các tích phân trên cung không dần tới $0$. Hàm $\frac{e^{iz}}{z}$ của @prop:res-dirichlet-integral khắc phục điều này.
- Đường cong có thể không cho phương trình mới nào. Hàm $e^{-z^2}$ là hàm nguyên, nên mọi đường cong đóng đều cho $0$. Trên một nửa đường tròn, tích phân trên cung không dần tới $0$, vì $|e^{-z^2}| = e^{-R^2 \cos 2\theta}$ lớn gần $\theta = \frac{\pi}{2}$. Trên một hình chữ nhật, cạnh trên lại mang tích phân chưa biết, như trong @prop:res-gaussian-fourier. Vậy bản thân tích phân Gauss đến từ tọa độ cực của N1, và các phương pháp chu tuyến dùng nó làm đầu vào.

Cuốn sách của Mitrinović và Kečkić [@mitrinovic1984] tập hợp nhiều tích phân và tổng mà phương pháp với tới được, cùng với các đường cong dùng được cho chúng.

::: check chk:res-fresnel
1. Tại sao hình quạt trong @prop:res-fresnel có góc $\frac{\pi}{4}$?
2. Chứng minh rằng $\cos 2\theta \ge 1 - \frac{4\theta}{\pi}$ trên $[0, \frac{\pi}{4}]$.
3. Điều gì sai khi dùng một hình quạt với góc $\frac{\pi}{2}$?
:::
