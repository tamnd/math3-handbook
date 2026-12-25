---
title: "Các không điểm ngoại lệ rất hiếm"
source: content/T3-analytic-number-theory/06-zero-free-regions/06-anzr-rare.md
source_hash: "81c85b3d"
translator: agent
reviewed_by: ""
---

Với một môđun có nhiều nhất một không điểm ngoại lệ. Có thể nào mỗi môđun đều có một không điểm như vậy không? Phần chứng minh với hai đặc trưng thực không cần giả thiết rằng hai môđun bằng nhau.

## Hai môđun

::: theorem thm:anzr-landau (Landau)
Cho $\chi_1$ modulo $q_1$ và $\chi_2$ modulo $q_2$ là hai đặc trưng thực nguyên thủy khác nhau với $q_1, q_2 > 1$. Cho $\beta_1$ là một không điểm thực của $L(s, \chi_1)$ và $\beta_2$ là một không điểm thực của $L(s, \chi_2)$. Khi đó, với hằng số $c$ của @def:anzr-exceptional,
$$ \min(\beta_1, \beta_2) \le 1 - \frac{c}{\log(q_1 q_2)} . $$ {#eq:anzr-landau}
:::

::: proof
Đặt $l = \log(q_1 q_2)$ và $\delta = \frac{1}{24 C_1 l}$, và giả sử cả hai không điểm lớn hơn $1 - \frac{\delta}{20} = 1 - \frac cl$. Theo @lem:anzr-two-characters, đặc trưng $\chi_1 \chi_2$ modulo $q_1 q_2$ không phải là đặc trưng chính, vì các đặc trưng nguyên thủy $\chi_1$ và $\chi_2$ khác nhau. Dùng @eq:anzr-pole cho $\zeta$, và @eq:anzr-one-sided-l tại điểm $1 + \delta$ cho ba đặc trưng. Giữ lại $\beta_1$ và $\beta_2$. Tổng của ba sai số là
$$ C_1 \big( \log 2q_1 + \log 2q_2 + \log 2 q_1 q_2 \big) = C_1 (2l + 3 \log 2) \le 3 C_1 l = \frac{1}{8\delta} , $$
vì từ $q_1 q_2 \ge 3 \cdot 4$ ta được $l > 3 \log 2$. Vậy @eq:anzr-two-characters nói rằng $0 \le \frac1\delta \big( 1 - \frac{2}{1.05} + \frac18 \big)$. Điều này sai, vì $\frac{2}{1.05} > 1.9$.
:::

::: example ex:anzr-landau (Các môđun 67 và 163)
Lấy $\chi_{-67}$ và $\chi_{-163}$. Tích của chúng là $\chi_D$ với $D = 67 \cdot 163 = 10921$. Bảng sau cho $-\frac{\zeta'}{\zeta}(\sigma)$, ba số $-\frac{L'}{L}(\sigma, \chi)$ và tổng của cả bốn số.

| $\sigma$ | $\zeta$ | $\chi_{-67}$ | $\chi_{-163}$ | $\chi_{10921}$ | tổng |
|---|---|---|---|---|---|
| $1.1$ | $9.441$ | $-0.701$ | $-1.765$ | $1.372$ | $8.347$ |
| $1.01$ | $99.425$ | $-0.665$ | $-2.124$ | $1.505$ | $98.141$ |

Một không điểm của $L(s, \chi_{-67})$ tại $0.999$ sẽ thêm $-\frac{1}{0.011} = -91$ vào hàng cuối. Nếu cả hai hàm có không điểm tại $0.999$, thì hàng này được thêm $-182$, và các số hạng dương khác quá nhỏ để bù lại.
:::

Một không điểm thực gần $1$ đẩy các không điểm thực của các đặc trưng thực nguyên thủy khác ra xa (@fig:anzr-repulsion). Hiện tượng này được gọi là *sự đẩy*, và Mục 8.3 dựa vào nó.

::: figure fig:anzr-repulsion {fig=t3-anzr-repulsion width=0.6}
Hai không điểm thực và cận của Landau. Các trục cho $1 - \beta_1$ và $1 - \beta_2$ theo đơn vị $\frac{c}{\log(q_1 q_2)}$. Hình vuông được tô là vùng cấm: một trong hai không điểm có thể ở gần $1$, nhưng không phải cả hai.
:::

## Mọi môđun không vượt quá Q

::: theorem thm:anzr-page (Page)
Cho $Q \ge 3$. Trong số các đặc trưng nguyên thủy $\chi$ với môđun $q \le Q$, có nhiều nhất một đặc trưng mà hàm $L(s, \chi)$ của nó có một không điểm thực
$$ \beta > 1 - \frac{c}{2 \log Q} . $$ {#eq:anzr-page}
Nếu có một đặc trưng như vậy, thì $\chi$ là thực, không điểm là đơn, và không có không điểm thực nào khác của $L(s, \chi)$ thỏa mãn @eq:anzr-page. Ở đây $c$ là hằng số của @def:anzr-exceptional, nên hằng số của Page là $\frac c2$.
:::

::: proof
Giả sử $1 < q \le Q$. Vì $2q \le 2Q < Q^2$, ta có $\frac{c}{2 \log Q} < \frac{c}{\log 2q}$. Vậy một không điểm như trong @eq:anzr-page nằm trong miền của @thm:anzr-characters với môđun $q$. Do đó $\chi$ là thực, không điểm là đơn và là không điểm duy nhất của $L(s, \chi)$ trong miền này. Với $q = 1$, hàm này là $\zeta(s)$, và nó không có không điểm thực trong miền. Giả sử có hai đặc trưng khác nhau modulo $q_1$ và $q_2$ có các không điểm như vậy. Theo @thm:anzr-landau, một trong hai không điểm không vượt quá $1 - \frac{c}{\log(q_1 q_2)} \le 1 - \frac{c}{2 \log Q}$, vì $q_1 q_2 \le Q^2$. Đây là một mâu thuẫn.
:::

Vậy trong một định lý về mọi môđun không vượt quá $Q$, chỉ có nhiều nhất một đặc trưng nguyên thủy xấu. Khi đó các môđun xấu là các bội của môđun $q_1$ của đặc trưng đó. Với hằng số đủ nhỏ, mỗi môđun của một đặc trưng nguyên thủy ngoại lệ lớn hơn một lũy thừa cho trước của môđun liền trước (@exr:anzr-powers). Để thấy rằng $q_1$ lớn, ta cần một cận cho một không điểm riêng lẻ.

::: check chk:anzr-rare
1. Hai môđun khác nhau $q_1$ và $q_2$ có thể đều là ngoại lệ do cùng một đặc trưng nguyên thủy không?
2. Vì sao định lý Page cần một hằng số nhỏ hơn $c$?
:::
