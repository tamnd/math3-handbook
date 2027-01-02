---
title: "Một dãy thay cho hai dãy"
source: content/T6-class-field-theory/01-tate-cohomology/01-tcoh-opening.md
source_hash: "bfabcec9"
translator: agent
reviewed_by: ""
---

Chuẩn từ $\mathbb{C}$ xuống $\mathbb{R}$ là $N(z) = z\bar z = \lvert z \rvert^2$. Các giá trị của nó trên $\mathbb{C}^\times$ là đúng các số thực dương. Vậy thương $\mathbb{R}^\times/N(\mathbb{C}^\times)$ có hai phần tử, các lớp của $1$ và $-1$. Lý thuyết trường lớp nói rằng nhóm hai phần tử này là nhóm Galois của $\mathbb{C}/\mathbb{R}$. Điều tương tự đúng với mọi mở rộng abel hữu hạn của một trường địa phương. Bước đầu tiên là nhìn một thương như vậy như một nhóm đối đồng điều.

Cho $G = \{1, \tau\}$ là nhóm Galois, với $\tau$ là phép liên hợp phức. Khi đó $G$ tác động lên môđun $M = \mathbb{C}^\times$, và nhóm bất biến là $M^G = \mathbb{R}^\times$. Chuẩn là $z \mapsto z \cdot \tau(z)$, tích lấy trên nhóm. Trong cách viết cộng của môđun, nó là tác động của phần tử
$$ N_G = \sum_{g \in G} g \in \mathbb{Z}[G] . $$ {#eq:tcoh-norm-element}
Vậy thương ở trên là $M^G/N_GM$. Để có một ví dụ thứ hai, cho $G$ là nhóm cyclic cấp $n$ và cho $M = \mathbb{Z}$ với tác động tầm thường. Mỗi $g$ tác động như ánh xạ đồng nhất, nên $N_G$ là phép nhân với $n$. Ở đây $M^G = \mathbb{Z}$, và $M^G/N_GM = \mathbb{Z}/n\mathbb{Z}$.

Thương này thuộc về đâu? Nó không phải là $H^0(G, M) = M^G$, và nó không phải là $H_0(G, M) = M_G$. Chuẩn nối hai nhóm này. Với mọi $G$-môđun $M$ và mọi $g \in G$ ta có $N_G g = N_G$ và $g N_G = N_G$ trong $\mathbb{Z}[G]$. Đẳng thức thứ nhất nói rằng $N_G$ triệt tiêu mỗi phần tử $gm - m$, nên nó triệt tiêu $I_GM$. Đẳng thức thứ hai nói rằng $G$ cố định $N_Gm$. Vậy $N_G$ cho một ánh xạ
$$ N_G\colon M_G = M/I_GM \to M^G , \qquad m + I_GM \mapsto N_Gm . $$ {#eq:tcoh-norm-map}
Đối hạt nhân của nó là thương $M^G/N_GM$ của ta. Hạt nhân của nó là nhóm $\ker N_G/I_GM$ gồm các lớp của những phần tử có chuẩn bằng $0$.

Bây giờ lấy một dãy khớp ngắn $0 \to A \to B \to C \to 0$ các $G$-môđun. Theo A10, nó cho hai dãy khớp dài. Dãy đồng điều kết thúc ở bên phải với $A_G \to B_G \to C_G \to 0$, và dãy đối đồng điều bắt đầu ở bên trái với $0 \to A^G \to B^G \to C^G$. Các ánh xạ chuẩn @eq:tcoh-norm-map của $A$, $B$ và $C$ đi từ cuối dãy thứ nhất đến đầu dãy thứ hai. Ta có thể nối hai dãy thành một dãy duy nhất, vô hạn về cả hai phía, hay không?

::: example ex:tcoh-opening-join (Môđun dấu của một nhóm cấp hai)
Cho $G = \{1, \tau\}$, và cho $\mathbb{Z}^-$ là $\mathbb{Z}$ với $\tau$ tác động như $-1$. Ánh xạ $1 \mapsto N_G = 1 + \tau$ cho một dãy khớp ngắn
$$ 0 \to \mathbb{Z} \to \mathbb{Z}[G] \to \mathbb{Z}^- \to 0 , $$ {#eq:tcoh-opening-sequence}
vì $\tau$ tác động lên $\mathbb{Z}[G]/\mathbb{Z}N_G$ như $-1$. Các nhóm đối bất biến là $\mathbb{Z}$, $\mathbb{Z}$ và $\mathbb{Z}/2$, và các ánh xạ giữa chúng là phép nhân với $2$ và phép chiếu. Các nhóm bất biến là $\mathbb{Z}$, $\mathbb{Z}N_G$ và $0$. Ba ánh xạ chuẩn là phép nhân với $2$ trên $\mathbb{Z}$, đẳng cấu $\mathbb{Z} \to \mathbb{Z}N_G$ với $1 \mapsto N_G$, và ánh xạ không từ $\mathbb{Z}/2$ vào $0$.

Vậy các hạt nhân của các ánh xạ chuẩn là $0$, $0$ và $\mathbb{Z}/2$, và các đối hạt nhân là $\mathbb{Z}/2$, $0$ và $0$. Hạt nhân của ánh xạ thứ ba là $\mathbb{Z}^-/2\mathbb{Z}^-$, và đối hạt nhân của ánh xạ thứ nhất là $\mathbb{Z}/2\mathbb{Z}$. Cả hai nhóm đều có hai phần tử. Một dãy nối hai dãy dài phải có một đẳng cấu từ nhóm thứ nhất trong hai nhóm này lên nhóm thứ hai. Đó là một ánh xạ từ một hạt nhân vào một đối hạt nhân, như trong bổ đề con rắn.
:::

Câu trả lời là có, và mục tiếp theo làm điều đó bằng tay ở các bậc $-1$ và $0$. Trong Mục 3 ta dựng các phức cho mọi bậc cùng một lúc. Công cụ chính là một giải thức của $\mathbb{Z}$ vô hạn về cả hai phía, với chuẩn ở giữa (@fig:tcoh-complete). Sau đó các mục tiếp theo tính toán với các nhóm mới. Một môđun $\mathbb{Z}[G] \otimes A$ không có đối đồng điều ở bậc nào. Ta dùng điều này để dịch chuyển số chiều. Với một nhóm cyclic, các nhóm lặp lại với chu kỳ $2$, và ví dụ ở trên đã cho thấy quy luật này.

::: check chk:tcoh-opening
1. Cho $G$ là nhóm cyclic cấp $n$. Tìm hạt nhân và đối hạt nhân của ánh xạ chuẩn @eq:tcoh-norm-map với $M = \mathbb{Z}$ có tác động tầm thường, và với $M = \mathbb{Z}/n$ có tác động tầm thường.
2. Trong @ex:tcoh-opening-join, chỉ ra rằng $\tau$ tác động lên $\mathbb{Z}[G]/\mathbb{Z}N_G$ như $-1$, và tìm ánh xạ chuẩn của $\mathbb{Z}^-$.
3. Cho $G$ tác động lên $M = \mathbb{Z}[G]$ bằng phép nhân bên trái. Chỉ ra rằng ánh xạ chuẩn @eq:tcoh-norm-map là một đẳng cấu.
:::
