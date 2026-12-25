---
title: Tính chất địa phương
source: content/A7-commutative-algebra/02-localization/05-lclz-local.md
source_hash: "e34b7a94"
translator: agent
reviewed_by: ""
---

A6 đã chứng minh rằng một môđun bằng $0$ khi nó bằng $0$ tại mỗi iđêan tối đại. Tính đơn ánh và tính toàn ánh của một ánh xạ cũng kiểm tra được theo cách đó (A6, @thm:injf-local-global). @fig:lclz-local-global minh họa phép kiểm tra này cho phép nhân với $6$ trên $\mathbb{Z}$. Tại mỗi số nguyên tố $p \nmid 6$, ánh xạ là phép nhân với một phần tử khả nghịch của $\mathbb{Z}_{(p)}$. Tại $2$ và $3$ nó là đơn ánh nhưng không là toàn ánh. Vậy ánh xạ là đơn ánh nhưng không là toàn ánh.

::: figure fig:lclz-local-global {fig=a7-lclz-local-global width=0.9}
Phép nhân với $6$ trên $\mathbb{Z}$, xét lần lượt từng số nguyên tố. Một chấm đặc nghĩa là ánh xạ địa phương hóa tại số nguyên tố đó có tính chất của hàng, và một chấm rỗng nghĩa là không có. Mọi số nguyên tố đều qua được phép thử đơn ánh, còn $2$ và $3$ không qua được phép thử toàn ánh.
:::

::: definition def:lclz-local-property (Tính chất địa phương)
Một tính chất của vành là một **tính chất địa phương** khi một vành $A$ có nó đúng khi $A_{\mathfrak{p}}$ có nó với mọi iđêan nguyên tố $\mathfrak{p}$ của $A$. Cách nói này cũng áp dụng cho tính chất của môđun và của ánh xạ giữa các môđun, với $M_{\mathfrak{p}}$ và $f_{\mathfrak{p}}$.
:::

::: lean def:lclz-local-property
:::

::: proposition prop:lclz-exact-local (Tính khớp là tính chất địa phương)
Cho $M$ là một $A$-môđun, và $L \xrightarrow{f} M \xrightarrow{g} N$ là các ánh xạ giữa các $A$-môđun. Các tính chất sau là địa phương, và mỗi tính chất đúng ngay khi nó đúng tại mọi iđêan tối đại:

1. $M = 0$;
2. ánh xạ $f$ là đơn ánh, hoặc $f$ là toàn ánh;
3. dãy là khớp tại $M$.
:::

::: proof
Nếu $M = 0$ thì mọi $M_{\mathfrak{p}} = 0$, và các iđêan tối đại nằm trong số các iđêan nguyên tố. Phần 1 của @thm:injf-local-global cho chiều ngược lại. Phần 2 suy ra theo cùng cách từ phần 2 của định lý đó. Với phần 3, đặt $H = \ker g / \operatorname{im} f$. Do phép địa phương hóa bảo toàn tính khớp, $H_{\mathfrak{p}} \cong \ker g_{\mathfrak{p}} / \operatorname{im} f_{\mathfrak{p}}$. Vậy dãy là khớp tại $M_{\mathfrak{p}}$ đúng khi $H_{\mathfrak{p}} = 0$, và phần 1 áp dụng cho $H$.
:::

::: lean prop:lclz-exact-local
:::

Vậy $A$ nhúng vào $\prod_{\mathfrak{m}} A_{\mathfrak{m}}$, tích lấy trên các iđêan tối đại, vì hạt nhân bằng $0$ tại mỗi $\mathfrak{m}$. Với $\mathbb{Z}/360$ đây là ánh xạ vào $\mathbb{Z}/8 \times \mathbb{Z}/9 \times \mathbb{Z}/5$, và định lý phần dư Trung Hoa làm cho nó là một đẳng cấu. Với $\mathbb{Z}$, ánh xạ $\mathbb{Z} \to \prod_p \mathbb{Z}_{(p)}$ là đơn ánh nhưng còn rất xa mới là toàn ánh. Chẳng hạn, phần tử $(1/3, 1, 1, \dots)$, với $1/3$ tại $p = 2$ và $1$ tại mọi số nguyên tố khác, không là ảnh của một số nguyên nào.

::: proposition prop:lclz-reduced-local (Tính rút gọn là tính chất địa phương)
Một vành $A$ là rút gọn đúng khi $A_{\mathfrak{p}}$ là rút gọn với mọi iđêan nguyên tố $\mathfrak{p}$. Chỉ cần $A_{\mathfrak{m}}$ rút gọn với mọi iđêan tối đại $\mathfrak{m}$ là đủ.
:::

::: proof
Theo @prop:lclz-operations, $\operatorname{nil}(A_{\mathfrak{p}}) = \operatorname{nil}(A)_{\mathfrak{p}}$, địa phương hóa của $A$-môđun $\operatorname{nil}(A)$. Bây giờ phần 1 của @prop:lclz-exact-local áp dụng cho môđun $\operatorname{nil}(A)$.
:::

::: lean prop:lclz-reduced-local
:::

Chứng minh này cho biết nhiều hơn. Vành $A_{\mathfrak{p}}$ không rút gọn đúng tại các iđêan nguyên tố mà ở đó $\operatorname{nil}(A)_{\mathfrak{p}} \neq 0$. Lấy $A = k[x, y]/(x^2, xy)$, đường thẳng có điểm nhúng của @ex:prsp-embedded. Ở đây $\operatorname{nil}(A) = (x)$, vì $x^2 = 0$ và $A/(x) \cong k[y]$ là rút gọn. Tại một iđêan nguyên tố $\mathfrak{p}$ với $y \notin \mathfrak{p}$, ta có $x = xy/y = 0$ trong $A_{\mathfrak{p}}$. Tại một iđêan nguyên tố chứa $x$ và $y$, không phần tử nào nằm ngoài $\mathfrak{p}$ triệt tiêu $x$, vì các phần tử triệt tiêu $x$ là các phần tử của $(x, y)$. Vậy vành là rút gọn tại mọi điểm trừ gốc tọa độ. @sec:lclz-support gọi một tập điểm như vậy là giá của môđun $\operatorname{nil}(A)$.

Không phải tính chất nào cũng là địa phương. Vành $k \times k$ có hai iđêan nguyên tố, $k \times 0$ và $0 \times k$, và các vành địa phương của nó tại đó là các bản sao của $k$, nên chúng là miền nguyên. Nhưng $k \times k$ không phải miền nguyên (@exr:lclz-domain-not-local). Tính Noether cũng không phải tính chất địa phương (@exr:lclz-product-fields). Chương 5 cho thấy tính đóng nguyên là địa phương đối với miền nguyên, và Chương 12 cho thấy tính phẳng là địa phương. Tính phẳng trên $\mathbb{Z}$ là @exr:injf-flat-local của A6.

::: pitfall
Một môđun có thể tự do tại mọi iđêan nguyên tố mà không tự do. Trên $\mathbb{Z}[\sqrt{-5}]$ iđêan $(2, 1 + \sqrt{-5})$ không phải iđêan chính, nên nó không tự do, và Chương 10 cho thấy mỗi địa phương hóa của nó tại một iđêan nguyên tố đều tự do hạng $1$. Tính tự do không phải một tính chất địa phương.
:::

::: check chk:lclz-local
1. Với $f : \mathbb{Z} \to \mathbb{Z}$, $x \mapsto 10x$, tìm các số nguyên tố $p$ mà tại đó $f_{(p)}$ không là toàn ánh.
2. Vành $\mathbb{Z}/4$ có rút gọn không? Hãy kiểm tra tại iđêan nguyên tố duy nhất của nó.
3. Chứng minh rằng $\mathbb{Z}/6$ là rút gọn bằng cách tìm các vành địa phương của nó.
:::
