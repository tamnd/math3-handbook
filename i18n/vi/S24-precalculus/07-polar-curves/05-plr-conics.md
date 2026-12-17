---
title: "Đường cônic có một tiêu điểm tại cực"
source: content/S24-precalculus/07-polar-curves/05-plr-conics.md
source_hash: "f48abb65"
translator: agent
reviewed_by: ""
---

Trong Chương 5, một đường cônic là tập các điểm $P$ với $PF = e \cdot d(P, \ell)$, với một tiêu điểm $F$, một đường chuẩn $\ell$ và tâm sai $e > 0$ (@def:fdx-conic). Khoảng cách $PF$ là một tọa độ cực nếu cực được đặt tại $F$. @sec:fdx-eccentricity đã tìm ra phương trình $r = \frac{ep}{1 - e\cos\theta}$. Giờ đây khi $r$ được phép âm, ta có thể nói chính xác phương trình đó cho những điểm nào.

## Một phương trình cho ba đường cong

::: theorem thm:plr-conic (Phương trình cực của một đường cônic)
Cho tiêu điểm là cực $O$, cho đường chuẩn là đường thẳng $x = -p$ với $p > 0$, và cho $e > 0$. Đường cônic với tiêu điểm, đường chuẩn và tâm sai này là đường cong trong tọa độ cực
$$ r = \frac{ep}{1 - e\cos\theta}, $$
với các góc $\theta$ thỏa mãn $e\cos\theta \neq 1$. Nếu $e \le 1$ thì bán kính $r$ dương với mọi góc như vậy. Nếu $e > 1$ thì các điểm có $r > 0$ tạo thành nhánh của đường hypebol ở phía tiêu điểm, và các điểm có $r < 0$ tạo thành nhánh còn lại.
:::

::: proof
Cho $P = (x, y)$, và cho $(s, \varphi)$ là một tên bất kỳ của $P$. Khi đó $PF = |s|$ và $x = s\cos\varphi$, và khoảng cách từ $P$ đến đường chuẩn là $|x + p|$. Tên đó thỏa mãn phương trình đúng khi $s(1 - e\cos\varphi) = ep$, tức là khi
$$ s = e(s\cos\varphi + p) = e(x + p). $$
Nếu điều này đúng thì $PF = |s| = e|x + p|$, nên $P$ nằm trên đường cônic. Ngược lại, cho $P$ nằm trên đường cônic, sao cho $|s| = e|x + p|$. Tiêu điểm không nằm trên đường cônic, nên $s \neq 0$, và do đó $x + p \neq 0$. Hai tên $(s, \varphi)$ và $(-s, \varphi + \pi)$ của $P$ cho cùng một $x$, và một trong hai tên có bán kính cùng dấu với $x + p$. Tên đó thỏa mãn $s = e(x + p)$, nên nó thỏa mãn phương trình.

Chứng minh cũng cho thấy dấu của $r$ là dấu của $x + p$. Vậy một điểm có $r > 0$ nằm ở phía $x > -p$ của đường chuẩn, phía có tiêu điểm, và một điểm có $r < 0$ nằm ở phía bên kia. Cho $e \le 1$, và giả sử một điểm của đường cônic có $x + p < 0$. Khi đó $x < -p < 0$, và
$$ PF = e|x + p| \le |x + p| = -x - p < -x \le PF, $$
điều này không thể xảy ra. Vậy với $e \le 1$, mọi điểm đều có $r > 0$. Với $e > 1$, cả hai dấu đều xuất hiện, tại $\theta = \pi$ và tại $\theta = 0$. Theo @thm:fdx-eccentricity, đường cônic là một đường hypebol, và hai nhánh của nó nằm ở hai phía của đường chuẩn.
:::

@fig:plr-conic-derive vẽ hai khoảng cách trong chứng minh với một điểm của một đường elip.

::: figure fig:plr-conic-derive {fig=s24-plr-conic-derive width=0.6}
Đường elip $r = \frac{3/2}{1 - \frac{1}{2}\cos\theta}$, với tiêu điểm $F$ tại cực và đường chuẩn $x = -3$. Điểm $P$ tại $\theta = \frac{\pi}{3}$ có $PF = r = 2$, và khoảng cách từ nó đến đường chuẩn là $r\cos\theta + p = 1 + 3 = 4$, lớn gấp đôi.
:::

::: example ex:plr-half (Đường elip của Chương 5)
Trong @ex:fdx-half, tiêu điểm là $(0, 0)$, đường chuẩn là $x = -3$ và $e = \frac{1}{2}$. Vậy $ep = \frac{3}{2}$, và đường elip là
$$ r = \frac{3/2}{1 - \frac{1}{2}\cos\theta} = \frac{3}{2 - \cos\theta}. $$
Tại $\theta = 0$, $r = 3$, và tại $\theta = \pi$, $r = 1$: các đỉnh là $(3, 0)$ và $(-1, 0)$, nên $2a = 4$, đúng như đã tìm ở đó. Tại $\theta = \frac{\pi}{2}$, $r = \frac{3}{2}$: dây cung đi qua tiêu điểm và vuông góc với trục có độ dài $2ep = 3$.
:::

Phương trình chứa cả ba đường cônic. @fig:plr-conics vẽ chúng với cùng một đường chuẩn. Mẫu số $1 - e\cos\theta$ không nhỏ hơn $1 - e$. Với $e < 1$, nó không bao giờ bằng 0, nên $r$ luôn nằm giữa $\frac{ep}{1 + e}$ và $\frac{ep}{1 - e}$, và đường cong là một đường khép kín. Với $e = 1$, mẫu số chỉ bằng 0 tại $\theta = 0$, và đường parabol chạy ra xa về bên phải. Với $e > 1$, mẫu số bằng 0 tại hai góc có $\cos\theta = \frac{1}{e}$. Gần hai góc đó $|r|$ lớn lên không bị chặn, và @exr:plr-asymptotes chỉ ra rằng hai góc này cho hướng của các đường tiệm cận.

::: figure fig:plr-conics {fig=s24-plr-conics width=0.95}
Các đường cônic $r = \frac{ep}{1 - e\cos\theta}$ với tiêu điểm $F$ tại cực và đường chuẩn $x = -1$. (a) Đường elip với $e = \frac{1}{2}$ và đường parabol với $e = 1$. (b) Đường hypebol với $e = 2$. Nhánh bao quanh $F$ sinh ra từ $r > 0$, và nhánh đậm hơn sinh ra từ $r < 0$, với $-\frac{\pi}{3} < \theta < \frac{\pi}{3}$. Các đường nét đứt là các đường tiệm cận.
:::

::: pitfall pit:plr-directrix-side (Đường chuẩn nằm ở đâu?)
Nhiều sách đặt đường chuẩn ở bên phải, $x = p$, và khi đó phương trình là $r = \frac{ep}{1 + e\cos\theta}$. Một đường chuẩn $y = \pm p$ cho $\sin\theta$ thay cho $\cos\theta$. Trước khi dùng một công thức, hãy kiểm tra nó tại một góc. Với dạng của chúng ta, $\theta = \pi$ cho đỉnh nằm giữa tiêu điểm và đường chuẩn.
:::

## Quỹ đạo

Theo định luật thứ nhất của Kepler, một hành tinh chuyển động trên một đường elip với Mặt Trời tại một tiêu điểm. Đặt Mặt Trời tại cực, và viết quỹ đạo theo bán trục lớn $a$ và tâm sai $e$ của nó.

::: proposition prop:plr-orbit (Phương trình cực của một quỹ đạo)
Đường elip có bán trục lớn $a$, tâm sai $e < 1$, một tiêu điểm tại cực và đường chuẩn ở bên trái là
$$ r = \frac{a(1 - e^2)}{1 - e\cos\theta}. $$
Khoảng cách đến tiêu điểm nhỏ nhất tại $\theta = \pi$, nơi nó bằng $a(1 - e)$, và lớn nhất tại $\theta = 0$, nơi nó bằng $a(1 + e)$.
:::

::: proof
Theo @thm:plr-conic, đường elip là $r = \frac{ep}{1 - e\cos\theta}$, và $r$ nhỏ nhất khi $\cos\theta$ nhỏ nhất, tại $\theta = \pi$, và lớn nhất tại $\theta = 0$. Hai điểm này là các đỉnh nằm trên trục, ở hai phía của tiêu điểm, nên độ dài của trục là
$$ 2a = \frac{ep}{1 + e} + \frac{ep}{1 - e} = \frac{2ep}{1 - e^2}. $$
Do đó $ep = a(1 - e^2)$, và hai khoảng cách là $\frac{a(1 - e^2)}{1 + e} = a(1 - e)$ và $\frac{a(1 - e^2)}{1 - e} = a(1 + e)$.
:::

::: example ex:plr-halley (Khi nào sao chổi Halley ở gần Mặt Trời?)
Sao chổi Halley có $a = 17.8$ au và $e = 0.967$, nên $a(1 - e^2) \approx 17.8 \times 0.0649 \approx 1.155$, và quỹ đạo của nó là
$$ r = \frac{1.155}{1 - 0.967\cos\theta}. $$
Sao chổi ở gần Mặt Trời hơn Trái Đất, vốn cách Mặt Trời 1 au, khi $r < 1$, tức là khi $1 - 0.967\cos\theta > 1.155$, hay $\cos\theta < -0.160$. Điều này đúng với $99.2^\circ < \theta < 260.8^\circ$. Vậy sao chổi ở bên trong quỹ đạo của Trái Đất trong khi nó quay khoảng $162^\circ$ quanh Mặt Trời, gần một nửa vòng quay của nó. Thế nhưng nó chỉ ở đó chưa tới ba tháng trong 75 năm của chu kỳ.
:::

Nhận xét cuối cùng đến từ định luật thứ hai của Kepler: đoạn thẳng nối Mặt Trời với hành tinh quét những diện tích bằng nhau trong những khoảng thời gian bằng nhau. Trong một khoảng thời gian ngắn, hành tinh quay một góc nhỏ $\Delta\theta$, và đoạn thẳng quét một hình quạt mỏng có diện tích khoảng $\frac{1}{2}r^2\Delta\theta$. Nếu các diện tích bằng nhau thì góc nhỏ ở những chỗ $r$ lớn. Vậy một hành tinh quay quanh Mặt Trời nhanh nhất khi nó ở gần nhất, như trong @fig:plr-kepler. Trái Đất, với $e = 0.0167$, quay vào đầu tháng Một nhanh hơn vào đầu tháng Bảy theo hệ số $\left(\frac{1 + e}{1 - e}\right)^2 \approx 1.07$.

::: figure fig:plr-kepler {fig=s24-plr-kepler width=0.45}
Định luật thứ hai của Kepler cho một quỹ đạo với $e = \frac{1}{2}$, Mặt Trời $S$ tại cực. Hai hình quạt được tô có cùng diện tích, nên hành tinh đi qua chúng trong cùng một khoảng thời gian. Gần Mặt Trời, hình quạt ngắn và rộng, còn ở xa thì dài và hẹp.
:::

::: check chk:plr-conics
1. Viết $r = \frac{6}{2 - \cos\theta}$ dưới dạng của @thm:plr-conic. Tìm $e$ và $p$, và gọi tên đường cônic.
2. Tìm các đỉnh của đường hypebol $r = \frac{4}{1 - 3\cos\theta}$ theo tọa độ Descartes. Đỉnh nào có $r$ âm?
3. Sao Hỏa có $a = 227.9$ triệu km và $e = 0.093$. Viết quỹ đạo của nó dưới dạng của @prop:plr-orbit.
:::
