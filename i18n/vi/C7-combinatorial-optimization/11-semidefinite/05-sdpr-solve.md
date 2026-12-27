---
title: "Từ bài toán quy hoạch đến các con số"
source: content/C7-combinatorial-optimization/11-semidefinite/05-sdpr-solve.md
source_hash: "9d23b78d"
translator: agent
reviewed_by: ""
---

## Một câu trả lời gần đúng

Các vectơ tối ưu của chu trình có năm đỉnh có tọa độ $\cos 144^\circ = -\frac{1 + \sqrt5}{4}$. Giá trị $\frac58 (5 + \sqrt5)$ cũng không phải là một phân số, nên không máy nào tính bằng phân số có thể in ra một nghiệm chính xác. Trong ma trận của một chương trình giải, đường chéo chỉ gần bằng 1, và trị riêng nhỏ nhất có thể ở dưới 0 một chút.

Việc này mất bao lâu? Ta phát biểu kết quả đã biết mà không chứng minh. Cho các trọng số là các số hữu tỉ $w \ge 0$ có tổng $W$, và cho $\varepsilon > 0$ là số hữu tỉ. Khi đó có thể tính một ma trận đối xứng $\tilde X$ có các phần tử hữu tỉ và
$$ \lvert \tilde x_{ii} - 1 \rvert \le \varepsilon \text{ với mọi } i , \qquad \tilde X + \varepsilon I \succeq 0 , \qquad \sum_{ij} w_{ij} \frac{1 - \tilde x_{ij}}{2} \ge \operatorname{sdp}(G, w) - \varepsilon W $$ {#eq:sdpr-inexact}
trong thời gian đa thức theo độ dài của đầu vào và theo $\log\frac1\varepsilon$. Phương pháp ellipsoid làm được điều này [@grotschellovaszschrijver1981]. Các phương pháp điểm trong cũng làm được [@nesterov1994; @vandenberghe1996], và chúng là lựa chọn trong thực tế. Mục 9.7 của tập về tối ưu lồi có ý tưởng của các phương pháp này cho các bài toán quy hoạch nón.

Ta sửa một ma trận như vậy. Trước hết cộng $\varepsilon$ vào đường chéo, và việc này làm cho nó nửa xác định dương. Sau đó co giãn các vectơ về độ dài 1.

::: proposition prop:sdpr-accuracy (Một sai số nhỏ chỉ làm mất ít giá trị) {lean="none: phát biểu này nói về kết quả của một phương pháp số"}
Cho $w \ge 0$ với $W > 0$, cho $0 < \varepsilon < \frac14$, và cho $\tilde X$ là một ma trận đối xứng thỏa mãn @eq:sdpr-inexact. Đặt $e_i = \tilde x_{ii} + \varepsilon$, gọi $D$ là ma trận đường chéo có các phần tử $e_i$, và đặt $X' = D^{-1/2} ( \tilde X + \varepsilon I ) D^{-1/2}$. Khi đó $X'$ chấp nhận được cho @eq:sdpr-cut-program, và giá trị của nó ít nhất là $(1 - 4\varepsilon) \operatorname{sdp}(G, w)$. Nếu các vectơ của nó được làm tròn bằng một mặt phẳng ngẫu nhiên, thì trọng số kỳ vọng của lát cắt ít nhất là $(1 - 4 \varepsilon) \, \alpha_{\mathrm{GW}} \operatorname{opt}$. Với $\varepsilon = 10^{-4}$, số này lớn hơn $0.878 \operatorname{opt}$.
:::

::: proof
Ta có $1 \le e_i \le 1 + 2\varepsilon$, nên phép chia được phép. Ma trận $X'$ có các phần tử trên đường chéo $\frac{\tilde x_{ii} + \varepsilon}{e_i} = 1$. Nó nửa xác định dương, vì $z^{\mathsf T} X' z$ là giá trị của dạng toàn phương của $\tilde X + \varepsilon I$ tại vectơ $D^{-1/2} z$.

*Giá trị.* Cho $i \neq j$. Ma trận $\tilde X + \varepsilon I$ là một bảng các tích trong của các vectơ có độ dài $\sqrt{e_i}$. Vậy $\lvert \tilde x_{ij} \rvert \le \sqrt{e_i e_j}$. Vì $x'_{ij} = \tilde x_{ij} / \sqrt{e_i e_j}$, ta được $\lvert x'_{ij} - \tilde x_{ij} \rvert \le \sqrt{e_i e_j} - 1 \le 2 \varepsilon$. Vậy tổng $\sum_{ij} w_{ij} \frac12 (1 - x_{ij})$ thay đổi nhiều nhất $\sum_{ij} w_{ij} \cdot \frac12 \cdot 2\varepsilon = \varepsilon W$ khi ta đi từ $\tilde X$ đến $X'$, và giá trị của $X'$ ít nhất là $\operatorname{sdp}(G, w) - 2\varepsilon W$. Một đồng xu cho một lát cắt có trọng số kỳ vọng $\frac12 W$, nên $W \le 2 \operatorname{opt} \le 2 \operatorname{sdp}(G, w)$. Điều này chứng minh khẳng định thứ nhất. Khẳng định thứ hai là @thm:sdpr-goemans-williamson cho các vectơ của $X'$. Với $\varepsilon = 10^{-4}$, thừa số này lớn hơn $0.9996 \cdot 0.87856 > 0.8782$.
:::

Các căn bậc hai trong $D^{-1/2}$ cũng không hữu tỉ. Máy tính làm tròn chúng, và có thể làm cho sai số này nhỏ tùy ý. Mặt phẳng ngẫu nhiên chỉ cần hướng của các vectơ, nên chương trình có thể bỏ qua việc co giãn.

Việc sửa bài toán đối ngẫu còn đơn giản hơn. Nếu $\operatorname{Diag}(y) - \frac14 L$ có trị riêng nhỏ nhất ở dưới 0 một chút, hãy cộng một số nhỏ vào mọi $y_i$. Tổng tăng thêm $n$ lần số này, và khi đó nó là một cận trên đúng. Mục 11.9 làm điều này bằng phân số chính xác.

## Các nghiệm có ít chiều

Các vectơ của @eq:sdpr-cut-program có thể có tới $n$ tọa độ. Các vectơ tốt nhất cho chu trình có năm đỉnh chỉ cần hai tọa độ.

Hãy lấy một ví dụ. Một đồ thị có ba đỉnh và chỉ có cạnh 12, với trọng số 1. Bài toán quy hoạch muốn $v_1 = -v_2$, còn $v_3$ thì tự do. Lấy $v_1 = (1, 0)$, $v_2 = (-1, 0)$ và $v_3 = (0, 1)$. Bây giờ quay chậm $v_3$ đến $v_1$. Giá trị vẫn là 1, vì không cạnh nào chứa đỉnh 3. Khi $v_3$ đến $v_1$, mọi vectơ nằm trên một đường thẳng. Trong hình của các ma trận cỡ $3 \times 3$, ta đi dọc một đoạn thẳng gồm các nghiệm tối ưu đến đầu mút của nó, xem @fig:sdpr-rank.

::: figure fig:sdpr-rank {fig=c7-sdpr-rank width=0.95}
(a) Lại là các ma trận cỡ $3 \times 3$. Với một đồ thị có cạnh duy nhất 12, mọi điểm của đoạn thẳng đậm có $x_{12} = -1$ là tối ưu. Điểm $X$ ở giữa có hạng 2, và đường đi theo mũi tên kết thúc tại một điểm cực biên có hạng 1. (b) Hạng $r$ lớn nhất có $r(r+1)/2 \le n$ (các bậc thang nét liền) nằm dưới đường cong nét đứt $\sqrt{2n}$. Với lát cắt lớn nhất trong một đồ thị có $n$ đỉnh, từng ấy chiều là đủ.
:::

::: theorem thm:sdpr-low-rank (Một nghiệm tối ưu có hạng thấp) {lean="none: Mathlib không có bài toán quy hoạch nửa xác định"}
Cho $C, A_1, \dots, A_m$ là các ma trận đối xứng cỡ $n \times n$ và $b \in \mathbb{R}^m$. Giả sử bài toán quy hoạch
$$ \max \, \langle C, X \rangle \quad \text{với điều kiện} \quad \langle A_k, X \rangle = b_k \ \text{ với } k = 1, \dots, m , \quad X \succeq 0 $$ {#eq:sdpr-general}
có một nghiệm tối ưu. Khi đó nó có một nghiệm tối ưu với hạng $r$ thỏa mãn $\frac{r(r+1)}{2} \le m$.
:::

::: proof
Lấy một nghiệm tối ưu $X$ có hạng $r$ nhỏ nhất. Giả sử $\frac{r(r+1)}{2} > m$. Theo @prop:sdpr-gram, ta có thể viết $X = V V^{\mathsf T}$ với một ma trận $V$ cỡ $n \times r$ có các hàng là các vectơ.

*Một hướng.* Ta tìm một ma trận đối xứng $Z \neq 0$ cỡ $r \times r$ sao cho $\langle V^{\mathsf T} A_k V , Z \rangle = 0$ với $k = 1, \dots, m$. Đây là $m$ phương trình tuyến tính cho $\frac{r(r+1)}{2}$ phần tử tự do của $Z$. Số ẩn nhiều hơn số phương trình, nên một $Z$ như vậy tồn tại. Nếu cần, hãy thay $Z$ bằng $-Z$ để $Z$ có một trị riêng âm.

*Một đường đi.* Đặt $X(t) = V (I + tZ) V^{\mathsf T}$. Với mọi số thực $t$, ta có $\langle A_k, X(t) \rangle = \langle A_k, X \rangle + t \langle V^{\mathsf T} A_k V, Z \rangle = b_k$. Với $\lvert t \rvert$ nhỏ, ma trận $I + tZ$ xác định dương, nên $X(t) \succeq 0$ chấp nhận được với các $t$ dương nhỏ và với các $t$ âm gần 0. Giá trị $\langle C, X(t) \rangle = \langle C, X \rangle + t \, \langle V^{\mathsf T} C V, Z \rangle$ tuyến tính theo $t$, và nó lớn nhất tại $t = 0$ trong mọi $t$ gần 0 thuộc cả hai dấu. Vậy hệ số của $t$ bằng 0, và giá trị không bao giờ thay đổi.

*Điểm cuối.* Gọi $\mu < 0$ là trị riêng nhỏ nhất của $Z$. Tại $t = -\frac1\mu > 0$, ma trận $I + tZ$ có trị riêng nhỏ nhất $1 + t\mu = 0$. Nó vẫn nửa xác định dương, nhưng hạng của nó nhỏ hơn $r$. Vậy $X(t)$ là một nghiệm tối ưu có hạng dưới $r$. Điều này mâu thuẫn với cách chọn $X$.
:::

Một nghiệm tối ưu như trong định lý là một **nghiệm hạng thấp**. Với lát cắt lớn nhất, mỗi đỉnh có một phương trình $x_{ii} = 1$, nên $m = n$. Khi đó $r^2 < r(r + 1) \le 2n$, và các vectơ trong ít hơn $\sqrt{2n}$ chiều là đủ. Với $n = 100$, điều này là $r \le 13$. Với $n = 5$, nó là $r \le 2$, phù hợp với các vectơ trong mặt phẳng.

Hạng 1 sẽ là một lát cắt, và định lý không bảo đảm điều này. Với tam giác, không nghiệm tối ưu nào có hạng 1, vì $\frac94$ lớn hơn mọi lát cắt.

::: check chk:sdpr-solve
1. Một chương trình giải trả về các số gần bằng 1 trên đường chéo, và ma trận của nó có trị riêng nhỏ nhất $-10^{-3}$. Giá trị của nó là 50.02. Có phải 50.02 là một cận trên cho lát cắt lớn nhất không?
2. Định lý cho phép bao nhiêu chiều với lát cắt lớn nhất trong các đồ thị có 3 đỉnh và có 10 đỉnh?
3. Trong chứng minh của @thm:sdpr-low-rank, ta cần $X$ tối ưu chứ không chỉ chấp nhận được ở chỗ nào?
:::
