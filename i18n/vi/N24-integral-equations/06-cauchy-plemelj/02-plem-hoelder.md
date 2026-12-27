---
title: "Hàm Hölder trên một đường cong"
source: content/N24-integral-equations/06-cauchy-plemelj/02-plem-hoelder.md
source_hash: "75bb3d81"
translator: agent
reviewed_by: ""
---

## Đường cong

Trong chương này, $\Gamma$ là một đường cong kín lớp $C^2$. Đó là vết của một hàm $\gamma \colon \mathbb{R} \to \mathbb{C}$ thuộc lớp $C^2$ có chu kỳ $2\pi$, đơn ánh trên $[0, 2\pi)$ và thỏa mãn $\gamma'(s) \ne 0$ với mọi $s$. Theo định lý đường cong Jordan (@thm:jordan-curve), phần bù của $\Gamma$ gồm hai tập mở liên thông. Ta gọi miền trong là $D$; miền này bị chặn. Miền ngoài là tập còn lại. Đường cong $\Gamma$ là biên của mỗi miền trong hai miền ấy. Một điểm của $\Gamma$ được viết là $t$ hoặc $\tau$, và $s$ hoặc $\sigma$ là tham số của điểm đó.

Phép nhân với $i$ quay một vectơ sang trái một góc vuông. Vậy điểm
$$ z_\rho(s) = \gamma(s) + i\rho \, \gamma'(s) $$ {#eq:plem-normal-point}
nằm trên pháp tuyến tại $\gamma(s)$. Điểm này ở bên trái đường cong khi $\rho > 0$ và ở bên phải khi $\rho < 0$ (@fig:plem-sides). Bổ đề tiếp theo so sánh các dây cung với các hiệu của tham số, và nói rằng mọi điểm ở gần $\Gamma$ đều có dạng @eq:plem-normal-point.

::: lemma lem:plem-chord-arc (Cung và dây cung) {lean="none: thư viện không có đường cong kín lớp C2 và không có định lý đường cong Jordan"}
Có các số $0 < c \le 1 \le A$ và $\rho_0 > 0$ với các tính chất sau.

1. Ta có $c \, |\sigma - s| \le |\gamma(\sigma) - \gamma(s)| \le A \, |\sigma - s|$ nếu $|\sigma - s| \le \frac{3\pi}{2}$.
2. Ta có $|\gamma(\sigma) - z_\rho(s)| \ge c \, (|\sigma - s| + |\rho|)$ nếu $|\sigma - s| \le \frac{3\pi}{2}$ và $|\rho| \le \rho_0$.
3. Cho $z$ là một điểm cách $\Gamma$ một khoảng không vượt quá $c\rho_0$, và cho $\gamma(s)$ là một điểm của $\Gamma$ gần $z$ nhất. Khi đó $z = z_\rho(s)$ với $|\rho| \le \rho_0$.
4. Với một trong hai chiều của $\gamma$, ta có $z_\rho(s) \in D$ với $0 < \rho \le \rho_0$ và mọi $s$, và $z_\rho(s)$ thuộc miền ngoài với $-\rho_0 \le \rho < 0$.
:::

::: proof
*Phần 1.* Với $u = \sigma - s$, ta có $\gamma(s + u) - \gamma(s) = u \, q(s, u)$, trong đó $q(s, u) = \int_0^1 \gamma'(s + \theta u) \, d\theta$. Hàm $q$ liên tục, và có chu kỳ $2\pi$ theo $s$. Hàm này khác 0 với $0 < |u| \le \frac{3\pi}{2}$, vì $\gamma(s + u) \ne \gamma(s)$ với các $u$ ấy. Hàm này khác 0 với $u = 0$, vì $q(s, 0) = \gamma'(s)$. Vậy với $|u| \le \frac{3\pi}{2}$, hàm $|q|$ có một giá trị nhỏ nhất dương $m$ và một giá trị lớn nhất hữu hạn.

*Phần 2.* Đặt $K = \max |\gamma''|$. Công thức Taylor cho
$$ \gamma(\sigma) - z_\rho(s) = \gamma'(s)(u - i\rho) + r u^2 , \qquad |r| \le \tfrac K2 . $$ {#eq:plem-taylor}
Đặt $u_0 = \frac{m}{K + 1}$. Nếu $|u| \le u_0$, thì $|r u^2| \le \frac m2 |u| \le \frac m2 |u - i\rho|$. Vì $|\gamma'(s)| \ge m$, môđun của @eq:plem-taylor ít nhất là $\frac m2 |u - i\rho| \ge \frac m4 (|u| + |\rho|)$. Nếu $u_0 \le |u| \le \frac{3\pi}{2}$, thì phần 1 cho $|\gamma(\sigma) - z_\rho(s)| \ge m u_0 - |\rho| \max |\gamma'|$. Số này ít nhất là $\frac12 m u_0$ nếu $|\rho| \le \rho_0 = \frac{m u_0}{2 \max |\gamma'|}$, trong khi $|u| + |\rho| \le \frac{3\pi}{2} + \rho_0$. Vậy trong cả hai trường hợp, cận này đúng với một số $c$ nhỏ. Ta lấy $c$ đủ nhỏ để cũng có $c \le 1$ và $c \le m$, và lấy $A \ge 1$ đủ lớn để phần 1 đúng.

*Phần 3.* Hàm $\sigma \mapsto |\gamma(\sigma) - z|^2$ đạt giá trị nhỏ nhất tại $s$, nên đạo hàm $2 \operatorname{Re} \big( \overline{\gamma'(s)} (\gamma(s) - z) \big)$ của hàm này bằng 0. Do đó $z - \gamma(s) = i\rho \gamma'(s)$ với một số thực $\rho$, và $|\rho| = \frac{|z - \gamma(s)|}{|\gamma'(s)|} \le \frac{c\rho_0}{m} \le \rho_0$.

*Phần 4.* Mỗi điểm của $\Gamma$ là $\gamma(\sigma)$ với $|\sigma - s| \le \pi$. Vậy theo phần 2, điểm $z_\rho(s)$ không nằm trên $\Gamma$ nếu $0 < |\rho| \le \rho_0$. Các điểm có $0 < \rho \le \rho_0$ tạo thành một tập liên thông, là ảnh của một dải, nên tập này là tập con của $D$ hoặc của miền ngoài. Điều tương tự đúng với các điểm có $-\rho_0 \le \rho < 0$. Vì $\Gamma$ là biên của $D$ và của miền ngoài, có các điểm của cả hai miền ở gần $\Gamma$ tùy ý, và theo phần 3, các điểm này thuộc hai tập của ta. Vậy trong hai tập ấy, một tập là tập con của $D$ và tập kia là tập con của miền ngoài. Nếu ta chạy trên $\Gamma$ theo chiều ngược lại, thì $\gamma'$ đổi dấu, và hai tập đổi chỗ cho nhau.
:::

Từ đây trở đi, ta chọn chiều của phần 4: *miền trong $D$ ở bên trái $\Gamma$*. Đây là chiều dương. Đây cũng là cách chọn của Chương 5 (@lem:layr-tube), trong đó miền trong được gọi là $\Omega$, và pháp tuyến $n$ hướng ra ngoài $D$ thì ở bên phải.

::: figure fig:plem-sides {fig=n24-plem-sides width=0.72}
Một đường cong kín cùng với chiều của nó. Miền trong $D$ ở bên trái. Các điểm $z_\rho(s)$ trên một pháp tuyến đến gần cùng một điểm $t$ từ hai phía.
:::

Với $\rho \ne 0$, hàm $\frac{1}{\gamma(\sigma) - z_\rho(s)}$ lớn ở gần $\sigma = s$. Bổ đề tiếp theo nói rằng, sai khác một sai số bị chặn, hàm này có dáng điệu như thể đường cong là một đường thẳng. Ta dùng bổ đề này nhiều lần.

::: lemma lem:plem-comparison (So sánh với một đường thẳng) {lean="none: một bổ đề của chương này về đường cong lớp C2"}
Có một số $M$ sao cho
$$ \left| \frac{\gamma'(\sigma)}{\gamma(\sigma) - z_\rho(s)} - \frac{1}{\sigma - s - i\rho} \right| \le M $$ {#eq:plem-comparison}
với $|\sigma - s| \le \frac{3\pi}{2}$ và $|\rho| \le \rho_0$, trừ trường hợp $\sigma = s$, $\rho = 0$.
:::

::: proof
Đặt $u = \sigma - s$ và $\gamma'(\sigma) = \gamma'(s) + r_1 u$, trong đó $|r_1| \le K = \max |\gamma''|$. Theo @eq:plem-taylor, hiệu này là
$$ \frac{(\gamma'(s) + r_1 u)(u - i\rho) - \gamma'(s)(u - i\rho) - r u^2}{(\gamma(\sigma) - z_\rho(s))(u - i\rho)} = \frac{r_1 u (u - i\rho) - r u^2}{(\gamma(\sigma) - z_\rho(s))(u - i\rho)} . $$
Vì $|u| \le |u - i\rho|$, tử số có môđun không vượt quá $\frac{3K}{2} |u| \, |u - i\rho|$. Theo phần 2 của @lem:plem-chord-arc, mẫu số có môđun ít nhất là $c \, |u| \, |u - i\rho|$. Vậy ta có thể lấy $M = \frac{3K}{2c}$.
:::

## Lớp $C^\alpha(\Gamma)$

::: definition def:plem-hoelder (Hàm Hölder trên một đường cong) {lean="none: thư viện có điều kiện Hölder, nhưng không có không gian định chuẩn gồm các hàm này trên một đường cong"}
Cho $0 < \alpha \le 1$. Một hàm $\varphi \colon \Gamma \to \mathbb{C}$ thuộc $C^\alpha(\Gamma)$ nếu
$$ \lVert \varphi \rVert_\alpha = \sup_{t} |\varphi(t)| + \sup_{t \ne \tau} \frac{|\varphi(t) - \varphi(\tau)|}{|t - \tau|^\alpha} < \infty . $$ {#eq:plem-hoelder-norm}
:::

Vậy đây là các hàm [[holder-continuous|liên tục Hölder]] trên $\Gamma$. Với $\alpha = 1$, đó là các hàm Lipschitz. Chú ý rằng ở đây $C^1(\Gamma)$ là lớp các hàm Lipschitz, chứ không phải là lớp các hàm có đạo hàm liên tục. Ta ghi lại bốn nhận xét.

- Theo @lem:plem-chord-arc, ta có $\varphi \in C^\alpha(\Gamma)$ khi và chỉ khi hàm $f(s) = \varphi(\gamma(s))$ thỏa mãn $|f(s) - f(\sigma)| \le B \, |s - \sigma|^\alpha$ với một số $B$ nào đó. Tổng của số $B$ nhỏ nhất như vậy và $\sup |f|$ là một chuẩn tương đương với $\lVert \varphi \rVert_\alpha$. Nói riêng, một hàm có đạo hàm $f'$ liên tục thì thuộc $C^1(\Gamma)$.
- Nếu $\varphi$ bị chặn, thì chỉ cần kiểm tra điều kiện này với $|t - \tau| \le \delta$, trong đó $\delta > 0$ là một số nào đó. Với $|t - \tau| > \delta$, tỉ số không vượt quá $2 \delta^{-\alpha} \sup |\varphi|$.
- Nếu $\alpha < \beta$, thì $C^\beta(\Gamma) \subseteq C^\alpha(\Gamma)$, vì $|t - \tau|^\beta \le A' |t - \tau|^\alpha$ với một số $A'$ phụ thuộc vào đường kính của $\Gamma$.
- Ta có $\lVert \varphi\psi \rVert_\alpha \le \lVert \varphi \rVert_\alpha \lVert \psi \rVert_\alpha$. Một dãy Cauchy theo chuẩn này hội tụ đều, và giới hạn của dãy thuộc $C^\alpha(\Gamma)$, nên $C^\alpha(\Gamma)$ là một không gian Banach.

## Các nhân kỳ dị yếu

Một toán tử có nhân ít kỳ dị hơn $\frac{1}{\tau - t}$ làm cho các hàm trơn hơn. Ta đo điều này bằng các lớp $C^\mu(\Gamma)$. Tích phân $\int_\Gamma k(t, \tau) \, |d\tau|$ là $\int_0^{2\pi} k(t, \gamma(\sigma)) \, |\gamma'(\sigma)| \, d\sigma$, và $L^\infty(\Gamma)$ là không gian các hàm đo được bị chặn trên $\Gamma$.

::: proposition prop:plem-weak-kernel (Kỳ dị yếu dẫn tới các hàm Hölder) {lean="none: thư viện không có toán tử tích phân với nhân kỳ dị yếu"}
Cho $k(t, \tau)$ đo được trên $\Gamma \times \Gamma$, và giả sử $0 \le \beta < 1$, $0 < \lambda \le 1$ và $M$ thỏa mãn
$$ |k(t, \tau)| \le \frac{M}{|t - \tau|^\beta} , \qquad |k(t, \tau) - k(t', \tau)| \le M \, \frac{|t - t'|^\lambda}{|t - \tau|^{\beta + \lambda}} \quad \text{nếu } |t - \tau| \ge 2 |t - t'| > 0 . $$ {#eq:plem-weak-kernel}
Khi đó $(K\varphi)(t) = \int_\Gamma k(t, \tau) \varphi(\tau) \, d\tau$ xác định một toán tử bị chặn từ $L^\infty(\Gamma)$ đến $C^\mu(\Gamma)$ với

- số $\mu = \min(\lambda, 1 - \beta)$ nếu $\lambda \ne 1 - \beta$;
- mỗi $\mu < \lambda$ nếu $\lambda = 1 - \beta$.

Nếu $s \mapsto k(\gamma(s), \tau)$ có đạo hàm với $\gamma(s) \ne \tau$ và môđun của đạo hàm này không vượt quá $M' \, |\gamma(s) - \tau|^{-\beta - 1}$, thì cận thứ hai đúng với $\lambda = 1$ và một số $M$ nào đó.
:::

::: proof
Gọi $B$ là một số chỉ phụ thuộc vào $\Gamma$, $\beta$, $\lambda$ và $M$, và số này có thể khác nhau ở mỗi chỗ. Theo @lem:plem-chord-arc,
$$ \int_{|\tau - t| < r} \frac{|d\tau|}{|\tau - t|^\beta} \le B r^{1 - \beta} , \qquad \int_{|\tau - t| \ge r} \frac{|d\tau|}{|\tau - t|^{\beta + \lambda}} \le B \cdot \begin{cases} 1 & \text{nếu } \beta + \lambda < 1 , \\ 1 + |\log r| & \text{nếu } \beta + \lambda = 1 , \\ r^{1 - \beta - \lambda} & \text{nếu } \beta + \lambda > 1 , \end{cases} $$ {#eq:plem-zones}
với $0 < r \le 1$, vì viết theo tham số, đó là các tích phân của các lũy thừa của $|\sigma - s|$. Cận thứ nhất cũng đúng khi ta thay $|\tau - t| < r$ bằng cả đường cong và thay vế phải bằng $B$. Vậy $\sup |K\varphi| \le B \sup |\varphi|$.

Bây giờ cho $\delta = |t - t'| \le \frac13$, và giả sử $|\varphi| \le 1$. Ta tách $\Gamma$ thành phần có $|\tau - t| < 2\delta$ và phần còn lại. Trên phần thứ nhất, ta cũng có $|\tau - t'| < 3\delta$, nên các tích phân của $|k(t, \tau)|$ và của $|k(t', \tau)|$ trên phần này không vượt quá $B \delta^{1 - \beta}$. Trên phần còn lại, ta dùng cận thứ hai trong @eq:plem-weak-kernel. Cận này cho $M \delta^\lambda$ nhân với tích phân thứ hai trong @eq:plem-zones với $r = 2\delta$. Kết hợp lại, ta được
$$ |K\varphi(t) - K\varphi(t')| \le B \, \big( \delta^{1 - \beta} + \delta^\lambda \, h(\delta) \big) , $$
trong đó $h(\delta)$ là $1$, $1 + |\log 2\delta|$ hoặc $\delta^{1 - \beta - \lambda}$ tương ứng trong ba trường hợp. Trong trường hợp thứ nhất, vế phải không vượt quá $B\delta^\lambda$, và trong trường hợp thứ ba, không vượt quá $B\delta^{1 - \beta}$. Trong trường hợp thứ hai, ta có $\delta^\lambda (1 + |\log 2\delta|) \le B \delta^\mu$ với mỗi $\mu < \lambda$, trong đó số $B$ phụ thuộc vào $\mu$.

Với khẳng định cuối cùng, cho $\delta = |t - t'|$ và $|t - \tau| \ge 2\delta$. Mỗi điểm $t''$ trên cung ngắn giữa $t = \gamma(s)$ và $t' = \gamma(s')$ thỏa mãn $|t - t''| \le A \, |s - s'| \le \frac Ac \, \delta$. Nếu $|t - \tau| \ge \frac{2A}{c} \, \delta$, thì $|t'' - \tau| \ge \frac12 |t - \tau|$ trên cung này, và bất đẳng thức giá trị trung bình cho cận cần tìm. Nếu $2\delta \le |t - \tau| < \frac{2A}{c} \, \delta$, thì $|k(t, \tau)| + |k(t', \tau)| \le \frac{3M}{|t - \tau|^\beta} \le \frac{6AM}{c} \, \frac{\delta}{|t - \tau|^{\beta + 1}}$.
:::

Các [[weakly-singular-kernel|nhân kỳ dị yếu]] của @def:fdet-weak thỏa mãn cận thứ nhất của @eq:plem-weak-kernel. Lôgarit $k(t, \tau) = \log |t - \tau|$ thỏa mãn cả hai cận với $\lambda = 1$ và mỗi $\beta > 0$. Vậy nhân này cho các hàm thuộc $C^\mu(\Gamma)$ với mỗi $\mu < 1$.

::: example ex:plem-commutator (Một tỉ số của hai hiệu)
Cho $b \in C^\alpha(\Gamma)$ với $0 < \alpha < 1$, và $k(t, \tau) = \frac{b(\tau) - b(t)}{\tau - t}$. Khi đó $|k(t, \tau)| \le \lVert b \rVert_\alpha |\tau - t|^{\alpha - 1}$, nên $\beta = 1 - \alpha$. Với hai điểm $t$ và $t'$,
$$ k(t, \tau) - k(t', \tau) = \frac{b(t') - b(t)}{\tau - t} + (b(\tau) - b(t')) \, \frac{t - t'}{(\tau - t)(\tau - t')} . $$ {#eq:plem-commutator}
Cho $|\tau - t| \ge 2 |t - t'|$. Khi đó $\frac12 |\tau - t| \le |\tau - t'| \le \frac32 |\tau - t|$. Số hạng thứ nhất có môđun không vượt quá $\lVert b \rVert_\alpha \frac{|t - t'|^\alpha}{|\tau - t|}$. Số hạng thứ hai có môđun không vượt quá $B \, \frac{|t - t'|}{|\tau - t|^{2 - \alpha}}$, và số này không vượt quá $B \, \frac{|t - t'|^\alpha}{|\tau - t|}$. Vậy cận thứ hai của @eq:plem-weak-kernel đúng với $\lambda = \alpha = 1 - \beta$. Theo @prop:plem-weak-kernel, toán tử $K$ biến các hàm bị chặn thành các hàm thuộc $C^\mu(\Gamma)$ với mỗi $\mu < \alpha$. Chương 7 cần nhân này.
:::

::: check chk:plem-hoelder
1. Cho $\Gamma$ là đường tròn đơn vị. Các hằng số tốt nhất trong phần 1 của @lem:plem-chord-arc là gì nếu ta chỉ dùng phần này với $|\sigma - s| \le \pi$?
2. Hàm $\varphi(t) = |t - 1|^{1/2}$ trên đường tròn đơn vị có thuộc $C^{1/2}(\Gamma)$ không? Hàm này có thuộc $C^\alpha(\Gamma)$ với một số $\alpha > \frac12$ nào không?
3. Vì sao phần 1 của bổ đề sai với một đường cong có dạng số 8?
:::
