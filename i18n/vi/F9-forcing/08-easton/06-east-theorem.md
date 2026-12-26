---
title: "Định lý Easton"
source: content/F9-forcing/08-easton/06-east-theorem.md
source_hash: "31b06242"
translator: agent
reviewed_by: ""
---

Ta cưỡng bức với tích Easton trên một mô hình của GCH. Tại mỗi $\lambda$ chính quy, ta cắt tích này thành hai phần và áp dụng bổ đề Easton. Trước hết ta ghi lại kết quả mà hai mục trước cùng cho.

::: corollary cor:east-low (Các hàm trên λ đến từ phần dưới)
Giả sử GCH đúng trong $M$, cho $E \in M$ là một hàm Easton trong $M$, và cho $G$ là một bộ lọc generic trên $\mathbb{P} = \mathbb{P}_E^M$ đối với $M$. Cho $\lambda$ là một bản số chính quy vô hạn của $M$, và đặt $G^{\le \lambda} = G \cap \mathbb{P}^{\le \lambda}$. Khi đó mỗi hàm trong $M[G]$ từ $\lambda$ vào các số thứ tự đều thuộc $M[G^{\le \lambda}]$.
:::

::: proof
Theo phần 1 của @lem:east-split, ta viết được $G$ dưới dạng $G^{\le \lambda} \times G^{> \lambda}$. Bộ lọc này là generic trên $\mathbb{P}^{\le \lambda} \times \mathbb{P}^{> \lambda}$ đối với $M$. Theo phần 2 và phần 3, hai nhân tử thỏa mãn các giả thiết của @lem:east-easton. Phần 2 của bổ đề đó chính là khẳng định cần chứng minh.
:::

Định lý sau trả lời câu hỏi của Mục 8.1. Định lý cũng cho giá trị tại các bản số chính quy mà $E$ không nói gì đến.

::: theorem thm:east-easton (Easton)
Giả sử GCH đúng trong $M$, cho $E \in M$ là một hàm Easton trong $M$, và cho $G$ là một bộ lọc generic trên $\mathbb{P} = \mathbb{P}_E^M$ đối với $M$.

1. Hai mô hình $M$ và $M[G]$ có cùng các bản số và cùng các độ đồng cuối.
2. Với mỗi $\kappa \in \operatorname{dom}(E)$, ta có $2^\kappa = E(\kappa)$ trong $M[G]$.
3. Cho $\kappa$ là một bản số chính quy vô hạn không thuộc $\operatorname{dom}(E)$. Khi đó $2^\kappa$ trong $M[G]$ là bản số nhỏ nhất $\nu > \kappa$ thỏa mãn $\operatorname{cf}(\nu) > \kappa$ và $\nu \ge E(\mu)$ với mọi $\mu \in \operatorname{dom}(E)$ mà $\mu < \kappa$.
:::

Tên gọi **định lý Easton** được dùng cho định lý này, và cũng được dùng cho dạng của định lý với một lớp các bản số trong mục tiếp theo.

::: proof
*Phần 1.* Chỉ cần chỉ ra rằng mỗi bản số chính quy không đếm được $\delta$ của $M$ là chính quy trong $M[G]$. Khi đó mọi bản số kế tiếp của $M$ được bảo toàn, và giới hạn của các bản số là bản số. Nếu $\operatorname{cf}^M(\gamma) = \delta$, thì trong $M[G]$, độ đồng cuối của $\gamma$ bằng độ đồng cuối của $\delta$, và độ đồng cuối đó là $\delta$.

Giả sử $\delta$ không chính quy trong $M[G]$, và đặt $\lambda = \operatorname{cf}^{M[G]}(\delta) < \delta$. Khi đó $\lambda$ là một bản số chính quy vô hạn trong $M[G]$, và do đó cũng là như vậy trong $M$, vì $M$ là mô hình nhỏ hơn. Cho $f : \lambda \to \delta$ là một hàm trong $M[G]$ có tập giá trị không bị chặn. Theo @cor:east-low, ta có $f \in M[G^{\le \lambda}]$. Theo @lem:east-split, poset $\mathbb{P}^{\le \lambda}$ có điều kiện $\lambda^+$-xích trong $M$. Bản số $\delta$ là chính quy trong $M$, và $\delta \ge \lambda^+$. Vậy $\delta$ là chính quy trong $M[G^{\le \lambda}]$, theo @thm:pcar-cc. Kết quả này mâu thuẫn với sự tồn tại của $f$.

*Phần 2 và phần 3.* Cho $\kappa$ là một bản số chính quy vô hạn. Trong $M$ cho $\nu$ là bản số nhỏ nhất thỏa mãn
$$ \nu > \kappa, \qquad \operatorname{cf}(\nu) > \kappa, \qquad \nu \ge E(\mu) \text{ với mọi } \mu \in \operatorname{dom}(E) \text{ mà } \mu \le \kappa . $$ {#eq:east-next}
Có những bản số như vậy, vì bản số kế tiếp của một bản số đủ lớn là một bản số như vậy. Nếu $\kappa \in \operatorname{dom}(E)$, thì $\nu = E(\kappa)$: bản số $E(\kappa)$ có ba tính chất trên, và tính chất thứ ba cho $\nu \ge E(\kappa)$. Nếu $\kappa \notin \operatorname{dom}(E)$, thì $\nu$ là bản số trong phần 3. Vậy ta phải chỉ ra $2^\kappa = \nu$ trong $M[G]$. Theo phần 1, các tính chất của $\nu$ có cùng một nghĩa trong $M$ và trong $M[G]$.

*Chặn trên.* Theo @cor:east-low, mọi tập con của $\kappa$ trong $M[G]$ đều thuộc $M[G^{\le \kappa}]$. Ta đếm các tập con này trong $M[G^{\le \kappa}]$. Nếu $\operatorname{dom}(E)$ không có phần tử $\mu \le \kappa$ nào, thì phần dưới là tầm thường, và $M[G^{\le \kappa}] = M$. Trong trường hợp này $\nu = \kappa^+$, và đó là $2^\kappa$ trong $M$.

Trong trường hợp còn lại, ta làm việc trong $M$ và đếm các điều kiện của $\mathbb{P}^{\le \kappa}$. Như trong chứng minh của @lem:east-split, mỗi điều kiện $p$ cho một hàm $\hat p$ có lực lượng nhỏ hơn $\kappa$. Miền xác định của hàm này là một phần của tập $I$ gồm các bộ ba $(\mu, \alpha, \xi)$ với $\mu \in \operatorname{dom}(E)$, $\mu \le \kappa$, $\alpha < E(\mu)$ và $\xi < \mu$. Vì mọi $E(\mu)$ đều không vượt quá $\nu$, ta có $|I| \le \nu$. Theo @prop:cof-gch-powers và $\operatorname{cf}(\nu) > \kappa$, ta có $\nu^\kappa = \nu$. Vậy có nhiều nhất $\nu$ hàm $\hat p$. Điều kiện $p$ được xác định bởi $\hat p$ và $\operatorname{dom}(p)$, và có nhiều nhất $2^\kappa = \kappa^+ \le \nu$ miền xác định. Do đó $|\mathbb{P}^{\le \kappa}| \le \nu$. Poset này có điều kiện $\kappa^+$-xích. Theo @prop:pcar-power-bound, mô hình $M[G^{\le \kappa}]$ thỏa mãn $2^\kappa \le |\nu^\kappa| = \nu$. Vậy bất đẳng thức này cũng đúng trong $M[G]$.

*Chặn dưới.* Cho $\mu \in \operatorname{dom}(E)$ với $\mu \le \kappa$. Cho $g_\mu$ là hợp của mọi $p(\mu)$ với $p \in G$ và $\mu \in \operatorname{dom}(p)$. Cho $\alpha < \beta < E(\mu)$. Mỗi mẩu $p(\mu)$ có ít hơn $\mu$ phần tử, nên ta có thể mở rộng nó tại một vị trí mới $\xi < \mu$ bằng giá trị 0 tại $(\alpha, \xi)$ và giá trị 1 tại $(\beta, \xi)$. Vậy các điều kiện làm cho hàng $\alpha$ và hàng $\beta$ khác nhau tạo thành một tập trù mật, và $g_\mu$ có $E(\mu)$ hàng khác nhau. Bằng cách tương tự, $g_\mu$ xác định trên toàn bộ $E(\mu) \times \mu$. Theo phần 1, số thứ tự $E(\mu)$ là một bản số trong $M[G]$. Vậy $2^\kappa \ge 2^\mu \ge E(\mu)$ trong $M[G]$. Theo định lý Cantor và luật độ đồng cuối, $2^\kappa$ có cả ba tính chất trong @eq:east-next. Do đó $2^\kappa \ge \nu$.
:::

Hãy chú ý rằng phần 1 bao gồm cả các bản số kế tiếp của các bản số kỳ dị. Chẳng hạn, $\aleph_{\omega + 1}$ được bảo toàn, mặc dù không có phần dưới tại $\aleph_\omega$. Nếu độ đồng cuối của $\aleph_{\omega + 1}$ trở thành $\aleph_n$, thì phép cắt tại $\aleph_n$ sẽ cho một mâu thuẫn.

::: example ex:east-lists-true (Các danh sách của Mục 8.1)
Cho $M$ là một mô hình của GCH.

- Danh sách $(3, 5, 5, 7)$. Định lý cho $2^{\aleph_0} = \aleph_3$, $2^{\aleph_1} = 2^{\aleph_2} = \aleph_5$ và $2^{\aleph_3} = \aleph_7$. Theo phần 3, ta còn có $2^{\aleph_n} = \aleph_7$ với $n = 4, 5, 6$ và $2^{\aleph_n} = \aleph_{n + 1}$ với $n \ge 7$.
- Hai giá trị của Mục 8.3. Với $E(\aleph_0) = \aleph_3$ và $E(\aleph_1) = \aleph_5$, các lũy thừa của $\aleph_0, \dots, \aleph_5$ là $\aleph_3, \aleph_5, \aleph_5, \aleph_5, \aleph_5, \aleph_6$. Kết quả này phù hợp với @prop:east-order.
- Danh sách $(\omega_1, \omega_1 + 1, \omega_1 + 1, \omega_1 + 1)$. Ta cũng có thể bắt đầu với ít dữ kiện hơn. Cho $E$ có miền xác định $\{\aleph_0\}$ và giá trị $E(\aleph_0) = \aleph_{\omega_1}$. Theo phần 3, giá trị $2^{\aleph_1}$ là bản số nhỏ nhất $\nu \ge \aleph_{\omega_1}$ thỏa mãn $\operatorname{cf}(\nu) > \aleph_1$. Đó là $\aleph_{\omega_1 + 1}$.
:::

## Chỗ đầu tiên GCH không đúng là ở đâu?

::: example ex:east-first-failure (Chỗ đầu tiên GCH không đúng trong bốn mô hình)
Trong mỗi mô hình sau, ta tìm bản số vô hạn nhỏ nhất $\kappa$ thỏa mãn $2^\kappa \ne \kappa^+$. Ta cưỡng bức trên một mô hình của GCH.

| Hàm Easton | Chỗ đầu tiên GCH không đúng |
|---|---|
| $E(\aleph_0) = \aleph_3$, $E(\aleph_1) = \aleph_5$ | $\aleph_0$ |
| $E(\aleph_3) = \aleph_5$ | $\aleph_3$ |
| $E(\aleph_{\omega + 1}) = \aleph_{\omega + 3}$ | $\aleph_{\omega + 1}$ |
| $E(\aleph_1) = \aleph_2$, $E(\aleph_2) = \aleph_{\omega_1 + 1}$ | $\aleph_2$ |

Trong hàng thứ ba, các lũy thừa $2^{\aleph_n} = \aleph_{n + 1}$ và cả $2^{\aleph_\omega} = \aleph_{\omega + 1}$ đều như trong GCH. Poset có một tọa độ và là $\aleph_{\omega + 1}$-đóng. Vậy theo @thm:pcar-closed, mọi bản số không vượt quá $\aleph_\omega$ đều không có tập con mới.
:::

Chỗ đầu tiên GCH không đúng có thể là một bản số kỳ dị không? Trong các mô hình của Easton thì không thể, vì @prop:east-singular sẽ cho $2^\kappa = \kappa^+$ tại một bản số kỳ dị $\kappa$ nếu GCH đúng ở dưới $\kappa$. Đối với các mô hình khác, câu hỏi này khó hơn nhiều. Mục 8.8 sẽ trở lại câu hỏi này.

## Định lý dưới dạng một kết quả về tính phi mâu thuẫn

Điểm xuất phát của @thm:east-easton là một mô hình bắc cầu đếm được. Như trong Chương 6, ta muốn có một phát biểu chỉ giả thiết rằng ZFC phi mâu thuẫn. Khi đó $E$ phải được cho bởi một công thức. Một công thức có thể định nghĩa những tập khác nhau trong những mô hình khác nhau. Ta đọc công thức trong $\mathbf{L}$, vì $\mathbf{L}$ không thay đổi khi ta cưỡng bức.

::: corollary cor:east-consistency (Dạng phi mâu thuẫn)
Cho $\varepsilon(x, y)$ là một công thức sao cho ZFC và $\mathbf{V} = \mathbf{L}$ chứng minh được: “các cặp $(x, y)$ thỏa mãn $\varepsilon(x, y)$ tạo thành một tập, và tập này là một hàm Easton”. Nếu ZFC phi mâu thuẫn, thì ZFC cùng với cả hai câu sau cũng phi mâu thuẫn.

- Hai lớp $\mathbf{L}$ và $\mathbf{V}$ có cùng các bản số.
- Nếu $\varepsilon(\kappa, \nu)$ đúng trong $\mathbf{L}$, thì $2^\kappa = \nu$.
:::

::: proof
Ta dùng dạng của @thm:fnam-consistency cho lý thuyết cơ sở ZFC cùng với $\mathbf{V} = \mathbf{L}$, như trong đoạn văn sau chứng minh của định lý đó. Lý thuyết này phi mâu thuẫn nếu ZFC phi mâu thuẫn, theo @thm:gchl-consistency, và lý thuyết này chứng minh GCH. Cho $M$ là một mô hình bắc cầu đếm được của một phần hữu hạn đủ dài của lý thuyết này. Công thức $\varepsilon$ định nghĩa trong $M$ một hàm Easton $E \in M$. Cho $G$ là một bộ lọc generic trên $\mathbb{P}_E^M$ đối với $M$.

Hai mô hình $M$ và $M[G]$ có cùng các số thứ tự. Vậy chúng có cùng các tập xây dựng được (@prop:cstr-l-absolute), và $\mathbf{L}$ theo nghĩa của $M[G]$ là $M$. Theo @thm:east-easton, mô hình $M[G]$ có cùng các bản số như $M$, và $2^\kappa = E(\kappa)$ đúng trong $M[G]$ với $\kappa \in \operatorname{dom}(E)$. Vậy cả hai câu đều đúng trong $M[G]$.
:::

Nếu $\varepsilon$ nói về một danh sách các chỉ số như $(3, 5, 5, 7)$, ta có thể bỏ $\mathbf{L}$ khỏi kết quả. Hai mô hình có cùng các bản số, nên $\aleph_n$ là cùng một bản số trong cả hai mô hình. Vậy nếu ZFC phi mâu thuẫn, thì ZFC cùng với các đẳng thức $2^{\aleph_0} = \aleph_3$, $2^{\aleph_1} = 2^{\aleph_2} = \aleph_5$ và $2^{\aleph_3} = \aleph_7$ cũng phi mâu thuẫn. Kết quả tương tự đúng cho mỗi danh sách gồm bốn số tự nhiên thỏa mãn hai luật, và cũng đúng cho một quy tắc như $2^{\aleph_n} = \aleph_{n + 2}$ với mọi $n \in \omega$.

Vậy nếu ZFC phi mâu thuẫn, thì hai luật là hạn chế duy nhất mà ZFC chứng minh được cho các chỉ số hữu hạn tại $\aleph_0$ đến $\aleph_3$. Đây là chứng minh mà @rem:cof-easton trong Tập F3 đã hứa, cho trường hợp một tập các bản số chính quy. Nhận xét đó cũng nói về tất cả các bản số chính quy cùng một lúc, và mục tiếp theo cũng vậy.

::: check chk:east-theorem
1. Cho $E(\aleph_0) = \aleph_2$ và $E(\aleph_2) = \aleph_{\omega_3}$. Tìm $2^{\aleph_1}$, $2^{\aleph_3}$ và $2^{\aleph_4}$ trong $M[G]$.
2. Phần nào của chứng minh dùng đến việc các giá trị của $E$ không giảm?
3. Có bản số $\theta$ nào để poset $\mathbb{P}_E$ có điều kiện $\theta$-xích không? Hãy tìm một bản số như vậy từ lực lượng của poset.
4. Cho $E(\aleph_{\omega + 1}) = \aleph_{\omega + 3}$ là giá trị duy nhất. Vì sao mọi $2^{\aleph_n}$ đều như trong $M$?
:::
