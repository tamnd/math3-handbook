---
title: "Con lắc, các trường xuyên tâm và cộng hưởng"
source: content/C8-classical-mechanics/10-liouville-arnold/08-larn-examples.md
source_hash: "7402ce60"
translator: agent
reviewed_by: ""
---

## Con lắc

Cho $H = \frac12p^2 - \cos q$ trên mặt trụ. Ta dùng $\kappa = \sqrt{(1 + E)/2}$, môđun mà Chương 1 gọi là $k$, và tích phân $K(\kappa) = \int_0^{\pi/2}du/\sqrt{1 - \kappa^2\sin^2u}$ của @eq:nwtn-k.

::: proposition prop:larn-pendulum (Tác dụng của con lắc)
Với $-1 < E < 1$ tác dụng của dao động là
$$ I(E) = \frac8\pi\int_0^{\pi/2}\frac{\kappa^2\cos^2u}{\sqrt{1 - \kappa^2\sin^2u}}\,du , $$ {#eq:larn-pendulum-action}
và $T(E) = 2\pi\,dI/dE = 4K(\kappa)$. Khi $E \to 1$, $I(E) \to 8/\pi = 2.546479\ldots$ Với $E > 1$ mỗi chuyển động quay trong hai chuyển động quay có tác dụng $\frac1{2\pi}\int_{-\pi}^\pi\sqrt{2(E + \cos q)}\,dq$, sai khác dấu, và nó tiến đến $4/\pi$ khi $E \to 1$.
:::

::: proof
Biên độ $A$ có $E = -\cos A$ và $\kappa = \sin(A/2)$. Do tính đối xứng $I = \frac4{2\pi}\int_0^A\sqrt{2(\cos q - \cos A)}\,dq$. Đổi biến $\sin(q/2) = \kappa\sin u$ như trong chứng minh của @prop:nwtn-pendulum-period. Căn trở thành $2\kappa\cos u$, và $dq = 2\kappa\cos u\,du/\sqrt{1 - \kappa^2\sin^2u}$. Điều này cho @eq:larn-pendulum-action. Công thức cho $T$ là @cor:larn-period cùng với @prop:nwtn-pendulum-period.

Hàm dưới dấu tích phân nằm giữa $0$ và $\cos^2u/\sqrt{1 - \sin^2u} = \cos u$ với $0 \le \kappa \le 1$. Vậy nó liên tục theo $(\kappa, u)$ trên $[0, 1] \times [0, \frac\pi2]$, với giá trị $0$ khi $u = \frac\pi2$. Do đó ta có thể đưa giới hạn vào trong tích phân, và giới hạn là $\frac8\pi\int_0^{\pi/2}\cos u\,du = \frac8\pi$. Trong công thức cuối hàm dưới dấu tích phân hội tụ đều đến $\sqrt{2(1 + \cos q)} = 2\cos(q/2)$. Tích phân của nó trên $[-\pi, \pi]$ là $8$.
:::

::: lean prop:larn-pendulum
:::

Vậy diện tích bên trong đường phân lưu là $16$, như trong @eq:hmec-sixteen. Tại đường phân lưu tác dụng nhảy từ $8/\pi$ xuống $4/\pi$, vì đường cong tách thành hai đường cong, mỗi đường bao một nửa diện tích, xuống đến $p = 0$. Không có biến tác dụng-góc nào trên một lân cận của đường phân lưu. Chu kỳ tiến đến vô cùng từ cả hai phía (@fig:larn-pendulum-action, @fig:larn-period).

::: figure fig:larn-pendulum-action {fig=c8-larn-pendulum-action width=0.85}
Tác dụng của con lắc theo năng lượng. Với các dao động nó tăng từ $0$ đến $8/\pi = 2.546479$. Với một chuyển động quay (nét đứt) nó bắt đầu tại $4/\pi = 1.273240$. Độ dốc là $T/(2\pi)$, và nó vô hạn tại $E = 1$.
:::

Tích phân $K$ được tính bằng hai trung bình. Với $0 < b_0 \le a_0$ đặt $a_{j + 1} = \frac12(a_j + b_j)$ và $b_{j + 1} = \sqrt{a_jb_j}$. Cả hai dãy hội tụ đến cùng một giới hạn, trung bình cộng-nhân của $a_0$ và $b_0$. Gauss chứng minh rằng $K(\kappa) = \pi/(2a)$, trong đó $a$ là giới hạn này với $a_0 = 1$, $b_0 = \sqrt{1 - \kappa^2}$ [@cox1984]. N5 có một chứng minh.

::: algorithm alg:larn-agm (Tích phân $K$ bằng hai trung bình)
1. đầu vào: một môđun $\kappa$ với $0 \le \kappa < 1$
2. đặt $a = 1$ và $b = \sqrt{(1 - \kappa)(1 + \kappa)}$
3. chừng nào $a - b > 10^{-15}a$: thay $(a, b)$ bằng $\bigl( \frac12(a + b), \sqrt{ab} \bigr)$, với các giá trị cũ ở vế phải
4. trả về $\pi/(2a)$
:::

```go file=examples/C8/actionangle/actionangle.go region=agm
a, b := 1.0, math.Sqrt((1-x)*(1+x))
n := 0
for a-b > 1e-15*a && n < 60 {
    a, b = (a+b)/2, math.Sqrt(a*b)
    n++
}
return math.Pi / (2 * a), n
```

Hiệu mới là $\frac12(\sqrt a - \sqrt b)^2 \le (a - b)^2/(8b)$. Vậy số chữ số đúng tăng khoảng gấp đôi trong mỗi bước. Với $\kappa = 1$ giá trị đầu là $b = 0$, và $a$ sẽ tiến đến $0$. Ở đó tích phân phân kỳ.

::: example ex:larn-pendulum (Con lắc với biên độ $\pi/2$)
Ở đây $E = 0$ và $\kappa = 1/\sqrt2$. Các trung bình là

| Bước | $a$ | $b$ | $\pi/(2a)$ |
| --- | --- | --- | --- |
| 0 | 1 | 0.7071067812 | 1.570796 |
| 1 | 0.8535533906 | 0.8408964153 | 1.840302 |
| 2 | 0.8472249029 | 0.8472012667 | 1.854049 |
| 3 | 0.8472130848 | 0.8472130848 | 1.854075 |

Vậy $K = 1.854075$ và $T = 4K = 7.416299$. Bây giờ ta dùng các diện tích. @alg:larn-action với $64$ điểm nút và @alg:larn-frequency với $h = 10^{-4}$ cho các giá trị sau:

| $E$ | $I(E)$ | $4K(\kappa)$ | $2\pi\,dI/dE$ |
| --- | --- | --- | --- |
| $-0.9$ | 0.100637 | 6.364014 | 6.364014 |
| $-0.5$ | 0.517316 | 6.743001 | 6.743001 |
| $0$ | 1.078705 | 7.416299 | 7.416299 |
| $0.5$ | 1.711048 | 8.626063 | 8.626063 |
| $0.9$ | 2.330173 | 11.633349 | 11.633349 |

Ngay cả $16$ điểm nút cũng cho tác dụng với sai số dưới $10^{-11}$ cho các năng lượng này.
:::

::: figure fig:larn-period {fig=c8-larn-period width=0.85}
Chu kỳ của con lắc theo năng lượng. Đường cong là $4K(\kappa)$ với các dao động và $2\kappa_1K(\kappa_1)$ có $\kappa_1^2 = 2/(1 + E)$ với các chuyển động quay. Các chấm là $2\pi\,dI/dE$ tính từ các diện tích. Chương trình kiểm tra rằng chúng khớp nhau đến $10^{-6}$. Tại $E = 1$ chu kỳ là vô hạn.
:::

## Các trường xuyên tâm

::: proposition prop:larn-central-frequencies (Các tác dụng và tần số của một trường xuyên tâm) {lean="none: mệnh đề lấy các biến tác dụng-góc từ định lý về chúng, mà định lý đó chưa có trong Lean"}
Trong mặt phẳng, cho $M > 0$, và cho $r_{\min} < r_{\max}$ là các điểm quay lại với $U_{\mathrm{eff}} = E$ và $U_{\mathrm{eff}}' \ne 0$ tại cả hai điểm, và $U_{\mathrm{eff}} < E$ ở giữa chúng. Các trạng thái với $E$, $M$ này và $r_{\min} \le r \le r_{\max}$ tạo thành một xuyến bất biến. Các tác dụng của nó là
$$ I_\theta = M , \qquad I_r = \frac1\pi\int_{r_{\min}}^{r_{\max}}\sqrt{2m\bigl( E - U_{\mathrm{eff}}(r) \bigr)}\,dr . $$ {#eq:larn-radial-action}
Cho $T_r$ là thời gian từ một điểm gần nhất đến điểm gần nhất tiếp theo, và cho $\Delta\theta$ là độ tăng của $\theta$ trong thời gian này. Khi đó các tần số là
$$ \nu_r = \frac{2\pi}{T_r} , \qquad \nu_\theta = \frac{\Delta\theta}{T_r} . $$ {#eq:larn-central-frequencies}
:::

::: proof
Các trạng thái này tạo thành tích của một đường cong kín trong mặt phẳng của $(r, p_r)$ và đường tròn của $\theta$. Tích này compact, liên thông và là một thành phần của một tập mức của $(H, M)$. Theo @ex:larn-central mọi điểm của nó đều chính quy.

Dòng của $M = p_\theta$ cộng $s$ vào $\theta$. Dòng của $H$ trong thời gian $T_r$ đưa $(r, p_r)$ trở lại và cộng $\Delta\theta$ vào $\theta$. Vậy các vectơ $v_r = (T_r, -\Delta\theta)$ và $v_\theta = (0, 2\pi)$ thuộc $\Gamma$, ứng với các tích phân đầu $(H, M)$. Chúng là một cơ sở. Nếu $(\tau_1, \tau_2) \in \Gamma$, thì $(r, p_r)$ trở lại sau thời gian $\tau_1$, nên $\tau_1$ là một bội của $T_r$. Sau khi trừ đi một bội của $v_r$ ta có $\tau_1 = 0$, và khi đó $\tau_2 \in 2\pi\mathbb{Z}$.

Trên đường cong của $v_\theta$ chỉ $\theta$ di chuyển, đúng một vòng, và $I_\theta = \frac1{2\pi}\oint M\,d\theta = M$. Trên đường cong của $v_r$ cặp $(r, p_r)$ chạy một vòng quanh đường cong của nó, và $\theta$ trở lại mà không đi trọn vòng nào. Vậy $2\pi I_r = \oint p_r\,dr$, và đây là hai lần tích phân của $\sqrt{2m(E - U_{\mathrm{eff}})}$. Theo @eq:larn-action-derivative,
$$ dI_r = \frac{T_r}{2\pi}\,dE - \frac{\Delta\theta}{2\pi}\,dM , \qquad dI_\theta = dM . $$ {#eq:larn-central-derivatives}
Thay điều này vào $dE = \nu_r\,dI_r + \nu_\theta\,dI_\theta$ và so sánh các hệ số của $dE$ và $dM$.
:::

::: example ex:larn-rosette (Quỹ đạo hình hoa thị)
Cho $m = 1$, $U = -1/r - 0.05/r^2$, $M = 1.2$ và $E = -0.33$, quỹ đạo của @fig:nwtn-rosette với $r_{\min} = 1$ và $r_{\max} = 67/33$. @alg:larn-action cho $I_r = 0.073331$. Chu kỳ của khoảng cách đến tâm là $T_r = 11.718283$, nên $\nu_r = 0.536187$. Từ @exr:nwtn-rosette, $\Delta\theta = 2\pi\sqrt{72/67}$. Vậy $\nu_\theta/\nu_r = \sqrt{72/67} = 1.036642$ và $\nu_\theta = 0.555834$. Tỉ số này là vô tỉ. Vậy quỹ đạo trù mật trong xuyến của nó, và đường cong trong mặt phẳng trù mật trong vành $1 \le r \le 67/33$ (@fig:larn-central).
:::

::: figure fig:larn-central {fig=c8-larn-central width=0.95}
Quỹ đạo hình hoa thị. (a) Trong mặt phẳng nó lấp đầy vành giữa $r = 1$ và $r = 67/33$. (b) Xuyến với $\theta$ là góc đi vòng dài và đường cong của $(r, p_r)$ là tiết diện, nhìn từ bên cạnh, và một phần của quỹ đạo trên đó. Vành này là xuyến nhìn từ trên xuống.
:::

## Bài toán Kepler

::: proposition prop:larn-kepler-degenerate (Bài toán Kepler suy biến)
Cho $U = -k/r$ với $k > 0$, trong mặt phẳng, và cho $M > 0$ và $-\frac{mk^2}{2M^2} < E < 0$. Khi đó
$$ I_r + I_\theta = \sqrt{\frac{mk^2}{-2E}} , \qquad E(I_r, I_\theta) = -\frac{mk^2}{2(I_r + I_\theta)^2} , \qquad \nu_r = \nu_\theta = \frac{2\pi}T . $$ {#eq:larn-kepler-energy}
Vậy mọi chuyển động trên các xuyến này đều tuần hoàn, và $\det(\partial^2E/\partial I_i\,\partial I_j) = 0$.
:::

::: proof
Theo @thm:nwtn-kepler-orbit quỹ đạo là một elip với tâm lực tại một tiêu điểm, nên $\Delta\theta = 2\pi$ và $T_r = T$. Với $a = k/(-2E)$ và @prop:nwtn-third-law, $T/(2\pi) = \sqrt{ma^3/k} = \sqrt m\,k\,(-2E)^{-3/2}$. Vậy @eq:larn-central-derivatives trở thành
$$ dI_r = \sqrt m\,k\,(-2E)^{-3/2}\,dE - dM = d\bigl( \sqrt m\,k\,(-2E)^{-1/2} - M \bigr) . $$
Tập các cặp $(E, M)$ là liên thông, nên $I_r = \sqrt m\,k\,(-2E)^{-1/2} - M + c$ với một hằng số $c$. Cố định $M$ và cho $E \to -mk^2/(2M^2)$. Quỹ đạo tiến đến một đường tròn. Trong @eq:larn-radial-action khoảng lấy tích phân và hàm dưới dấu tích phân tiến đến $0$, nên $I_r \to 0$. Công thức tiến đến $c$. Vậy $c = 0$. Năng lượng chỉ phụ thuộc $I_r + I_\theta$. Vậy hai đạo hàm riêng của nó bằng nhau, và mọi đạo hàm cấp hai của nó cũng bằng nhau.
:::

::: lean prop:larn-kepler-degenerate
:::

Với quỹ đạo xuyên suốt $m = k = 1$, $E = -0.28$ và $M = 1.2$. Vậy $I_r + I_\theta = 1/\sqrt{0.56} = 1.336306$ và $I_r = 0.136306$. Tần số là $0.56^{3/2} = 0.419066$, tức là $2\pi/14.993321$.

Trong không gian có tác dụng thứ ba. Với tọa độ cầu các tác dụng là $I_r$, $I_\vartheta = M - \lvert M_3\rvert$ và $I_\varphi = M_3$, và năng lượng chỉ phụ thuộc $I_r + I_\vartheta + \lvert I_\varphi\rvert$ [@goldsteinpoolesafko2002, Chapter 10]. Vậy với $M_3 > 0$ cả ba tần số bằng nhau. Trong các góc khác, phần lớn chúng là $0$. Các biến Delaunay của @def:hjac-delaunay có các tác dụng $\Lambda = I_r + I_\vartheta + \lvert I_\varphi\rvert$, $M$ và $M_3$. Trong chúng năng lượng là $-mk^2/(2\Lambda^2)$, và vectơ tần số là $(2\pi/T, 0, 0)$. Cả hai cách mô tả đều đúng. Chúng khác nhau một ma trận trong $\mathrm{GL}_3(\mathbb{Z})$, như trong khẳng định 3 của @thm:larn-liouville-arnold. Trong mặt phẳng phép đổi là $(\varphi_r, \varphi_\theta) \mapsto (\varphi_r, \varphi_\theta - \varphi_r)$, với các tác dụng $(I_r + I_\theta, I_\theta)$.

Sự suy biến này có một lý do. Bài toán Kepler có nhiều tích phân đầu hơn $n$, chẳng hạn vectơ Runge-Lenz (@def:nwtn-runge-lenz), nên các quỹ đạo của nó nằm trên những tập nhỏ hơn các xuyến.

## Cộng hưởng và ánh xạ tần số

::: definition def:larn-resonant (Xuyến cộng hưởng) {lean="none: math3-lean có định nghĩa này cho không gian pha là một tập mở của một không gian vectơ, chưa cho mọi đa tạp symplectic"}
Một xuyến bất biến là một **xuyến cộng hưởng** nếu vectơ tần số của nó là cộng hưởng: $\langle z, \nu\rangle = 0$ với một $z \in \mathbb{Z}^n$ nào đó, $z \ne 0$.
:::

Điều này không phụ thuộc vào cách chọn các góc, vì $\langle z, A\nu\rangle = \langle A^{\mathsf T}z, \nu\rangle$. Trên một xuyến cộng hưởng không quỹ đạo nào trù mật. Với $n = 2$ và $\nu \ne 0$ mọi quỹ đạo của nó đều khép kín.

::: definition def:larn-frequency-map (Ánh xạ tần số)
Trong các biến tác dụng-góc trên $W$ ánh xạ
$$ \nu \colon D \to \mathbb{R}^n , \qquad \nu(I) = \frac{\partial E}{\partial I}(I) $$ {#eq:larn-frequency-map}
là **ánh xạ tần số**. Hệ không suy biến trên $D$ nếu $\det(\partial\nu_i/\partial I_j) = \det(\partial^2E/\partial I_i\,\partial I_j) \ne 0$ tại mỗi điểm của $D$.
:::

::: lean def:larn-frequency-map
:::

::: proposition prop:larn-resonant-dense (Các xuyến cộng hưởng trong một hệ không suy biến)
Cho $n \ge 2$, và cho hệ không suy biến trên $D$. Khi đó tập các $I \in D$ có $\nu(I)$ cộng hưởng trù mật trong $D$ và có độ đo không.
:::

::: proof
Theo @thm:inverse-function ánh xạ $\nu$ là một vi phôi địa phương. Vậy $D$ là hợp đếm được của các hình cầu mở $D_k$ mà trên đó $\nu$ là một vi phôi lên một tập mở. Các vectơ cộng hưởng tạo thành hợp của đếm được các siêu phẳng $\langle z, \nu\rangle = 0$. Hợp này có độ đo không, và theo @prop:pou-measure-zero-invariant nghịch ảnh của nó trong $D_k$ cũng có độ đo không. Nó trù mật trong $\mathbb{R}^n$, vì nó chứa mọi vectơ có các thành phần hữu tỉ. Vậy nghịch ảnh của nó trù mật.
:::

::: lean prop:larn-resonant-dense
:::

Với $n = 1$ tần số cộng hưởng duy nhất là $0$, và tính trù mật không còn đúng.

::: example ex:larn-frequency-maps (Ba hệ)
Các dao động tử không ghép cặp có $E = \sum\nu_jI_j$. Ánh xạ tần số là hằng số, và mọi xuyến đều cộng hưởng hoặc không xuyến nào cộng hưởng. Bài toán Kepler phẳng chỉ có các xuyến cộng hưởng. Trong trường $-k/r + c/r^2$ với $c \ne 0$ hệ không suy biến, như bạn tìm thấy trong @exr:larn-central-actions. Một thay đổi nhỏ của trường là đủ.
:::

@fig:larn-resonance cho thấy các xuyến cộng hưởng của một hệ không suy biến. Mỗi điểm của mặt phẳng các tác dụng là một xuyến. Các xuyến có cùng một cộng hưởng $z$ cho trước nằm trên một đường cong.

::: figure fig:larn-resonance {fig=c8-larn-resonance width=0.95}
Hai dao động tử có các tần số phụ thuộc vào biên độ: $E = I_1 + \frac32I_2 - \frac18(I_1^2 + I_2^2)$. (a) Các xuyến với $\nu_2/\nu_1 = a/b$ có $a, b \le 6$, trong mặt phẳng các tác dụng. Các đường đậm hơn có $a + b$ nhỏ hơn. (b) Ánh xạ tần số đưa chúng thành các đường thẳng qua $0$. Bốn đường trong số đó được ghi $\nu_2/\nu_1$.
:::

Điều gì còn lại của các xuyến này nếu hệ bị nhiễu một chút? Các xuyến cộng hưởng mong manh (@prop:kam-resonance-pendulum), và nhiều xuyến khác tồn tại tiếp (@thm:kam-kam). Điều kiện không suy biến là một giả thiết ở đó (@def:kam-nondegenerate).

::: check chk:larn-examples
1. Tìm $\nu(I)$ cho hạt tự do trên $T^2$ với $H = \frac12(p_1^2 + p_2^2)$. Hệ có không suy biến không? Những xuyến nào cộng hưởng?
2. Vì sao @prop:larn-central-frequencies loại trừ các quỹ đạo tròn?
3. Trường điều hòa $U = \frac12r^2$ trong mặt phẳng có $m = 1$. $\nu_\theta/\nu_r$ là bao nhiêu?
:::
