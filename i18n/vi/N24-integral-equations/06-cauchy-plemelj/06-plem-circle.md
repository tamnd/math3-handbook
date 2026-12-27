---
title: "Đường tròn và các mật độ bình phương khả tích"
source: content/N24-integral-equations/06-cauchy-plemelj/06-plem-circle.md
source_hash: "d5c9a7b6"
translator: agent
reviewed_by: ""
---

## Đường tròn

Cho $\Gamma$ là đường tròn đơn vị với $\gamma(s) = e^{is}$. Với $n \ge 0$, hàm $\tau^n$ là giá trị biên của $z^n$ trong $D$. Với $n < 0$, hàm này là giá trị biên của $z^n$ ở miền ngoài, với giới hạn 0 tại $\infty$. Vậy theo @thm:plem-boundary-values,
$$ S e^{ins} = \begin{cases} e^{ins} & \text{nếu } n \ge 0 , \\ -e^{ins} & \text{nếu } n < 0 . \end{cases} $$ {#eq:plem-circle}
Ở đây ta viết các hàm trên đường tròn như các hàm của $s$. Trên chuỗi Fourier, $S$ tác động như một nhân tử với các giá trị 1 và $-1$. Toán tử này không làm thay đổi chuẩn $L^2$, và tính chất đó sẽ cho ta lý thuyết trong $L^2$. Trước hết ta viết $S$ theo tham số. Với $\tau = e^{i\sigma}$ và $t = e^{is}$, ta có
$$ \frac{d\tau}{\tau - t} = \frac{i e^{i\sigma}}{e^{i\sigma} - e^{is}} \, d\sigma = \frac{i e^{i(\sigma - s)/2}}{e^{i(\sigma - s)/2} - e^{-i(\sigma - s)/2}} \, d\sigma = \frac12 \left( \cot \frac{\sigma - s}{2} + i \right) d\sigma . $$ {#eq:plem-cot}
Hàm $\cot \frac{\sigma - s}{2}$ là **nhân Hilbert**. Hàm này tuần hoàn và lẻ theo $\sigma - s$, và ở gần 0 có dáng điệu như $\frac{2}{\sigma - s}$.

::: proposition prop:plem-hilbert-kernel (Nhân Hilbert) {lean="none: thư viện không có tích phân theo giá trị chính"}
Cho $f(\sigma) = \varphi(\gamma(\sigma))$ với $\varphi \in C^\alpha(\Gamma)$, $0 < \alpha \le 1$. Các giá trị chính được lấy với phần bỏ ra $|\sigma - s| \le \varepsilon$.

1. Trên đường tròn đơn vị,
$$ (S\varphi)(e^{is}) = \frac{1}{2\pi i} \operatorname{PV} \int_{-\pi}^\pi f(\sigma) \cot \frac{\sigma - s}{2} \, d\sigma + \frac{1}{2\pi} \int_{-\pi}^\pi f(\sigma) \, d\sigma . $$ {#eq:plem-circle-kernel}
2. Với mỗi đường cong kín $\Gamma$ thuộc lớp $C^2$, hàm
$$ w(s, \sigma) = \frac{\gamma'(\sigma)}{\gamma(\sigma) - \gamma(s)} - \frac12 \cot \frac{\sigma - s}{2} $$ {#eq:plem-difference-kernel}
có một mở rộng liên tục lên $\mathbb{R}^2$. Hàm này có chu kỳ $2\pi$ theo cả hai biến, và $w(s, s) = \frac{\gamma''(s)}{2 \gamma'(s)}$. Vậy
$$ (S\varphi)(\gamma(s)) = \frac{1}{2\pi i} \operatorname{PV} \int_{-\pi}^\pi f(\sigma) \cot \frac{\sigma - s}{2} \, d\sigma + \frac{1}{\pi i} \int_{-\pi}^\pi w(s, \sigma) f(\sigma) \, d\sigma . $$ {#eq:plem-curve-kernel}
:::

::: proof
Theo @prop:plem-principal-value, phần bỏ ra theo tham số cho cùng giá trị chính như phần bỏ ra theo khoảng cách. Vậy phần 1 là @eq:plem-cot, và @eq:plem-curve-kernel là @eq:plem-difference-kernel. Còn phải chỉ ra rằng $w$ liên tục.

Đặt $u = \sigma - s$ và $q(s, u) = \int_0^1 \gamma'(s + \theta u) \, d\theta$, khi đó $\gamma(\sigma) - \gamma(s) = u \, q(s, u)$. Lấy đạo hàm công thức này theo $u$, ta được $\gamma'(\sigma) = q + u \, \partial_u q$ với $\partial_u q(s, u) = \int_0^1 \theta \, \gamma''(s + \theta u) \, d\theta$. Do đó với $0 < |u| < 2\pi$
$$ w(s, \sigma) = \frac{q + u \, \partial_u q}{u \, q} - \frac12 \cot \frac u2 = \frac{\partial_u q(s, u)}{q(s, u)} - \left( \frac12 \cot \frac u2 - \frac1u \right) . $$
Các hàm $q$ và $\partial_u q$ liên tục, vì $\gamma''$ liên tục, và $q \ne 0$ với $|u| < 2\pi$. Biểu thức trong ngoặc cuối cùng là một hàm liên tục của $u$ với $|u| < 2\pi$, có giá trị 0 tại 0. Vậy $w$ liên tục với $|\sigma - s| < 2\pi$, và $w(s, s) = \frac{\gamma''(s)/2}{\gamma'(s)}$. Do tính tuần hoàn, điều này đúng ở mọi nơi.
:::

Vậy chỉ cần $\gamma$ có hai đạo hàm là hiệu của $S$ và toán tử của đường tròn đã trở thành một toán tử có nhân liên tục.

::: example ex:plem-ellipse-kernel (Elip)
Cho $\gamma(s) = 2 \cos s + i \sin s = \frac32 e^{is} + \frac12 e^{-is}$. Với $v = e^{is}$ và $w_1 = e^{i\sigma}$, ta có $\gamma(\sigma) - \gamma(s) = (w_1 - v) \big( \frac32 - \frac{1}{2 v w_1} \big)$ và $\gamma'(\sigma) = i \big( \frac32 w_1 - \frac{1}{2w_1} \big)$. Một phép tính ngắn cho
$$ w(s, \sigma) = \frac i2 + \frac{i}{3 e^{i(s + \sigma)} - 1} . $$
Số hạng thứ nhất là số hạng của đường tròn. Số hạng thứ hai là ảnh hưởng của hình dạng đường cong (@fig:plem-cot). Môđun của số hạng này không vượt quá $\frac12$, trong khi nhân Hilbert không bị chặn.
:::

::: figure fig:plem-cot {fig=n24-plem-cot width=0.95}
Bên trái: nhân $\frac12 \cot \frac u2$ của đường tròn theo $u = \sigma - s$. Bên phải: phần thực và phần ảo của hiệu $\frac{i}{3 e^{i(s + \sigma)} - 1}$ giữa elip và đường tròn, với $s = 1$ và với một thang khác.
:::

## Một công thức cầu phương

Một giá trị chính có kỳ dị lẻ thì dễ tính với các nút nằm đối xứng quanh điểm kỳ dị: các số hạng lớn triệt tiêu theo từng cặp. Các nút $\sigma_j = \frac{2\pi j}{n}$ với $j - i$ lẻ nằm đối xứng quanh $\sigma_i$, và $\sigma_i$ không phải là một trong các nút đó.

::: algorithm alg:plem-singular (Toán tử kỳ dị với các bước bằng nhau)
Đầu vào: đường cong `c`, mật độ `phi` và một số chẵn $n$. Đầu ra: các xấp xỉ của $S\varphi$ tại $n$ điểm $\gamma \big( \frac{2\pi i}{n} \big)$. Với điểm thứ $i$, công thức dùng các nút $j$ có $j - i$ lẻ, với trọng số $\frac{4\pi}{n}$. Đây là hàm `S` của gói `examples/N24/cauchy`.

```go file=examples/N24/cauchy/cauchy.go region=singular
h := 2 * math.Pi / float64(n)
t, w := make([]complex128, n), make([]complex128, n)
for j := range t {
    s := float64(j) * h
    t[j] = c.G(s)
    w[j] = phi(t[j]) * c.D(s) * complex(2*h, 0) / (1i * math.Pi)
}
out := make([]complex128, n)
for i := range out {
    for j := 0; j < n; j++ {
        if (j+i)%2 == 1 {
            out[i] += w[j] / (t[j] - t[i])
        }
    }
}
return out
```
:::

Trên đường tròn, công thức này đúng tuyệt đối với $\tau^k$ khi $-\frac n2 \le k < \frac n2$. Với elip của @ex:plem-distances và $\varphi = \operatorname{Re} \tau$, @eq:plem-ellipse cho $S\varphi = \Phi^+ + \Phi^- = \frac23 \sqrt{t^2 - 3}$. Sai số lớn nhất tại các nút là

| $n$ | 8 | 16 | 32 | 64 |
| --- | --- | --- | --- | --- |
| sai số | $8.1 \cdot 10^{-2}$ | $1.0 \cdot 10^{-3}$ | $1.5 \cdot 10^{-7}$ | $1.5 \cdot 10^{-14}$ |

## Các mật độ trong $L^2$

Gọi $L^2(\Gamma)$ là không gian các hàm bình phương khả tích trên $\Gamma$ đối với độ dài $ds = |d\tau|$. Theo tham số, chuẩn là $\int_0^{2\pi} |f(\sigma)|^2 \, |\gamma'(\sigma)| \, d\sigma$. Vì $|\gamma'|$ có giá trị nhỏ nhất dương và giá trị lớn nhất hữu hạn, chuẩn này tương đương với chuẩn của $f$ trong $L^2(0, 2\pi)$. Với $\varphi \in L^2(\Gamma)$, tích phân Cauchy $C\varphi$ xác định ở ngoài $\Gamma$, vì $\varphi$ khả tích. Nhưng $S\varphi$ và các giới hạn của $C\varphi$ cần một ý nghĩa mới.

::: theorem thm:plem-l2 (Toán tử kỳ dị trên các hàm bình phương khả tích) {lean="none: mới; thư viện không có toán tử tích phân kỳ dị trên đường cong"}
1. Có đúng một toán tử bị chặn $S$ trên $L^2(\Gamma)$ trùng với @eq:plem-singular trên $C^\alpha(\Gamma)$ với mỗi $0 < \alpha \le 1$. Toán tử này thỏa mãn $S^2 = I$ và @eq:plem-pairing. Trên đường tròn đơn vị, toán tử này là unita.
2. Cho $\varphi \in L^2(\Gamma)$, và đặt $\Phi = C\varphi$, $\Phi_\rho(s) = \Phi(\gamma(s) + i\rho \gamma'(s))$. Khi đó trong $L^2(0, 2\pi)$
$$ \Phi_\rho \to \tfrac12 \varphi + \tfrac12 S\varphi \quad (\rho \to 0+) , \qquad \Phi_\rho \to -\tfrac12 \varphi + \tfrac12 S\varphi \quad (\rho \to 0-) , $$ {#eq:plem-l2-limits}
trong đó $\varphi$ và $S\varphi$ được xem là các hàm của tham số.
3. Với $\varphi \in L^2(\Gamma)$, ta có $S\varphi = \varphi$ khi và chỉ khi $C\varphi = 0$ ở miền ngoài, và $S\varphi = -\varphi$ khi và chỉ khi $C\varphi = 0$ trong $D$.
:::

::: proof
Ý tưởng là so sánh $\Gamma$ với đường tròn đơn vị. Ở đó mọi thứ đều là chuỗi Fourier, và hiệu của hai nhân bị chặn. Các đa thức lượng giác theo tham số thuộc $C^1(\Gamma)$, nên $C^\alpha(\Gamma)$ trù mật trong $L^2(\Gamma)$ với mỗi $\alpha$ (@thm:ltwo-riesz-fischer).

*Phần 1.* Gọi $S_0$ là toán tử @eq:plem-circle-kernel của đường tròn, và cho $f$ là một hàm Hölder có chu kỳ $2\pi$. Theo @eq:plem-pairing cho đường tròn, với $\psi(\tau) = \tau^{-n-1}$, $d\tau = i\tau \, d\sigma$ và @eq:plem-circle, các hệ số Fourier thỏa mãn
$$ \widehat{S_0 f}(n) = \frac{1}{2\pi i} \int (S_0 f)(\tau) \, \tau^{-n-1} \, d\tau = -\frac{1}{2\pi i} \int f(\tau) \, (S_0 \psi)(\tau) \, d\tau = \begin{cases} \hat f(n) & \text{nếu } n \ge 0 , \\ -\hat f(n) & \text{nếu } n < 0 . \end{cases} $$
Vậy $\lVert S_0 f \rVert = \lVert f \rVert$ trong $L^2(0, 2\pi)$, và $S_0$ mở rộng được thành một toán tử unita. Theo @eq:plem-circle-kernel và @eq:plem-curve-kernel, toán tử $S$ của $\Gamma$, viết theo tham số, là
$$ S f(s) = S_0 f(s) + \frac{1}{\pi i} \int_{-\pi}^\pi \big( w(s, \sigma) - \tfrac i2 \big) f(\sigma) \, d\sigma . $$ {#eq:plem-compare}
Tích phân cuối cùng có nhân liên tục, nên là một toán tử bị chặn trên $L^2(0, 2\pi)$. Do đó $\lVert Sf \rVert \le B \lVert f \rVert$ với các hàm Hölder $f$. Vì các hàm này trù mật, $S$ có đúng một mở rộng bị chặn lên $L^2(\Gamma)$. Các đẳng thức $S^2 = I$ và @eq:plem-pairing đúng với các hàm Hölder có $\alpha < 1$, và cả hai vế đều liên tục trong $L^2$, nên các đẳng thức này đúng với mọi hàm trong $L^2(\Gamma)$.

*Phần 2.* Với $0 < |\rho| \le \rho_0$, ta định nghĩa $T_\rho$ bởi
$$ T_\rho f(s) = \Phi_\rho(s) = \frac{1}{2\pi i} \int_{-\pi}^\pi \frac{\gamma'(\sigma)}{\gamma(\sigma) - z_\rho(s)} \, f(\sigma) \, d\sigma . $$
Ta chỉ ra rằng $\lVert T_\rho \rVert \le B$ với một số $B$ không phụ thuộc vào $\rho$. Gọi $T_\rho^0$ là toán tử này cho đường tròn đơn vị, với $|\rho| < 1$. Ở đó $z_\rho(s) = e^{is} + i\rho \cdot i e^{is} = (1 - \rho) e^{is}$. Theo công thức Cauchy, $T_\rho^0 e^{ins} = (1 - \rho)^n e^{ins}$ với $\rho > 0$ và $n \ge 0$, và biểu thức này bằng 0 với $\rho > 0$ và $n < 0$. Với $\rho < 0$, biểu thức này bằng 0 nếu $n \ge 0$, và bằng $-(1 - \rho)^n e^{ins}$ nếu $n < 0$. Mọi thừa số này có môđun không vượt quá 1, nên $\lVert T_\rho^0 \rVert \le 1$. Ta dùng @lem:plem-comparison cho $\Gamma$ và cho đường tròn. Hiệu của mỗi nhân trong hai nhân này với $\frac{1}{\sigma - s - i\rho}$ là một hàm bị chặn nếu $|\sigma - s| \le \pi$ và $|\rho|$ nhỏ. Vậy nhân của $T_\rho - T_\rho^0$ bị chặn bởi một số không phụ thuộc vào $\rho$. Theo phép thử Schur (@prop:bop-schur), các chuẩn $\lVert T_\rho - T_\rho^0 \rVert$ bị chặn, và do đó các chuẩn $\lVert T_\rho \rVert$ cũng bị chặn.

Với một hàm Hölder $f$, từ @eq:plem-rate suy ra rằng @eq:plem-l2-limits đúng, thậm chí đúng đều theo $s$. Với $f \in L^2(0, 2\pi)$ và $\eta > 0$, ta chọn một hàm Hölder $g$ có $\lVert f - g \rVert \le \eta$. Khi đó với $\rho > 0$
$$ \lVert T_\rho f - \tfrac12 (f + Sf) \rVert \le \lVert T_\rho (f - g) \rVert + \lVert T_\rho g - \tfrac12 (g + Sg) \rVert + \tfrac12 \lVert (I + S)(g - f) \rVert . $$
Số hạng đầu và số hạng cuối không vượt quá $B' \eta$ với một số $B'$ cố định, và số hạng giữa tiến tới 0. Với $\rho < 0$, ta lập luận tương tự.

*Phần 3.* Nếu $C\varphi = 0$ ở miền ngoài, thì giới hạn thứ hai trong @eq:plem-l2-limits bằng 0, nên $S\varphi = \varphi$. Ngược lại, giả sử $S\varphi = \varphi$, và cho $\varphi_j$ là các hàm Hölder với số mũ $\alpha < 1$ và $\varphi_j \to \varphi$ trong $L^2(\Gamma)$. Khi đó $\psi_j = P_+ \varphi_j$ thỏa mãn $S\psi_j = \psi_j$, nên $C\psi_j = 0$ ở miền ngoài theo @thm:plem-boundary-values. Ngoài ra $\psi_j \to P_+ \varphi = \varphi$ trong $L^2(\Gamma)$. Với một điểm $z \notin \Gamma$ cố định, số $(C\varphi)(z)$ phụ thuộc liên tục vào $\varphi$ trong $L^2(\Gamma)$. Vậy $(C\varphi)(z) = \lim (C\psi_j)(z) = 0$ với $z$ thuộc miền ngoài. Khẳng định thứ hai được chứng minh tương tự với $P_-$.
:::

Ý nghĩa của $\Phi^\pm$ trong phần 2 là một giới hạn theo trung bình dọc theo các đường cong $s \mapsto z_\rho(s)$. Các giới hạn tại hầu khắp mọi điểm cũng tồn tại, nhưng ta không cần đến chúng.

Theo @thm:cst-hilbert-schmidt-kernel, toán tử tích phân trong @eq:plem-compare thậm chí là một toán tử Hilbert-Schmidt, nên là toán tử compact. Chương 7 dùng điều này: sai khác một toán tử compact, $S$ là cùng một toán tử trên mọi đường cong kín thuộc lớp $C^2$.

## Các mật độ và đường cong tổng quát hơn

Ta phát biểu các kết quả sau mà không chứng minh.

- *Các mật độ trong $L^p$.* Marcel Riesz đã chứng minh rằng $S$ trên đường tròn có một mở rộng bị chặn lên $L^p$ với $1 < p < \infty$ [@riesz1928]. Theo @eq:plem-compare, điều này cũng đúng với mỗi đường cong kín thuộc lớp $C^2$. Với các hàm bị chặn hoặc các hàm liên tục, khẳng định này sai (@exr:plem-not-continuous).
- *Các đường cong có điểm gãy.* Cho $\Gamma$ là đồ thị của một hàm $g \colon \mathbb{R} \to \mathbb{R}$ có $|g(x) - g(y)| \le N |x - y|$. Khi đó hiệu giữa nhân của $\Gamma$ và $\frac{1}{y - x}$ nói chung không bị chặn, và phương pháp của ta không dùng được. Alberto Calderón đã chứng minh rằng $S$ bị chặn trên $L^2(\Gamma)$ nếu $N$ nhỏ hơn một số nhất định [@calderon1977]. Ronald Coifman, Alan McIntosh và Yves Meyer đã chứng minh điều này với mọi $N$ [@coifman1982].

::: check chk:plem-circle
1. Tính $S\varphi$ trên đường tròn đơn vị với $\varphi(e^{is}) = \sin 2s$.
2. Hàm $w(s, \sigma)$ là gì đối với một đường tròn tâm $a$, bán kính $r$?
3. Toán tử $S$ có tự liên hợp trên $L^2$ của đường tròn đơn vị không?
:::
