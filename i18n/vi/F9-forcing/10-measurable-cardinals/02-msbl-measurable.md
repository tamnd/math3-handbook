---
title: "Bản số đo được"
source: content/F9-forcing/10-measurable-cardinals/02-msbl-measurable.md
source_hash: "30657b8a"
translator: agent
reviewed_by: ""
---

Một siêu lọc đóng với các giao đếm được có thể đóng với cả những giao lớn hơn nhiều. Ta đặt cho tính chất này một tên gọi có chứa một bản số.

::: definition def:msbl-measurable (Bản số đo được)
Cho $\kappa$ là một bản số vô hạn và $U$ là một siêu lọc trên một tập $S$. Ta gọi $U$ là một **siêu lọc κ-đầy đủ** nếu $\bigcap_{i \in I} A_i \in U$ với mỗi họ $(A_i)_{i \in I}$ các tập thuộc $U$ có $|I| < \kappa$.

Một bản số *không đếm được* $\kappa$ là một **bản số đo được** nếu có một siêu lọc không chính $\kappa$-đầy đủ trên $\kappa$.
:::

Trong định nghĩa của tính $\kappa$-đầy đủ, ta được lấy giao của ít hơn $\kappa$ tập, chứ không được lấy giao của $\kappa$ tập. Mỗi siêu lọc đều là $\aleph_0$-đầy đủ, vì nó đóng với các giao hữu hạn. “Đóng với các giao đếm được” có cùng nghĩa với “$\aleph_1$-đầy đủ”. Ta cũng gọi tính chất này là *đầy đủ đếm được*. Với một tập $A \in U$, ta nói rằng $A$ là một tập *lớn*, hay $A$ có độ đo $1$. Các tập không thuộc $U$ có độ đo $0$.

Theo các luật De Morgan, một siêu lọc $U$ là $\kappa$-đầy đủ khi và chỉ khi hợp của ít hơn $\kappa$ tập có độ đo $0$ luôn có độ đo $0$ (@exr:msbl-small-unions). Ta chủ yếu dùng dạng sau:

*Nếu một tập lớn được cắt thành ít hơn* $\kappa$ *phần, thì có đúng một phần là tập lớn.*

Có một phần là tập lớn, vì nếu mọi phần đều có độ đo $0$ thì hợp của chúng cũng có độ đo $0$. Không thể có hai phần cùng là tập lớn, vì chúng rời nhau.

Không định lý nào của ZFC nói rằng có một bản số đo được. Phần còn lại của mục này cho thấy lý do: một bản số như vậy là không đạt tới được.

## Bản số nhỏ nhất mang một siêu lọc đầy đủ đếm được

Câu hỏi của Ulam chỉ đòi hỏi các giao đếm được. Nhưng bản số nhỏ nhất mà câu trả lời là “có” cho ta nhiều hơn hẳn.

::: proposition prop:msbl-least (Bản số nhỏ nhất như vậy là đo được)
Giả sử có một tập mang một siêu lọc không chính đầy đủ đếm được. Cho $\kappa$ là lực lượng nhỏ nhất của một tập như vậy. Khi đó mỗi siêu lọc không chính đầy đủ đếm được trên $\kappa$ đều là $\kappa$-đầy đủ. Vậy $\kappa$ là một bản số đo được.
:::

::: proof
Theo Mục 10.1, $\kappa$ không đếm được. Cho $U$ là một siêu lọc không chính đầy đủ đếm được trên $\kappa$. Giả sử $U$ không phải là $\kappa$-đầy đủ. Khi đó có $\gamma < \kappa$ và các tập $N_\alpha$ có độ đo $0$ với $\alpha < \gamma$ sao cho $N = \bigcup_{\alpha < \gamma} N_\alpha$ có độ đo $1$. Ta định nghĩa $f : \kappa \to \gamma$ như sau. Nếu $\xi \in N$, thì $f(\xi)$ là số $\alpha$ nhỏ nhất với $\xi \in N_\alpha$. Nếu $\xi \notin N$, thì $f(\xi) = 0$. Tập $f^{-1}(\{\alpha\})$ nằm trong $N_\alpha$ nếu $\alpha > 0$, và nằm trong $N_0 \cup (\kappa \setminus N)$ nếu $\alpha = 0$. Vậy tập này có độ đo $0$ trong cả hai trường hợp.

Đặt $D = \{X \subseteq \gamma : f^{-1}(X) \in U\}$. Phép lấy nghịch ảnh giữ các phần bù và các giao, nên $D$ là một siêu lọc đầy đủ đếm được trên $\gamma$. Siêu lọc này không chứa tập một phần tử nào, nên nó không chính. Vậy một tập có ít hơn $\kappa$ phần tử mang một siêu lọc như vậy. Điều đó trái với cách chọn $\kappa$.
:::

Chứng minh này đã chuyển một siêu lọc từ $\kappa$ sang $\gamma$ dọc theo ánh xạ $f$. Siêu lọc $D$ là *ảnh* của $U$ qua $f$. Ta sẽ gặp lại nó trong mục sau.

Vậy nếu câu trả lời cho câu hỏi của Ulam với hai giá trị là có, thì có một bản số đo được, và lực lượng nhỏ nhất của một tập như vậy là một bản số đo được. Nếu không có bản số đo được nào, thì câu trả lời là “không” đối với mọi tập.

## Một bản số đo được là không đạt tới được

Ta cố định một siêu lọc không chính $\kappa$-đầy đủ $U$ trên $\kappa$. Mỗi tập $\{\xi\}$ có độ đo $0$. Một tập $A \subseteq \kappa$ với $|A| < \kappa$ là hợp của ít hơn $\kappa$ tập như vậy. Vậy tập này cũng có độ đo $0$, và mỗi tập lớn có đúng $\kappa$ phần tử.

::: theorem thm:msbl-inaccessible (Các bản số đo được là không đạt tới được)
Mỗi bản số đo được là một bản số không đạt tới được.
:::

::: proof
Cho $\kappa$ và $U$ như trên. Theo định nghĩa, $\kappa$ không đếm được.

*Bản số $\kappa$ chính quy.* Nếu không, thì $\kappa = \bigcup_{\alpha < \gamma} A_\alpha$ với $\gamma < \kappa$ và $|A_\alpha| < \kappa$ với mỗi $\alpha$. Mỗi $A_\alpha$ có độ đo $0$. Vì $U$ là $\kappa$-đầy đủ và số các tập này nhỏ hơn $\kappa$, hợp của chúng, tức là $\kappa$, có độ đo $0$. Điều đó sai.

*Bản số $\kappa$ là giới hạn mạnh.* Giả sử $\lambda < \kappa$ là một bản số với $2^\lambda \ge \kappa$. Khi đó ta có thể chọn $\kappa$ hàm khác nhau $s_\xi : \lambda \to 2$ với $\xi < \kappa$. Với mỗi $\alpha < \lambda$, tập $\kappa$ là hợp rời của hai tập
$$ \{\xi < \kappa : s_\xi(\alpha) = 0\} \quad \text{và} \quad \{\xi < \kappa : s_\xi(\alpha) = 1\} . $$ {#eq:msbl-decision}
Đúng một trong hai tập là tập lớn. Gọi tập đó là $A_\alpha$, và gọi $t(\alpha) \in \{0, 1\}$ là giá trị ứng với tập đó. Như vậy ta được một hàm $t : \lambda \to 2$. Tập $A = \bigcap_{\alpha < \lambda} A_\alpha$ là giao của $\lambda < \kappa$ tập lớn, nên $A$ là tập lớn. Nhưng $\xi \in A$ có nghĩa là $s_\xi(\alpha) = t(\alpha)$ với mọi $\alpha < \lambda$, tức là $s_\xi = t$. Có nhiều nhất một $\xi$ với tính chất này. Vậy $A$ có nhiều nhất một phần tử, và do đó có độ đo $0$. Đây là một mâu thuẫn.
:::

Phần thứ hai của chứng minh là một chuyến đi trong cây mọi dãy các số không và số một có độ dài không vượt quá $\lambda$. @fig:msbl-inaccessible cho thấy chuyến đi này. Tại mỗi đỉnh, siêu lọc quyết định ta đi sang trái hay sang phải. Chuyến đi có $\lambda$ bước, và sau tất cả các bước đó, tập còn lại vẫn là tập lớn. Nhưng tập này chỉ gồm một nhánh.

::: figure fig:msbl-inaccessible {fig=f9-msbl-inaccessible width=0.75}
Các tầng đầu tiên của cây các quyết định. Mỗi $\xi < \kappa$ là một nhánh $s_\xi$. Ở mỗi bước, một trong hai nửa là tập lớn, và đường đậm $t$ đi về phía đó. Sau $\lambda < \kappa$ bước, các điểm vẫn còn nằm trên đường này tạo thành một tập lớn, nhưng tất cả chúng có cùng một nhánh.
:::

Ngoài nhận xét về các tập nhỏ, chứng minh đã dùng tính đầy đủ hai lần. Đối với tính chính quy, tính chất này được dùng cho $\gamma = \operatorname{cf} \kappa$ tập, còn đối với tính giới hạn mạnh, nó được dùng cho $\lambda$ tập. Cả hai số này đều nhỏ hơn $\kappa$, và ta không cần gì hơn.

Theo @prop:gchl-inaccessible-strength, nếu ZFC phi mâu thuẫn, thì ZFC không chứng minh được rằng có một bản số không đạt tới được. Vậy ZFC không chứng minh được rằng có một bản số đo được. Ta cũng không thể hy vọng chứng minh trong ZFC rằng nếu ZFC phi mâu thuẫn thì sự tồn tại của một bản số đo được cũng phi mâu thuẫn. Mỗi lần dùng một bản số đo được là dùng một giả thiết. Ta viết giả thiết đó trong phát biểu của định lý.

::: pitfall
Ở đây “đo được” là một tính chất của một bản số, không phải của một tập số thực. Một bản số đo được $\kappa$ lớn hơn continuum rất nhiều, vì $2^{\aleph_0} < \kappa$. Vậy một độ đo hai giá trị thuộc loại này không bao giờ là một độ đo trên $[0, 1]$. Đối với các độ đo có thể nhận mọi giá trị trong $[0, 1]$ thì khác, như @exr:msbl-real-valued cho thấy.
:::

Bản số không đạt tới được nhỏ nhất có phải là bản số đo được không? Trong ba mươi năm, không ai trả lời được. Câu trả lời là không. Theo @prop:msbl-many-inaccessibles, dưới một bản số đo được $\kappa$ có $\kappa$ bản số không đạt tới được. Để chứng minh, ta cần một siêu lọc tốt hơn, hoặc một phép nhúng.

::: check chk:msbl-measurable
1. Siêu lọc chính $\langle \{0\} \rangle$ trên $\omega_1$ có phải là $\aleph_7$-đầy đủ không? Vì sao định nghĩa của bản số đo được có chữ “không chính”?
2. Cho $\kappa$ là một bản số đo được với siêu lọc $U$, và cho $\kappa = \bigcup_{n \in \omega} B_n$. Bạn biết gì về các tập $B_n$?
3. Cho $U$ là một siêu lọc không chính $\kappa$-đầy đủ trên $\kappa$. Chỉ ra rằng $U$ không phải là $\kappa^+$-đầy đủ.
4. Nếu $U$ chỉ là $\aleph_1$-đầy đủ, thì chứng minh rằng $\kappa$ là giới hạn mạnh không còn đúng ở chỗ nào với $\kappa = \omega_1$ và $\lambda = \omega$? (Nếu bạn không tìm được chỗ nào, thì suy ra điều gì?)
:::
