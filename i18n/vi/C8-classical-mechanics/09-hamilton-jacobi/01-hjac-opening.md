---
title: "Các hàm sinh"
source: content/C8-classical-mechanics/09-hamilton-jacobi/01-hjac-opening.md
source_hash: "a8680551"
translator: agent
reviewed_by: ""
---

Một ánh xạ chính tắc của $\mathbb{R}^{2n}$ có $2n$ hàm thành phần với nhiều điều kiện. Mục này dựng các ánh xạ như vậy từ một hàm [@arnold1989, §48].

## Một hàm tạo ra một ánh xạ

Trong chương này $q = (q^1, \dots, q^n)$ và $p = (p_1, \dots, p_n)$ là các tọa độ chính tắc cũ, còn $Q = (Q^1, \dots, Q^n)$ và $P = (P_1, \dots, P_n)$ là các tọa độ mới. Vậy ở đây $Q$ không phải là đa tạp cấu hình. Ta viết $p\,dq = \sum_i p_i\,dq^i$ và $Q\,dP = \sum_i Q^i\,dP_i$. Mọi hàm đều trơn.

Lấy các vị trí cũ $q$ và các động lượng mới $P$ làm các biến độc lập.

::: definition def:hjac-generating-function (Hàm sinh)
Cho $D \subseteq \mathbb{R}^n \times \mathbb{R}^n$ là mở, và cho $S(q, P)$ là một hàm trơn trên $D$ với
$$ \det\Bigl( \frac{\partial^2S}{\partial q^i\,\partial P_j} \Bigr) \ne 0 \quad \text{trên } D . $$ {#eq:hjac-mixed}
Khi đó $S$ là một **hàm sinh của phép biến đổi chính tắc**. Liên hệ giữa $(q, p)$ và $(Q, P)$ mà nó sinh ra là
$$ p_i = \frac{\partial S}{\partial q^i}(q, P) , \qquad Q^i = \frac{\partial S}{\partial P_i}(q, P) . $$ {#eq:hjac-generating}
:::

::: lean def:hjac-generating-function
:::

Công thức thứ nhất cho $p$ từ $q$ và $P$. Để tìm ánh xạ, ta giải nó để được $P$, rồi thay kết quả vào công thức thứ hai. Nói chung chỉ làm được điều này ở gần một điểm.

::: proposition prop:hjac-generating (Các hàm sinh và các ánh xạ chính tắc)
1. Cho $S$ như trong @def:hjac-generating-function, cho $(q_0, P_0) \in D$, và cho $p_0$ và $Q_0$ được cho bởi @eq:hjac-generating. Khi đó @eq:hjac-generating xác định một vi phôi chính tắc $\Phi(q, p) = (Q, P)$ từ một lân cận của $(q_0, p_0)$ lên một lân cận của $(Q_0, P_0)$. Trong các biến $(q, P)$,
$$ p\,dq + Q\,dP = dS . $$ {#eq:hjac-ds}
2. Nếu $q$ và các giá trị $p = \partial S/\partial q$ xác định $P$ với mọi điểm của $D$, thì $\Phi$ là một ánh xạ chính tắc trên toàn bộ tập mở $\{(q, \partial S/\partial q)\}$.
3. Ngược lại, cho $\Phi(q, p) = (Q, P)$ là chính tắc gần $(q_0, p_0)$, và cho ma trận $\partial P/\partial p$ khả nghịch tại đó. Khi đó $\Phi$ có một hàm sinh $S(q, P)$ gần $(q_0, P_0)$. Trên một hình cầu, hàm này là duy nhất sai khác một hằng số cộng.
:::

::: lean prop:hjac-generating
:::

Bạn chứng minh điều này trong @exr:hjac-generating. Bước chính thì ngắn. Phương trình @eq:hjac-ds chỉ nhắc lại @eq:hjac-generating, và $d$ của vế trái của nó là $0$, vì $d(dS) = 0$. Vậy $\sum_i dp_i \wedge dq^i + \sum_i dQ^i \wedge dP_i = 0$, tức là $\sum_i dq^i \wedge dp_i = \sum_i dQ^i \wedge dP_i$.

::: example ex:hjac-first-maps (Ba hàm)
- $S = \sum_i q^iP_i$ cho $p = P$ và $Q = q$, ánh xạ đồng nhất.
- $S = \sum_i h^i(q)P_i$, với một vi phôi $h$, cho $Q = h(q)$ và $p_i = \sum_j P_j\,\partial h^j/\partial q^i$. Đây là nâng đối tiếp xúc của $h$ (@def:cano-cotangent-lift). Vậy mỗi phép đổi các vị trí có một hàm sinh.
- Với $n = 1$, $S = qP + \frac13P^3$ cho $p = P$ và $Q = q + P^2$. Ánh xạ là $(q, p) \mapsto (q + p^2, p)$, một phép trôi như trong @ex:cano-shears. Nó xác định trên toàn mặt phẳng. @fig:hjac-generating cho thấy nó làm gì.
:::

::: figure fig:hjac-generating {fig=c8-hjac-generating width=0.95}
Ánh xạ chính tắc được sinh bởi $S = qP + \frac13P^3$. (a) Một lưới ô vuông trong mặt phẳng của $q$ và $p$. (b) Ảnh của nó. Mỗi điểm chuyển sang phải một đoạn $p^2$. Ô tô bóng và ảnh của nó có cùng diện tích $\frac14$.
:::

## Thời gian xuất hiện

Cho $S(q, P, t)$ cũng phụ thuộc thời gian, với @eq:hjac-mixed tại mỗi $t$. Khi đó @eq:hjac-generating cho một ánh xạ chính tắc $\Phi_t$ với mỗi $t$.

::: proposition prop:hjac-time (Hàm Hamilton mới)
Cho $S(q, P, t)$ sinh ra $\Phi_t$, và cho $H(q, p, t)$ là một hàm Hamilton. Khi đó $\Phi_t$ mang các nghiệm của các phương trình Hamilton cho $H$ tới các nghiệm cho
$$ K = H + \frac{\partial S}{\partial t} , $$ {#eq:hjac-k}
trong đó vế phải được lấy tại $(q, P, t)$ rồi được viết theo $(Q, P, t)$.
:::

::: lean prop:hjac-time
:::

Bạn chứng minh điều này trong @exr:hjac-time.

Nếu $S$ không phụ thuộc $t$, thì $K$ là $H$ trong các tọa độ mới, như trong @prop:cano-fields.

## Bốn loại

Các biến $(q, P)$ là một cách chọn. Ta cũng có thể lấy một trong $q$, $p$ và một trong $Q$, $P$ theo ba cách khác.

::: proposition prop:hjac-types (Bốn loại)
Cho $\Phi(q, p) = (Q, P)$ là chính tắc gần $(q_0, p_0)$. Nếu ma trận ở cột thứ hai khả nghịch tại điểm này, thì gần đó có một hàm của các biến đã cho với các công thức ở cột cuối.

| Hàm | Điều kiện | Công thức |
| --- | --- | --- |
| $S_1(q, Q)$ | $\partial Q/\partial p$ | $p = \partial S_1/\partial q$, $\;P = -\partial S_1/\partial Q$ |
| $S_2(q, P)$ | $\partial P/\partial p$ | $p = \partial S_2/\partial q$, $\;Q = \partial S_2/\partial P$ |
| $S_3(p, Q)$ | $\partial Q/\partial q$ | $q = -\partial S_3/\partial p$, $\;P = -\partial S_3/\partial Q$ |
| $S_4(p, P)$ | $\partial P/\partial q$ | $q = -\partial S_4/\partial p$, $\;Q = \partial S_4/\partial P$ |
:::

::: proof
Xét dòng thứ nhất. Định thức của đạo hàm của $(q, p) \mapsto (q, Q)$ là $\det(\partial Q/\partial p) \ne 0$. Vậy $(q, Q)$ là các tọa độ gần điểm này (@thm:inverse-function). Vì $\Phi$ là chính tắc, dạng $p\,dq - P\,dQ$ có đạo hàm $-\sum dq^i \wedge dp_i + \sum dQ^i \wedge dP_i = 0$. Trên một hình cầu trong các tọa độ $(q, Q)$ nó là $dS_1$ với một hàm $S_1$, theo @thm:drc-poincare-lemma. Các dòng khác suy ra theo cùng cách từ các dạng đóng $p\,dq + Q\,dP$, $-q\,dp - P\,dQ$ và $-q\,dp + Q\,dP$. Chúng khác $p\,dq - P\,dQ$ các lượng $d(QP)$, $-d(qp)$ và $d(QP - qp)$.
:::

::: lean prop:hjac-types
:::

- Ánh xạ đồng nhất có các loại $S_2 = qP$ và $S_3 = -pQ$. Nó không có hàm $S_1(q, Q)$ nào, vì $Q = q$ và cặp $(q, Q)$ không cho các tọa độ.
- Nếu đạo hàm của $\Phi$ gần với ma trận đơn vị, thì $\partial P/\partial p$ gần với $I$ và khả nghịch. Vậy gần mỗi điểm một ánh xạ như thế có loại $S(q, P)$. Vì lý do này $S(q, P)$ là loại chuẩn của chúng ta.
- Phép quay $(q, p) \mapsto (p, -q)$ có các loại $S_1$ và $S_4$, nhưng không có $S_2$ hay $S_3$ (@exr:hjac-swap).

::: pitfall pit:hjac-types (Một số ánh xạ không có loại nào trong bốn loại)
Trên $\mathbb{R}^4$ hãy giữ cặp thứ nhất $(q^1, p_1)$, và quay cặp thứ hai: $Q^2 = p_2$, $P_2 = -q^2$. Mỗi ma trận trong bốn ma trận có một hàng gồm các số không, nên không ma trận nào khả nghịch. Vẫn có một hàm hỗn hợp, ở đây là $q^1P_1 + q^2Q^2$ theo các biến $(q^1, q^2, P_1, Q^2)$.
:::

Ta tìm $S(q, P)$ sao cho sau ánh xạ $H$ chỉ phụ thuộc $P$. Khi đó $P$ không đổi và $Q$ tăng với tốc độ không đổi.

::: check chk:hjac-opening
1. $S = 2qP$ sinh ra ánh xạ nào với $n = 1$?
2. Với $n = 1$, $S = \frac12P\,q^2$ trên $q > 0$. Tìm ánh xạ, và kiểm tra rằng nó là chính tắc.
3. Cho $S = \sum_i q^iP_i + \varepsilon G(q, P)$ với một số nhỏ $\varepsilon$. Tìm $Q - q$ và $P - p$ đến bậc nhất theo $\varepsilon$. Bạn đã gặp các công thức này ở đâu?
:::
