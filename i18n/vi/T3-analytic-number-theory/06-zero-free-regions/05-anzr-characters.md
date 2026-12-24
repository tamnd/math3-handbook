---
title: "Các đặc trưng và không điểm ngoại lệ"
source: content/T3-analytic-number-theory/06-zero-free-regions/05-anzr-characters.md
source_hash: "2430f9f7"
translator: agent
reviewed_by: ""
---

## Chỗ chứng minh không còn đủ

Cho $\chi$ là một đặc trưng modulo $q$ với $\chi \neq \chi_0$, và cho $\sigma > 1$. Nếu $\gcd(n, q) = 1$, thì $\chi(n) n^{-it} = e^{i\theta}$ với một $\theta$ nào đó. Cộng các bất đẳng thức @eq:anzr-angle với các trọng số $\Lambda(n) n^{-\sigma}$ theo các $n$ này:
$$ -\operatorname{Re} \Big( 3 \, \frac{L'}{L}(\sigma, \chi_0) + 4 \, \frac{L'}{L}(\sigma + it, \chi) + \frac{L'}{L}(\sigma + 2it, \chi^2) \Big) \ge 0 . $$ {#eq:anzr-three-characters}
Số hạng thứ ba ứng với đặc trưng $\chi^2$. Nếu $\chi$ là thực, thì $\chi^2 = \chi_0$, và $L(s, \chi_0)$ có một cực điểm tại $1$. Với $t = 0$, số hạng thứ ba khoảng $\frac1\delta$ tại $\sigma = 1 + \delta$. Khi đó một không điểm thực $\beta$ cho bất đẳng thức $\frac{4}{\delta + 1 - \beta} \le \frac3\delta + \frac1\delta + \dots$, và bất đẳng thức này đúng với mọi $\beta < 1$. Khi đó chứng minh không cho ta biết gì. Bất đẳng thức $1 + \chi(n) \ge 0$ không tốt hơn: nó cho $\frac{1}{\delta + 1 - \beta} \le \frac1\delta + \dots$

Vậy phương pháp này không thể loại trừ một không điểm thực của một đặc trưng thực ở gần $1$. Nó có thể loại trừ hai không điểm như vậy, vì $\frac2\delta$ lớn hơn $\frac1\delta$.

## Công thức địa phương cho các đặc trưng

Ta cần @lem:anzr-local cho mọi $L(s, \chi)$ với cùng một hằng số.

::: lemma lem:anzr-near-zeros (Công thức địa phương cho hàm L)
Có một hằng số tuyệt đối $C_1 \ge 12$ với tính chất sau. Cho $\chi$ là một đặc trưng modulo $q \ge 1$, cho $t$ là số thực, và đặt $s_0 = \frac{17}{16} + it$ và $\mathcal{L} = \log(q (|t| + 2))$. Đặt $E_0 = 1$ nếu $\chi = \chi_0$ và $E_0 = 0$ nếu không. Khi đó với $|s - s_0| \le \frac18$, nếu $s$ không phải là không điểm của $L(s, \chi)$, và $s \neq 1$ khi $\chi = \chi_0$,
$$ \Big| \frac{L'}{L}(s, \chi) + \frac{E_0}{s - 1} - \sum_{|\rho - s_0| \le 1/4} \frac{1}{s - \rho} \Big| \le C_1 \mathcal{L} , $$ {#eq:anzr-near-zeros}
trong đó $\rho$ chạy qua các không điểm của $L(s, \chi)$.
:::

::: proof
Trước hết giả sử $\chi \neq \chi_0$. Trong đĩa $|s - s_0| \le \frac12$ ta có $\sigma \ge \frac{9}{16}$ và $|s| \le |t| + 3$. Theo @eq:anch-l-tail, $|L(s, \chi)| \le \frac{q |s|}{\sigma} \le 2q (|t| + 3)$. Hơn nữa $\frac{1}{|L(s_0, \chi)|} \le \sum_n n^{-17/16} \le 17$. Vậy ta có thể lấy $M = \log(34 q (|t| + 3))$ trong @lem:anzr-local. Số này không vượt quá một hằng số nhân với $\mathcal{L}$, vì $\mathcal{L} \ge \log 2$.

Với $\chi = \chi_0$, dùng $f(s) = (s - 1) \zeta(s)$, một hàm nguyên. Theo @cor:anzf-polynomial-growth, và theo tính liên tục ở các độ cao dưới $1$, giá trị tuyệt đối của nó trong đĩa không vượt quá một hằng số nhân với một lũy thừa của $|t| + 2$. Hơn nữa $|f(s_0)| \ge \frac{1}{16} \cdot \frac{1}{17}$. Vậy công thức đúng cho $\frac{f'}{f} = \frac{\zeta'}{\zeta} + \frac{1}{s - 1}$. Trong $\sigma > 0$, các không điểm của $L(s, \chi_0)$ là các không điểm của $\zeta(s)$, và theo @eq:anch-l-induced
$$ \frac{L'}{L}(s, \chi_0) = \frac{\zeta'}{\zeta}(s) + \sum_{p \mid q} \frac{\log p}{p^s - 1} . $$ {#eq:anzr-principal}
Với $\sigma \ge \frac{15}{16}$, tổng cuối có giá trị tuyệt đối không vượt quá $\sum_{p \mid q} \frac{\log p}{2^{15/16} - 1} \le 1.1 \log q$. Bây giờ lấy hằng số lớn hơn trong hai hằng số.
:::

Như trong @eq:anzr-one-sided, ta có thể bỏ các không điểm. Với $1 < \sigma \le \frac{19}{16}$ và mọi tập $S$ gồm các không điểm có $|\rho - s_0| \le \frac14$,
$$ -\operatorname{Re} \frac{L'}{L}(\sigma + it, \chi) \le \operatorname{Re} \frac{E_0}{\sigma + it - 1} - \sum_{\rho \in S} \operatorname{Re} \frac{1}{\sigma + it - \rho} + C_1 \mathcal{L} . $$ {#eq:anzr-one-sided-l}
Tại $s = \sigma$ và với $\chi = \chi_0$ có một cận tốt hơn, không chứa $C_1$. Theo @eq:anzr-principal và @eq:anzr-pole, $-\frac{L'}{L}(\sigma, \chi_0) \le -\frac{\zeta'}{\zeta}(\sigma) < \frac{1}{\sigma - 1}$.

## Hai đặc trưng thực

::: lemma lem:anzr-two-characters (Hai đặc trưng thực)
Cho $\chi_1$ modulo $q_1$ và $\chi_2$ modulo $q_2$ là các đặc trưng thực, và gọi $\chi_1 \chi_2$ là đặc trưng $n \mapsto \chi_1(n) \chi_2(n)$ modulo $q_1 q_2$. Khi đó với $\sigma > 1$
$$ -\frac{\zeta'}{\zeta}(\sigma) - \frac{L'}{L}(\sigma, \chi_1) - \frac{L'}{L}(\sigma, \chi_2) - \frac{L'}{L}(\sigma, \chi_1 \chi_2) \ge 0 . $$ {#eq:anzr-two-characters}
Nếu $\chi_1$ và $\chi_2$ được cảm sinh từ hai đặc trưng nguyên thủy khác nhau, thì $\chi_1 \chi_2$ không phải là đặc trưng chính.
:::

::: proof
Vế trái là $\sum_n \Lambda(n) n^{-\sigma} (1 + \chi_1(n))(1 + \chi_2(n))$, và mỗi thừa số $1 + \chi_i(n)$ bằng $0$, $1$ hoặc $2$. Nếu $\chi_1 \chi_2$ là đặc trưng chính, thì $\chi_1(n) = \chi_2(n)$ với mọi $n$ nguyên tố cùng nhau với $q_1 q_2$. Vậy $\chi_1$ và $\chi_2$ cảm sinh cùng một đặc trưng modulo $q_1 q_2$, và theo @thm:anch-primitive, cả hai được cảm sinh từ cùng một đặc trưng nguyên thủy.
:::

## Định lý

::: theorem thm:anzr-characters (Miền không chứa không điểm cho các đặc trưng)
Có một hằng số tuyệt đối $c$ với $0 < c \le \frac{1}{4100}$ sao cho với mỗi $q \ge 1$, tích $\prod_\chi L(s, \chi)$ theo mọi đặc trưng modulo $q$ có nhiều nhất một không điểm trong miền
$$ \sigma \ge 1 - \frac{c}{\log(q (|t| + 2))} . $$ {#eq:anzr-characters}
Nếu có, thì không điểm đó là thực và đơn, và nó là không điểm của $L(s, \chi)$ với một đặc trưng thực $\chi \neq \chi_0$.
:::

::: proof
*Lựa chọn.* Đặt $a = \frac{1}{24 C_1}$ và $c = \frac{a}{20} = \frac{1}{480 C_1}$. Vì $C_1 \ge 12$ nên $c < \frac{1}{4100}$. Vậy theo @thm:anzr-zeta, hàm $L(s, \chi_0)$ không có không điểm nào trong miền. Cho $\rho = \beta + i\gamma$ là một không điểm của $L(s, \chi)$ trong miền với $\chi \neq \chi_0$, và đặt $\mathcal{L} = \log(q (|\gamma| + 2))$, $\delta = \frac{a}{\mathcal{L}}$ và $\sigma = 1 + \delta$. Khi đó $1 - \beta \le \frac{\delta}{20}$, và $\beta \le 1$ theo tích Euler. Vậy $\rho$ đủ gần để dùng được trong @eq:anzr-one-sided-l, và $\operatorname{Re} \frac{1}{\sigma + i\gamma - \rho} = \frac{1}{\sigma - \beta} \ge \frac{1}{1.05 \, \delta}$. Ta cũng lưu ý rằng $C_1 \mathcal{L} = \frac{1}{24 \delta}$. Ở độ cao $2\gamma$, lôgarit tương ứng không vượt quá $2 \mathcal{L}$.

*Đặc trưng phức.* Giả sử $\chi^2 \neq \chi_0$. Khi đó @eq:anzr-three-characters tại $t = \gamma$ cho $\frac{4}{1.05 \, \delta} < \frac3\delta + 4 C_1 \mathcal{L} + 2 C_1 \mathcal{L} = \frac{3.25}{\delta}$. Điều này sai, vì $\frac{4}{1.05} > 3.8$.

*Đặc trưng thực, $|\gamma|$ lớn.* Giả sử $\chi^2 = \chi_0$ và $|\gamma| \ge \frac\delta2$. Số hạng thứ ba có thêm phần $\operatorname{Re} \frac{1}{\delta + 2i\gamma} = \frac{\delta}{\delta^2 + 4\gamma^2} \le \frac{1}{2\delta}$. Vậy vế phải trở thành $\frac{3.75}{\delta}$, và số này vẫn nhỏ hơn $\frac{3.8}{\delta}$.

*Đặc trưng thực, $|\gamma|$ nhỏ.* Giả sử $0 < |\gamma| < \frac\delta2$. Bây giờ $\bar\rho$ cũng là một không điểm. Dùng $1 + \chi(n) \ge 0$ tại điểm thực $\sigma$, với đĩa quanh $\frac{17}{16}$ và với cả hai không điểm. Hai số hạng cho $\frac{2x}{x^2 + \gamma^2}$ với $x = \sigma - \beta \in [\delta, 1.05 \, \delta]$. Với $|\gamma| < x$, biểu thức này giảm khi $x$ hoặc $|\gamma|$ tăng. Vậy nó ít nhất là $\frac{2 \cdot 1.05}{1.05^2 + 0.25} \cdot \frac1\delta > \frac{1.55}{\delta}$. Do đó
$$ 0 \le -\frac{L'}{L}(\sigma, \chi_0) - \frac{L'}{L}(\sigma, \chi) < \frac1\delta - \frac{1.55}{\delta} + \frac{1}{24 \delta} < 0 , $$
và đây là một mâu thuẫn. Vậy mọi không điểm trong miền đều là số thực.

*Hai không điểm thực của một đặc trưng.* Đặt $\delta = \frac{a}{\log 2q}$. Nếu $L(s, \chi)$ có hai không điểm thực trong miền, hoặc một không điểm kép, thì cùng bất đẳng thức đó có $\frac{2}{1.05 \, \delta} > \frac{1.9}{\delta}$ thay cho $\frac{1.55}{\delta}$. Điều này vô lý.

*Hai đặc trưng thực.* Cho $\chi_1 \neq \chi_2$ là hai đặc trưng thực modulo $q$, khác đặc trưng chính, với các không điểm $\beta_1$ và $\beta_2$ trong miền. Khi đó $\chi_1 \chi_2$ là một đặc trưng modulo $q$ và không phải là đặc trưng chính. Vậy @lem:anzr-two-characters, @eq:anzr-pole và @eq:anzr-one-sided-l tại điểm thực $\sigma$ cho
$$ 0 \le \frac1\delta - \frac{1}{\sigma - \beta_1} - \frac{1}{\sigma - \beta_2} + 3 C_1 \log 2q < \frac{1 - 1.9 + 0.125}{\delta} < 0 . $$ {#eq:anzr-two-zeros}
Vậy nhiều nhất một đặc trưng có không điểm trong miền.
:::

Chứng minh không đòi hỏi các đặc trưng phải nguyên thủy. Với các đặc trưng không nguyên thủy, các không điểm thêm vào, do các thừa số $1 - \chi^*(p) p^{-s}$, nằm trên $\sigma = 0$.

::: definition def:anzr-exceptional (Không điểm ngoại lệ)
Từ đây trở đi trong cuốn này, $c$ là hằng số $\frac{1}{480 C_1}$ của chứng minh vừa rồi. Cho $\chi \neq \chi_0$ là một đặc trưng thực modulo $q$. Một không điểm thực $\beta_1$ của $L(s, \chi)$ với
$$ \beta_1 \ge 1 - \frac{c}{\log 2q} $$ {#eq:anzr-exceptional}
được gọi là một **không điểm ngoại lệ**. Khi đó $\chi$ được gọi là một đặc trưng ngoại lệ và $q$ là một môđun ngoại lệ.
:::

Với mỗi $q$ có nhiều nhất một không điểm ngoại lệ (@fig:anzr-exceptional), và nhiều nhất một đặc trưng ngoại lệ. Không điểm này nhỏ hơn $1$, vì $L(1, \chi) \neq 0$ (@thm:anpr-nonvanishing). Các không điểm ngoại lệ còn được gọi là *không điểm Siegel*. Một không điểm có được coi là ngoại lệ hay không phụ thuộc vào $c$: với $c$ nhỏ hơn, một không điểm có thể không còn là ngoại lệ. Các Chương 7 và 8 dùng cùng số $c$ này. Người ta chưa biết không điểm ngoại lệ nào, và người ta phỏng đoán rằng với một $c$ thích hợp thì không có không điểm nào như vậy. Một bản thảo của OpenAI, đề ngày 1 tháng 10 năm 2026, tuyên bố một chứng minh [@openai2026n]. Vào lúc viết sách, bản này chưa được bình duyệt, và tập này không dùng đến nó.

::: figure fig:anzr-exceptional {fig=t3-anzr-exceptional width=0.7}
Miền của @thm:anzr-characters với $q$ cố định (phần được tô). Nó không chứa không điểm nào, có thể trừ một không điểm đơn trên đoạn nét đậm của trục thực. Hình không vẽ theo đúng tỉ lệ.
:::

::: example ex:anzr-minus-163 (Một đặc trưng có vẻ nguy hiểm)
Hàm $L(\frac12 + it, \chi_{-163})$ có không điểm đầu tiên tại $t = 0.2029$, thấp hơn nhiều so với không điểm đầu tiên của $\zeta$. Trên trục thực, các giá trị đều nhỏ:

| $\sigma$ | $0.5$ | $0.55$ | $0.6$ | $0.7$ | $0.8$ | $0.9$ | $1$ |
|---|---|---|---|---|---|---|---|
| $L(\sigma, \chi_{-163})$ | $0.0685$ | $0.0677$ | $0.0739$ | $0.1020$ | $0.1439$ | $0.1933$ | $0.2461$ |

Giá trị nhỏ nhất khoảng $0.067$. Mục 6.9 cho thấy, không kể sai số làm tròn, rằng hàm này không có không điểm trên $[\frac12, 1]$.
:::

## Các cận cho các đặc trưng

::: proposition prop:anzr-bounds-l (Các cận cho các đặc trưng trong miền)
Cho $\chi \neq \chi_0$ là một đặc trưng modulo $q$, và cho $\sigma \ge 1 - \frac{c}{2 \mathcal{L}}$ với $\mathcal{L} = \log(q (|t| + 2))$.

1. Nếu $L(s, \chi)$ không có không điểm ngoại lệ, thì $\frac{L'}{L}(s, \chi) = O(\mathcal{L})$ và $\frac{1}{L(s, \chi)} = O(\mathcal{L})$.
2. Nếu $\beta_1$ là một không điểm ngoại lệ của $L(s, \chi)$, thì với $s \neq \beta_1$
$$ \frac{L'}{L}(s, \chi) - \frac{1}{s - \beta_1} = O(\mathcal{L}) , \qquad \frac{1}{L(s, \chi)} = O\Big( \mathcal{L} \Big( 1 + \frac{1}{|s - \beta_1| \mathcal{L}} \Big) \Big) . $$ {#eq:anzr-bounds-l}

Các hằng số chỉ phụ thuộc vào $c$.
:::

::: proof
Ta làm theo chứng minh của @prop:anzr-bounds với $\ell = \mathcal{L}$, $\eta = \frac{c}{\mathcal{L}}$, $s' = 1 + \eta + it$ và @lem:anzr-near-zeros. Với $\sigma \ge 1 + \eta$ ta có $\big| \frac{L'}{L} \big| \le \frac1\eta$, $\frac{1}{|L|} \le 1 + \frac1\eta$ và $\frac{1}{|s - \beta_1|} \le \frac1\eta$.

*Đạo hàm lôgarit.* Giả sử $1 - \frac\eta2 \le \sigma \le 1 + \eta$. Với một không điểm gần $\rho \neq \beta_1$ ta có $|\gamma| \le |t| + \frac14$ và $\log(q (|t| + \frac94)) \le \mathcal{L} + 0.12 < \frac{\mathcal{L}}{0.9}$, vì $q \ge 3$. Vậy $\beta \le 1 - 0.9 \eta$, và @eq:anzr-compare đúng. Trong trường hợp thứ nhất, ta không cần thay đổi gì khác. Trong trường hợp thứ hai, bỏ số hạng ứng với $\beta_1$ trong phép so sánh. Tại $s'$, mọi số hạng có phần thực dương, nên tổng theo các không điểm khác vẫn là $O(\mathcal{L})$, và $\frac{1}{|s' - \beta_1|} \le \frac1\eta$. Nếu $\beta_1$ không phải là một trong các không điểm gần, thì $|s - \beta_1| \ge \frac18$ và $\frac{1}{s - \beta_1}$ bị chặn. Trong cả hai trường hợp, ta có $\frac{L'}{L}(s, \chi) - \frac{1}{s - \beta_1} = O(\mathcal{L})$.

*Nghịch đảo.* Phần 1 giống như trước. Với phần 2, đặt $G(s) = \frac{L(s, \chi)}{s - \beta_1}$. Hàm này không có không điểm nào trên đoạn thẳng từ $s$ đến $s'$, kể cả khi $\beta_1$ nằm trên đoạn đó. Ở đó $\frac{G'}{G} = O(\mathcal{L})$, và độ dài không vượt quá $1.5 \eta$. Vậy $\big| \frac{G(s')}{G(s)} \big| = O(1)$, tức là
$$ \frac{1}{|L(s, \chi)|} = O(1) \cdot \frac{1}{|L(s', \chi)|} \cdot \frac{|s' - \beta_1|}{|s - \beta_1|} = O\Big( \frac1\eta \Big( 1 + \frac{1.5 \eta}{|s - \beta_1|} \Big) \Big) , $$
vì $|s' - \beta_1| \le |s - \beta_1| + 1.5 \eta$. Đây là cận cần tìm.
:::

Đặc trưng chính bị loại ra vì cực điểm của nó. Với $\chi_0$, cùng chứng minh đó cho $\frac{L'}{L}(s, \chi_0) + \frac{1}{s - 1} = O(\mathcal{L})$ và không có không điểm ngoại lệ.

## Giả thuyết

::: definition def:anzr-grh (Giả thuyết Riemann tổng quát)
**Giả thuyết Riemann tổng quát** nói rằng: với mỗi $q \ge 1$ và mỗi đặc trưng $\chi$ modulo $q$, mọi không điểm của $L(s, \chi)$ với $0 < \sigma < 1$ có $\sigma = \frac12$.
:::

Trường hợp $q = 1$ là [[riemann-hypothesis|giả thuyết Riemann]]. Điều kiện $0 < \sigma < 1$ loại ra các không điểm tầm thường và các không điểm trên $\sigma = 0$ của các đặc trưng không nguyên thủy. Trong dải mở, $L(s, \chi)$ và $L(s, \chi^*)$ có cùng các không điểm. Vì thế chỉ cần phát biểu giả thuyết cho các đặc trưng nguyên thủy. Nếu giả thuyết này đúng thì không có không điểm ngoại lệ nào. Một định lý dùng giả thuyết này sẽ nói rõ điều đó.

::: check chk:anzr-characters
1. Trong năm trường hợp sau phần lựa chọn của chứng minh @thm:anzr-characters, trường hợp nào không cần thiết khi $q = 5$?
2. Cho $\beta_1$ là một không điểm ngoại lệ của môđun $q$. Nó có phải là không điểm của một đặc trưng modulo $3q$ không? Ở đó nó có phải là ngoại lệ không?
3. Vì sao giả thuyết Riemann tổng quát không cần nói gì về điểm $s = \frac12$?
:::
