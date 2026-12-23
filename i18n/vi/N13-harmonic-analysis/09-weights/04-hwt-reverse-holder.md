---
title: "Hölder ngược"
source: content/N13-harmonic-analysis/09-weights/04-hwt-reverse-holder.md
source_hash: "43b9ab55"
translator: agent
reviewed_by: ""
---

Theo bất đẳng thức Hölder trung bình của $w$ trên $Q$ không quá $\big( \frac{1}{|Q|} \int_Q w^{1+\varepsilon} \, dx \big)^{1/(1+\varepsilon)}$. Với một trọng $A_p$ bất đẳng thức ngược lại đúng với một hằng số, cho mọi hình lập phương và cùng một $\varepsilon > 0$. Đây là **tính chất Hölder ngược** của $w$.

::: theorem thm:hwt-reverse-holder (Bất đẳng thức Hölder ngược) {lean="none: new; the stopping argument is not in Mathlib"}
Cho $1 \le p < \infty$ và $w \in A_p$. Đặt $\eta = 1 - \frac{2^{-p}}{[w]_{A_p}}$ và định nghĩa $\varepsilon > 0$ bởi $2^{(n+1) \varepsilon} = \eta^{-1/2}$. Khi đó với mỗi hình lập phương $Q$
$$ \Big( \frac{1}{|Q|} \int_Q w^{1 + \varepsilon} \, dx \Big)^{1/(1 + \varepsilon)} \le D \, w_Q , \qquad D = 2^{p + 2} \, [w]_{A_p} . $$ {#eq:hwt-reverse-holder}
:::

Chứng minh dùng các hình lập phương dừng của $w$ ở các độ cao $\alpha_k = 2^{(n+1)k} w_Q$. Chúng lấp đầy các tập $U_0 \supseteq U_1 \supseteq \dots$ trong $Q$. Trong mỗi hình lập phương của $U_k$ tập $U_{k+1}$ chiếm không quá một nửa độ đo $dx$. Theo @eq:hwt-share nó chiếm không quá tỉ phần $\eta < 1$ của độ đo $w \, dx$. Vậy $w(U_k)$ giảm như $\eta^k$. Sự giảm này thắng sự tăng của $w^\varepsilon \approx \alpha_k^\varepsilon$, nếu $\varepsilon$ nhỏ (@fig:hwt-stopping).

::: figure fig:hwt-stopping {fig=n13-hwt-stopping width=0.95}
Các hình lập phương dừng trong hình vuông đơn vị của một hàm trọng là tích các lũy thừa của các khoảng cách tới hai điểm. Để dễ nhìn hơn, các độ cao là $\alpha_0 = w_Q$ và $\alpha_1 = 3 w_Q$. Trái: các hình của $U_0$. Phải: các hình của $U_1$ trong các hình của $U_0$.
:::

::: proof
Gọi $\mathcal{D}(Q)$ là họ gồm $Q$, $2^n$ con của nó, các con của chúng, và cứ thế tiếp tục. Với $k \ge 0$ gọi $U_k$ là hợp của các hình lập phương tối đại $Q_1, Q_2, \dots$ trong $\mathcal{D}(Q)$ mà trên đó trung bình của $w$ lớn hơn $\alpha_k$. Trung bình trên $Q$ là $\alpha_0$, nên $Q$ không phải là một trong số đó, và mỗi $Q_j$ có một cha trong $\mathcal{D}(Q)$ với trung bình không quá $\alpha_k$. Do đó
$$ \alpha_k < w_{Q_j} \le 2^n \alpha_k . $$ {#eq:hwt-stopping}
Như trong @eq:hmx-stopping-outside, $w \le \alpha_k$ hầu khắp nơi trên $Q \setminus U_k$.

*Một bước.* Một hình lập phương dừng $R$ của $\alpha_{k+1}$ có $w_R > \alpha_k$. Vậy nó nằm trong một trong các hình $Q_j$ của $U_k$. Với $j$ cố định, tổng trên các hình $R \subseteq Q_j$ cho
$$ |Q_j \cap U_{k+1}| = \sum_R |R| \le \frac{1}{\alpha_{k+1}} \int_{Q_j} w \, dx \le \frac{2^n \alpha_k}{\alpha_{k+1}} \, |Q_j| = \frac12 |Q_j| . $$
Đặt $E = Q_j \setminus U_{k+1}$. Khi đó $|E| \ge \frac12 |Q_j|$, và @eq:hwt-share cho $w(E) \ge \frac{2^{-p}}{[w]_{A_p}} \, w(Q_j)$. Vậy $w(Q_j \cap U_{k+1}) \le \eta \, w(Q_j)$. Ta lấy tổng theo $j$. Bằng quy nạp $|U_k| \le 2^{-k} |Q|$ và $w(U_k) \le \eta^k \, w(Q)$ với $k \ge 0$.

*Tổng.* Tập $\bigcap_k U_k$ có độ đo không. Trên $Q \setminus U_0$ ta có $w \le w_Q$, và trên $U_k \setminus U_{k+1}$ ta có $w \le \alpha_{k+1}$, hầu khắp nơi. Do đó
$$ \int_Q w^{1 + \varepsilon} \, dx \le w_Q^\varepsilon \, w(Q) + \sum_{k=0}^\infty \alpha_{k+1}^\varepsilon \, w(U_k) \le w_Q^\varepsilon \, w(Q) \Big( 1 + \sum_{k=0}^\infty 2^{(n+1)(k+1) \varepsilon} \eta^k \Big) . $$
Theo cách chọn $\varepsilon$ tổng cuối là $\eta^{-1/2} \sum_k \eta^{k/2} = \frac{\eta^{-1/2}}{1 - \eta^{1/2}} \le \frac{2 \eta^{-1/2}}{1 - \eta}$. Ở đây $\frac{1}{1 - \eta} = 2^p [w]_{A_p}$. Vì $p \ge 1$ và $[w]_{A_p} \ge 1$, ta có $\eta \ge \frac12$. Vậy biểu thức trong ngoặc không quá $1 + 2 \sqrt2 \cdot 2^p [w]_{A_p} \le 4 \cdot 2^p [w]_{A_p} = D$. Ta chia cho $|Q|$ và thấy rằng trung bình của $w^{1 + \varepsilon}$ không quá $D \, w_Q^{1 + \varepsilon}$. Vì $D \ge 1$, căn bậc $1 + \varepsilon$ cho @eq:hwt-reverse-holder.
:::

Cận là một chuỗi tường minh, nên ta không bao giờ trừ một tích phân có thể vô hạn. Chứng minh chỉ dùng @eq:hwt-share cho các tập có $|E| \ge \frac12 |Q|$. Nếu ta thay $[w]_{A_p}$ bằng một số $A$ lớn hơn trong $\eta$, $\varepsilon$ và $D$, chứng minh vẫn đúng. Vậy $\varepsilon$ và $D$ chỉ phụ thuộc vào $n$, $p$ và một cận trên của $[w]_{A_p}$. Mọi hằng số sau này đều có tính chất đó.

## Định lý Muckenhoupt

::: theorem thm:hwt-muckenhoupt (Định lý Muckenhoupt) {lean="none: new; Mathlib has no weighted bound of a maximal function"}
Cho $1 < p < \infty$ và cho $w$ là một hàm trọng.

1. Nếu $w \in A_p$, thì có $q$ với $1 < q < p$ và $w \in A_q$.
2. Có một hằng số $C$ với $\lVert Mf \rVert_{L^p(w)} \le C \lVert f \rVert_{L^p(w)}$ với mọi $f \in L^p(w)$ khi và chỉ khi $w \in A_p$.

Với $w \in A_p$ ta có thể chọn $q$, một cận của $[w]_{A_q}$ và $C$ sao cho chúng chỉ phụ thuộc vào $n$, $p$ và một cận trên của $[w]_{A_p}$.
:::

::: proof
*Phần 1.* Hàm trọng đối ngẫu $v = w^{1 - p'}$ thuộc $A_{p'}$ theo @eq:hwt-dual. Gọi $\varepsilon$ và $D$ là các số của @thm:hwt-reverse-holder với $v$ và $p'$. Định nghĩa $q$ bởi $q - 1 = \frac{p - 1}{1 + \varepsilon}$. Khi đó $1 < q < p$, và $w^{-1/(q-1)} = w^{-(1 + \varepsilon)/(p - 1)} = v^{1 + \varepsilon}$. Vậy với mỗi hình lập phương
$$ w_Q \Big( \frac{1}{|Q|} \int_Q w^{-1/(q-1)} \, dx \Big)^{q-1} = w_Q \Big( \frac{1}{|Q|} \int_Q v^{1 + \varepsilon} \, dx \Big)^{(p-1)/(1 + \varepsilon)} \le D^{p-1} \, w_Q \, (v_Q)^{p-1} . $$
Do đó $[w]_{A_q} \le D^{p-1} [w]_{A_p}$.

*Phần 2.* Nếu $M$ bị chặn trên $L^p(w)$, bất đẳng thức Markov cho @eq:hwt-weak, và $w \in A_p$ theo @thm:hwt-weak. Bây giờ cho $w \in A_p$, và cho $q$ như trong phần 1. Theo @thm:hwt-weak, $M$ có kiểu yếu $(q, q)$ đối với độ đo $w \, dx$. Ta cũng có $\lVert Mf \rVert_\infty \le \lVert f \rVert_\infty$, và $L^\infty(w) = L^\infty$. Toán tử $M$ dưới tuyến tính trên $L^q(w) + L^\infty(w)$, và ở đó nó có giá trị hữu hạn hầu khắp nơi. Vậy @thm:hip-marcinkiewicz cho cận trong $L^p(w)$.
:::

Nếu $w$ thuộc một $A_p$ nào đó, thì theo phần 1 tập mọi $p$ như vậy là một khoảng mở $(p_0, \infty)$, hoặc là khoảng $[1, \infty)$ nếu nó chứa $1$.

## Lớp $A_\infty$ và tính nhân đôi

::: definition def:hwt-a-infinity (Trọng $A_\infty$) {lean="none: new; Mathlib has no classes of weights"}
Một hàm trọng là một **trọng $A_\infty$** nếu nó thuộc $A_p$ với một $p$ nào đó mà $1 \le p < \infty$ (@fig:hwt-classes).
:::

::: figure fig:hwt-classes {fig=n13-hwt-classes width=0.8}
Các lớp hàm trọng $A_1 \subset A_2 \subset A_\infty$ trên đường thẳng, với một hàm trọng trong mỗi phần. Hàm trọng $e^x$ không thuộc lớp nào trong số đó.
:::

Theo @eq:hwt-share một tập $E$ có độ đo có trọng nhỏ trong $Q$ chiếm một tỉ phần nhỏ của $Q$. Bất đẳng thức Hölder ngược cho chiều kia. Với $E \subseteq Q$ và $\theta = \frac{\varepsilon}{1 + \varepsilon}$, bất đẳng thức Hölder với các số mũ $\frac1\theta$ và $1 + \varepsilon$ cho $w(E) \le |E|^\theta \big( \int_Q w^{1 + \varepsilon} \, dx \big)^{1/(1+\varepsilon)}$. Vậy với $D$ của @eq:hwt-reverse-holder
$$ \frac{w(E)}{w(Q)} \le D \Big( \frac{|E|}{|Q|} \Big)^\theta \qquad (E \subseteq Q \text{ đo được}) . $$ {#eq:hwt-a-infinity}
Mỗi trọng $A_\infty$ thỏa mãn điều này với một $D \ge 1$ và một $\theta > 0$ nào đó. Ngược lại, một hàm trọng thỏa mãn @eq:hwt-a-infinity cho mọi hình lập phương với $D$ và $\theta > 0$ cố định là một trọng $A_\infty$. Ta không dùng điều này, và chứng minh nằm trong [@stein1993, Chapter V].

::: definition def:hwt-doubling (Độ đo nhân đôi) {lean="none: Mathlib has IsUnifLocDoublingMeasure, which asks for the bound at small radii only"}
Một độ đo Radon $\mu \ne 0$ trên $\mathbb{R}^n$ là một **độ đo nhân đôi** nếu có một hằng số $C$ với $\mu(2Q) \le C \mu(Q)$ cho mọi hình lập phương $Q$.
:::

Cho $w \in A_p$. Khi đó @eq:hwt-share với $Q \subset 2Q$ cho $w(2Q) \le 2^{np} [w]_{A_p} w(Q)$. Vậy $w \, dx$ là độ đo nhân đôi với mỗi trọng $A_\infty$.

::: example ex:hwt-exponential (Hàm trọng $e^x$)
Cho $Q = [c - r, c + r]$ và $w = e^x$. Khi đó $w(Q) = e^c (e^r - e^{-r})$, và $\frac{w(2Q)}{w(Q)} = \frac{e^{2r} - e^{-2r}}{e^r - e^{-r}} = e^r + e^{-r}$. Số này không có cận khi $r \to \infty$. Vậy $e^x \, dx$ không phải là độ đo nhân đôi, và $e^x$ không thuộc lớp $A_p$ nào.
:::

Có độ đo nhân đôi là chưa đủ để thuộc $A_p$: Fefferman và Muckenhoupt tìm ra các hàm trọng không thuộc $A_p$ nào nhưng có độ đo nhân đôi [@feffermanmuckenhoupt1974].

Gradient của các nghiệm của phương trình eliptic thỏa mãn một bất đẳng thức tương tự, với các hình lập phương lớn hơn ở vế phải. Khi đó bổ đề Gehring cho một số mũ cao hơn (N11, Chương 7).

::: check chk:hwt-reverse-holder
1. Hàm $w = |x|^{-1/2}$ trên đường thẳng thuộc $A_1$. Với những $\varepsilon$ nào bất đẳng thức Hölder ngược có thể đúng?
2. Trong chứng minh của @thm:hwt-reverse-holder, vì sao ta lấy $2^{(n+1)k}$ chứ không lấy $2^{nk}$ trong $\alpha_k$?
3. Cho $w \in A_3$ trên đường thẳng. Toán tử $M$ có bị chặn trên $L^4(w)$ không? Nó có bị chặn trên $L^{2.9}(w)$ không?
:::
