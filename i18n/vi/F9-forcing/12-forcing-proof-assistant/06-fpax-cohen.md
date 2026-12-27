---
title: "Định lý Cohen ở dạng này"
source: content/F9-forcing/12-forcing-proof-assistant/06-fpax-cohen.md
source_hash: "861cbffb"
translator: agent
reviewed_by: ""
---

Lấy một điểm $x$ của không gian $2^{\omega_2 \times \omega}$. Đó là một bảng có $\omega_2$ hàng và $\omega$ cột, được điền bằng các số không và số một. Cho $U_{\alpha, n}$ là tập mọi bảng có số $1$ ở hàng $\alpha$ và cột $n$. Bây giờ hãy đọc một tập các bảng như một giá trị chân lý. Giá trị của “số $n$ thuộc số thực thứ $\alpha$” là tập $U_{\alpha, n}$. Khi nào số thực thứ $\alpha$ và số thực thứ $\beta$ bằng nhau? Giá trị này là một tập mở gồm những bảng mà trong đó hai hàng trùng nhau ở mọi nơi. Với mỗi tập mở khác rỗng, có một danh sách hữu hạn các ô cho trước sao cho mọi bảng khớp với danh sách này đều thuộc tập mở đó. Vậy tập mở đó không thể chỉ gồm những bảng có hai hàng trùng nhau. Giá trị này là $0$. Ta có $\omega_2$ tên của các số thực, và với hai tên bất kỳ trong số đó, câu “hai số thực này khác nhau” có giá trị $1$.

Đây là nửa thứ nhất của chứng minh của Cohen. Trong nửa thứ hai, các bản số phải vẫn là bản số, như trong Mục 6.3.

## Đại số và các phản xích của nó

Đặt $X = 2^{\omega_2 \times \omega}$ với tôpô tích (@def:tych-cantor-cube), và đặt $\mathbb{B} = \operatorname{RO}(X)$. Với một điều kiện $p \in \operatorname{Fn}(\omega_2 \times \omega, 2)$, đặt $[p] = \{x \in X : p \subseteq x\}$. Các tập này vừa mở vừa đóng, chúng khác rỗng, và chúng tạo thành một cơ sở của tôpô. Ta làm việc trong $\mathbf{V}$, và $\omega_1$ và $\omega_2$ là các bản số của $\mathbf{V}$.

Một đại số Boole đầy đủ có ccc nếu mỗi tập các phần tử khác $0$ mà cận dưới lớn nhất của hai phần tử khác nhau bất kỳ là $0$ đều đếm được. Đây là ccc của poset $\mathbb{B}^+$ (@def:cnch-ccc).

::: lemma lem:fpax-ccc (Đại số có ccc)
Đại số $\mathbb{B} = \operatorname{RO}(2^{\omega_2 \times \omega})$ có ccc.
:::

::: proof
Cho $A \subseteq \mathbb{B}$ là một tập các tập mở chính quy khác rỗng, đôi một có giao rỗng. Với mỗi $U \in A$, chọn một điều kiện $p_U$ với $[p_U] \subseteq U$. Với $U \ne V$, ta có $[p_U] \cap [p_V] = \emptyset$. Vậy không có hàm nào mở rộng cả hai điều kiện, và $p_U \perp p_V$. Do đó $U \mapsto p_U$ là đơn ánh, và ảnh của nó là một phản xích của $\operatorname{Fn}(\omega_2 \times \omega, 2)$. Ảnh này đếm được theo @prop:cnch-ccc, là hệ quả của bổ đề hệ Δ.
:::

## Các bản số giữ giá trị 1

Bổ đề tiếp theo là @lem:cnch-approximation với các giá trị trong $\mathbb{B}$. Chứng minh ngắn hơn, vì không có bộ lọc.

::: lemma lem:fpax-ccc-values (Ít giá trị có thể có)
Cho $\mathbb{B}$ là một đại số Boole đầy đủ có ccc. Cho $A$ và $B$ là các tập, cho $f$ là một $\mathbb{B}$-tên, và cho $c \le \lVert f \text{ là một hàm từ } \check{A} \text{ vào } \check{B} \rVert$. Khi đó với mỗi $a \in A$, tập $F(a) = \{b \in B : c \wedge \lVert f(\check{a}) = \check{b} \rVert \ne 0\}$ đếm được.
:::

::: proof
Với $b \in F(a)$, đặt $u_b = c \wedge \lVert f(\check{a}) = \check{b} \rVert$. Cho $b \ne b'$. Một hàm chỉ có một giá trị tại mỗi vị trí, nên $u_b \wedge u_{b'} \le \lVert \check{b} = \check{b}' \rVert = 0$ theo @thm:fpax-boolean-soundness và @lem:fpax-check. Vậy các $u_b$ khác $0$ và đôi một rời nhau. Theo ccc, chỉ có đếm được phần tử như vậy.
:::

::: proposition prop:fpax-cardinals (Các bản số với giá trị 1)
Cho $\mathbb{B}$ là một đại số Boole đầy đủ có ccc, và cho $\kappa$ là một bản số vô hạn. Khi đó $\lVert \check{\kappa} \text{ là một bản số} \rVert = 1$. Hai câu “$\check{\omega}_1$ là bản số không đếm được đầu tiên” và “$\check{\omega}_2$ là bản số không đếm được thứ hai” có giá trị $1$.
:::

::: proof
*Khẳng định thứ nhất.* Các câu “$x$ là một số thứ tự” và “$x = \omega$” là $\Delta_0$. Vậy theo @lem:fpax-check, khẳng định đúng với $\kappa = \omega$, và với $\kappa > \omega$, câu “$\check{\kappa}$ là một số thứ tự” có giá trị $1$. Giả sử câu “$\check{\kappa}$ là một bản số” có giá trị nhỏ hơn $1$. Khi đó câu “có một hàm từ một $\delta \in \check{\kappa}$ nào đó lên $\check{\kappa}$” có giá trị khác $0$. Giá trị này là một cận trên nhỏ nhất trên các $\check{\delta}$ với $\delta < \kappa$ và trên mọi tên $g$. Vậy có một $\delta < \kappa$ và một tên $g$ sao cho $c = \lVert g \text{ là một hàm từ } \check{\delta} \text{ lên } \check{\kappa} \rVert$ khác $0$. Lấy các tập đếm được $F(a) \subseteq \kappa$ của @lem:fpax-ccc-values với $a \in \delta$. Hợp của các tập này có nhiều nhất là $|\delta| \cdot \aleph_0 < \kappa$ phần tử (@thm:crd-union-bound). Vậy có một $\gamma < \kappa$ không thuộc tập nào trong số đó. Vì $g$ là một hàm lên $\check{\kappa}$, ta có $c \le \lVert \exists x \in \check{\delta}\ g(x) = \check{\gamma} \rVert = \bigvee_{a \in \delta} \lVert g(\check{a}) = \check{\gamma} \rVert$. Nhưng $c \wedge \lVert g(\check{a}) = \check{\gamma} \rVert = 0$ với mỗi $a$, vì $\gamma \notin F(a)$. Theo luật cho cận trên nhỏ nhất, $c = 0$. Điều này mâu thuẫn với cách chọn $c$.

*Khẳng định thứ hai.* Cho $0 < \alpha < \omega_1$. Trong $\mathbf{V}$ có một hàm $h$ từ $\omega$ lên $\alpha$. Câu “$h$ là một hàm từ $\omega$ lên $\alpha$” là $\Delta_0$, nên câu “$\check{h}$ là một hàm từ $\check{\omega}$ lên $\check{\alpha}$” có giá trị $1$. Do đó câu “mỗi số thứ tự nhỏ hơn $\check{\omega}_1$ là đếm được, và $\check{\omega}_1$ là một bản số không đếm được” có giá trị $1$. Tương tự, mỗi số thứ tự $\alpha$ với $0 < \alpha < \omega_2$ là ảnh của $\omega_1$, nên giữa $\check{\omega}_1$ và $\check{\omega}_2$ không có bản số nào.
:::

Trong Mục 6.3, hàm $F$ được tìm trong $M$, và các hợp được đếm trong $M$. Ở đây mọi thứ đều ở trong $\mathbf{V}$, và cụm từ “trong $M[G]$” đã trở thành “với giá trị $c$”.

## CH có giá trị 0

::: theorem thm:fpax-cohen (Định lý Cohen với giá trị Boole)
Đặt $\mathbb{B} = \operatorname{RO}(2^{\omega_2 \times \omega})$. Trong $\mathbf{V}^{\mathbb{B}}$, câu $2^{\aleph_0} \ge \aleph_2$ có giá trị $1$, và CH có giá trị $0$.
:::

::: proof
*Tên cho các số thực.* Các tập $U_{\alpha, n}$ vừa mở vừa đóng, nên chúng thuộc $\mathbb{B}$. Với $\alpha < \omega_2$, đặt $c_\alpha = \{(\check{n}, U_{\alpha, n}) : n < \omega\}$. Theo @lem:fpax-check, $\lVert \check{n} \in c_\alpha \rVert = \bigvee_m U_{\alpha, m} \wedge \lVert \check{n} = \check{m} \rVert = U_{\alpha, n}$. Ta cũng có $\lVert c_\alpha \subseteq \check{\omega} \rVert = 1$.

*Các hàng khác nhau.* Cho $\alpha \ne \beta$ và đặt $u = \lVert c_\alpha = c_\beta \rVert$. Với mỗi $n$, phần 5 của @prop:fpax-bvm-equality cho $u \wedge U_{\alpha, n} \le U_{\beta, n}$ và $u \wedge U_{\beta, n} \le U_{\alpha, n}$. Vậy mỗi bảng $x \in u$ thỏa mãn $x(\alpha, n) = x(\beta, n)$, với mọi $n$. Giả sử $u \ne \emptyset$. Khi đó $[p] \subseteq u$ với một điều kiện $p$ nào đó. Vì $p$ hữu hạn, có một $n$ sao cho $(\alpha, n)$ và $(\beta, n)$ không thuộc $\operatorname{dom}(p)$. Vậy có một $x \in [p]$ với $x(\alpha, n) = 0$ và $x(\beta, n) = 1$, mâu thuẫn. Do đó $u = 0$.

*Gộp thành một hàm.* Đặt $C = \{(\operatorname{op}(\check{\alpha}, c_\alpha), 1) : \alpha < \omega_2\}$. Như trong chứng minh cho tiên đề chọn, câu “$C$ là một hàm trên $\check{\omega}_2$” có giá trị $1$. Các giá trị của hàm này là các tập con của $\check{\omega}$. Câu “$C$ là đơn ánh” có giá trị $1$, vì $\lVert c_\alpha = c_\beta \rVert = 0$ với $\alpha \ne \beta$.

*Kết thúc.* Theo @prop:fpax-cardinals, câu “$\check{\omega}_2$ là bản số không đếm được thứ hai” có giá trị $1$. Vậy câu “có một đơn ánh từ bản số không đếm được thứ hai vào $\mathcal{P}(\omega)$” có giá trị $1$. Câu này là $2^{\aleph_0} \ge \aleph_2$, và cùng với các tiên đề của ZFC, nó kéo theo $\neg$CH. Theo @thm:fpax-bvm-zfc và @thm:fpax-boolean-soundness, $\lVert \neg \mathrm{CH} \rVert = 1$. Vậy $\lVert \mathrm{CH} \rVert = 0$.
:::

::: corollary cor:fpax-cohen (Không chứng minh được CH)
Nếu ZFC phi mâu thuẫn, thì ZFC không chứng minh được CH.
:::

::: proof
Chứng minh của @thm:fpax-cohen là một chứng minh trong ZFC, và $0 \ne 1$ trong $\mathbb{B}$. Hãy dùng @cor:fpax-independence.
:::

Đây là một nửa của @thm:cnch-independence. Ba thứ đã biến mất: $M$, $G$ và tính định nghĩa được của forcing trong $M$. Ba thứ vẫn còn: bổ đề hệ Δ, việc đếm các giá trị có thể có, và các điều kiện chỉ nhìn thấy hữu hạn vị trí. Ba thứ này là phần toán học của định lý Cohen, và @fig:fpax-cohen-map cho thấy chúng khớp với nhau như thế nào.

::: figure fig:fpax-cohen-map {fig=f9-fpax-cohen-map width=0.95}
Các bổ đề của chứng minh và các mục chứa chúng. Cột bên trái là chuỗi suy luận cho các bản số, bắt đầu từ bổ đề hệ Δ. Hai hộp “các tiên đề” và “tính đúng đắn” là phần logic, và phần này giống nhau đối với mọi câu khác.
:::

## Một bản đồ của dự án trong Lean 3

Han và van Doorn [@han2020] đã hình thức hóa chứng minh này trong Lean 3. Chúng tôi đã đọc kho mã công khai của dự án Flypitch của họ [@flypitch2024] vào ngày 25 tháng 12 năm 2026. Thư mục `src` của kho mã có 31 tệp với 22499 dòng. Bảng sau nêu tên các tệp ứng với các bước của chương này.

| tệp | số dòng | nội dung | chỗ tương ứng trong cuốn này |
|---|---|---|---|
| `fol`, `zfc`, `zfc_expanded` | 3779 | các công thức, các phép suy dẫn, các tiên đề | Mục 12.3 |
| `pSet_ordinal` | 1391 | các số thứ tự như các cây | Mục 12.2 |
| `bfol` | 1238 | tính đúng đắn với các giá trị | @thm:fpax-boolean-soundness |
| `bvm`, `bvm_extras`, `bvm_extras2` | 6015 | các tên, giá trị của chúng, các tiên đề | Mục 12.4 và Mục 12.5 |
| `regular_open_algebra`, `cantor_space` | 1168 | đại số và ccc của nó | @lem:fpax-ccc |
| `set_theory` | 713 | bổ đề hệ Δ | @lem:cnch-delta-system |
| `forcing` | 567 | $\omega_2$ số thực khác nhau, $\neg$CH | @thm:fpax-cohen |
| `collapse`, `forcing_CH` | 1561 | một đại số thứ hai, cho CH | Mục 6.6 |
| `summary` | 96 | phát biểu cuối cùng | @def:fpax-independence-statement |

Tệp chứa định lý là một trong những tệp nhỏ. Phần lớn công việc nằm ở mô hình của các tên: hơn 6000 dòng cho giá trị của các phát biểu như “$x$ là một hàm”.

Với nửa kia, “ZFC không chứng minh được $\neg$CH”, dự án không dùng $\mathbf{L}$. Dự án lấy một đại số thứ hai, ứng với các hàm bộ phận đếm được từ $\omega_1$ đến $\mathcal{P}(\omega)$, và chỉ ra rằng CH có giá trị $1$. Mục 6.6 làm cùng việc đó với một mô hình $M[G]$.

::: check chk:fpax-cohen
1. Trong chứng minh của @thm:fpax-cohen, với không gian $2^{\omega_2 \times 5}$, có năm cột, lập luận sẽ dừng ở đâu?
2. Giá trị của “$\check{0} \in c_\alpha$ hoặc $\check{0} \in c_\beta$” là gì? Trong giá trị đó có bảng nào với $x(\alpha, 0) = 0$ không?
3. Giả sử $2^{\aleph_0} = \aleph_5$ trong $\mathbf{V}$. Ta biết gì về $2^{\aleph_0}$ trong $\mathbf{V}^{\mathbb{B}}$?
4. Bổ đề nào của mục này sai đối với poset $\operatorname{Fn}(\omega, \omega_1)$, và giá trị của “$\check{\omega}_1$ đếm được” đối với bổ sung đầy đủ của poset này là gì?
:::
