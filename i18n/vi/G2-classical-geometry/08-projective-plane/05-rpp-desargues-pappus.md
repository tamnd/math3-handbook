---
title: Desargues và Pappus
source: content/G2-classical-geometry/08-projective-plane/05-rpp-desargues-pappus.md
source_hash: "fa794524"
translator: agent
reviewed_by: ""
---

Có hai định lý về điểm và đường thẳng đúng trong mọi mặt phẳng $\mathbf{P}^2(F)$ nhưng không đúng trong mọi mặt phẳng xạ ảnh. Chúng cho biết những mặt phẳng nào đến từ các trường.

Hai tam giác $ABC$ và $A'B'C'$ phối cảnh từ một điểm $O$ khi ba đường thẳng $AA'$, $BB'$, $CC'$ đi qua $O$. Chúng phối cảnh từ một đường thẳng khi ba điểm
$$P = AB \cap A'B', \quad Q = AC \cap A'C', \quad R = BC \cap B'C'$$
nằm trên một đường thẳng. Ở đây $AB \cap A'B'$ là điểm chung của hai đường thẳng. Một tam giác là ba điểm không thẳng hàng.

## Định lý Desargues

::: theorem thm:rpp-desargues (Định lý Desargues) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $ABC$ và $A'B'C'$ là hai tam giác trong $\mathbf{P}^2(F)$ phối cảnh từ một điểm $O$. Giả sử các đường thẳng $AA'$, $BB'$, $CC'$ phân biệt, và $O$ khác sáu đỉnh. Khi đó hai tam giác phối cảnh từ một đường thẳng.
:::

::: proof
Trước hết, $AB \ne A'B'$, vì nếu không thì $A$, $A'$, $B$, $B'$ nằm trên một đường thẳng, và khi đó $AA' = BB'$. Vậy $P$ được xác định, và $Q$, $R$ cũng vậy.

Cho $o$ là một vectơ của $O$, và $a$, $a'$ là các vectơ của $A$, $A'$. Điểm $A'$ nằm trên đường thẳng $OA$ và khác $O$ và $A$, nên $a' = \lambda a + \mu o$ với $\lambda, \mu \ne 0$. Ta thay $a$ bằng $(\lambda / \mu) a$ và $a'$ bằng $a' / \mu$. Các vectơ này cho cùng các điểm, và bây giờ $a' = a + o$. Tương tự, ta chọn $b$, $b'$, $c$, $c'$ với $b' = b + o$ và $c' = c + o$.

Khi đó $a - b = a' - b'$. Vectơ này nằm trong bao tuyến tính của $a$ và $b$, tức là đường thẳng $AB$, và nằm trong bao tuyến tính của $a'$ và $b'$, tức là đường thẳng $A'B'$. Nó khác $0$, vì $A \ne B$. Vậy $P = [a - b]$, và tương tự $Q = [a - c]$ và $R = [b - c]$. Bây giờ
$$(a - c) - (a - b) = b - c,$$
nên ba vectơ phụ thuộc tuyến tính, và $P$, $Q$, $R$ nằm trên một đường thẳng theo @thm:rpp-collinear-det.
:::

@fig:rpp-desargues cho thấy mười điểm và mười đường thẳng của cấu hình. Mỗi điểm trong mười điểm nằm trên ba đường thẳng, và mỗi đường thẳng chứa ba điểm.

::: figure fig:rpp-desargues {fig=g2-rpp-desargues width=0.6}
Định lý Desargues. Các tam giác $ABC$ và $A'B'C'$ phối cảnh từ $O$. Các cặp cạnh tương ứng gặp nhau tại $P$, $Q$ và $R$, và các điểm này nằm trên một đường thẳng, vẽ bằng màu.
:::

Định lý có một chứng minh thứ hai chỉ dùng quan hệ liên thuộc, ở số chiều cao hơn một bậc. Không gian xạ ảnh $\mathbf{P}^3(F)$ có các điểm là các không gian con số chiều $1$ của $F^4$, các đường thẳng là các không gian con số chiều $2$, và các mặt phẳng là các không gian con số chiều $3$.

::: proposition prop:rpp-desargues-space (Desargues trong không gian) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $ABC$ và $A'B'C'$ là hai tam giác trong $\mathbf{P}^3(F)$ phối cảnh từ một điểm $O$, với các điều kiện của @thm:rpp-desargues. Nếu mặt phẳng $\pi$ của $ABC$ và mặt phẳng $\pi'$ của $A'B'C'$ phân biệt, thì hai tam giác phối cảnh từ một đường thẳng, là đường thẳng $\pi \cap \pi'$.
:::

::: proof
Các đường thẳng $AA'$ và $BB'$ gặp nhau tại $O$, nên chúng sinh ra một mặt phẳng, và $A$, $B$, $A'$, $B'$ nằm trong đó. Hai đường thẳng phân biệt trong một mặt phẳng thì gặp nhau, nên $AB$ và $A'B'$ gặp nhau tại một điểm $P$. Điểm này nằm trên $AB$, nên nằm trong $\pi$, và nằm trên $A'B'$, nên nằm trong $\pi'$. Tương tự, $Q$ và $R$ nằm trong $\pi \cap \pi'$. Hai không gian con phân biệt số chiều $3$ của $F^4$ giao nhau theo một không gian con số chiều $3 + 3 - 4 = 2$, tức là một đường thẳng.
:::

Để chứng minh định lý phẳng theo cách này, ta nhấc một tam giác ra khỏi mặt phẳng, áp dụng mệnh đề, rồi chiếu trở lại. Đây là @exr:rpp-desargues-lift. Đối ngẫu của định lý Desargues là định lý đảo của nó.

::: corollary cor:rpp-dual-desargues (Định lý Desargues đảo) {lean="none: chứng minh cần định lý Desargues, mà thư viện này chưa phát biểu"}
Trong $\mathbf{P}^2(F)$, nếu hai tam giác phối cảnh từ một đường thẳng, thì chúng phối cảnh từ một điểm, với các điều kiện đối ngẫu.
:::

::: proof
Một tam giác là ba đường thẳng không đi qua một điểm, cùng với ba điểm chung của chúng. Vậy đối ngẫu của một tam giác là một tam giác. Đối ngẫu của “phối cảnh từ một điểm” là “phối cảnh từ một đường thẳng”, và ngược lại. Vậy định lý đảo là đối ngẫu của @thm:rpp-desargues. Đối ngẫu của $\mathbf{P}^2(F)$ đẳng cấu với $\mathbf{P}^2(F)$, như @sec:rpp-duality cho thấy, nên định lý đối ngẫu đúng trong $\mathbf{P}^2(F)$.
:::

::: definition def:rpp-desarguesian (Mặt phẳng Desargues)
Một mặt phẳng xạ ảnh là một **mặt phẳng Desargues** nếu phát biểu của @thm:rpp-desargues đúng trong nó với mọi cặp tam giác.
:::

::: lean def:rpp-desarguesian
:::

Ta cũng gọi phát biểu của @thm:rpp-desargues là **định lý Desargues** khi ta hỏi nó có đúng trong một mặt phẳng khác hay không. Mặt phẳng Moulton của @ex:rpp-moulton-plane cho thấy nó không suy ra được từ các tiên đề.

::: theorem thm:rpp-moulton (Mặt phẳng Moulton không phải là mặt phẳng Desargues) {lean="none: phát biểu dùng mặt phẳng Moulton, mà thư viện này chưa định nghĩa"}
Mặt phẳng Moulton mở rộng là một mặt phẳng xạ ảnh trong đó định lý Desargues sai. Vậy nó không đẳng cấu với $\mathbf{P}^2(F)$ với bất kỳ trường $F$ nào.
:::

Ta không đưa ra chứng minh rằng mặt phẳng Moulton là một mặt phẳng afin [@moulton1902]. @fig:rpp-moulton cho thấy một cấu hình hỏng, và @exr:rpp-moulton-fails kiểm tra một cấu hình với các số chính xác. Phía trên trục $x$, các đường thẳng của mặt phẳng Moulton là các đường thẳng thông thường, nên một cấu hình ở đó không thể hỏng. Điều này cũng đúng ở phía dưới trục, nơi mọi đường thẳng cũng là các phần của các đường thẳng thông thường. Vậy một cấu hình hỏng, tính cả $P$, $Q$ và $R$, phải có điểm ở cả hai phía của trục.

::: figure fig:rpp-moulton {fig=g2-rpp-moulton width=0.85}
Một cấu hình Desargues hỏng trong mặt phẳng Moulton. Các tam giác phối cảnh từ $O$. Các cạnh có hệ số góc âm bị bẻ gãy tại trục $x$. Đường thẳng Moulton qua $P$ và $Q$, vẽ nét đứt, không đi qua $R$.
:::

## Định lý Pappus

Định lý thứ hai có hai đường thẳng, mỗi đường có ba điểm, và nối chúng chéo nhau, như trong @fig:rpp-pappus.

::: theorem thm:rpp-pappus (Định lý Pappus) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $\ell \ne m$ là hai đường thẳng của $\mathbf{P}^2(F)$ gặp nhau tại $O$. Cho $A_1$, $A_2$, $A_3$ là các điểm phân biệt của $\ell$, và $B_1$, $B_2$, $B_3$ là các điểm phân biệt của $m$, tất cả đều khác $O$. Với $i \ne j$, cho $C_{ij}$ là điểm chung của $A_i B_j$ và $A_j B_i$. Khi đó $C_{12}$, $C_{13}$, $C_{23}$ nằm trên một đường thẳng.
:::

::: proof
Các vectơ $a_1$, $b_1$, $o$ của $A_1$, $B_1$, $O$ độc lập tuyến tính, vì $B_1$ không nằm trên đường thẳng $OA_1 = \ell$. Ta dùng tọa độ theo cơ sở này. Khi đó $\ell$ là đường thẳng $y = 0$ và $m$ là đường thẳng $x = 0$. Mỗi điểm của $\ell$ khác $O$ là $A_i = [1 : 0 : s_i]$, và mỗi điểm của $m$ khác $O$ là $B_j = [0 : 1 : t_j]$. Các $s_i$ phân biệt, và các $t_j$ cũng vậy.

Đường thẳng $A_i B_j$ là $z = s_i x + t_j y$, vì cả hai điểm đều thỏa phương trình này. Với $i \ne j$, đặt
$$c_{ij} = (t_i - t_j,\ s_i - s_j,\ s_i t_i - s_j t_j).$$
Nó khác $0$, vì $s_i \ne s_j$. Nó nằm trên $A_i B_j$, vì
$$s_i (t_i - t_j) + t_j (s_i - s_j) = s_i t_i - s_j t_j,$$
và nằm trên $A_j B_i$ theo cùng phép tính với $i$ và $j$ đổi chỗ. Hai đường thẳng phân biệt, nên $C_{ij} = [c_{ij}]$. Bây giờ $c_{23} = c_{13} - c_{12}$, nên ba vectơ phụ thuộc tuyến tính, và các điểm nằm trên một đường thẳng.
:::

::: figure fig:rpp-pappus {fig=g2-rpp-pappus width=0.8}
Định lý Pappus. Các điểm $A_1$, $A_2$, $A_3$ nằm trên một đường thẳng và $B_1$, $B_2$, $B_3$ nằm trên một đường thẳng khác. Các đoạn thẳng $A_i B_j$ và $A_j B_i$ cắt nhau tại ba điểm, và các điểm này nằm trên một đường thẳng, vẽ bằng màu.
:::

Phép tính đã dùng $s_i t_j = t_j s_i$, ở giữa đẳng thức hiển thị. Ta cũng gọi phát biểu của @thm:rpp-pappus là **định lý Pappus** trong các mặt phẳng khác.

::: definition def:rpp-pappian (Mặt phẳng Pappus)
Một mặt phẳng xạ ảnh là mặt phẳng Pappus nếu phát biểu của @thm:rpp-pappus đúng trong nó với mọi đường thẳng $\ell \ne m$ và mọi điểm như vậy.
:::

::: lean def:rpp-pappian
:::

::: theorem thm:rpp-hessenberg (Định lý Hessenberg) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Mọi mặt phẳng xạ ảnh Pappus đều là mặt phẳng Desargues.
:::

Gerhard Hessenberg chứng minh điều này vào năm 1905 chỉ bằng quan hệ liên thuộc [@hessenberg1905]. Ta không đưa ra chứng minh. Chiều ngược lại sai, và lý do nằm ở tọa độ.

## Tọa độ không giao hoán

Việc xây dựng $\mathbf{P}^2(F)$ cần ít hơn một trường. Một vành chia là một vành trong đó $1 \ne 0$ và mỗi phần tử khác không có nghịch đảo, còn phép nhân có thể không giao hoán. Các quaternion là các biểu thức $a + bi + cj + dk$ với $a$, $b$, $c$, $d$ thực, nhân theo các quy tắc
$$i^2 = j^2 = k^2 = -1, \quad ij = k = -ji, \quad jk = i = -kj, \quad ki = j = -ik.$$
Chúng tạo thành một vành chia trong đó $ij \ne ji$.

Với một vành chia $D$, mặt phẳng $\mathbf{P}^2(D)$ có các điểm là các tập $\{ v\lambda : \lambda \in D \}$ với các cột khác không $v$ của $D^3$, vô hướng đặt bên phải. Các đường thẳng của nó là các tập điểm $[x : y : z]$ với $ax + by + cz = 0$, cho một hàng khác không $(a, b, c)$, các hệ số đặt bên trái. Đại số tuyến tính trên $D$ vận hành như trên một trường nếu các vô hướng luôn ở cùng một phía, và P1 đến P3 đúng. Ta chấp nhận điều này. Chứng minh của @thm:rpp-desargues không bao giờ đổi chỗ hai thừa số, nên $\mathbf{P}^2(D)$ là mặt phẳng Desargues. Trong bản đồ $z = 1$, các đường thẳng là $x = k$ và $y = mx + k$, với $m$ ở bên trái $x$.

::: theorem thm:rpp-pappus-commutative (Pappus và tính giao hoán) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $D$ là một vành chia. Định lý Pappus đúng trong $\mathbf{P}^2(D)$ khi và chỉ khi $D$ giao hoán.
:::

::: proof
Nếu $D$ giao hoán, nó là một trường, và @thm:rpp-pappus áp dụng được. Bây giờ cho $a, c \in D$ với $ac \ne ca$. Khi đó $a$ và $c$ khác $0$ và $1$, và $a \ne c$. Trong bản đồ $z = 1$, lấy đường thẳng $\ell$ là trục $x$ và $m$ là trục $y$, với
$$A_1 = (1, 0),\ A_2 = (a, 0),\ A_3 = (c, 0), \qquad B_1 = (0, 1),\ B_2 = (0, a^{-1}),\ B_3 = (0, c^{-1}).$$
Với $p, q \ne 0$, đường thẳng qua $(p, 0)$ và $(0, q)$ là $y = -qp^{-1}x + q$. Hệ số góc của nó là $-qp^{-1}$, và nó đi qua điểm $[1 : -qp^{-1} : 0]$ của đường thẳng $z = 0$.

Các đường thẳng $A_1 B_2$ và $A_2 B_1$ đều có hệ số góc $-a^{-1}$, nên $C_{12} = [1 : -a^{-1} : 0]$. Tương tự, $C_{13} = [1 : -c^{-1} : 0]$. Đây là hai điểm phân biệt của đường thẳng $z = 0$, nên đường thẳng qua chúng là $z = 0$. Các đường thẳng $A_2 B_3$ và $A_3 B_2$ có hệ số góc $-c^{-1}a^{-1} = -(ac)^{-1}$ và $-a^{-1}c^{-1} = -(ca)^{-1}$. Chúng khác nhau, nên hai đường thẳng gặp nhau trong bản đồ, và $C_{23}$ không nằm trên $z = 0$. Định lý Pappus sai.
:::

Trên các quaternion, lấy $a = i$ và $c = j$. Vậy $\mathbf{P}^2$ của các quaternion là một mặt phẳng Desargues nhưng không phải mặt phẳng Pappus.

::: remark rem:rpp-coordinatization (Các mặt phẳng từ vành chia)
Còn có nhiều hơn thế. Mỗi mặt phẳng Desargues đẳng cấu với $\mathbf{P}^2(D)$ với một vành chia $D$ nào đó [@hilbert1902]. Vậy theo @thm:rpp-hessenberg và @thm:rpp-pappus-commutative, các mặt phẳng Pappus chính là các mặt phẳng $\mathbf{P}^2(F)$ trên các trường. Joseph Wedderburn chứng minh vào năm 1905 rằng mọi vành chia hữu hạn đều giao hoán [@wedderburn1905]. Vậy trong một mặt phẳng hữu hạn, định lý Desargues kéo theo định lý Pappus, và các mặt phẳng Desargues hữu hạn chính là các mặt phẳng $\mathbf{P}^2(\mathbb{F}_q)$.
:::

::: check chk:rpp-desargues-pappus
1. Cấu hình của định lý Desargues có bao nhiêu điểm và bao nhiêu đường thẳng, tính cả $O$ và đường thẳng $PQR$?
2. Trong chứng minh của @thm:rpp-desargues, cho $o = (0, 0, 1)$, $a = (1, 0, 1)$ và $b = (0, 1, 1)$. Tìm điểm $P$.
3. Trong $\mathbf{P}^2$ của các quaternion, tìm hệ số góc của các đường thẳng $A_2 B_3$ và $A_3 B_2$ trong chứng minh của @thm:rpp-pappus-commutative với $a = i$ và $c = j$.
:::
