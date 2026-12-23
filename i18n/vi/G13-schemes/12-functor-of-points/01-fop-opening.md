---
title: "Một đường tròn cho mọi vành"
source: content/G13-schemes/12-functor-of-points/01-fop-opening.md
source_hash: "a94440d0"
translator: agent
reviewed_by: ""
---

## Các nghiệm trong một vành

Với một vành $A$, đặt
$$ C(A) = \{ (x, y) \in A^2 : x^2 + y^2 = 1 \} . $$ {#eq:fop-circle}
Tập $C(\mathbb{R})$ là đường tròn đơn vị, còn $C(\mathbb{Z})$ chỉ có bốn phần tử $(\pm 1, 0)$ và $(0, \pm 1)$. Các tập $C(\mathbb{F}_{13})$ và $C(\mathbb{Z}/8)$ của @fig:fop-opening là hữu hạn. Một đồng cấu $\varphi : A \to B$ cho một ánh xạ $C(A) \to C(B)$, $(x, y) \mapsto (\varphi(x), \varphi(y))$, vì $\varphi$ tôn trọng các tổng và các tích. Vậy các tập $C(A)$ không đứng riêng lẻ. Chẳng hạn, phép rút gọn $\mathbb{Z} \to \mathbb{F}_{13}$ gửi bốn điểm nguyên đến bốn trong số mười hai điểm.

Trên đường tròn thực ta có thể cộng các góc. Các công thức cộng của côsin và sin nói rằng điểm $(x, y)$ có góc $s$ và điểm $(u, v)$ có góc $t$ có tổng là
$$ (x, y) \cdot (u, v) = (xu - yv,\ xv + yu) . $$ {#eq:fop-circle-law}
Công thức này không cần đến góc. Trong mọi vành ta có đẳng thức
$$ (xu - yv)^2 + (xv + yu)^2 = (x^2 + y^2)(u^2 + v^2) , $$ {#eq:fop-two-squares}
như bạn thấy khi nhân ra. Vậy @eq:fop-circle-law là một phép toán trên $C(A)$ với mọi $A$. Nó là phép nhân các phần tử $x + yt$ và $u + vt$ trong vành $A[t]/(t^2 + 1)$. Do đó nó có tính kết hợp và giao hoán. Phần tử đơn vị là $(1, 0)$, và theo @eq:fop-circle-law
$$ (x, y) \cdot (x, -y) = (x^2 + y^2,\ 0) = (1, 0) . $$
Vậy mỗi $C(A)$ là một nhóm abel, và mỗi ánh xạ $C(A) \to C(B)$ là một đồng cấu nhóm.

::: example ex:fop-circle-13 (Đường tròn trên hai vành hữu hạn)
1. Trong $\mathbb{F}_{13}$ ta có $5^2 = -1$. Vậy $x^2 + y^2 = (x + 5y)(x - 5y)$, và $u = x + 5y$ là một phần tử khả nghịch với mỗi điểm của đường tròn, có nghịch đảo là $x - 5y$. Ta lấy lại được $x = (u + u^{-1})/2$ và $y = (u - u^{-1})/10$. Ánh xạ $(x, y) \mapsto x + 5y$ tôn trọng các tích, vì $5$ đóng vai trò của $t$. Do đó nó là một đẳng cấu nhóm
$$ C(\mathbb{F}_{13}) \to \mathbb{F}_{13}^\times , $$
và $C(\mathbb{F}_{13})$ là nhóm cyclic có $12$ phần tử. Số $2$ sinh ra $\mathbb{F}_{13}^\times$. Nó ứng với điểm $(11, 6)$, và các lũy thừa của điểm này chạy qua cả mười hai điểm.
2. Trong $\mathbb{Z}/8$ các bình phương là $0, 1, 4$. Các tổng duy nhất của hai bình phương mà bằng $1$ là $1 + 0$ và $0 + 1$. Một số lẻ có bình phương là $1$, còn $0$ và $4$ có bình phương là $0$. Vậy $C(\mathbb{Z}/8)$ gồm $4 \cdot 2 + 2 \cdot 4 = 16$ điểm. Phép rút gọn đến $C(\mathbb{Z}/2) = \{ (1, 0), (0, 1) \}$ gửi tám điểm đến mỗi điểm trong hai điểm đó.
:::

## Nghiệm sinh ra mọi nghiệm khác

Theo @ex:schm-solutions, các điểm của $C(A)$ là các điểm với giá trị trong $A$ của lược đồ $X = \operatorname{Spec} B$ với
$$ B = \mathbb{Z}[x, y]/(x^2 + y^2 - 1) . $$
Chính cặp $(x, y)$ gồm hai biến cũng là một nghiệm: nó là một phần tử của $C(B)$. Nó là nghiệm tổng quát nhất. Với mỗi vành $A$ và mỗi nghiệm $(a, b) \in C(A)$ có đúng một đồng cấu $B \to A$ gửi $(x, y)$ đến $(a, b)$. Trong ngôn ngữ của F6, nó là một [[universal-element|phần tử phổ dụng]] của hàm tử $C$.

Điều này giải thích vì sao một công thức dùng được trong mọi vành. Luật @eq:fop-circle-law là một quy tắc cho hai nghiệm phổ dụng $(x, y)$ và $(u, v)$ trong vành
$$ B \otimes_{\mathbb{Z}} B = \mathbb{Z}[x, y, u, v]/(x^2 + y^2 - 1,\ u^2 + v^2 - 1) , $$
và mỗi cặp nghiệm trong mỗi vành là một ảnh của riêng cặp này. Một đẳng thức giữa các đa thức chỉ cần được kiểm tra một lần, trong vành này.

Lược đồ $X$ là một không gian có vô hạn điểm, với các đường cong và các điểm đóng trên mỗi số nguyên tố. Hàm tử $C$ là một quy tắc từ các vành đến các tập hợp. Mục đích thứ nhất của chương này là thấy rằng cả hai chứa cùng một thông tin. Mục đích thứ hai là xuất phát từ một quy tắc. Chẳng hạn, gọi $P(A)$ là tập các môđun con của $A^4$ là “mặt phẳng” theo một nghĩa thích hợp. Có hay không một lược đồ mà các điểm với giá trị trong $A$ là $P(A)$? Không có phương trình nào được cho, nên ta cần một phương pháp.

::: check chk:fop-opening
1. Liệt kê $C(\mathbb{F}_3)$ và chứng tỏ rằng nó là một nhóm cyclic. Phần tử nào sinh ra nó?
2. Tập $C(\mathbb{F}_5)$ có bao nhiêu phần tử?
3. Những phần tử nào của $C(\mathbb{Z}/8)$ đi đến $(1, 0)$ trong $C(\mathbb{Z}/4)$? Kiểm tra rằng chúng tạo thành một nhóm con.
4. Công thức $(x, y) \mapsto (x^2 - y^2, 2xy)$ là một ánh xạ $C(A) \to C(A)$ với mọi vành $A$. Nó là ánh xạ nào trên các góc?
:::
