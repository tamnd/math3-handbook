---
title: "Số nguyên tố chính quy"
source: content/T2-algebraic-number-theory/09-cyclotomic-fields/05-cyfd-regular.md
source_hash: "ceabe2ee"
translator: agent
reviewed_by: ""
---

Trong chứng minh năm 1847, ta có một iđêan $\mathfrak{a}$ mà lũy thừa bậc $p$ của nó là iđêan chính, và ta muốn chính $\mathfrak{a}$ là iđêan chính. Trong mục này, ta đặt tên cho các số nguyên tố mà điều đó luôn đúng. Sau đó ta xem các ví dụ đầu tiên và trường nổi tiếng $\mathbb{Q}(\zeta_{23})$.

## Định nghĩa

Hai iđêan thuộc cùng một lớp nếu iđêan này là một bội của iđêan kia với một phần tử khác không của trường. Lớp của $\mathfrak{a}$ là $[\mathfrak{a}]$, và các iđêan chính tạo thành lớp $1$ của nhóm lớp iđêan.

::: definition def:cyfd-regular (Số nguyên tố chính quy)
Ta gọi một số nguyên tố lẻ $p$ là một **số nguyên tố chính quy** nếu nhóm lớp iđêan của $\mathbb{Q}(\zeta_p)$ không có phần tử nào cấp $p$. Nếu không, nó là một số nguyên tố không chính quy.
:::

::: lean def:cyfd-regular
:::

::: lemma lem:cyfd-regular
Cho $p$ chính quy, và cho $\mathfrak{a}$ là một iđêan khác không của $\mathbb{Z}[\zeta]$ sao cho $\mathfrak{a}^p$ là iđêan chính. Khi đó $\mathfrak{a}$ là iđêan chính.
:::

::: proof
Ta có $[\mathfrak{a}]^p = 1$, nên cấp của $[\mathfrak{a}]$ chia hết số nguyên tố $p$. Cấp $p$ không xuất hiện, nên $[\mathfrak{a}] = 1$.
:::

::: lean lem:cyfd-regular
:::

::: remark rem:cyfd-class-number
Phần lớn các sách định nghĩa một số nguyên tố chính quy bằng điều kiện $p$ không chia hết số lớp của $\mathbb{Q}(\zeta_p)$, tức là cấp của nhóm lớp iđêan. Hai định nghĩa là một, vì nhóm này hữu hạn, và một nhóm hữu hạn có một phần tử cấp $p$ khi và chỉ khi $p$ chia hết cấp của nó (định lý Cauchy trong A3). Chương 6 chứng minh rằng nhóm này hữu hạn. Định nghĩa của chúng ta không cần điều đó, và không gì trong chương này cần nó.
:::

Cách dễ nhất để chứng minh $p$ chính quy là chứng minh rằng mọi iđêan của $\mathbb{Z}[\zeta]$ là iđêan chính. Với $p$ nhỏ, điều này làm được bằng một phép chia.

::: proposition prop:cyfd-euclidean (Hai vành Euclid) {lean="none: thư viện này chưa phát biểu bất đẳng thức chuẩn và tính chất Euclid"}
Cho $p$ là $3$ hoặc $5$. Với mọi $\alpha, \beta \in \mathbb{Z}[\zeta_p]$ có $\beta \neq 0$, có $\kappa \in \mathbb{Z}[\zeta_p]$ với
$$ \lvert \operatorname{N}(\alpha - \kappa\beta) \rvert < \lvert \operatorname{N}(\beta) \rvert . $$
Vậy $\mathbb{Z}[\zeta_p]$ là một miền Euclid, mọi iđêan của nó là iđêan chính, và $3$ và $5$ là các số nguyên tố chính quy.
:::

::: proof
Chuẩn có tính nhân. Vậy chỉ cần tìm cho mỗi $x \in \mathbb{Q}(\zeta_p)$ một phần tử $\kappa$ của $\mathbb{Z}[\zeta_p]$ với $\lvert\operatorname{N}(x - \kappa)\rvert < 1$, rồi dùng nó cho $x = \alpha/\beta$. Với $p = 3$, chuẩn của $x$ là $\lvert x \rvert^2$. Các số của $\mathbb{Z}[\zeta_3]$ là các đỉnh của những tam giác đều cạnh $1$ phủ mặt phẳng (@fig:cyfd-hexagonal). Điểm của một tam giác xa các đỉnh nhất là tâm, ở khoảng cách $\frac{1}{\sqrt3}$. Vậy có $\kappa$ với $\operatorname{N}(x - \kappa) \leq \frac13$. Với $p = 5$, vành này không phải một dàn trong mặt phẳng, và ta làm việc với tổng các bình phương $\lvert\sigma(x)\rvert^2$ trên mọi liên hợp. @exr:cyfd-euclidean-five yêu cầu chứng minh này. Một miền Euclid là một miền iđêan chính (A4, @thm:ufd-euclidean-pid), nên chỉ có một lớp iđêan.
:::

::: figure fig:cyfd-hexagonal {fig=t2-cyfd-hexagonal width=0.8}
Vành $\mathbb{Z}[\zeta_3]$ trong mặt phẳng, với các phần tử nguyên tố có chuẩn $3$, $4$, $7$, $13$, $19$ và $25$. Mỗi phần tử nguyên tố đi cùng sáu phần tử liên kết của nó, là các đỉnh của một lục giác. Một điểm của mặt phẳng cách một điểm của vành nhiều nhất là $\frac{1}{\sqrt3}$.
:::

Vậy bước 2 của Lamé đúng với các số mũ $3$ và $5$ khi thêm nhân tử đơn vị. Phép chia dùng được cho một vài trường nữa, nhưng nó không dùng được cho mọi $p$, vì với $p$ lớn không phải mọi iđêan là iđêan chính.

## Trường với p = 23

Số $2$ có hai nhân tử nguyên tố trong $\mathbb{Z}[\zeta_{23}]$ theo @ex:ramk-zeta23. Bây giờ ta chứng tỏ rằng không nhân tử nào có một phần tử sinh, nên không số nào của vành có chuẩn $2^{11}$.

::: proposition prop:cyfd-twenty-three (Tính phân tích duy nhất không còn) {lean="none: chứng minh tính tường minh các iđêan trên 2 trong trường các căn bậc 23 của đơn vị, điều mà Mathlib không làm"}
Trong $\mathbb{Z}[\zeta_{23}]$, hai nguyên tố trên $2$ không phải iđêan chính, và lớp của chúng có cấp $3$. Vậy $\mathbb{Z}[\zeta_{23}]$ không có tính phân tích duy nhất.
:::

::: proof
Cho $L = \mathbb{Q}(\zeta_{23})$ và $K = \mathbb{Q}(\sqrt{-23})$. Vì $-23 \equiv 1 \pmod 4$, $K$ là trường con bậc hai của $L$.

*Trong $K$.* Ta có $-23 \equiv 1 \pmod 8$, nên $(2) = \mathfrak{p}\mathfrak{p}'$ với hai nguyên tố có chuẩn $2$ (@prop:ramk-quadratic). Một số nguyên của $K$ là $\frac{a + b\sqrt{-23}}{2}$ với các số nguyên $a \equiv b \pmod 2$. Nếu $\mathfrak{p}$ được sinh bởi nó thì $a^2 + 23b^2 = 8$. Phương trình này vô nghiệm, vì $b = 0$ cho $a^2 = 8$ và $b \neq 0$ cho vế trái ít nhất là $23$. Vậy $\mathfrak{p}$ không phải iđêan chính. Bây giờ cho $\delta = \frac{3 + \sqrt{-23}}{2}$. Chuẩn của nó là $\frac{9 + 23}{4} = 8$, và $2 \nmid \delta$ vì $\frac{\delta}{2} = \frac{3 + \sqrt{-23}}{4}$ không phải một số nguyên. Vậy $(\delta)$ là một tích của ba nguyên tố có chuẩn $2$, và $\mathfrak{p}$ và $\mathfrak{p}'$ không cùng xuất hiện. Do đó $(\delta)$ là $\mathfrak{p}^3$ hoặc $\mathfrak{p}'^3$. Lập phương kia được sinh bởi $\bar\delta$. Vậy lớp của $\mathfrak{p}$ có cấp $3$.

*Trong $L$.* Số nguyên tố $2$ có $g = 2$ trong $L$ và cả trong $K$, và nó không phân nhánh. Vậy trên $\mathfrak{p}$ có một nguyên tố $\mathfrak{P}$ của $L$, và $\mathfrak{p}\mathcal{O}_L = \mathfrak{P}$. Lập phương của nó được sinh bởi $\delta$ hoặc $\bar\delta$. Vậy cấp của $[\mathfrak{P}]$ là $1$ hoặc $3$.

Giả sử $\mathfrak{P} = (\alpha)$. Cho $H = \operatorname{Gal}(L/K)$, một nhóm cấp $11$, và cho $\beta = \prod_{\sigma \in H}\sigma(\alpha)$. Đây là một số nguyên của $K$. Mỗi $\sigma \in H$ giữ cố định $\mathfrak{p}$, nên $\sigma(\mathfrak{P}) = \mathfrak{P}$, và $\beta\mathcal{O}_L = \mathfrak{P}^{11} = \mathfrak{p}^{11}\mathcal{O}_L$. Các iđêan khác nhau của $K$ mở rộng thành các iđêan khác nhau của $L$ (@lem:idfn-extension). Vậy $\mathfrak{p}^{11} = (\beta)$ trong $K$, và $11$ là một bội của cấp $3$ của $[\mathfrak{p}]$. Điều này sai. Vậy $\mathfrak{P}$ không phải iđêan chính, và lớp của nó có cấp $3$. Điều này cũng đúng với nguyên tố kia, là $\bar{\mathfrak{P}}$. Một miền Dedekind có một iđêan không chính thì không có tính phân tích duy nhất (A7, @prop:dede-class-trivial).
:::

Chứng minh này là một phép so sánh hai trường. Một lớp cấp $3$ trong trường nhỏ $K$ không thể biến mất trong $L$, vì bậc $11$ của mở rộng nguyên tố cùng nhau với $3$. Chuẩn xuống $K$ đưa nó trở lại.

::: example ex:cyfd-twenty-three (Một phần tử có hai cách phân tích)
Cho $\eta$ là chu kỳ của @ex:cyfd-periods với $p = 23$, nên $\eta\bar\eta = 6$. Khi đó $2 \cdot 3 = \eta\bar\eta$ trong $\mathbb{Z}[\zeta_{23}]$. Số $2$ là bất khả quy. Thật vậy $(2) = \mathfrak{P}\bar{\mathfrak{P}}$, và một ước thực sự sẽ sinh ra $\mathfrak{P}$ hoặc $\bar{\mathfrak{P}}$. Nhưng $2$ không chia hết $\eta$ hay $\bar\eta$, vì chỉ một trong hai nguyên tố trên $2$ chứa $\eta$. Vậy $2$ bất khả quy và không nguyên tố.
:::

Với $p < 23$, vành $\mathbb{Z}[\zeta_p]$ có tính phân tích duy nhất, và với mọi số nguyên tố $p \geq 23$ nó không có. Ta phát biểu cả hai phần mà không chứng minh. Chúng thuộc về một định lý của Masley và Montgomery [@masleymontgomery1976] (@exr:cyfd-class-number-one). Với $p = 19$, cận của Chương 5 là khoảng $105{,}900$, nên phần thứ nhất cũng không phải một phép tính ngắn. Vậy lập luận với các số xử lý được bảy số nguyên tố lẻ. Cấp $3$ của lớp ở trên không phải một bội của $23$, nên nó không gây hại cho số mũ $23$. Số lớp của $\mathbb{Q}(\zeta_{23})$ là $3$, điều ta phát biểu mà không chứng minh, nên $23$ là chính quy.

::: check chk:cyfd-regular
1. Dùng phép chia để tìm một ước chung lớn nhất của $5 + \zeta_3$ và $3$ trong $\mathbb{Z}[\zeta_3]$.
2. Giả sử một trường có nhóm lớp $\mathbb{Z}/3\mathbb{Z}$, và $\mathfrak{a}^{23}$ là iđêan chính. Chứng tỏ rằng $\mathfrak{a}$ là iđêan chính.
3. Chứng minh cho $L$ dùng việc $11$ không phải một bội của $3$ ở đâu?
:::
