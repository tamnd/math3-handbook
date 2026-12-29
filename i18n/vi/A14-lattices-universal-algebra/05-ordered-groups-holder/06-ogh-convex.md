---
title: "Nhóm con lồi"
source: content/A14-lattices-universal-algebra/05-ordered-groups-holder/06-ogh-convex.md
source_hash: "86c68d00"
translator: agent
reviewed_by: ""
---

Một nhóm sắp thứ tự không nhất thiết là nhóm Archimedes. Các nhóm con lồi của nó cắt nó thành các mảnh, và @exr:ogh-maximal cho biết khi nào một mảnh là nhóm Archimedes.

::: definition def:ogh-convex (Nhóm con lồi) {lean="none: this book found no general definition at commit fc4f59e577f; for abelian groups, MulArchimedeanClass.subgroup, MulArchimedeanClass.ballSubgroup and ArchimedeanClass.ballAddSubgroup give the subgroups cut out by Archimedean classes; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
Một [[subgroup|nhóm con]] $C$ của một nhóm sắp thứ tự $G$ là một **nhóm con lồi** nếu $a \le g \le b$ với $a, b \in C$ cho $g \in C$. Khi đó ta cũng gọi $C$ là lồi.
:::

Chỉ cần kiểm tra trường hợp $a = 1$. Thật vậy, nếu $a \le g \le b$ với $a, b \in C$, thì $1 \le a^{-1} g \le a^{-1} b$ và $a^{-1} b \in C$. Vậy trường hợp $a = 1$ cho $a^{-1} g \in C$, và khi đó $g = a(a^{-1} g) \in C$. Nhóm con tầm thường và $G$ là lồi. Các nhóm con lồi của $G$ tạo thành một xích theo quan hệ bao hàm (@exr:ogh-chain).

::: proposition prop:ogh-quotient (Nhóm thương sắp thứ tự) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
Cho $C$ là một [[normal-subgroup|nhóm con chuẩn tắc]] lồi của một nhóm sắp thứ tự $G$. Đặt $gC < hC$ khi $gC \ne hC$ và $g < h$. Điều này không phụ thuộc vào cách chọn $g$ và $h$ trong các lớp kề của chúng. Nó làm cho [[quotient-group|nhóm thương]] $G/C$ thành một nhóm sắp thứ tự, và $g \le h$ cho $gC \le hC$.
:::

::: proof
Vì $C$ là chuẩn tắc, các lớp kề tạo thành nhóm $G/C$. Cho $gC \ne hC$ và $g < h$, và cho $gc$ và $hc'$ với $c, c' \in C$ là các phần tử khác của hai lớp kề. Chúng không bằng nhau, vì hai lớp kề khác nhau. Giả sử $hc' < gc$. Khi đó $g^{-1} h \le c c'^{-1}$, và cũng có $1 < g^{-1} h$. Vì $c c'^{-1} \in C$ và $C$ là lồi, $g^{-1} h \in C$, nên $gC = hC$. Đây là một mâu thuẫn, nên $gc < hc'$.

Hai lớp kề khác nhau so sánh được, vì các phần tử của chúng so sánh được. Quan hệ $<$ trên $G/C$ không phản xạ. Cho $gC < hC < kC$, như vậy $g < h < k$. Nếu $gC = kC$, thì $1 < g^{-1} h < g^{-1} k \in C$, nên $g^{-1} h \in C$ và $gC = hC$, điều này sai. Vậy $gC < kC$. Cho $gC < hC$ và $k \in G$. Khi đó $kg < kh$ và $gk < hk$. Ngoài ra $(kg)^{-1} kh = g^{-1} h \notin C$, nên $kgC \ne khC$. Vì $C$ là chuẩn tắc, $k^{-1} g^{-1} h k \in C$ sẽ cho $g^{-1} h \in C$, nên $gkC \ne hkC$. Vậy thứ tự $\le$, nghĩa là $<$ hoặc $=$, là toàn phần, và cả hai phép nhân đều bảo toàn nó. Cuối cùng, nếu $g \le h$ và $gC \ne hC$, thì $g < h$ và $gC < hC$.
:::

::: example ex:ogh-lex-convex (Mặt phẳng từ điển)
Trong $\mathbb{Z} \times \mathbb{Z}$ với thứ tự từ điển, nhóm con $C = \{0\} \times \mathbb{Z}$ là lồi. Thật vậy, $(0, 0) \le (a, b) \le (0, c)$ cho $a \ge 0$ và $a \le 0$, nên $a = 0$. Nhóm con $\mathbb{Z} \times \{0\}$ không lồi, vì $(0, 0) < (0, 1) < (1, 0)$. Ánh xạ $(a, b) + C \mapsto a$ là một đẳng cấu nhóm sắp thứ tự từ nhóm thương lên $\mathbb{Z}$. Nhóm con $C$ và nhóm thương là các nhóm Archimedes, còn toàn bộ nhóm thì không. @exr:ogh-lex-convex chỉ ra rằng $\{(0, 0)\}$, $C$ và toàn bộ nhóm là các nhóm con lồi duy nhất. @fig:ogh-convex cho thấy xích tương tự khi số chiều tăng thêm một.
:::

::: figure fig:ogh-convex {fig=a14-ogh-convex width=0.75}
Bốn nhóm con lồi của $\mathbb{Z}^3$ với thứ tự từ điển, tạo thành một xích: $\{(0, 0, 0)\} \subset \{0\} \times \{0\} \times \mathbb{Z} \subset \{0\} \times \mathbb{Z} \times \mathbb{Z} \subset \mathbb{Z}^3$. Ở đây mỗi nhân tử $\{0\}$ là nhóm con không của $\mathbb{Z}$. Mỗi nhóm thương của một nhóm con theo nhóm con đứng trước nó là một bản sao của $\mathbb{Z}$.
:::

::: example ex:ogh-z3-quotients (Các nhóm thương của ℤ³ từ điển)
Sắp thứ tự $\mathbb{Z}^3$ theo thứ tự từ điển, và cho $C_1 = \{0\} \times \{0\} \times \mathbb{Z}$ và $C_2 = \{0\} \times \mathbb{Z}^2$. Cả hai đều lồi, như trong @ex:ogh-lex-convex, và chuẩn tắc. Theo @prop:ogh-quotient, lớp kề của $(a, b, c)$ theo môđun $C_1$ là dương khi và chỉ khi $(a, b) > (0, 0)$. Vậy $(a, b, c) + C_1 \mapsto (a, b)$ đồng nhất $\mathbb{Z}^3/C_1$ với mặt phẳng từ điển, nhóm này không phải là nhóm Archimedes. Cũng như vậy, $\mathbb{Z}^3/C_2$ là một bản sao của $\mathbb{Z}$. @exr:ogh-maximal giải thích sự khác nhau: $C_2$ là một nhóm con lồi thực sự tối đại, còn $C_1$ thì không.
:::

Các lớp Archimedes đo các mảnh một cách trực tiếp. Với $g, h > 1$ trong một nhóm sắp thứ tự, đặt $g \asymp h$ khi $g \le h^n$ và $h \le g^n$ với ít nhất một $n \ge 1$. Quan hệ này phản xạ và đối xứng. Về tính bắc cầu, cho $g \le h^n$, $h \le g^n$, $h \le k^q$ và $k \le h^q$. Khi đó $g \le h^n \le k^{qn}$ và $k \le h^q \le g^{nq}$, nên $g \asymp k$. Các lớp của $\asymp$ là các lớp Archimedes của $G$. Một nhóm $G \ne \{1\}$ là nhóm Archimedes khi và chỉ khi nó có đúng một lớp. Thật vậy, cho $G$ là nhóm Archimedes và $g, h > 1$. Khi đó $g < h^n$ và $h < g^q$ với ít nhất một $n$ và ít nhất một $q$. Các lũy thừa của $g$ và $h$ tăng dần, nên $p = \max(n, q)$ cho $g < h^p$ và $h < g^p$. Ngược lại, giả sử $G$ chỉ có đúng một lớp, và cho $1 < a$ và $b \in G$. Nếu $b \le 1$, thì $b < a$. Nếu $b > 1$, thì $b \le a^n < a^{n+1}$ với ít nhất một $n$.

Với các nhóm abel, các lớp tương ứng với các nhóm con lồi. Cho $G$ là nhóm abel, viết theo lối cộng, và đặt $\lvert h \rvert = \max(h, -h)$. Khi đó $h + h' \le \lvert h \rvert + \lvert h' \rvert$ và $-(h + h') \le \lvert h \rvert + \lvert h' \rvert$, nên $\lvert h + h' \rvert \le \lvert h \rvert + \lvert h' \rvert$. Với $g > 0$, cho
$$ C_g = \{ h \in G : \lvert h \rvert \le ng \text{ với ít nhất một } n \ge 1 \} . $$ {#eq:ogh-cg}
Nó là một nhóm con: $0 \in C_g$, $\lvert -h \rvert = \lvert h \rvert$, và $\lvert h \rvert \le ng$ và $\lvert h' \rvert \le n'g$ cho $\lvert h + h' \rvert \le (n + n')g$. Nó là lồi: $0 \le k \le h \in C_g$ cho $k \le \lvert h \rvert \le ng$. Cho $D$ là một nhóm con lồi chứa $g$, và cho $\lvert h \rvert \le ng$. Khi đó $-ng \le h \le ng$ với $\pm ng \in D$, nên $h \in D$. Vậy $C_g$ là nhóm con lồi nhỏ nhất chứa $g$. Với $g, h > 0$, $g \asymp h$ khi và chỉ khi $C_g = C_h$. Thật vậy, $h \le ng$ nói rằng $h \in C_g$, tức là $C_h \subseteq C_g$, và điều tương tự đúng khi đổi chỗ $g$ và $h$.

Trong $\mathbb{Z} \times \mathbb{Z}$ với thứ tự từ điển có hai lớp, $\{(0, b) : b > 0\}$ và $\{(a, b) : a > 0\}$.

Định lý tiếp theo đặt mỗi nhóm abel sắp thứ tự vào trong một tích từ điển của các bản sao của $\mathbb{R}$, mỗi lớp Archimedes một bản sao. Ta phát biểu nó mà không chứng minh. Viết nhóm $G$ theo lối cộng, và cho $\Gamma$ là tập các lớp Archimedes của nó. Sắp thứ tự $\Gamma$ sao cho lớp của $g$ đứng trước lớp của $h$ khi $nh < g$ với mọi $n \ge 1$. Cho $H$ là tập các hàm $f \colon \Gamma \to \mathbb{R}$ có giá $\{ \gamma : f(\gamma) \ne 0 \}$ được sắp thứ tự tốt. Nó là một nhóm với phép cộng. Đặt $f > 0$ khi $f(\gamma_0) > 0$ với phần tử đầu tiên $\gamma_0$ của giá.

::: theorem thm:ogh-hahn (Định lý nhúng Hahn) {lean="none: Mathlib has hahnEmbedding_isOrderedAddMonoid and hahnEmbedding_isOrderedModule at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
Cho $G$ là một nhóm abel sắp thứ tự. Khi đó $H$ là một nhóm sắp thứ tự, và có một đồng cấu đơn ánh $G \to H$ bảo toàn thứ tự. Có một đồng cấu như thế biến mỗi $g > 0$ thành một hàm có giá bắt đầu tại lớp của $g$.
:::

Định lý mang tên Hahn, theo bài báo năm 1907 của ông [@hahn1907]; cuốn sách này không mở bài báo đó. Ta lấy phát biểu từ Mathlib. Tệp HahnEmbedding.lean của Mathlib nhúng mỗi nhóm abel sắp thứ tự toàn phần vào chuỗi Hahn $\mathrm{Lex}\, \mathbb{R}[[\Omega]]$, trong đó $\Omega$ là tập các lớp Archimedes hữu hạn. Định lý `hahnEmbedding_isOrderedAddMonoid` cũng nói rằng điểm đầu tiên của giá của ảnh của $a$ cho lớp của $a$ [@mathlib2026]. Tệp này ghi công cho một ghi chú năm 1954 của Clifford. Mathlib cũng có một dạng cho các môđun sắp thứ tự, `hahnEmbedding_isOrderedModule`. Với một nhóm Archimedes, $\Gamma$ có đúng một điểm và định lý trở thành trường hợp abel của @thm:ogh-holder. @fig:ogh-hahn vẽ bức tranh này.

::: figure fig:ogh-hahn {fig=a14-ogh-hahn width=0.85}
Một hình vẽ sơ đồ của @thm:ogh-hahn. Một phần tử của $G$ trở thành một hàng các hệ số thực, mỗi lớp Archimedes một hệ số, với các lớp của các phần tử lớn hơn ở bên trái. Dấu của hệ số đầu tiên khác $0$ quyết định dấu của phần tử.
:::

::: check chk:ogh-convex

1. $2\mathbb{Z}$ có phải là một nhóm con lồi của $\mathbb{Z}$ không?
2. Hãy tìm các lớp Archimedes của $\mathbb{Z}^3$ với thứ tự từ điển.
:::
