---
title: "Đường Lissajous"
source: content/S24-precalculus/06-parametric-curves/04-pmc-lissajous.md
source_hash: "c8a8ebce"
translator: agent
reviewed_by: ""
---

Treo một con lắc có thể đung đưa theo mọi hướng, kéo nó lệch sang một bên rồi thả ra kèm một cú đẩy. Nó đung đưa tới lui theo hai hướng cùng một lúc, và quỹ đạo của nó là một đường elip. Bây giờ cho hai hướng dao động với nhịp khác nhau, chẳng hạn bằng một con lắc treo vào một con lắc thứ hai. Quỹ đạo trở thành một đường cong uốn lượn tới lui bên trong một hình chữ nhật. Mỗi tọa độ là một sóng, và đường cong là tổng của hai sóng vuông góc với nhau.

::: definition def:pmc-lissajous (Đường Lissajous)
Cho $a > 0$, $b > 0$ và $\varphi$ là các số thực. **Đường Lissajous** với các tần số $a$ và $b$ và pha $\varphi$ là
$$ x = \sin(at + \varphi), \qquad y = \sin(bt). $$
:::

Cả hai tọa độ đều nằm giữa $-1$ và 1, nên đường cong nằm trong hình vuông $-1 \le x \le 1$, $-1 \le y \le 1$. Số $a$ cho biết $x$ dao động tới lui thường xuyên đến đâu, còn $b$ cho biết điều đó với $y$. Những kích thước khác và những phép dời khác cho các đường cong cùng hình dạng trong một hình chữ nhật, nhờ các phép co giãn của @sec:nfo-transformations.

## Các tần số bằng nhau

Khi $a = b = 1$, đường cong $x = \sin(t + \varphi)$, $y = \sin t$ là một đoạn thẳng, một đường elip hoặc một đường tròn, tùy theo $\varphi$. Với $\varphi = 0$ nó là $x = y$: điểm chuyển động tới lui trên đường chéo của hình vuông. Với $\varphi = \frac{\pi}{2}$ nó là $x = \cos t$, $y = \sin t$, đường tròn đơn vị. Ở giữa hai trường hợp đó ta được một đường elip.

::: proposition prop:pmc-equal (Các tần số bằng nhau cho một đường elip)
Đường cong $x = \sin(t + \varphi)$, $y = \sin t$ nằm trên đường cong
$$ x^2 - 2xy\cos\varphi + y^2 = \sin^2\varphi. $$
:::

::: proof
Theo công thức cộng, $x = \sin t\cos\varphi + \cos t\sin\varphi = y\cos\varphi + \cos t\sin\varphi$. Vậy $x - y\cos\varphi = \cos t\sin\varphi$, và $y\sin\varphi = \sin t\sin\varphi$. Bình phương cả hai rồi cộng lại:
$$ (x - y\cos\varphi)^2 + y^2\sin^2\varphi = \sin^2\varphi. $$
Khai triển bình phương thứ nhất và dùng $\cos^2\varphi + \sin^2\varphi = 1$ để được kết quả.
:::

Với $\varphi = \frac{\pi}{4}$, đây là $x^2 - \sqrt{2}\,xy + y^2 = \frac{1}{2}$. Nó có một số hạng $xy$, và $B^2 - 4AC = 2 - 4 < 0$, nên theo quy tắc ở cuối @sec:con-general nó là một đường elip, nghiêng một góc $45^\circ$. Đó là đường cong thứ nhất của @fig:pmc-lissajous.

::: figure fig:pmc-lissajous {fig=s24-pmc-lissajous width=0.95}
Bốn đường Lissajous $x = \sin(at + \varphi)$, $y = \sin(bt)$ trong hình vuông $-1 \le x, y \le 1$. (a) $a = b = 1$, $\varphi = \frac{\pi}{4}$: một đường elip. (b) $a = 1$, $b = 2$, $\varphi = 0$: một hình số tám. (c) $a = 3$, $b = 2$, $\varphi = 0$. (d) $a = 3$, $b = 4$, $\varphi = \frac{\pi}{4}$. Mỗi đường cong chạm cạnh trái và cạnh phải $a$ lần, và chạm cạnh trên và cạnh dưới $b$ lần.
:::

## Tỉ số 1 : 2

Khi $b = 2a$, sóng thẳng đứng nhanh gấp đôi sóng nằm ngang. Pha làm thay đổi hình dạng rất nhiều. Để dùng công thức nhân đôi cho dễ, hãy viết đường cong dưới dạng $x = \cos t$, $y = \cos(2t + \varphi)$, cũng là loại đường cong đó nhưng với đồng hồ bắt đầu chạy ở một thời điểm khác. @fig:pmc-phases vẽ ba pha.

Với $\varphi = 0$ đường cong là $x = \cos t$, $y = \cos 2t$, cung của parabol $y = 2x^2 - 1$ trong @ex:pmc-double, được vạch tới lui. Với $\varphi = \frac{\pi}{2}$ nó là $y = \cos\left(2t + \frac{\pi}{2}\right) = -\sin 2t = -2\sin t\cos t$. Bình phương lên ta được
$$ y^2 = 4x^2(1 - x^2), $$
một hình số tám tự cắt tại gốc tọa độ. Với các pha ở giữa, đường cong là một vòng khép kín tự cắt một lần.

::: figure fig:pmc-phases {fig=s24-pmc-phases width=0.95}
Đường cong $x = \cos t$, $y = \cos(2t + \varphi)$ ứng với ba pha. (a) $\varphi = 0$: một cung của parabol $y = 2x^2 - 1$, được vạch tới lui. (b) $\varphi = \frac{\pi}{4}$. (c) $\varphi = \frac{\pi}{2}$: hình số tám $y^2 = 4x^2(1 - x^2)$.
:::

## Khi nào đường cong khép kín?

Đường cong $x = \sin(at + \varphi)$, $y = \sin(bt)$ khép kín nếu điểm quay lại chỗ nó bắt đầu, chuyển động theo cùng cách như lúc đầu, để từ đó trở đi nó lặp lại. Mỗi tọa độ đều tuần hoàn: $x$ có chu kỳ $\frac{2\pi}{a}$, và $y$ có chu kỳ $\frac{2\pi}{b}$, theo @thm:wav-sinusoid. Đường cong lặp lại tại một thời điểm $T > 0$ khi $T$ là chu kỳ của cả hai.

::: proposition prop:pmc-closed (Tỉ số hữu tỉ làm đường cong khép kín)
Cho $\frac{a}{b} = \frac{p}{q}$ với $p$ và $q$ là các số nguyên dương không có ước chung. Khi đó đường Lissajous lặp lại với chu kỳ
$$ T = \frac{2\pi p}{a} = \frac{2\pi q}{b}. $$
Trong một chu kỳ, $x$ nhận giá trị 1 đúng $p$ lần và giá trị $-1$ đúng $p$ lần, còn $y$ nhận mỗi giá trị 1 và $-1$ đúng $q$ lần.
:::

::: proof
Từ $\frac{a}{b} = \frac{p}{q}$ ta được $qa = pb$, nên $\frac{2\pi p}{a} = \frac{2\pi q}{b}$. Khoảng thời gian $T$ bằng $p$ chu kỳ của $x$ và $q$ chu kỳ của $y$, nên cả hai tọa độ nhận cùng các giá trị tại $t$ và tại $t + T$.

Trong một khoảng thời gian $t_0 \le t < t_0 + T$, góc $at + \varphi$ chạy qua một khoảng có độ dài $aT = 2\pi p$, khoảng này chứa đúng $p$ số có dạng $\frac{\pi}{2} + 2\pi k$ và $p$ số có dạng $-\frac{\pi}{2} + 2\pi k$. Tại các số đó, sin bằng 1 và $-1$. Tương tự, $bt$ chạy qua một khoảng có độ dài $bT = 2\pi q$.
:::

Mệnh đề này cho thấy cách người ta dùng đường Lissajous. Một máy hiện sóng vẽ một đường cong bằng cách dịch một chấm sáng sang ngang theo một tín hiệu điện và lên xuống theo một tín hiệu khác. Nếu hai tín hiệu là các sóng, màn hình hiện lên một đường Lissajous. Hãy đếm số lần nó chạm một cạnh thẳng đứng và một cạnh nằm ngang của hình chữ nhật chứa nó: tỉ số của hai số đếm là tỉ số $a : b$ của các tần số.

::: example ex:pmc-oscilloscope (So sánh hai tần số)
Tín hiệu nằm ngang của một máy hiện sóng có tần số 300 héc. Đường cong trên màn hình chạm cạnh phải 3 lần và chạm cạnh trên 4 lần. Vậy $\frac{a}{b} = \frac{3}{4}$, và tín hiệu thẳng đứng có tần số $300 \cdot \frac{4}{3} = 400$ héc. Đây là đường cong (d) của @fig:pmc-lissajous.
:::

::: pitfall pit:pmc-retraced (Một đường cong vạch tới lui chạm ít lần hơn)
Với một số pha, đường cong chạy tới lui dọc theo một cung, như trong @fig:pmc-phases (a). Khi đó hai đầu của cung nằm ở các góc của hình vuông, nơi một lần chạm cạnh bên cũng là một lần chạm cạnh trên hoặc cạnh dưới. Đếm số lần chạm trên hình vẽ có thể cho tỉ số sai. Hãy thay đổi pha một chút, và đường cong sẽ mở ra thành một vòng mà ta đếm được số lần chạm.
:::

Nếu $\frac{a}{b}$ là số vô tỉ, không có thời điểm $T > 0$ nào là chu kỳ của cả hai tọa độ, và đường cong không bao giờ khép kín. Nó uốn lượn mãi mãi và lấp đầy ngày càng nhiều phần của hình vuông. @exr:pmc-never-closes chứng minh một phần của điều này.

::: check chk:pmc-lissajous
1. $x = \sin\left(t + \frac{\pi}{2}\right)$, $y = \sin t$ là đường cong nào?
2. Tìm chu kỳ của $x = \sin 4t$, $y = \sin 6t$.
3. Trong một chu kỳ, $x = \sin 2t$, $y = \sin 5t$ chạm cạnh phải và cạnh trên của hình vuông chứa nó bao nhiêu lần?
4. Một máy hiện sóng hiện lên một đường cong chạm cạnh phải 4 lần và chạm cạnh trên 3 lần. Tín hiệu nằm ngang có tần số 200 héc. Tín hiệu thẳng đứng có tần số bao nhiêu?
:::
