---
title: "Các trường có hạng"
source: content/F8-model-theory/10-morley-rank/09-morr-fields.md
source_hash: "a10c51da"
translator: agent
reviewed_by: ""
---

Theo @ex:morr-stable-examples, mỗi trường đóng đại số đều ω-ổn định. Mục này chứng minh rằng không có trường vô hạn nào khác có tính chất này. Chứng minh biến các kết quả về nhóm thành các khẳng định về phương trình, và lý thuyết Galois làm phần còn lại.

::: theorem thm:morr-macintyre (Macintyre)
Cho $K$ là một trường vô hạn định nghĩa được trong một mô hình của một lý thuyết ω-ổn định. Khi đó $K$ đóng đại số. Nói riêng, một trường vô hạn mà lý thuyết của nó trong ngôn ngữ của vành là ω-ổn định thì đóng đại số.
:::

Ở đây một trường là *định nghĩa được* nếu tập của nó và hai phép toán của nó đều định nghĩa được. Dạng tổng quát này không tốn thêm công sức nào, và chứng minh cần đến nó: một mở rộng hữu hạn $L$ của $K$ lại định nghĩa được trong cùng mô hình ấy. Chọn một cơ sở $e_1, \dots, e_m$ của $L$ trên $K$ và đồng nhất $L$ với $K^m$. Phép cộng là phép cộng của $K^m$, và phép nhân được cho bởi các đa thức có hệ số lấy từ các tích $e_i e_j$. Vậy mỗi khẳng định mà ta chứng minh cho $K$ đều đúng với mọi mở rộng hữu hạn của $K$.

::: proof
*Bước 1: nhóm cộng là liên thông.* Đặt $I = (K, +)^\circ$. Nhóm con này có chỉ số hữu hạn trong nhóm vô hạn $K$, nên $I \neq 0$. Với $c \in K$ và $c \neq 0$, ánh xạ $x \mapsto cx$ là một tự đẳng cấu định nghĩa được của $(K, +)$, nên $cI = I$. Vậy $I$ là một iđêan khác không của trường $K$, và $I = K$.

*Bước 2: nhóm nhân là liên thông.* Theo @prop:morr-connected-degree và bước 1, $\operatorname{MD}(K) = 1$. Tập $K^\times = K \setminus \{0\}$ có cùng hạng và cùng bậc. Theo phần 1 của @thm:morr-chains, một nhóm con định nghĩa được $H$ có chỉ số hữu hạn $m$ trong $K^\times$ thỏa mãn $1 = m \cdot \operatorname{MD}(H)$, nên $m = 1$.

*Bước 3: một số ánh xạ là toàn ánh.* Với $n \geq 1$, ánh xạ $x \mapsto x^n$ là một tự đồng cấu của $K^\times$. Hạt nhân của nó hữu hạn, vì một đa thức bậc $n$ có nhiều nhất $n$ nghiệm. Theo @cor:morr-finite-kernel, nó là toàn ánh. Giả sử $K$ có đặc số $p > 0$. Khi đó $x \mapsto x^p - x$ là một tự đồng cấu của $(K, +)$ có hạt nhân $\mathbb{F}_p$, nên nó cũng là toàn ánh. Nói riêng, mỗi phần tử của $K$ là một lũy thừa bậc $p$, và $K$ là trường hoàn chỉnh (@thm:sepn-perfect-fields).

*Bước 4: một mở rộng cyclic có bậc nguyên tố.* Giả sử $K$ không đóng đại số. Khi đó $K$ có một mở rộng hữu hạn thực sự. Vì $K$ là trường hoàn chỉnh, mở rộng này là trường con của một mở rộng Galois hữu hạn $L$ của $K$ (@thm:sepn-normal-splitting, @thm:ftgt-galois-equiv). Nhóm của $L$ có một phần tử $\sigma$ có cấp nguyên tố (@thm:act-cauchy). Gọi $F$ là trường cố định của $\sigma$. Theo @thm:ftgt-fundamental, mở rộng $L/F$ là Galois, và nhóm của nó sinh bởi $\sigma$ và có cấp nguyên tố. Xét tất cả các cặp $(F, L)$ gồm hai mở rộng hữu hạn của $K$ sao cho $L/F$ là Galois có bậc nguyên tố. Chọn một cặp có bậc $q$ nhỏ nhất có thể.

*Bước 5: số $q$ không phải là đặc số.* Giả sử $q$ là đặc số. Theo @prop:kumm-artin-schreier, $L = F(\beta)$ với $\beta^q - \beta \in F$. Theo bước 3 cho trường $F$, có một $c \in F$ với $c^q - c = \beta^q - \beta$. Khi đó $(\beta - c)^q = \beta - c$, nên $\beta - c$ là một trong $q$ nghiệm của $x^q - x$. Các nghiệm này là các phần tử của $\mathbb{F}_q \subseteq F$. Vậy $\beta \in F$, vô lý.

*Bước 6: trường $F$ chứa các căn bậc $q$ của đơn vị.* Cho $\zeta \neq 1$ là một căn bậc $q$ của đơn vị trong một mở rộng của $F$. Căn này tồn tại, vì $q$ không phải là đặc số nên $x^q - 1$ có $q$ nghiệm khác nhau. Trường $F(\zeta)$ là trường phân rã của $x^q - 1$, nên nó là Galois trên $F$, có bậc không vượt quá $q - 1$. Nếu $\zeta \notin F$, thì như trong bước 4, có một cặp $(F', F(\zeta))$ có bậc là một số nguyên tố chia hết $[F(\zeta) : F]$. Số nguyên tố này nhỏ hơn $q$, trái với cách chọn $q$.

*Bước 7: mâu thuẫn.* Cho $\sigma$ là một phần tử sinh của nhóm của $L/F$. Vì $\zeta \in F$, chuẩn của nó là $\zeta^q = 1$. Theo @thm:kumm-hilbert90, có một $\gamma \in L^\times$ với $\zeta = \gamma / \sigma(\gamma)$. Khi đó $\sigma(\gamma) = \zeta^{-1} \gamma \neq \gamma$, nên $\gamma \notin F$. Nhưng $\sigma(\gamma^q) = \gamma^q$, nên $\gamma^q \in F$. Theo bước 3 cho $F$, có một $c \in F$ với $c^q = \gamma^q$. Vậy $\gamma = \zeta^i c$ với một $i$ nào đó, và $\gamma \in F$, vô lý.
:::

@fig:morr-fields cho thấy thứ tự của các bước.

::: figure fig:morr-fields {fig=f8-morr-fields width=0.95}
Các bước của chứng minh. Hạng chỉ xuất hiện trong hai hàng đầu, qua thành phần liên thông và bậc. Sơ đồ không ghi rằng mỗi khẳng định về $K$ còn được dùng cho các mở rộng hữu hạn của $K$.
:::

::: example ex:morr-fields-not-stable (Ba trường không ω-ổn định)
Định lý nói rằng các trường $\mathbb{Q}$, $\mathbb{R}$ và $\mathbb{F}_p(t)$ không ω-ổn định, vì không trường nào trong số đó đóng đại số. Trong mỗi trường hợp, một trong các ánh xạ của bước 3 không phải là toàn ánh, và ta thấy được điều đó trực tiếp. Trong $\mathbb{R}$, các bình phương khác không tạo thành một nhóm con định nghĩa được có chỉ số $2$ trong $\mathbb{R}^\times$, nên $\mathbb{R}^\times$ không liên thông. Trong $\mathbb{Q}^\times$, nhóm con các bình phương có chỉ số vô hạn, và trong $\mathbb{F}_p(t)$, phần tử $t$ không phải là một lũy thừa bậc $p$.
:::

Macintyre chứng minh định lý này vào năm 1971 [@macintyre1971].

## Các nhóm đơn

Một trường đóng đại số $K$ cho ta nhiều nhóm có hạng hữu hạn: các nhóm ma trận được định nghĩa bởi các phương trình đa thức, chẳng hạn $\operatorname{GL}_n(K)$. Đó là các *nhóm đại số tuyến tính*, và hạng của chúng là số chiều của chúng. *Giả thuyết của Cherlin và Zilber* nói rằng trong các nhóm có hạng hữu hạn, mọi nhóm đơn đều đến từ đây.

> Mỗi nhóm đơn vô hạn có hạng Morley hữu hạn là một nhóm đại số trên một trường đóng đại số.

Giả thuyết này còn mở. Nó đã được chứng minh cho các nhóm chứa một $2$-nhóm abel sơ cấp vô hạn, trong một cuốn sách của Altınel, Borovik và Cherlin [@altinelborovikcherlin2008]. Frécon chứng minh rằng một phản ví dụ không thể có hạng $3$ [@frecon2018]. Một nhóm có hạng $1$ cũng không phải là một ứng viên: nếu liên thông thì nhóm ấy là abel, như @exr:morr-reineke chỉ ra.

::: check chk:morr-fields

1. Cho $K$ là một trường vô hạn ω-ổn định có đặc số $3$. Chỉ ra trực tiếp từ bước 3 rằng $x^3 - x = a$ có ba nghiệm trong $K$ với mỗi $a \in K$.
2. Bước nào của chứng minh không còn đúng với trường $\mathbb{R}$, và bước nào không còn đúng với $\overline{\mathbb{F}_p}(t)$?
3. Vì sao bước 6 cần bậc $q$ nhỏ nhất trong tất cả các cặp, chứ không chỉ trong các cặp với $F = K$?
:::
