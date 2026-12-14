---
title: Hệ số co giãn thể tích
source: content/A1-linear-algebra/07-determinants/08-volume-scaling.md
source_hash: "5c051f2a"
translator: agent
reviewed_by: ""
---

Ta bắt đầu với diện tích và thể tích, và ta kết thúc cũng với chúng. Một ma trận thực $A$ cỡ $n \times n$ là một ánh xạ $\mathbf{x} \mapsto A\mathbf{x}$ của $\mathbb{R}^n$. Nó đưa hình lập phương đơn vị thành hình hộp dựng trên các cột của $A$, và đưa mọi tập $S$ khác thành một tập $A(S)$, tập hợp các điểm $A\mathbf{x}$ với $\mathbf{x}$ thuộc $S$. Định thức cho biết thể tích thay đổi thế nào.

::: theorem thm:det-volume (Ma trận nhân thể tích với định thức của nó)
Cho $A$ là một ma trận thực cỡ $n \times n$, và $S$ là một tập trong $\mathbb{R}^n$ có thể tích. Khi đó $A(S)$ có thể tích, và
$$ \operatorname{vol} A(S) = |\det A| \operatorname{vol} S . $$ {#eq:volume-scaling}
Nói riêng, hình hộp dựng trên các cột của $A$, và do đó cả hình hộp dựng trên các hàng của nó, có thể tích $|\det A|$.
:::

“Một tập có thể tích” nghĩa là gì, và thể tích của một tập cong là gì, là những câu hỏi thuộc về lý thuyết độ đo trong một tập sách sau. Ở đó định lý được chứng minh cho mọi tập như vậy. Chứng minh trong Lean, được nêu tên trong hộp Lean sau phần chứng minh, dùng lý thuyết đó từ Mathlib và bao quát mọi tập. Ở đây ta chứng minh định lý cho các hộp chữ nhật, tức là các tập $[p_1, q_1] \times \dots \times [p_n, q_n]$ có thể tích bằng tích các độ dài $q_i - p_i$, và giải thích vì sao phần còn lại suy ra từ đó.

::: proof
Trước hết cho $A$ suy biến. Các cột của nó không sinh ra $\mathbb{R}^n$ (@sec:product-rule), nên mọi điểm $A\mathbf{x}$ nằm trong một không gian con có số chiều nhỏ hơn, mà không gian con này có thể tích 0 trong $\mathbb{R}^n$. Cả hai vế của @eq:volume-scaling đều bằng 0.

Bây giờ cho $A$ khả nghịch. Khi đó $A = E_1 \cdots E_k$ với các ma trận sơ cấp, và $A(S) = E_1(E_2(\cdots E_k(S)))$. Theo quy tắc tích, $|\det A| = |\det E_1| \cdots |\det E_k|$. Vậy chỉ cần chứng minh @eq:volume-scaling cho từng ma trận sơ cấp $E$ một, và cho mọi tập có thể tích.

Lấy một hộp chữ nhật $S$. Phép đổi chỗ $P_{ij}$ đổi chỗ tọa độ thứ $i$ và thứ $j$ của mỗi điểm, nên $P_{ij}(S)$ là một hộp chữ nhật có cùng các độ dài cạnh theo một thứ tự khác: thể tích giữ nguyên, và $|\det P_{ij}| = 1$. Phép co giãn $D_i(c)$ nhân tọa độ thứ $i$ với $c$, nên $D_i(c)(S)$ là một hộp chữ nhật có cạnh thứ $i$ được nhân với $|c|$: thể tích được nhân với $|c| = |\det D_i(c)|$. Phép trượt $E_{ij}(c)$ cộng $c x_j$ vào tọa độ thứ $i$ và giữ nguyên các tọa độ khác. Cắt hộp chữ nhật bằng cách cố định mọi tọa độ khác $i$ và $j$. Mỗi lát cắt là một hình chữ nhật trong mặt phẳng $(x_i, x_j)$, và phép trượt biến nó thành một hình bình hành có cùng đáy và cùng chiều cao, do đó có cùng diện tích, như trong @fig:shear-preserves-area. Thể tích của $E_{ij}(c)(S)$ là tổng diện tích các lát cắt này theo các tọa độ còn lại, nên nó bằng thể tích của $S$, và $|\det E_{ij}(c)| = 1$.

Với một tập $S$ tổng quát có thể tích, phủ $\mathbb{R}^n$ bằng một lưới các hình lập phương nhỏ. Các hình lập phương nằm trong $S$ và các hình lập phương có điểm chung với $S$ cho hai hợp của các hộp chữ nhật, một nằm trong $S$ và một bao quanh nó. Thể tích của chúng gần $\operatorname{vol} S$ bao nhiêu cũng được khi lưới đủ mịn. Ánh xạ $E$ đưa chúng thành các tập nằm trong $E(S)$ và bao quanh $E(S)$, và thể tích của các tập này lớn gấp $|\det E|$ lần, vì ảnh của các hình lập phương khác nhau chỉ chồng lên nhau ở biên. Vậy $\operatorname{vol} E(S)$ bằng $|\det E| \operatorname{vol} S$. Làm cho bước cuối cùng này chặt chẽ là công việc của lý thuyết độ đo.
:::

::: lean thm:det-volume
:::

Trong mặt phẳng, @fig:volume-scaling minh họa định lý cho một hình tròn. Ảnh của hình tròn đơn vị qua một ma trận khả nghịch là một hình elip, và diện tích của nó là $|\det A|\,\pi$. Các ô vuông của lưới cho thấy lý do: mỗi ô vuông đơn vị biến thành một hình bình hành có diện tích $|\det A|$, và hình tròn được ghép từ nhiều ô vuông nhỏ.

::: figure fig:volume-scaling {fig=a1-volume-scaling width=0.95}
Một ma trận nhân mọi diện tích với cùng một số. (a) Hình tròn đơn vị trên lưới ô vuông. (b) Ảnh của nó qua $A = \begin{bmatrix} 2 & 1 \\ 0.5 & 1.5 \end{bmatrix}$ là một hình elip trên lưới hình bình hành. Mỗi ô vuông diện tích 1 biến thành một hình bình hành diện tích $\det A = 2.5$, và hình elip có diện tích $2.5\pi \approx 7.85$.
:::

## Định hướng

Giá trị tuyệt đối bỏ qua dấu của $\det A$. Dấu cho biết ánh xạ giữ nguyên định hướng của không gian hay lật nó lại. Trong mặt phẳng, $\det A > 0$ có nghĩa là phép quay từ $A\mathbf{e}_1$ đến $A\mathbf{e}_2$ ngược chiều kim đồng hồ, giống như phép quay từ $\mathbf{e}_1$ đến $\mathbf{e}_2$, còn $\det A < 0$ có nghĩa là ánh xạ tác động như một tấm gương, như trong @fig:determinants-opening. Với mọi số chiều, ta dùng dấu để đặt tên.

::: remark rem:orientation (Định hướng)
Một danh sách có thứ tự gồm $n$ vectơ $\mathbf{v}_1, \dots, \mathbf{v}_n$ trong $\mathbb{R}^n$ là [định hướng dương]{.idx} nếu ma trận có các hàng này có định thức dương, và là [định hướng âm]{.idx} nếu định thức đó âm. Trong $\mathbb{R}^3$, một danh sách định hướng dương còn được gọi là danh sách thuận tay phải. Nếu các vectơ thay đổi liên tục và không bao giờ trở thành phụ thuộc tuyến tính thì định thức thay đổi liên tục và không bao giờ bằng 0, nên nó giữ nguyên dấu.
:::

Đây là dạng chính xác của quy tắc bàn tay phải trong @rem:right-hand. Cho $\mathbf{u} \times \mathbf{v} \neq \mathbf{0}$. Theo @eq:det-triple và @prop:triple-product,
$$ \det \begin{bmatrix} \mathbf{u} \\ \mathbf{v} \\ \mathbf{u} \times \mathbf{v} \end{bmatrix} = \mathbf{u} \cdot (\mathbf{v} \times (\mathbf{u} \times \mathbf{v})) = (\mathbf{u} \times \mathbf{v}) \cdot (\mathbf{u} \times \mathbf{v}) = \lVert \mathbf{u} \times \mathbf{v} \rVert^2 > 0 . $$
Vậy $\mathbf{u}$, $\mathbf{v}$, $\mathbf{u} \times \mathbf{v}$ luôn thuận tay phải, giống như $\mathbf{e}_1$, $\mathbf{e}_2$, $\mathbf{e}_3$. Quy tắc với các ngón tay của bàn tay phải chỉ gọi tên định hướng của $\mathbf{e}_1$, $\mathbf{e}_2$, $\mathbf{e}_3$ trong các hình vẽ của chúng ta.

Bản thân tích có hướng cũng là một định thức. Với mọi $\mathbf{x}$ thuộc $\mathbb{R}^3$, @eq:det-triple cho $\mathbf{x} \cdot (\mathbf{v} \times \mathbf{w}) = \det[\mathbf{x}; \mathbf{v}; \mathbf{w}]$, định thức có các hàng $\mathbf{x}$, $\mathbf{v}$, $\mathbf{w}$. Khai triển nó theo hàng đầu: hệ số của $x_1$, $x_2$, $x_3$ là các phần bù đại số $C_{11}$, $C_{12}$, $C_{13}$, nên đó là các tọa độ của $\mathbf{v} \times \mathbf{w}$. Đây là lý do của cách ghi nhớ
$$ \mathbf{v} \times \mathbf{w} = \begin{vmatrix} \mathbf{e}_1 & \mathbf{e}_2 & \mathbf{e}_3 \\ v_1 & v_2 & v_3 \\ w_1 & w_2 & w_3 \end{vmatrix} , $$
trong đó hàng đầu chứa các vectơ, và khai triển theo hàng đó là ý nghĩa duy nhất của hai gạch đứng.

## Vượt ra ngoài ánh xạ tuyến tính

Một ánh xạ không tuyến tính kéo giãn những chỗ khác nhau theo những hệ số khác nhau. Gần một điểm, một ánh xạ trơn tác động gần giống một ánh xạ tuyến tính, đó là đạo hàm của nó, và đạo hàm này là một ma trận. Định thức của ma trận đó là hệ số co giãn thể tích tại chỗ. Đây là quy tắc đổi biến trong tích phân nhiều biến, chủ đề của một tập sách sau. Thừa số $r$ trong $dx\,dy = r\,dr\,d\theta$ của tọa độ cực là một định thức như vậy.

::: pitfall pit:volume-not-dimension
@thm:det-volume nói về các ma trận cỡ $n \times n$ và thể tích trong $\mathbb{R}^n$. Một ma trận $3 \times 2$ ánh xạ mặt phẳng lên một mặt phẳng trong không gian, và diện tích cũng thay đổi theo một hệ số, nhưng hệ số đó là $\sqrt{\det(A^{\mathsf T}A)}$, không phải một định thức của $A$, vì ma trận này không vuông. Chương 11 sẽ gặp ma trận $A^{\mathsf T}A$.
:::

::: check chk:volume-scaling
1. Một ma trận $A$ có $\det A = -3$. Ảnh của một tam giác diện tích 2 qua $A$ có diện tích bao nhiêu? $A$ có giữ nguyên định hướng không?
2. Tìm diện tích của hình elip $\{(2x, 3y) : x^2 + y^2 \le 1\}$, xem nó là ảnh của hình tròn đơn vị.
3. Danh sách $(1, 0, 0)$, $(0, 0, 1)$, $(0, 1, 0)$ có thuận tay phải không?
:::
