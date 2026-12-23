---
title: "Hằng số tăng thế nào"
source: content/N13-harmonic-analysis/09-weights/08-hwt-sharp.md
source_hash: "407040b7"
translator: agent
reviewed_by: ""
---

Hằng số của @thm:hwt-muckenhoupt phải lớn đến mức nào? Ta tìm lũy thừa chính xác của $[w]_{A_p}$ cho $M$, rồi lũy thừa cho các toán tử thưa, vốn là mô hình của các tích phân kỳ dị.

## Hàm cực đại

::: theorem thm:hwt-buckley (Định lý Buckley) {lean="none: new; Mathlib has no weighted bound of a maximal function"}
Cho $1 < p < \infty$ và $w \in A_p$. Khi đó $\lVert Mf \rVert_{L^p(w)} \le C \, [w]_{A_p}^{1/(p-1)} \, \lVert f \rVert_{L^p(w)}$ với mọi $f \in L^p(w)$, ở đó $C$ chỉ phụ thuộc vào $n$ và $p$.
:::

Chứng minh này là của Lerner [@lerner2008]. Các hàm cực đại nhị phân của các độ đo $w \, dx$ và $v \, dx$ có các cận không phụ thuộc vào $w$. Một ước lượng tại từng điểm đưa $M$ về hai hàm này.

::: proof
Cho $f \ge 0$. Theo @eq:hmx-balls-cubes và @lem:hmx-shifted-grids, $Mf \le \frac{2^n}{\omega_n} \, 6^n \max_\tau M^\tau f$. Ở đây $M^\tau f(x)$ là cận trên đúng của $f_Q$ trên các hình lập phương $Q \ni x$ của lưới $\mathcal{D}^\tau$, $\tau \in \{0, \frac13\}^n$. Vậy chỉ cần chặn một $M^\tau$. Với một độ đo Radon $\mu$ gọi $M_\mu^\tau$ là hàm cực đại của $\mu$ trên các hình lập phương của $\mathcal{D}^\tau$. Theo @thm:hmx-dyadic cho lưới này, chuẩn của nó trên $L^q(\mu)$ không quá $q'$.

*Một hình lập phương.* Cho $v = w^{1 - p'}$, cho $Q \in \mathcal{D}^\tau$ và $x \in Q$. Đặt $G = M_v^\tau(f v^{-1})$. Trung bình của $f v^{-1}$ trên $Q$ đối với độ đo $v \, dx$ không quá $G(y)$ với mỗi $y \in Q$. Vậy
$$ (f_Q)^{p-1} = (v_Q)^{p-1} \Big( \frac{1}{v(Q)} \int_Q f v^{-1} \, v \, dy \Big)^{p-1} \le \frac{[w]_{A_p}}{w_Q} \cdot \frac{1}{|Q|} \int_Q G^{p-1} \, dy . $$
Vế phải là $[w]_{A_p}$ nhân với trung bình của $G^{p-1} w^{-1}$ trên $Q$ đối với độ đo $w \, dx$. Lấy cận trên đúng theo $Q$ ta được
$$ (M^\tau f)^{p-1} \le [w]_{A_p} \, M_w^\tau \big( G^{p-1} w^{-1} \big) . $$ {#eq:hwt-lerner}

*Các chuẩn.* Ta nâng @eq:hwt-lerner lên lũy thừa $\frac{p}{p-1} = p'$ và lấy tích phân đối với $w \, dx$. Chuẩn của $M_w^\tau$ trên $L^{p'}(w)$ không quá $p$, và $(G^{p-1} w^{-1})^{p'} w = G^p w^{1-p'} = G^p v$. Chuẩn của $M_v^\tau$ trên $L^p(v)$ không quá $p'$, và $(f v^{-1})^p v = f^p v^{1-p} = f^p w$. Do đó
$$ \int (M^\tau f)^p \, w \, dx \le [w]_{A_p}^{p'} \, p^{p'} \int G^p \, v \, dx \le [w]_{A_p}^{p'} \, p^{p'} \, (p')^p \int f^p \, w \, dx . $$
Căn bậc $p$ là $\lVert M^\tau f \rVert_{L^p(w)} \le p' \, p^{1/(p-1)} \, [w]_{A_p}^{1/(p-1)} \lVert f \rVert_{L^p(w)}$. Lũy thừa bậc $p$ của giá trị lớn nhất theo $\tau$ không quá tổng của $2^n$ lũy thừa như vậy.
:::

Với hàm cực đại nhị phân trên $L^2(w)$ hằng số là $4 [w]_{A_2}$. Đây là chứng minh thứ hai rằng $M$ bị chặn trên $L^p(w)$, và nó không dùng Mục 9.4. Số mũ $\frac{1}{p-1}$ không thể nhỏ hơn (@exr:hwt-sharp-exponent). Trong @fig:hwt-growth ta thấy sự tăng với các hàm trọng lũy thừa.

::: figure fig:hwt-growth {fig=n13-hwt-growth width=0.8}
Chuẩn của $M_d$ trên $L^2(w)$ với các hàm trọng $w = |x|^a$ trên đường thẳng, chỉ xét các hàm không đổi trên các khoảng $[2^{-j-1}, 2^{-j})$, theo đặc trưng nhị phân. Cả hai trục có thang lôgarit. Các điểm đặc ứng với $a > 0$, và với các đặc trưng lớn chúng đi theo một đường thẳng có hệ số góc $1$. Các điểm rỗng ứng với $a < 0$. Đường nét đứt là cận $4 [w]$.
:::

## Các toán tử thưa

Với các tích phân kỳ dị, các chứng minh hiện nay so sánh $T$ với những toán tử dương có dạng đơn giản. Một lưới nhị phân là một trong các lưới $\mathcal{D}^\tau$ của Chương 1, hoặc ảnh của nó qua một phép tịnh tiến và một phép co giãn. Với nó @thm:hmx-dyadic đúng với cùng chứng minh.

::: definition def:hwt-sparse (Họ thưa) {lean="none: new; the Carleson project works with other families of cubes"}
Cho $0 < \eta \le 1$. Một họ $\mathcal{S}$ các hình lập phương của một lưới nhị phân là một **họ thưa** với hằng số $\eta$ nếu điều sau đúng. Mỗi $Q \in \mathcal{S}$ có một tập con đo được $E_Q$ với $|E_Q| \ge \eta |Q|$, và các tập $E_Q$ rời nhau. Toán tử thưa của $\mathcal{S}$ là
$$ \mathcal{A}_{\mathcal{S}} f = \sum_{Q \in \mathcal{S}} f_Q \, 1_Q . $$ {#eq:hwt-sparse-operator}
:::

Các hình lập phương có thể nằm trong nhau, nhưng mỗi hình giữ một tỉ phần cố định cho riêng mình (@fig:hwt-sparse). Trong chứng minh của @thm:hwt-reverse-holder các hình lập phương của mọi $U_k$ tạo thành một họ thưa với $E_{Q_j} = Q_j \setminus U_{k+1}$ và hằng số $\frac12$.

::: figure fig:hwt-sparse {fig=n13-hwt-sparse width=0.95}
Một họ thưa gồm tám khoảng nhị phân trong $[0, 1)$ thuộc bốn thế hệ. Phần đậm của mỗi khoảng là tập $E_Q$ của nó. Các tập $E_Q$ rời nhau, và mỗi tập có ít nhất một nửa độ dài của khoảng của nó.
:::

::: theorem thm:hwt-sparse (Toán tử thưa trên $L^2(w)$) {lean="none: new; Mathlib has no classes of weights"}
Cho $\mathcal{S}$ là một họ thưa với hằng số $\eta$ trong một lưới nhị phân, và cho $w \in A_2$. Khi đó với $f \in L^2(w)$ tổng @eq:hwt-sparse-operator hội tụ tuyệt đối hầu khắp nơi, và
$$ \lVert \mathcal{A}_{\mathcal{S}} f \rVert_{L^2(w)} \le \frac4\eta \, [w]_{A_2} \, \lVert f \rVert_{L^2(w)} . $$ {#eq:hwt-sparse}
:::

::: proof
Ta có thể giả sử $f \ge 0$. Cho $h \ge 0$ thuộc $L^2(w)$, và cho $v = \frac1w$. Gọi $M_d^v$ và $M_d^w$ là các hàm cực đại của các độ đo $v \, dx$ và $w \, dx$ trên các hình lập phương của lưới. Với $Q \in \mathcal{S}$
$$ f_Q \int_Q h \, w \, dx = \Big( \frac{1}{v(Q)} \int_Q \frac fv \, v \, dx \Big) \Big( \frac{1}{w(Q)} \int_Q h \, w \, dx \Big) \, \frac{v(Q) \, w(Q)}{|Q|} . $$
Thừa số cuối là $v_Q w_Q |Q| \le [w]_{A_2} |Q| \le \frac1\eta [w]_{A_2} |E_Q|$. Hai trung bình không quá $M_d^v(\frac fv)(x)$ và $M_d^w h(x)$ với mỗi $x \in E_Q$. Vì các tập $E_Q$ rời nhau, tổng theo $Q$ cho
$$ \int \mathcal{A}_{\mathcal{S}} f \cdot h \, w \, dx \le \frac{[w]_{A_2}}{\eta} \sum_{Q \in \mathcal{S}} \int_{E_Q} M_d^v \Big( \frac fv \Big) M_d^w h \, dx \le \frac{[w]_{A_2}}{\eta} \int M_d^v \Big( \frac fv \Big) v^{1/2} \cdot M_d^w h \, w^{1/2} \, dx , $$
vì $v w = 1$. Theo bất đẳng thức Cauchy-Schwarz và @thm:hmx-dyadic với $p = 2$ tích phân cuối không quá $2 \, \lVert \frac fv \rVert_{L^2(v)} \cdot 2 \, \lVert h \rVert_{L^2(w)} = 4 \, \lVert f \rVert_{L^2(w)} \lVert h \rVert_{L^2(w)}$. Với $h = 1_E$ điều này cho thấy $\mathcal{A}_{\mathcal{S}} f$ khả tích đối với $w \, dx$ trên mỗi tập $E$ có $w(E) < \infty$. Vậy nó hữu hạn hầu khắp nơi, và @lem:hip-converse cho @eq:hwt-sparse.
:::

## Định lý $A_2$ {#sec:hwt-n37-link}

Cho $T$ là một toán tử Calderón-Zygmund. Năm 2013 Lerner chứng minh [@lerner2013] rằng
$$ \lVert Tf \rVert_{L^2(w)} \le C \, \sup_{\mathcal{S}} \, \lVert \mathcal{A}_{\mathcal{S}} |f| \, \rVert_{L^2(w)} $$ {#eq:hwt-domination}
với mỗi hàm trọng $w$ và mỗi hàm bị chặn $f$ có giá compact. Ở đây $\mathcal{S}$ chạy qua các họ thưa với một hằng số cố định $\eta$ trong mọi lưới nhị phân, và $C$ chỉ phụ thuộc vào $T$ và $n$. Cùng với @thm:hwt-sparse điều này cho định lý $A_2$:
$$ \lVert Tf \rVert_{L^2(w)} \le C \, [w]_{A_2} \, \lVert f \rVert_{L^2(w)} \qquad (w \in A_2) . $$ {#eq:hwt-a2-theorem}
Hytönen chứng minh nó đầu tiên vào năm 2012, bằng một phương pháp khác [@hytonen2012]. Ta phát biểu cả hai kết quả mà không chứng minh. Tập N37 chứng minh chúng, cùng với các cận tại từng điểm bằng các toán tử thưa.

Một dạng của @thm:hwt-extrapolation với các hằng số chính xác cho lũy thừa $\max(1, \frac{1}{p-1})$ của $[w]_{A_p}$ trên $L^p(w)$, và đây là lũy thừa tốt nhất với biến đổi Hilbert [@hytonen2012].

::: check chk:hwt-sharp
1. Theo @thm:hwt-buckley, ta được lũy thừa nào của $[w]_{A_p}$ với $p = 3$ và với $p = \frac32$?
2. Họ mọi khoảng nhị phân trong $[0, 1)$ có thưa không?
3. Chứng minh của @thm:hwt-buckley dùng các hình lập phương nhị phân ở đâu?
:::
