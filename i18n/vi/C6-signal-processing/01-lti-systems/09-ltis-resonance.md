---
title: "Phương trình vi phân và cộng hưởng"
source: content/C6-signal-processing/01-lti-systems/09-ltis-resonance.md
source_hash: "94e8b07b"
translator: agent
reviewed_by: ""
---

Không chương nào về sau cần mối liên hệ này với N4, cuốn sách về phương trình vi phân.

## Cộng hưởng nhìn như một độ lợi {#sec:ltis-link-n4 link=N4}

N4 giải một phương trình như @eq:ltis-rc bằng biến đổi Laplace $V(s) = \int_0^\infty v(t)\, e^{-st}\, dt$ (@def:lsys-laplace). Biến đổi này biến đạo hàm thành một phép nhân, $\mathcal{L}[v'](s) = sV(s) - v(0)$ (@thm:lsys-laplace-derivative). Vậy phương trình của mạch điện từ thời điểm $0$ trở thành $V(s) = \frac{U(s) + RC\, v(0)}{1 + RC\, s}$. Thừa số $H(s) = \frac{1}{1 + RC\, s}$ là hàm truyền của @eq:lsys-transfer. Trên trục ảo, tại $s = 2\pi i \xi$, nó là đáp ứng tần số @eq:ltis-rc-frequency.

Khi mắc nối tiếp thêm một cuộn dây, phương trình có thêm một đạo hàm cấp hai và có dạng $y'' + c\, y' + \omega_0^2\, y = \omega_0^2\, u$, tức dạng của một vật gắn vào lò xo với hệ số ma sát $c$. Với $u = \cos \omega t$, độ lợi bằng $\omega_0^2$ lần biên độ trong @prop:lsys-resonance. Với $\omega_0 = 1$ và $c = 0.25$, nó có một đỉnh $4.03$ ở gần $\omega = \omega_0$: một âm ở đó đi ra lớn gấp bốn lần lúc đi vào. Vậy cộng hưởng của N4 là một đỉnh nhọn của một đáp ứng tần số.

Mạch chỉ có một tụ điện không có đỉnh. Một bộ lọc đệ quy dùng hai đầu ra cũ thì có thể có, và Chương 5 đặt đỉnh đó tại một tần số được chọn.
