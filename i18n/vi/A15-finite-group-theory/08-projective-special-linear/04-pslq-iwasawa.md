---
title: "Bổ đề Iwasawa và tính đơn"
source: content/A15-finite-group-theory/08-projective-special-linear/04-pslq-iwasawa.md
source_hash: "c0069eb4"
translator: agent
reviewed_by: ""
---

Một nhóm con chuẩn tắc của một nhóm nguyên thủy thì bắc cầu, hoặc giữ cố định mọi điểm. Đó là một ràng buộc mạnh, nhưng $S_4$ nguyên thủy mà không đơn. Năm 1941, Iwasawa tìm ra thông tin bổ sung nào cho ta tính đơn: một nhóm con chuẩn tắc abel của nhóm con ổn định của một điểm, có đủ nhiều nhóm con liên hợp [@iwasawa1941]. Ta gọi phát biểu tổng quát nằm sau chứng minh của ông là **bổ đề Iwasawa**.

::: lemma lem:pslq-iwasawa (Bổ đề Iwasawa) {lean="none: Mathlib có MulAction.IwasawaStructure, và liên kết chưa được tạo"}
Cho $G$ là một nhóm tác động nguyên thủy lên một tập $X$, với hạt nhân $K = \{g \in G : gy = y \text{ với mọi } y \in X\}$. Cho $x \in X$, và cho $A$ là một nhóm con chuẩn tắc của nhóm con ổn định $G_x$. Giả sử rằng

1. $A$ là abel,
2. các nhóm con liên hợp $gAg^{-1}$ với $g \in G$ sinh ra $G$, và
3. $G$ là nhóm hoàn hảo.

Khi đó mỗi nhóm con chuẩn tắc $N$ của $G$ thỏa mãn $N \le K$ hoặc $N = G$. Nếu $G \ne K$, thì $G/K$ là một nhóm đơn không abel.
:::

::: proof
Cho $N$ là một nhóm con chuẩn tắc với $N \not\le K$. Ảnh của $N$ trong $G/K$ là một nhóm con chuẩn tắc khác 1 của một nhóm hoán vị nguyên thủy. Theo @thm:prim-normal-transitive, nó bắc cầu trên $X$. Vậy $G = NG_x$ theo @lem:prim-transitive.

Ta chứng minh rằng $NA$ chứa mọi nhóm con liên hợp của $A$. Viết $g = nh$ với $n \in N$ và $h \in G_x$. Vì $A$ chuẩn tắc trong $G_x$, ta có $gAg^{-1} = nAn^{-1}$. Mỗi phần tử $nan^{-1} = (nan^{-1}a^{-1})a$ nằm trong $NA$, vì $N$ chuẩn tắc. Theo điều kiện 2, ta được $G = NA$. Khi đó $G/N = NA/N$ là một nhóm thương của $A$, và nó là abel theo điều kiện 1. Vậy $G' \le N$, và theo điều kiện 3, $N = G$.

Một nhóm con chuẩn tắc khác 1 của $G/K$ là ảnh của một nhóm con chuẩn tắc $N \ge K$ của $G$ với $N \ne K$, nên $N = G$. Do đó $G/K$ là nhóm đơn nếu nó khác 1. Một nhóm thương của một nhóm hoàn hảo là nhóm hoàn hảo, và một nhóm hoàn hảo khác 1 thì không abel.
:::

Bổ đề này là một cỗ máy: ta đưa vào ba điều kiện có thể tính được, và thu được một phát biểu về mọi nhóm con chuẩn tắc. Nó rất hợp với các nhóm như $\mathrm{SL}_n(q)$. Khi đó $x$ là một điểm của không gian xạ ảnh, và $A$ gồm các phép co dịch có tâm là điểm này.

::: theorem thm:pslq-simple (Tính đơn) {lean="none: Mathlib có trường hợp hạng hai trên các trường có ít nhất bốn phần tử"}
Cho $n \ge 3$, hoặc cho $n = 2$ và $q \ge 4$.

1. Một nhóm con chuẩn tắc của $\mathrm{SL}_n(q)$ chỉ gồm các ma trận vô hướng, hoặc nó là $\mathrm{SL}_n(q)$.
2. Nhóm $\mathrm{PSL}_n(q)$ là một nhóm đơn không abel.
:::

::: proof
Ta áp dụng @lem:pslq-iwasawa cho $G = \mathrm{SL}_n(q)$ và tập $X$ các điểm. Tác động là 2-bắc cầu theo @lem:pslq-points, và $|X| \ge 3$, nên nó nguyên thủy theo @prop:prim-two-transitive. Cũng theo bổ đề về các điểm ấy, hạt nhân $K$ của tác động là nhóm các ma trận vô hướng có định thức 1, và $G/K = \mathrm{PSL}_n(q)$.

Cho $x = \langle a \rangle$, và cho
$$
A_x = \{t_{a,f} : f \text{ là một dạng tuyến tính với } f(a) = 0\} .
$$ {#eq:pslq-root-group}
Đây là nhóm các phép co dịch có tâm $x$, thêm phần tử 1. Nó không phụ thuộc vào cách chọn $a$ trên đường thẳng $x$, vì $t_{ca,f} = t_{a,cf}$.

1. Nhóm $A_x$ là abel theo @eq:pslq-rules.
2. Theo quy tắc thứ hai trong @eq:pslq-rules, $gA_xg^{-1} = A_{gx}$ với $g \in G$. Vậy $A_x$ chuẩn tắc trong $G_x$. Vì $G$ bắc cầu trên $X$, các nhóm con liên hợp của $A_x$ là các nhóm $A_y$ với mọi điểm $y$. Chúng chứa mọi phép co dịch, và theo @thm:pslq-generate, chúng sinh ra $G$.
3. Nhóm $G$ là nhóm hoàn hảo theo @thm:pslq-perfect. Ở đây ta cần giả thiết về $n$ và $q$.
:::

@fig:pslq-iwasawa cho thấy các nhóm con $A_x$ trong trường hợp nhỏ nhất.

::: figure fig:pslq-iwasawa {fig=a15-pslq-iwasawa width=0.95}
Các điều kiện của bổ đề đối với $\mathrm{PSL}_2(4)$ trên năm điểm $0, 1, \omega, \omega^2, \infty$. Mỗi hàng là một trong các nhóm $A_x$: nó giữ cố định điểm $x$, và mỗi phần tử khác 1 trong ba phần tử của nó đổi chỗ bốn điểm còn lại theo từng cặp. Năm nhóm này liên hợp với nhau, và cùng nhau chúng sinh ra nhóm cấp 60.
:::

::: example ex:pslq-class-sums (Một chứng minh thứ hai cho 168 phần tử)
Với một nhóm nhỏ, các lớp liên hợp cũng cho một chứng minh. Ta lấy $\mathrm{GL}_3(2)$ và dùng các sự kiện từ @ex:pslq-gl3.

- 21 phần tử cấp 2 là các phép co dịch. Chúng tạo thành một lớp theo @thm:pslq-perfect.
- Một phần tử cấp 4 được xác định bởi một cơ sở $v, Nv, N^2v$, và cơ sở nào cũng xuất hiện. Với hai cơ sở bất kỳ, có một phần tử của nhóm gửi cơ sở này tới cơ sở kia. Vậy 42 phần tử ấy tạo thành một lớp.
- Với một phần tử $g$ cấp 3, có một cơ sở $l, e, ge$ với $gl = l$ và $g(ge) = e + ge$. Vậy ma trận của nó trong cơ sở này luôn như nhau, và 56 phần tử ấy tạo thành một lớp.
- Một phần tử cấp 7 chỉ giao hoán với các lũy thừa của nó. Vậy lớp của nó có $168/7 = 24$ phần tử, và có hai lớp như thế.

Một nhóm con chuẩn tắc là một hợp của các lớp, và một trong các lớp ấy là $\{1\}$. Vậy cấp của nó bằng 1 cộng với tổng của một số con số trong các số $21, 24, 24, 42, 56$. Một ước của 168 khác 168 thì nhiều nhất bằng 84. Trong phạm vi tới 84, ta chỉ có thể được các cấp $1, 22, 25, 43, 46, 49, 57, 64, 67, 70, 78, 81$, và trong đó chỉ có 1 chia hết 168. Vậy nhóm này là nhóm đơn. Bổ đề Iwasawa cho kết quả này với vô hạn nhóm cùng một lúc, và ta không cần biết các lớp.
:::

Hãy xem lại hai ngoại lệ. Nhóm $\mathrm{SL}_2(2) \cong S_3$ nguyên thủy trên ba điểm, $A_x$ có cấp 2, và ba chuyển vị sinh ra cả nhóm. Với $\mathrm{SL}_2(3)$, các điều kiện 1 và 2 cũng đúng theo cách ấy. Chỉ có điều kiện 3 không đúng, và cả hai nhóm đều có một nhóm con chuẩn tắc không chỉ gồm các ma trận vô hướng.

Vậy ta có vô hạn nhóm đơn không phải là nhóm thay phiên và cũng không phải là nhóm cyclic cấp nguyên tố. Thật vậy, cho $p \ge 7$ là một số nguyên tố. Nếu $\mathrm{PSL}_2(p) \cong A_n$, thì $p$ chia hết $n!$, nên $n \ge p$. Nhưng $p!/2$ lớn hơn $p(p^2 - 1)/2$. Theo @ex:pslq-small-orders, năm số in đậm trong @eq:tnsf-survivors là cấp của các nhóm đơn: $60$, $168$, $360$, $504$ và $660$ là cấp của $\mathrm{PSL}_2(q)$ ứng với $q = 5, 7, 9, 8, 11$. Số $5616$, quá lớn đối với danh sách ấy, là cấp của $\mathrm{PSL}_3(3)$, nhóm đầu tiên trong các nhóm này có $n = 3$ và $q > 2$.

::: check chk:pslq-iwasawa
1. Nhóm $S_4$ tác động nguyên thủy lên bốn điểm. Nhóm con ổn định của một điểm có những nhóm con chuẩn tắc abel $A \ne 1$ nào? Những điều kiện nào của bổ đề không đúng?
2. Nhóm $A_x$ của $\mathrm{SL}_3(3)$ có bao nhiêu phần tử?
3. Tìm mọi nhóm con chuẩn tắc của $\mathrm{SL}_2(5)$ và của $\mathrm{SL}_3(4)$.
:::
