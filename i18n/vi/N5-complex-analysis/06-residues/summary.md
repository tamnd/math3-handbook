---
title: Tóm tắt
source: content/N5-complex-analysis/06-residues/summary.md
source_hash: "f3849c81"
translator: agent
reviewed_by: ""
---

- Thặng dư của $f$ tại một điểm bất thường cô lập $a$ là hệ số $c_{-1}$ của chuỗi Laurent của nó, và $\oint_{C(a, r)} f \, dz = 2\pi i \operatorname{Res}(f, a)$ (@def:res-residue).
- Tại một cực điểm đơn, thặng dư là $\lim (z - a) f(z)$, và với $f = \frac{g}{h}$ trong đó $h$ có một không điểm đơn, nó là $\frac{g(a)}{h'(a)}$ (@prop:res-simple-pole). Tại một cực điểm cấp $m$, nó đến từ $m - 1$ đạo hàm của $(z - a)^m f$ (@prop:res-higher-pole), hoặc từ một chuỗi ngắn.
- Định lý thặng dư (@thm:res-residue-theorem): $\oint_\Gamma f \, dz = 2\pi i \sum n(\Gamma, a) \operatorname{Res}(f, a)$. Với thặng dư tại $\infty$ (@def:res-residue-infinity), các thặng dư của một hàm hữu tỉ cộng lại bằng $0$ (@thm:res-sphere-sum).
- Tích phân của $R(\cos \theta, \sin \theta)$ trên một chu kỳ trở thành tích phân trên đường tròn đơn vị (@prop:res-trigonometric).
- Với một hàm hữu tỉ có $\deg Q \ge \deg P + 2$, tích phân trên đường thẳng bằng $2\pi i$ nhân với các thặng dư trong nửa mặt phẳng trên, vì tích phân trên cung dần tới $0$ (@prop:res-arc-estimate, @prop:res-rational).
- Bổ đề Jordan (@thm:res-jordan-lemma) chặn tích phân trên cung của $f(z) e^{iaz}$ bởi $\frac{\pi}{a} M(R)$, và cho các tích phân Fourier của hàm hữu tỉ.
- Một cực điểm trên đường thẳng được tránh bằng một nửa đường tròn nhỏ, nửa đường tròn này cho $-\pi i$ nhân với thặng dư của cực điểm khi nó chạy theo chiều kim đồng hồ (@lem:res-small-arc). Điều này chứng minh $\int_0^\infty \frac{\sin x}{x} \, dx = \frac{\pi}{2}$ (@prop:res-dirichlet-integral) và định nghĩa các giá trị chính (@def:res-principal-value).
- Một hình chữ nhật dời tích phân Gauss sang một đường thẳng song song, và cho biến đổi Fourier của nó (@prop:res-gaussian-fourier).
- Chu tuyến lỗ khóa quanh một vết cắt nhánh cho $\int_0^\infty \frac{x^{a-1}}{1 + x} \, dx = \frac{\pi}{\sin \pi a}$ (@prop:res-keyhole).
- Hàm $\pi \cot \pi z$ có thặng dư $1$ tại mỗi số nguyên và bị chặn trên các hình vuông $C_N$, nên $\sum f(n)$ bằng trừ tổng các thặng dư của $\pi f(z) \cot \pi z$ tại các cực điểm của $f$ (@thm:res-series-sum). Điều này cho $\sum \frac{1}{n^2} = \frac{\pi^2}{6}$ (@prop:res-basel).
- Một hình quạt với góc $\frac{\pi}{4}$ cho các tích phân Fresnel $\sqrt{\pi/8}$ (@prop:res-fresnel).
- Một thặng dư có thể được tính bằng số bằng công thức hình thang trên một đường tròn nhỏ, và các tích phân thực có thể được kiểm tra bằng cầu phương (@alg:res-numeric).
