---
title: "Sự chia và sự rẽ nhánh"
source: content/F8-model-theory/12-stability-forking/06-stbl-forking.md
source_hash: "aeb2bac4"
translator: agent
reviewed_by: ""
---

Một kiểu thừa kế không thêm điều gì mới vào một kiểu trên một mô hình. Bây giờ ta tìm một điều kiện mà một công thức riêng lẻ có thể vi phạm, và có nghĩa trên mỗi tập $A$. Ý tưởng là đếm các bản sao. Một công thức $\varphi(x, b)$ nói nhiều điều về $x$ trên $A$ nếu có vô hạn bản sao của $b$ trên $A$ mà các tập tương ứng không có điểm chung.

Ta làm việc trong mô hình lớn $\mathbb{U}$ của $T$. Các bộ và các tập nhỏ đều ở trong $\mathbb{U}$.

::: definition def:stbl-dividing (Sự chia)
Cho $\varphi(x, y)$ là một công thức, $b$ là một bộ và $A$ là một tập nhỏ. Công thức $\varphi(x, b)$ *chia trên* $A$ nếu có một dãy $(b_i)_{i \in \mathbb{N}}$ không phân biệt được trên $A$, với $b_0 = b$, sao cho tập $\{\varphi(x, b_i) : i \in \mathbb{N}\}$ không có nghiệm trong $\mathbb{U}$. Tính chất này gọi là **sự chia** (dividing).
:::

Mô hình $\mathbb{U}$ bão hòa, nên một số hữu hạn công thức trong các $\varphi(x, b_i)$ đã không có nghiệm chung. Vì dãy không phân biệt được, có một số $k$ sao cho không có $k$ công thức nào trong số đó có nghiệm chung. Một công thức không có nghiệm nào thì chia trên mọi tập: lấy $b_i = b$ với mọi $i$.

::: example ex:stbl-dividing-classes (Đẳng thức và các lớp)
Trong một tập vô hạn không có cấu trúc, $x = b$ chia trên $A$ khi và chỉ khi $b \notin A$. Nếu $b \notin A$, lấy các phần tử khác nhau $b_0 = b, b_1, b_2, \dots$ ở ngoài $A$. Dãy này không phân biệt được trên $A$, vì các hoán vị của $\mathbb{U}$ là các tự đẳng cấu. Không có $x$ nào bằng hai phần tử trong số đó. Nếu $b \in A$, thì $b_i = b$ với mọi $i$ trong mỗi dãy không phân biệt được trên $A$, và $b$ là một nghiệm.

Cho $E$ là một quan hệ tương đương có vô hạn lớp, tất cả đều vô hạn. Công thức $x \mathrel{E} b$ chia trên $A$ khi và chỉ khi lớp của $b$ không chứa phần tử nào của $A$. Chứng minh cũng như vậy, với các phần tử $b_i$ thuộc các lớp khác nhau không chứa phần tử nào của $A$.
:::

::: example ex:stbl-dividing-lines (Các đường thẳng trong mặt phẳng trên các số phức)
Cho $M$ là trường các số đại số trong $\mathbb{C}$, và cho $b, b'$ là các số phức độc lập đại số. Xét đường thẳng $x_2 = b x_1 + b'$ với tham số $(b, b')$. Lấy vô hạn cặp $(b_i, b'_i)$ mà mọi thành phần độc lập đại số, bắt đầu bằng $(b, b')$. Theo @prop:mtyp-prime-ideals, một dãy như vậy không phân biệt được trên $M$. Ba đường thẳng bất kỳ trong số này không có điểm chung. Nếu $x$ nằm trên ba đường thẳng ấy, thì định thức của các hàng $(b_i, 1, b'_i)$ với ba chỉ số $i$ này sẽ bằng $0$. Đây là một hệ thức đa thức giữa các thành phần. Vậy công thức này chia trên $M$.

Đường thẳng $x_2 = b x_1$ không chia trên $M$. Nó chứa điểm $(0, 0)$, và mỗi đường thẳng $x_2 = b_i x_1$ cũng vậy. @fig:stbl-dividing cho thấy cả hai họ.
:::

::: figure fig:stbl-dividing {fig=f8-stbl-dividing width=0.9}
Bên trái là sáu đường thẳng của họ thứ nhất. Hai đường thẳng bất kỳ trong số đó cắt nhau, và không có ba đường thẳng nào có điểm chung. Bên phải là sáu đường thẳng của họ thứ hai, với một điểm chung có tọa độ đại số. Hình vẽ cho thấy các đường thẳng thực, và chỉ sáu trong vô hạn đường thẳng.
:::

Sự chia có một khuyết điểm. Định nghĩa không cho ta biết rằng phép tuyển của hai công thức chia lại là một công thức chia.

::: definition def:stbl-forking (Sự rẽ nhánh)
Công thức $\varphi(x, b)$ *rẽ nhánh trên* $A$ nếu có các công thức $\psi_1(x, c_1), \dots, \psi_k(x, c_k)$ chia trên $A$, sao cho
$$ \models \forall x \, \big( \varphi(x, b) \to \psi_1(x, c_1) \vee \dots \vee \psi_k(x, c_k) \big) . $$
Một kiểu *rẽ nhánh trên* $A$, hoặc *chia trên* $A$, nếu nó chứa một công thức có tính chất ấy. Tính chất này gọi là **sự rẽ nhánh** (forking).
:::

Một công thức chia thì cũng rẽ nhánh, với $k = 1$. Cái lợi là như sau. Cho $q(x)$ là một kiểu bộ phận trên $B$, đóng đối với phép hội, không rẽ nhánh trên $A \subseteq B$. Khi đó nó là tập con của một kiểu đầy đủ trên $B$ không rẽ nhánh trên $A$. Thật vậy, trong trường hợp ngược lại, $q$ cùng với các phủ định của mọi $\mathcal{L}(B)$-công thức rẽ nhánh trên $A$ sẽ không có nghiệm chung. Theo tính compact, từ một công thức nào đó của $q$ sẽ suy ra một phép tuyển của các công thức rẽ nhánh, nên chính công thức ấy sẽ rẽ nhánh.

## Trên một mô hình trong một lý thuyết ổn định

Trên một mô hình của một lý thuyết ổn định, cả hai khái niệm có một ý nghĩa cụ thể. Một công thức chia khi và chỉ khi nó không có nghiệm trong mô hình. Chứng minh cần một dãy tốt gồm các bản sao của $b$.

::: lemma lem:stbl-heir-sequence (Một dãy các kiểu thừa kế thì không phân biệt được)
Cho $\mathfrak{M}$ là một mô hình, cho $b$ là một bộ sao cho $r = \operatorname{tp}(b / M)$ định nghĩa được, và đặt $b_0 = b$. Với mỗi $i \geq 1$, cho $b_i$ thực hiện kiểu thừa kế của $r$ trên $M \cup \{b_0, \dots, b_{i-1}\}$. Khi đó dãy $(b_i)_{i \in \mathbb{N}}$ không phân biệt được trên $M$.
:::

::: proof
Bằng quy nạp theo $n$, ta chỉ ra rằng $(b_{i_0}, \dots, b_{i_n})$ và $(b_0, \dots, b_n)$ có cùng kiểu trên $M$ với mọi $i_0 < \dots < i_n$. Với $n = 0$, cả hai kiểu đều là $r$. Cho $n \geq 1$ và cho $\chi(y_0, \dots, y_n)$ là một $\mathcal{L}(M)$-công thức. Ta xem $y_n$ là đối tượng và các biến khác là tham số. Bộ $b_{i_n}$ thực hiện kiểu thừa kế của $r$ trên một tập chứa $b_{i_0}, \dots, b_{i_{n-1}}$. Vậy theo phần 2 của @lem:stbl-definable-heir
$$ \models \chi(b_{i_0}, \dots, b_{i_n}) \quad \text{khi và chỉ khi} \quad \models d_r \chi(b_{i_0}, \dots, b_{i_{n-1}}) . $$
Theo giả thiết quy nạp, vế phải tương đương với $\models d_r \chi(b_0, \dots, b_{n-1})$. Theo cùng bổ đề ấy, điều này tương đương với $\models \chi(b_0, \dots, b_n)$.
:::

::: theorem thm:stbl-forking-models (Sự rẽ nhánh trên một mô hình)
Cho $T$ ổn định, cho $\mathfrak{M}$ là một mô hình, cho $\varphi(x, y)$ là một $\mathcal{L}(M)$-công thức và $b$ là một bộ trong $\mathbb{U}$. Các khẳng định sau tương đương.

1. Công thức $\varphi(x, b)$ có một nghiệm trong $M$.
2. Công thức $\varphi(x, b)$ không rẽ nhánh trên $M$.
3. Công thức $\varphi(x, b)$ không chia trên $M$.
:::

::: proof
*Từ 1 suy ra 2.* Cho $m$ trong $M$ là một nghiệm, và giả sử từ $\varphi(x, b)$ suy ra $\psi_1(x, c_1) \vee \dots \vee \psi_k(x, c_k)$. Khi đó $\models \psi_j(m, c_j)$ với một $j$ nào đó. Cho $(e_i)$ là một dãy không phân biệt được trên $M$ với $e_0 = c_j$. Mọi $e_i$ có cùng kiểu trên $M$. Vậy $m$ thỏa mãn mỗi $\psi_j(x, e_i)$, và $\psi_j(x, c_j)$ không chia trên $M$. Do đó $\varphi(x, b)$ không rẽ nhánh trên $M$.

*Từ 2 suy ra 3.* Một công thức chia thì cũng rẽ nhánh.

*Từ 3 suy ra 1.* Giả sử $\varphi(x, b)$ không có nghiệm trong $M$ và không chia trên $M$. Kiểu $r = \operatorname{tp}(b / M)$ định nghĩa được, vì $T$ ổn định. Lấy dãy $(b_i)$ của @lem:stbl-heir-sequence với $b_0 = b$. Dãy này không phân biệt được trên $M$, nên các công thức $\varphi(x, b_i)$ có một nghiệm chung. Không có $\varphi(x, b_i)$ nào có nghiệm trong $M$, vì $b_i$ và $b$ có cùng kiểu trên $M$. Và theo @thm:stbl-unique-heir, kiểu của $b_i$ trên $M \cup \{b_0, \dots, b_{i-1}\}$ là một kiểu đối thừa kế của $r$.

Cố định $N$. Ta lần lượt thay $b_N, b_{N-1}, \dots, b_0$ bằng các bộ $m_0, m_1, \dots, m_N$ trong $M$, và trong quá trình đó ta chọn các bộ $a_0, \dots, a_N$ trong $M$. Giả sử đã chọn được $m_j$ và $a_j$ với $j < n$, và giả sử các công thức
$$ \varphi(x, m_0), \dots, \varphi(x, m_{n-1}), \varphi(x, b_0), \dots, \varphi(x, b_{N-n}) $$
có một nghiệm chung. Với $n = 0$, điều này đúng. Phát biểu sau đây về $y$ đúng với $y = b_{N-n}$.

1. Các công thức $\varphi(x, m_j)$ với $j < n$, các công thức $\varphi(x, b_i)$ với $i < N - n$, và công thức $\varphi(x, y)$ có một nghiệm chung.
2. Công thức $\varphi(a_i, y)$ sai với mỗi $i < n$.

Các tham số của phát biểu này thuộc $M \cup \{b_0, \dots, b_{N-n-1}\}$. Kiểu của $b_{N-n}$ trên tập này là một kiểu đối thừa kế, nên có một $y = m_n$ trong $M$ thỏa mãn phát biểu. Nói riêng, $\varphi(x, m_0), \dots, \varphi(x, m_n)$ có một nghiệm chung. Đây là các công thức trên $M$, nên chúng có một nghiệm chung trong $M$. Lấy $a_n$ là một nghiệm như vậy. Bước tiếp theo có thể bắt đầu.

Cuối cùng, $\varphi(a_i, m_j)$ đúng nếu $j \leq i$, theo cách chọn $a_i$, và sai nếu $i < j$, theo cách chọn $m_j$. Vậy $\neg \varphi$ có một bậc thang độ dài $N + 1$. Vì $N$ là tùy ý, $\varphi$ không ổn định, vô lý. (Các tham số của $\varphi$ trong $M$ không gây hại gì, như Mục 12.2 giải thích.)
:::

::: corollary cor:stbl-forking-types (Bốn tên gọi cho một mở rộng)
Cho $T$ ổn định, cho $\mathfrak{M}$ là một mô hình, $M \subseteq B$, và cho $q \in S_n(B)$ là một mở rộng của $p \in S_n(M)$. Các khẳng định sau tương đương: $q$ là một kiểu thừa kế của $p$; $q$ là một kiểu đối thừa kế của $p$; $q$ không chia trên $M$; $q$ không rẽ nhánh trên $M$. Với mỗi $p$ và mỗi $B$, có đúng một $q$ như vậy.
:::

::: proof
Theo @thm:stbl-unique-heir, có đúng một kiểu thừa kế trên $B$, và đó là kiểu đối thừa kế duy nhất. Theo @thm:stbl-forking-models, một công thức của $q$ có một nghiệm trong $M$ khi và chỉ khi nó không chia trên $M$, và khi và chỉ khi nó không rẽ nhánh trên $M$. Vậy ba điều kiện cuối tương đương.
:::

Định lý cần tính ổn định. Trong một thứ tự trù mật không có điểm đầu mút, cho $\mathfrak{M} = (\mathbb{Q}, <)$ và cho $b$ lớn hơn mọi số hữu tỉ. Khi đó $x > b$ không có nghiệm trong $M$. Nhưng nó không chia trên $M$. Với $b_0, b_1, b_2, \dots$ bất kỳ, có một phần tử lớn hơn tất cả các phần tử này, vì $\mathbb{U}$ bão hòa. @exr:stbl-interval tìm ra những khoảng nào chia.

::: check chk:stbl-forking

1. Trong một không gian vectơ vô hạn trên $\mathbb{Q}$, cho $b$ là một vectơ ở ngoài không gian con $A$. Chỉ ra rằng $x = b$ chia trên $A$.
2. Cho $E$ là một quan hệ tương đương có đúng hai lớp, cả hai đều vô hạn. Công thức $x \mathrel{E} b$ có chia trên $\emptyset$ không?
3. Cho $\varphi(x, b)$ chia trên $A$, và cho $A_0 \subseteq A$. Chỉ ra rằng $\varphi(x, b)$ chia trên $A_0$.
:::
