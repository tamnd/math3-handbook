---
title: "Vectơ ngắn nhất"
source: content/C7-combinatorial-optimization/09-submodular-functions/06-subm-minimum-norm.md
source_hash: "263e6ad6"
translator: agent
reviewed_by: ""
---

Định lý của mục trước yêu cầu tìm một điểm của $B(f)$ có tổng các tọa độ âm lớn nhất. Có thể có nhiều điểm như vậy. Với xưởng, $(-2, -1, 1)$ là một điểm, và $(-\tfrac32, -\tfrac32, 1)$ là một điểm khác. Điểm thứ hai có một điều đặc biệt: không điểm nào của $B(f)$ gần gốc tọa độ hơn. Nó trả lời câu hỏi cho mọi tập có giá trị nhỏ nhất cùng một lúc.

Tập $B(f)$ khác rỗng, đóng và lồi. Vậy nó có đúng một điểm $x^*$ có độ dài $\lVert x^* \rVert$ nhỏ nhất (@thm:cvxs-projection). Ta gọi $x^*$ là **điểm có chuẩn nhỏ nhất** (minimum norm point) của $B(f)$. Để chứng minh rằng một điểm $x^*$ là điểm đó, ta cần $x^* z \ge \lVert x^* \rVert^2$ với mọi $z \in B(f)$, theo phần 2 của định lý ấy với $y = 0$. Chỉ cần kiểm tra tại các góc. Với xưởng, $\lVert x^* \rVert^2 = \tfrac94 + \tfrac94 + 1 = \tfrac{11}{2}$, và bốn góc cho $\tfrac{11}{2}$, $\tfrac{11}{2}$, $\tfrac{31}{2}$ và $\tfrac{31}{2}$. @fig:subm-norm cho thấy điểm này.

::: figure fig:subm-norm {fig=c7-subm-norm width=0.85}
Đa diện cơ sở của xưởng trong mặt phẳng của chính nó. Điểm $O$ là chân đường vuông góc hạ từ gốc tọa độ xuống mặt phẳng này, và đường tròn nét đứt quanh nó chạm đa diện tại $x^* = (-\tfrac32, -\tfrac32, 1)$. Các điểm 1 đến 4 là $x_1, \dots, x_4$ của phương pháp dưới đây. Các đường nét chấm nối chúng theo thứ tự này.
:::

::: theorem thm:subm-minimum-norm (Fujishige: vectơ ngắn nhất biết các tập có giá trị nhỏ nhất) {lean="none: Mathlib không có đa diện cơ sở; được các phép thử Go kiểm tra"}
Cho $f$ là một hàm dưới môđun trên các tập con của một tập hữu hạn $E$ với $f(\emptyset) = 0$, và cho $x^*$ là điểm có chuẩn nhỏ nhất của $B(f)$. Đặt
$$ S^- = \{e : x^*_e < 0\}, \qquad S^0 = \{e : x^*_e \le 0\} . $$
Cả hai tập đều có giá trị nhỏ nhất của $f$. Mỗi tập $S$ có giá trị nhỏ nhất thỏa mãn $S^- \subseteq S \subseteq S^0$.
:::

::: proof
*Các tập mức là chặt.* Với một số thực $t$, đặt $A = \{e : x^*_e \le t\}$. Ta khẳng định rằng $A$ chặt đối với $x^*$. Cho $e \in A$ và $a \notin A$, nên $x^*_e < x^*_a$. Nếu không có tập chặt nào chứa $e$ mà không chứa $a$, thì $x' = x^* + \delta (\chi^{\{e\}} - \chi^{\{a\}})$ nằm trong $B(f)$ với mỗi $\delta > 0$ nhỏ (@lem:subm-tight). Nhưng
$$ \lVert x' \rVert^2 = \lVert x^* \rVert^2 - 2 \delta (x^*_a - x^*_e) + 2 \delta^2 < \lVert x^* \rVert^2 \qquad \text{với } 0 < \delta < x^*_a - x^*_e , $$
mà $x^*$ là vectơ ngắn nhất. Vậy có một tập chặt như thế với mọi $e \in A$ và $a \notin A$, và $A$ chặt theo phần 2 của bổ đề.

*Hai tập có giá trị nhỏ nhất.* Với $t = 0$, ta thấy $S^0$ chặt. Nếu $S^- \neq \emptyset$, gọi $t$ là tọa độ âm lớn nhất. Khi đó $A = S^-$, nên $S^-$ cũng chặt, còn $\emptyset$ thì luôn chặt. Cả hai tập chứa mọi tọa độ âm và không chứa tọa độ dương nào. Vậy $f(S^-) = f(S^0) = x^{*-}(E)$, và theo @eq:subm-easy-half, đây là một cận dưới cho mọi giá trị.

*Mọi tập có giá trị nhỏ nhất.* Giả sử $f(S) = x^{*-}(E)$. Khi đó có dấu bằng ở mọi chỗ của @eq:subm-easy-half với $x = x^*$. Dấu bằng thứ nhất nói rằng $S$ chứa mọi tọa độ âm. Dấu bằng thứ hai nói rằng $S$ không chứa tọa độ dương nào.
:::

Trong xưởng, $S^- = S^0 = \{1, 2\}$, nên lựa chọn tốt nhất này là duy nhất. Chứng minh cho thấy nhiều hơn: với *mỗi* số $t$, tập các phần tử có tọa độ không vượt quá $t$ là chặt. Giả sử người chủ phải trả một khoản thuế $t$ cho mỗi dự án, nên $f$ trở thành $f(S) + t \lvert S \rvert$. Đa diện cơ sở tịnh tiến theo vectơ $(t, \dots, t)$. Tổng $x(E)$ không đổi trên đa diện, nên vectơ ngắn nhất cũng dời đi như vậy. Vì thế $\{e : x^*_e \le -t\}$ là lựa chọn lớn nhất trong các lựa chọn tốt nhất khi thuế là $t$. Một vectơ trả lời câu hỏi cho mọi mức thuế.

## Đến gần điểm này

Làm sao tìm được $x^*$? Ta cực tiểu hóa $\tfrac12 \lVert x \rVert^2$ trên $B(f)$. Đa diện này có thể có $n!$ góc, nhưng thuật toán tham lam cực tiểu hóa được mỗi hàm tuyến tính trên nó. Phương pháp Frank-Wolfe của C4 không cần gì khác (@eq:gdes-frank-wolfe). Tại điểm $x_k$, gradient của $\tfrac12 \lVert x \rVert^2$ là chính $x_k$. Vậy một bước là:

- sắp xếp các phần tử sao cho các tọa độ của $x_k$ tăng dần, và gọi $s_k$ là vectơ tham lam của thứ tự này;
- đặt $x_{k+1} = (1 - \gamma_k) x_k + \gamma_k s_k$ với $\gamma_k = 2/(k + 2)$.

Các phần tử có tọa độ quá lớn đứng về cuối thứ tự, nên chúng nhận một giá trị tăng thêm nhỏ. Phương pháp bắt đầu tại một $x_0 \in B(f)$ nào đó. Vì $\gamma_0 = 1$, bước đầu tiên cho $x_1 = s_0$. Với xưởng, lấy $x_0 = (-4, 1, 1)$, và khi đó $x_1 = (2, -5, 1)$. Thứ tự tăng dần của các tọa độ của $x_1$ là 2, 3, 1, với góc $(-8, 1, 5)$, và $x_2 = \tfrac13 x_1 + \tfrac23 (-8, 1, 5) = (-\tfrac{14}{3}, -1, \tfrac{11}{3})$. Các điểm tiếp theo là $(-\tfrac43, -3, \tfrac73)$ và $(-\tfrac{12}{5}, -\tfrac75, \tfrac95)$.

Gradient của $\tfrac12 \lVert x \rVert^2$ có hằng số Lipschitz 1. Gọi $D$ là khoảng cách lớn nhất giữa hai điểm của $B(f)$. Với điểm xuất phát $x_0 \in B(f)$, @prop:gdes-frank-wolfe nói rằng
$$ \tfrac12 \lVert x_k \rVert^2 - \tfrac12 \lVert x^* \rVert^2 \le \frac{2 D^2}{k + 2} \qquad (k \ge 1) . $$ {#eq:subm-fw-rate}

## Từ một điểm gần đúng đến một tập

Một điểm gần $x^*$ không phải là $x^*$. Các tọa độ nhỏ của nó có thể sai dấu, nên ta không đọc được $S^-$ từ nó. Nhưng ta có thể sắp xếp các tọa độ và hỏi giá trị của $n$ tập mà chúng cho. Tập tốt nhất trong số đó tốt đến mức nào? Ta đo độ tốt của $x$ bằng khe mà @eq:gdes-fw-gap dùng.

::: proposition prop:subm-rounding (Từ khe đến một tập) {lean="none: Mathlib không có đa diện cơ sở; được các phép thử Go kiểm tra"}
Cho $f$ dưới môđun với $f(\emptyset) = 0$ và $\lvert E \rvert = n \ge 1$. Với $x \in B(f)$, gọi
$$ \varepsilon = \max \{x (x - s) : s \in B(f)\} $$ {#eq:subm-gap}
là khe đối ngẫu của $\tfrac12 \lVert x \rVert^2$ tại $x$. Sắp thứ tự các phần tử sao cho $x_{e_1} \le \dots \le x_{e_n}$. Khi đó một trong các tập $E_0 = \emptyset, E_1, \dots, E_n$ thỏa mãn
$$ f(E_i) \le x^-(E) + \sqrt{n \varepsilon / 2} \le \min f + \sqrt{n \varepsilon / 2} . $$ {#eq:subm-rounding}
Nếu $f$ có giá trị nguyên và $\varepsilon < 2/n$, thì tập này có giá trị nhỏ nhất của $f$.
:::

::: proof
*Khe là một diện tích.* Giá trị lớn nhất trong @eq:subm-gap đạt được tại vectơ tham lam $s$ của thứ tự này, với $s(E_i) = f(E_i)$. Đặt $d_i = f(E_i) - x(E_i) \ge 0$. Khi đó $d_0 = d_n = 0$, và $x_{e_i} - s_{e_i} = d_{i-1} - d_i$. Vậy
$$ \varepsilon = \sum_{i=1}^{n} x_{e_i} (d_{i-1} - d_i) = \sum_{i=1}^{n-1} (x_{e_{i+1}} - x_{e_i}) d_i . $$
Với một số thực $t$, đặt $A_t = \{e : x_e \le t\}$ và $d(t) = f(A_t) - x(A_t)$. Với $x_{e_i} \le t < x_{e_{i+1}}$, ta có $A_t = E_i$, nên $\varepsilon = \int_{-\infty}^{\infty} d(t) \, dt$.

*Diện tích này lớn.* Gọi $\delta$ là số nhỏ nhất trong các số $f(E_i) - x^-(E)$. Nó không âm theo @eq:subm-easy-half. Gọi $m$ là số tọa độ âm và $p$ là số tọa độ dương. Nếu $m = 0$, tập $E_0$ cho thấy $\delta = 0$. Nếu $p = 0$, tập $E_n$ cho thấy $\delta = 0$, vì $f(E) = x(E) = x^-(E)$. Bây giờ giả sử $m, p \ge 1$. Mọi tập $A_t$ đều nằm trong số các $E_i$, nên
$$ d(t) \ge \delta - \bigl( x(A_t) - x^-(E) \bigr) . $$
Với $t \ge 0$, biểu thức trong ngoặc là tổng của các tọa độ dương không vượt quá $t$, và tổng này nhiều nhất là $pt$. Với $t < 0$, nó là tổng của $\lvert x_e \rvert$ trên các tọa độ nằm giữa $t$ và 0, và tổng này nhiều nhất là $m \lvert t \rvert$. Vậy $d(t) \ge \delta - pt$ ở bên phải và $d(t) \ge \delta - m \lvert t \rvert$ ở bên trái, và luôn có $d(t) \ge 0$. Diện tích dưới $d$ ít nhất bằng diện tích của hai tam giác có chiều cao $\delta$ và các bề rộng $\delta / p$ và $\delta / m$:
$$ \varepsilon \ge \frac{\delta^2}{2} \Bigl( \frac1p + \frac1m \Bigr) \ge \frac{\delta^2}{2} \cdot \frac{4}{p + m} \ge \frac{2 \delta^2}{n} . $$
Ở đây $(p + m)^2 \ge 4pm$ cho bước thứ hai. Vậy $\delta \le \sqrt{n \varepsilon / 2}$. Vì $x^-(E) \le \min f$, điều này chứng minh @eq:subm-rounding.

*Số nguyên.* Nếu $\varepsilon < 2/n$, thì $f(E_i) < \min f + 1$, nên $f(E_i) = \min f$.
:::

Với điểm $x_4$ của xưởng, thứ tự tăng dần là 1, 2, 3, và tập $E_2 = \{1, 2\}$ có giá trị $-3$. Chứng chỉ là $x_4^-(E) = -\tfrac{12}{5} - \tfrac75 = -3.8$. Mọi giá trị đều nguyên, nên không có giá trị nào dưới $-3$. Bốn vòng, mỗi vòng $3$ câu hỏi, chứng minh điều này, mặc dù $x_4$ không phải là $x^*$.

Năm 1976, Wolfe đưa ra một phương pháp khác để tìm điểm gần nhất của một đa diện [@wolfe1976]. Cuốn sách của Bach mô tả phương pháp ấy và so sánh nhiều phương pháp loại này [@bach2013]. Ta vẫn dùng phương pháp Frank-Wolfe, vì các vòng của nó ngắn và @eq:subm-fw-rate là một cận cho số vòng.

::: check chk:subm-minimum-norm
1. Điểm có chuẩn nhỏ nhất của hình lục giác trong @ex:subm-hexagon là gì, và nó cho những tập nào có giá trị nhỏ nhất?
2. Tính khe $\varepsilon$ tại góc $(2, -5, 1)$ của xưởng. So sánh $\delta$ trong chứng minh với $\sqrt{n \varepsilon / 2}$.
3. Mọi tọa độ của $x^*$ đều khác 0. Bạn biết gì về các tập có giá trị nhỏ nhất?
4. Điểm có chuẩn nhỏ nhất của xưởng là $(-\tfrac32, -\tfrac32, 1)$. Với những mức thuế $t$ nào thì tốt nhất là không nhận dự án nào?
:::
