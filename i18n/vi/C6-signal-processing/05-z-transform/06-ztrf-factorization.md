---
title: "Phân tích một phổ công suất thành thừa số"
source: content/C6-signal-processing/05-z-transform/06-ztrf-factorization.md
source_hash: "34ee6c92"
translator: agent
reviewed_by: ""
---

Ta muốn có một bộ lọc hữu hạn với bình phương độ lợi $R(\omega) = 5 + 4\cos\omega$. Hãy thử hai hệ số, $H(z) = h_0 + h_1/z$ với các số thực. Khi đó $|H(e^{i\omega})|^2 = h_0^2 + h_1^2 + 2h_0h_1\cos\omega$, nên ta cần $h_0^2 + h_1^2 = 5$ và $h_0h_1 = 2$. Các nghiệm là $(2, 1)$ và $(1, 2)$, và hai cặp ấy với dấu ngược lại. Có phải lúc nào cũng có nghiệm không? Và nghiệm nào trong số đó là tốt nhất?

## Định lý Fejér và Riesz

::: theorem thm:ztrf-fejer-riesz (Định lý Fejér-Riesz) {lean="none: Mathlib has no Fejer-Riesz theorem for nonnegative trigonometric polynomials"}
Cho $R(\omega) = \sum_{k=-M}^{M} r_k e^{-ik\omega}$ là một [[trigonometric-polynomial|đa thức lượng giác]] với $R(\omega) \ge 0$ với mọi $\omega$ thực và $r_M \ne 0$.

(a) Có một đa thức $H(z) = \sum_{k=0}^{M} h_k z^{-k}$ theo $\frac1z$, với $h_0 \ne 0$ và $h_M \ne 0$, sao cho $R(\omega) = |H(e^{i\omega})|^2$ với mọi $\omega$.

(b) Ta có thể chọn $H$ với mọi không điểm nằm trong hình tròn đơn vị đóng $|z| \le 1$. Đa thức $H$ này là duy nhất, sai khác một thừa số hằng có môđun $1$.

(c) Nếu mọi $r_k$ đều thực thì đa thức $H$ của (b) có thể chọn với các hệ số thực, và khi đó nó là duy nhất, sai khác dấu.
:::

Để áp dụng **định lý Fejér-Riesz** khi $r_M = 0$, cho $M$ là chỉ số lớn nhất với $r_M \ne 0$. Với $R = 0$ thì thừa số là $H = 0$.

::: proof
Ta nhìn $R$ như một đa thức theo $z = e^{i\omega}$, chỉ ra rằng các không điểm của nó đi thành từng cặp, rồi giao cho $H$ một không điểm của mỗi cặp.

*Các cặp.* Vì $R$ thực nên $r_{-k} = \bar r_k$. Đa thức $G(z) = \sum_{k=-M}^{M} r_k z^{M-k}$ có bậc $2M$ và $G(0) = r_M \ne 0$. Trên đường tròn đơn vị $G(e^{i\omega}) = e^{iM\omega} R(\omega)$. Hệ thức $r_{-k} = \bar r_k$ cho $z^{2M}\, \overline{G(1/\bar z)} = G(z)$. Vậy với mỗi không điểm $\zeta$, điểm $1/\bar\zeta$ cũng là một không điểm có cùng cấp. Với $|\zeta| \ne 1$ đây là hai điểm khác nhau, một điểm ở trong và một điểm ở ngoài đường tròn.

*Các không điểm trên đường tròn có cấp chẵn.* Cho $\zeta = e^{i\omega_1}$ là một không điểm cấp $m$. Khi đó $R(\omega) = (\omega - \omega_1)^m g(\omega)$ với một hàm $g$ liên tục và $g(\omega_1) \ne 0$, vì $\frac{e^{i\omega} - e^{i\omega_1}}{\omega - \omega_1}$ có giới hạn $i\zeta \ne 0$. Nếu $m$ lẻ thì $g(\omega) = R(\omega) (\omega - \omega_1)^{-m}$ là $\ge 0$ ở bên phải $\omega_1$ và $\le 0$ ở bên trái. Vậy $g(\omega_1) = 0$, mâu thuẫn.

*Thừa số.* Lấy mọi không điểm của $G$ trong hình tròn mở với cấp của chúng, và mỗi không điểm trên đường tròn với một nửa cấp của nó. Đó là $M$ số $\zeta_1, \dots, \zeta_M$, và không số nào bằng $0$. Toàn bộ các không điểm của $G$ là các $\zeta_i$ và các $1/\bar\zeta_i$, và hệ số cao nhất là $r_{-M} = \bar r_M$. Với $|z| = 1$ ta có $|z - 1/\bar\zeta| = |\bar\zeta z - 1| / |\zeta| = |z - \zeta| / |\zeta|$. Do đó
$$ R(\omega) = |G(e^{i\omega})| = c^2 \prod_{i=1}^{M} |e^{i\omega} - \zeta_i|^2 , \qquad c^2 = \frac{|r_M|}{\prod_i |\zeta_i|} , $$
và $H(z) = c \prod_i (1 - \zeta_i/z)$ là thừa số của (a) và (b).

*Tính duy nhất.* Cho $H$ là một thừa số bất kỳ như trong (a). Đẳng thức $z^{-M} G(z) = H(z)\, \overline{H(1/\bar z)}$ đúng trên đường tròn đơn vị. Cả hai vế đều chỉnh hình khi $z \ne 0$, nên nó đúng ở mọi nơi. Do đó các không điểm của $H$ và các ảnh đối xứng của chúng là các không điểm của $G$. Nếu mọi không điểm của $H$ nằm trong hình tròn đóng thì chúng là các $\zeta_i$. Hằng số được $R$ xác định, sai khác một thừa số có môđun $1$.

(c) Với các $r_k$ thực, tập các $\zeta_i$ cùng với cấp của chúng không thay đổi khi lấy liên hợp. Vậy tích có các hệ số thực.
:::

Với mỗi cặp không nằm trên đường tròn đơn vị, ta lấy điểm nào cũng được. Nếu $2M$ không điểm khác nhau và không điểm nào nằm trên đường tròn thì có $2^M$ thừa số, sai khác các hằng số có môđun $1$ (@fig:ztrf-factor).

::: figure fig:ztrf-factor {fig=c6-ztrf-factor width=1}
Thừa số của $R(\omega) = |H(e^{i\omega})|^2$ với $H(z) = (1 - 0.5/z)(1 - 0.8/z + 0.64/z^2)$. (a) Sáu không điểm của $G$. Các đoạn thẳng nối mỗi không điểm với ảnh đối xứng của nó, và thừa số lấy các không điểm ở bên trong (tô đặc). (b) $R(\omega)$. (c) Năng lượng trong những hệ số đầu tiên của bốn bộ lọc thực có độ lợi này. Nét liền: mọi không điểm ở bên trong. Ba đường còn lại nằm dưới nó cho đến hệ số cuối cùng.
:::

::: example ex:ztrf-factor (Thừa số của $5 + 4\cos\omega$)
Ở đây $r_0 = 5$ và $r_1 = r_{-1} = 2$, nên $G(z) = 2z^2 + 5z + 2 = 2(z + \frac12)(z + 2)$. Các không điểm $-\frac12$ và $-2$ là một cặp. Lựa chọn $\zeta_1 = -\frac12$ cho $c^2 = 4$ và $H(z) = 2(1 + \frac{1}{2z}) = 2 + \frac1z$. Lựa chọn $-2$ cho $1 + \frac2z$.
:::

::: algorithm alg:ztrf-spectral-factor (Thừa số của một phổ công suất dương)
1. đầu vào: các số thực $r_0, \dots, r_M$ với $r_M \ne 0$ và $r_0 + 2\sum_{k \ge 1} r_k \cos k\omega > 0$ với mọi $\omega$.
2. Tính $2M$ nghiệm của $G(z) = \sum_{k=-M}^{M} r_{|k|} z^{M-k}$.
3. Nhân ra tích $\prod_i (1 - \zeta_i/z)$ lấy theo $M$ nghiệm có $|\zeta_i| < 1$.
4. Nhân các hệ số của bộ lọc với cùng một hằng số, sao cho $\sum_k h_k^2 = r_0$.
5. đầu ra: các hệ số $h_0, \dots, h_M$.
:::

Bước 4 dùng sự kiện là trung bình của $R$ trên một chu kỳ bằng $r_0$, còn trung bình của $|H(e^{i\omega})|^2$ bằng $\sum_k |h_k|^2$. Bước 3 cần $R > 0$. Phép làm tròn tách một nghiệm kép trên đường tròn thành hai nghiệm cách nhau khoảng $10^{-8}$, và khi đó việc chọn lấy một nửa không còn an toàn nữa.

## Bộ lọc có năng lượng đến sớm nhất

::: definition def:ztrf-minimum-phase (Pha tối thiểu)
Một bộ lọc hữu hạn $H(z) = \sum_{k=0}^{M} h_k z^{-k}$ với $h_0 \ne 0$ có **pha tối thiểu** nếu mọi không điểm của nó nằm trong hình tròn đơn vị đóng $|z| \le 1$.
:::

::: lean def:ztrf-minimum-phase
:::

Theo định lý, mỗi độ lợi của một bộ lọc hữu hạn thuộc về đúng một bộ lọc có pha tối thiểu, sai khác một hằng số có môđun $1$. Nếu không không điểm nào nằm trên đường tròn thì các cực điểm của $\frac1H$ ở bên trong, nên $H$ có một bộ lọc nghịch đảo nhân quả và ổn định. Tiếng vọng $1 + az^{-D}$ có pha tối thiểu khi $|a| \le 1$.

::: proposition prop:ztrf-energy-delay (Năng lượng đến sớm nhất) {lean="none: the partial energies of a minimum-phase filter need the all-pass factors of the zeros outside the disc and their effect on partial sums, which have no short proof from Mathlib"}
Cho $H$ có pha tối thiểu và có các hệ số $h_0, \dots, h_M$. Cho $g_0, \dots, g_M$ là các hệ số của một bộ lọc có cùng độ lợi, $|\hat g(\omega)| = |\hat h(\omega)|$ với mọi $\omega$. Khi đó
$$ \sum_{k=0}^{n} |g_k|^2 \le \sum_{k=0}^{n} |h_k|^2 \qquad (0 \le n \le M) , $$ {#eq:ztrf-energy}
với dấu bằng khi $n = M$. Nói riêng, $|g_0| \le |h_0|$.
:::

::: proof
Với $n = M$ cả hai vế đều là trung bình của bình phương độ lợi. Phần còn lại suy ra từ một bước, @exr:ztrf-energy: khi thay một không điểm $\zeta$ bên trong hình tròn bằng ảnh đối xứng của nó, tức là thay $H = (1 - \zeta/z) F$ bằng $\tilde H = (z^{-1} - \bar\zeta) F$, thì
$$ \sum_{k=0}^{n} |h_k|^2 - \sum_{k=0}^{n} |\tilde h_k|^2 = (1 - |\zeta|^2)\, |f_n|^2 \ge 0 , $$ {#eq:ztrf-energy-step}
trong đó $f_n$ là các hệ số của $F$. Các không điểm khác có thể nằm ở bất cứ đâu.

Bây giờ cho $G$ là một bộ lọc có cùng độ lợi. Viết $G(z) = z^{-l} G_1(z)$, trong đó hệ số đầu tiên của $G_1$ khác $0$. Thừa số $z^{-l}$ chỉ làm giảm các tổng riêng, nên ta có thể lấy $G = G_1$. Theo phần về tính duy nhất của @thm:ztrf-fejer-riesz, các không điểm của $G$ là các không điểm của $H$, trong đó một số không điểm bên trong hình tròn được thay bằng ảnh đối xứng của chúng. Vậy hữu hạn bước @eq:ztrf-energy-step, là những bước giữ nguyên độ lợi, dẫn từ $H$ đến $G$, sai khác một hằng số có môđun $1$.
:::

Với $5 + 4\cos\omega$ các tổng riêng là $4, 5$ cho $(2, 1)$ và $1, 5$ cho $(1, 2)$. Trong hình, bộ lọc với các hệ số $(1, -1.3, 1.04, -0.32)$ có $69$ phần trăm năng lượng nằm ở hai hệ số đầu. Khi mọi không điểm bị lấy đối xứng, các hệ số xuất hiện theo thứ tự ngược lại, và hai hệ số đầu giữ $31$ phần trăm. Độ trễ tăng thêm với mỗi không điểm bị lấy đối xứng, do thừa số toàn thông của @prop:ztrf-all-pass[(c)], và điều này giải thích tên gọi.

Chương 7 cần các bộ lọc có bình phương độ lợi cho trước và có nhiều không điểm tại $-1$, và @thm:ztrf-fejer-riesz cung cấp chúng, với các hệ số thực.

::: check chk:ztrf-factorization
1. Phân tích $R(\omega) = 2 + 2\cos\omega$ thành thừa số. Không điểm nằm ở đâu, và có bao nhiêu thừa số, sai khác dấu?
2. Có một bộ lọc hữu hạn với bình phương độ lợi $1 + 4\cos\omega$ không? Còn với $1 + \cos\omega + \cos 2\omega$?
3. Bộ lọc với các hệ số $(1, -2.5, 1)$ không có pha tối thiểu. Tìm các hệ số có cùng độ lợi mà có pha tối thiểu.
:::
