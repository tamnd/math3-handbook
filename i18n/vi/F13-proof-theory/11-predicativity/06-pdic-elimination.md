---
title: "Các phép cắt có hạng vô hạn"
source: content/F13-proof-theory/11-predicativity/06-pdic-elimination.md
source_hash: "1ed6cf20"
translator: agent
reviewed_by: ""
---

Trong Chương 4, các phép cắt của một phép suy dẫn có hạng hữu hạn, với một cận $\rho$ chung cho tất cả. Ta đã khử các phép cắt có hạng lớn nhất, rồi các phép cắt có hạng nhỏ hơn kế tiếp, và sau $\rho$ bước thì không còn phép cắt nào. Bây giờ một phép cắt trên một công thức có $\forall X^1$ có hạng ít nhất là $\omega$. Nếu các hạng cắt là các số $0, 1, 2, \dots$, tất cả các số ấy, thì không có hạng lớn nhất nào để bắt đầu. Ta bắt đầu thế nào đây?

## Phép tính có các hạng cắt là số thứ tự

Ta viết $\vdash^{\alpha}_{\rho} \Gamma$ như trong @def:gent-omega-rule, nay với các quy tắc của @def:pdic-ramified và với một số thứ tự $\rho$: chiều cao nhiều nhất là $\alpha$, và mỗi công thức cắt có hạng nhỏ hơn $\rho$. Với $\rho = 0$ thì không có phép cắt nào. @lem:gent-inversion vẫn đúng với cùng chứng minh, và ta còn có phép nghịch đảo của lượng từ mới:

$$ \text{nếu } \vdash^{\alpha}_{\rho} \Gamma, \forall X^{\beta} F(X^{\beta}) , \ \text{thì } \vdash^{\alpha}_{\rho} \Gamma, F(A) \text{ với mỗi tập } A \text{ ở một tầng dưới } \beta . $$ {#eq:pdic-inversion}

Chứng minh giống chứng minh cho $\forall x$, với các tập hợp ở chỗ của các số.

Các chiều cao không còn ở lại dưới $\varepsilon_0$ nữa. Vì vậy ta cần tổng tự nhiên $\alpha \oplus \beta$ cho mọi số thứ tự. Tổng này được định nghĩa như trong @def:onot-natural-sum: hãy viết cả hai số thứ tự ở dạng chuẩn Cantor, rồi sắp xếp mọi số hạng theo độ lớn. Chứng minh của @prop:onot-natural-sum so sánh các dạng như vậy và không dùng đến việc các số mũ nhỏ hơn $\varepsilon_0$. Vậy tổng tự nhiên có tính giao hoán, nó tăng nếu một phần tăng, và từ $\alpha, \beta < \omega^{\gamma}$ suy ra $\alpha \oplus \beta < \omega^{\gamma}$.

::: lemma lem:pdic-reduction (Phép rút gọn với các tập hợp) {lean="none: dự kiến có trong math3-lean cho một phép tính viết dưới dạng kiểu quy nạp"}
Cho $C$ là một công thức với $\operatorname{rk}(C) = \rho$. Nếu $\vdash^{\alpha}_{\rho} \Gamma, C$ và $\vdash^{\beta}_{\rho} \Gamma, \neg C$ thì $\vdash^{\alpha \oplus \beta}_{\rho} \Gamma$.
:::

::: proof
Ta đi theo chứng minh của @lem:gent-reduction, bằng quy nạp theo $\beta$. Trong trường hợp cuối cùng ở đó, công thức cắt mới có hạng $\rho - 1$. Ta chỉ cần hạng này nhỏ hơn $\rho$. Trường hợp mới duy nhất là $C = \forall X^{\delta} F(X^{\delta})$, hoặc cũng như vậy với $C$ và $\neg C$ đổi chỗ cho nhau, khi quy tắc cuối của phép suy dẫn thứ hai có công thức chính $\neg C = \exists X^{\delta} \, \neg F(X^{\delta})$.

Tiền đề của quy tắc này là $\Gamma, \neg C, \neg F(A)$ với một tập $A$ nào đó ở một tầng dưới $\delta$, với chiều cao $\beta' < \beta$. Giả thiết quy nạp bỏ được $\neg C$ và cho $\vdash^{\alpha \oplus \beta'}_{\rho} \Gamma, \neg F(A)$. Theo @eq:pdic-inversion, phép suy dẫn thứ nhất cho $\vdash^{\alpha}_{\rho} \Gamma, F(A)$. Bây giờ hãy cắt trên $F(A)$. Theo @lem:pdic-instance-rank, hạng của công thức này nhỏ hơn $\rho$, nên phép cắt ấy được phép dùng. Cả hai chiều cao đều nhỏ hơn $\alpha \oplus \beta$.

Nếu công thức chính của quy tắc cuối là một công thức khác thì ta áp dụng quy tắc ấy sau khi dùng giả thiết quy nạp, như trong Trường hợp 2 ở đó. Điều này bao gồm cả quy tắc cho $\forall X^{\delta}$ với nhiều tiền đề của nó.
:::

Ở đây các tầng làm phần việc của mình. Nếu hạng của một trường hợp riêng $F(A)$ có thể lớn hơn hạng của $C$ thì ta chỉ thay một phép cắt bằng một phép cắt tệ hơn.

Một bước khử bây giờ diễn ra như trước, và ta dùng $\omega^{\alpha}$ thay cho $2^{\alpha}$:

$$ \text{nếu } \vdash^{\alpha}_{\beta + 1} \Gamma , \ \text{thì } \vdash^{\omega^{\alpha}}_{\beta} \Gamma . $$ {#eq:pdic-one-step}

Chứng minh là một phép quy nạp theo $\alpha$. Chỉ có trường hợp quy tắc cuối là một phép cắt có hạng $\beta$ mới đáng quan tâm. Gọi $\gamma < \alpha$ là số lớn hơn trong hai chiều cao ở phía trên phép cắt ấy. Giả thiết quy nạp và @lem:pdic-reduction cho chiều cao $\omega^{\gamma} \oplus \omega^{\gamma} = \omega^{\gamma} \cdot 2 < \omega^{\gamma + 1} \le \omega^{\alpha}$.

## Vô hạn hạng cùng một lúc

Hàm $\varphi_0$ ứng với một hạng. Ta sẽ thấy rằng $\varphi_1$ ứng với $\omega$ hạng, $\varphi_2$ ứng với $\omega^2$ hạng, và cứ thế tiếp tục.

::: theorem thm:pdic-predicative-elimination (Phép khử cắt có tính vị từ) {lean="none: dự kiến có trong math3-lean cho một phép tính viết dưới dạng kiểu quy nạp"}
Cho $\alpha$, $\beta$ và $\gamma$ là các số thứ tự. Nếu $\vdash^{\alpha}_{\beta + \omega^{\gamma}} \Gamma$ thì $\vdash^{\varphi_{\gamma}(\alpha)}_{\beta} \Gamma$.
:::

*Ý tưởng.* Hãy đi từ các tiên đề đi lên, và dọn sạch mỗi phép cắt ngay khi gặp nó. Khi ta đến một phép cắt, hai phép suy dẫn ở phía trên nó đã sạch rồi. Riêng phép cắt này có một hạng duy nhất $\beta + \sigma$, và $\sigma < \omega^{\gamma}$. Vì vậy ta chỉ cần một trường hợp nhỏ hơn $\delta < \gamma$ của định lý, dùng hữu hạn lần. Và $\varphi_{\delta}$ giữ nguyên $\varphi_{\gamma}(\alpha)$, nên mọi việc này đều nằm gọn ở dưới số ấy.

::: proof
Ta dùng quy nạp theo $\gamma$, cho mọi $\alpha$, $\beta$ và $\Gamma$. Trường hợp $\gamma = 0$ là @eq:pdic-one-step. Cho $\gamma > 0$, và giả sử định lý đúng với mọi $\delta < \gamma$. Bây giờ ta dùng quy nạp theo $\alpha$. Một tiên đề có mọi chiều cao.

*Quy tắc cuối không phải là một phép cắt, hoặc công thức cắt của nó có hạng nhỏ hơn $\beta$.* Các tiền đề của nó có các chiều cao $\alpha_i < \alpha$. Theo giả thiết về $\alpha$, chúng có các phép suy dẫn với các chiều cao $\varphi_{\gamma}(\alpha_i)$ và với các phép cắt có hạng nhỏ hơn $\beta$. Vì $\varphi_{\gamma}(\alpha_i) < \varphi_{\gamma}(\alpha)$, cùng quy tắc ấy cho điều phải chứng minh.

*Quy tắc cuối là một phép cắt trên $C$ với $\operatorname{rk}(C) = \beta + \sigma$, trong đó $\sigma < \omega^{\gamma}$.* Gọi $\alpha_0 < \alpha$ là số lớn hơn trong các chiều cao của hai tiền đề. Theo giả thiết về $\alpha$, cả hai tiền đề đều có các phép suy dẫn với chiều cao $\varphi_{\gamma}(\alpha_0)$ và với các phép cắt có hạng nhỏ hơn $\beta$. Ta thực hiện lại phép cắt trên $C$ và được
$$ \vdash^{\eta}_{\beta + \sigma + 1} \Gamma \qquad \text{với } \eta = \varphi_{\gamma}(\alpha_0) + 1 . $$
Vì $\gamma > 0$, ta cũng có $\sigma + 1 < \omega^{\gamma}$. Vậy theo dạng chuẩn Cantor, có $\delta < \gamma$ và một số $n$ với $\sigma + 1 \le \omega^{\delta} \cdot n$. Do đó các phép cắt có hạng nhỏ hơn $\beta + \omega^{\delta} \cdot n$. Định lý cho $\delta$, với $\beta + \omega^{\delta} \cdot (n - 1)$ ở chỗ của $\beta$, cho chiều cao $\varphi_{\delta}(\eta)$ và các phép cắt có hạng nhỏ hơn $\beta + \omega^{\delta} \cdot (n - 1)$. Sau $n$ bước như vậy, các phép cắt có hạng nhỏ hơn $\beta$, và chiều cao là $\varphi_{\delta}(\varphi_{\delta}(\dots \varphi_{\delta}(\eta) \dots))$.

Còn phải thấy rằng chiều cao này nhỏ hơn $\varphi_{\gamma}(\alpha)$. Trước hết, $\varphi_{\gamma}(\alpha_0) < \varphi_{\gamma}(\alpha)$, và $\varphi_{\gamma}(\alpha)$ là một số giới hạn, nên $\eta < \varphi_{\gamma}(\alpha)$. Và nếu $\xi < \varphi_{\gamma}(\alpha)$ thì $\varphi_{\delta}(\xi) < \varphi_{\delta}(\varphi_{\gamma}(\alpha)) = \varphi_{\gamma}(\alpha)$. Vậy ta ở lại dưới số ấy trong mỗi bước của $n$ bước.
:::

::: example ex:pdic-heights (Một phép suy dẫn với chiều cao $\omega$)
Cho $\vdash^{\omega}_{\rho} \Gamma$. Định lý với $\beta = 0$ cho các phép suy dẫn không có phép cắt. Các chiều cao là những giá trị trong bảng của @sec:pdic-veblen.

| hạng cắt nhỏ hơn $\rho$ | $\gamma$ | công thức cắt | chiều cao khi không có phép cắt |
| --- | --- | --- | --- |
| $1 = \omega^0$ | 0 | các literal | $\varphi_0(\omega) = \omega^{\omega}$ |
| $\omega = \omega^1$ | 1 | các công thức ở tầng 0 | $\varphi_1(\omega) = \varepsilon_{\omega}$ |
| $\omega^2$ | 2 | các công thức ở mọi tầng hữu hạn | $\varphi_2(\omega)$ |

@fig:pdic-elimination cho thấy ba hàng của bảng này. Với các cận $\rho$ khác, hãy viết $\rho$ ở dạng chuẩn Cantor và bỏ số hạng cuối trước. Với $\rho = \omega + 1$, bước thứ nhất cho chiều cao $\omega^{\omega}$ và các hạng cắt nhỏ hơn $\omega$, và bước thứ hai cho chiều cao $\varphi_1(\omega^{\omega}) = \varepsilon_{\omega^{\omega}}$.
:::

::: figure fig:pdic-elimination {fig=f13-pdic-elimination width=0.98}
Ba con đường đi xuống từ một phép suy dẫn với chiều cao $\omega$, không theo tỉ lệ. Ở bên trái là độ lớn mà các hạng cắt có thể đạt đến. Một mũi tên cho thấy những phép cắt nào bị khử trong một lần dùng định lý, và ô ở cuối mũi tên có chiều cao mới.
:::

Đối với $\mathsf{PA}$, định lý này cho ít hơn Chương 4. Ở đó một phép suy dẫn có chiều cao $\omega + m$ và có một cận *hữu hạn* chung cho các hạng cắt của nó, và hữu hạn bước dẫn đến một chiều cao dưới $\varepsilon_0$. Nếu ta chỉ nói rằng mọi hạng đều nhỏ hơn $\omega$ thì định lý cho $\varepsilon_{\omega + m}$. Hàm $\varphi_1$ dành cho các phép suy dẫn mà trong đó các hạng hữu hạn không có một cận hữu hạn chung. Chúng xuất hiện khi ta cắt các công thức có $\forall X^1$, vì ở phía trên một bước cho $\forall X^1$ có các trường hợp riêng với mọi hạng hữu hạn.

::: check chk:pdic-elimination

1. Một phép suy dẫn có chiều cao $\varepsilon_0$ và có các phép cắt với hạng nhỏ hơn $\omega \cdot 2$. Định lý cho chiều cao nào khi không còn phép cắt?
2. Chứng minh của định lý dùng ở chỗ nào việc $\varphi_{\gamma}(\alpha)$ là một điểm bất động *chung* của các hàm đứng trước?
3. Chứng minh của @lem:pdic-reduction hỏng ở đâu nếu các tập ở tầng $\delta$ được phép đứng ở chỗ của $X^{\delta}$?
:::
