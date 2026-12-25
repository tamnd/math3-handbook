---
title: "Nguyên lý cực đại yếu"
source: content/N11-elliptic-equations/05-maximum-principles/02-emx-weak.md
source_hash: "bcb9a4ad"
translator: agent
reviewed_by: ""
---

## Dạng không divergence

Với các hàm $a_{ij} = a_{ji}$, $b_i$, $c$ trên $U$, toán tử
$$ Lu = -\sum_{i,j=1}^n a_{ij} \, \partial_{ij} u + b \cdot \nabla u + c u $$ {#eq:emx-operator}
có **dạng không divergence**. Nó tác dụng lên các hàm thuộc lớp $C^2$. Ta viết $A = (a_{ij})$ và luôn giả thiết rằng $L$ là eliptic đều, tức là @eq:ewk-elliptic đúng tại mỗi điểm $x \in U$. Các hệ số không cần liên tục. Nếu $A$ thuộc lớp $C^1$, thì một toán tử ở [[divergence-form-operator|dạng divergence]] cũng có dạng @eq:emx-operator, với ma trận $\frac12 (A + A^T)$ và hệ số trôi $b_j - \sum_i \partial_i a_{ij}$.

Một hàm $u$ thuộc lớp $C^2$ là một **nghiệm dưới** của $Lu = f$ nếu $Lu \le f$ trong $U$, và là một **nghiệm trên** nếu $Lu \ge f$ trong $U$. Với $L = -\Delta$ và $f = 0$, các nghiệm dưới là các hàm điều hòa dưới của N9.

::: theorem thm:emx-weak (Nguyên lý cực đại yếu)
Cho $U$ bị chặn, cho $L$ là eliptic đều ở dạng không divergence với $b$ bị chặn, và cho $u$ thuộc lớp $C^2$ trên $U$ và liên tục trên $\bar U$, với $Lu \le 0$ trong $U$.

1. Nếu $c = 0$ trong $U$, thì $\displaystyle \max_{\bar U} u = \max_{\partial U} u$.
2. Nếu $c \ge 0$ trong $U$, thì $\displaystyle \max_{\bar U} u \le \max_{\partial U} u_+$.
:::

::: proof
*Một bất đẳng thức ngặt.* Cho $c = 0$, và cho $w$ thuộc lớp $C^2$ trên $U$ với $Lw < 0$ trong $U$. Giả sử $w$ có một cực đại địa phương tại $x_0 \in U$. Khi đó $\nabla w(x_0) = 0$, và ma trận $D^2 w(x_0)$ là nửa xác định âm. Viết $A(x_0) = \sum_k \kappa_k \, e_k e_k^T$ với một cơ sở trực chuẩn $e_k$ gồm các vectơ riêng và các trị riêng $\kappa_k > 0$. Khi đó
$$ \sum_{i,j} a_{ij} \, \partial_{ij} w = \sum_k \kappa_k \, \big( D^2 w \, e_k \cdot e_k \big) \le 0 \qquad \text{tại } x_0 , $$ {#eq:emx-trace}
nên $Lw(x_0) \ge 0$, mâu thuẫn. Vậy $w$ không có cực đại địa phương trong $U$.

*Phần 1.* Lấy $k > \lVert b \rVert_\infty / a_0$. Vì $a_{11} \ge a_0$,
$$ L e^{k x_1} = \big( -a_{11} k^2 + b_1 k \big) e^{k x_1} \le -k \big( a_0 k - \lVert b \rVert_\infty \big) e^{k x_1} < 0 . $$ {#eq:emx-exponential}
Với $\varepsilon > 0$ đặt $w = u + \varepsilon e^{k x_1}$. Khi đó $Lw < 0$ trong $U$. Hàm liên tục $w$ đạt giá trị lớn nhất trên tập compact $\bar U$, và theo bước đầu tiên, nó đạt giá trị này trên $\partial U$. Vậy $\max_{\bar U} u \le \max_{\partial U} u + \varepsilon \max_{\bar U} e^{k x_1}$. Cho $\varepsilon \to 0$.

*Phần 2.* Nếu $u \le 0$ trên $U$ thì không có gì phải chứng minh. Nếu không, đặt $V = \{ x \in U : u(x) > 0 \}$, một tập mở bị chặn, và cho $L_0 = L - c$ là toán tử bỏ đi số hạng cuối. Trong $V$ ta có $L_0 u = Lu - cu \le 0$. Theo phần 1 có một điểm $x_0 \in \partial V$ với $u(x_0) = \max_{\bar V} u > 0$. Nếu $x_0$ thuộc $U$, thì $u(x_0) = 0$ theo tính liên tục. Vậy $x_0 \in \partial U$, và $u(x_0) \le \max_{\partial U} u_+$.
:::

Đây là **nguyên lý cực đại cho toán tử eliptic** ở dạng yếu. Dạng này gọi là yếu vì nó không cấm giá trị lớn nhất đạt được ở bên trong. Với $Lu \ge 0$, áp dụng định lý vào $-u$. Khi đó $\min_{\bar U} u \ge -\max_{\partial U} u_-$ nếu $c \ge 0$. Với $Lu = 0$ cả hai khẳng định đều đúng, nên $\max_{\bar U} |u| = \max_{\partial U} |u|$.

::: pitfall pit:emx-negative-maximum (Một giá trị lớn nhất âm)
Trong phần 2, ta không thể viết $\max_{\partial U} u$ thay cho $\max_{\partial U} u_+$. Hàm $u = -\cosh x$ trên $(-1, 1)$ thỏa mãn $-u'' + u = 0$. Giá trị lớn nhất của nó là $-1$ và đạt được ở chính giữa, còn tại hai đầu nó bằng $-1.543$.
:::

## So sánh

::: corollary cor:emx-comparison (So sánh và tính duy nhất)
Cho $U$ và $L$ như trong @thm:emx-weak với $c \ge 0$. Cho $u$ và $v$ thuộc lớp $C^2$ trên $U$ và liên tục trên $\bar U$. Nếu $Lu \le Lv$ trong $U$ và $u \le v$ trên $\partial U$, thì $u \le v$ trong $U$. Đặc biệt, bài toán $Lu = f$ trong $U$, $u = g$ trên $\partial U$ có nhiều nhất một nghiệm trong lớp này.
:::

::: proof
Hàm $w = u - v$ thỏa mãn $Lw \le 0$ trong $U$ và $w_+ = 0$ trên $\partial U$. Vậy $w \le 0$ theo @thm:emx-weak. Với hai nghiệm, dùng điều này theo cả hai chiều.
:::

Đây là **nguyên lý so sánh**. Nó biến mỗi nghiệm trên thành một cận. Để chặn một nghiệm của $Lu = f$ từ phía trên, hãy tìm một hàm $v$ với $Lv \ge f$ và đủ lớn trên $\partial U$.

::: proposition prop:emx-bound (Một cận theo dữ liệu)
Cho $U$ là một tập mở bị chặn nằm giữa hai mặt phẳng song song cách nhau một khoảng $d$, và cho $L$ như trong @thm:emx-weak với $c \ge 0$. Cho $u$ thuộc lớp $C^2$ trên $U$ và liên tục trên $\bar U$, với $Lu \le f$ trong $U$, trong đó $f$ là một hàm bị chặn. Khi đó
$$ \max_{\bar U} u \le \max_{\partial U} u_+ + C \sup_U f_+ , \qquad C = \frac{e^{kd} - 1}{a_0} , \quad k = 1 + \frac{\lVert b \rVert_\infty}{a_0} . $$ {#eq:emx-bound}
Nếu $Lu = f$, thì $\max_{\bar U} |u| \le \max_{\partial U} |u| + C \sup_U |f|$.
:::

::: proof
Một phép quay và một phép tịnh tiến tọa độ đổi $A$ thành $Q A Q^T$ và $b$ thành $Qb$ với một ma trận trực giao $Q$. Các cận $a_0$ và $\lVert b \rVert_\infty$ giữ nguyên. Vậy ta có thể giả sử $0 < x_1 < d$ trong $U$. Đặt $L_0 = L - c$ và
$$ z(x) = \frac{e^{kd} - e^{k x_1}}{a_0} . $$ {#eq:emx-barrier}
Khi đó $0 \le z \le C$ trong $U$, và theo @eq:emx-exponential, $L_0 z \ge k ( k - \lVert b \rVert_\infty / a_0 ) \, e^{k x_1} = k e^{k x_1} \ge 1$.

Đặt $v = \max_{\partial U} u_+ + z \sup_U f_+$. Vì $v \ge 0$ và $c \ge 0$, ta được $Lv \ge L_0 v \ge \sup_U f_+ \ge Lu$, và $v \ge u$ trên $\partial U$. Vậy $u \le v$ theo @cor:emx-comparison. Với khẳng định cuối cùng, dùng kết quả cho $u$ và cho $-u$.
:::

Hằng số $C$ chỉ phụ thuộc vào $d$, $a_0$ và $\lVert b \rVert_\infty$, chứ không phụ thuộc vào $c \ge 0$, vào $a_1$ hay vào hình dạng của $U$. Phép co giãn về $d = 1$ cho hằng số $\frac{d^2}{a_0} \big( e^{1 + d \lVert b \rVert_\infty / a_0} - 1 \big)$, và $d^2$ là cấp đúng của hằng số này với các miền mỏng.

::: example ex:emx-ball (Hàm so sánh của hình cầu đơn vị)
Trong $U = B_1$ đặt $z = \frac{1}{2n} (1 - |x|^2)$. Khi đó $-\Delta z = 1$ và $z = 0$ trên $\partial B_1$. Vậy $-\Delta u = f$ với $u = 0$ trên $\partial B_1$ kéo theo $|u| \le z \, \sup |f|$, với dấu bằng khi $f = 1$. Đây là @prop:plp-bound.

Một số hạng trôi làm thay đổi hằng số. Nếu dòng trôi thổi từ tâm ra biên, nó ngăn cái lạnh của biên đi vào, và khi đó $u$ có thể tăng như một hàm mũ của $\lVert b \rVert_\infty$ (@ex:emx-outward).
:::

::: check chk:emx-weak
1. Chứng minh của @thm:emx-weak dùng giả thiết $U$ bị chặn ở đâu?
2. Cho $Lu = 0$ với $c \ge 0$ và $-3 \le u \le 2$ trên $\partial U$. Những cận nào đúng trong $U$? Những cận nào tốt hơn nếu $c = 0$?
3. Trên $(-1, 1)$ cho $u = 1 - x^4$ và $b(x) = x / |x|$, $a(x) = \frac13 |x|$ khi $x \ne 0$, với $b(0) = 0$ và $a(0) = 1$. Hãy chứng tỏ rằng $-a u'' + b u' = 0$. Giá trị lớn nhất của $u$ đạt được ở bên trong. Giả thiết nào không đúng?
4. Cho $-\Delta u + u^3 = 0$ trong $U$. Hàm $u$ thỏa mãn phương trình tuyến tính nào với $c \ge 0$? Từ đó suy ra điều gì về $\max |u|$?
:::
