---
title: "Khai triển và cực điểm"
source: content/N23-special-functions-asymptotics-approximation/11-mellin-and-hankel/04-melh-poles.md
source_hash: "e19c4685"
translator: agent
reviewed_by: ""
---

## Từ một khai triển đến các cực điểm

Biến đổi của $e^{-x}$ là $\Gamma(s)$ với $\operatorname{Re} s > 0$, nhưng $\Gamma$ có thác triển về bên trái, với một cực điểm tại mỗi số nguyên $-n \le 0$. Thặng dư tại đó, $\frac{(-1)^n}{n!}$, là hệ số của $x^n$ trong chuỗi lũy thừa của $e^{-x}$. Đây không phải là một sự tình cờ.

Ta cần một tích phân. Với $\operatorname{Re} s > -\lambda$ và một số nguyên $k \ge 0$, phép thế $x = e^{-u}$ cho
$$ \int_0^1 x^\lambda (\ln x)^k \, x^{s-1} \, dx = (-1)^k \int_0^\infty u^k e^{-(s + \lambda) u} \, du = \frac{(-1)^k \, k!}{(s + \lambda)^{k+1}} . $$ {#eq:melh-term-integral}

::: theorem thm:melh-direct (Cực điểm từ một khai triển tại 0) {lean="none: Mathlib không có thác triển của biến đổi Mellin từ một khai triển tại 0"}
Cho $f$ khả tích địa phương trên $(0, \infty)$, và cho $a < b$ thực với $f(x) = O(x^{-a})$ khi $x \to 0+$ và $f(x) = O(x^{-b})$ khi $x \to \infty$. Cho $M > -a$ thực, và giả sử
$$ f(x) = \sum_{j=1}^{J} c_j \, x^{\lambda_j} (\ln x)^{k_j} + O(x^M) \qquad (x \to 0+) $$ {#eq:melh-expansion}
với các số phức $c_j \ne 0$, các số thực $\lambda_j < M$, các số nguyên $k_j \ge 0$, và các cặp $(\lambda_j, k_j)$ đôi một khác nhau. Khi đó $f^*$ có một thác triển phân hình lên dải $-M < \operatorname{Re} s < b$, và hiệu
$$ f^*(s) - \sum_{j=1}^{J} c_j \, \frac{(-1)^{k_j} \, k_j!}{(s + \lambda_j)^{k_j + 1}} $$ {#eq:melh-singular-parts}
chỉnh hình ở đó.
:::

::: proof
Gọi $S(x)$ là tổng trong @eq:melh-expansion. Trước hết ta chỉ ra rằng $\lambda_j \ge -a$ với mọi $j$. Vì $M > -a$, ta có $S(x) = O(x^{-a})$ khi $x \to 0+$. Các số hạng của $S$ có các cấp tăng khác nhau, nên với $x$ nhỏ, $|S(x)|$ ít nhất bằng một nửa môđun của số hạng lớn nhất. Vậy số hạng này là $O(x^{-a})$, và số mũ của nó, số nhỏ nhất trong các $\lambda_j$, ít nhất là $-a$. Do đó mọi điểm $-\lambda_j$ nằm trong $-M < \operatorname{Re} s \le a$.

Bây giờ cho $a < \operatorname{Re} s < b$. Khi đó
$$ f^*(s) = \int_0^1 \big( f(x) - S(x) \big) x^{s-1} \, dx + \int_0^1 S(x) \, x^{s-1} \, dx + \int_1^\infty f(x) \, x^{s-1} \, dx . $$
Tích phân thứ nhất là biến đổi Mellin của một hàm khả tích địa phương, hàm này là $O(x^M)$ tại 0 và bằng 0 với $x > 1$. Theo @prop:melh-strip, tích phân ấy chỉnh hình với $\operatorname{Re} s > -M$. Tương tự, tích phân thứ ba chỉnh hình với $\operatorname{Re} s < b$. Tích phân thứ hai là tổng trong @eq:melh-singular-parts, theo @eq:melh-term-integral, vì $\operatorname{Re} s > a \ge -\lambda_j$. Vậy vế phải phân hình với $-M < \operatorname{Re} s < b$, và đó là thác triển cần tìm.
:::

Nếu $f$ có một khai triển loại này với mỗi $M$, thì $f^*$ phân hình với $\operatorname{Re} s < b$. Dòng sau đây là từ điển:
$$ c \, x^\lambda (\ln x)^k \text{ tại } 0 \quad \longleftrightarrow \quad c \, \frac{(-1)^k \, k!}{(s + \lambda)^{k+1}} \text{ ở gần } s = -\lambda . $$ {#eq:melh-dictionary}

*Đầu kia.* Cho $f(x)$ là một tổng hữu hạn các số hạng $c \, x^\lambda (\ln x)^k$ cộng với $O(x^{-M})$ khi $x \to \infty$, với $M > b$ thực và mọi $\lambda > -M$. Khi đó $f^*$ có thác triển về bên phải, lên dải $a < \operatorname{Re} s < M$, và mỗi số hạng cho phần chính
$$ - c \, \frac{(-1)^k \, k!}{(s + \lambda)^{k+1}} . $$ {#eq:melh-dictionary-infinity}
Ta áp dụng định lý cho $f(\frac1x)$, có biến đổi là $f^*(-s)$. Số hạng ấy trở thành $c \, (-1)^k x^{-\lambda} (\ln x)^k$ tại 0, với phần chính $c \, k! \, (s - \lambda)^{-k-1}$, và phép thay $s \mapsto -s$ cho @eq:melh-dictionary-infinity. Vậy một khai triển tại 0 ứng với các cực điểm ở bên trái của dải cơ bản, còn một khai triển tại $\infty$ ứng với các cực điểm ở bên phải, với một dấu trừ. @fig:melh-dictionary cho thấy điều này.

::: figure fig:melh-dictionary {fig=n23-melh-dictionary width=1}
Từ điển cho $f(x) = \frac{1}{1 + x}$. Dải được tô màu là dải cơ bản. Các cực điểm ở bên trái dải ứng với các số hạng $1, -x, x^2, -x^3$ của khai triển tại 0, còn các cực điểm ở bên phải ứng với các số hạng $\frac1x, -\frac{1}{x^2}, \frac{1}{x^3}, -\frac{1}{x^4}$ của khai triển tại $\infty$. Số hạng $c x^\lambda$ đứng phía trên điểm $-\lambda$, và thặng dư đứng phía dưới điểm ấy.
:::

::: example ex:melh-both-ends (Biến đổi của $\frac{1}{1+x}$ nhìn từ cả hai đầu)
Tại 0 ta có $\frac{1}{1 + x} = \sum_{n=0}^{K} (-1)^n x^n + O(x^{K+1})$. Vậy $f^*$ có các cực điểm $s = 0, -1, -2, \dots$, tất cả đều đơn, với thặng dư $(-1)^n$ tại $-n$. Tại $\infty$ ta có $\frac{1}{1 + x} = \sum_{n=1}^{K} (-1)^{n-1} x^{-n} + O(x^{-K-1})$. Số hạng chứa $x^{-n}$ cho một cực điểm tại $s = n$ với thặng dư $-(-1)^{n-1} = (-1)^n$.

Vậy ta biết mọi cực điểm của biến đổi mà không cần tính biến đổi ấy: thặng dư là $(-1)^n$ tại mỗi số nguyên $n$. Hàm $\frac{\pi}{\sin \pi s}$ có đúng các cực điểm và thặng dư ấy, và tất nhiên phải như vậy.
:::

## Từ các cực điểm đến một khai triển

Bây giờ ta đi ngược lại. Ta biết $f^*$ và tìm dáng điệu của $f$ tại 0. Ta dời đường lấy tích phân trong @eq:melh-inversion về bên trái, và mỗi cực điểm mà đường này đi qua cho một thặng dư (@fig:melh-shift).

::: figure fig:melh-shift {fig=n23-melh-shift width=0.8}
Đường đi trong chứng minh của @thm:melh-converse. Đường thẳng $\operatorname{Re} s = c$ trong dải cơ bản (được tô màu) dời đến $\operatorname{Re} s = -M$. Các tích phân trên các cạnh ngang tại $\operatorname{Im} s = \pm T$ tiến tới 0. Các dấu chéo là các cực điểm nằm giữa hai đường thẳng.
:::

::: theorem thm:melh-converse (Một khai triển từ các cực điểm) {lean="none: Mathlib có phép nghịch đảo của biến đổi Mellin nhưng không có định lý nào dời đường thẳng qua các cực điểm"}
Cho $f$ liên tục trên $(0, \infty)$, và giả sử $f^*(s)$ hội tụ tuyệt đối với $a < \operatorname{Re} s < b$. Cho $M > -a$ thực. Giả sử

- hàm $f^*$ có một thác triển phân hình lên một tập mở chứa dải $-M \le \operatorname{Re} s < b$;
- thác triển này có hữu hạn cực điểm trong dải ấy, và không có cực điểm nào trên đường thẳng $\operatorname{Re} s = -M$;
- với một $c \in (a, b)$ nào đó, có $C$, $t_0 > 0$ và $r > 1$ sao cho $|f^*(s)| \le C |s|^{-r}$ với $-M \le \operatorname{Re} s \le c$ và $|\operatorname{Im} s| \ge t_0$.

Khi đó với mọi $x > 0$
$$ f(x) = \sum_{p} \operatorname{Res}_{s = p} \big( f^*(s) \, x^{-s} \big) + \frac{1}{2\pi i} \int_{-M - i\infty}^{-M + i\infty} f^*(s) \, x^{-s} \, ds , $$ {#eq:melh-converse}
trong đó $p$ chạy trên các cực điểm có $-M < \operatorname{Re} p \le a$. Số hạng chứa tích phân có môđun không vượt quá $C_M \, x^M$, với $C_M = \frac{1}{2\pi} \int_{-\infty}^\infty |f^*(-M + it)| \, dt < \infty$. Nói riêng, $f(x)$ là tổng các thặng dư cộng với $O(x^M)$ khi $x \to 0+$.
:::

::: proof
Trên các đường thẳng $\operatorname{Re} s = c$ và $\operatorname{Re} s = -M$, hàm $f^*$ liên tục, và là $O(|t|^{-r})$ với $|t|$ lớn. Vậy $f^*$ khả tích trên cả hai đường, và $C_M < \infty$. Theo @thm:melh-inversion, $f(x)$ là tích phân trên $\operatorname{Re} s = c$.

Cho $T \ge t_0$ lớn hơn $|\operatorname{Im} p|$ với mọi cực điểm $p$. Ta áp dụng @thm:res-residue-theorem cho $f^*(s) x^{-s}$ và hình chữ nhật có các đỉnh $-M \pm iT$ và $c \pm iT$, theo chiều dương. Cạnh phải của hình chữ nhật đi lên và cạnh trái đi xuống. Trong $a < \operatorname{Re} s < b$ không có cực điểm nào, nên các cực điểm ở bên trong là các cực điểm nêu trong phát biểu. Trên các cạnh ngang, $|x^{-s}| \le x^M + x^{-c}$ và $|f^*(s)| \le C T^{-r}$. Vậy phần đóng góp của các cạnh này không vượt quá $2 (c + M) \, C \, T^{-r} (x^M + x^{-c})$, và cận này tiến tới 0 khi $T \to \infty$. Ta được @eq:melh-converse. Trên đường thẳng bên trái, $|x^{-s}| = x^M$, và từ đó suy ra cận.
:::

Nếu $f^*$ có phần chính $\frac{A}{(s + \lambda)^{k+1}}$ tại $-\lambda$, thì với $x^{-s} = x^\lambda e^{-(s + \lambda) \ln x}$, thặng dư của phần này là
$$ \operatorname{Res}_{s = -\lambda} \frac{A \, x^{-s}}{(s + \lambda)^{k+1}} = A \, x^\lambda \, \frac{(-\ln x)^k}{k!} . $$ {#eq:melh-residue}
Với $A = c \, (-1)^k k!$, thặng dư này là $c \, x^\lambda (\ln x)^k$. Vậy @thm:melh-converse đọc từ điển @eq:melh-dictionary từ phải sang trái. Bây giờ số $\lambda$ có thể là số phức. Với $\tau$ thực, một cặp cực điểm tại $-\lambda \pm i\tau$ cho các số hạng $x^{\lambda} e^{\mp i \tau \ln x}$, dao động theo $\ln x$. Ta sẽ gặp các số hạng như vậy trong @sec:melh-sums.

*Đầu kia.* Để có một khai triển tại $\infty$, ta dời đường thẳng về bên phải, đến $\operatorname{Re} s = M$. Khi đó hình chữ nhật nằm ở bên phải của đường thẳng $\operatorname{Re} s = c$, nên $f(x)$ là số đối của tổng các thặng dư, cộng với $O(x^{-M})$ khi $x \to \infty$. Dấu trừ này triệt tiêu dấu trừ trong @eq:melh-dictionary-infinity.

Độ lớn của $f^*$ trên các đường thẳng đứng là một điều kiện không thể bỏ đi. Trong thực hành, đó cũng là phần khó hơn. Định lý thuận cho các cực điểm nhưng không cho một cận. Cận phải đến từ bên ngoài: từ công thức Stirling đối với một thừa số $\Gamma$, hoặc từ tính trơn của $f$. Nếu $f$ có hai đạo hàm liên tục và các biến đổi của $f$, $x f'$ và $x(xf')'$ hội tụ tuyệt đối trong một dải, thì biến đổi của $x (x f')'$ là $s^2 f^*(s)$. Biến đổi này bị chặn trên các dải đóng nằm bên trong, và do đó $f^*(s) = O(|s|^{-2})$ ở đó. Ở bên trái của dải ta cần nhiều hơn, chẳng hạn một khai triển của $f$ tại 0 mà ta có thể lấy đạo hàm hai lần.

Tích phân Barnes trong @sec:hygf-barnes có cùng cơ chế ấy. Ở đó đường thẳng tách hai họ cực điểm. Dời đường sang một phía cho chuỗi lũy thừa của $F(a, b; c; z)$ tại 0, và dời sang phía kia cho khai triển của hàm này tại $\infty$.

::: check chk:melh-poles
1. Hàm $f$ liên tục, là $O(x^{-1})$ tại 0 và là $O(e^{-x})$ tại $\infty$. Khi $x \to 0+$, $f(x) = \frac2x - 3 \ln x + 5 + O(x)$. Các cực điểm của $f^*$ trong $\operatorname{Re} s > -1$ ở đâu, và các phần chính là gì?
2. Hàm $f$ có $f^*(s) = \frac{\Gamma(s)}{s}$ với $\operatorname{Re} s > 0$. Tìm các số hạng của $f(x)$ tại 0 cho đến $O(x^{3/2})$.
3. Biến đổi của $e^{-x^2}$ có những cực điểm nào, và các cực điểm ấy cho thấy những lũy thừa nào của $x$?
:::
