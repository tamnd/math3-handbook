---
title: "Không điểm của các hàm L"
source: content/T3-analytic-number-theory/04-characters-l-functions/08-anch-zeros.md
source_hash: "cd1906fd"
translator: agent
reviewed_by: ""
---

Trong mục này, $\chi$ là một đặc trưng nguyên thủy modulo $q > 1$ với tính chẵn lẻ $a$.

## Không điểm tầm thường và không tầm thường

::: proposition prop:anch-zeros (Các không điểm nằm ở đâu)
1. Mọi không điểm của $\xi(s, \chi)$ nằm trong [[critical-strip|dải tới hạn]] $0 \le \sigma \le 1$. Chúng là các không điểm của $L(s, \chi)$ với $0 \le \sigma \le 1$, và có cùng cấp, chỉ trừ một trường hợp: khi $a = 0$, cấp của $\xi(s, \chi)$ tại $s = 0$ nhỏ hơn cấp của $L(s, \chi)$ một đơn vị.
2. Mọi không điểm khác của $L(s, \chi)$ là đơn và nằm tại $-a - 2k$, với các số nguyên $k \ge 0$ mà $a + 2k > 0$.
3. Nếu $\rho$ là một không điểm của $\xi(s, \chi)$, thì $1 - \bar\rho$ cũng vậy, còn $\bar\rho$ và $1 - \rho$ là các không điểm của $\xi(s, \bar\chi)$, với cùng cấp.
:::

::: proof
Với $\sigma > 1$, mọi thừa số trong @eq:anch-xi đều khác $0$. Theo @eq:anch-functional-equation, $\xi(s, \chi) \neq 0$ cả với $\sigma < 0$. Thừa số gamma không có không điểm, và nó có các cực điểm đơn tại các điểm $-a - 2k$ với $k \ge 0$. Tại một cực điểm với $a + 2k > 0$, hàm $\xi(s, \chi)$ hữu hạn và khác $0$, nên $L(s, \chi)$ có một không điểm đơn. Khi $a = 0$, còn có một cực điểm tại $s = 0$, và nó làm cấp của không điểm giảm đi một đơn vị khi ta chuyển từ $L$ sang $\xi$. Tại mọi điểm khác, các cấp bằng nhau. Phần 3 là @eq:anch-xi-reflection và $\overline{\xi(\bar s, \chi)} = \xi(s, \bar\chi)$.
:::

Các không điểm $0, -2, -4, \dots$ với $\chi$ chẵn và $-1, -3, -5, \dots$ với $\chi$ lẻ là các [[trivial-zero|không điểm tầm thường]]. Các không điểm của $\xi(s, \chi)$ là các [[nontrivial-zero|không điểm không tầm thường]] của $L(s, \chi)$. Ta viết chúng là $\rho = \beta_\rho + i \gamma_\rho$ và lặp lại chúng theo cấp. Với một đặc trưng phức, chỉ còn tính đối xứng $\rho \mapsto 1 - \bar\rho$, tức là phép đối xứng qua đường thẳng $\sigma = \frac12$.

::: example ex:anch-complex-zeros (Không có tính đối xứng qua trục thực)
Với đặc trưng modulo $5$ có $\chi(2) = i$, các không điểm với $|\gamma_\rho| \le 10$ nằm trên đường tới hạn, ở các chiều cao $-9.4429$, $-4.1329$, $6.1836$ và $8.4572$. Với $\bar\chi$, mọi dấu đều đổi. Với đặc trưng thực $\chi_{-4}$, các không điểm đi thành từng cặp $\frac12 \pm i\gamma$ (@fig:anch-strip).
:::

::: figure fig:anch-strip {fig=t3-anch-strip width=0.95}
Các không điểm của $L(s, \chi_{-4})$ với $\sigma > -8$ và $|t| \le 30$. Ở đây $t$ tăng sang phải, và $\sigma$ tăng lên trên. Có $20$ không điểm không tầm thường (các chấm), chúng nằm trên đường tới hạn (nét đứt). Các không điểm tầm thường (các vòng tròn) là $-1, -3, -5, -7$. Dải tới hạn là phần được tô.
:::

Chương 5 chứng minh rằng $L(1, \chi) \neq 0$ với mọi $\chi \neq \chi_0$, mà không dùng mục này. Vậy ta có thể dùng điều đó ở đây.

::: remark rem:anch-imprimitive (Không điểm khi đặc trưng không nguyên thủy)
Giả sử đặc trưng nguyên thủy $\chi^*$ modulo $f > 1$ cảm sinh $\chi$ modulo $q$. Theo @eq:anch-l-induced, $L(s, \chi)$ có các không điểm của $L(s, \chi^*)$ và các không điểm của $1 - \chi^*(p) p^{-s}$ với các số nguyên tố có $p \mid q$ và $p \nmid f$. Nếu $\chi^*(p) = e(\alpha)$, các không điểm mới là các điểm $\frac{2\pi i (\alpha + k)}{\log p}$ với $k \in \mathbb{Z}$, trên đường thẳng $\sigma = 0$. Với đặc trưng modulo $12$ được cảm sinh từ $\chi_{-4}$, ta có $\chi^*(3) = -1$, và các không điểm mới có các chiều cao $\pm 2.8596, \pm 8.5788, \dots$
:::

## Công thức tích

::: theorem thm:anch-product (Tích theo các không điểm)
Cho $\chi$ là một đặc trưng nguyên thủy modulo $q > 1$ với $L(1, \chi) \neq 0$, và cho $\rho$ chạy qua các không điểm không tầm thường của $L(s, \chi)$, được lặp lại theo cấp. Khi đó $\sum_\rho |\rho|^{-1 - \varepsilon} < \infty$ với mỗi $\varepsilon > 0$, có vô hạn $\rho$, và
$$ \xi(s, \chi) = \xi(0, \chi) \, e^{B(\chi) s} \prod_\rho \Big( 1 - \frac s\rho \Big) e^{s/\rho} , $$ {#eq:anch-product}
trong đó tích hội tụ tuyệt đối và đều địa phương. Hằng số là $B(\chi) = \frac{\xi'}{\xi}(0, \chi)$, và
$$ B(\bar\chi) = \overline{B(\chi)} , \qquad \operatorname{Re} B(\chi) = - \sum_\rho \operatorname{Re} \frac1\rho . $$ {#eq:anch-b-sum}
Các số hạng của tổng cuối không âm, và tổng này hội tụ.
:::

::: proof
*Bước 1: tốc độ tăng.* Với $\sigma \ge \frac12$, cận thứ hai trong @eq:anch-l-tail là $|L(s, \chi)| \le 2q|s|$. Theo @thm:anzf-stirling, $\log |\Gamma(\frac{s + a}{2})| \le C |s| \log |s|$ với $\sigma \ge \frac12$ và $|s| \ge 2$. Vậy ở đó $|\xi(s, \chi)| \le \exp(C' |s| \log |s|)$, trong đó hằng số $C'$ phụ thuộc vào $q$. Phương trình hàm cho điều tương tự với $\sigma < \frac12$, vì $|W(\chi)| = 1$. Với $\sigma \ge 2$ thực ta có $|L(\sigma, \chi)| \ge 2 - \zeta(2) > 0.35$, và công thức Stirling cho $\frac1\sigma \log |\xi(\sigma, \chi)| \to \infty$. Do đó $\xi(s, \chi)$ có cấp $1$, và nó không có dạng $P(s) e^{Bs}$ với một đa thức $P$.

*Bước 2: công thức tích.* Vì $L(1, \chi) \neq 0$, ta cũng có $L(1, \bar\chi) = \overline{L(1, \chi)} \neq 0$, và $\xi(0, \chi) = W(\chi) \xi(1, \bar\chi) \neq 0$. @prop:ent-zero-count cho sự hội tụ của $\sum |\rho|^{-1 - \varepsilon}$, và @thm:ent-hadamard với $p = 1$ cho @eq:anch-product. Nếu chỉ có hữu hạn $\rho$, vế phải sẽ là $P(s) e^{Bs}$, trái với Bước 1.

*Bước 3: hằng số.* Theo @eq:ent-log-derivative, ngoài các không điểm,
$$ \frac{\xi'}{\xi}(s, \chi) = B(\chi) + \sum_\rho \Big( \frac{1}{s - \rho} + \frac1\rho \Big) , $$ {#eq:anch-xi-log-derivative}
và chuỗi này hội tụ tuyệt đối. Tại $s = 0$, vế trái là $B(\chi)$. Liên hợp của $\xi(\bar s, \chi)$ là $\xi(s, \bar\chi)$, nên $B(\bar\chi) = \overline{B(\chi)}$. Theo phương trình hàm, $\frac{\xi'}{\xi}(0, \chi) = - \frac{\xi'}{\xi}(1, \bar\chi)$. Các không điểm ứng với $\bar\chi$ là các số $\bar\rho$. Vậy $B(\chi) = - B(\bar\chi) - \sum_\rho \big( \frac{1}{1 - \bar\rho} + \frac{1}{\bar\rho} \big)$. Lấy phần thực. Vì $0 \le \beta_\rho \le 1$ và $\sum |\rho|^{-2} < \infty$, các số hạng $\operatorname{Re} \frac{1}{\bar\rho} = \frac{\beta_\rho}{|\rho|^2}$ và $\operatorname{Re} \frac{1}{1 - \bar\rho}$ không âm và có tổng hội tụ. Hai tổng này bằng nhau, vì $\rho \mapsto 1 - \bar\rho$ hoán vị các không điểm. Do đó $2 \operatorname{Re} B(\chi) = -2 \sum_\rho \operatorname{Re} \frac1\rho$.
:::

::: corollary cor:anch-log-derivative (Đạo hàm lôgarit)
Cho $\chi$ là một đặc trưng nguyên thủy modulo $q > 1$. Với mọi $s$ không phải là không điểm của $L(s, \chi)$ và cũng không phải là cực điểm của thừa số gamma,
$$ \frac{L'}{L}(s, \chi) = B(\chi) - \frac12 \log \frac q\pi - \frac12 \, \frac{\Gamma'}{\Gamma}\Big( \frac{s + a}{2} \Big) + \sum_\rho \Big( \frac{1}{s - \rho} + \frac1\rho \Big) , $$ {#eq:anch-log-derivative}
$$ \operatorname{Re} \frac{L'}{L}(s, \chi) = - \frac12 \log \frac q\pi - \frac12 \operatorname{Re} \frac{\Gamma'}{\Gamma}\Big( \frac{s + a}{2} \Big) + \sum_\rho \operatorname{Re} \frac{1}{s - \rho} . $$ {#eq:anch-log-derivative-real}
:::

::: proof
Giả thiết của @thm:anch-product đúng theo Chương 5. Lấy đạo hàm lôgarit của @eq:anch-xi và dùng @eq:anch-xi-log-derivative. Với công thức thứ hai, lấy phần thực. Theo @eq:anch-b-sum, tổng của các số hạng $\operatorname{Re} \frac1\rho$ và $\operatorname{Re} B(\chi)$ triệt tiêu nhau.
:::

Chương 6 cần công thức thứ hai. Với $\sigma > 1$, mỗi số hạng $\operatorname{Re} \frac{1}{s - \rho} = \frac{\sigma - \beta_\rho}{|s - \rho|^2}$ đều dương.

## Độ lớn trong dải tới hạn

::: proposition prop:anch-convexity (Cận theo tính lồi)
Cho $\varepsilon > 0$. Với mọi đặc trưng nguyên thủy $\chi$ modulo $q > 1$, với $0 \le \sigma \le 1$ và mọi $t$ thực,
$$ L(\sigma + it, \chi) = O_\varepsilon\Big( \big( q (|t| + 2) \big)^{\frac{1 - \sigma}{2} + \varepsilon} \Big) . $$ {#eq:anch-convexity}
Hằng số chỉ phụ thuộc vào $\varepsilon$.
:::

::: proof
Ta chặn $L$ trên hai đường thẳng rồi dùng @thm:anzf-phragmen-lindelof. Ta có thể giả sử $\varepsilon \le 1$. Trên đường thẳng $\sigma = 1 + \varepsilon$ ta có $|L(s, \chi)| \le \zeta(1 + \varepsilon)$. Trên đường thẳng $\sigma = -\varepsilon$, phương trình hàm @eq:anch-l-asymmetric cho
$$ |L(-\varepsilon + it, \chi)| = O_\varepsilon\Big( \big( q (|t| + 2) \big)^{\frac12 + \varepsilon} \Big) . $$ {#eq:anch-left-line}
Với $|t| \ge 2$, đây là @eq:anch-factor-size. Với $|t| \le 2$, thương của hai hàm gamma bị chặn theo $\varepsilon$, vì nó liên tục theo $t$.

Bây giờ cố định một số thực $t_0$, đặt $Q = q (|t_0| + 2)$, và với $z = x + iy$ đặt
$$ G(z) = L(z + it_0, \chi) \, Q^{\frac{z - 1 - \varepsilon}{2}} \, e^{z^2} \qquad (-\varepsilon \le x \le 1 + \varepsilon) . $$
Ở đây $|e^{z^2}| \le e^4 e^{-y^2}$. Theo @eq:anch-l-polynomial, hàm $G$ bị chặn trong dải này, nên nó thỏa mãn @eq:anzf-pl-growth. Trên cạnh phải, $|G(z)| \le e^4 \zeta(1 + \varepsilon)$. Trên cạnh trái, $|t_0 + y| + 2 \le (|t_0| + 2)(1 + |y|)$, nên theo @eq:anch-left-line, $|G(z)| = O_\varepsilon\big( (1 + |y|)^{\frac12 + \varepsilon} e^{-y^2} \big) = O_\varepsilon(1)$. Vậy $|G(z)| = O_\varepsilon(1)$ trong toàn dải. Tại $z = \sigma$, điều này có nghĩa là $|L(\sigma + it_0, \chi)| = O_\varepsilon\big( Q^{\frac{1 + \varepsilon - \sigma}{2}} \big)$.
:::

Với một đặc trưng không nguyên thủy, tích hữu hạn trong @eq:anch-l-induced thêm một thừa số không vượt quá $2^{\omega(q)}$.

::: check chk:anch-zeros
1. Cho $\chi$ chẵn, nguyên thủy và phức. Các không điểm tầm thường của $L(s, \bar\chi)$ là gì?
2. Một không điểm $\rho = 0.6 + 7i$ của $L(s, \chi)$ sẽ cho thêm ba điểm mà tại đó $L(s, \chi)$ hoặc $L(s, \bar\chi)$ bằng $0$. Đó là những điểm nào, và ứng với hàm nào?
:::
