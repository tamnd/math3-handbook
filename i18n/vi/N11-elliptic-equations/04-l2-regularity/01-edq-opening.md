---
title: "Hai đạo hàm từ một phương trình"
source: content/N11-elliptic-equations/04-l2-regularity/01-edq-opening.md
source_hash: "60c76c23"
translator: agent
reviewed_by: ""
---

## Đồng nhất thức và những gì còn thiếu

Với một hàm $u \in C_c^\infty(\mathbb{R}^n)$, hai lần tích phân từng phần chuyển các đạo hàm:
$$ \int \partial_{ij} u \, \partial_{ij} u \, dx = -\int \partial_{j} u \, \partial_{iij} u \, dx = \int \partial_{jj} u \, \partial_{ii} u \, dx . $$
Tổng theo $i$ và $j$ là
$$ \int |D^2 u|^2 \, dx = \int (\Delta u)^2 \, dx . $$ {#eq:edq-identity}
@lem:ewk-hessian mở rộng điều này cho mọi $u \in H_0^2(U)$. @fig:edq-opening cho một ví dụ. Bây giờ cho $u$ là một nghiệm yếu của $-\Delta u = f$ với $f \in L^2(U)$. Ta muốn đọc @eq:edq-identity từ phải sang trái và kết luận $D^2 u \in L^2$. Còn thiếu ba điều.

1. *Các đạo hàm.* Đồng nhất thức đúng với các hàm có đạo hàm cấp hai. Hàm $u$ của ta chỉ có đạo hàm cấp một. Ta phải chứng minh rằng các đạo hàm cấp hai tồn tại, và một công thức chứa chúng không thể chứng minh điều này.
2. *Giá compact.* Một nghiệm không triệt tiêu ở gần $\partial U$. Ta phải nhân nó với một hàm cắt, và hàm cắt sinh ra các số hạng mới với $u$ và $\nabla u$.
3. *Biên.* Ở sát $\partial U$ ta hoàn toàn không thể dùng hàm cắt. Ở đó hình dạng của biên quyết định.

@sec:edq-quotients, @sec:edq-caccioppoli và @sec:edq-boundary trả lời các điểm này theo thứ tự đó.

## Trong một biến

Khi số chiều là $1$, bản thân phương trình chứa đạo hàm cấp hai duy nhất. Cho $-u'' = f$ theo nghĩa yếu trên $(0, 1)$ với $f \in L^2$. Điều này nói rằng $-f$ là đạo hàm yếu của $u'$, nên $u \in H^2(0, 1)$. Khi có một hệ số thì đã có điều đáng xem.

::: example ex:edq-jump (Một hệ số có bước nhảy)
Nhiệt độ $u$ của @ex:ewk-wall là nghiệm của $-(A u')' = 0$ trên $(0, 1)$, với $A = 1$ trên nửa trái và $A = 4$ trên nửa phải. Thông lượng $A u' = -1.6$ là hằng số, do đó trơn hết mức có thể. Nhưng $u'$ nhảy từ $-1.6$ lên $-0.4$ tại $x = \frac12$. Một hàm có bước nhảy không có đạo hàm yếu trong $L^2$, nên $u \notin H^2$.

Tổng quát, $u' = \frac{q}{A}$ với một hằng số $q$. Vậy $u' \in H^1(0, 1)$ nếu $A$ là Lipschitz, vì khi đó $\frac1A$ cũng là Lipschitz (@prop:esb-lipschitz). Đạo hàm của $u$ trơn như $A$ chứ không trơn hơn.
:::

Vậy cần có một điều kiện đối với các hệ số. Định lý của @sec:edq-interior đòi hỏi các hệ số Lipschitz.

## Kế hoạch của chứng minh

Tạm giả sử rằng $u$ trơn, và cho $\zeta$ là một hàm cắt. Thay $v = -\partial_k (\zeta^2 \partial_k u)$ vào phương trình yếu $\int \nabla u \cdot \nabla v \, dx = \int f v \, dx$, và chuyển $\partial_k$ sang thừa số kia. Vế trái trở thành
$$ \int \nabla \partial_k u \cdot \nabla (\zeta^2 \partial_k u) \, dx = \int \zeta^2 |\nabla \partial_k u|^2 \, dx + 2 \int \zeta \, \partial_k u \, \nabla \partial_k u \cdot \nabla \zeta \, dx . $$
Số hạng thứ nhất ở vế phải là điều ta muốn. Số hạng thứ hai chỉ chứa các đạo hàm cấp hai với lũy thừa bậc nhất, nên một phần nhỏ của số hạng thứ nhất hấp thụ được nó. Đó là toàn bộ phép tính.

Với một nghiệm yếu, hàm $v$ này không được phép dùng, vì nó chứa hai đạo hàm của $u$ và còn phải có thêm một đạo hàm nữa. Cách giải quyết là thay $\partial_k$ bằng tỉ sai phân với bước $h$. Khi đó $v$ là một tổng của các bản tịnh tiến của $u$ nhân với các hàm trơn, và nó có tính chất tốt như $u$. Phép tính vẫn như cũ, và cận không phụ thuộc vào $h$.

::: check chk:edq-opening
1. Với $u = x^2 - y^2$ ta có $\Delta u = 0$ và $|D^2 u|^2 = 8$. Vì sao điều này không mâu thuẫn với @eq:edq-identity?
2. Hãy tính cả hai vế của @eq:edq-identity với $u = \sin x \, \sin 2y$ trên hình vuông $(0, 2\pi)^2$. Vì sao đồng nhất thức đúng, mặc dù $u$ không có giá compact?
3. Cho $A(x) = 1 + \sqrt{|x|}$ trên $(-1, 1)$ và $(A u')' = 0$ với $u' \ne 0$. Có đúng là $u \in H^2(-1, 1)$ không?
:::
