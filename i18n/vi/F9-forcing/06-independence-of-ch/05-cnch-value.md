---
title: "Giá trị chính xác"
source: content/F9-forcing/06-independence-of-ch/05-cnch-value.md
source_hash: "47bbee2d"
translator: agent
reviewed_by: ""
---

Giả sử CH đúng trong $M$, và thêm $\aleph_2$ hàng. Theo mục trước, continuum của $M[G]$ ít nhất là $\aleph_2$. Nó có thể là $\aleph_5$ không? Các hàng không phải là các số thực mới duy nhất: từ hai hàng ta có thể lập tổng của chúng, và từ mọi hàng ta có thể lập nhiều số thực khác nữa. Vậy ta tìm một chặn trên cho số các số thực của $M[G]$. Ta không thể đếm các số thực này trong $M$, nhưng ta có thể đếm các *tên* của chúng.

## Đếm các tên

Nhắc lại từ Mục 5.7 rằng một tên đẹp cho một tập con của $\omega$ được cho bởi một phản xích $C_n$ với mỗi $n \in \omega$. Mỗi tập con của $\omega$ thuộc $M[G]$ là giá trị của một tên đẹp thuộc $M$ (@prop:fnam-nice-names). Bây giờ ccc có ích lần thứ hai. Một phản xích là một tập *đếm được* các điều kiện, nên không có nhiều phản xích.

::: theorem thm:cnch-continuum (Giá trị của continuum)
Cho $\kappa$ là một bản số vô hạn của $M$ sao cho $\kappa^{\aleph_0} = \kappa$ đúng trong $M$. Cho $G$ là một bộ lọc generic trên $\operatorname{Fn}(\kappa \times \omega, 2)$ đối với $M$. Khi đó $M[G]$ có cùng các bản số như $M$, và
$$ 2^{\aleph_0} = \kappa \quad \text{đúng trong } M[G] . $$
:::

::: proof
Theo @thm:cnch-not-ch, các bản số là như nhau và $2^{\aleph_0} \ge \kappa$ trong $M[G]$. Ta chứng minh $2^{\aleph_0} \le \kappa$ trong $M[G]$.

Ta đếm trong $M$. Một điều kiện là một tập con hữu hạn của $\kappa \times \omega \times 2$, và tích này có lực lượng $\kappa$. Một tập vô hạn có lực lượng $\kappa$ có $\kappa$ tập con hữu hạn, theo @thm:crd-hessenberg và chặn trên cho hợp. Vậy $|\mathbb{P}| = \kappa$. Mỗi phản xích là một tập con đếm được của $\mathbb{P}$ theo @prop:cnch-ccc. Một tập con đếm được khác rỗng là tập giá trị của một hàm $\omega \to \mathbb{P}$, nên có nhiều nhất là $\kappa^{\aleph_0} = \kappa$ phản xích. Một tên đẹp cho một tập con của $\omega$ là một dãy $(C_n)_{n \in \omega}$ các phản xích. Vậy có nhiều nhất là $\kappa^{\aleph_0} = \kappa$ tên đẹp. Cho $(\nu_\xi : \xi < \kappa)$ là một danh sách gồm tất cả các tên đẹp này trong $M$.

Danh sách này và $G$ thuộc $M[G]$, nên ánh xạ $\xi \mapsto (\nu_\xi)_G$ thuộc $M[G]$. Theo @prop:fnam-nice-names, mỗi tập con của $\omega$ thuộc $M[G]$ là một trong các giá trị của ánh xạ này. Vậy trong $M[G]$ có một ánh xạ từ $\kappa$ lên $\mathcal{P}(\omega)$, và $2^{\aleph_0} \le \kappa$.
:::

Chứng minh có hai phía. Các hàng cho $\kappa$ số thực, và các tên cho phép không quá $\kappa^{\aleph_0}$ số thực. Giả thiết $\kappa^{\aleph_0} = \kappa$ làm cho hai phía bằng nhau. Không thể bỏ giả thiết này đi, vì $(2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0}$ là một định lý của ZFC. Vậy nếu $2^{\aleph_0} = \kappa$ trong $M[G]$, thì $\kappa^{\aleph_0} = \kappa$ trong $M[G]$. Các hàm từ $\omega$ vào $\kappa$ thuộc $M$ nằm trong số các hàm thuộc $M[G]$, và các bản số là như nhau. Vậy $\kappa^{\aleph_0} = \kappa$ cũng đúng trong $M$.

## Leo lên $\aleph_{17}$

Những bản số nào thỏa mãn $\kappa^{\aleph_0} = \kappa$ trong $M$? Nếu CH đúng trong $M$, thì các bản số đầu tiên thỏa mãn.

::: example ex:cnch-seventeen ($\aleph_{17}$ lũy thừa $\aleph_0$)
Ta làm việc trong $M$ và giả sử CH. Khi đó
$$ \aleph_1^{\aleph_0} = (2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0} = \aleph_1 . $$
Công thức Hausdorff (@thm:cof-hausdorff) với $\beta = 0$ nói rằng $\aleph_{n + 1}^{\aleph_0} = \aleph_{n + 1} \cdot \aleph_n^{\aleph_0}$. Vậy ta có thể leo lên:
$$ \aleph_2^{\aleph_0} = \aleph_2 \cdot \aleph_1^{\aleph_0} = \aleph_2 \cdot \aleph_1 = \aleph_2, \qquad \aleph_3^{\aleph_0} = \aleph_3 \cdot \aleph_2^{\aleph_0} = \aleph_3 \cdot \aleph_2 = \aleph_3 . $$
Sau $16$ bước từ $\aleph_1$, ta được $\aleph_{17}^{\aleph_0} = \aleph_{17}$. Vậy $\operatorname{Fn}(\omega_{17}^M \times \omega, 2)$ làm cho $2^{\aleph_0} = \aleph_{17}$ đúng trong $M[G]$.

Hãy đếm một lần nữa với các số này. Có $\aleph_{17}$ điều kiện, và mỗi phản xích là đếm được. Vậy có nhiều nhất là $\aleph_{17}^{\aleph_0} = \aleph_{17}$ phản xích, và nhiều nhất là $\aleph_{17}^{\aleph_0} = \aleph_{17}$ dãy các phản xích.
:::

Nếu GCH đúng trong $M$, thì phần 3 của @prop:cof-gch-powers trả lời câu hỏi: $\kappa^{\aleph_0} = \kappa$ với mỗi bản số vô hạn $\kappa$ có độ đồng cuối không đếm được.

::: corollary cor:cnch-values (Nhiều giá trị)
Giả sử ZF phi mâu thuẫn.

1. Với mỗi số tự nhiên $n \ge 1$, lý thuyết ZFC cùng với $2^{\aleph_0} = \aleph_n$ phi mâu thuẫn.
2. ZFC cùng với $2^{\aleph_0} = \aleph_{\omega + 1}$ phi mâu thuẫn.
:::

::: proof
Theo @thm:gchl-consistency, ZFC cùng với GCH phi mâu thuẫn. Ta dùng @thm:fnam-consistency ở dạng cho lý thuyết cơ sở ZFC cùng với GCH, như trong đoạn văn sau chứng minh của định lý đó. Vậy cho $M$ là một mô hình bắc cầu đếm được của một danh sách hữu hạn đủ dài các tiên đề của ZFC cùng với GCH. Cho $\kappa$ là $\omega_n^M$ hoặc $\omega_{\omega + 1}^M$. Bản số này chính quy trong $M$, vì nó là một bản số kế tiếp của $M$, nên $\operatorname{cf} \kappa > \omega$. Với $n = 1$, đây là trường hợp $\kappa = \omega_1^M$. Vậy $\kappa^{\aleph_0} = \kappa$ trong $M$, và $2^{\aleph_0} = \kappa$ trong $M[G]$. Trong $M[G]$, vị trí của $\kappa$ trong danh sách các bản số vẫn như trong $M$, theo @thm:cnch-ccc-cardinals.
:::

## Một giá trị không bao giờ xuất hiện

Hãy nhìn @fig:cnch-values. Giữa các $\aleph_n$ và $\aleph_{\omega + 1}$ có $\aleph_\omega$, và nó không có trong danh sách. Không forcing nào có thể cho giá trị này: ZFC chứng minh được $2^{\aleph_0} \ne \aleph_\omega$ (@cor:cof-continuum-not-aleph-omega). Lý do là định lý König: độ đồng cuối của $2^{\aleph_0}$ không đếm được (@cor:cof-cof-power), còn $\aleph_\omega$ là cận trên nhỏ nhất của tập đếm được các $\aleph_n$.

::: figure fig:cnch-values {fig=f9-cnch-values width=0.95}
Các bản số vô hạn cho đến $\aleph_{\omega + 1}$. Một hình tròn tô đặc đánh dấu một giá trị mà continuum nhận trong một mở rộng nào đó. Các giá trị $\aleph_0$ và $\aleph_\omega$ là không thể có, giá trị thứ nhất theo định lý Cantor và giá trị thứ hai theo định lý König.
:::

Điều gì xảy ra nếu ta dùng $\aleph_\omega$ hàng? Không ai ngăn cản ta, và poset có ccc.

::: example ex:cnch-aleph-omega (Bảng có $\aleph_\omega$ hàng)
Giả sử GCH đúng trong $M$, và đặt $\kappa = \omega_\omega^M$. Trong $M[G]$ ta có $2^{\aleph_0} \ge \aleph_\omega$ theo @thm:cnch-not-ch. Vì $2^{\aleph_0} \ne \aleph_\omega$, ta còn có $2^{\aleph_0} \ge \aleph_{\omega + 1}$. Với chiều kia, ta đếm các tên như trước. Trong $M$ có $\aleph_\omega$ điều kiện, và có nhiều nhất là $\aleph_\omega^{\aleph_0}$ tên đẹp. Theo phần 2 của @prop:cof-gch-powers, số này là $\aleph_{\omega + 1}$ trong $M$, vì $\operatorname{cf} \aleph_\omega = \omega$. Vậy $2^{\aleph_0} = \aleph_{\omega + 1}$ đúng trong $M[G]$.

Ta đưa vào $\aleph_\omega$ số thực, và ta nhận lại $\aleph_{\omega + 1}$ số thực. Các số thực thừa ra do các tên tạo nên: một tên đẹp chọn đếm được điều kiện, và có nhiều hơn $\aleph_\omega$ tập đếm được các điều kiện.
:::

Với $\aleph_{\omega + 1}$ hàng, giá trị cũng là $\aleph_{\omega + 1}$. Vậy các poset khác nhau có thể cho cùng một continuum.

Định lý Cohen bây giờ đã đầy đủ ở dạng sau: *continuum có thể là bất kỳ bản số nào mà định lý König cho phép*, nếu ta bắt đầu từ GCH và thêm đủ hàng. Chính xác hơn, nếu GCH đúng trong $M$ và $\kappa$ là một bản số của $M$ với $\operatorname{cf} \kappa > \omega$, thì $2^{\aleph_0} = \kappa$ đúng trong $M[G]$. Solovay nêu kết quả tổng quát trong nhan đề của một bài báo ngắn: continuum “có thể là bất cứ giá trị nào mà nó được phép nhận” [@solovay1965]. Chương 8 đặt cùng câu hỏi cho $2^{\aleph_1}$, $2^{\aleph_2}$ và mọi bản số chính quy khác cùng một lúc.

::: pitfall
Định lý đếm trong $M$ và nói về $M[G]$. Việc thêm $\kappa$ hàng không phải lúc nào cũng cho $2^{\aleph_0} = \kappa$. Nếu $2^{\aleph_0} = \aleph_5$ trong $M$ và ta thêm $\aleph_2$ hàng, thì continuum của $M[G]$ ít nhất là $\aleph_5$: các số thực của $M$ vẫn còn, và các bản số là như nhau.
:::

::: check chk:cnch-value
1. Cho $2^{\aleph_0} = \aleph_5$ trong $M$. Số hàng nào cho $2^{\aleph_0} = \aleph_9$, và vì sao $\kappa^{\aleph_0} = \kappa$ trong $M$ với số này?
2. Giả sử CH đúng trong $M$. Có bao nhiêu tên đẹp cho các tập con của $\omega$ với một hàng, tức là với $\operatorname{Fn}(1 \times \omega, 2)$? Trong mở rộng, $2^{\aleph_0}$ là bao nhiêu?
3. Bản số nào trong các bản số $\aleph_{\omega + \omega}$, $\aleph_{\omega_1}$, $\aleph_{\omega_1 + \omega}$, $\aleph_{\omega_1 + 1}$ có thể là giá trị của continuum?
4. Chứng minh của @thm:cnch-continuum dùng việc các phản xích đếm được ở đâu? Nếu không có tính chất này, phép đếm sẽ cho gì?
:::
