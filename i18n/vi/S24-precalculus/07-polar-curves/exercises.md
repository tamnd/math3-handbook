---
title: Bài tập
source: content/S24-precalculus/07-polar-curves/exercises.md
source_hash: "7a56ec6d"
translator: agent
reviewed_by: ""
---

::: exercise exr:plr-convert {level=1}
(a) Tìm tọa độ Descartes của các điểm có tọa độ cực $\left(6, \frac{5\pi}{6}\right)$, $\left(2, -\frac{\pi}{4}\right)$ và $(5, 0)$. (b) Tìm tọa độ cực, với $-\pi < \theta \le \pi$, của $(-2, -2)$, $(3, -3\sqrt{3})$ và $(-4, 0)$.
:::

::: exercise exr:plr-names {level=1}
Liệt kê mọi tên $(r, \theta)$ của điểm $(0, 3)$ với $-2\pi \le \theta < 2\pi$, và cho biết tọa độ Descartes của các điểm có tên $\left(-1, \frac{\pi}{6}\right)$ và $\left(-3, -\frac{\pi}{2}\right)$.
:::

::: exercise exr:plr-equations {level=1}
Viết dưới dạng tọa độ Descartes, và gọi tên đường cong: (a) $r = 5$; (b) $\theta = \frac{\pi}{3}$; (c) $r = 6\sin\theta$; (d) $r\sin\theta = 2$. Viết dưới dạng cực: (e) $x^2 + y^2 = 4x$; (f) $x = 3$; (g) $y = -x$.
:::

::: exercise exr:plr-table {level=1}
Lập bảng giá trị của $r = 2 + 2\sin\theta$ với $\theta = 0, \frac{\pi}{4}, \frac{\pi}{2}, \dots, \frac{7\pi}{4}$ và phác họa đường cong. Đó là đường hình tim nào, và nó đã được quay một góc bao nhiêu?
:::

::: exercise exr:plr-petals {level=1}
Các đường hoa hồng $r = \cos 5\theta$, $r = 4\sin 4\theta$ và $r = \cos 10\theta$ có bao nhiêu cánh? Viết phương trình của một đường hoa hồng có 8 cánh và của một đường hoa hồng có 9 cánh.
:::

::: exercise exr:plr-triangle {level=2}
Chứng minh rằng tam giác có các đỉnh $O$, $(r_1, \theta_1)$ và $(r_2, \theta_2)$, với $r_1, r_2 > 0$, có diện tích $\frac{1}{2}r_1r_2|\sin(\theta_2 - \theta_1)|$. Tìm các cạnh và diện tích của tam giác có các đỉnh $O$, $\left(4, \frac{\pi}{6}\right)$ và $\left(6, \frac{\pi}{2}\right)$.
:::

::: exercise exr:plr-circle-general {level=2}
Cho $a$ và $b$ là các số không đồng thời bằng 0. Chứng minh rằng $r = 2a\cos\theta + 2b\sin\theta$ là đường tròn tâm $(a, b)$ đi qua cực.
:::

::: exercise exr:plr-directrix-right {level=2}
Cho tiêu điểm là cực và $e > 0$. Chứng minh rằng đường cônic có đường chuẩn $x = p$, $p > 0$, là $r = \frac{ep}{1 + e\cos\theta}$, và đường cônic có đường chuẩn $y = -p$ là $r = \frac{ep}{1 - e\sin\theta}$.
:::

::: exercise exr:plr-identify {level=2}
Với mỗi đường cônic, hãy tìm $e$ và $p$, gọi tên nó, và tìm các đỉnh của nó theo tọa độ Descartes: (a) $r = \frac{8}{4 + 3\cos\theta}$; (b) $r = \frac{5}{2 - 2\cos\theta}$; (c) $r = \frac{3}{1 + 2\cos\theta}$. Dùng @exr:plr-directrix-right khi cần.
:::

::: exercise exr:plr-cardioid-chord {level=2}
Chứng minh rằng mọi dây cung của đường hình tim $r = a(1 + \cos\theta)$ đi qua cực đều có độ dài $2a$.
:::

::: exercise exr:plr-mercury {level=2}
Sao Thủy có $a = 57.9$ triệu km và $e = 0.206$. Viết quỹ đạo của nó dưới dạng cực, và dùng định luật thứ hai của Kepler để so sánh tốc độ quay quanh Mặt Trời của nó tại điểm gần nhất và tại điểm xa nhất.
:::

::: exercise exr:plr-lemniscate {level=3}
Cho $a > 0$, $F_1 = (-a, 0)$ và $F_2 = (a, 0)$. Chứng minh rằng tập các điểm $P$ với $PF_1 \cdot PF_2 = a^2$ là đường cong trong tọa độ cực $r^2 = 2a^2\cos 2\theta$, đường lemniscate Bernoulli. Nó vượt qua những phép thử đối xứng nào?
:::

::: exercise exr:plr-cardioid-area {level=3}
Chứng minh rằng với đường hình tim $r = 1 + \cos\theta$, tổng hình quạt $S_N$ của @sec:plr-roses bằng $\frac{3\pi}{2}$ với mọi $N \ge 3$. Diện tích của đường hình tim $r = a(1 + \cos\theta)$ là bao nhiêu?
:::

::: exercise exr:plr-rose-cartesian {level=3}
Chứng minh rằng đường hoa hồng $r = \cos 2\theta$ là tập các điểm $(x, y)$ với $(x^2 + y^2)^3 = (x^2 - y^2)^2$.
:::

::: exercise exr:plr-asymptotes {level=4}
Cho $e > 1$, và cho $\alpha$ là góc với $0 < \alpha < \frac{\pi}{2}$ và $\cos\alpha = \frac{1}{e}$. Chứng minh rằng $\tan\alpha = \sqrt{e^2 - 1}$, và số này bằng $\frac{b}{a}$ đối với đường hypebol $r = \frac{ep}{1 - e\cos\theta}$, với $a$ và $b$ như trong @thm:fdx-eccentricity. Giải thích vì sao các đường tiệm cận của đường hypebol chỉ theo các hướng $\pm\alpha$.
:::

::: exercise exr:plr-doubling-spiral {level=4}
Đường xoắn ốc $r = 2^{\theta/(2\pi)}$, với mọi số thực $\theta$, là một đường xoắn ốc lôgarit. (a) Chứng minh rằng trên mỗi tia xuất phát từ cực, các điểm của nó có khoảng cách đến cực tăng gấp đôi từ điểm này sang điểm kế tiếp, và chúng tiến gần cực tùy ý. (b) Chứng minh rằng quay đường xoắn ốc một góc $\beta$ bất kỳ cho cùng đường cong với phép phóng to nó từ cực theo hệ số $2^{-\beta/(2\pi)}$.
:::

## Cùng thảo luận

1. Một người bạn nói rằng một điểm có một cặp tọa độ cực, cũng như nó có một cặp tọa độ Descartes. Hãy đưa ra lý lẽ ủng hộ và phản đối việc dùng nhiều tên và bán kính âm.
2. Với những câu hỏi nào thì tọa độ cực tốt hơn tọa độ Descartes, và với những câu hỏi nào thì kém hơn? Hãy nghĩ đến một màn hình radar, một bản đồ thành phố, một bảng phi tiêu và một bàn cờ vua.

Dự án: Vẽ các đường cong $r = \cos\left(\frac{p}{q}\theta\right)$ bằng phần mềm vẽ đồ thị với các phân số như $\frac{1}{2}$, $\frac{2}{3}$ và $\frac{5}{3}$. Tìm xem $\theta$ phải chạy bao xa trước khi mỗi đường cong khép kín, và đoán một quy tắc theo $p$ và $q$. Sau đó thử với $\sqrt{2}$.
