---
title: "Mười lăm điểm và mười lăm đường thẳng"
source: content/A15-finite-group-theory/09-classical-groups/01-liet-opening.md
source_hash: "d7793a98"
translator: agent
reviewed_by: ""
---

Cho $V = \mathbb{F}_2^4$, và với $x, y \in V$ đặt
$$
B(x, y) = x_1y_2 + x_2y_1 + x_3y_4 + x_4y_3 .
$$ {#eq:liet-b}
Đây là một dạng song tuyến tính, và $B(x, x) = 2x_1x_2 + 2x_3x_4 = 0$ với mỗi $x$. Vậy nó là một [[alternating-form|dạng thay phiên]]. Với $x \ne 0$, điều kiện $B(x, y) = 0$ là một phương trình tuyến tính không tầm thường theo $y$. Nó có 8 nghiệm, trong đó có $0$ và $x$.

Ta vẽ bức tranh. Các *điểm* là 15 vectơ khác không. Các *đường thẳng* là các tập $\{x, y, x + y\}$ với $x \ne y$ và $B(x, y) = 0$. Khi đó cũng có $B(x, x + y) = B(y, x + y) = 0$, nên ta bắt đầu từ hai điểm nào trong ba điểm cũng được. Với một điểm $x$, có $8 - 2 = 6$ điểm $y$ khác sao cho $B(x, y) = 0$, và chúng tạo thành ba cặp $\{y, x + y\}$. Vậy mỗi điểm nằm trên 3 đường thẳng. Có $15 \cdot 3/3 = 15$ đường thẳng. Hãy đếm chúng trong @fig:liet-opening.

::: example ex:liet-no-triangle (Không có tam giác)
Nếu ba điểm của bức tranh đôi một được nối bởi các đường thẳng, thì chúng nằm trên một đường thẳng. Ta hãy xem vì sao. Cho $x \ne y$ với $B(x, y) = 0$. Hai phương trình $B(x, z) = 0$ và $B(y, z) = 0$ là độc lập, nên chúng có $4$ nghiệm $z$. Đó là $0, x, y, x + y$. Vậy một điểm $z$ được nối với $x$ và với $y$ thì đã nằm trên đường thẳng của chúng.

Tiếp theo, lấy một đường thẳng $L = \{x, y, x + y\}$ và một điểm $z$ không nằm trên nó. Khi đó trong ba số $B(z, x)$, $B(z, y)$ và $B(z, x + y) = B(z, x) + B(z, y)$ có ít nhất một số khác 0. Vậy đúng hai trong ba số này bằng 1. Do đó $z$ được nối với đúng một điểm của $L$.
:::

Bây giờ cho $G$ là nhóm các ma trận $g \in \mathrm{GL}_4(2)$ sao cho $B(gx, gy) = B(x, y)$ với mọi $x, y$. Các ma trận này biến đường thẳng thành đường thẳng. Ngược lại, cho $g$ là một hoán vị của các điểm biến đường thẳng thành đường thẳng. Nó hoán vị 15 đường thẳng, vì các đường thẳng khác nhau có ảnh khác nhau. Với $x \ne y$, ta có $B(x, y) = 0$ đúng khi $x$ và $y$ nằm trên một đường thẳng chung, nên $B(gx, gy) = B(x, y)$. Ở cuối mục này, ta chứng minh rằng một $g$ như thế là tuyến tính.

::: example ex:liet-order-720 (Cấp của nhóm)
Cho $e_1 = 1000$, $f_1 = 0100$, $e_2 = 0010$, $f_2 = 0001$, trong đó ta viết một vectơ thành một từ. Khi đó $B(e_1, f_1) = B(e_2, f_2) = 1$, và mọi cặp khác trong các vectơ này có giá trị 0. Một phần tử $g \in G$ được xác định bởi bốn ảnh, và các ảnh có cùng các giá trị của $B$. Ngược lại, cho $e_1', f_1', e_2', f_2'$ là các vectơ có cùng các giá trị của $B$ như $e_1, f_1, e_2, f_2$. Chúng độc lập: nếu $ae_1' + bf_1' + ce_2' + df_2' = 0$, thì giá trị của $B$ với $f_1'$ cho $a = 0$, và tương tự $b = c = d = 0$. Vậy có đúng một ma trận đưa $e_i$ tới $e_i'$ và $f_i$ tới $f_i'$, và nó thuộc $G$. Ta đếm các cách chọn.

- Vectơ $e_1'$ là một điểm bất kỳ trong 15 điểm.
- Với $f_1'$, ta cần $B(e_1', f_1') = 1$, và phương trình này có $16 - 8 = 8$ nghiệm.
- Với $e_2'$, ta cần một nghiệm khác không của $B(e_1', y) = B(f_1', y) = 0$. Có $4 - 1 = 3$ nghiệm như thế.
- Vectơ $f_2'$ nằm trong cùng tập gồm 4 vectơ ấy, và $B(e_2', f_2') = 1$. Có 2 cách chọn.

Vậy $|G| = 15 \cdot 8 \cdot 3 \cdot 2 = 720$.
:::

Phép đếm này là khuôn mẫu cho cả chương. Ta chọn lần lượt các *cặp hyperbolic (hyperbolic pair)* như $(e_1, f_1)$, và mỗi lần chọn để lại một không gian nhỏ hơn cùng loại. Trong trường hợp tổng quát, ta phải biết những dạng nào có thể xuất hiện, và không gian nhỏ hơn không được phụ thuộc vào cách chọn. Mục 9.2 và Mục 9.3 cho cả hai điều này.

Con số 720 còn có một lý do thứ hai. Lấy 15 cặp của sáu chữ cái làm điểm, và nối hai cặp nếu chúng rời nhau. Khi đó các đường thẳng là 15 cách chia sáu chữ cái thành ba cặp, và mỗi cặp nằm trong ba cách chia. Bức tranh này nhận $6! = 720$ hoán vị của các chữ cái làm phép đối xứng. Mục 9.7 cho ánh xạ giữa hai bức tranh.

::: example ex:liet-linear (Các phép đối xứng là tuyến tính)
Cho $g$ là một hoán vị của 15 điểm biến đường thẳng thành đường thẳng, và đặt thêm $g(0) = 0$. Ta có $B(gx, gy) = B(x, y)$ với mọi $x, y$. Đặt $d = g(x + y) - g(x) - g(y)$. Khi đó $B(d, g(z)) = B(x + y, z) - B(x, z) - B(y, z) = 0$ với mọi $z$. Ở đây $g(z)$ chạy qua toàn bộ $V$, và chỉ có vectơ 0 cho giá trị 0 với mọi vectơ. Vậy $g(x + y) = g(x) + g(y)$, và $g$ là tuyến tính.
:::

Vậy nhóm của mọi phép đối xứng của @fig:liet-opening là $G$, nhóm các ma trận $4 \times 4$ trên $\mathbb{F}_2$ bảo toàn $B$. Bản thân hình vẽ chỉ cho thấy 10 phép trong số đó, là các phép quay và phép phản xạ của một ngũ giác đều.

::: check chk:liet-opening
1. Những điểm nào nằm trên một đường thẳng với $1100$? Hãy cho ba đường thẳng ấy.
2. Cho $z = 0101$. Điểm nào của đường thẳng được đánh dấu trong @fig:liet-opening được nối với $z$?
3. Nhóm $\mathrm{GL}_4(2)$ có $20160$ phần tử. Trên $\mathbb{F}_2^4$ có bao nhiêu dạng thay phiên mà ta nhận được từ $B$ bằng một phép đổi cơ sở?
:::
