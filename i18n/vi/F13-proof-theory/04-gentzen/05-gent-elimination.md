---
title: "Lại khử cắt"
source: content/F13-proof-theory/04-gentzen/05-gent-elimination.md
source_hash: "eba518ab"
translator: agent
reviewed_by: ""
---

Bây giờ mỗi định lý của $\mathsf{PA}(X)$ có một phép suy dẫn vô hạn, và quy tắc quy nạp không còn nữa. Vì vậy phương pháp của Chương 2 lại dùng được. Ta đi lại chứng minh ấy một lần nữa, với các số thứ tự thay cho các số, và ta theo dõi xem chứng minh cần những phép toán nào trên các số thứ tự.

## Tổng nào?

Trong @lem:focl-reduction, ta ghép hai phép suy dẫn với chiều cao $a$ và $b$ lại với nhau, và kết quả có chiều cao $a + b$. Chứng minh đã dùng hai điều: $a + b' < a + b$ với $b' < b$, và $a < a + b$ với $b > 0$. Trong Chương 2, phép suy dẫn bên phải và phép suy dẫn bên trái cũng có thể đổi chỗ cho nhau. Vậy ta cần một tổng của các số thứ tự có tính giao hoán và tăng ngặt theo cả hai đối số. Tổng thông thường không thuộc loại này, vì $1 + \omega = \omega$. Tổng tự nhiên của @sec:onot-natural-sum được đặt ra để làm việc này.

Từ đây trở đi, các chiều cao là các số thứ tự dưới $\varepsilon_0$, và ta viết chúng dưới dạng các mã. Các chứng minh đúng với mọi số thứ tự, nhưng ta không cần nhiều hơn thế.

::: lemma lem:gent-reduction (Rút gọn) {lean="none: dự kiến có trong math3-lean cho một phép tính viết dưới dạng kiểu quy nạp"}
Cho $C$ là một công thức với $\operatorname{rk}(C) = \rho$. Nếu $\vdash^{\alpha}_{\rho} \Gamma, C$ và $\vdash^{\beta}_{\rho} \Gamma, \neg C$ thì $\vdash^{\alpha \oplus \beta}_{\rho} \Gamma$.
:::

::: proof
Nếu $C$ là một literal không có $X$ thì $C$ hoặc $\neg C$ sai. Phần 5 của @lem:gent-inversion bỏ công thức sai ấy đi, và $\Gamma$ có một phép suy dẫn với chiều cao $\alpha$ hoặc $\beta$. Cả hai số này nhiều nhất là $\alpha \oplus \beta$.

Trong các trường hợp khác, bổ đề đối xứng theo $C$ và $\neg C$, vì $\alpha \oplus \beta = \beta \oplus \alpha$. Vậy ta có thể giả sử rằng $\neg C$ là một công thức $\neg X(n)$, một phép tuyển hoặc một công thức $\exists x \, \neg B(x)$. Ta dùng quy nạp theo $\beta$, đồng thời cho mọi $\Gamma$.

*Trường hợp 1: $\Gamma, \neg C$ là một tiên đề.* Nếu tiên đề này không cần đến $\neg C$ thì $\Gamma$ là một tiên đề. Nếu nó cần đến $\neg C$ thì $\neg C = \neg X(n)$, và $X(n)$ thuộc $\Gamma$. Công thức $X(n)$ này chính là $C$. Vậy $\Gamma, C$ là dãy suy diễn $\Gamma$, và nó có chiều cao $\alpha \le \alpha \oplus \beta$.

*Trường hợp 2: công thức chính của quy tắc cuối không phải là $\neg C$, hoặc quy tắc cuối là một phép cắt.* Nhờ phép làm yếu, ta có thể viết các tiền đề của quy tắc này là $\Gamma, \Delta_i, \neg C$. Ở đây $\Delta_i$ gồm công thức phụ hoặc công thức cắt. Các tiền đề có các chiều cao $\beta_i < \beta$. Nhờ phép làm yếu áp dụng cho phép suy dẫn kia, ta có $\vdash^{\alpha}_{\rho} \Gamma, \Delta_i, C$. Giả thiết quy nạp cho ta $\vdash^{\alpha \oplus \beta_i}_{\rho} \Gamma, \Delta_i$. Bây giờ hãy dùng cùng quy tắc ấy. Kết luận là $\Gamma$. Chiều cao là $\alpha \oplus \beta$, vì $\alpha \oplus \beta_i < \alpha \oplus \beta$ với mỗi $i$ (phần 2 của @prop:onot-natural-sum). Nếu quy tắc là quy tắc ω thì có vô hạn tiền đề, và lập luận này dùng được cho từng tiền đề.

*Trường hợp 3: công thức chính là $\neg C$.* Cho $\neg C = \exists x \, \neg B(x)$, nên $C = \forall x \, B(x)$. Nhờ phép làm yếu, tiền đề là $\Gamma, \neg C, \neg B(n)$ với một $n$ nào đó, với một chiều cao $\beta' < \beta$. Giả thiết quy nạp cho ta
$$ \vdash^{\alpha \oplus \beta'}_{\rho} \Gamma, \neg B(n) . $$
Theo phần 3 của @lem:gent-inversion, ta có $\vdash^{\alpha}_{\rho} \Gamma, B(n)$. Một phép cắt trên $B(n)$ cho ta $\Gamma$. Hạng của $B(n)$ là $\rho - 1$, nên phép cắt này được phép dùng. Cả hai chiều cao $\alpha$ và $\alpha \oplus \beta'$ đều nhỏ hơn $\alpha \oplus \beta$, vì $0 \le \beta' < \beta$. Nếu $\neg C$ là một phép tuyển $\neg B_0 \vee \neg B_1$ thì tiền đề có $\neg B_0$ hoặc $\neg B_1$, và phần 2 của bổ đề về phép nghịch đảo thay cho phần 3.
:::

::: example ex:gent-one-cut (Một phép cắt trên $\forall x \, X(x)$)
Cho $C = \forall x \, X(x)$ và $E = \exists x \, (X(x) \wedge \neg X(S(x)))$. Tiền đề bên trái của phép cắt là cái lược của @ex:gent-teeth, và tiền đề bên phải dùng $C$ một lần, cho số 3.

| Dòng | Dãy suy diễn | Quy tắc | Chiều cao |
| --- | --- | --- | --- |
| 1 | $\neg X(0), \ E, \ \forall x \, X(x)$ | quy tắc ω, từ các răng | $\omega$ |
| 2 | $X(3), \ \exists x \, \neg X(x)$ | tồn tại, từ tiên đề $X(3), \neg X(3)$ | $1$ |
| 3 | $\neg X(0), \ E, \ X(3)$ | cắt trên $\forall x \, X(x)$, từ các dòng 1 và 2 | $\omega + 1$ |

Phép rút gọn ở đây là Trường hợp 3. Phép nghịch đảo của dòng 1 cho ta răng $\neg X(0), E, X(3)$. Phép cắt trên $X(3)$ với tiên đề $X(3), \neg X(3)$ cho ta $\neg X(0), E, X(3)$. Vậy một phép cắt trên một công thức có lượng từ trở thành một phép cắt trên $X(3)$. Vô hạn răng còn lại không được dùng.

Phép cắt cuối cùng này có công thức cắt là một literal, và Trường hợp 1 khử nó: kết luận chính là tiền đề bên trái. Phần còn lại là răng với chiều cao 6. Bổ đề chỉ hứa một chiều cao nhiều nhất là $\omega \oplus 1 = \omega + 1$ sau bước thứ nhất.
:::

## Mỗi bước tốn một hàm mũ

::: theorem thm:gent-cut-elimination (Khử cắt cho phép tính vô hạn) {lean="none: dự kiến có trong math3-lean cho một phép tính viết dưới dạng kiểu quy nạp"}
Cho $\alpha < \varepsilon_0$ và cho $\rho$ là một số tự nhiên.

1. Nếu $\vdash^{\alpha}_{\rho + 1} \Gamma$ thì $\vdash^{2^\alpha}_{\rho} \Gamma$.
2. Nếu $\vdash^{\alpha}_{\rho} \Gamma$ thì $\vdash^{2_\rho(\alpha)}_{0} \Gamma$, trong đó $2_0(\alpha) = \alpha$ và $2_{k + 1}(\alpha) = 2^{2_k(\alpha)}$.
:::

::: proof
*Phần 1.* Ta dùng quy nạp theo $\alpha$. Một tiên đề giữ nguyên như cũ. Trước hết, giả sử quy tắc cuối không phải là một phép cắt trên một công thức có hạng $\rho$. Theo giả thiết quy nạp, các tiền đề của nó có các phép suy dẫn với chiều cao $2^{\alpha_i}$ và với hạng cắt $\rho$. Cùng quy tắc ấy cho ta $\Gamma$, và $2^{\alpha_i} < 2^\alpha$ (@prop:oar-exp-laws). Bây giờ giả sử quy tắc cuối là một phép cắt trên $C$ với $\operatorname{rk}(C) = \rho$, và gọi $\gamma < \alpha$ là chiều cao lớn hơn trong hai chiều cao ở trên nó. Giả thiết quy nạp và phép làm yếu cho ta $\vdash^{2^\gamma}_{\rho} \Gamma, C$ và $\vdash^{2^\gamma}_{\rho} \Gamma, \neg C$. Theo @lem:gent-reduction, $\Gamma$ có một phép suy dẫn với chiều cao
$$ 2^\gamma \oplus 2^\gamma = 2^{\gamma + 1} \le 2^\alpha . $$ {#eq:gent-double}
Đẳng thức này là phần 2 của @exr:onot-two-power: mã $2^\gamma$ là $\omega^{\gamma'} \cdot 2^n$ với $\gamma'$ và $n$ nào đó, và tổng tự nhiên của hai bản sao có $2^{n + 1}$ số hạng $\omega^{\gamma'}$.

*Phần 2.* Lần lượt dùng phần 1 cho các hạng cắt $\rho, \rho - 1, \dots, 1$.
:::

::: example ex:gent-heights (Hai bước từ $\omega + 5$)
Cho một phép suy dẫn có chiều cao $\omega + 5$ và hạng cắt 2. Bước thứ nhất cho ta chiều cao
$$ 2^{\omega + 5} = 2^\omega \cdot 2^5 = \omega \cdot 32 $$
và hạng cắt 1. Bước thứ hai cho ta hạng cắt 0 và chiều cao
$$ 2^{\omega \cdot 32} = (2^\omega)^{32} = \omega^{32} . $$
Với các số thứ tự vô hạn, một lũy thừa của 2 thường nhỏ hơn ta tưởng, vì $2^\omega = \omega$. Nhưng một bước thứ ba sẽ cho $2^{\omega^{32}} = \omega^{\omega^{31}}$, và khi đó các tháp cao lên. @fig:gent-elimination cho thấy các bước đầu tiên từ $\omega + 5$ trên đường thẳng các số thứ tự.
:::

::: figure fig:gent-elimination {fig=f13-gent-elimination width=1.0}
Các chiều cao trong phép khử cắt, đối với một phép suy dẫn với chiều cao $\omega + 5$. Mỗi mũi tên khử các phép cắt có hạng lớn nhất và thay $\alpha$ bằng $2^\alpha$. Hình không vẽ theo tỉ lệ. Mỗi bước kết thúc ở dưới $\varepsilon_0$, và hữu hạn bước không bao giờ đạt tới số thứ tự này.
:::

::: corollary cor:gent-below-epsilon (Các phép suy dẫn không có cắt dưới $\varepsilon_0$) {lean="none: dự kiến có trong math3-lean cho một phép tính viết dưới dạng kiểu quy nạp"}
Nếu $\mathsf{PA}(X)$ chứng minh một câu $A$ thì có một $\alpha < \varepsilon_0$ với $\vdash^{\alpha}_{0} A$. Lý thuyết $\mathsf{PA}(X)$ phi mâu thuẫn, và vì vậy $\mathsf{PA}$ phi mâu thuẫn.
:::

::: proof
Theo @thm:gent-embedding, ta có $\vdash^{\omega + m}_{\rho} A$. Theo @thm:gent-cut-elimination, ta có thể lấy $\alpha = 2_\rho(\omega + m)$. Nếu $\gamma < \varepsilon_0$ thì $2^\gamma \le \omega^\gamma < \omega^{\varepsilon_0} = \varepsilon_0$ (@prop:oar-exp-laws và @prop:oar-epsilon-zero). Vậy $\alpha < \varepsilon_0$.

Nếu $\mathsf{PA}(X)$ không phi mâu thuẫn thì nó chứng minh $0 = 1$. Khi đó $0 = 1$ có một phép suy dẫn không có cắt. Nhưng dãy suy diễn này không phải là một tiên đề, vì $\bar{0} = \bar{1}$ là một literal sai. Nó cũng không phải là kết luận của một quy tắc: ta không được dùng phép cắt, và mỗi quy tắc khác có trong kết luận của nó một công thức chính không phải là literal.
:::

Ta đã dùng những gì? Lập luận cuối cùng chỉ nhìn vào quy tắc cuối của một phép suy dẫn. Tính đúng của một công thức có lượng từ không xuất hiện trong lập luận ấy. Nó cũng không xuất hiện trong chứng minh của @lem:gent-reduction hay của @thm:gent-cut-elimination. Trong phép nhúng có xuất hiện các câu đúng của $\mathsf{Q}$, và các câu này đơn giản. Vậy còn lại hai điều không sơ cấp. Các phép suy dẫn là những đối tượng vô hạn, và ta dùng quy nạp dọc theo các số thứ tự đến $\varepsilon_0$. Mục 4.8 bỏ đi các đối tượng vô hạn. Phép quy nạp thì ở lại, và nó phải ở lại.

::: pitfall pit:gent-shorter (Đây không phải là một chứng minh ngắn hơn)
Với tư cách là một chứng minh trong lý thuyết tập hợp, @cor:gent-below-epsilon là một con đường dài tới một điều có chứng minh ngắn. @prop:gent-omega-sound đã cho ta tính phi mâu thuẫn của $\mathsf{PA}(X)$. Cái ta được là cận $\alpha < \varepsilon_0$ và dạng của lập luận. Cận này cho ta các định lý của mục tiếp theo, và một lập luận có dạng này thực hiện được trong một lý thuyết yếu.
:::

::: check chk:gent-elimination

1. Một phép suy dẫn có chiều cao $\omega + 1$ và hạng cắt 3. @thm:gent-cut-elimination cho chiều cao nào đối với một phép suy dẫn không có cắt?
2. Trong Trường hợp 3, phép cắt trên $B(n)$ có chiều cao bên trái là $\alpha$. Vì sao $\alpha < \alpha \oplus \beta$?
3. Bước nào của chứng minh của @lem:gent-reduction không còn đúng nếu ta viết $\alpha + \beta$ thay cho $\alpha \oplus \beta$ mà vẫn dùng việc $C$ và $\neg C$ có thể đổi chỗ cho nhau?
4. Vì sao chính $\varepsilon_0$ không thể là chiều cao $2_\rho(\omega + m)$?
:::
