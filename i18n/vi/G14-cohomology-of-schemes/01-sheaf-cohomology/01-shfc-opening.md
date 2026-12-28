---
title: "Một chiều còn thiếu"
source: content/G14-cohomology-of-schemes/01-sheaf-cohomology/01-shfc-opening.md
source_hash: "f48ce128"
translator: agent
reviewed_by: ""
---

## Hai điểm trên đường thẳng

Cho $k$ là một trường và $X = \mathbb{P}^1_k$ với các tọa độ $x$ và $y$. Điểm $0$ là $(1 : 0)$, và điểm $\infty$ là $(0 : 1)$. Dạng $xy$ triệt tiêu tại hai điểm này và không triệt tiêu tại điểm nào khác. Gọi $Z$ là lược đồ con đóng $\{0, \infty\}$ với cấu trúc rút gọn. Một lát cắt của bó $i_\ast\mathcal{O}_Z$ trên $X$ là một cặp $(a, b)$ các giá trị trong $k$. Ta viết $\mathcal{O}_Z$ cho bó này trên $X$.

Phép nhân với $xy$ gửi một lát cắt của $\mathcal{O}(-2)$ đến một hàm triệt tiêu trên $Z$. Từ đó ta được một dãy các bó trên $X$:
$$ 0 \to \mathcal{O}(-2) \xrightarrow{\ xy\ } \mathcal{O} \to \mathcal{O}_Z \to 0 . $$ {#eq:shfc-two-points}
Ta kiểm tra rằng dãy này khớp. Trên tập mở $x \neq 0$, bó $\mathcal{O}(-2)$ có cơ sở $x^{-2}$, và ảnh $xy \cdot x^{-2} = t$ của cơ sở này là tọa độ $t = y/x$. Vậy dãy trở thành dãy $0 \to k[t] \xrightarrow{\ t\ } k[t] \to k \to 0$ các $k[t]$-môđun. Trên tập mở còn lại, ta có cùng dãy đó sau khi đổi chỗ $x$ và $y$.

Bây giờ ta lấy các lát cắt trên $X$. Theo @thm:qcoh-sections, bó $\mathcal{O}(-2)$ không có lát cắt nào ngoài $0$, và $\mathcal{O}$ chỉ có các hằng số. Dãy các lát cắt toàn cục là
$$ 0 \to 0 \to k \to k^2 , \qquad c \mapsto (c, c) , $$ {#eq:shfc-two-sections}
và ánh xạ cuối cùng không là toàn ánh. Đối hạt nhân $k^2/k$ có số chiều $1$. Đây là chiều còn thiếu ở trang đầu tiên.

## Chiều còn thiếu đi về đâu

Hãy thử dựng một hàm có giá trị $1$ tại $0$ và giá trị $0$ tại $\infty$. Trên $U_0 = \{x \neq 0\}$ lấy $f_0 = 1$, và trên $U_1 = \{y \neq 0\}$ lấy $f_1 = 0$. Mỗi hàm có giá trị đúng tại điểm của $Z$ thuộc tập mở của hàm đó. Trên $U_0 \cap U_1$, hai hàm sai khác nhau $f_1 - f_0 = -1$. Hiệu này triệt tiêu trên $Z \cap U_0 \cap U_1 = \varnothing$, nên nó đến từ một lát cắt của $\mathcal{O}(-2)$:
$$ -1 = xy \cdot s , \qquad s = -\frac{1}{xy} \in \Gamma(U_0 \cap U_1, \mathcal{O}(-2)) . $$ {#eq:shfc-obstacle}
Ta vẫn có thể hiệu chỉnh hai hàm. Một phần hiệu chỉnh của $f_0$ là $xy\,g_0$ với một lát cắt $g_0$ của $\mathcal{O}(-2)$ trên $U_0$, và một phần hiệu chỉnh của $f_1$ là $xy\,g_1$ với $g_1$ trên $U_1$. Các hàm sau khi hiệu chỉnh trùng nhau khi và chỉ khi $s = g_0 - g_1$.

Các lát cắt của $\mathcal{O}(-2)$ trên $U_0 \cap U_1$ có cơ sở gồm các $x^ay^b$ với $a + b = -2$. Các lát cắt trên $U_0$ chỉ dùng $b \geq 0$, và các lát cắt trên $U_1$ chỉ dùng $a \geq 0$. Đơn thức $x^{-1}y^{-1}$ không có tính chất nào trong hai tính chất đó. Vậy $s$ không phải là một hiệu $g_0 - g_1$, và hàm cần tìm không tồn tại. Mọi đơn thức khác có bậc $-2$ đều có $a \geq 0$ hoặc $b \geq 0$. Các lát cắt trên phần giao, modulo các phần hiệu chỉnh, tạo thành không gian
$$ \Gamma(U_0 \cap U_1, \mathcal{O}(-2)) \,/\, \bigl( \Gamma(U_0, \mathcal{O}(-2)) + \Gamma(U_1, \mathcal{O}(-2)) \bigr) = k \cdot x^{-1}y^{-1} $$ {#eq:shfc-two-cokernel}
có số chiều $1$. Ta đã tìm thấy chiều còn thiếu lần thứ hai, và lần này không cần đến các điểm: không gian trên chỉ dùng bó $\mathcal{O}(-2)$.

Ngôn ngữ của A10 cũng nói như vậy. Dãy @eq:shfc-two-points có [[long-exact-cohomology-sequence|dãy khớp dài]]
$$ 0 \to 0 \to k \to k^2 \xrightarrow{\ \delta\ } H^1(X, \mathcal{O}(-2)) \to H^1(X, \mathcal{O}) \to \cdots . $$ {#eq:shfc-two-long}
Vậy $k^2/k$ là một không gian con của $H^1(X, \mathcal{O}(-2))$. Ảnh của cặp $(1, 0)$ qua $\delta$ là cản trở đối với một hàm có các giá trị này.

## Ba điểm, và một đường cong

Với ba điểm, ta cần một dạng bậc $3$. Đặt $Z = \{0, 1, \infty\}$ với $1 = (1 : 1)$, tức là tập các không điểm của $xy(x - y)$. Các bước như trên cho ta dãy
$$ 0 \to \mathcal{O}(-3) \xrightarrow{\ xy(x - y)\ } \mathcal{O} \to \mathcal{O}_Z \to 0 , $$
và ánh xạ $k \to k^3$ trên các lát cắt toàn cục. Còn thiếu hai chiều. Trên phần giao của $U_0$ và $U_1$, các đơn thức bậc $-3$ có hai số mũ âm là $x^{-1}y^{-2}$ và $x^{-2}y^{-1}$. Một lần nữa, số đơn thức đó bằng số chiều còn thiếu.

Bó $\mathcal{O}$ ở giữa cũng có một nhóm $H^1(X, \mathcal{O})$. Trên đường thẳng, nhóm này không gây trở ngại nào, như Chương 2 sẽ chỉ ra. Trên các đường cong khác thì có. Cho $C$ là một đường cong xạ ảnh trơn trên một trường đóng đại số $k$, và $p$ là một điểm của $C$. Gọi $\mathcal{O}(p)$ là bó các hàm hữu tỉ có nhiều nhất một cực điểm đơn tại $p$ và không có cực điểm nào khác. Một tọa độ địa phương $t$ tại $p$ cho ta dãy khớp
$$ 0 \to \mathcal{O}_C \to \mathcal{O}(p) \to k_p \to 0 , \qquad f \mapsto (tf)(p) , $$ {#eq:shfc-one-pole}
trong đó $k_p$ là [[skyscraper-sheaf|bó chọc trời]] $k$ tại $p$. Có hay không một hàm có một cực điểm đơn tại $p$ và không có cực điểm nào khác? Trên $\mathbb{P}^1$ có một hàm như vậy: hàm $1/t$ tại điểm $t = 0$. Trên đường cong bậc ba $y^2 = x^3 - x$ trong đặc số khác $2$ thì không có hàm nào như vậy (@cor:cdiv-one-pole). Vậy trên đường cong bậc ba này, phần tử $1 \in k$ không nâng được, và $\delta(1)$ là một phần tử khác không của $H^1(C, \mathcal{O}_C)$. Nhóm này của bó $\mathcal{O}_C$ biết rằng $C$ không phải là đường thẳng.

Mỗi câu hỏi trên đây có cùng một dạng. Ta có một toàn cấu từ một bó $\mathcal{G}$ đến một bó $\mathcal{H}$, và ta hỏi những lát cắt nào của $\mathcal{H}$ đến từ các lát cắt của $\mathcal{G}$. Hạt nhân $\mathcal{F}$ quyết định câu trả lời. Với mọi $\mathcal{F}$, nhóm $H^1(X, \mathcal{F})$ chứa các cản trở, và nếu nhóm này bằng $0$ thì mọi lát cắt đều nâng được.

::: check chk:shfc-opening

1. Cho $Z$ là điểm $0$ của $X = \mathbb{P}^1_k$. Bó nào đứng ở bên trái của dãy khớp? Còn thiếu bao nhiêu chiều?
2. Dùng các đơn thức như trong @eq:shfc-two-cokernel, chỉ ra rằng với các bó $\mathcal{O}$ và $\mathcal{O}(-1)$ thì không còn lại gì. Với $\mathcal{O}(-5)$ bạn được số chiều bằng bao nhiêu?
3. Cho $Z$ là lược đồ con đóng của $X$ ứng với dạng $y^2$. Các lát cắt toàn cục của $\mathcal{O}_Z$ là gì, và những lát cắt nào trong số đó đến từ các hàm trên $X$?
:::
