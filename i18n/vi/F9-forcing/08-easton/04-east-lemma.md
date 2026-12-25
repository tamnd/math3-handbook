---
title: "Bổ đề Easton"
source: content/F9-forcing/08-easton/04-east-lemma.md
source_hash: "55953309"
translator: agent
reviewed_by: ""
---

Hai tính chất của các poset đã giữ các bản số cho ta. Điều kiện xích bảo toàn các bản số lớn, và tính đóng bảo toàn các bản số nhỏ. Trong một tích $\mathbb{P} \times \mathbb{Q}$, một nhân tử có thể có tính chất thứ nhất và nhân tử kia có tính chất thứ hai. Ta cưỡng bức với một trong hai nhân tử. Nhân tử kia có giữ tính chất của mình trong mô hình mới không? @fig:east-lemma cho thấy câu trả lời.

Đối với tính đóng, ta đã thấy rằng câu trả lời có thể là không. Poset $\mathbb{P}_1$ của mục trước là $\omega_1$-đóng trong $M$ nhưng không $\omega_1$-đóng trong $M[G]$. Nhưng điều ta cần ở tính đóng chỉ là hệ quả của nó: không có hàm ngắn mới nào xuất hiện. Hệ quả này vẫn đúng. Easton đã chứng minh bổ đề sau để phục vụ cho định lý của mình [@easton1970]. Ta cố định một bản số vô hạn $\lambda$ của $M$ và viết $\lambda^+$ cho bản số kế tiếp trong $M$. Hãy nhớ lại chỉ số của tính đóng trong @def:pcar-closed: trong một poset $\lambda^+$-đóng, mỗi dãy giảm có độ dài không vượt quá $\lambda$ đều có cận dưới.

::: lemma lem:east-easton (Bổ đề Easton)
Cho $\lambda$ là một bản số vô hạn của $M$. Cho $\mathbb{P}, \mathbb{Q} \in M$ là các poset sao cho trong $M$, poset $\mathbb{P}$ có điều kiện $\lambda^+$-xích và poset $\mathbb{Q}$ là $\lambda^+$-đóng. Cho $G \times H$ là một bộ lọc generic trên $\mathbb{P} \times \mathbb{Q}$ đối với $M$.

1. Poset $\mathbb{P}$ có điều kiện $\lambda^+$-xích trong $M[H]$.
2. Mỗi hàm trong $M[G][H]$ từ $\lambda$ vào các số thứ tự đều thuộc $M[G]$. Nói riêng, $\lambda$ có cùng các tập con trong $M[G][H]$ và trong $M[G]$.
:::

::: figure fig:east-lemma {fig=f9-east-lemma width=0.9}
Mỗi nhân tử giữ được gì sau nhân tử kia. Từ $M$ đến $M[H]$, poset $\mathbb{Q}$ là $\lambda^+$-đóng, và $\mathbb{P}$ giữ điều kiện xích của mình. Từ $M$ đến $M[G]$, poset $\mathbb{P}$ có $\lambda^+$-cc. Sau bước này, $\mathbb{Q}$ có thể mất tính đóng, nhưng $\mathbb{Q}$ không thêm hàm mới nào trên $\lambda$.
:::

Chứng minh của phần 2 là chứng minh khó nhất trong chương này. Khi đọc lần đầu, bạn có thể bỏ qua, vì về sau ta chỉ dùng phát biểu.

::: proof
*Phần 1.* Số thứ tự $\lambda^+$ của $M$ vẫn là một bản số trong $M[H]$, theo @thm:pcar-closed. Giả sử trong $M[H]$ có một phản xích của $\mathbb{P}$ với lực lượng này. Khi đó trong $M[H]$ có một đơn ánh $a : \lambda^+ \to \mathbb{P}$ có các giá trị đôi một không tương thích. Cho $\dot a$ là một tên của $a$. Có một $q_0 \in H$ cưỡng bức rằng $\dot a$ là một hàm như vậy.

Ta làm việc trong $M$, và xây dựng một dãy giảm $(q_\xi)_{\xi < \lambda^+}$ dưới $q_0$ cùng các điều kiện $a_\xi \in \mathbb{P}$ sao cho
$$ q_\xi \Vdash \dot a(\check \xi) = \check a_\xi . $$
Tại bước $\xi$, ta có một dãy giảm $(q_\eta)_{\eta < \xi}$ có độ dài nhỏ hơn $\lambda^+$. Dãy này có một cận dưới, vì $\mathbb{Q}$ là $\lambda^+$-đóng. (Với $\xi = 0$, ta lấy điều kiện $q_0$ ở trên làm cận. Điều kiện mới thay thế nó và từ đây mang tên $q_0$.) Theo @lem:fnam-decide, có một điều kiện dưới cận này quyết định giá trị của $\dot a(\check \xi)$. Ta lấy điều kiện đó làm $q_\xi$ và lấy giá trị đó làm $a_\xi$. Phép đệ quy nằm trong $M$, vì quan hệ cưỡng bức định nghĩa được trong $M$ và $M$ thỏa mãn tiên đề chọn.

Cho $\eta < \xi < \lambda^+$. Khi đó $q_\xi$ cưỡng bức $\dot a(\check \eta) = \check a_\eta$ và $\dot a(\check \xi) = \check a_\xi$, và $q_\xi$ cưỡng bức rằng hai giá trị này không tương thích trong $\mathbb{P}$. Hai điều kiện của $\mathbb{P}$ tương thích trong một mở rộng generic khi và chỉ khi chúng tương thích trong $M$. Vậy $a_\eta$ và $a_\xi$ không tương thích trong $M$. Các điều kiện $a_\xi$ tạo thành một phản xích có lực lượng $\lambda^+$ trong $M$, và ta có một mâu thuẫn.

*Phần 2.* Cho $f \in M[G][H]$ là một hàm từ $\lambda$ vào các số thứ tự. Tập giá trị của $f$ là một tập, nên $f : \lambda \to \theta$ với một số thứ tự $\theta$ nào đó. Cho $\dot f$ là một tên của $f$ đối với $\mathbb{P} \times \mathbb{Q}$. Có một $(p_0, q_0) \in G \times H$ cưỡng bức rằng $\dot f$ là một hàm từ $\check \lambda$ vào $\check \theta$. Ta tìm chỉ một điều kiện $q \in H$ sao cho sau $q$, bộ lọc $G$ quyết định mọi giá trị của $\dot f$.

*Điều ta muốn.* Cho $D$ là tập mọi $q \in \mathbb{Q}$ sao cho trong $M$ tồn tại các dãy $(A_\xi)_{\xi < \lambda}$ và $(h_\xi)_{\xi < \lambda}$ có các tính chất sau với mỗi $\xi < \lambda$.

- Tập $A_\xi$ là một phản xích trong $\mathbb{P}$ gồm các điều kiện $p \le p_0$, và phản xích này là tối đại: mỗi $r \le p_0$ tương thích với một phần tử của $A_\xi$.
- Hàm $h_\xi$ đi từ $A_\xi$ vào $\theta$. Nếu $p \in A_\xi$ và $\alpha = h_\xi(p)$, thì $(p, q) \Vdash \dot f(\check \xi) = \check \alpha$.

Tập $D$ thuộc $M$, theo @thm:fnam-definability. Ta chỉ ra rằng $D$ trù mật dưới $q_0$.

*Một giá trị.* Cho $\xi < \lambda$ và $q_1 \le q_0$. Ta tìm một $q^* \le q_1$ và một cặp $(A_\xi, h_\xi)$ có hai tính chất trên đối với $q^*$. Trong $M$, bằng đệ quy theo $\zeta$, ta chọn các điều kiện $p_\zeta \in \mathbb{P}$ và $r_\zeta \in \mathbb{Q}$ cùng các số thứ tự $\alpha_\zeta < \theta$. Giả sử đã chọn xong chúng với mọi $\eta < \zeta$, trong đó $\zeta < \lambda^+$. Các điều kiện $p_\eta \le p_0$ đôi một không tương thích, và dãy $(r_\eta)_{\eta < \zeta}$ là dãy giảm dưới $q_1$. Có hai trường hợp.

- Có một $p \le p_0$ sao cho với mọi $\eta < \zeta$, hai điều kiện $p$ và $p_\eta$ không tương thích. Do tính đóng, các điều kiện $r_\eta$ có một cận dưới $r \le q_1$. Ta mở rộng $(p, r)$ thành một điều kiện $(p_\zeta, r_\zeta)$ quyết định $\dot f(\check \xi)$, và cho $\alpha_\zeta$ là giá trị đó. Khi đó $p_\zeta$ không tương thích với bất kỳ $p_\eta$ nào đứng trước.
- Không có $p$ nào như vậy. Khi đó phép đệ quy dừng tại $\zeta$.

Phép đệ quy dừng tại một $\zeta < \lambda^+$ nào đó. Nếu không, $\{p_\zeta : \zeta < \lambda^+\}$ sẽ là một phản xích có lực lượng $\lambda^+$ trong $\mathbb{P}$, trái với điều kiện xích. Cho $\zeta$ là bước mà phép đệ quy dừng, đặt $A_\xi = \{p_\eta : \eta < \zeta\}$, và đặt $h_\xi(p_\eta) = \alpha_\eta$. Phản xích $A_\xi$ là tối đại dưới $p_0$, vì trường hợp thứ hai xảy ra. Dãy $(r_\eta)_{\eta < \zeta}$ có độ dài nhỏ hơn $\lambda^+$. Vậy dãy này có một cận dưới $q^* \le q_1$. Với mỗi $\eta < \zeta$, ta có $(p_\eta, q^*) \le (p_\eta, r_\eta)$. Do đó $(p_\eta, q^*)$ cưỡng bức $\dot f(\check \xi) = \check \alpha_\eta$.

*Mọi giá trị.* Cho $q_1 \le q_0$. Trong $M$, ta xây dựng một dãy giảm $(s_\xi)_{\xi < \lambda}$ dưới $q_1$. Tại bước $\xi$, ta lấy một cận dưới của các điều kiện $s_\eta$ với $\eta < \xi$. Dưới cận này, đoạn trên cho một điều kiện $s_\xi$ cùng một cặp $(A_\xi, h_\xi)$. Cuối cùng, dãy có độ dài $\lambda$, và do tính đóng, dãy có một cận dưới $q$. Điều kiện nhỏ hơn cưỡng bức được nhiều hơn, nên $q$ và các cặp $(A_\xi, h_\xi)$ cho thấy $q \in D$. Vậy $D$ trù mật dưới $q_0$.

*Hàm $f$ nằm trong $M[G]$.* Vì $H$ là generic và $q_0 \in H$, có một $q \in H \cap D$. Ta cố định các dãy $(A_\xi)$ và $(h_\xi)$ của $q$ trong $M$. Vì $p_0 \in G$, bộ lọc $G$ gặp mỗi $A_\xi$ tại đúng một phần tử $p$, theo @lem:fpos-maximal-antichain và @prop:fpos-dense-below. Khi đó $(p, q) \in G \times H$, và vì vậy $f(\xi) = h_\xi(p)$. Đẳng thức này mô tả $f$ từ $G$ và hai dãy của $M$. Vậy $f \in M[G]$. Mỗi tập con của $\lambda$ được cho bởi hàm đặc trưng của nó, từ đó suy ra khẳng định cuối cùng.
:::

Ta đã dùng hai giả thiết ở đâu? Trong đoạn “một giá trị”, tính đóng được dùng dọc theo một dãy mà lúc đầu ta chưa biết độ dài. Điều kiện xích bảo đảm rằng độ dài này nhỏ hơn $\lambda^+$. Trong đoạn “mọi giá trị”, tính đóng được dùng dọc theo một dãy có độ dài $\lambda$. Không có chỗ nào ta cần $\lambda$ là chính quy. Vậy bổ đề cũng đúng với $\lambda = \aleph_\omega$ và với các tính chất của poset ứng với $\aleph_{\omega + 1}$.

## Trở lại hai bản số

Ta lấy $\lambda = \aleph_0$, và lấy các poset $\mathbb{P}_0$ và $\mathbb{P}_1$ của @prop:east-order. Poset thứ nhất có ccc, tức là điều kiện $\aleph_1$-xích. Poset thứ hai là $\omega_1$-đóng trong $M$. Phần 2 của bổ đề nói rằng mọi số thực của $M[G \times H]$ đều thuộc $M[G]$. Vậy $\mathbb{P}_1$ không thêm số thực nào vào $M[G]$. Ta cũng có $2^{\aleph_0} = \aleph_3$ từ @thm:east-one cho $M[G]$ mà không cần đếm lần thứ hai. Với các bản số lớn hơn, ta cũng muốn có sự phân công công việc như vậy.

::: example ex:east-lemma-needs (Điều kiện xích là cần thiết)
Đặt $\lambda = \aleph_0$, đặt $\mathbb{P} = \operatorname{Fn}(\omega, \omega_1)^M$ và đặt $\mathbb{Q} = \operatorname{Fn}(\omega_1, 2, \omega_1)^M$. Khi đó $\mathbb{Q}$ là $\omega_1$-đóng trong $M$. Nhưng $\mathbb{P}$ có một phản xích với lực lượng $\aleph_1$: các điều kiện $\{(0, \alpha)\}$ với $\alpha < \omega_1$. Ta chỉ ra rằng phần 2 không đúng.

Trong $M[G]$, số thứ tự $\omega_1^M$ là đếm được. Vậy trong $M[G]$ có các số thứ tự $\gamma_0 < \gamma_1 < \dots$ với cận trên nhỏ nhất là $\omega_1^M$. Cho $g : \omega_1^M \to 2$ là hợp của $H$, và đặt $y(n) = g(\gamma_n)$. Ta khẳng định rằng $y \notin M[G]$. Cho $x \in 2^\omega \cap M[G]$. Mỗi điều kiện $q \in \mathbb{Q}$ là đếm được trong $M$, nên miền xác định của $q$ bị chặn trong $\omega_1^M$, và có một $\gamma_n$ nằm trên chặn này. Ta mở rộng $q$ bằng giá trị $1 - x(n)$ tại $\gamma_n$. Vậy các điều kiện cưỡng bức $y \ne x$ tạo thành một tập trù mật. Tập trù mật này thuộc $M[G]$, và $H$ là generic đối với $M[G]$. Do đó $y \ne x$. Vậy $\mathbb{Q}$ thêm một số thực mới vào $M[G]$, mặc dù $\mathbb{Q}$ không thêm số thực nào vào $M$.
:::

::: check chk:east-lemma
1. Bước nào trong chứng minh của phần 2 không thực hiện được trong @ex:east-lemma-needs?
2. Cho $\mathbb{P}$ có ccc và cho $\mathbb{Q}$ là $\sigma$-đóng trong $M$. Số thứ tự $\omega_1^M$ có là một bản số trong $M[G \times H]$ không?
3. Mô hình $M[G][H]$ có thể có những hàm mới từ $\lambda^+$ vào $2$ không thuộc $M[G]$ hay không? Hãy đưa ra một ví dụ với các poset của @prop:east-order.
4. Trong phần 1, phép đệ quy có $\lambda^+$ bước, và $\mathbb{Q}$ không nhất thiết có cận dưới cho các dãy có độ dài này. Vì sao điều đó không gây trở ngại?
:::
