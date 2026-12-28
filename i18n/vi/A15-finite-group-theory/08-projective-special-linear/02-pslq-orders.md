---
title: "Trường hữu hạn và cấp của các nhóm"
source: content/A15-finite-group-theory/08-projective-special-linear/02-pslq-orders.md
source_hash: "d234aaf2"
translator: agent
reviewed_by: ""
---

Ta tập hợp những điều cần biết về các trường hữu hạn, định nghĩa các nhóm và đếm số phần tử của chúng.

## Trường hữu hạn

Cho $K$ là một [[finite-field|trường hữu hạn]] có $q$ phần tử. Các phần tử khác 0 của nó tạo thành một nhóm cyclic $K^\times$ cấp $q - 1$ (@prop:fab-field-cyclic). Vậy $a^{q-1} = 1$ với $a \ne 0$, và $a^q = a$ với mọi $a \in K$.

::: proposition prop:pslq-finite-field (Trường hữu hạn và các tự đẳng cấu của chúng) {lean="none: Mathlib có FiniteField.algEquivOfCardEq và tự đẳng cấu Frobenius, và liên kết chưa được tạo"}
1. Một trường hữu hạn có $q = p^f$ phần tử với một số nguyên tố $p$ và một số nguyên $f \ge 1$. Với mỗi $q$ như thế, có một trường có $q$ phần tử, và hai trường bất kỳ như thế đều đẳng cấu.
2. Các tự đẳng cấu của một trường có $q = p^f$ phần tử tạo thành một nhóm cyclic cấp $f$. Nhóm này được sinh bởi [[frobenius-automorphism|tự đẳng cấu Frobenius]] $\varphi \colon x \mapsto x^p$.
:::

::: proof
Với phần 1, đặc số của một trường hữu hạn $K$ là một số nguyên tố $p$ theo @thm:idom-characteristic. Vậy $K$ là một không gian vectơ trên $\mathbb{F}_p$ có số chiều hữu hạn $f$, và nó có $p^f$ phần tử. Theo @cor:irrt-exists, có một đa thức bất khả quy $m$ bậc $f$ trên $\mathbb{F}_p$, và $\mathbb{F}_p[x]/(m)$ là một trường có $p^f$ phần tử.

Cho $K$ và $L$ là các trường có $q$ phần tử. Cho $\theta$ sinh ra nhóm $K^\times$, và cho $m$ là đa thức có bậc nhỏ nhất trên $\mathbb{F}_p$ với hệ số đầu bằng 1 và $m(\theta) = 0$. Các phần tử $h(\theta)$ với $h \in \mathbb{F}_p[x]$ gồm cả 0 và mọi lũy thừa của $\theta$, nên chúng là toàn bộ $K$. Do đó $K \cong \mathbb{F}_p[x]/(m)$ và $\deg m = f$. Vì $\theta$ là một nghiệm của $x^q - x$, đa thức $m$ chia hết $x^q - x$. Trong $L$, cả $q$ phần tử đều là nghiệm của $x^q - x$, nên trên $L$ đa thức này là một tích của $q$ nhân tử tuyến tính khác nhau. Vậy $m$ có một nghiệm $\eta$ trong $L$. Ánh xạ $h(\theta) \mapsto h(\eta)$ xác định tốt, vì $h(\theta) = 0$ có nghĩa là $m$ chia hết $h$. Nó là một đồng cấu trường, nên nó là đơn ánh, và vì $|K| = |L|$ nên nó là một đẳng cấu.

Với phần 2, $\varphi$ là một đồng cấu theo @prop:idom-frobenius-hom. Nó là đơn ánh, và do đó là một tự đẳng cấu của trường hữu hạn. Nếu $\varphi^j = 1$ với $j \ge 1$, thì cả $p^f$ phần tử đều là nghiệm của $x^{p^j} - x$. Vậy $j \ge f$, và $\varphi$ có cấp $f$. Bây giờ cho $\alpha$ là một tự đẳng cấu bất kỳ. Nó giữ cố định mỗi phần tử của $\mathbb{F}_p$, nên $\alpha(\theta)$ xác định nó, và $\alpha(\theta)$ là một nghiệm của $m$. Đa thức $m$ có nhiều nhất $f$ nghiệm. Vậy có nhiều nhất $f$ tự đẳng cấu, và chúng là các lũy thừa của $\varphi$.
:::

Nhờ phần 1, ta viết $\mathbb{F}_q$ cho trường có $q$ phần tử.

::: example ex:pslq-nine (Trường có chín phần tử)
Trong $\mathbb{F}_3$, số $-1 = 2$ không phải là một bình phương. Vậy $x^2 + 1$ bất khả quy, và $\mathbb{F}_9 = \{r + si : r, s \in \mathbb{F}_3\}$ với $i^2 = -1$. Các lũy thừa của $1 + i$ là $1 + i,\ 2i,\ 1 + 2i,\ 2,\ 2 + 2i,\ i,\ 2 + i,\ 1$. Vậy $1 + i$ sinh ra $\mathbb{F}_9^\times$. Bốn bình phương khác 0 là $1, 2, i, 2i$. Tự đẳng cấu duy nhất khác phép đồng nhất là $\varphi(r + si) = (r + si)^3 = r - si$, vì $i^3 = -i$.
:::

## Các nhóm

Cố định $n \ge 2$ và $V = \mathbb{F}_q^n$, với cơ sở chính tắc $e_1, \dots, e_n$. Ta viết $\mathrm{GL}_n(q)$ cho [[general-linear-group|nhóm tuyến tính tổng quát]] $\mathrm{GL}_n(\mathbb{F}_q)$. Một *điểm* là một không gian con của $V$ có số chiều 1, và $X$ là tập tất cả các điểm, tức là [[projective-space|không gian xạ ảnh]] của $V$. Số điểm là $(q^n - 1)/(q - 1)$. Nhóm $\mathrm{GL}_n(q)$ tác động lên $X$.

::: definition def:pslq-groups (Nhóm tuyến tính đặc biệt và nhóm tuyến tính đặc biệt xạ ảnh) {lean="none: Mathlib có cả hai nhóm, và liên kết chưa được tạo"}
**Nhóm tuyến tính đặc biệt** $\mathrm{SL}_n(q)$ là nhóm các ma trận $n \times n$ có định thức 1 trên $\mathbb{F}_q$. Cho $Z$ là nhóm các ma trận vô hướng $\lambda 1$ với $\lambda \in \mathbb{F}_q^\times$. Khi đó [[projective-linear-group|nhóm tuyến tính xạ ảnh]] là $\mathrm{PGL}_n(q) = \mathrm{GL}_n(q)/Z$, và **nhóm tuyến tính đặc biệt xạ ảnh** là $\mathrm{PSL}_n(q) = \mathrm{SL}_n(q)/(\mathrm{SL}_n(q) \cap Z)$.
:::

Phép bao hàm của $\mathrm{SL}_n(q)$ trong $\mathrm{GL}_n(q)$ làm cho $\mathrm{PSL}_n(q)$ trở thành một nhóm con chuẩn tắc của $\mathrm{PGL}_n(q)$. Ta luôn xem nó ở vị trí này.

::: lemma lem:pslq-points (Ma trận vô hướng và các điểm) {lean="none: không có trong Mathlib ở dạng này"}
1. Một ma trận $g \in \mathrm{GL}_n(q)$ giữ cố định mỗi điểm của $X$ khi và chỉ khi $g \in Z$.
2. Một ma trận giao hoán với mỗi phần tử của $\mathrm{SL}_n(q)$ là một ma trận vô hướng. Vậy tâm của $\mathrm{SL}_n(q)$ là $\mathrm{SL}_n(q) \cap Z$, và tâm của $\mathrm{GL}_n(q)$ là $Z$.
3. $\mathrm{SL}_n(q)$ là 2-bắc cầu trên $X$.
:::

::: proof
Với phần 1, cho $g$ giữ cố định mọi điểm. Khi đó $ge_i = \lambda_ie_i$ với mỗi $i$, và $g(e_1 + \cdots + e_n) = \lambda(e_1 + \cdots + e_n)$. Vậy $\lambda_i = \lambda$ với mọi $i$. Chiều ngược lại là rõ ràng.

Với phần 2, cho $E_{ij}$ là ma trận có phần tử 1 ở vị trí $(i, j)$ và 0 ở mọi vị trí khác. Nếu $i \ne j$, thì $1 + E_{ij}$ có định thức 1. Vậy $g$ giao hoán với $E_{ij}$. Cột $j$ của $gE_{ij}$ là cột $i$ của $g$, và cột $j$ của $E_{ij}g$ là $g_{jj}e_i$. Vậy $g_{ii} = g_{jj}$, và $g_{ki} = 0$ với $k \ne i$.

Với phần 3, cho $\langle a \rangle \ne \langle b \rangle$ là hai điểm, và mở rộng $a, b$ thành một cơ sở của $V$. Ma trận có các cột này có định thức $c \ne 0$. Thay $b$ bằng $c^{-1}b$. Ma trận mới có định thức 1, và nó gửi $\langle e_1 \rangle$ tới $\langle a \rangle$ và $\langle e_2 \rangle$ tới $\langle b \rangle$.
:::

Theo phần 1, các nhóm $\mathrm{PGL}_n(q)$ và $\mathrm{PSL}_n(q)$ tác động trung thành lên $X$. Vậy ta có thể xem các phần tử của chúng như những hoán vị của $X$.

::: theorem thm:pslq-orders (Cấp của các nhóm) {lean="none: Mathlib có Matrix.card_GL_field, và liên kết chưa được tạo"}
Cho $n \ge 2$ và $d = \gcd(n, q - 1)$. Khi đó
$$
|\mathrm{GL}_n(q)| = \prod_{i=0}^{n-1}(q^n - q^i), \qquad |\mathrm{SL}_n(q)| = |\mathrm{PGL}_n(q)| = q^{n(n-1)/2}\prod_{i=2}^{n}(q^i - 1), \qquad |\mathrm{PSL}_n(q)| = \frac{|\mathrm{SL}_n(q)|}{d} .
$$ {#eq:pslq-orders}
:::

::: proof
Các cột của một ma trận khả nghịch là một cơ sở của $V$. Cột thứ nhất là một vectơ khác không. Nếu đã chọn $i$ cột, chúng sinh ra một không gian con có $q^i$ phần tử, và cột tiếp theo là một vectơ bất kỳ nằm ngoài không gian con ấy. Điều này cho công thức thứ nhất. (Với $q$ là số nguyên tố, đó là @prop:syl-gl-order.)

Định thức là một đồng cấu từ $\mathrm{GL}_n(q)$ lên toàn bộ $\mathbb{F}_q^\times$ với hạt nhân $\mathrm{SL}_n(q)$, và $|Z| = q - 1$. Vậy cả $\mathrm{SL}_n(q)$ và $\mathrm{PGL}_n(q)$ đều có $|\mathrm{GL}_n(q)|/(q - 1)$ phần tử. Trong $\prod (q^n - q^i)$, ta đặt $q^i$ ra ngoài ở mỗi nhân tử, và nhân tử $q - 1$ được giản ước.

Một ma trận vô hướng $\lambda 1$ có định thức $\lambda^n$. Trong nhóm cyclic $\mathbb{F}_q^\times$ cấp $q - 1$, phương trình $\lambda^n = 1$ có $d$ nghiệm. Vậy $|\mathrm{SL}_n(q) \cap Z| = d$.
:::

@fig:pslq-orders minh họa phép đếm cho nhóm có 168 phần tử.

::: figure fig:pslq-orders {fig=a15-pslq-orders width=0.95}
Không gian $\mathbb{F}_2^3$ vẽ thành các đỉnh của một hình lập phương, và các cột của một ma trận trong $\mathrm{GL}_3(2)$ được chọn lần lượt. Các chấm đặc là những vectơ còn được phép chọn, các chấm rỗng là không gian con sinh bởi các cột trước đó. Số lựa chọn là 7, 6 và 4.
:::

Với $n = 2$, công thức là $|\mathrm{PSL}_2(q)| = q(q^2 - 1)/d$, trong đó $d = 1$ với $q$ chẵn và $d = 2$ với $q$ lẻ.

::: example ex:pslq-small-orders (Các cấp nhỏ)
| $q$ | 2 | 3 | 4 | 5 | 7 | 8 | 9 | 11 | 13 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cấp của $\mathrm{PSL}_2(q)$ | 6 | 12 | 60 | 60 | 168 | 504 | 360 | 660 | 1092 |

Với $n = 3$, các cấp đầu tiên là $168$, $5616$ và $20160$, ứng với $q = 2, 3, 4$. Với $q = 4$, ta có $d = 3$, và $\mathrm{SL}_3(4)$ có $60480$ phần tử. Hai nhóm $\mathrm{PSL}_4(2)$ và $\mathrm{PSL}_3(4)$ đều có $20160$ phần tử. Mục 8.6 trở lại với con số này. Một chương trình của chương này tính cấp của các nhóm hoán vị trên $X$ cho cả 47 cặp $(n, q)$ có $|\mathrm{PSL}_n(q)| \le 10^6$. Kết quả khớp với công thức.
:::

## Tọa độ trên đường thẳng xạ ảnh

Với $n = 2$, ta dùng cách gọi tên của Mục 1.7: điểm $x \in \mathbb{F}_q$ là đường thẳng của $(x, 1)$, và $\infty$ là đường thẳng của $(1, 0)$. Một ma trận tác động bằng $x \mapsto (ax + b)/(cx + d)$. Nếu ta nhân ma trận với $\lambda$, thì định thức được nhân với $\lambda^2$. Vậy ánh xạ thuộc $\mathrm{PSL}_2(q)$ khi và chỉ khi $ad - bc$ là một bình phương khác 0. Với $q$ chẵn, mỗi phần tử của $\mathbb{F}_q$ là một bình phương, và $\mathrm{PSL}_2(q) = \mathrm{PGL}_2(q)$. Với $q$ lẻ, chỉ số bằng 2.

Ta cần hai nhóm con ổn định trong $G = \mathrm{PSL}_2(q)$, trong đó $d$ bây giờ ký hiệu $\gcd(2, q - 1)$ chứ không phải một phần tử của ma trận:
$$
G_\infty = \{x \mapsto sx + b : s \in S,\ b \in \mathbb{F}_q\} , \qquad G_{0,\infty} = \{x \mapsto sx : s \in S\} ,
$$ {#eq:pslq-stabilizers}
với $S$ là tập các bình phương khác 0. Đối với $G_\infty$, chú ý rằng một ma trận có định thức 1 giữ cố định $\infty$ thì có $c = 0$ và có đường chéo $a, a^{-1}$. Nó cho $x \mapsto a^2x + ab$. Nhóm $S$ là nhóm cyclic cấp $(q - 1)/d$, nên $|G_\infty| = q(q - 1)/d$ và $|G_{0,\infty}| = (q - 1)/d$.

::: check chk:pslq-orders
1. Với những $q \le 9$ nào thì 1 là ma trận vô hướng duy nhất trong $\mathrm{SL}_3(q)$?
2. $x \mapsto 3x$ có thuộc $\mathrm{PSL}_2(7)$ không? $x \mapsto -1/x$ có thuộc nhóm này không?
3. Trường có 64 phần tử có bao nhiêu tự đẳng cấu? $\varphi^2$ giữ cố định bao nhiêu phần tử?
:::
