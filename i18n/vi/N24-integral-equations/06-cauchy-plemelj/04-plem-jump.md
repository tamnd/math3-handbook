---
title: "Các công thức bước nhảy"
source: content/N24-integral-equations/06-cauchy-plemelj/04-plem-jump.md
source_hash: "c8aaf994"
translator: agent
reviewed_by: ""
---

## Tích phân Cauchy của một mật độ

::: definition def:plem-cauchy-integral (Tích phân Cauchy) {lean="none: thư viện có tích phân kiểu Cauchy trên đường tròn, nhưng không có tích phân Cauchy trên một đường cong tổng quát"}
Cho $\varphi$ khả tích trên $\Gamma$. **Tích phân Cauchy của một mật độ** $\varphi$ là hàm
$$ (C\varphi)(z) = \frac{1}{2\pi i} \int_\Gamma \frac{\varphi(\tau)}{\tau - z} \, d\tau , \qquad z \in \mathbb{C} \setminus \Gamma . $$ {#eq:plem-cauchy}
:::

Ta cũng viết $\Phi$ cho $C\varphi$. Hai tính chất sau đúng với mỗi hàm $\varphi$ khả tích.

- Hàm $\Phi$ chỉnh hình ở ngoài $\Gamma$. Với $z$ và $z + h$ ở ngoài $\Gamma$, tỉ số sai phân của $\frac{1}{\tau - z}$ là $\frac{1}{(\tau - z)(\tau - z - h)}$, và khi $h \to 0$, tỉ số này hội tụ đến $\frac{1}{(\tau - z)^2}$ đều theo $\tau \in \Gamma$. Vậy $\Phi'(z) = \frac{1}{2\pi i} \int_\Gamma \frac{\varphi(\tau)}{(\tau - z)^2} \, d\tau$.
- Khi $z \to \infty$,
$$ z \, \Phi(z) \to -\frac{1}{2\pi i} \int_\Gamma \varphi(\tau) \, d\tau , $$ {#eq:plem-infinity}
vì $\frac{z}{\tau - z} \to -1$ đều trên $\Gamma$. Nói riêng, $\Phi(\infty) = 0$, nghĩa là $\Phi(z) \to 0$ khi $z \to \infty$.

Nếu $\varphi$ là hạn chế của một hàm chỉnh hình trên một tập mở chứa $D$ và $\Gamma$, thì $C\varphi = \varphi$ trong $D$ và $C\varphi = 0$ ở miền ngoài. Đó là @thm:cif-general-formula với chỉ số cho trong @prop:plem-principal-value. Với một mật độ tổng quát, $C\varphi$ vẫn chỉnh hình ở cả hai phía, nhưng hàm này có hai giới hạn khác nhau trên $\Gamma$, và nói chung không giới hạn nào bằng $\varphi$.

## Hai giới hạn

Ta viết $\Phi^+(t)$ cho giới hạn của $\Phi(z)$ khi $z \to t$ từ $D$, tức là từ bên trái, và $\Phi^-(t)$ cho giới hạn từ miền ngoài, tức là từ bên phải.

::: theorem thm:plem-sokhotski-plemelj (Sokhotski và Plemelj) {lean="none: mới; thư viện không có giá trị biên của tích phân Cauchy"}
Cho $\varphi \in C^\alpha(\Gamma)$ với $0 < \alpha \le 1$, và đặt $\Phi = C\varphi$. Hạn chế của $\Phi$ trên $D$ có một mở rộng liên tục lên $D \cup \Gamma$, và hạn chế trên miền ngoài có một mở rộng liên tục lên hợp của miền ngoài và $\Gamma$. Các giá trị $\Phi^+$ và $\Phi^-$ của hai mở rộng này trên $\Gamma$ là
$$ \Phi^+ = \tfrac12 \varphi + \tfrac12 S\varphi , \qquad \Phi^- = -\tfrac12 \varphi + \tfrac12 S\varphi . $$ {#eq:plem-jump}
Một cách tương đương,
$$ \Phi^+ - \Phi^- = \varphi , \qquad \Phi^+ + \Phi^- = S\varphi . $$ {#eq:plem-jump-sum}
Nếu $\alpha < 1$, thì có một số $B$ chỉ phụ thuộc vào $\Gamma$ và $\alpha$ sao cho
$$ |\Phi(z) - \Phi^\pm(t)| \le B \, \lVert \varphi \rVert_\alpha \, |z - t|^\alpha $$ {#eq:plem-rate}
với mỗi $z$ ở gần $\Gamma$ và điểm $t$ của $\Gamma$ gần $z$ nhất, trong đó ta lấy dấu $+$ khi $z \in D$ và dấu $-$ khi $z$ thuộc miền ngoài.
:::

Đây là **các công thức Sokhotski-Plemelj**. Ý tưởng của chứng minh có trong @eq:plem-subtracted: ta tách khỏi mật độ giá trị $\varphi(t)$ tại điểm gần nhất. Tích phân của $\frac{1}{\tau - z}$ chia cho $2 \pi i$ đã biết, và giá trị này nhảy từ 1 xuống 0. Phần còn lại có mật độ bằng 0 tại $t$, và phần này không có bước nhảy.

::: proof
Trước hết giả sử $\alpha < 1$. Cho $z = z_\rho(s)$ với $0 < |\rho| \le \rho_0$, và $t = \gamma(s)$. Theo @prop:plem-principal-value,
$$ \Phi(z) = \varphi(t) \, n(\Gamma, z) + \Psi(z) , \qquad \Psi(z) = \frac{1}{2\pi i} \int_\Gamma \frac{\varphi(\tau) - \varphi(t)}{\tau - z} \, d\tau , $$ {#eq:plem-nearest}
trong đó $n(\Gamma, z)$ bằng 1 với $\rho > 0$ và bằng 0 với $\rho < 0$. Gọi $\Psi(t)$ là chính tích phân ấy với $t$ thay cho $z$ ở mẫu số. Theo @eq:plem-subtracted, $\Psi(t) = \frac12 (S\varphi)(t) - \frac12 \varphi(t)$. Hiệu là
$$ \Psi(z) - \Psi(t) = \frac{1}{2\pi i} \int_\Gamma \big( \varphi(\tau) - \varphi(t) \big) \, \frac{z - t}{(\tau - z)(\tau - t)} \, d\tau . $$
Cho $\tau = \gamma(s + u)$ với $|u| \le \pi$. Theo @lem:plem-chord-arc, $|\varphi(\tau) - \varphi(t)| \le \lVert \varphi \rVert_\alpha A^\alpha |u|^\alpha$, $|\tau - z| \ge c(|u| + |\rho|)$ và $|\tau - t| \ge c|u|$. Phần 1 của bổ đề cũng cho $|\gamma'| \le A$, nên $|z - t| \le A|\rho|$. Phép thế $u = |\rho| v$ cho
$$ |\Psi(z) - \Psi(t)| \le B \, \lVert \varphi \rVert_\alpha \int_0^\infty \frac{u^{\alpha - 1} |\rho|}{u + |\rho|} \, du = B \, \lVert \varphi \rVert_\alpha \, |\rho|^\alpha \int_0^\infty \frac{v^{\alpha - 1}}{1 + v} \, dv . $$ {#eq:plem-rate-integral}
Tích phân cuối cùng hữu hạn với $0 < \alpha < 1$. Vì $|z - t| \ge c|\rho|$, đây là @eq:plem-rate với $\Phi^+(t) = \varphi(t) + \Psi(t)$ và $\Phi^-(t) = \Psi(t)$. Đó chính là các hàm trong @eq:plem-jump.

Với mỗi $\rho$, hàm $s \mapsto \Phi(z_\rho(s))$ liên tục, và theo @eq:plem-rate, hàm này hội tụ đều khi $\rho \to 0+$ và khi $\rho \to 0-$. Vậy $\Phi^+$ và $\Phi^-$ liên tục trên $\Gamma$. Bây giờ cho $z_j \in D$ là các điểm bất kỳ với $z_j \to t_0 \in \Gamma$, và gọi $t_j$ là một điểm của $\Gamma$ gần $z_j$ nhất. Khi đó $|t_j - t_0| \le |t_j - z_j| + |z_j - t_0| \le 2 |z_j - t_0|$, nên $\Phi^+(t_j) \to \Phi^+(t_0)$. Theo @eq:plem-rate, $\Phi(z_j) - \Phi^+(t_j) \to 0$. Do đó $\Phi(z_j) \to \Phi^+(t_0)$. Vậy $\Phi$, với các giá trị $\Phi^+$ trên $\Gamma$, liên tục trên $D \cup \Gamma$. Với miền ngoài, ta lập luận tương tự.

Với $\alpha = 1$, ta dùng tính chất $\varphi \in C^{\alpha'}(\Gamma)$ với mỗi $\alpha' < 1$.
:::

Giới hạn này tồn tại dù $z$ đến gần $t$ ở một phía theo cách nào, kể cả dọc theo một đường cong tiếp xúc với $\Gamma$ (@fig:plem-approach ở đầu chương vẽ trường hợp một pháp tuyến).

::: example ex:plem-pole-jump (Mật độ có một cực điểm)
Cho $\varphi(\tau) = \frac{1}{\tau - a}$ với $a \notin \Gamma$. Như trong @ex:plem-pole, với $z \notin \Gamma$, $z \ne a$, ta có
$$ (C\varphi)(z) = \frac{1}{z - a} \big( n(\Gamma, z) - n(\Gamma, a) \big) . $$
Nếu $a$ thuộc miền ngoài, thì hàm này là $\frac{1}{z - a}$ trong $D$ và 0 ở miền ngoài. Nếu $a \in D$, thì hàm này là 0 trong $D$ và $-\frac{1}{z - a}$ ở miền ngoài. Trong cả hai trường hợp, bước nhảy $\Phi^+ - \Phi^-$ là $\frac{1}{t - a}$, và tổng của hai giới hạn là hàm $S\varphi$ của @eq:plem-pole.
:::

::: example ex:plem-real-part (Phần thực trên đường tròn)
Cho $\Gamma$ là đường tròn đơn vị và $\varphi(\tau) = \operatorname{Re} \tau$. Trên đường tròn, $\bar\tau = \frac1\tau$, nên $\varphi(\tau) = \frac12 \big( \tau + \frac1\tau \big)$. Dùng công thức Cauchy cho $\tau$ và @ex:plem-pole-jump với $a = 0$ cho $\frac1\tau$, ta được
$$ \Phi(z) = \frac z2 \quad (|z| < 1) , \qquad \Phi(z) = -\frac{1}{2z} \quad (|z| > 1) . $$ {#eq:plem-real-part}
Vậy $\Phi^+(t) = \frac t2$ và $\Phi^-(t) = -\frac{1}{2t}$, và $S\varphi(t) = \frac12 \big( t - \frac1t \big) = i \operatorname{Im} t$. Mật độ là hàm thực, nhưng bên trong đường tròn, $\Phi$ không phải là phần thực của $z$. Tích phân Cauchy không giải bài toán tìm một hàm chỉnh hình trong $D$ có các giá trị cho trước trên $\Gamma$, trừ khi $S\varphi = \varphi$.
:::

## Các giới hạn là hàm Hölder

::: theorem thm:plem-privalov (Privalov) {lean="none: mới; thư viện không có định lý Privalov"}
Cho $0 < \alpha < 1$ và $\varphi \in C^\alpha(\Gamma)$.

1. Ta có $S\varphi \in C^\alpha(\Gamma)$, và $\lVert S\varphi \rVert_\alpha \le B \, \lVert \varphi \rVert_\alpha$ với một số $B$ chỉ phụ thuộc vào $\Gamma$ và $\alpha$. Vậy $\Phi^+$ và $\Phi^-$ thuộc $C^\alpha(\Gamma)$.
2. Hàm $\Phi = C\varphi$, được mở rộng bằng $\Phi^+$, thỏa mãn $|\Phi(z) - \Phi(z')| \le B \, \lVert \varphi \rVert_\alpha \, |z - z'|^\alpha$ với mọi $z, z' \in D \cup \Gamma$. Điều tương tự đúng với miền ngoài và $\Phi^-$.
:::

Đây là **định lý Privalov**. Khó khăn trong phần 1 là $\frac{1}{|\tau - t|}$ không khả tích, nên phương pháp của @prop:plem-weak-kernel không dùng được: phương pháp ấy sẽ cho một lôgarit. Vì các đóng góp từ hai phía của $t$ triệt tiêu nhau, lôgarit này không còn nữa.

::: proof
Trong chứng minh này, $B$ là một số chỉ phụ thuộc vào $\Gamma$ và $\alpha$, và số này có thể khác nhau ở mỗi chỗ. Ta có thể giả sử $\lVert \varphi \rVert_\alpha = 1$.

*Phần 1.* Đặt $f(\sigma) = \varphi(\gamma(\sigma))$ và $g(s, \sigma) = \frac{\gamma'(\sigma)}{\gamma(\sigma) - \gamma(s)}$. Theo @eq:plem-subtracted, $S\varphi(\gamma(s)) = f(s) + \frac{1}{\pi i} I(s)$ với
$$ I(s) = \int_{s - \pi}^{s + \pi} (f(\sigma) - f(s)) \, g(s, \sigma) \, d\sigma . $$
Vì $|f(\sigma) - f(s)| \le B |\sigma - s|^\alpha$ và $|g(s, \sigma)| \le \frac{B}{|\sigma - s|}$, hàm $I$ bị chặn bởi $B$. Cho $s' = s + \delta$ với $0 < \delta \le 1$. Trong $I(s')$, ta có thể lấy tích phân trên cùng khoảng ấy, vì hàm dưới dấu tích phân có chu kỳ $2\pi$. Gọi $J$ là tập các $\sigma$ có $|\sigma - s| < 2\delta$, và $J'$ là phần còn lại của khoảng này. Khi đó
$$ \begin{aligned} I(s) - I(s') = {} & \int_J (f(\sigma) - f(s)) \, g(s, \sigma) \, d\sigma - \int_J (f(\sigma) - f(s')) \, g(s', \sigma) \, d\sigma \\ & + \int_{J'} (f(\sigma) - f(s)) \, \big( g(s, \sigma) - g(s', \sigma) \big) \, d\sigma + (f(s') - f(s)) \int_{J'} g(s', \sigma) \, d\sigma . \end{aligned} $$ {#eq:plem-privalov-split}
Ta chặn cả bốn số hạng bằng $B\delta^\alpha$.

Số hạng *thứ nhất* không vượt quá $B \int_{|u| < 2\delta} |u|^{\alpha - 1} \, du \le B \delta^\alpha$. Số hạng *thứ hai* được chặn theo cùng cách, vì $|\sigma - s'| < 3\delta$ trên $J$.

Trong số hạng *thứ ba*,
$$ g(s, \sigma) - g(s', \sigma) = \gamma'(\sigma) \, \frac{\gamma(s) - \gamma(s')}{(\gamma(\sigma) - \gamma(s))(\gamma(\sigma) - \gamma(s'))} . $$
Trên $J'$, ta có $\frac12 |\sigma - s| \le |\sigma - s'| \le \frac{3\pi}{2}$. Vậy theo phần 1 của @lem:plem-chord-arc, môđun của hiệu này không vượt quá $\frac{B\delta}{|\sigma - s|^2}$, và số hạng thứ ba không vượt quá $B\delta \int_{2\delta}^\infty u^{\alpha - 2} \, du \le \frac{B \delta^\alpha}{1 - \alpha}$. Ở đây ta cần $\alpha < 1$.

Trong số hạng *thứ tư*, $|f(s') - f(s)| \le B\delta^\alpha$, nên ta phải chứng minh rằng tích phân của số hạng này bị chặn. Theo @lem:plem-comparison, ta có thể thay $g(s', \sigma)$ bằng $\frac{1}{\sigma - s'}$ với sai số không vượt quá $2\pi M$. Ngoài ra,
$$ \int_{J'} \frac{d\sigma}{\sigma - s'} = \log \frac{3\delta}{\pi + \delta} + \log \frac{\pi - \delta}{\delta} = \log \frac{3(\pi - \delta)}{\pi + \delta} , $$ {#eq:plem-cancel}
và số này nằm giữa $\log \frac32$ và $\log 3$ với $0 < \delta \le 1$. Vậy hai phần có môđun lớn triệt tiêu nhau, và số hạng thứ tư không vượt quá $B\delta^\alpha$.

Điều này chứng minh $|I(s) - I(s')| \le B |s - s'|^\alpha$ với $|s - s'| \le 1$. Cùng với @lem:plem-chord-arc, ta được phần 1.

*Phần 2.* Gọi $d(z)$ là khoảng cách từ $z$ đến $\Gamma$. Trước hết ta chặn $\Phi'$. Cho $d(z) \le c\rho_0$, gọi $t$ là một điểm gần nhất, và $z = z_\rho(s)$. Vì $\int_\Gamma \frac{d\tau}{(\tau - z)^2} = 0$, ta có
$$ |\Phi'(z)| = \left| \frac{1}{2\pi i} \int_\Gamma \frac{\varphi(\tau) - \varphi(t)}{(\tau - z)^2} \, d\tau \right| \le B \int_0^\infty \frac{u^\alpha}{(u + |\rho|)^2} \, du = B |\rho|^{\alpha - 1} \le B \, d(z)^{\alpha - 1} . $$ {#eq:plem-derivative}
Với $d(z) > c\rho_0$, ta có $|\Phi'(z)| \le B$. Bây giờ cho $z, z'$ cùng thuộc $D$, hoặc cùng thuộc miền ngoài. Ta có thể giả sử $|z - z'| \le 1$, vì $\Phi$ bị chặn.

*Trường hợp 1:* $|z - z'| < \frac12 d(z)$. Khi đó mọi điểm trên đoạn thẳng từ $z$ đến $z'$ cách $\Gamma$ một khoảng lớn hơn $\frac12 d(z)$. Vậy $|\Phi(z) - \Phi(z')| \le B \, |z - z'| \, (d(z)^{\alpha - 1} + 1)$. Vì $|z - z'|^{1 - \alpha} \le d(z)^{1 - \alpha}$ và $|z - z'| \le 1$, số này không vượt quá $2B \, |z - z'|^\alpha$.

*Trường hợp 2:* $|z - z'| \ge \frac12 d(z)$. Khi đó $d(z) \le 2 |z - z'|$ và $d(z') \le 3|z - z'|$. Các điểm gần nhất $t$ và $t'$ thỏa mãn $|t - t'| \le 6|z - z'|$. Nếu cả hai khoảng cách không vượt quá $c\rho_0$, thì @eq:plem-rate, phần 1 và một lần nữa @eq:plem-rate lần lượt chặn ba hiệu $\Phi(z) - \Phi^\pm(t)$, $\Phi^\pm(t) - \Phi^\pm(t')$ và $\Phi^\pm(t') - \Phi(z')$. Nếu một trong hai khoảng cách lớn hơn $c\rho_0$, thì $|z - z'| \ge \frac13 c\rho_0$, và cận này đúng vì $\Phi$ bị chặn.

Nếu $z$ hoặc $z'$ nằm trên $\Gamma$, ta lấy giới hạn.
:::

Với $\alpha = 1$, phần 1 sai (@exr:plem-not-lipschitz), và với các hàm chỉ liên tục, các giới hạn không nhất thiết tồn tại (@exr:plem-not-continuous).

## Các giá trị ở sát đường cong

Làm thế nào để tính $C\varphi(z)$? Với $z$ ở xa $\Gamma$, công thức hình thang theo tham số cho kết quả tốt. Ở sát $\Gamma$, hàm dưới dấu tích phân có một đỉnh nhọn cao, và công thức này cần một bước nhỏ so với khoảng cách. Phân tích @eq:plem-nearest có ích cả ở đây.

::: algorithm alg:plem-near (Tích phân Cauchy ở gần đường cong)
Đầu vào: đường cong `c`, mật độ `phi`, một điểm $z$ và tham số `s0` của điểm $t$ trên $\Gamma$ gần $z$ nhất, chỉ số của $\Gamma$ đối với $z$, và số nút $n$. Đầu ra: một xấp xỉ của $(C\varphi)(z)$. Hàm `Integral` là công thức hình thang cho @eq:plem-cauchy. Đây là hàm `Near` của gói `examples/N24/cauchy`.

```go file=examples/N24/cauchy/cauchy.go region=near
at := phi(c.G(s0))
rest := func(t complex128) complex128 { return phi(t) - at }
return complex(index, 0)*at + Integral(c, rest, z, n)
```
:::

::: example ex:plem-distances (Ba khoảng cách)
Cho $\Gamma$ là elip $\gamma(s) = 2 \cos s + i \sin s$ và $\varphi(\tau) = \operatorname{Re} \tau$. Ta có thể tính $\Phi$ bằng tay. Trên $\Gamma$, ta có $\operatorname{Re} \tau = \frac23 \tau + \frac23 \big( \tau - \sqrt{\tau^2 - 3} \big)$, trong đó căn là nhánh có dáng điệu như $\tau$ ở vô cực. Với $\tau = 2 \cos s + i \sin s$, căn này bằng $\cos s + 2i \sin s$. Số hạng thứ nhất chỉnh hình trong mặt phẳng, và số hạng thứ hai chỉnh hình ở miền ngoài với giá trị 0 ở vô cực. Trong @sec:plem-involution, ta sẽ thấy rằng từ đó suy ra
$$ \Phi(z) = \tfrac23 z \quad (z \in D) , \qquad \Phi(z) = -\tfrac23 \big( z - \sqrt{z^2 - 3} \big) \quad (z \text{ ở miền ngoài}) . $$ {#eq:plem-ellipse}
Lấy $t = \gamma(1) = 1.08060 + 0.84147 i$ và các điểm trên pháp tuyến cách $t$ một khoảng $d$.

| $d$ | phía trong | phía ngoài | hiệu |
| --- | --- | --- | --- |
| 0.1 | $0.70002 + 0.49751 i$ | $-0.34040 + 0.53089 i$ | $1.04042 - 0.03339 i$ |
| 0.01 | $0.71837 + 0.55463 i$ | $-0.35817 + 0.55782 i$ | $1.07653 - 0.00319 i$ |
| 0.001 | $0.72020 + 0.56035 i$ | $-0.36000 + 0.56066 i$ | $1.08020 - 0.00032 i$ |
| giới hạn | $0.72040 + 0.56098 i$ | $-0.36020 + 0.56098 i$ | $1.08060$ |

Bảng tiếp theo cho sai số của giá trị tính được ở phía trong, khi dùng quy tắc không có phép trừ và khi dùng quy tắc có phép trừ.

| $d$ | phương pháp | $n = 64$ | $n = 256$ | $n = 1024$ |
| --- | --- | --- | --- | --- |
| 0.1 | trực tiếp | $2.7 \cdot 10^{-2}$ | $4.3 \cdot 10^{-7}$ | $< 10^{-15}$ |
| 0.1 | @alg:plem-near | $2.5 \cdot 10^{-3}$ | $3.8 \cdot 10^{-8}$ | $< 10^{-15}$ |
| 0.01 | trực tiếp | $0.78$ | $0.24$ | $3.3 \cdot 10^{-3}$ |
| 0.01 | @alg:plem-near | $6.8 \cdot 10^{-3}$ | $2.2 \cdot 10^{-3}$ | $2.9 \cdot 10^{-5}$ |
| 0.001 | trực tiếp | $0.96$ | $0.69$ | $1.3$ |
| 0.001 | @alg:plem-near | $8.5 \cdot 10^{-4}$ | $6.1 \cdot 10^{-4}$ | $1.2 \cdot 10^{-3}$ |

Nếu không có phép trừ, kết quả không dùng được khi $d$ nhỏ hơn khoảng cách giữa các nút. Khi có phép trừ, sai số nhỏ, vì mật độ bằng 0 ở chỗ nhân lớn. Nhưng sai số không giảm theo $n$ chừng nào các nút còn cách nhau quá xa. Chương 12 trở lại câu hỏi này.
:::

::: check chk:plem-jump
1. Cho $\Gamma$ là đường tròn đơn vị và $\varphi(\tau) = 3 + \tau^{-2}$. Tìm $\Phi$ ở cả hai phía và kiểm tra @eq:plem-jump-sum.
2. Với một mật độ $\varphi$ nào đó, hàm $\Phi$ bằng 0 ở miền ngoài. Khi đó $S\varphi$ là gì?
3. Vì sao chứng minh của @thm:plem-sokhotski-plemelj dùng một điểm $t$ gần $z$ nhất, mà không dùng một điểm $t$ cố định?
:::
