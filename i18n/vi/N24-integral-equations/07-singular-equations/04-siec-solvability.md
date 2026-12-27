---
title: "Tính giải được"
source: content/N24-integral-equations/07-singular-equations/04-siec-solvability.md
source_hash: "77cda1f9"
translator: agent
reviewed_by: ""
---

Với những $f$ nào thì $A\varphi = f$ có nghiệm? Với một ma trận, câu trả lời dùng ma trận chuyển vị: $f$ phải thỏa mãn $f^{\mathsf T}\psi = 0$ với mọi $\psi$ có $A^{\mathsf T}\psi = 0$. Ở đây phép ghép cặp là $\int_\Gamma \varphi\psi \, dt$, với $dt$ phức và không lấy liên hợp phức. Với phép ghép cặp này, $S$ trở thành $-S$ theo @eq:plem-pairing.

## Phương trình chuyển vị

Cho $A = aI + bS + K$ là toán tử @eq:siec-operator, với $a$ và $b$ liên tục và với một nhân kỳ dị yếu $k$. **Phương trình kỳ dị chuyển vị** là $A^{\mathsf T}\psi = g$ với
$$ (A^{\mathsf T}\psi)(t) = a(t) \, \psi(t) - \frac{1}{\pi i} \operatorname{PV} \int_\Gamma \frac{b(\tau) \, \psi(\tau)}{\tau - t} \, d\tau + \int_\Gamma k(\tau, t) \, \psi(\tau) \, d\tau , $$ {#eq:siec-transposed}
viết gọn là $A^{\mathsf T}\psi = a\psi - S(b\psi) + K^{\mathsf T}\psi$. Bây giờ hệ số $b$ đứng ở trong tích phân. Với $\varphi, \psi \in L^2(\Gamma)$,
$$ \int_\Gamma (A\varphi) \, \psi \, dt = \int_\Gamma \varphi \, (A^{\mathsf T}\psi) \, dt . $$ {#eq:siec-transpose-pairing}
Với số hạng có $S$, đây là @eq:plem-pairing với $b\psi$ thay cho $\psi$, và @thm:plem-l2 cho công thức này trên $L^2(\Gamma)$. Với số hạng có $K$, đây là định lý Fubini. Tích phân kép hội tụ tuyệt đối, vì $|k|$ cho một toán tử bị chặn trên $L^2(\Gamma)$ theo phép thử Schur (@prop:bop-schur).

::: theorem thm:siec-solvability (Tính giải được của một phương trình kỳ dị) {lean="none: dựa trên toán tử S, mà thư viện không có"}
Cho $a$ và $b$ liên tục trên $\Gamma$ sao cho $a(t)^2 \ne b(t)^2$ với mọi $t \in \Gamma$, và cho $k$ là một nhân kỳ dị yếu.

1. Hạt nhân của $A$ và hạt nhân của $A^{\mathsf T}$ trong $L^2(\Gamma)$ đều hữu hạn chiều.
2. Với $f \in L^2(\Gamma)$, phương trình $A\varphi = f$ có nghiệm trong $L^2(\Gamma)$ khi và chỉ khi
$$ \int_\Gamma f(t) \, \psi(t) \, dt = 0 \qquad \text{với mỗi } \psi \in L^2(\Gamma) \text{ thỏa mãn } A^{\mathsf T}\psi = 0 . $$ {#eq:siec-condition}
3. Ta có $\operatorname{ind} A = \dim \ker A - \dim \ker A^{\mathsf T}$, và số này không phụ thuộc vào $K$.
:::

::: proof
Ảnh của $A$ đóng, nên được xác định bởi phần bù trực giao của nó. Ta chỉ phải chuyển từ tích vô hướng sang phép ghép cặp.

Đặt $\langle \varphi, \chi \rangle = \int_\Gamma \varphi \bar\chi \, |dt|$, và gọi $\theta$ là vectơ tiếp tuyến đơn vị, nên $dt = \theta \, |dt|$ và $|\theta| = 1$. Đặt $J\psi = \overline{\theta\psi}$. Ánh xạ $J$ là tuyến tính liên hợp, giữ nguyên chuẩn, và $J^2 = I$. Ngoài ra, $\int_\Gamma \varphi\psi \, dt = \langle \varphi, J\psi \rangle$. Vậy @eq:siec-transpose-pairing nói rằng $\langle A\varphi, J\psi \rangle = \langle \varphi, JA^{\mathsf T}\psi \rangle$ với mọi $\varphi$ và $\psi$. Do đó
$$ A^* J = J A^{\mathsf T} , \qquad \ker A^* = J(\ker A^{\mathsf T}) . $$ {#eq:siec-adjoint}

Theo @thm:siec-fredholm, ảnh $R$ của $A$ đóng và có đối chiều hữu hạn. Một hàm $\chi$ trực giao với $R$ khi và chỉ khi $\langle \varphi, A^*\chi \rangle = 0$ với mọi $\varphi$, tức là khi và chỉ khi $A^*\chi = 0$. Vậy $R^\perp = \ker A^*$, và theo @prop:hilb-perp-perp, $R = (R^\perp)^\perp = (\ker A^*)^\perp$. Theo @eq:siec-adjoint, $f \in R$ khi và chỉ khi $\langle f, J\psi \rangle = \int_\Gamma f\psi \, dt$ bằng 0 với mọi $\psi \in \ker A^{\mathsf T}$. Đây là phần 2.

Hạt nhân của $A$ hữu hạn chiều theo @thm:siec-fredholm. Đối chiều của không gian con đóng $R$ là $\dim R^\perp = \dim \ker A^* = \dim \ker A^{\mathsf T}$, vì $J$ là đơn ánh và biến các hàm độc lập tuyến tính thành các hàm độc lập tuyến tính. Điều này cho phần 1 và công thức trong phần 3. Chỉ số không phụ thuộc vào $K$ theo @thm:siec-fredholm.
:::

Với $b = 0$ và $a = 1$, đây là một phần của @thm:fdet-alternative. Ở đó hai số chiều bằng nhau, vì chỉ số của $I + K$ bằng 0. Ở đây chúng có thể khác nhau. Fritz Noether công bố điều này năm 1920 [@noether1920f].

::: example ex:siec-solvability (Lại xét các hệ số bậc nhất)
Cho $\Gamma$ là đường tròn đơn vị và $f = \sum f_n t^n \in L^2(\Gamma)$. Ta giải
$$ (1 + t)\varphi + (1 - t)S\varphi = f . $$ {#eq:siec-linear}
Viết $\varphi = \varphi_+ + \varphi_-$ với $\varphi_+ = \sum_{n \ge 0} \varphi_n t^n$ và $\varphi_- = \sum_{n < 0} \varphi_n t^n$. Công thức @eq:siec-split cũng đúng với các hàm $a$ và $b$, nên phương trình trở thành
$$ 2\varphi_+ + 2t \, \varphi_- = f . $$
So sánh các hệ số của $t^n$. Lũy thừa $t^0$ có mặt trong cả hai số hạng:
$$ \varphi_n = \tfrac12 f_n \ (n \ge 1) , \qquad \varphi_0 + \varphi_{-1} = \tfrac12 f_0 , \qquad \varphi_{n-1} = \tfrac12 f_n \ (n \le -1) . $$ {#eq:siec-linear-solution}
Có nghiệm với mỗi $f$, và nghiệm có một hằng số tự do. Hạt nhân được sinh bởi $1 - \frac1t$. Theo phần 2 của định lý, phương trình chuyển vị có hạt nhân $\{0\}$. Vậy $\operatorname{ind} A = 1$.

Bây giờ ta đổi dấu của $b$, tức là giải $(1 + t)\varphi - (1 - t)S\varphi = f$. Đây là $2t\varphi_+ + 2\varphi_- = f$. Vế trái không có số hạng nào với $t^0$. Vậy $f_0 = 0$ là điều kiện cần. Nếu điều kiện này đúng, thì có đúng một nghiệm, với $\varphi_n = \frac12 f_{n+1}$ khi $n \ge 0$ và $\varphi_n = \frac12 f_n$ khi $n < 0$. Toán tử chuyển vị là $A^{\mathsf T}\psi = (1 + t)\psi + S \big( (1 - t)\psi \big)$. Với $\psi = \frac1t$, ta được $A^{\mathsf T}\psi = \frac1t + 1 + S \big( \frac1t - 1 \big) = 0$, và điều kiện @eq:siec-condition là $\int_\Gamma \frac{f(t)}{t} \, dt = 2\pi i f_0 = 0$. Vậy $\operatorname{ind} A = -1$.
:::

Hai phương trình có các hệ số $a + b = 2$, $a - b = 2t$ trong trường hợp thứ nhất, và $2t$, $2$ trong trường hợp thứ hai. Với $a + b = 2$ và $a - b = 2t^m$, phương trình là $2\varphi_+ + 2t^m\varphi_- = f$. Với $m \ge 0$, các lũy thừa $t^0, \ldots, t^{m-1}$ có mặt trong cả hai số hạng. Vậy hạt nhân có số chiều $m$, và mỗi $f$ đều được phép. Với $m < 0$, các lũy thừa $t^m, \ldots, t^{-1}$ không có mặt, nên có $|m|$ điều kiện và hạt nhân bằng $\{0\}$. Trong cả hai trường hợp, chỉ số là $m$. Đó là số vòng mà $\frac{a - b}{a + b}$ đi quanh 0 khi $t$ đi một vòng quanh $\Gamma$. @thm:rhpr-dominant chứng minh điều này với mọi đường cong và các hệ số liên tục Hölder. Mục 11.7 tìm lại cũng số ấy bằng một cách khác, với các hệ số liên tục, trên không gian $L^2(\Gamma)$.

::: pitfall pit:siec-adjoint (Liên hợp phức nào?)
Điều kiện @eq:siec-condition có $dt$ và không có liên hợp phức. Với độ dài cung và tích vô hướng, điều kiện là $\int_\Gamma f \bar\chi \, |dt| = 0$ với mọi $\chi$ có $A^*\chi = 0$. Ở đây $A^* = JA^{\mathsf T}J$, và trên một đường cong tổng quát, $S^*$ không phải là $S$ và cũng không phải là $-S$. Nếu viết $-S$ cho toán tử liên hợp mà vẫn dùng tích vô hướng, thì kết quả sai.
:::

## Các nghiệm trơn đến mức nào?

Các nghiệm của định lý chỉ thuộc $L^2(\Gamma)$. Với dữ kiện trơn, chúng tốt hơn. Với nhân $k$, ta cần nhiều hơn tính liên tục ở ngoài đường chéo. Ta nói rằng $k$ là một *nhân kiểu Hölder* với các số mũ $\beta$ và $\lambda$, trong đó $0 \le \beta < 1$ và $0 < \lambda \le 1$, nếu $k(t, \tau)$ liên tục với $t \ne \tau$ và thỏa mãn cả hai cận @eq:plem-weak-kernel. Các ví dụ là $\log|t - \tau|$ với mỗi $\beta > 0$ và $\lambda = 1$, và $\frac{b(t) - b(\tau)}{\tau - t}$ với $b \in C^\alpha(\Gamma)$, khi đó $\beta = 1 - \alpha$ và $\lambda = \alpha$ (@ex:plem-commutator).

::: proposition prop:siec-regularity (Các nghiệm liên tục Hölder) {lean="none: dựa trên toán tử S, mà thư viện không có"}
Cho $0 < \alpha < 1$, cho $a, b, f \in C^\alpha(\Gamma)$ sao cho $a(t)^2 \ne b(t)^2$ với mọi $t$, và cho $k$ là một nhân kiểu Hölder với các số mũ $\beta$ và $\lambda$. Cho $\varphi \in L^2(\Gamma)$ thỏa mãn $a\varphi + bS\varphi + K\varphi = f$.

1. Khi đó $\varphi \in C^\mu(\Gamma)$ với mỗi $\mu \le \alpha$ thỏa mãn $0 < \mu < \min(\lambda, 1 - \beta)$, sau khi thay đổi trên một tập có độ đo 0.
2. Nếu $K = 0$, thì $\varphi \in C^\alpha(\Gamma)$.
:::

::: proof
Toán tử chính quy hóa đưa phương trình về dạng $\varphi = Bf - E\varphi$, trong đó $E$ là một toán tử tích phân. Kế hoạch có bốn bước. Nhân của $E$ là kỳ dị yếu. Vì thế $\varphi$ bị chặn, và sau đó liên tục Hölder với một số mũ nhỏ. Cuối cùng, số mũ tăng lên đến số mũ trong mệnh đề. Trong chứng minh này, $M$ là một số không phụ thuộc vào $t$, $\tau$ và $\varphi$, và số này có thể khác nhau ở mỗi chỗ.

*Bước 1. Phương trình.* Theo @eq:siec-ba, $\varphi = Bf - eb \big( [a, S] + [b, S]S \big)\varphi - BK\varphi$. Vì $S^2 = I$, ta có $[b, S]S = b - SbS = -S[b, S]$. Với $B = e(aI - bS)$, điều này cho
$$ \varphi = Bf - E\varphi , \qquad E = eb \, [a, S] + ea K - eb \, SL , \qquad L = [b, S] + K . $$ {#eq:siec-improve}
Hàm $e = \frac{1}{a^2 - b^2}$ thuộc $C^\alpha(\Gamma)$. Theo chứng minh của @lem:siec-commutator, với $C^\alpha$ thay cho các hàm Lipschitz, các toán tử $[a, S]$ và $[b, S]$ có các nhân $\frac{a(t) - a(\tau)}{\pi i(\tau - t)}$ và $\frac{b(t) - b(\tau)}{\pi i(\tau - t)}$. Các nhân này là các nhân kiểu Hölder với các số mũ $1 - \alpha$ và $\alpha$. Đặt $\beta_* = \max(\beta, 1 - \alpha)$ và $\lambda_* = \min(\lambda, \alpha)$. Khi đó $0 < \beta_* < 1$. Các khoảng cách trên $\Gamma$ bị chặn, nên $L$ có một nhân $l$ kiểu Hölder với các số mũ $\beta_*$ và $\lambda_*$.

*Bước 2. Nhân của $SL$.* Ta chỉ ra rằng $SL$ là một toán tử tích phân trên $L^2(\Gamma)$ với một nhân $q$ và
$$ |q(t, \tau)| \le M \, |t - \tau|^{-\beta_*} . $$ {#eq:siec-composed}
Với $\varepsilon > 0$ và $t \ne \tau$, đặt
$$ q_\varepsilon(t, \tau) = \frac{1}{\pi i} \int_{|\tau_1 - t| > \varepsilon} \frac{l(\tau_1, \tau)}{\tau_1 - t} \, d\tau_1 . $$
Đặt $r = |t - \tau|$. Ta cắt miền lấy tích phân tại $|\tau_1 - t| = \frac r2$.

- Với $|\tau_1 - t| < \frac r2$, ta viết $l(\tau_1, \tau) = l(t, \tau) + \big( l(\tau_1, \tau) - l(t, \tau) \big)$. Số hạng thứ nhất cho $l(t, \tau)$ nhân với một hiệu của hai tích phân cắt cụt của $\frac{1}{\tau_1 - t}$. Theo phần 4 của @prop:plem-principal-value, số hạng này không vượt quá $Mr^{-\beta_*}$. Số hạng thứ hai không vượt quá $M |\tau_1 - t|^{\lambda_*} r^{-\beta_* - \lambda_*}$. Sau khi chia cho $|\tau_1 - t|$, tích phân của nó trên $|\tau_1 - t| < \frac r2$ không vượt quá $M r^{\lambda_*} r^{-\beta_* - \lambda_*} = M r^{-\beta_*}$.
- Với $|\tau_1 - t| \ge \frac r2$ và $|\tau_1 - \tau| < \frac r2$, hàm dưới dấu tích phân không vượt quá $\frac{2M}{r} |\tau_1 - \tau|^{-\beta_*}$, và tích phân của nó không vượt quá $\frac Mr r^{1 - \beta_*}$.
- Trong phần còn lại, $|\tau_1 - t| \le |\tau_1 - \tau| + r \le 3 |\tau_1 - \tau|$, nên hàm dưới dấu tích phân không vượt quá $M |\tau_1 - t|^{-1 - \beta_*}$. Tích phân của nó trên $|\tau_1 - t| \ge \frac r2$ không vượt quá $M r^{-\beta_*}$, vì $\beta_* > 0$.

Vậy $|q_\varepsilon(t, \tau)| \le M r^{-\beta_*}$ với mọi $\varepsilon$, và cũng các ước lượng ấy cho thấy $q(t, \tau) = \lim_{\varepsilon \to 0} q_\varepsilon(t, \tau)$ tồn tại. Đây là @eq:siec-composed. Bây giờ cho $\varphi$ bị chặn. Theo @prop:plem-weak-kernel, $L\varphi$ liên tục Hölder, nên
$$ (SL\varphi)(t) = \lim_{\varepsilon \to 0} \frac{1}{\pi i} \int_{|\tau_1 - t| > \varepsilon} \frac{(L\varphi)(\tau_1)}{\tau_1 - t} \, d\tau_1 = \lim_{\varepsilon \to 0} \int_\Gamma q_\varepsilon(t, \tau) \varphi(\tau) \, d\tau = \int_\Gamma q(t, \tau) \varphi(\tau) \, d\tau . $$
Đẳng thức thứ hai là định lý Fubini với $\varepsilon$ cố định, và đẳng thức cuối là định lý hội tụ bị trội. Cả hai vế đều là các toán tử bị chặn trên $L^2(\Gamma)$, vế phải theo phép thử Schur. Các hàm bị chặn trù mật, nên công thức đúng trên $L^2(\Gamma)$.

*Bước 3. Hàm $\varphi$ bị chặn.* Các hàm $e$, $a$, $b$ bị chặn, và $|Bf| \le M$ vì $Bf \in C^\alpha(\Gamma)$ theo @thm:plem-privalov. Vậy theo @eq:siec-improve và @eq:siec-composed, với hầu hết mọi $t$,
$$ |\varphi(t)| \le M + (R|\varphi|)(t) , \qquad (Ru)(t) = \int_\Gamma \frac{M}{|t - \tau|^{\beta_*}} \, u(\tau) \, |d\tau| . $$
Nhân của $R$ dương. Vì thế ta có thể thay bất đẳng thức vào chính nó. Sau $m$ bước, $|\varphi| \le M + RM + \dots + R^{m-1}M + R^m|\varphi|$. Nhân của $R$ là kỳ dị yếu. Theo @lem:fdet-regularity, có một số $m$ sao cho $R^m$ biến $L^2(\Gamma)$ vào $C(\Gamma)$. Do đó $\varphi$ bị chặn.

*Bước 4. Tính liên tục Hölder.* Theo @prop:plem-weak-kernel áp dụng cho hàm bị chặn $\varphi$, các hàm $[a, S]\varphi$ và $[b, S]\varphi$ thuộc $C^\mu(\Gamma)$ với mỗi $\mu < \alpha$, và $K\varphi \in C^\mu(\Gamma)$ với mỗi $\mu < \min(\lambda, 1 - \beta)$. Theo @thm:plem-privalov, điều này cũng đúng với ảnh qua $S$ của các hàm ấy. Vậy @eq:siec-improve cho $\varphi \in C^\mu(\Gamma)$ với mỗi $\mu < \min(\alpha, \lambda, 1 - \beta)$. Nếu $\alpha \geq \min(\lambda, 1 - \beta)$, thì đây là phần 1. Trong trường hợp kia, và với phần 2, còn phải đạt tới $\mu = \alpha$. Khi đó các số hạng có $K$ thuộc $C^\alpha(\Gamma)$. Vậy chỉ cần chỉ ra rằng:

*Nếu $\varphi \in C^\mu(\Gamma)$ với một $0 < \mu < 1$ nào đó, thì $[a, S]\varphi \in C^\alpha(\Gamma)$, và với $b$ cũng như vậy.* Cho $t, t' \in \Gamma$ và $h = |t - t'| > 0$, và xét $\int_\Gamma \frac{a(t) - a(\tau)}{\tau - t} \varphi(\tau) \, d\tau$ tại $t$ và tại $t'$. Các phần trên $|\tau - t| < 2h$ không vượt quá $M \int_{|\tau - t| < 2h} \big( |\tau - t|^{\alpha - 1} + |\tau - t'|^{\alpha - 1} \big) |d\tau| \le M h^\alpha$. Trong phần còn lại, hiệu của hai thương là
$$ \frac{a(t) - a(\tau)}{\tau - t} - \frac{a(t') - a(\tau)}{\tau - t'} = \frac{a(t) - a(t')}{\tau - t'} + \big( a(t) - a(\tau) \big) \frac{t - t'}{(\tau - t)(\tau - t')} . $$
Ở đó $|\tau - t'| \ge \frac12 |\tau - t|$. Vậy số hạng cuối không vượt quá $M h |\tau - t|^{\alpha - 2}$, và tích phân của nó trên $|\tau - t| \ge 2h$ không vượt quá $M h \cdot h^{\alpha - 1}$, vì $\alpha < 1$. Số hạng thứ nhất cho
$$ \big( a(t) - a(t') \big) \int_{|\tau - t| \ge 2h} \frac{\varphi(\tau)}{\tau - t'} \, d\tau . $$
Nhân tử đứng trước không vượt quá $M h^\alpha$. Vậy ta cần một cận của tích phân không phụ thuộc vào $h$. Viết $\varphi(\tau) = \varphi(t') + \big( \varphi(\tau) - \varphi(t') \big)$. Hiệu này cho một số hạng không vượt quá $M \int_\Gamma |\tau - t'|^{\mu - 1} |d\tau| \le M$. Số $\varphi(t')$ được nhân với $\int_{|\tau - t| \ge 2h} \frac{d\tau}{\tau - t'}$. Nếu ta thay $t'$ bằng $t$ ở mẫu số, thì sai số không vượt quá $\int_{|\tau - t| \ge 2h} \frac{2h}{|\tau - t|^2} |d\tau| \le M$, và các tích phân cắt cụt của $\frac{1}{\tau - t}$ bị chặn theo phần 4 của @prop:plem-principal-value. Vậy toàn bộ hiệu không vượt quá $M h^\alpha$.
:::

Số mũ của nghiệm có thể nhỏ hơn số mũ của dữ kiện, vì $K$ có thể là một toán tử xấu hơn $S$. Mệnh đề cũng đúng với phương trình chuyển vị $A^{\mathsf T}\psi = g$ nếu $k(\tau, t)$ là một nhân kiểu Hölder. Thật vậy, $S(b\psi) = bS\psi - [b, S]\psi$, nên
$$ A^{\mathsf T}\psi = a\psi - bS\psi + [b, S]\psi + K^{\mathsf T}\psi . $$ {#eq:siec-transposed-form}
Đây là một phương trình cùng dạng với toán tử bổ sung $[b, S]$, và phần cuối của chứng minh xử lý toán tử này. Vậy với dữ kiện trơn, tìm nghiệm trong $L^2(\Gamma)$ hay trong một không gian các hàm Hölder đều như nhau.

::: check chk:siec-solvability
1. Cho $b = 0$, $a = 1$. Viết @eq:siec-condition cho $\varphi + K\varphi = f$.
2. Trên đường tròn đơn vị, $f$ phải thỏa mãn điều kiện nào để $2\varphi_+ + 2t^{-2}\varphi_- = f$ có nghiệm?
3. Toán tử $A$ có chỉ số 2 và $\dim \ker A^{\mathsf T} = 1$. Nghiệm tổng quát có bao nhiêu hằng số tự do, và $f$ thỏa mãn bao nhiêu điều kiện?
:::
