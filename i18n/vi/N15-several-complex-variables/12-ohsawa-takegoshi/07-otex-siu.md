---
title: "Xấp xỉ các trọng và định lý Siu"
source: content/N15-several-complex-variables/12-ohsawa-takegoshi/07-otex-siu.md
source_hash: "8083bad8"
translator: agent
reviewed_by: ""
---

Một hàm đa điều hòa dưới có thể phức tạp ở gần các điểm có giá trị $-\infty$. Định lý thác triển so sánh hàm này với lôgarit của một nhân Bergman, và nhân này đến từ các hàm chỉnh hình.

## Xấp xỉ bằng các nhân

Cho một trọng $\varphi$ và $m \ge 1$. Gọi $K_{m \varphi}$ là nhân tái sinh của không gian $A^2(\Omega, m \varphi)$ trong @prop:berg-weight.

::: theorem thm:otex-demailly (Xấp xỉ Demailly) {lean="none: thư viện không có định lý này"}
Cho $\Omega \subset \mathbb{C}^n$ là một tập mở giả lồi bị chặn, thỏa mãn $\lvert z - w \rvert \le R$ với mọi $z, w \in \Omega$. Cho $\varphi \in \operatorname{PSH}(\Omega)$ sao cho $\varphi$ không đồng nhất bằng $-\infty$ trên mỗi thành phần. Với $m = 1, 2, \ldots$, đặt
$$ \varphi_m(z) = \frac1m \log K_{m \varphi}(z, z) . $$ {#eq:otex-phi-m}
Khi đó $\varphi_m \in \operatorname{PSH}(\Omega)$, và với mọi $z \in \Omega$ và $r > 0$ thỏa mãn $B(z, r) \subseteq \Omega$, ta có
$$ \varphi(z) - \frac{n}{m} \log(\pi R^2) \le \varphi_m(z) \le \sup_{B(z, r)} \varphi + \frac1m \log \frac{n!}{\pi^n r^{2n}} . $$ {#eq:otex-demailly}
Vậy $\varphi_m \to \varphi$ tại mỗi điểm.
:::

::: proof
*Cận dưới.* Nếu $\varphi(z) = -\infty$ thì không có gì phải chứng minh. Trong trường hợp còn lại, @cor:otex-point với trọng $m \varphi$ cho ta một hàm $F$ thỏa mãn $F(z) = 1$ và $\lVert F \rVert_{m\varphi}^2 \le (\pi R^2)^n e^{-m \varphi(z)}$. Vậy $K_{m\varphi}(z, z) \ge (\pi R^2)^{-n} e^{m \varphi(z)}$. Nói riêng, $\varphi_m$ không đồng nhất bằng $-\infty$ trên mỗi thành phần. Vậy $\varphi_m$ là đa điều hòa dưới theo phần 4 của @prop:berg-weight.

*Cận trên.* Cho $f \in A^2(\Omega, m \varphi)$ có chuẩn không vượt quá 1, và đặt $M = \sup_{B(z, r)} \varphi$. Hình cầu $B(z, r)$ có độ đo $\pi^n r^{2n} / n!$. Theo @prop:hsev-mean và bất đẳng thức Cauchy-Schwarz,
$$ \lvert f(z) \rvert^2 \le \frac{n!}{\pi^n r^{2n}} \int_{B(z, r)} \lvert f \rvert^2 \, d\lambda \le \frac{n!}{\pi^n r^{2n}} \, e^{m M} \int_\Omega \lvert f \rvert^2 e^{-m \varphi} \, d\lambda . $$
Supremum theo $f$ là $K_{m\varphi}(z, z)$.

*Giới hạn.* Theo @eq:otex-demailly, các giới hạn của $\varphi_m(z)$ khi $m \to \infty$ nằm giữa $\varphi(z)$ và $\sup_{B(z, r)} \varphi$. Vì $\varphi$ nửa liên tục trên nên supremum này dần đến $\varphi(z)$ khi $r \to 0$.
:::

Đây là **xấp xỉ Demailly**. Theo phần 3 của @thm:berg-kernel, $\varphi_m = \frac1m \log \sum_j \lvert e_j \rvert^2$ với các hàm chỉnh hình $e_j$. Một ví dụ được vẽ trong @fig:otex-approximation.

::: figure fig:otex-approximation {fig=n15-otex-approximation width=0.8}
Hàm $\varphi(z) = \log \lvert z \rvert$ trên $\Delta$ và các hàm $\varphi_m$ với $m = 1$ và $m = 4$, theo $\lvert z \rvert$.
:::

::: example ex:otex-phi-m (Một lôgarit)
Cho $\varphi = c \log \lvert z \rvert$ trên $\Delta$ với $c > 0$. Các lũy thừa $z^k$ trực giao với nhau trong $A^2(\Delta, m \varphi)$, và
$$ \lVert z^k \rVert^2 = 2 \pi \int_0^1 \varrho^{2k - mc + 1} \, d\varrho = \frac{\pi}{k + 1 - mc/2} \qquad \text{nếu } k > \frac{mc}{2} - 1 . $$
Trong trường hợp còn lại, tích phân là vô hạn. Số $k \ge 0$ nhỏ nhất thỏa mãn điều kiện này là $\lfloor mc/2 \rfloor$. Vậy
$$ K_{m\varphi}(z, z) = \frac1\pi \sum_{k \ge \lfloor mc/2 \rfloor} \Bigl( k + 1 - \frac{mc}{2} \Bigr) \lvert z \rvert^{2k} . $$ {#eq:otex-log-kernel}
Ở gần 0, hàm $\varphi_m$ là $\frac2m \lfloor mc/2 \rfloor \log \lvert z \rvert$, sai khác một số hạng bị chặn. Thừa số này khác $c$ một lượng nhỏ hơn $2/m$.
:::

## Số Lelong

Cho $\varphi$ là một hàm đa điều hòa dưới ở gần $\overline{B}(x, r_0) \subset \mathbb{C}^n$ và không đồng nhất bằng $-\infty$ ở gần $x$. Với $0 < r \le r_0$, đặt $S(r) = \max_{\lvert z - x \rvert \le r} \varphi(z)$.

::: lemma lem:otex-lelong (Độ tăng tại một điểm) {lean="none: thư viện không có bổ đề này"}
1. Hàm $S$ là một hàm lồi và không giảm theo $\log r$. Giới hạn $\nu = \lim_{r \to 0} S(r) / \log r$ tồn tại, và $0 \le \nu < \infty$.
2. Với $0 < \lvert z - x \rvert \le r_0$, ta có $\varphi(z) \le S(r_0) + \nu \log \frac{\lvert z - x \rvert}{r_0}$.
:::

::: proof
*Phần 1.* Cho $0 < r_1 < r_2 \le r_0$, và gọi $A + B \log r$ là hàm có giá trị $S(r_j)$ tại $r_j$. Ở đây $B \ge 0$. Cho $\lvert w \rvert = 1$. Hàm $\varphi(x + \tau w) - A - B \log \lvert \tau \rvert$ là điều hòa dưới với $r_1 < \lvert \tau \rvert < r_2$ hoặc là hằng số $-\infty$, và các giới hạn trên của hàm này trên cả hai đường tròn không vượt quá 0. Theo nguyên lý cực đại, hàm này không vượt quá 0. Vậy $S(r) \le A + B \log r$ với $r_1 \le r \le r_2$, và đây chính là tính lồi. Thương
$$ \frac{S(r_0) - S(r)}{\log r_0 - \log r} $$
là $\ge 0$ và không tăng khi $r$ giảm. Vậy thương này có một giới hạn $\nu$ khi $r \to 0$, và $S(r) / \log r$ có cùng giới hạn đó.

*Phần 2.* Thương trên không nhỏ hơn $\nu$ với mỗi $r$. Lấy $r = \lvert z - x \rvert$ và dùng $\varphi(z) \le S(r)$.
:::

::: definition def:otex-lelong (Số Lelong) {lean="none: thư viện không có định nghĩa này"}
**Số Lelong** của $\varphi$ tại $x$ là
$$ \nu(\varphi, x) = \lim_{r \to 0} \frac{1}{\log r} \max_{\lvert z - x \rvert \le r} \varphi(z) . $$ {#eq:otex-lelong}
:::

Đây là số $\nu$ lớn nhất sao cho $\varphi(z) \le \nu \log \lvert z - x \rvert + C$ đúng ở gần $x$ với một số $C$ nào đó. Số Lelong bằng 0 nếu $\varphi(x) > -\infty$. Số này cũng bằng 0 đối với hàm $- \sqrt{- \log \lvert z \rvert}$ tại 0, dù giá trị của hàm tại đó là $-\infty$.

::: example ex:otex-lelong (Các hàm chỉnh hình)
Cho $f \not\equiv 0$ là một hàm chỉnh hình ở gần $x$, và gọi $k = \operatorname{ord}_x f$ là bậc nhỏ nhất trong chuỗi Taylor của $f$ tại $x$. Khi đó $\max_{\lvert z - x \rvert \le r} \lvert f \rvert$ nằm giữa $c r^k$ và $C r^k$ với $r$ nhỏ, trong đó $c > 0$. Vậy $\nu(\log \lvert f \rvert, x) = k$. Với $f = z^2 - w^3$ tại 0, số này là 2. Trong @fig:otex-lelong, hệ số góc của $S$ khi $r \to 0$ là số Lelong.
:::

::: figure fig:otex-lelong {fig=n15-otex-lelong width=0.8}
Giá trị lớn nhất $S(r)$ theo $\log r$ đối với ba hàm trên $\mathbb{C}^2$ tại điểm 0: $\log(\lvert z \rvert^2 + \lvert w \rvert^4)$, $\log \lvert z^2 - w^3 \rvert$ và $\log \lvert z + 0.1 \rvert$. Hai hàm đầu cho cùng một $S(r)$ với $r \le 1$. Các hệ số góc ở đầu bên trái là 2, 2 và 0.
:::

::: proposition prop:otex-lelong (Số Lelong của các hàm xấp xỉ) {lean="none: thư viện không có mệnh đề này"}
Trong tình huống của @thm:otex-demailly, với mọi $x \in \Omega$ và $m \ge 1$, ta có
$$ \nu(\varphi, x) - \frac{2n}{m} \le \nu(\varphi_m, x) \le \nu(\varphi, x) , \qquad \nu(\varphi_m, x) = \frac2m \, \min \{ \operatorname{ord}_x f : f \in A^2(\Omega, m \varphi) \} . $$ {#eq:otex-lelong-m}
Ở đây $\operatorname{ord}_x f = \infty$ nếu $f = 0$ ở gần $x$.
:::

::: proof
*Hai bất đẳng thức.* Gọi $C$ là hằng số $\frac{n}{m} \log(\pi R^2)$. Từ $\varphi_m \ge \varphi - C$, ta được $S_{\varphi_m}(r) \ge S_\varphi(r) - C$. Ta chia cho $\log r < 0$, và khi $r \to 0$ ta được $\nu(\varphi_m, x) \le \nu(\varphi, x)$. Với $\lvert z - x \rvert \le r$, ta có $B(z, r) \subseteq B(x, 2r)$. Vậy với $r$ nhỏ, vế phải của @eq:otex-demailly cho ta
$$ S_{\varphi_m}(r) \le S_\varphi(2r) + \frac1m \log \frac{n!}{\pi^n} - \frac{2n}{m} \log r . $$
Ta lại chia cho $\log r < 0$ và cho $r \to 0$.

*Công thức.* Gọi $k$ là giá trị nhỏ nhất ở vế phải. Số này hữu hạn, vì $\varphi_m$ không đồng nhất bằng $-\infty$ trên thành phần chứa $x$. Cho $\overline{B}(x, s) \subset \Omega$. Theo phần 1 của @prop:berg-weight, tất cả các hàm $f$ trong hình cầu đơn vị của $A^2(\Omega, m\varphi)$ thỏa mãn $\lvert f \rvert \le C'$ trên $\overline{B}(x, s)$ với một $C'$ chung. Với $\lvert w \rvert = 1$, hàm $\tau^{-k} f(x + \tau w)$ chỉnh hình với $\lvert \tau \rvert < s$, nên theo nguyên lý cực đại
$$ \lvert f(z) \rvert \le C' \Bigl( \frac{\lvert z - x \rvert}{s} \Bigr)^k \qquad \text{trên } B(x, s) . $$
Do đó $\varphi_m(z) \le \frac{2k}{m} \log \lvert z - x \rvert + C''$, và $\nu(\varphi_m, x) \ge 2k/m$. Nếu $f$ có cấp $k$ và chuẩn 1 thì $\varphi_m \ge \frac1m \log \lvert f \rvert^2$. Vậy $\nu(\varphi_m, x) \le 2k/m$, theo @ex:otex-lelong.
:::

## Định lý Siu

::: theorem thm:otex-siu (Định lý nửa liên tục Siu) {lean="none: thư viện không có định lý này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở, và cho $\varphi \in \operatorname{PSH}(\Omega)$ sao cho $\varphi$ không đồng nhất bằng $-\infty$ trên mỗi thành phần. Với mỗi $c > 0$, tập
$$ E_c(\varphi) = \{ x \in \Omega : \nu(\varphi, x) \ge c \} $$
là một tập giải tích trong $\Omega$.
:::

::: proof
Theo @def:aset-analytic, chỉ cần xét một hình cầu $B$ có $\overline{B} \subset \Omega$. Số Lelong tại $x$ chỉ phụ thuộc vào $\varphi$ ở gần $x$. Vậy ta có thể áp dụng @prop:otex-lelong trên $B$. Mệnh đề này cho ta
$$ E_c(\varphi) \cap B = \bigcap_{m = 1}^\infty \Bigl\{ x \in B : \nu(\varphi_m, x) \ge c - \frac{2n}{m} \Bigr\} . $$ {#eq:otex-siu-sets}
Thật vậy, bao hàm thức “$\subseteq$” là bất đẳng thức bên trái trong @eq:otex-lelong-m. Nếu $x$ thuộc mọi tập ở vế phải thì $\nu(\varphi, x) \ge \nu(\varphi_m, x) \ge c - \frac{2n}{m}$ với mọi $m$, nên $\nu(\varphi, x) \ge c$.

Theo công thức trong @eq:otex-lelong-m, điều kiện ứng với $m$ nói rằng $\operatorname{ord}_x f \ge \frac{mc}{2} - n$ với mọi $f \in A^2(B, m\varphi)$. Vậy điều kiện này đúng khi và chỉ khi $x$ là một không điểm chung của tất cả các đạo hàm $\partial^\alpha f$ với $\lvert \alpha \rvert < \frac{mc}{2} - n$ và $f \in A^2(B, m \varphi)$. Do đó $E_c(\varphi) \cap B$ là tập các không điểm chung của một họ hàm chỉnh hình trên $B$. Theo @cor:wprp-families, ở gần mỗi điểm, có một số hữu hạn hàm của họ này có cùng các không điểm chung với cả họ.
:::

Đây là **định lý nửa liên tục Siu**. Siu chứng minh định lý này vào năm 1974 bằng những phương pháp khác [@siu1974]. Bản thân tập $\{ \varphi = -\infty \}$ không nhất thiết là tập giải tích, như ta thấy ngay sau đây.

::: example ex:otex-dense (Một tập cực điểm trù mật)
Cho $(a_j)$ là một dãy trù mật gồm các điểm đôi một khác nhau trong $\Delta$, và đặt $\varphi(z) = \sum_{j=1}^\infty 2^{-j} \log \frac{\lvert z - a_j \rvert}{2}$. Mọi số hạng đều âm, và tích phân của tổng trên $\Delta$ là hữu hạn. Vậy $\varphi$ điều hòa dưới, và $\varphi$ bằng $-\infty$ tại mỗi $a_j$, nhưng không phải ở khắp nơi. Một tập giải tích trong $\Delta$ chứa mọi $a_j$ phải là chính $\Delta$. Theo @thm:otex-siu, với mỗi $c > 0$, tập $E_c(\varphi)$ không có điểm giới hạn nào trong $\Delta$.
:::

::: check chk:otex-siu
1. Tính $\nu(\varphi_m, 0)$ với $\varphi = \log \lvert z \rvert$ trên $\Delta$ và $m = 1, 2, 3, 4$.
2. Tập $E_0(\varphi)$ là gì? Tập tất cả các $x$ có $\nu(\varphi, x) > 0$ có luôn là tập giải tích hay không?
3. Chứng minh của @thm:otex-siu dùng ở đâu tính chất là các hằng số trong @eq:otex-demailly được chia cho $m$?
:::
