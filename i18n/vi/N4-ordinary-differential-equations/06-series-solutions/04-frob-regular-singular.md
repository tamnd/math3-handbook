---
title: Điểm kỳ dị chính quy
source: content/N4-ordinary-differential-equations/06-series-solutions/04-frob-regular-singular.md
source_hash: "a1b25497"
translator: agent
reviewed_by: ""
---

Tại một điểm kỳ dị, các nghiệm không nhất thiết giải tích. Phương trình Euler-Cauchy $t^2 y'' + a t y' + b y = 0$ của @prop:lvar-euler-cauchy cho thấy điều có thể xảy ra tại $t = 0$: các nghiệm $t^r$ với một số mũ $r$ thực hoặc phức, và các nghiệm $t^r \ln t$. Mục này tách riêng các điểm kỳ dị tại đó phương trình gần với một phương trình Euler-Cauchy, và tìm các số mũ có thể có.

## Điểm kỳ dị chính quy và không chính quy

Nhân @eq:frob-second-order với $t^2$. Nếu $t p(t)$ và $t^2 q(t)$ giải tích tại $0$, ta có thể viết phương trình thành
$$ t^2 y'' + t \, \tilde p(t) \, y' + \tilde q(t) \, y = 0 , \qquad \tilde p(t) = \sum_m \tilde p_m t^m , \quad \tilde q(t) = \sum_m \tilde q_m t^m , $$ {#eq:frob-regular-form}
với $\tilde p = t p$ và $\tilde q = t^2 q$ giải tích. Khi $\tilde p$ và $\tilde q$ là hằng, đây là phương trình Euler-Cauchy. Trong trường hợp tổng quát, nó là một phương trình Euler-Cauchy cộng với các số hạng nhỏ hơn một thừa số $t$ ở gần $0$.

::: definition def:frob-regular-singular (Điểm kỳ dị chính quy và không chính quy)
Một điểm kỳ dị $t_0$ của $y'' + p(t) y' + q(t) y = 0$ là một **điểm kỳ dị chính quy** nếu $(t - t_0) p(t)$ và $(t - t_0)^2 q(t)$ giải tích tại $t_0$. Một điểm kỳ dị không phải là điểm kỳ dị chính quy là một **điểm kỳ dị không chính quy**.
:::

::: lean def:frob-regular-singular
:::

Với một điểm kỳ dị chính quy tại $t_0 \ne 0$, ta đổi biến thành $s = t - t_0$ và dùng @eq:frob-regular-form theo $s$. Trong phần tiếp theo điểm đó là $0$, và ta bỏ các dấu ngã: từ giờ $p$ và $q$ ký hiệu các hệ số giải tích của @eq:frob-regular-form,
$$ t^2 y'' + t \, p(t) \, y' + q(t) \, y = 0 . $$ {#eq:frob-regular}

::: example ex:frob-singular-kinds (Ba điểm kỳ dị)
1. Phương trình $t^2 y'' + t y' + (t^2 - \nu^2) y = 0$ có dạng @eq:frob-regular với $p = 1$ và $q = t^2 - \nu^2$. Vậy $0$ là một điểm kỳ dị chính quy.
2. Phương trình Legendre @eq:frob-legendre tại $t_0 = 1$: sau khi chia cho $1 - t^2$, các hệ số của nó là $-2t/(1 - t^2)$ và $\lambda/(1 - t^2)$. Khi đó $(t - 1) \cdot \frac{-2t}{1 - t^2} = \frac{2t}{1 + t}$ và $(t - 1)^2 \cdot \frac{\lambda}{1 - t^2} = -\frac{\lambda (t - 1)}{1 + t}$ giải tích tại $1$, và $1$ là một điểm kỳ dị chính quy. Theo tính đối xứng, $-1$ cũng vậy.
3. Phương trình $t^2 y'' + (3t - 1) y' + y = 0$ có $t p(t) = (3t - 1)/t$, không giải tích tại $0$. Điểm $0$ là một điểm kỳ dị không chính quy.
:::

Tại một điểm kỳ dị không chính quy, một chuỗi có thể thất bại hoàn toàn. Với phương trình thứ ba, thử $y = \sum_k a_k t^k$. Hệ số của $t^k$ là $k(k - 1) a_k + 3k a_k - (k + 1) a_{k+1} + a_k$, nên $(k + 1) a_{k+1} = (k + 1)^2 a_k$ và $a_k = k! \, a_0$. Chuỗi $\sum_k k! \, t^k$ thỏa phương trình theo từng số hạng, nhưng nó chỉ hội tụ tại $t = 0$. Những chuỗi phân kỳ như vậy vẫn mang thông tin về các nghiệm gần điểm kỳ dị, và N23 xem chúng như các khai triển tiệm cận.

## Phương trình chỉ số

Với @eq:frob-regular, ta thử một lũy thừa nhân với một chuỗi,
$$ y = t^r \sum_{k \ge 0} a_k t^k , \qquad a_0 \ne 0 , \quad t > 0 . $$ {#eq:frob-ansatz}
Số hạng $a_k t^{r+k}$ đóng góp $(r + k)(r + k - 1) a_k t^{r+k}$ vào $t^2 y''$ và $(r + k) a_k t^{r+k}$ vào $t y'$. Nhân với các chuỗi của $p$ và $q$ và gom hệ số của $t^{r+k}$. Với
$$ F(r) = r(r - 1) + p_0 r + q_0 $$ {#eq:frob-indicial}
kết quả là
$$ F(r + k) \, a_k + \sum_{j=0}^{k-1} \big( (r + j) \, p_{k-j} + q_{k-j} \big) a_j = 0 , \qquad k \ge 0 . $$ {#eq:frob-frobenius-recurrence}
Với $k = 0$ tổng là rỗng, và vì $a_0 \ne 0$ ta cần $F(r) = 0$.

::: definition def:frob-indicial (Phương trình chỉ số)
Phương trình bậc hai $F(r) = r(r - 1) + p_0 r + q_0 = 0$ với $p_0 = p(0)$ và $q_0 = q(0)$ là **phương trình chỉ số** của @eq:frob-regular tại $0$. Các nghiệm của nó là các số mũ tại $0$.
:::

::: lean def:frob-indicial
:::

Phương trình chỉ số của @eq:frob-regular là phương trình @eq:lvar-indicial của phương trình Euler-Cauchy $t^2 y'' + p_0 t y' + q_0 y = 0$, trong đó các hệ số được cố định tại giá trị của chúng ở $0$. Vậy các số mũ cho các lũy thừa của phương trình Euler-Cauchy mà @eq:frob-regular giống ở gần $0$. Tổng hai nghiệm là $1 - p_0$, và tích của chúng là $q_0$.

Với một nghiệm $r$, hệ thức @eq:frob-frobenius-recurrence xác định $a_k$ từ $a_0, \dots, a_{k-1}$ chừng nào $F(r + k) \ne 0$. Nó thất bại nếu $r + k$ là nghiệm kia với một $k \ge 1$ nào đó, tức là nếu hai nghiệm sai khác nhau một số nguyên dương. Điều này dẫn tới ba trường hợp cho các nghiệm $r_1$ và $r_2$, với $r_1 \ge r_2$ khi chúng thực:

1. $r_1 - r_2$ không phải số nguyên. Cả hai nghiệm đều cho một chuỗi.
2. $r_1 = r_2$. Chỉ có một nghiệm, và nghiệm thứ hai của phương trình vi phân phải có dạng khác.
3. $r_1 - r_2 = N$ là một số nguyên dương. Nghiệm $r_1$ cho một chuỗi. Với $r_2$, bước $k = N$ có $F(r_2 + N) = 0$, và hệ thức truy hồi chỉ giải được theo $a_N$ khi tổng trong nó bằng không.

@fig:frob-indicial cho thấy ba trường hợp với phương trình của @ex:frob-singular-kinds, trong đó $F(r) = r^2 - \nu^2$.

::: figure fig:frob-indicial {fig=n4-frob-indicial width=1.0}
Đa thức chỉ số $F(r) = r^2 - \nu^2$ của $t^2 y'' + t y' + (t^2 - \nu^2) y = 0$, với các nghiệm được khoanh tròn và các điểm $r_2 + k$, $k = 0, 1, 2, 3$, được đánh dấu bằng chấm, là những điểm tại đó hệ thức truy hồi từ nghiệm nhỏ hơn $r_2 = -\nu$ chia cho $F$. Bên trái, $\nu = \frac13$: không điểm $r_2 + k$ nào với $k \ge 1$ trùng với một nghiệm. Ở giữa, $\nu = 0$: hai nghiệm trùng nhau. Bên phải, $\nu = 1$: điểm $r_2 + 2$ là nghiệm lớn hơn, tại đó $F = 0$.
:::

## Số mũ phức

Các nghiệm của $F$ có thể phức, như với phương trình Euler-Cauchy $t^2 y'' + t y' + y = 0$ có $F(r) = r^2 + 1$. Với $t > 0$ ta định nghĩa $t^r = e^{r \ln t}$, và phép tính của @eq:frob-frobenius-recurrence vẫn đúng với $r$ phức và các $a_k$ phức. Nếu các hệ số thực thì liên hợp của một nghiệm là một nghiệm, nên phần thực và phần ảo của $t^r \sum a_k t^k$ là các nghiệm thực. Hai nghiệm phức $\alpha \pm i\beta$ sai khác nhau $2i\beta$, không phải số nguyên, nên chúng thuộc trường hợp thứ nhất. Trong phần còn lại của chương, các nghiệm của phương trình chỉ số là thực.

::: check chk:frob-regular-singular
1. Phân loại các điểm kỳ dị của $t^3 y'' + y = 0$ và của $t^2 (1 - t) y'' + t y' - y = 0$.
2. Tìm phương trình chỉ số và các số mũ của $t^2 y'' + 3 t y' + (1 + t) y = 0$ tại $0$.
3. Chứng minh rằng các số mũ của một phương trình tại một điểm thường, khi viết dưới dạng @eq:frob-regular, là $0$ và $1$.
:::
