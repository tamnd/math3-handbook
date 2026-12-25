---
title: Phạm trù abel
source: content/F6-category-theory/09-abelian-categories/04-abc-abelian.md
source_hash: "f9700579"
translator: agent
reviewed_by: ""
---

Mục này định nghĩa phạm trù abel: một phạm trù cộng tính có hạt nhân và đối hạt nhân, trong đó mọi đơn cấu là một hạt nhân và mọi toàn cấu là một đối hạt nhân. Khi đó mỗi cấu xạ phân tích qua đối ảnh và ảnh của nó, và định lý chính nói rằng ánh xạ giữa chúng là một đẳng cấu. Đây là định lý đẳng cấu thứ nhất không cần phần tử. Các nhóm abel tự do và các nhóm abel tôpô cho các phạm trù cộng tính không phải là abel.

## Định nghĩa

Trong $\mathsf{Ab}$, một đồng cấu đơn ánh $m \colon A \to B$ là hạt nhân của ánh xạ thương $B \to B / m(A)$, và một đồng cấu toàn ánh $e \colon A \to C$ là đối hạt nhân của phép nhúng hạt nhân của nó. Trong $\mathsf{Grp}$, phát biểu thứ nhất sai: phép nhúng của một nhóm con không chuẩn tắc là một đơn cấu, nhưng nó không là hạt nhân của bất kỳ đồng cấu nào.

::: definition def:abc-abelian (Phạm trù abel)
Một **phạm trù abel** là một phạm trù cộng tính $\mathcal{A}$ sao cho

1. mỗi cấu xạ của $\mathcal{A}$ có một hạt nhân và một đối hạt nhân,
2. mỗi đơn cấu của $\mathcal{A}$ là một hạt nhân của đối hạt nhân của nó, và
3. mỗi toàn cấu của $\mathcal{A}$ là một đối hạt nhân của hạt nhân của nó.
:::

::: lean def:abc-abelian
:::

Nếu một đơn cấu $m$ là một hạt nhân của một cấu xạ $g$ nào đó, thì nó là một hạt nhân của đối hạt nhân $c$ của nó. Thật vậy $g m = 0$, nên $g = v c$, và mỗi $h$ thỏa $c h = 0$ cũng thỏa $g h = v c h = 0$, nên $h$ phân tích qua $m$. Vậy điều kiện 2 nói rằng mỗi đơn cấu là một hạt nhân của một cấu xạ nào đó. Các điều kiện 2 và 3 đối ngẫu với nhau, và phạm trù đối của một phạm trù abel là abel (@def:cat-opposite).

Trong một phạm trù abel, một cấu xạ vừa là đơn cấu vừa là toàn cấu thì là một đẳng cấu. Cho $f \colon X \to Y$ là đơn cấu và toàn cấu. Đối hạt nhân $c \colon Y \to C$ của nó thỏa $c f = 0 = 0 f$, nên $c = 0$. Một đối hạt nhân là toàn cấu, và $1_C c = 0 = 0 c$, nên $1_C = 0$ và $C$ là một vật không, và $c$ là cấu xạ $Y \to 0$. Theo điều kiện 2, $f$ là một hạt nhân của $Y \to 0$. Cấu xạ đồng nhất $1_Y$ là một hạt nhân khác của $Y \to 0$, nên $f = 1_Y u$ với một đẳng cấu $u$, và $f$ là một đẳng cấu. Trong $\mathsf{Ring}$, phép nhúng $\mathbb{Z} \to \mathbb{Q}$ là đơn cấu và toàn cấu nhưng không là đẳng cấu, nhưng $\mathsf{Ring}$ không cộng tính.

## Đối ảnh và ảnh

Cho $\mathcal{A}$ là một phạm trù cộng tính có hạt nhân và đối hạt nhân, và cho $f \colon X \to Y$ có hạt nhân $k \colon \ker f \to X$ và đối hạt nhân $c \colon Y \to \operatorname{coker} f$. **Đối ảnh** của $f$ là đối hạt nhân $q \colon X \to \operatorname{coim} f$ của $k$. Ảnh của $f$ là hạt nhân $i \colon \operatorname{im} f \to Y$ của $c$. Vì $f k = 0$, có đúng một $f' \colon \operatorname{coim} f \to Y$ thỏa $f = f' q$. Khi đó $c f' q = c f = 0$, và $q$ là toàn cấu, nên $c f' = 0$. Vậy $f' = i \bar f$ với đúng một $\bar f \colon \operatorname{coim} f \to \operatorname{im} f$, và
$$ f = i \, \bar f \, q . $$
@fig:abc-coimage-image vẽ phép phân tích này, và một ánh xạ giữa các nhóm cyclic hữu hạn.

::: figure fig:abc-coimage-image {fig=f6-abc-coimage-image width=0.95}
Mỗi cấu xạ phân tích qua đối ảnh và ảnh của nó, và trong một phạm trù abel, ánh xạ giữa chúng là một đẳng cấu. Bên trái: với $f \colon A \to B$, đối ảnh là đối hạt nhân của hạt nhân $\ker f \to A$, và ảnh là hạt nhân của đối hạt nhân $B \to \operatorname{coker} f$. Ánh xạ nét đứt $\bar f \colon \operatorname{coim} f \to \operatorname{im} f$ là ánh xạ duy nhất làm biểu đồ giao hoán. Bên phải: ánh xạ $f \colon \mathbb{Z}/12 \to \mathbb{Z}/8$ với $f(x) = 2x$. Hạt nhân $\langle 4 \rangle = \{0, 4, 8\}$ của nó có $3$ phần tử, đối ảnh và ảnh $\langle 2 \rangle = \{0, 2, 4, 6\}$ của nó mỗi cái có $4$ phần tử, và đối hạt nhân của nó có $2$. Chương trình kiểm tra rằng $f$ xác định tốt, liệt kê bốn nhóm, và kiểm tra rằng $\bar f$ gửi $4$ lớp kề của $\langle 4 \rangle$ tới $4$ phần tử của $\langle 2 \rangle$ một đối một.
:::

::: theorem thm:abc-coimage-image (Đối ảnh và ảnh)
Cho $\mathcal{A}$ là một phạm trù cộng tính trong đó mỗi cấu xạ có một hạt nhân và một đối hạt nhân. Khi đó $\mathcal{A}$ là abel khi và chỉ khi ánh xạ $\bar f \colon \operatorname{coim} f \to \operatorname{im} f$ là một đẳng cấu với mỗi cấu xạ $f$.
:::

::: proof
Cho $\mathcal{A}$ là abel, và dùng các ký hiệu ở trên. Trước hết ta chứng minh rằng $f' = i \bar f$ là đơn cấu. Theo @prop:abc-mono-kernel, chỉ cần chứng minh rằng mỗi $g \colon W \to \operatorname{coim} f$ thỏa $f' g = 0$ đều bằng $0$. Cho $e \colon \operatorname{coim} f \to E$ là một đối hạt nhân của $g$. Vì $f' g = 0$, ta có $f' = h e$ với một $h \colon E \to Y$ nào đó. Hợp thành $e q$ là toàn cấu, nên theo điều kiện 3 nó là một đối hạt nhân của hạt nhân $m \colon M \to X$ của nó. Bây giờ $f m = h e q m = 0$, nên $m = k u$ với một $u$ nào đó, và $q m = q k u = 0$. Vậy $q$ phân tích qua đối hạt nhân $e q$ của $m$: $q = v e q$ với một $v \colon E \to \operatorname{coim} f$ nào đó. Vì $q$ là toàn cấu, $v e = 1$. Khi đó $e v e = e$, và $e$ là toàn cấu, nên $e v = 1$. Vậy $e$ là một đẳng cấu, và $e g = 0$ cho $g = 0$.

Lập luận đối ngẫu cho thấy $\bar f q$ là toàn cấu. Vì $i \bar f$ là đơn cấu, $\bar f$ là đơn cấu, và vì $\bar f q$ là toàn cấu, $\bar f$ là toàn cấu. Theo nhận xét sau @def:abc-abelian, $\bar f$ là một đẳng cấu.

Ngược lại, giả sử mỗi $\bar f$ là một đẳng cấu, và cho $m \colon X \to Y$ là đơn cấu. Theo @prop:abc-mono-kernel, hạt nhân của nó là $0 \to X$. Cấu xạ đồng nhất $1_X$ là một đối hạt nhân của $0 \to X$, nên ta có thể lấy $q = 1_X$. Khi đó $m = i \bar m$ với $\bar m$ là một đẳng cấu. Vì $i$ là một hạt nhân của đối hạt nhân $c$ của $m$, nên $m = i \bar m$ cũng vậy. Vậy điều kiện 2 đúng, và điều kiện 3 là đối ngẫu.
:::

::: lean thm:abc-coimage-image
:::

Sau đây là ba ví dụ.

1. *Môđun.* Phạm trù $\mathsf{Mod}_R$ là abel, và $\mathsf{Ab}$ và $\mathsf{Vect}_K$ cũng vậy. Đối ảnh của $f$ là $M / \ker f$, ảnh là môđun con $f(M)$, và $\bar f$ là đẳng cấu của định lý đẳng cấu thứ nhất (@thm:modh-isomorphism-theorems). @exr:abc-prove-coimage kiểm tra các phép đồng nhất này.
2. *Nhóm abel hữu hạn.* Các nhóm abel hữu hạn tạo thành một phạm trù abel. Hạt nhân và đối hạt nhân trong $\mathsf{Ab}$ của các ánh xạ giữa các nhóm hữu hạn là hữu hạn, nên phạm trù con đầy có các hạt nhân và các đối hạt nhân của $\mathsf{Ab}$, và các ánh xạ $\bar f$ là các ánh xạ của $\mathsf{Ab}$. Các nhóm abel hữu hạn sinh và các không gian vectơ hữu hạn chiều tạo thành các phạm trù abel theo cùng cách đó.
3. *Phạm trù hàm tử.* Theo @prop:abc-functor-category dưới đây, các hàm tử từ một phạm trù nhỏ vào một phạm trù abel tạo thành một phạm trù abel.

## Các phạm trù cộng tính không phải là abel

Một phạm trù cộng tính có hạt nhân và đối hạt nhân vẫn có thể không phải là abel. @fig:abc-not-abelian cho thấy lý do trong các nhóm abel tự do hạng hữu hạn.

::: figure fig:abc-not-abelian {fig=f6-abc-not-abelian width=0.9}
Phép nhân với $2$ trên $\mathbb{Z}$ là một đơn cấu và một toàn cấu trong phạm trù các nhóm abel tự do hạng hữu hạn, nhưng nó không phải là một đẳng cấu. Bên trái: ánh xạ $2 \colon \mathbb{Z} \to \mathbb{Z}$ có hạt nhân $0$. Đối hạt nhân của nó trong $\mathsf{Ab}$ là $\mathbb{Z}/2$, không tự do, và đối hạt nhân của nó giữa các nhóm tự do là $0$. Bên phải: nếu $g, h \colon \mathbb{Z} \to \mathbb{Z}^n$ thỏa $g \circ 2 = h \circ 2$, thì $2(g(1) - h(1)) = 0$ trong $\mathbb{Z}^n$, nên $g = h$. Chương trình kiểm tra các phép thử đơn cấu và toàn cấu trên mọi ánh xạ giữa $\mathbb{Z}$ và $\mathbb{Z}^2$ có các phần tử từ $-3$ đến $3$. Nó kiểm tra rằng mỗi ánh xạ $q$ như vậy thỏa $q \circ 2 = 0$ đều bằng $0$, và rằng $2k$ chẵn với mỗi số nguyên $k$, nên $2k = 1$ không có nghiệm.
:::

::: proposition prop:abc-free-not-abelian (Các nhóm abel tự do không tạo thành một phạm trù abel)
Phạm trù con đầy $\mathcal{F}$ của $\mathsf{Ab}$ gồm các nhóm abel tự do hạng hữu hạn là cộng tính và có hạt nhân và đối hạt nhân, nhưng nó không phải là abel.
:::

::: proof
Phạm trù $\mathcal{F}$ chứa $0$ và đóng với tổng trực tiếp, nên nó cộng tính. Cho $f \colon \mathbb{Z}^k \to \mathbb{Z}^n$. Hạt nhân của nó trong $\mathsf{Ab}$ là một nhóm con của $\mathbb{Z}^k$, nên nó tự do hạng hữu hạn (@thm:snf-submodule-free). Nó nằm trong $\mathcal{F}$, nên nó là một hạt nhân trong $\mathcal{F}$. Với đối hạt nhân, cho $S$ là tập các $y \in \mathbb{Z}^n$ thỏa $a y \in \operatorname{im} f$ với một số nguyên $a \ne 0$ nào đó. Khi đó $S$ là một nhóm con, và $\mathbb{Z}^n / S$ không có xoắn, nên nó tự do (@cor:snf-torsion-free). Cho $h \colon \mathbb{Z}^n \to F$ với $F$ tự do và $h f = 0$. Với $y \in S$ thỏa $a y \in \operatorname{im} f$, ta có $a h(y) = 0$, nên $h(y) = 0$ vì $F$ không có xoắn. Vậy $h$ triệt tiêu trên $S$ và phân tích qua $\mathbb{Z}^n \to \mathbb{Z}^n / S$ theo đúng một cách. Vậy ánh xạ này là một đối hạt nhân của $f$ trong $\mathcal{F}$.

Bây giờ cho $f = 2 \colon \mathbb{Z} \to \mathbb{Z}$. Hạt nhân của nó là $0$, nên $f$ là đơn cấu theo @prop:abc-mono-kernel. Ở đây $S = \mathbb{Z}$, nên đối hạt nhân của nó trong $\mathcal{F}$ là $\mathbb{Z} \to 0$, và $f$ là toàn cấu theo phát biểu đối ngẫu. Nhưng $f$ không phải là một đẳng cấu, vì $1 \notin 2 \mathbb{Z}$. Theo nhận xét sau @def:abc-abelian, $\mathcal{F}$ không phải là abel.
:::

::: lean prop:abc-free-not-abelian
:::

Theo ngôn ngữ của @thm:abc-coimage-image, ánh xạ $2$ có đối ảnh $\mathbb{Z} / 0 = \mathbb{Z}$ và ảnh $\ker(\mathbb{Z} \to 0) = \mathbb{Z}$, và $\bar f = 2$ không phải là một đẳng cấu. Hai phạm trù nữa thất bại theo những cách khác.

1. *Nhóm abel tôpô.* Chúng tạo thành một phạm trù cộng tính có hạt nhân và đối hạt nhân. Ánh xạ đồng nhất của $\mathbb{R}$, từ tôpô rời rạc sang tôpô thông thường, là liên tục, đơn cấu và toàn cấu. Đối ảnh của nó là $\mathbb{R}$ với tôpô rời rạc và ảnh của nó là $\mathbb{R}$ với tôpô thông thường, và $\bar f$ không phải là một phép đồng phôi.
2. *Nhóm và tập có điểm gốc.* $\mathsf{Grp}$ và $\mathsf{Set}_\ast$ có vật không, hạt nhân và đối hạt nhân, nhưng chúng không cộng tính. Trong $\mathsf{Grp}$, một nhóm con không chuẩn tắc là một đơn cấu nhưng không là một hạt nhân.

## Phạm trù hàm tử

::: proposition prop:abc-functor-category (Các phạm trù hàm tử là abel)
Cho $\mathcal{C}$ là một phạm trù nhỏ và $\mathcal{A}$ là một phạm trù abel. Khi đó [[functor-category|phạm trù hàm tử]] $[\mathcal{C}, \mathcal{A}]$ là abel. Các tổng, vật không, song tích, hạt nhân và đối hạt nhân của nó được tính tại từng vật $X$ của $\mathcal{C}$, và một phép biến đổi tự nhiên $\alpha$ là đơn cấu, toàn cấu hay đẳng cấu khi và chỉ khi mỗi $\alpha_X$ là như vậy.
:::

::: proof
Với các phép biến đổi tự nhiên $\alpha, \beta \colon F \Rightarrow G$, họ $(\alpha_X + \beta_X)_X$ là tự nhiên, vì $G(g) \circ (\alpha_X + \beta_X) = (\alpha_{X'} + \beta_{X'}) \circ F(g)$ theo tính song tuyến tính. Vậy $[\mathcal{C}, \mathcal{A}]$ là tiền cộng tính. Song tích, hạt nhân và đối hạt nhân là các giới hạn và đối giới hạn hữu hạn, và theo @thm:lim-pointwise và đối ngẫu của nó, chúng tồn tại trong $[\mathcal{C}, \mathcal{A}]$ và được tính tại từng $X$. Hàm tử hằng $0$ là một vật không. Một phép biến đổi $\alpha$ là đơn cấu khi và chỉ khi hạt nhân của nó là $0$ (@prop:abc-mono-kernel), tức là khi mỗi $\ker \alpha_X$ là $0$, tức là khi mỗi $\alpha_X$ là đơn cấu. Nếu $\alpha$ là đơn cấu, thì mỗi $\alpha_X$ là một hạt nhân của đối hạt nhân của nó, nên $\alpha$ là một hạt nhân của đối hạt nhân của nó, vì cả hai đều được tính tại từng $X$. Với các toàn cấu, lập luận là đối ngẫu. Một phép biến đổi có mỗi $\alpha_X$ là đẳng cấu thì là một đẳng cấu, với nghịch đảo $(\alpha_X^{-1})_X$.
:::

::: lean prop:abc-functor-category
:::

Sau đây là ba ví dụ.

1. *Biểu diễn.* Với một nhóm $G$ và một trường $K$, các hàm tử $\mathsf{B}G \to \mathsf{Vect}_K$ là các biểu diễn của $G$ trên các không gian vectơ, và chúng tạo thành một phạm trù abel. Hạt nhân của một ánh xạ giữa các biểu diễn là hạt nhân của ánh xạ tuyến tính, với tác động của $G$ được thu hẹp.
2. *Dãy các ánh xạ.* Với tập sắp thứ tự bộ phận $\{0 < 1 < 2\}$, các hàm tử vào $\mathsf{Ab}$ là các biểu đồ $A_0 \to A_1 \to A_2$ gồm các nhóm abel. Một cấu xạ là một cái thang giao hoán gồm ba ánh xạ, và hạt nhân của nó là biểu đồ của ba hạt nhân.
3. *Tiền bó.* Với một không gian $T$, các [[presheaf|tiền bó]] nhóm abel trên $T$ là các hàm tử từ phạm trù đối của tập sắp thứ tự bộ phận các tập mở vào $\mathsf{Ab}$, và chúng tạo thành một phạm trù abel. Chương 12 chứng minh rằng các bó cũng tạo thành một phạm trù abel, nhưng đối hạt nhân của chúng không được tính tại từng tập mở.

::: check chk:abc-abelian
1. Với $f \colon \mathbb{Z}/12 \to \mathbb{Z}/8$, $f(x) = 2x$, viết $\bar f$ như một ánh xạ trên các lớp kề.
2. Trong $\mathsf{Ab}$, phép nhúng $\mathbb{Z} \to \mathbb{Q}$ có là một toàn cấu không? Tìm đối ảnh, ảnh và đối hạt nhân của nó.
3. Trong phạm trù các nhóm abel tự do hạng hữu hạn, tìm đối hạt nhân của $\left(\begin{smallmatrix} 2 \\ 4 \end{smallmatrix}\right) \colon \mathbb{Z} \to \mathbb{Z}^2$.
:::
