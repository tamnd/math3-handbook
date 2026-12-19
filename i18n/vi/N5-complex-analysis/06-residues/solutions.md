---
title: Lời giải
source: content/N5-complex-analysis/06-residues/solutions.md
source_hash: "ee12d21d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:res-residues
1. Cả hai cực điểm đều đơn, và @eq:res-simple-pole cho $\frac{z}{2z}$ tại $\pm 1$, nên cả hai thặng dư đều bằng $\frac12$.
2. Ở đây $\frac{e^z}{z^2} = \frac{1}{z^2} + \frac{1}{z} + \frac12 + \dots$, nên thặng dư bằng $1$.
3. Số hạng $z^3 \cdot \frac{1}{4!} z^{-4}$ cho thặng dư $\frac{1}{24}$. Tại $\infty$, $\frac{z^2 + 1}{z^3} = \frac1z + \frac{1}{z^3}$, nên thặng dư bằng $-1$.
:::

::: answer chk:res-theorem
1. Các thặng dư tại $\pm i$ là $\frac{1}{2i}$ và $-\frac{1}{2i}$, nên tích phân bằng $0$.
2. Các không điểm của $\sin z$ là các số $k\pi$, và chỉ $0$ nằm trong đĩa. Thặng dư là $\frac{1}{\cos 0} = 1$, và tích phân bằng $2\pi i$.
3. Với $|z|$ lớn, $\frac{z^2}{z^3 + 1} = \frac1z - \frac{1}{z^4} + \dots$, nên thặng dư tại $\infty$ bằng $-1$. Ba thặng dư hữu hạn cộng lại bằng $1$, mỗi thặng dư bằng $\frac{a^2}{3a^2} = \frac13$.
:::

::: answer chk:res-trigonometric
1. Với @eq:res-circle-substitution, tích phân là $\oint_{C(0, 1)} \frac{2 \, dz}{z^2 + 6iz - 1}$.
2. Các cực điểm là $i(-3 \pm 2\sqrt2)$, và chỉ $i(-3 + 2\sqrt2)$ nằm trong đĩa. Ở đây $F = \frac{2i}{z^2 + 6iz - 1}$ có thặng dư $\frac{2i}{4\sqrt2 \, i} = \frac{1}{2\sqrt2}$ tại đó, và tích phân bằng $\frac{2\pi}{2\sqrt2} = \frac{\pi}{\sqrt2}$.
3. Hàm dưới dấu tích phân đối xứng qua phép $\theta \mapsto 2\pi - \theta$, nên giá trị bằng một nửa giá trị của @ex:res-two-plus-cos, tức là $\frac{\pi}{\sqrt3}$.
:::

::: answer chk:res-rational
1. Thặng dư tại $2i$ là $\frac{1}{4i}$, và tích phân bằng $\frac{2\pi i}{4i} = \frac{\pi}{2}$.
2. Bậc của tử số và mẫu số bằng nhau, và tích phân phân kỳ, vì hàm dưới dấu tích phân dần tới $1$.
3. Hai phần cho $\ln \varepsilon - \ln 2$ và $-\ln \varepsilon$, nên giá trị là $-\ln 2$.
:::

::: answer chk:res-fourier
1. Trên $S_R$, $|z + i| \ge R - 1$, nên $M(R) \le \frac{1}{R - 1}$, và cận là $\frac{\pi}{2(R - 1)}$.
2. Hàm $\frac{\sin z}{z}$ không có cực điểm, nên định lý thặng dư không cho thông tin gì, và $|\sin z|$ tăng như $\frac12 e^{R \sin \theta}$ trên $S_R$, nên tích phân trên cung không dần tới $0$.
3. Ở đây $\xi = 2$ trong @eq:res-gaussian-fourier, và giá trị là $\sqrt\pi \, e^{-1}$.
:::

::: answer chk:res-branch
1. Ở đây $i = e^{i\pi/2}$, nên $i^{1/2} = e^{i\pi/4}$. Từ phía dưới vết cắt, $\arg z \to 2\pi$, nên $z^{1/2} \to 2 e^{i\pi} = -2$.
2. Với $a \le 0$ tích phân phân kỳ tại $0$, và với $a \ge 1$ nó phân kỳ tại $\infty$. Trong chứng minh, hai tích phân trên đường tròn dần tới $0$ đúng khi $0 < a < 1$.
3. Giá trị là $\frac{\pi}{\sin(\pi/3)} = \frac{2\pi}{\sqrt3}$.
:::

::: answer chk:res-sums
1. Theo @eq:res-simple-pole và $\cot(2\pi i) = -i \coth 2\pi$, thặng dư là $\frac{\pi \cot 2\pi i}{4i} = -\frac{\pi \coth 2\pi}{4}$.
2. Số hạng $\frac{1}{n^2}$ không xác định tại $n = 0$, nơi $f$ có cực điểm. Thay vào đó, cực điểm này đóng góp thặng dư $-\frac{\pi^2}{3}$.
3. Hệ số $-\frac{\pi^4}{45}$ của $z^3$. Nó là thặng dư của $\frac{\pi \cot \pi z}{z^4}$ tại $0$.
:::

::: answer chk:res-fresnel
1. Trên tia với góc $\frac{\pi}{4}$, $z^2 = i t^2$, nên $e^{-z^2}$ trở thành hàm dưới dấu tích phân Fresnel $e^{-it^2}$.
2. Hàm $\cos 2\theta$ có đạo hàm cấp hai $-4 \cos 2\theta \le 0$ ở đó, nên nó lõm và nằm trên dây cung của nó từ $(0, 1)$ tới $(\frac{\pi}{4}, 0)$.
3. Trên tia $z = it$ ta được $e^{-z^2} = e^{t^2}$, và gần $\theta = \frac{\pi}{2}$ hàm dưới dấu tích phân trên cung có môđun $e^{-R^2 \cos 2\theta}$, gần với $e^{R^2}$. Không có gì hội tụ.
:::

## Bài tập

::: solution exr:res-compute-residues
1. Các cực điểm là $-1$ và $-2$. @eq:res-simple-pole cho $\frac{-1}{-1 + 2} = -1$ tại $-1$ và $\frac{-2}{-2 + 1} = 2$ tại $-2$.
2. Cực điểm có cấp $2$, và @eq:res-higher-pole cho đạo hàm của $e^z$ tại $1$, tức là $e$.
3. Hàm chẵn, nên chuỗi Laurent của nó tại $0$ chỉ có các lũy thừa chẵn, và thặng dư bằng $0$.
4. Ở đây $\frac{z^2 + 1}{z^3} = \frac1z + \frac{1}{z^3}$, nên $c_{-1} = 1$ và thặng dư tại $\infty$ bằng $-1$.
:::

::: solution exr:res-trig-a
1. Ở đây $F(z) = \frac{2}{z^2 + 2az + 1}$, với các nghiệm $-a \pm \sqrt{a^2 - 1}$. Nghiệm $\alpha = -a + \sqrt{a^2 - 1}$ nằm trong đĩa, và thặng dư là $\frac{2}{2\alpha + 2a} = \frac{1}{\sqrt{a^2 - 1}}$. Vậy tích phân bằng $\frac{2\pi}{\sqrt{a^2 - 1}}$.
2. Tích của hai nghiệm thực bằng $1$, và chúng khác nhau, nên một nghiệm có môđun nhỏ hơn $1$ và nghiệm kia có môđun lớn hơn $1$.
3. Lấy đạo hàm dưới dấu tích phân cho $-\int_0^{2\pi} \frac{d\theta}{(a + \cos \theta)^2} = \frac{d}{da} \frac{2\pi}{\sqrt{a^2 - 1}}$, nên tích phân bằng $\frac{2\pi a}{(a^2 - 1)^{3/2}}$.
:::

::: solution exr:res-rational-integrals
1. Thặng dư tại $i$ là $-\frac{i}{4}$ theo @sec:res-residues, và $2\pi i \cdot (-\frac{i}{4}) = \frac{\pi}{2}$.
2. Thặng dư của $\frac{z^2}{1 + z^4}$ tại $a_k$ là $\frac{a_k^2}{4a_k^3} = \frac{1}{4a_k}$. Với $\frac{1}{a_0} + \frac{1}{a_1} = e^{-i\pi/4} + e^{-3i\pi/4} = -i\sqrt2$, tích phân bằng $2\pi i \cdot \frac{-i\sqrt2}{4} = \frac{\pi}{\sqrt2}$.
3. Các cực điểm trong nửa mặt phẳng trên là $b_k = e^{i\pi(2k+1)/6}$, $k = 0, 1, 2$, với các thặng dư $-\frac{b_k}{6}$ như trong @ex:res-quartic. Tổng của chúng là $-\frac{2i}{6}$, vì $b_0 + b_1 + b_2 = 2i$. Vậy tích phân trên $\mathbb{R}$ bằng $\frac{2\pi}{3}$, và trên $(0, \infty)$ bằng $\frac{\pi}{3}$.
:::

::: solution exr:res-principal-values
1. Hàm dưới dấu tích phân lẻ, nên $\int_{-R}^{R} = 0$. Nhưng $\int_0^R \frac{x^3 \, dx}{1 + x^4} = \frac14 \ln(1 + R^4) \to \infty$.
2. Các phần cho $\ln \varepsilon - \ln 1$ và $\ln 2 - \ln \varepsilon$, nên giá trị là $\ln 2$.
3. Với $u = x - 1$ nó là $\operatorname{PV} \int_{-1}^{2} \frac{du}{u} = \ln 2$.
:::

::: solution exr:res-x-sin-x
1. Lấy tích phân $\frac{z e^{iz}}{z^2 + 1}$. Thặng dư tại $i$ là $\frac{i e^{-1}}{2i} = \frac{1}{2e}$, nên $\int_{-\infty}^{\infty} \frac{x e^{ix}}{x^2 + 1} \, dx = \frac{\pi i}{e}$, và phần ảo là $\frac{\pi}{e}$. Tích phân trên cung dần tới $0$ theo bổ đề Jordan, vì $\frac{|z|}{|z^2 + 1|} \le \frac{R}{R^2 - 1} \to 0$.
2. Ở đây $M(R)$ vào khoảng $\frac1R$, nên $R M(R)$ không dần tới $0$. Bổ đề Jordan chỉ cần $M(R) \to 0$.
3. Thặng dư của $\frac{e^{iz}}{z^2 + 4}$ tại $2i$ là $\frac{e^{-2}}{4i}$, nên giá trị là $\frac{\pi}{2e^2}$.
:::

::: solution exr:res-cube-root
1. Với $x = t^{1/2}$ và $dx = \frac12 t^{-1/2} dt$, tích phân là $\frac12 \int_0^\infty \frac{t^{-1/3}}{1 + t} \, dt$, chính là @eq:res-keyhole với $a = \frac23$. Giá trị là $\frac12 \cdot \frac{\pi}{\sin(2\pi/3)} = \frac{\pi}{\sqrt3}$.
2. Nhân tử bước nhảy là $e^{2\pi i/3}$. Các thặng dư là $\frac{e^{i\pi/6}}{2i}$ tại $i = e^{i\pi/2}$ và $\frac{e^{i\pi/2}}{-2i} = -\frac12$ tại $-i = e^{3i\pi/2}$. Các tích phân trên đường tròn dần tới $0$ như trong @prop:res-keyhole. Vậy $(1 - e^{2\pi i/3}) I = \pi e^{i\pi/6} - \pi i = \pi (\frac{\sqrt3}{2} - \frac{i}{2})$. Vì $1 - e^{2\pi i/3} = \frac32 - \frac{\sqrt3}{2} i = \sqrt3 (\frac{\sqrt3}{2} - \frac{i}{2})$, ta được $I = \frac{\pi}{\sqrt3}$.
:::

::: solution exr:res-sum-n2-plus-1
1. Theo @eq:res-sum-b với $b = 1$, $1 + 2 \sum_{n \ge 1} \frac{1}{n^2 + 1} = \pi \coth \pi$.
2. Tương tự $\sum_{n \ge 1} \frac{1}{n^2 + b^2} = \frac{\pi b \coth \pi b - 1}{2b^2}$. Với $w = \pi b$, $w \coth w = 1 + \frac{w^2}{3} + O(w^4)$, nên vế phải dần tới $\frac{\pi^2}{6}$. Vế trái dần tới $\sum \frac{1}{n^2}$ theo tiêu chuẩn M với $\frac{1}{n^2}$.
3. Các cực điểm $\pm \frac12$ không phải số nguyên. Thặng dư của $\frac{\pi \cot \pi z}{4z^2 - 1}$ tại $\frac12$ là $\frac{\pi \cot(\pi/2)}{4} = 0$, và tại $-\frac12$ cũng vậy. Vậy $\sum_{n \in \mathbb{Z}} \frac{1}{4n^2 - 1} = 0$, tức là $-1 + 2\sum_{n \ge 1} \frac{1}{4n^2 - 1} = 0$. Bằng phân thức đơn giản, $\frac{1}{4n^2 - 1} = \frac12 \big( \frac{1}{2n - 1} - \frac{1}{2n + 1} \big)$, và tổng rút gọn dần thành $\frac12$.
:::

::: solution exr:res-rational-sum-zero
1. Hàm $\frac{1}{P}$ có thặng dư $\frac{1}{P'(z_k)}$ tại $z_k$, và thặng dư của nó tại $\infty$ bằng $0$, vì $n \ge 2$.
2. Hàm $\frac{z^{n-1}}{P(z)}$ có các thặng dư $\frac{z_k^{n-1}}{P'(z_k)}$. Với $|z|$ lớn nó bằng $\frac{1}{cz} + O(z^{-2})$, nên thặng dư của nó tại $\infty$ là $-\frac1c$, và @eq:res-sphere-sum cho khẳng định.
3. Với $z^2 - 1$: $\frac12 - \frac12 = 0$ và $\frac12 + \frac12 = 1$. Với $z^3 - 1$ có các nghiệm $\omega^k$: $\sum \frac{1}{3\omega^{2k}} = 0$ và $\sum \frac{\omega^{2k}}{3\omega^{2k}} = 1$.
:::

::: solution exr:res-sector-cubic
1. Cực điểm duy nhất bên trong là $e^{i\pi/3}$, với thặng dư $\frac{1}{3 e^{2i\pi/3}}$. Trên cung $|f| \le \frac{1}{R^3 - 1}$ và độ dài là $\frac{2\pi R}{3}$, nên tích phân trên cung dần tới $0$.
2. Trên cạnh thứ hai $z^3 = t^3$, nên nó cho $-e^{2\pi i/3} I$. Do đó $(1 - e^{2\pi i/3}) I = \frac{2\pi i}{3 e^{2\pi i/3}}$, và $I = \frac{2\pi i}{3 (e^{2\pi i/3} - e^{4\pi i/3})} = \frac{2\pi i}{3 i\sqrt3} = \frac{2\pi}{3\sqrt3}$.
3. Hàm dưới dấu tích phân chẵn, nên giá trị là $\frac{4\pi}{3\sqrt3}$.
:::

::: solution exr:res-prove-residue-theorem
1. Với $w \notin U$, $n(\Gamma, w) = 0$ và $n(C(a_j, r), w) = 0$, vì $w$ nằm ngoài mỗi đĩa. Với $w = a_i$, $n(\Gamma_0, a_i) = n(\Gamma, a_i) - n(\Gamma, a_i) = 0$, vì đường tròn quanh $a_i$ có chỉ số $1$ quanh $a_i$ và các đường tròn khác có chỉ số $0$ tại đó.
2. Hàm $f$ chỉnh hình trên tập mở $U \setminus S$, và $\Gamma_0$ là một chu trình ở đó. Theo phần 1 và @thm:cint-general, $\oint_{\Gamma_0} f \, dz = 0$.
3. Vậy $\oint_\Gamma f \, dz = \sum_j n(\Gamma, a_j) \oint_{C(a_j, r)} f \, dz = 2\pi i \sum_j n(\Gamma, a_j) \operatorname{Res}(f, a_j)$.
:::

::: solution exr:res-prove-jordan
1. Hàm $h(\theta) = \sin \theta - \frac{2\theta}{\pi}$ lõm, vì $h'' = -\sin \theta \le 0$, và $h(0) = h(\frac{\pi}{2}) = 0$. Một hàm lõm nằm trên dây cung của nó, nên $h \ge 0$.
2. Theo tính đối xứng và phần 1, $\int_0^\pi e^{-R \sin \theta} \, d\theta \le 2\int_0^{\pi/2} e^{-2R\theta/\pi} \, d\theta = \frac{\pi}{R} (1 - e^{-R}) < \frac{\pi}{R}$.
3. Với $a < 0$ và nửa đường tròn dưới $z = R e^{-i\theta}$, $0 \le \theta \le \pi$, ta có $|e^{iaz}| = e^{a R \sin \theta} = e^{-|a| R \sin \theta}$. Chứng minh của @thm:res-jordan-lemma cho $|\int f(z) e^{iaz} \, dz| \le \frac{\pi}{|a|} M(R)$.
:::

::: solution exr:res-prove-keyhole
1. Lấy $\varepsilon$ nhỏ hơn và $R$ lớn hơn môđun của mọi cực điểm. Chu tuyến lỗ khóa có chỉ số $1$ quanh mỗi cực điểm, và hai bờ cho $(1 - e^{2\pi i a}) \int_\varepsilon^R x^{a-1} R(x) \, dx$. Trên $C(0, R)$, hàm dưới dấu tích phân không vượt quá $K R^{a-2}$, và tích phân không vượt quá $2\pi K R^{a-1} \to 0$. Trên $C(0, \varepsilon)$, $R$ bị chặn bởi $K'$, và tích phân không vượt quá $2\pi K' \varepsilon^a \to 0$.
2. Trên bờ trên $z = x + i\delta$ và trên bờ dưới $z = x - i\delta$. Lũy thừa liên tục trên nửa mặt phẳng trên đóng bỏ đi $0$, với các giá trị biên $x^{a-1}$, và phát biểu tương tự đúng ở phía dưới. Trên $[\varepsilon, R]$ sự hội tụ là đều, nên các tích phân hội tụ. Các cung ngắn của $C(0, R)$ và $C(0, \varepsilon)$ gần vết cắt có độ dài dần tới $0$.
3. Cực điểm $-1 = e^{i\pi}$ có cấp $2$. Theo @eq:res-higher-pole, thặng dư là đạo hàm của $z^{a-1}$ tại $-1$, bằng $(a - 1) e^{i\pi(a-2)} = (a - 1) e^{i\pi a}$. Vậy tích phân bằng $\frac{2\pi i (a - 1) e^{i\pi a}}{1 - e^{2\pi i a}} = \frac{2\pi i (a - 1)}{-2i \sin \pi a} = \frac{(1 - a)\pi}{\sin \pi a}$.
:::

::: solution exr:res-zeta-four
1. Ở đây $\frac{\sin w}{w} = 1 - \frac{w^2}{6} + \frac{w^4}{120} - \dots$, và nghịch đảo của nó là $1 + \frac{w^2}{6} + \frac{7w^4}{360} + \dots$. Nhân với $\cos w = 1 - \frac{w^2}{2} + \frac{w^4}{24} - \dots$ để được $w \cot w = 1 - \frac{w^2}{3} - \frac{w^4}{45} - \dots$. Đặt $w = \pi z$ và chia cho $z$.
2. Thặng dư là hệ số của $z^3$ trong $\pi \cot \pi z$, tức là $-\frac{\pi^4}{45}$.
3. Theo @thm:res-series-sum, $\sum_{n \ne 0} \frac{1}{n^4} = \frac{\pi^4}{45}$, và một nửa của nó là $\frac{\pi^4}{90}$.
:::

::: solution exr:res-small-arc
1. Viết $f = \frac{b}{z - c} + g$ với $|g| \le K$ gần $c$. Số hạng thứ nhất cho $\int_{\theta_0}^{\theta_0 + \alpha} i b \, dt = i\alpha b$, và số hạng thứ hai cho nhiều nhất là $\alpha \varepsilon K$.
2. Dùng $[-R, R]$ có vết lõm bởi các nửa đường tròn nhỏ phía trên tại các cực điểm thực, khép lại bằng $S_R$. Các nửa đường tròn chạy theo chiều kim đồng hồ, và mỗi nửa đường tròn cho $-\pi i \operatorname{Res}$ ở giới hạn, theo phần 1 với $\alpha = \pi$. Định lý thặng dư và ước lượng trên cung cho công thức.
3. Thặng dư tại $i$ là $-\frac{1 - i}{4}$, và thặng dư tại $1$ là $\frac12$. Công thức cho $2\pi i \cdot (-\frac{1 - i}{4}) + \frac{\pi i}{2} = -\frac{\pi}{2}$. Với $\frac{1}{(x - 1)(x^2 + 1)} = \frac{1}{2(x - 1)} - \frac{x + 1}{2(x^2 + 1)}$, số hạng thứ nhất có giá trị chính $0$, phần lẻ $\frac{x}{x^2 + 1}$ cho $0$, và $\frac{1}{x^2 + 1}$ cho $\pi$. Vậy giá trị là $-\frac{\pi}{2}$.
:::

::: solution exr:res-gamma-reflection
1. $\Gamma(a) \Gamma(1 - a) = \int_0^\infty \int_0^\infty s^{a-1} t^{-a} e^{-s - t} \, ds \, dt$. Với $s = tx$, $ds = t \, dx$, tích phân bên trong trở thành $\int_0^\infty t^{a-1} x^{a-1} t^{-a} e^{-t(1 + x)} t \, dx$.
2. Các lũy thừa của $t$ triệt tiêu nhau, và định lý Fubini cho các hàm không âm cho phép ta lấy tích phân theo $t$ trước: $\int_0^\infty e^{-t(1 + x)} \, dt = \frac{1}{1 + x}$. Vậy tích bằng $\int_0^\infty \frac{x^{a-1}}{1 + x} \, dx = \frac{\pi}{\sin \pi a}$.
3. Với $a = \frac12$, $\Gamma(\frac12)^2 = \pi$, và $\Gamma(\frac12) > 0$. Phép thế $s = x^2$ cho $\Gamma(\frac12) = \int_0^\infty s^{-1/2} e^{-s} \, ds = 2 \int_0^\infty e^{-x^2} \, dx = \sqrt\pi$, phù hợp với tích phân Gauss.
:::

::: solution exr:res-mitrinovic
1. Trên các cạnh thẳng đứng, $|\sin \pi z| = \cosh \pi y \ge 1$. Trên các cạnh nằm ngang, $|\sin \pi z| \ge \sinh(\pi |y|) \ge \sinh \frac{\pi}{2} > 1$. Hàm $\frac{\pi}{\sin \pi z}$ có thặng dư $(-1)^n$ tại $n$ (@ex:res-cot), và chứng minh của @thm:res-series-sum vẫn đúng.
2. Với $f = \frac{1}{z^2 + 1}$, thặng dư của $\frac{\pi}{(z^2 + 1) \sin \pi z}$ tại $i$ là $\frac{\pi}{2i \sin(i\pi)} = \frac{\pi}{2i \cdot i \sinh \pi} = -\frac{\pi}{2\sinh \pi}$, và tại $-i$ cũng vậy. Vậy tổng bằng $\frac{\pi}{\sinh \pi} \approx 0.2720$.
3. Đặt $R(z) = \frac{1}{(z + 1)(z + 2)}$. Trên bờ dưới $(\log z)^2 = (\ln x + 2\pi i)^2$, nên hai bờ cho $\int_0^\infty (4\pi^2 - 4\pi i \ln x) R(x) \, dx$, và các đường tròn cho $0$ ở giới hạn. Các thặng dư của $(\log z)^2 R$ là $(i\pi)^2 = -\pi^2$ tại $-1$ và $-(\ln 2 + i\pi)^2$ tại $-2$, với tổng $-(\ln 2)^2 - 2\pi i \ln 2$. Nhân với $2\pi i$, ta được $4\pi^2 \ln 2 - 2\pi i (\ln 2)^2$. Phần thực cho $\int R = \ln 2$, và phần ảo cho $4\pi \int R \ln x = 2\pi (\ln 2)^2$.
:::

::: solution exr:res-quadrature-compute
1. Sai số giảm theo cấp số nhân theo $N$. Các cực điểm khác gần nhất nằm cách $e^{i\pi/4}$ một khoảng $\sqrt2$, và sai số vào khoảng $(\frac{1/2}{\sqrt2})^N$, nên $N = 32$ cho sai số dưới $10^{-12}$.
2. Các phần đuôi là $2 \int_L^\infty \frac{\cos x}{1 + x^2} \, dx \approx -\frac{2\sin L}{L^2}$, theo một phép lấy tích phân từng phần. Vậy các sai số có cỡ $10^{-2}$, $10^{-4}$ và $10^{-6}$, với dấu đi theo $\sin L$, trong khi công thức Simpson với lưới mịn thêm vào ít hơn nhiều.
3. Phần đuôi của chuỗi sau $N$ số hạng vào khoảng $\frac{2}{N}$, nên các tổng riêng hội tụ chậm, và $N = 10^4$ cho khoảng bốn chữ số. Các giá trị là $2\pi \coth \frac{\pi}{2} \approx 6.851$, $\pi \coth \pi \approx 3.153$ và $\frac{\pi}{2} \coth 2\pi \approx 1.571$.
:::

::: solution exr:res-lean
1. Trong Lean, $1/0 = 0$, nên số hạng $n = 0$ bằng $0$ và không làm thay đổi tổng.
2. và 3. Bổ đề cho cả hai phát biểu.

```lean
import Mathlib

open Real

example : ∑' n : ℕ, 1 / (n : ℝ) ^ 2 = π ^ 2 / 6 := hasSum_zeta_two.tsum_eq

example : HasSum (fun n : ℕ => 1 / ((n : ℝ) + 1) ^ 2) (π ^ 2 / 6) := by
  have h := hasSum_zeta_two
  rw [← hasSum_nat_add_iff' 1] at h
  simpa using h
```

Bổ đề `hasSum_nat_add_iff'` dời điểm bắt đầu của một tổng và trừ đi các số hạng đầu. Ở đây số hạng đầu bằng $0$, và `simpa` bỏ nó đi.
:::
