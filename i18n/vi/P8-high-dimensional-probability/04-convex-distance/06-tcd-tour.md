---
title: "Lộ trình ngắn nhất"
source: content/P8-high-dimensional-probability/04-convex-distance/06-tcd-tour.md
source_hash: "9d0863bb"
translator: agent
reviewed_by: ""
---

Một máy bay không người lái ghé $N$ địa điểm ngẫu nhiên trong một thị trấn hình vuông rồi trở về điểm xuất phát. Độ dài của lộ trình ngắn nhất thay đổi bao nhiêu từ ngày này sang ngày khác? Độ dài này tăng theo $N$, nhưng các dao động của nó thì không.

Một lộ trình của các điểm $x_1, \ldots, x_N$ của $[0, 1]^2$ ghé các điểm này theo một thứ tự vòng $i_1, i_2, \ldots, i_N, i_1$ nào đó. Các bước của nó là các khoảng cách $\lvert x_{i_{k+1}} - x_{i_k} \rvert$, và độ dài của nó là tổng các bước. Gọi $T(x)$ là độ dài nhỏ nhất của một lộ trình. Với $N = 1$, nó bằng $0$, và với $N = 2$, nó bằng hai lần khoảng cách giữa hai điểm.

Những trọng số nào chứng nhận rằng $T(x)$ lớn? Ta cần chặn tổng bình phương các trọng số, nên ta muốn có một lộ trình mà tổng bình phương các bước bị chặn đều theo $N$.

::: lemma lem:tcd-squares (Một lộ trình có các bước nhỏ) {lean="none: một phép đệ quy trên các tam giác trong mặt phẳng, không có trong Mathlib"}
Với $N \ge 1$, mọi bộ điểm $x_1, \ldots, x_N \in [0, 1]^2$ đều có một lộ trình với tổng bình phương các bước không vượt quá $4$.
:::

Cắt hình vuông theo một đường chéo thành hai tam giác vuông. Trong mỗi tam giác có một đường đi từ đầu này đến đầu kia của cạnh huyền, qua mọi điểm $x_i$ nằm trong tam giác. Ta có thể chọn đường đi này sao cho tổng bình phương các bước không vượt quá bình phương của cạnh huyền. @exr:tcd-squares trình bày các bước chứng minh. Hằng số $4$ là tốt nhất có thể: với hai đỉnh đối nhau của hình vuông, lộ trình duy nhất có hai bước $\sqrt2$.

::: theorem thm:tcd-tour (Độ dài của lộ trình ngắn nhất) {lean="none: dựa trên thm:tcd-weights"}
Cho $X_1, \ldots, X_N$ là các điểm ngẫu nhiên độc lập của $[0, 1]^2$, có phân phối bất kỳ, và cho $M$ là một trung vị của $T(X)$. Khi đó với mỗi $t \ge 0$,
$$ \mathbb{P}\big( \lvert T(X) - M \rvert \ge t \big) \le 4e^{-t^2/64} . $$ {#eq:tcd-tour}
:::

Nếu một số điểm của $x$ và $y$ trùng nhau, ta đi theo lộ trình tốt nhất của $y$ và rẽ sang các điểm còn thiếu của $x$. Độ dài của các đoạn rẽ này là các trọng số.

::: proof
Hàm $T$ liên tục, vì nó là giá trị nhỏ nhất của hữu hạn hàm liên tục. Với mỗi $x \in ([0, 1]^2)^N$, chọn một lộ trình của @lem:tcd-squares, và gọi $s_i(x)$ là độ dài của bước kết thúc tại $x_i$ trong lộ trình này. Khi đó $\sum_i s_i(x)^2 \le 4$. Ta chứng minh rằng
$$ T(x) \le T(y) + 2 \sum_{i=1}^N s_i(x) \, \mathbf{1}_{x_i \ne y_i} \qquad \text{với mọi } y . $$ {#eq:tcd-tour-weights}
Khi đó ta áp dụng được @thm:tcd-weights với $\alpha_i = 2s_i$ và $\sigma^2 = 16$, và hai đuôi cho ta @eq:tcd-tour.

Gọi $J$ là tập các chỉ số $i$ có $x_i = y_i$. Nếu $J$ rỗng thì vế phải ít nhất là $\sum_i s_i(x)$. Đây là độ dài của một lộ trình của $x$, nên nó không nhỏ hơn $T(x)$.

Giả sử $J$ khác rỗng. Bắt đầu với một lộ trình của $y$ có độ dài $T(y)$. Lộ trình này ghé mọi điểm $x_i$ với $i \in J$. Lộ trình đã chọn của $x$ được chia thành các cung. Mỗi cung bắt đầu tại một điểm $x_j$ với $j \in J$, đi qua các điểm $x_{i_1}, \ldots, x_{i_m}$ có chỉ số nằm ngoài $J$, và kết thúc tại điểm tiếp theo có chỉ số thuộc $J$. Khi lộ trình của $y$ đến $x_j$, ta đi theo cung này cho đến $x_{i_m}$ rồi trở lại theo đường cũ. Đoạn rẽ này có độ dài $2(s_{i_1} + \cdots + s_{i_m})$. Sau mọi đoạn rẽ, ta có một đường đi khép kín qua mọi điểm của $x$. Độ dài của đường đi này là vế phải của @eq:tcd-tour-weights.

Bây giờ ghé các điểm của $x$ theo thứ tự mà đường đi này đến chúng lần đầu tiên, và bỏ mọi điểm dừng khác. Theo bất đẳng thức tam giác, lộ trình này của $x$ không dài hơn đường đi.
:::

Khi một điểm di chuyển, độ dài của lộ trình có thể thay đổi một lượng cỡ hằng số. Vì thế hiệu bị chặn chỉ cho một cửa sổ cỡ $\sqrt N$, và đây là cỡ của chính độ dài.

::: proposition prop:tcd-tour-mean (Cỡ của độ dài) {lean="none: một phép tính với láng giềng gần nhất"}
Mọi $x \in ([0, 1]^2)^N$ đều thỏa mãn $T(x) \le 2\sqrt N$. Nếu các $X_i$ độc lập và có phân phối đều, và $N \ge 2$, thì $\mathbb{E} \, T(X) \ge \frac12 \sqrt N$.
:::

Cận trên suy ra từ @lem:tcd-squares và bất đẳng thức Cauchy-Schwarz. Để có cận dưới, ta so sánh mỗi bước với khoảng cách đến điểm khác gần nhất (@exr:tcd-tour-mean). @fig:tcd-tour cho thấy cả hai cận.

::: figure fig:tcd-tour {fig=p8-tcd-tour width=1.0 panels=2}
Bên trái: một lộ trình của $200$ điểm ngẫu nhiên, tìm được bằng tìm kiếm địa phương, có độ dài $10.77$. Bên phải: độ dài của các lộ trình mà cùng phép tìm kiếm đó tìm được cho $40$ tập ngẫu nhiên với $N = 25$, $50$, $100$ và $200$ điểm (chấm), và các cận $\frac12 \sqrt N$ và $2 \sqrt N$ của @prop:tcd-tour-mean (nét đứt).
:::

Phép tìm kiếm không nhất thiết tìm được lộ trình ngắn nhất, nên các độ dài này là các cận trên.

Jillian Beardwood, John Halton và John Hammersley chứng minh nhiều hơn về độ lớn này. Với các điểm độc lập có phân phối đều, $T(X)/\sqrt N$ hội tụ đến một hằng số với xác suất $1$ [@beardwood1959]. Người ta chưa biết công thức nào cho hằng số này.

::: check chk:tcd-tour
Cho $N = 4$ và cho các điểm là bốn đỉnh của hình vuông. Hãy tìm $T(x)$ và tổng bình phương các bước.
:::
