---
title: "Tất cả các bản số chính quy cùng một lúc"
source: content/F9-forcing/08-easton/07-east-class.md
source_hash: "3d5dd64c"
translator: agent
reviewed_by: ""
---

Trong @thm:east-easton, miền xác định của $E$ là một tập của $M$. Ta có thể có $2^\kappa = \kappa^{++}$ với mọi bản số chính quy $\kappa$ của $M$ không? Khi đó kế hoạch là một lớp thực sự đối với $M$, và tích Easton cũng vậy. Việc cưỡng bức với một lớp các điều kiện được gọi là **forcing bằng lớp**. Mục này giải thích ý tưởng. Chứng minh của định lý trong mục này là một phác thảo, và các chương sau không dùng đến định lý.

## Những gì có thể không ổn

Cho $M$ là một mô hình bắc cầu đếm được của ZFC. Cho $\mathbb{P} \subseteq M$ là một lớp với một thứ tự, sao cho cả hai đều định nghĩa được trong $M$ với tham số. Định nghĩa của bộ lọc generic vẫn như trước, nhưng bây giờ $G$ phải gặp mỗi lớp con trù mật của $\mathbb{P}$ định nghĩa được trong $M$ với tham số. Có đếm được lớp con như vậy, nên các bộ lọc generic tồn tại. Các tên vẫn là các phần tử của $M$, và $M[G]$ là tập mọi giá trị của các tên. Chương 5 còn đúng đến đâu?

::: example ex:east-class-collapse (Một lớp phá hủy các tiên đề)
Cho $\mathbb{P} = \operatorname{Fn}(\omega, \mathrm{Ord}^M)$ là lớp mọi hàm bộ phận hữu hạn từ $\omega$ vào các số thứ tự của $M$. Đặt $g = \bigcup G$. Với mỗi số thứ tự $\alpha$ của $M$, các điều kiện có $\alpha$ trong tập giá trị tạo thành một lớp trù mật. Vậy $g$ là một ánh xạ từ $\omega$ lên $\mathrm{Ord}^M$.

*Mỗi số thứ tự đều đếm được.* Cho $\alpha \in M$ là một số thứ tự vô hạn, và đặt
$$ e_\alpha = \{(n, g(n)) : n \in \omega, \ g(n) < \alpha\} . $$
Tập này có một tên trong $M$, vì tên đó chỉ cần các điều kiện $\{(n, \beta)\}$ với $\beta < \alpha$. Vậy $e_\alpha \in M[G]$. Tập $e_\alpha$ là một hàm từ một tập con của $\omega$ lên $\alpha$. Vậy $M[G]$ thỏa mãn “mỗi số thứ tự đều đếm được”. ZFC chứng minh rằng có một số thứ tự không đếm được. Do đó $M[G]$ không phải là một mô hình của ZFC.

*Tiên đề thay thế cho $g$.* Lớp $g$ là một hàm trên $\omega$, và tập giá trị của nó không bị chặn trong các số thứ tự của $M[G]$. Vậy tiên đề thay thế sai đối với những công thức có thể dùng $G$ như một vị từ.
:::

Một tập các điều kiện trong $M$ không bao giờ gây ra tình trạng này, theo @thm:fnam-zfc. Khi đó ta đã dùng cái gì mà ở đây không có? Trong chứng minh của tiên đề tập lũy thừa, ta gom mọi tên đẹp cho các tập con của một tập. Nếu $\mathbb{P}$ là một lớp thực sự, thì các tên đẹp cũng có thể tạo thành một lớp thực sự. Trong chứng minh của tiên đề thay thế, ta gom một tên cho mỗi điều kiện, và ở đây cũng có thể có quá nhiều tên.

Còn có một khó khăn cơ bản hơn. Định nghĩa của quan hệ cưỡng bức bằng đệ quy đi qua mọi điều kiện. Đối với một lớp thực sự các điều kiện, phép đệ quy theo các tên cho $\sigma = \tau$ là một phép đệ quy trên các lớp, và ZFC không cho lời giải của mọi phép đệ quy như vậy. Thật ra có những poset lớp mà quan hệ cưỡng bức không định nghĩa được, và có những poset lớp mà định lý forcing không đúng [@holyetal2016]. Vậy với mỗi poset lớp, ta phải chứng minh lại các kết quả của Chương 5, hoặc tìm một lý do vì sao chúng đúng.

## Vì sao tích Easton là tốt

Giả sử GCH đúng trong $M$. Cho $E$ là một hàm lớp, định nghĩa được trong $M$ với tham số, đi từ một lớp các bản số chính quy vô hạn của $M$ vào các bản số của $M$. Giả sử $E$ không giảm, và $\operatorname{cf}(E(\kappa)) > \kappa$ trong $M$. Ta định nghĩa $\mathbb{P}_E$ như trong @def:east-product, trong đó mỗi điều kiện là một phần tử của $M$. Vậy giá của một điều kiện là một tập.

Với mỗi $\lambda$ chính quy của $M$, phép cắt cho $\mathbb{P}_E^{\le \lambda} \times \mathbb{P}_E^{> \lambda}$. Phần dưới là một *tập* trong $M$. Phần trên là một lớp thực sự, nhưng là $\lambda^+$-đóng. Chứng minh của @lem:east-split không thay đổi. Vậy mỗi câu hỏi về các tập con của $\lambda$ trở thành một câu hỏi về phép cưỡng bức với một tập.

::: theorem thm:east-class (Định lý Easton cho các lớp)
Cho $M$, $E$ và $\mathbb{P}_E$ như trên, và cho $G$ là một bộ lọc generic trên $\mathbb{P}_E$ đối với $M$. Khi đó $M[G]$ là một mô hình của ZFC có cùng các bản số và cùng các độ đồng cuối như $M$, và $2^\kappa = E(\kappa)$ đúng trong $M[G]$ với mỗi $\kappa$ trong miền xác định của $E$.
:::

::: proof
*Đây là một phác thảo. Định lý nằm trong [@easton1970], và [@jech2003, Theorem 15.18] có một chứng minh.*

*Bước 1, các tên nhỏ.* Một tên là một tập, nên các điều kiện xuất hiện trong tên đó có giá nằm dưới một $\lambda$ chính quy nào đó. Vậy đó là một tên đối với poset $\mathbb{P}_E^{\le \lambda}$, và poset này là một tập. Bộ lọc $G^{\le \lambda}$ là generic trên poset này đối với $M$, và $M[G]$ là hợp của các mô hình tăng dần $M[G^{\le \lambda}]$. Mỗi mô hình trong số đó là một mô hình của ZFC theo @thm:fnam-zfc.

*Bước 2, quan hệ cưỡng bức định nghĩa được.* Cho $\sigma$ và $\tau$ là các tên đối với $\mathbb{P}_E^{\le \lambda}$. Việc $p$ có cưỡng bức $\sigma = \tau$ hoặc $\sigma \in \tau$ hay không chỉ phụ thuộc vào phần dưới của $p$ tại $\lambda$. Vậy đối với các công thức nguyên tử, quan hệ này định nghĩa được theo trường hợp của tập. Đối với các công thức khác, phép đệ quy thông thường theo công thức cho định nghĩa và định lý forcing.

*Bước 3, bổ đề Easton.* Chứng minh của @lem:east-easton chọn các điều kiện của phần trên tại mỗi bước. Với một lớp, ta cũng làm được như vậy nếu chọn trong số các điều kiện có hạng nhỏ nhất. Vậy mỗi hàm trong $M[G]$ từ $\lambda$ vào các số thứ tự đều thuộc $M[G^{\le \lambda}]$.

*Bước 4, các tiên đề.* Các tiên đề ngoại diên, chính quy, cặp, hợp, vô hạn và chọn đúng vì $M[G]$ là hợp của một họ tăng các mô hình bắc cầu của ZFC. Đối với tập lũy thừa của $\lambda$, ta dùng bước 3: mọi tập con của $\lambda$ đều thuộc $M[G^{\le \lambda}]$. Mỗi tập của $M[G]$ có một song ánh với một bản số, nên mọi tập lũy thừa đều tồn tại. Đối với tiên đề thay thế, cho $F$ là một hàm lớp định nghĩa được trên $\lambda$ trong $M[G]$. Như trong chứng minh của bổ đề Easton, có một điều kiện trong phần trên của $G$ mà sau điều kiện đó, phần dưới quyết định một tên cho mỗi giá trị $F(\xi)$. Vậy tất cả các tên này thuộc cùng một tập của $M$. Do đó tập giá trị của $F$ bị chặn, và từ đó suy ra tiên đề thay thế và tiên đề tách.

*Bước 5, các bản số và các lũy thừa.* Chứng minh của @thm:east-easton chỉ dùng các phần dưới và bước 3. Vậy chứng minh đó không thay đổi.
:::

Đối với một lớp $E$ mà một công thức định nghĩa trong $\mathbf{L}$, ta lại có một dạng phi mâu thuẫn như trong @cor:east-consistency. Đây là phát biểu của @rem:cof-easton. Chẳng hạn, nếu ZFC phi mâu thuẫn, thì ZFC cùng với câu “$2^\kappa = \kappa^{++}$ với mọi bản số chính quy $\kappa$” cũng phi mâu thuẫn. Điều gì xảy ra tại các bản số kỳ dị trong một mô hình như vậy? Trường hợp của tập đã cho thấy câu trả lời.

::: check chk:east-class
1. Trong @ex:east-class-collapse, vì sao $g$ không phải là một phần tử của $M[G]$?
2. Bước nào của phác thảo không đúng đối với $\operatorname{Fn}(\omega, \mathrm{Ord}^M)$?
3. Cho $E(\kappa) = \kappa^{++}$ với mọi $\kappa$ chính quy. Vì sao mỗi điều kiện của $\mathbb{P}_E$ phải có giá là một tập?
:::
