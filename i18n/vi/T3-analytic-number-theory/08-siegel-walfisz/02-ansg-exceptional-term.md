---
title: "Cấp số cộng với một số hạng xấu"
source: content/T3-analytic-number-theory/08-siegel-walfisz/02-ansg-exceptional-term.md
source_hash: "91ebe3f8"
translator: agent
reviewed_by: ""
---

## Một thế giới có không điểm tại 0.99

Ta tạm giả sử rằng $L(s, \chi_1)$ có không điểm $\beta_1 = 0.99$ với một đặc trưng thực $\chi_1$ modulo $q$ nào đó. Người ta chưa biết không điểm nào như vậy, và không ai trông chờ có một không điểm như vậy. Trong công thức tường minh cho $\psi(x, \chi_1)$, nó cho số hạng $-\frac{x^{0.99}}{0.99}$. Mọi không điểm khác của mọi đặc trưng modulo $q$ đều xa $1$ hơn, và ở đây ta bỏ qua chúng. Theo tính trực giao, khi đó lớp $a$ được
$$ \frac{x}{\varphi(q)} \Big( 1 - \chi_1(a) \, \frac{x^{-0.01}}{0.99} \Big) . $$
Với $x = 10^{10}$, ta có $\frac{x^{-0.01}}{0.99} = 0.8024$. Các lớp với $\chi_1(a) = 1$ được $0.198$ phần chia của mình, còn các lớp với $\chi_1(a) = -1$ được $1.802$ phần chia. Tại $x = 10^{100}$, các số này là $0.899$ và $1.101$. @fig:ansg-bad-term cho thấy hai nửa tiến lại gần nhau chậm đến mức nào.

::: figure fig:ansg-bad-term {fig=t3-ansg-bad-term width=0.85}
Một không điểm giả định $\beta_1 = 0.99$ sẽ gây ra điều gì. Các đường cong cho số hạng chính của một lớp chia cho phần chia $\frac{x}{\varphi(q)}$ của nó: với $\chi_1(a) = -1$ (nét đứt) và với $\chi_1(a) = 1$ (nét liền). Nếu không điểm này không tồn tại, cả hai sẽ trùng với đường chấm chấm. Người ta chưa biết không điểm nào thuộc loại này.
:::

## Định lý

Định lý nói rằng có nhiều nhất một số hạng thuộc loại này, và toàn bộ phần còn lại là một sai số nhỏ. Ta chọn hằng số $\kappa$ trong số hạng sai số một lần cho cả chương.

::: theorem thm:ansg-exceptional (Số nguyên tố trong cấp số cộng khi có một không điểm ngoại lệ)
Có một hằng số $\kappa > 0$ với tính chất sau. Cho $x \ge 2$, $1 \le q \le e^{\sqrt{\log x}}$ và $\gcd(a, q) = 1$.

1. Nếu modulo $q$ không có không điểm ngoại lệ nào, thì
$$ \psi(x; q, a) = \frac{x}{\varphi(q)} + O\big( x e^{-\kappa \sqrt{\log x}} \big) . $$ {#eq:ansg-no-exception}
2. Nếu $\beta_1$ là không điểm ngoại lệ modulo $q$ và $\chi_1$ là đặc trưng của nó, thì
$$ \psi(x; q, a) = \frac{x}{\varphi(q)} - \frac{\chi_1(a)}{\varphi(q)} \cdot \frac{x^{\beta_1}}{\beta_1} + O\big( x e^{-\kappa \sqrt{\log x}} \big) . $$ {#eq:ansg-exceptional}

Hằng số $\kappa$ và các hằng số trong các số hạng sai số là hằng số tuyệt đối, và ta có thể tính được chúng.
:::

::: proof
*Thứ tự của các lựa chọn.* Trước hết là hằng số $c$ của @def:anzr-exceptional. Nó quyết định những không điểm nào là ngoại lệ. Tiếp theo, $\kappa_0 \le \frac12$ là hằng số trong số mũ của @thm:anxf-prime-number-error. Ta đặt
$$ \kappa = \min\Big( \frac c8 , \frac{\kappa_0}{2} \Big) . $$ {#eq:ansg-kappa}
Cuối cùng, $x$ và $q$ được cho, và độ cao của các không điểm là $T = e^{\sqrt L}$ với $L = \log x$. Ta có thể giả sử $L \ge 1$, vì với $x < e$ mọi số hạng đều bị chặn. Khi đó $2 \le T \le x$.

*Các đặc trưng.* Theo @eq:anch-orthogonality-chi
$$ \psi(x; q, a) = \frac{1}{\varphi(q)} \sum_{\chi} \overline{\chi(a)} \, \psi(x, \chi) , $$ {#eq:ansg-average}
trong đó $\chi$ chạy qua $\varphi(q)$ đặc trưng modulo $q$. Đây là một trung bình với các thừa số có giá trị tuyệt đối $1$. Nếu mỗi $\psi(x, \chi)$ có sai số không vượt quá $E$, thì trung bình cũng vậy.

*Đặc trưng chính.* Theo phần 3 của @thm:anxf-explicit-l và theo @thm:anxf-prime-number-error, ta có $\psi(x, \chi_0) = \psi(x) + O(\log q \log x) = x + O\big( x e^{-\kappa_0 \sqrt L} + L^{3/2} \big)$.

*Các đặc trưng khác.* Cho $\chi \neq \chi_0$. Ta dùng @eq:anxf-explicit-l-short. Vì $\log(qx) \le 2L$, sai số của công thức này là $O\big( L^2 \, x e^{-\sqrt L} + \sqrt{x L} \big) = O\big( x e^{-\kappa \sqrt L} \big)$. Điều này cũng đúng nếu $\chi$ không nguyên thủy: số hạng thêm vào $O(\log q \log x)$ của @eq:anxf-imprimitive là một phần của sai số.

Tổng trong công thức chạy trên các không điểm với $|\gamma_\rho| \le T$, nhưng bỏ các không điểm có đồng thời $|\gamma_\rho| \le 1$ và $\beta_\rho < \frac12$. Ảnh đối xứng $1 - \beta_1$ của một không điểm ngoại lệ là một trong các không điểm bị bỏ. Chứng minh của @thm:anxf-explicit-l đã trả giá cho nó bằng $2 \sqrt x$.

*Các không điểm không phải là ngoại lệ.* Các không điểm không tầm thường của $L(s, \chi)$ là không điểm của chính $L(s, \chi)$, dù $\chi$ nguyên thủy hay không. Vậy ta áp dụng được cho chúng @thm:anzr-characters với môđun $q$. Vì $q (T + 2) \le 2q T \le 2 e^{2 \sqrt L}$, ta có $\log(q (|\gamma_\rho| + 2)) \le 3 \sqrt L$. Do đó $\beta_\rho \le 1 - \frac{c}{3 \sqrt L}$ và $|x^\rho| \le x e^{-\frac c3 \sqrt L}$. Theo @eq:anxf-unit-interval-l, có $O(\log q (n + 2))$ không điểm với $n \le |\gamma_\rho| < n + 1$. Các không điểm của tổng với $|\gamma_\rho| \le 1$ có $\frac{1}{|\rho|} \le 2$. Vậy tính trên các không điểm của tổng,
$$ \sum \frac{1}{|\rho|} = O\Big( \log 2q + \sum_{1 \le n \le T} \frac{\log q (n + 2)}{n} \Big) = O(L) . $$
Tổng cộng, các không điểm này đóng góp $O\big( L x e^{-\frac c3 \sqrt L} \big) = O\big( x e^{-\kappa \sqrt L} \big)$, vì $\kappa < \frac c3$.

*Không điểm ngoại lệ.* Theo @thm:anzr-characters, nhiều nhất một trong các đặc trưng modulo $q$ có không điểm ngoại lệ, và không điểm này là đơn. Nó lớn hơn $\frac12$, nên nó nằm trong tổng ứng với đặc trưng $\chi_1$ của nó. Ở đó nó cho $-\frac{x^{\beta_1}}{\beta_1}$. Trong @eq:ansg-average, số hạng này được nhân với thừa số $\frac{\overline{\chi_1(a)}}{\varphi(q)} = \frac{\chi_1(a)}{\varphi(q)}$, vì $\chi_1$ là thực.
:::

Sai số không chứa thừa số $\frac{1}{\varphi(q)}$. Vậy định lý chỉ có nội dung khi $\varphi(q)$ nhỏ hơn $e^{\kappa \sqrt{\log x}}$. Với $\kappa \le \frac{c}{8} < \frac{1}{32000}$, đây là một phạm vi nhỏ với mọi $x$ mà bạn sẽ có lúc viết ra.

## Chỉ một họ môđun là xấu

Định lý Page nói nhiều hơn. Đặt $Q = e^{\sqrt{\log x}} \ge 3$. Theo @thm:anzr-page, có nhiều nhất một đặc trưng nguyên thủy với môđun $q_1 \le Q$ và với một không điểm thực $\beta > 1 - \frac{c}{2 \log Q}$. Nếu $q \le Q$ không phải là bội của số $q_1$ này, thì một không điểm ngoại lệ modulo $q$ thuộc về một đặc trưng nguyên thủy khác. Nó thỏa mãn $\beta_1 \le 1 - \frac{c}{2 \sqrt{\log x}}$, và số hạng thứ hai của @eq:ansg-exceptional không vượt quá $2 x^{\beta_1} \le 2 x e^{- \frac c2 \sqrt{\log x}}$, tức là một phần của số hạng sai số. Vậy với mỗi $x$, công thức @eq:ansg-no-exception đúng cho mọi môđun $q \le e^{\sqrt{\log x}}$, có thể trừ các bội của một số duy nhất $q_1$. Mọi hằng số ở đây đều tính được. Điều này thường là đủ, chẳng hạn khi ta cộng các sai số theo nhiều môđun. Nhưng một định lý về từng môđun riêng lẻ phải xử lý được $q_1$.

::: check chk:ansg-exceptional-term
1. Cộng các số hạng chính của @eq:ansg-exceptional theo mọi $a$ với $\gcd(a, q) = 1$. Điều gì xảy ra với số hạng xấu?
2. Các không điểm của $L(s, \chi)$ trên đường thẳng $\sigma = 0$ xuất hiện ở chỗ nào trong chứng minh, nếu $\chi$ không nguyên thủy?
3. Cho $\beta_1$ là không điểm ngoại lệ modulo $q$. Với $x$ nào thì $x^{\beta_1 - 1} = \frac{1}{10}$?
:::
