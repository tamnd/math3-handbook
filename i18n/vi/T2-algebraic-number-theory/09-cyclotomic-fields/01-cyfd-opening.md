---
title: "Chứng minh năm 1847"
source: content/T2-algebraic-number-theory/09-cyclotomic-fields/01-cyfd-opening.md
source_hash: "52a6ee82"
translator: agent
reviewed_by: ""
---

Ý tưởng của Lamé là tốt, và chứng minh của chương này giữ lại phần lớn ý tưởng đó. Trong mục này, ta đi qua ý tưởng và tìm đúng những chỗ mà nó cần nhiều hơn những gì Lamé có. Những chỗ này là kế hoạch của chương.

## Cách phân tích

Cho $p$ là một số nguyên tố lẻ và $\zeta = \zeta_p$. Đa thức $T^p - 1$ là tích của các nhân tử $T - \zeta^i$ với $0 \leq i < p$. Với $y \neq 0$, đặt $T = -x/y$ và nhân với $-y^p$. Vì $p$ lẻ, điều này cho
$$ x^p + y^p = (x + y)(x + \zeta y)(x + \zeta^2 y) \cdots (x + \zeta^{p-1} y) , $$ {#eq:cyfd-factor}
và với $y = 0$ công thức cũng đúng. Mọi nhân tử nằm trong vành $\mathbb{Z}[\zeta]$ gồm các tổng $a_0 + a_1\zeta + \dots + a_{p-2}\zeta^{p-2}$ với các số nguyên $a_i$.

::: definition def:cyfd-integer (Số nguyên chia đường tròn)
Ta gọi **số nguyên chia đường tròn** là một phần tử của một vành $\mathbb{Z}[\zeta_n]$, tức là một tổng các căn của đơn vị với hệ số nguyên.
:::

::: lean def:cyfd-integer
:::

::: example ex:cyfd-factor-five (Hai tổng của các lũy thừa bậc năm)
Với $p = 5$, tích của các nhân tử có $i \neq 0$ là
$$ \frac{x^5 + y^5}{x + y} = x^4 - x^3y + x^2y^2 - xy^3 + y^4 . $$
Nó là chuẩn của $x + \zeta y$. Với $x = 2$, $y = 1$ nó là $11$, nên $2 + \zeta$ có chuẩn $11$, và $33 = 3 \cdot 11$ (@fig:cyfd-opening). Với $x = 3$, $y = 2$ nó là $55$, và $275 = 5 \cdot 55$. Ở đây nhân tử thứ nhất $5$ và chuẩn $55$ có ước chung $5$. Ta sẽ thấy điều này xảy ra khi và chỉ khi $5 \mid x + y$.
:::

## Lập luận của Lamé

Giả sử $x^p + y^p = z^p$ với các số nguyên $x, y, z$ đôi một nguyên tố cùng nhau và khác $0$. Lập luận của Lamé có ba bước.

1. Các nhân tử $x + \zeta^i y$ đôi một nguyên tố cùng nhau, hoặc chúng có một ước chung đã biết.
2. Tích của chúng là lũy thừa bậc $p$, cụ thể là $z^p$. Vậy mỗi nhân tử là một lũy thừa bậc $p$, sai khác ước chung đó.
3. Một phương trình $x + \zeta y = \alpha^p$ trong $\mathbb{Z}[\zeta]$ dẫn tới một mâu thuẫn.

Với số mũ $2$, cùng kế hoạch này dùng được, và đó là một phép thử tốt cho phương pháp.

::: example ex:cyfd-pythagoras (Kế hoạch với các bình phương)
Cho $x^2 + y^2 = z^2$ với $x$ và $y$ nguyên tố cùng nhau và $z$ lẻ. Khi đó $(x + iy)(x - iy) = z^2$ trong $\mathbb{Z}[i]$. Một ước nguyên tố chung của hai nhân tử chia hết $2x$ và $2y$, nên nó chia hết $2$. Nó cũng chia hết $z$, mà $z$ lẻ, nên không có ước nào như vậy. Vành $\mathbb{Z}[i]$ có tính phân tích duy nhất, nên $x + iy = u(a + bi)^2$ với một đơn vị $u$. Các đơn vị là $\pm1$ và $\pm i$, và $-1 = i^2$ có thể đưa vào bình phương. Với $u = 1$ ta được
$$ x = a^2 - b^2 , \quad y = 2ab , \quad z = \pm(a^2 + b^2) , $$
và với $u = i$ thì vai trò của $x$ và $y$ đổi cho nhau, kèm một dấu. Mọi bộ ba Pythagore có các số nguyên tố cùng nhau có một trong hai dạng này.
:::

Ví dụ này dùng hai sự kiện về $\mathbb{Z}[i]$. Vành có tính phân tích duy nhất, và ta biết các đơn vị của nó. Ta cần cả hai sự kiện vì kết luận đúng của bước 2 không phải là “mỗi nhân tử là một bình phương”. Kết luận đúng là “mỗi nhân tử là một đơn vị nhân một bình phương”.

## Những gì còn thiếu

*Phân tích duy nhất.* Bước 2 đúng trong một vành có tính phân tích duy nhất, sau khi sửa bằng các đơn vị. Trong Chương 3, ta đã thấy một vành mà ở đó nó sai (@sec:idfn-opening), và trong Mục 5 ta chứng minh rằng $\mathbb{Z}[\zeta_{23}]$ không có tính phân tích duy nhất. Vậy với $p = 23$, bước 2 không có chứng minh loại này. Cách chữa là @prop:idfn-product-power. Nếu các *iđêan* $(x + \zeta^i y)$ đôi một nguyên tố cùng nhau thì chúng là các lũy thừa bậc $p$ của các iđêan. Điều này đúng trong mọi vành các số nguyên. Muốn vậy, ta phải biết $\mathbb{Z}[\zeta]$ là một vành các số nguyên, và đó là Mục 2.

*Từ các iđêan trở lại các số.* Nếu $(x + \zeta y) = \mathfrak{a}^p$ thì ta muốn $\mathfrak{a}$ là iđêan chính. Ta biết $\mathfrak{a}^p$ là iđêan chính, nên lớp của $\mathfrak{a}$ có cấp $1$ hoặc $p$ trong nhóm lớp iđêan. Một số nguyên tố $p$ được gọi là chính quy nếu cấp $p$ không xuất hiện. Đây là chủ đề của Mục 5.

*Các đơn vị.* Nếu $\mathfrak{a} = (\alpha)$ thì $x + \zeta y = \varepsilon\alpha^p$ với một đơn vị $\varepsilon$ của $\mathbb{Z}[\zeta]$. Với $p \geq 5$, vành này có vô hạn đơn vị. Với $p = 5$, các lũy thừa của $1 + \zeta$ là các đơn vị khác nhau, như ta sẽ thấy trong Mục 4. Vậy không thể lập một danh sách các đơn vị, nhưng Kummer tìm ra một tính chất của mọi đơn vị là đủ dùng.

*Mâu thuẫn cuối cùng.* Bước 3 là một phép tính modulo $p$ trong $\mathbb{Z}[\zeta]$. Nó dùng được nếu $p$ không chia hết $xyz$. Đây là trường hợp thứ nhất của định lý. Nếu $p$ chia hết một trong ba số thì các nhân tử có ước chung $1 - \zeta$, và ta cần một phép xuống thang. Với $p = 3$, ta làm việc này trong Mục 7. Với $p$ chính quy tổng quát, đó là trường hợp thứ hai của Kummer, và Mục 8 cho một phác thảo.

::: remark rem:cyfd-what-fails
Việc tính phân tích duy nhất không còn không nói rằng định lý Fermat sai với số mũ $23$. Nó chỉ nói rằng chứng minh này không tồn tại ở dạng này. Thật ra $23$ là một số nguyên tố chính quy, và chứng minh với các iđêan dùng được cho nó.
:::

Ba chỗ hổng có bản chất khác nhau. Năm 1847, người ta chưa biết các vành số nguyên, nhưng Kummer đã chứng minh rằng các nhân tử lý tưởng mà ông gán cho các số của $\mathbb{Z}[\zeta]$ là duy nhất [@kummer1847]. Chỗ hổng về nhóm lớp không thể lấp được với mọi $p$. Chỗ hổng về các đơn vị được lấp bằng một bổ đề ngắn. Phần ghi chú ở cuối chương kể những gì đã xảy ra ở Paris và Breslau từ tháng 3 đến tháng 5 năm 1847.

::: check chk:cyfd-opening
1. Viết $x^3 + y^3$ thành tích của ba nhân tử trong $\mathbb{Z}[\zeta_3]$, và kiểm tra công thức với $x = 2$, $y = 1$.
2. Chứng minh của @eq:cyfd-factor dùng việc $p$ lẻ ở đâu? Cho công thức của $x^p - y^p$.
3. Trong $\mathbb{Z}$ ta có $(-4) \cdot (-9) = 6^2$, và $-4$ và $-9$ nguyên tố cùng nhau. Vì sao $-4$ không phải một bình phương, và kết luận đúng là gì?
:::
