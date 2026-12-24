---
title: "Chu vi của một bức ảnh"
source: content/N20-geometric-measure-theory/06-finite-perimeter/01-fper-opening.md
source_hash: "42d0b497"
translator: agent
reviewed_by: ""
---

Một màn hình hiện một hình tròn mở $D$ bán kính $r$ bằng các điểm ảnh hình vuông cạnh $h$. Tâm của hình tròn là một đỉnh của các điểm ảnh. Một điểm ảnh có màu đen nếu tâm của nó nằm trong $D$. Gọi $E_h$ là hợp của các điểm ảnh đen, coi là các hình vuông đóng. @fig:fper-opening vẽ $D$ và hai tập $E_h$.

Biên của $E_h$ dài bao nhiêu? Các điểm ảnh đen của một cột tạo thành một khối liền, vì hình tròn lồi. Vậy mỗi cột có điểm ảnh đen cho hai cạnh ngang có độ dài $h$, và mỗi hàng có điểm ảnh đen cho hai cạnh dọc. Nếu có $N(h)$ cột chứa điểm ảnh đen thì cũng có $N(h)$ hàng như vậy, và độ dài là $4h N(h)$. Cột cách tâm một khoảng $(k + \frac12)h$ có một điểm ảnh đen khi và chỉ khi $(k + \frac12)^2 h^2 + \frac{h^2}{4} < r^2$. Vậy $h N(h)$ khác $2r$ ít hơn một hằng số nhân với $h$, và ta có
$$ \lim_{h \to 0} 4h N(h) = 8r . $$ {#eq:fper-pixel-length}
Nếu $r$ là một bội của $h$ thì độ dài đúng bằng $8r$. Bảng sau dành cho $r = 1$.

| $h$ | số điểm ảnh đen | diện tích của $E_h$ | độ dài của biên |
| --- | --- | --- | --- |
| $1/4$ | $52$ | $3.2500$ | $8$ |
| $1/8$ | $208$ | $3.2500$ | $8$ |
| $1/16$ | $812$ | $3.1719$ | $8$ |
| $1/32$ | $3228$ | $3.1523$ | $8$ |
| $1/64$ | $12892$ | $3.1475$ | $8$ |

Diện tích đúng khi qua giới hạn. Thật vậy, $E_h$ và $D$ chỉ khác nhau tại những điểm cách đường tròn không quá $\frac{h}{\sqrt2}$, một nửa đường chéo của một điểm ảnh. Vậy $|E_h \Delta D| \to 0$. Nhưng độ dài vẫn là $8r$, còn đường tròn có độ dài $2\pi r$. Thương là $\frac{8r}{2\pi r} = \frac4\pi = 1.273$. Một màn hình mịn hơn không giúp được gì.

*Sai số có thể theo chiều ngược lại không?* Các tập tiến tới hình tròn có thể có biên ngắn hơn nhiều so với $2\pi r$ không? Lấy một trường vectơ trơn $X$ trên mặt phẳng với $|X| \le 1$ ở mọi nơi. Với một tập bị chặn $E$ có biên trơn từng khúc và pháp tuyến đơn vị ngoài $\nu$, định lý divergence cho
$$ \int_E \operatorname{div} X \, dx = \int_{\partial E} X \cdot \nu \, d\mathcal{H}^1 \le \mathcal{H}^1(\partial E) . $$ {#eq:fper-field-bound}
Vế trái chỉ phụ thuộc vào độ đo diện tích. Nếu $|E_h \Delta D| \to 0$ thì nó tiến tới $\int_D \operatorname{div} X$. Vậy giới hạn dưới của các độ dài ít nhất là $\int_D \operatorname{div} X$. Bây giờ chọn $X$ bằng pháp tuyến ngoài $\frac{x}{|x|}$ ở gần đường tròn, và nhỏ hơn ở gần tâm. Khi đó $\int_D \operatorname{div} X = 2\pi r$. Một giới hạn có thể mất độ dài, như ở đây nó mất $8r - 2\pi r$. Nó không bao giờ được thêm độ dài.

*Định nghĩa nào dùng được cho mọi tập?* Một định nghĩa tốt nên bỏ qua một tập có diện tích $0$, vì một bức ảnh cũng vậy. Nó nên trùng với độ dài khi tập có biên trơn. Và nó nên có tính chất mà ta đã tìm thấy: chu vi của một giới hạn không quá giới hạn của các chu vi. Độ đo Hausdorff của biên tôpô không qua được phép thử thứ nhất. Hãy thêm vào $D$ các điểm có tọa độ hữu tỉ của một hình vuông lớn. Diện tích không đổi, nhưng bây giờ biên chứa toàn bộ phần của hình vuông nằm ngoài $D$.

Bất đẳng thức @eq:fper-field-bound chỉ ra con đường. Vế trái có nghĩa với mọi tập đo được. Ta lấy cận trên đúng của nó trên mọi trường $X$ làm *định nghĩa* của chu vi. Phần còn lại của chương tìm hiểu một tập như vậy trông như thế nào. Một tập có chu vi hữu hạn có thể có biên tôpô với diện tích dương. Nhưng nó có một biên nhỏ hơn, có pháp tuyến tại mỗi điểm, và diện tích của biên này là chu vi. Sai khác một tập có độ đo không, biên này được ghép từ các mảnh của các mặt lớp $C^1$.

::: check chk:fper-opening
1. Giới hạn của độ dài là bao nhiêu với một hình vuông có các cạnh song song với các cạnh của điểm ảnh, và với chính hình vuông đó sau khi quay $45°$?
2. Các tập $E_h$ của một hình tròn thỏa mãn $\mathcal{H}^1(\partial E_h) \to 8r$. Vì sao điều này không mâu thuẫn với @eq:fper-field-bound?
3. Lập luận với $X$ dùng ở đâu việc $X$ bị chặn bởi $1$, và ở đâu việc nó là như nhau với mọi $h$?
:::
