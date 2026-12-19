---
title: Định lý Hartogs và các aleph
source: content/F3-set-theory/06-cardinals/02-crd-hartogs.md
source_hash: "90b7a23c"
translator: agent
reviewed_by: ""
---

Có tồn tại một số thứ tự không đếm được không? Định lý Cantor cho một tập không đếm được, $\mathcal{P}(\omega)$, nhưng không cho thứ tự tốt nào trên nó. Mục này dựng, với mỗi tập $A$, một số thứ tự không đơn ánh vào $A$. Chứng minh dùng tiên đề thay thế, và không dùng tiên đề chọn. Nhờ nó ta liệt kê các bản số vô hạn theo thứ tự, thành các aleph.

## Số Hartogs

::: definition def:crd-hartogs (Số Hartogs)
**Số Hartogs** $h(A)$ của một tập $A$ là số thứ tự nhỏ nhất không đơn ánh vào $A$.
:::

::: lean def:crd-hartogs
:::

Định nghĩa có nghĩa một khi ta biết rằng một số thứ tự như thế tồn tại. Với một tập hữu hạn $A$ có $n$ phần tử, $h(A) = n + 1$. Với $A = \omega$, $h(A)$ là số thứ tự không đếm được nhỏ nhất.

::: theorem thm:crd-hartogs (Định lý Hartogs)
Với mỗi tập $A$ có một số thứ tự không đơn ánh vào $A$. Số Hartogs $h(A)$ là tập các số thứ tự đơn ánh vào $A$, và nó là một bản số. Chứng minh không dùng tiên đề chọn.
:::

::: proof
Gọi $W$ là tập các cặp $(B, R)$ sao cho $B \subseteq A$ và $R \subseteq B \times B$ là một thứ tự tốt trên $B$. Nó là một tập, theo tiên đề tách từ $\mathcal{P}(A) \times \mathcal{P}(A \times A)$. Mỗi cặp trong $W$ có một kiểu thứ tự, theo @thm:wo-ordinal-type, và tiên đề thay thế cho tập

$$
H = \{\operatorname{type}(B, R) : (B, R) \in W\}.
$$

Một số thứ tự $\alpha$ nằm trong $H$ khi và chỉ khi nó đơn ánh vào $A$. Nếu $f \colon \alpha \to A$ là đơn ánh, thì ảnh $B = f[\alpha]$ với thứ tự được $f$ chuyển sang là một tập con được sắp thứ tự tốt có kiểu $\alpha$. Ngược lại, nếu $\alpha$ là kiểu của $(B, R)$, thì đẳng cấu từ $\alpha$ lên $B$ là một đơn ánh vào $A$.

$H$ là một tập các số thứ tự, và nó đóng xuống dưới: nếu $\beta < \alpha$ và $\alpha$ đơn ánh vào $A$, thì $\beta \subseteq \alpha$ cũng vậy. Vậy $H$ là một tập bắc cầu các số thứ tự, tức là một số thứ tự (@def:wo-ordinal). Không số thứ tự nào là phần tử của chính nó, nên $H \notin H$, và $H$ không đơn ánh vào $A$. Mỗi số thứ tự dưới $H$ nằm trong $H$ và đơn ánh vào $A$. Vậy $H$ là số thứ tự nhỏ nhất không đơn ánh vào $A$, và $H = h(A)$.

Giả sử có một $\beta < h(A)$ cùng lực lượng với $h(A)$. Khi đó $h(A) \approx \beta$, và $\beta$ đơn ánh vào $A$, nên $h(A)$ sẽ đơn ánh vào $A$. Điều này sai, nên $h(A)$ là một số thứ tự đầu.
:::

::: lean thm:crd-hartogs
:::

@fig:crd-hartogs cho thấy ý tưởng. Các kiểu thứ tự của các tập con được sắp thứ tự tốt của $A$ lấp đầy một đoạn đầu của các số thứ tự, và $h(A)$ là số thứ tự đầu tiên vượt qua nó. Bước cần cẩn thận là tập $H$. Lớp mọi thứ tự tốt đơn ánh vào $A$ không phải là một tập, nhưng mỗi thứ tự như vậy đẳng cấu với một thứ tự tốt của một tập con của $A$, và chỉ có một tập những thứ tự như thế.

::: figure fig:crd-hartogs {fig=f3-crd-hartogs width=0.8}
Số Hartogs của một tập $A$. Mỗi tập con được sắp thứ tự tốt $W$ của $A$ có một kiểu thứ tự, và các kiểu thứ tự này tạo thành một đoạn đầu của các số thứ tự. Số Hartogs $h(A)$ là số thứ tự nhỏ nhất vượt qua tất cả chúng, nên nó không đơn ánh vào $A$.
:::

Nếu $A$ có một thứ tự tốt, thì $|A| < h(A)$, và không có bản số nào nằm ngặt giữa chúng. Nếu $|A| < \kappa$, thì $\kappa$ không đơn ánh vào $A$ theo @prop:crd-compare, nên $h(A) \le \kappa$. Do đó $h(\kappa)$ là bản số nhỏ nhất lớn hơn $\kappa$. Ta viết $\kappa^+ = h(\kappa)$, *bản số kế tiếp* của $\kappa$.

## Các aleph

Phép đệ quy siêu hạn của Chương 4, @thm:tfr-recursion, với ba trường hợp như trong @prop:tfr-three-cases, giờ cho các bản số vô hạn theo thứ tự.

::: definition def:crd-aleph (Aleph)
Bằng đệ quy trên số thứ tự $\alpha$, đặt

1. $\omega_0 = \omega$;
2. $\omega_{\alpha + 1} = \omega_\alpha^+ = h(\omega_\alpha)$;
3. $\omega_\lambda = \sup \{\omega_\alpha : \alpha < \lambda\}$ với một số thứ tự giới hạn $\lambda$.

Bản số $\omega_\alpha$ cũng được viết là $\aleph_\alpha$, và nó là **aleph** với chỉ số $\alpha$.
:::

::: lean def:crd-aleph
:::

Hai tên $\omega_\alpha$ và $\aleph_\alpha$ dành cho cùng một tập. Ta viết $\omega_\alpha$ khi dùng nó như một số thứ tự, ví dụ như miền xác định của một dãy, và $\aleph_\alpha$ khi dùng nó như một kích thước. @fig:crd-cardinal-line cho thấy ba số đầu tiên trên đường thẳng các số thứ tự.

::: figure fig:crd-cardinal-line {fig=f3-crd-cardinal-line width=1}
Các số thứ tự trên một đường thẳng, với các số thứ tự đầu $\omega$, $\omega_1$ và $\omega_2$ được đánh dấu. Giữa $\omega$ và $\omega_1$ là các số thứ tự vô hạn đếm được, như $\omega + 1$, $\omega \cdot 2$, $\omega^2$ và $\omega^\omega$. Giữa $\omega_1$ và $\omega_2$ là các số thứ tự có lực lượng $\aleph_1$.
:::

::: proposition prop:crd-alephs (Các aleph liệt kê các bản số vô hạn)
1. Mỗi $\omega_\alpha$ là một bản số vô hạn, và $\alpha < \beta$ kéo theo $\omega_\alpha < \omega_\beta$.
2. Ánh xạ $\alpha \mapsto \omega_\alpha$ là một hàm chuẩn tắc.
3. Mỗi bản số vô hạn là $\omega_\alpha$ với đúng một $\alpha$.
:::

::: proof
1. Bằng quy nạp trên $\alpha$, với ba trường hợp. Số thứ tự $\omega$ là một bản số vô hạn, và $h(\omega_\alpha)$ là một bản số lớn hơn $\omega_\alpha$ theo @thm:crd-hartogs. Với một giới hạn $\lambda$, cho $\beta < \omega_\lambda$, và giả sử $\beta \approx \omega_\lambda$. Khi đó $\beta < \omega_\alpha$ với một $\alpha < \lambda$ nào đó. Khi ấy $\omega_{\alpha + 1} \subseteq \omega_\lambda$ đơn ánh vào $\beta \subseteq \omega_\alpha$, trái với cách chọn $\omega_{\alpha + 1}$ là $h(\omega_\alpha)$. Vậy $\omega_\lambda$ là một bản số. Ánh xạ tăng ngặt vì $\omega_\alpha < \omega_{\alpha + 1}$, và tại các giới hạn ta lấy cận trên nhỏ nhất.

2. Nó tăng ngặt theo phần 1, và liên tục theo trường hợp 3 của định nghĩa. Đây là @def:tfr-normal.

3. Cho $\kappa$ là một bản số vô hạn. Một hàm số thứ tự tăng ngặt thỏa $\alpha \le \omega_\alpha$, bằng quy nạp, nên $\kappa \le \omega_\kappa$. Gọi $\alpha$ là số thứ tự nhỏ nhất với $\kappa \le \omega_\alpha$. Nếu $\alpha = 0$, thì $\kappa = \omega$. Nếu $\alpha = \gamma + 1$, thì $\omega_\gamma < \kappa$. Vậy $\kappa$ không đơn ánh vào $\omega_\gamma$, theo @prop:crd-compare, và $h(\omega_\gamma) \le \kappa$. Do đó $\kappa = \omega_\alpha$. Nếu $\alpha$ là một giới hạn, thì $\omega_\gamma < \kappa$ với mỗi $\gamma < \alpha$, nên $\omega_\alpha \le \kappa$, và một lần nữa $\kappa = \omega_\alpha$. Chỉ số là duy nhất, theo phần 1.
:::

::: lean prop:crd-alephs
:::

Phần 2 và định lý điểm bất động của Chương 4, @thm:tfr-fixed-point, cho một bản số $\kappa$ với $\aleph_\kappa = \kappa$. Bản số nhỏ nhất như thế là cận trên nhỏ nhất của $\omega$, $\omega_\omega$, $\omega_{\omega_\omega}$ và cứ thế. Một bản số như vậy có $\kappa$ bản số nhỏ hơn nằm dưới nó.

## Số thứ tự không đếm được đầu tiên

Số thứ tự $\omega_1 = h(\omega)$ là tập các số thứ tự đơn ánh vào $\omega$, tức là tập các số thứ tự đếm được. Nó là số thứ tự không đếm được nhỏ nhất. Mỗi số thứ tự đếm được, như $\omega^\omega$ hay $\varepsilon_0$ của Chương 5, nằm dưới nó. Chương 3 đã chứng tỏ rằng mỗi số thứ tự đếm được là kiểu của một tập con của $\mathbb{Q}$ (@thm:wo-countable-in-q). Vậy $\omega_1$ cũng là tập các kiểu thứ tự của các tập con được sắp thứ tự tốt của $\mathbb{Q}$.

Bản số $\aleph_1$ là bản số không đếm được nhỏ nhất. Tập $\mathbb{R}$ không đếm được, nên $\aleph_1 \le |\mathbb{R}|$ một khi $\mathbb{R}$ có một thứ tự tốt. Giả thuyết continuum của F1, @rem:card-continuum-hypothesis, nói rằng $|\mathbb{R}| = \aleph_1$. ZFC không chứng minh được phát biểu này lẫn phủ định của nó.

::: example ex:crd-omega-one-limit (Một dãy đếm được trong $\omega_1$ bị chặn)
Cho $\alpha_0, \alpha_1, \alpha_2, \dots$ là các số thứ tự đếm được. Cận trên nhỏ nhất của chúng là hợp $\bigcup_n \alpha_n$, một hợp đếm được các tập đếm được. Với một cách chọn song ánh $f_n \colon \omega \to \alpha_n$ cho mỗi $n$, nó đếm được, theo chứng minh của @prop:card-countable-union. Vậy cận trên nhỏ nhất là một số thứ tự đếm được, và nó nằm dưới $\omega_1$. Chương 8 gọi tính chất này của $\omega_1$ là tính chính quy.
:::

::: check chk:crd-hartogs
1. $h(\{a, b, c\})$ là gì? $h(\omega + 5)$ là gì?
2. Vì sao tập $H$ trong chứng minh của @thm:crd-hartogs là một số thứ tự?
3. $\omega_\omega$ có là một bản số kế tiếp không? Nó có là một số thứ tự giới hạn không?
:::
