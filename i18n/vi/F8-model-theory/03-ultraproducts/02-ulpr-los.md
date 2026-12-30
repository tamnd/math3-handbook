---
title: "Định lý Łoś và dạng của định lý cho các mở rộng ngôn ngữ"
source: content/F8-model-theory/03-ultraproducts/02-ulpr-los.md
source_hash: "cd0c3df9"
translator: agent
reviewed_by: ""
---

Định lý Łoś nói về các công thức. Mục này chuyển định lý sang các tập và các hàm. Để làm việc đó, ta thêm các ký hiệu vào ngôn ngữ, và ta kiểm tra rằng siêu tích không thay đổi.

## Định lý, viết theo ký hiệu của tập này

Cho $I$ là một tập không rỗng, $U$ là một siêu lọc trên $I$, và $(\mathfrak{M}_i)_{i \in I}$ là một họ các $\mathcal{L}$-cấu trúc. Ngôn ngữ có thể có cỡ tùy ý. Các cấu trúc $\mathfrak{M}_i$ là các *nhân tử*, và $i$ là một *chỉ số*. Miền của siêu tích $\prod_{i \in I} \mathfrak{M}_i / U$ là tập các lớp $[a]$ của các hàm $a \in \prod_{i \in I} M_i$ (@def:lsk-ultraproduct). Với một bộ $a = (a_1, \dots, a_n)$ các hàm như vậy, đặt $a(i) = (a_1(i), \dots, a_n(i))$ và $[a] = ([a_1], \dots, [a_n])$. Với
$$ \lVert \varphi(a) \rVert = \{i \in I : \mathfrak{M}_i \models \varphi(a(i))\} $$
định lý Łoś nói rằng
$$ \prod_{i \in I} \mathfrak{M}_i / U \models \varphi([a]) \iff \lVert \varphi(a) \rVert \in U . $$

Nếu $U$ là siêu lọc chính của $i_0$, thì $[a] = [b]$ nghĩa là $a(i_0) = b(i_0)$, và $[a] \mapsto a(i_0)$ là một đẳng cấu từ siêu tích tới $\mathfrak{M}_{i_0}$. Vậy một siêu lọc chính chỉ trả lại một nhân tử, và không cho gì mới. @exr:ulpr-principal yêu cầu bạn viết ra các chi tiết.

::: definition def:ulpr-ultrapower (Siêu lũy thừa)
Cho $\mathfrak{M}$ là một $\mathcal{L}$-cấu trúc và $U$ là một siêu lọc trên $I$. **Siêu lũy thừa** $\mathfrak{M}^I / U$ là siêu tích của họ có $\mathfrak{M}_i = \mathfrak{M}$ với mỗi $i \in I$. *Ánh xạ đường chéo* $d \colon M \to M^I / U$ đưa $m$ tới lớp của hàm hằng có giá trị $m$.
:::

::: lean def:ulpr-ultrapower
:::

Ánh xạ đường chéo là một phép nhúng sơ cấp (@prop:lsk-diagonal), nên $\mathfrak{M} \equiv \mathfrak{M}^I / U$. Ta thường viết $m$ thay cho $d(m)$, và khi đó $\mathfrak{M} \preccurlyeq \mathfrak{M}^I / U$. Chẳng hạn, một siêu lũy thừa của $(\mathbb{Q}, <)$ lại là một thứ tự tuyến tính trù mật không có điểm đầu mút, và một siêu lũy thừa của một không gian vectơ $V \neq 0$ trên $K$ là một không gian vectơ trên $K$ chứa $V$. Nếu $M$ hữu hạn, thì ánh xạ đường chéo là toàn ánh (@exr:lsk-finite-ultrapower).

## Quên ký hiệu

Cho $\mathcal{L} \subseteq \mathcal{L}'$ là các ngôn ngữ. Nhắc lại rằng thu hẹp $\mathfrak{M}' \restriction \mathcal{L}$ của một $\mathcal{L}'$-cấu trúc có cùng miền và quên các ký hiệu nằm ngoài $\mathcal{L}$ (@def:mstr-expansion). @fig:ulpr-reduct cho thấy hai con đường đi từ một họ các $\mathcal{L}'$-cấu trúc tới một $\mathcal{L}$-cấu trúc.

::: proposition prop:ulpr-reduct (Thu hẹp và siêu tích)
Cho $(\mathfrak{M}'_i)_{i \in I}$ là một họ các $\mathcal{L}'$-cấu trúc, và đặt $\mathfrak{M}_i = \mathfrak{M}'_i \restriction \mathcal{L}$. Khi đó
$$ \Bigl( \prod_{i \in I} \mathfrak{M}'_i / U \Bigr) \restriction \mathcal{L} = \prod_{i \in I} \mathfrak{M}_i / U . $$
:::

::: lean prop:ulpr-reduct
:::

::: figure fig:ulpr-reduct {fig=f8-ulpr-reduct width=0.85}
Cả hai đường đi quanh hình vuông cho cùng một cấu trúc. Các mũi tên sang phải lấy siêu tích, và các mũi tên xuống dưới quên các ký hiệu của $\mathcal{L}'$ không thuộc $\mathcal{L}$. Hình vẽ bỏ qua các phần tử. Các phần tử là như nhau trong cả hai kết quả.
:::

::: proof
Các cấu trúc $\mathfrak{M}'_i$ và $\mathfrak{M}_i$ có cùng miền $M_i$. Quan hệ “$a(i) = b(i)$ với hầu hết $i$ theo $U$” không nhắc tới ký hiệu nào của một ngôn ngữ, nên hai vế có cùng miền. Theo @def:lsk-ultraproduct, nghĩa của một ký hiệu của $\mathcal{L}$ trong một siêu tích chỉ phụ thuộc vào các nghĩa của chính ký hiệu đó trong các nhân tử, và các nghĩa này là như nhau trong $\mathfrak{M}'_i$ và trong $\mathfrak{M}_i$.
:::

Vậy ta có thể đặt tên mới cho các tập, các hàm hoặc các phần tử của các nhân tử, lấy siêu tích, rồi dùng các tên ấy trong siêu tích. Cấu trúc ban đầu không thay đổi.

## Tập và hàm

Cho $D_i \subseteq M_i^k$ với mỗi $i \in I$. Ta viết
$$ \prod_{i \in I} D_i / U = \{ [b] : b(i) \in D_i \text{ theo siêu lọc } U\text{, với hầu hết } i \} . $$
Đây là một tập gồm các bộ $k$ phần tử của siêu tích. Theo phần 3 của @def:lsk-ultraproduct, tập này là nghĩa của một ký hiệu quan hệ mới $R$ trong siêu tích nếu $R$ có nghĩa là $D_i$ trong $\mathfrak{M}_i$. Một tập có dạng này được gọi là *nội tại*.

::: proposition prop:ulpr-definable-sets (Các tập định nghĩa được có siêu tích)
Đặt $\mathfrak{M} = \prod_{i \in I} \mathfrak{M}_i / U$, cho $\varphi(x, y)$ là một $\mathcal{L}$-công thức, và cho $a$ là một bộ các hàm trong $\prod_{i \in I} M_i$ có độ dài của $y$.

1. Nếu $D_i = \varphi(\mathfrak{M}_i, a(i))$ với hầu hết $i$ theo $U$, thì $\prod_{i \in I} D_i / U = \varphi(\mathfrak{M}, [a])$.
2. Với mỗi $i$, cho $f_i \colon D_i \to E_i$ là một hàm, trong đó $D_i \subseteq M_i^k$ và $E_i \subseteq M_i^l$. Khi đó quy tắc $[b] \mapsto [i \mapsto f_i(b(i))]$, với các giá trị tùy ý tại các chỉ số $i$ có $b(i) \notin D_i$, là một hàm $f$ từ $\prod_{i \in I} D_i / U$ tới $\prod_{i \in I} E_i / U$. Hàm $f$ là đơn ánh nếu $f_i$ là đơn ánh với hầu hết $i$ theo $U$, và là toàn ánh nếu $f_i$ là toàn ánh với hầu hết $i$ theo $U$.
:::

::: proof
1. Với hầu hết $i$ theo $U$, phát biểu $b(i) \in D_i$ trùng với $\mathfrak{M}_i \models \varphi(b(i), a(i))$. Theo định lý Łoś, phát biểu thứ hai đúng với hầu hết $i$ theo $U$ khi và chỉ khi $\mathfrak{M} \models \varphi([b], [a])$.
2. Ta mở rộng ngôn ngữ của $\mathfrak{M}_i$ bằng các ký hiệu quan hệ cho $D_i$, cho $E_i$ và cho đồ thị của $f_i$. Một câu $\sigma$ nói rằng quan hệ thứ ba là đồ thị của một hàm từ tập thứ nhất tới tập thứ hai, và các câu khác nói rằng hàm này là đơn ánh, hoặc là toàn ánh. Trong siêu tích, ký hiệu thứ ba có nghĩa là tập các cặp $([b], [c])$ thỏa mãn $f_i(b(i)) = c(i)$ với hầu hết $i$ theo $U$. Định lý Łoś, áp dụng với ngôn ngữ lớn hơn, cho ta khẳng định, và @prop:ulpr-reduct nói rằng $\mathfrak{M}$ không thay đổi.
:::

::: lean prop:ulpr-definable-sets
:::

Chẳng hạn, cho $f_i$ là một tự đẳng cấu của $\mathfrak{M}_i$ với mỗi $i$. Khi đó $f$ là một tự đẳng cấu của siêu tích, vì các câu có một ký hiệu cho $f$ nói rằng $f$ bảo toàn mỗi ký hiệu của $\mathcal{L}$.

Công thức trong phần 1 là như nhau với mọi $i$. Một họ các tập không có công thức chung cũng có siêu tích, và ví dụ tiếp theo cho thấy tập này có thể là một tập mới.

::: example ex:ulpr-internal (Một tập nội tại mà không công thức nào định nghĩa)
Cho $I = \mathbb{N}$, cho $U$ là một siêu lọc không chính, và cho $\mathfrak{M}$ là siêu lũy thừa của $(\mathbb{Q}, <)$ theo $U$. Đặt $D_i = \{0, 1, \dots, i\} \subseteq \mathbb{Q}$ và $D = \prod_i D_i / U$. Với mỗi $n$, tập $D_i$ có ít nhất $n$ phần tử với hầu hết $i$ theo $U$, nên $D$ vô hạn. Mỗi phần tử của $D$ trừ phần tử lớn nhất có một phần tử kế tiếp trong $D$, vì mỗi $D_i$ có tính chất này.

Giả sử một công thức có tham số định nghĩa $D$ trong $\mathfrak{M}$. Theo tính chất khử lượng từ của $\operatorname{DLO}$ (@thm:dfn-dlo-qe), $D$ là một hợp hữu hạn của các điểm và các khoảng mở có đầu mút là các tham số hoặc $\pm \infty$. Vì $D$ vô hạn, một trong các khoảng này không rỗng. Lấy $u < v$ trong khoảng ấy. Phần tử kế tiếp của $u$ trong $D$ không vượt quá $v$, nên phần tử này nằm trong khoảng. Nhưng thứ tự là trù mật, nên có thêm một điểm của khoảng nằm giữa $u$ và phần tử ấy. Điểm này nằm trong $D$, mâu thuẫn.
:::

::: check chk:ulpr-los
1. Cho $\mathfrak{M} = (\mathbb{N}, <)$ và $D = \prod_i D_i / U \subseteq \mathbb{N}^{\mathbb{N}} / U$ với $D_i = \{n \in \mathbb{N} : n > i\}$. Tập $D$ có định nghĩa được với tham số không?
2. Cho $U$ là một siêu lọc không chính. Chỉ ra rằng $\mathbb{N}$, xem như một tập con của siêu lũy thừa của $(\mathbb{N}, <)$, có một cận trên và không có phần tử lớn nhất. Vì sao tập này không phải là tập nội tại?
3. Đặt $f_p(x) = x^2$ trên $\mathbb{F}_p$. Với những siêu lọc không chính $U$ nào trên tập các số nguyên tố thì siêu tích của các hàm này là toàn ánh?
:::
