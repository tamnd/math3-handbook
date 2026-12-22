---
title: "Biến đổi Laplace"
source: content/C6-signal-processing/05-z-transform/09-ztrf-laplace.md
source_hash: "037ab918"
translator: agent
reviewed_by: ""
---

Không chương nào về sau cần mối liên hệ này với N4, cuốn sách về phương trình vi phân.

## Hai ánh xạ từ nửa mặt phẳng đến hình tròn {#sec:ztrf-link-n4 link=N4}

Trong N4 một hàm nhân quả $v(t)$ có biến đổi Laplace $V(s) = \int_0^\infty v(t) e^{-st}\, dt$ (@def:lsys-laplace), và hàm truyền @eq:lsys-transfer của một mạch điện ổn định có các cực điểm nằm trong $\operatorname{Re} s < 0$. Hãy lấy mẫu tại các thời điểm $nT$. Hàm $e^{s_0 t}$ có biến đổi $\frac{1}{s - s_0}$, và các mẫu $e^{s_0 T n}$ của nó có biến đổi z là $\frac{1}{1 - e^{s_0 T}/z}$. Vậy phép lấy mẫu đưa cực điểm $s_0$ đến $z = e^{s_0 T}$. Ánh xạ $z = e^{sT}$ đưa nửa mặt phẳng bên trái vào hình tròn bỏ đi điểm $0$, nhưng nó không đơn ánh. Các điểm $s$ và $s + \frac{2\pi i}{T}$ đi đến cùng một $z$. Đây là sự gập của Chương 2.

Biến đổi song tuyến tính là một ánh xạ khác. Khi lấy $\frac T2$ làm đơn vị thời gian, nó là $z = \frac{1 + sT/2}{1 - sT/2} = 1 + sT + \frac{(sT)^2}{2} + \frac{(sT)^3}{4} + \cdots$, khớp với $e^{sT}$ đến bậc 2. Bạn được ánh xạ này khi thay các tích phân trong các phương trình của mạch điện bằng [[trapezoidal-rule|công thức hình thang]]. Nó đơn ánh, nên không có gì bị gập, nhưng nó uốn các tần số. Với mạch điện của Mục 1.8 và $T/RC = 0.1$, cực điểm có được từ phép lấy mẫu là $e^{-0.1} = 0.90484$ (@prop:ltis-rc-sampled), còn cực điểm có được từ biến đổi song tuyến tính là $\frac{0.95}{1.05} = 0.90476$.
