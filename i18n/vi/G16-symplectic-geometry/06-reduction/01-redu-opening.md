---
title: "Hai vật trở thành một"
source: content/G16-symplectic-geometry/06-reduction/01-redu-opening.md
source_hash: "61ed98ec"
translator: agent
reviewed_by: ""
---

Hai vật trong không gian có $6$ tọa độ vị trí và $6$ tọa độ động lượng. Ta muốn biết không gian pha nhỏ hơn còn lại khi ta bỏ đi chuyển động của khối tâm. Trước hết ta đặt cả hai vật lên một đường thẳng, nơi mọi bước đều thấy được.

## Hai vật trên một đường thẳng

::: example ex:redu-two-bodies-line (Hai vật trên một đường thẳng)
Các vật có các khối lượng $m_1, m_2$, các vị trí $q_1, q_2$ và các động lượng $p_1, p_2$. Năng lượng là
$$ H = \frac{p_1^2}{2m_1} + \frac{p_2^2}{2m_2} + V(q_1 - q_2) $$ {#eq:redu-two-bodies-energy}
với một hàm trơn $V$, trên $\mathbb{R}^4$ với $\omega_0 = dq_1 \wedge dp_1 + dq_2 \wedge dp_2$. Một phép tịnh tiến dịch cả hai vị trí đi cùng một số $a$. Nó giữ nguyên $H$. Hàm Hamilton của nó là tổng động lượng $P = p_1 + p_2$, vì $X_P$ có $q_1' = q_2' = 1$ và $p_1' = p_2' = 0$.

Với $m_{\mathrm{tot}} = m_1 + m_2$ ta lấy các tọa độ mới
$$ Q = \frac{m_1q_1 + m_2q_2}{m_{\mathrm{tot}}} , \quad r = q_1 - q_2 , \quad P = p_1 + p_2 , \quad p = \frac{m_2p_1 - m_1p_2}{m_{\mathrm{tot}}} . $$ {#eq:redu-center-coordinates}
Ta nhân $dQ \wedge dP + dr \wedge dp$ ra. Các số hạng có $dq_1 \wedge dp_2$ và $dq_2 \wedge dp_1$ triệt tiêu, và hai số hạng kia có hệ số $1$. Vậy
$$ \omega_0 = dQ \wedge dP + dr \wedge dp , \qquad H = \frac{P^2}{2m_{\mathrm{tot}}} + \frac{p^2}{2m} + V(r) , \qquad \frac1m = \frac{1}{m_1} + \frac{1}{m_2} . $$ {#eq:redu-two-bodies-split}
Số $m$ là [[reduced-mass|khối lượng rút gọn]].

*Bước 1.* Động lượng $P$ không đổi dọc theo mỗi chuyển động. Ta cố định nó, $P = c$. Còn lại là không gian các điểm $(Q, r, p)$, có số chiều $3$. Hạn chế của dạng $\omega_0$ trên không gian này là $dr \wedge dp$, vì ở đó $dP = 0$.

*Bước 2.* Dạng hạn chế không chứa $dQ$. Một sự thay đổi của $Q$ là một phép tịnh tiến, và dạng không thấy nó. Năng lượng cũng không có gì phụ thuộc vào $Q$. Vậy ta quên $Q$. Còn lại là mặt phẳng các điểm $(r, p)$ với dạng symplectic $dr \wedge dp$ và năng lượng $\frac{p^2}{2m} + V(r)$, sai khác một hằng số.
:::

Kết quả là không gian pha của một vật có khối lượng $m$ trong thế năng $V$. Với $m_1 = 1$, $m_2 = 3$ và lò xo $V(r) = \frac32r^2$ ta được $m = \frac34$ và $r' = \frac43p$, $p' = -3r$. Vậy $r'' = -4r$, và chu kỳ là $\pi$. Các phương trình của hai vật cũng nói như vậy: $q_1'' = -3r$ và $q_2'' = r$, nên $r'' = -4r$.

Mỗi bước trong hai bước làm giảm số chiều đi $1$. Sau một bước, số chiều là $3$, và một không gian có số chiều lẻ không mang dạng symplectic nào. Nếu ta chỉ cố định $P$, thì dạng có một hạt nhân. Nếu ta chỉ quên $Q$, thì không có dạng nào cả, vì $dQ \wedge dP$ không đi xuống được các điểm $(r, P, p)$. Hai bước cần đến nhau.

## Hai vật trong không gian

Trong không gian, $q_1, q_2, p_1, p_2$ là các vectơ của $\mathbb{R}^3$, và các công thức của @eq:redu-center-coordinates đúng cho từng thành phần. Nhóm $\mathbb{R}^3$ tác động bởi các phép tịnh tiến, và ánh xạ mômen của nó là vectơ $P = p_1 + p_2$ của tổng động lượng (@ex:momt-two-body). Ta cố định ba số $P = c$. Dạng trên mức này là $\sum_i dr_i \wedge dp_i$, và nó không chứa ba dạng $dQ_i$. Ta chia cho ba phép tịnh tiến. Các số chiều là
$$ 12 \;\to\; 12 - 3 = 9 \;\to\; 9 - 3 = 6 . $$ {#eq:redu-count}
Kết quả là $T^*\mathbb{R}^3$ với dạng chính tắc của chính nó, và năng lượng lại là năng lượng của một vật. Nếu $V$ chỉ phụ thuộc vào $\lvert r\rvert$, thì các phép quay của $r$ cũng là các phép đối xứng, và ta có thể đi tiếp với chúng. @exr:redu-central-force làm điều này.

## Vì sao mỗi phép đối xứng được tính hai lần

Một trường $\xi_M$ của một phép đối xứng và hàm $\mu_\xi$ của nó đi với nhau: $\omega(\xi_M, \cdot) = d\mu_\xi$. Trên mức của $\mu$, mọi hàm $\mu_\xi$ đều không đổi. Vậy với một vectơ $v$ tiếp xúc với mức
$$ \omega(\xi_M, v) = d\mu_\xi(v) = 0 . $$ {#eq:redu-kernel}
Nếu các trường $\xi_M$ tiếp xúc với mức, thì chúng nằm trong hạt nhân của dạng hạn chế. Chúng phải mất đi thì dạng mới có thể là symplectic. Trong đại số tuyến tính, đây là bước đi từ một không gian con đối đẳng hướng $W$ đến $W/W^\omega$ (@prop:slin-reduction). Nó lấy đi $\dim G$ chiều cho mức và $\dim G$ chiều cho hạt nhân. Điều này trả lời hai câu hỏi của phần mở đầu tại mỗi điểm riêng lẻ.

Còn hai điều phải chứng minh, và cả hai đều nói về toàn bộ không gian chứ không phải về một điểm.

1. Mức phải là một đa tạp, và tập các quỹ đạo trong nó cũng phải là một đa tạp.
2. Dạng trên mức phải đến từ một dạng trên thương này.

Trong ví dụ, các tọa độ $Q$, $r$ và $p$ đã làm cả hai việc. Nói chung không có các tọa độ như vậy. Một thương thậm chí có thể là một không gian xấu. Các nghiệm của $x' = 1$, $y' = \sqrt2$ trên mặt xuyến $\mathbb{R}^2/\mathbb{Z}^2$ là các đường trù mật (@prop:sie-dense-line). Mỗi tập mở khác rỗng mà là một hợp của các đường như vậy thì là toàn bộ mặt xuyến, nên các tập mở của thương chỉ là tập rỗng và toàn bộ không gian. Mục tiếp theo cho thấy điều này không xảy ra với một nhóm compact nếu mỗi phần tử của nó, trừ phần tử đơn vị, làm mọi điểm di chuyển.

::: check chk:redu-opening
1. Kiểm tra hệ số của $dq_1 \wedge dp_2$ trong $dQ \wedge dP + dr \wedge dp$.
2. Ba vật trong không gian có $\dim M = 18$. Số chiều sau phép rút gọn theo các phép tịnh tiến là bao nhiêu?
3. Trên $\mathbb{R}^4$ hàm $q_1$ sinh ra dòng $p_1 \mapsto p_1 - t$. Mức $q_1 = 0$, dạng hạn chế và thương là gì?
:::
