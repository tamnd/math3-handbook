---
title: "Các hàm triệt tiêu trên một tập"
source: content/G9-differential-topology/01-sard-theorem/03-msrd-flat.md
source_hash: "74ef49f5"
translator: agent
reviewed_by: ""
---

Cho $f$ là một hàm thuộc lớp $C^k$ trên mặt phẳng và triệt tiêu trên một tập $A$. Hàm $f$ nhỏ đến mức nào ở gần một điểm của $A$? Lấy $f(x, y) = y$ và cho $A$ là đường thẳng $y = 0$. Khi đó $f$ lớn bằng khoảng cách tới $A$, nhưng nếu ta đi dọc theo $A$ thì $f$ bằng $0$. Mặt khác, lấy $A = C \times C$ với tập Cantor $C$ trong @fig:msrd-opening. Một hàm triệt tiêu trên tập này có cả hai đạo hàm riêng bằng $0$ trên đó, vì mỗi điểm của $A$ là giới hạn của các điểm của $A$ theo cả hai hướng. Lặp lại lập luận này, ta thấy $f$ và mọi đạo hàm của nó đến cấp $k$ triệt tiêu trên $A$.

Trong trường hợp tổng quát, một tập là sự pha trộn của hai loại điểm này. Bổ đề của mục này, do A. P. Morse chứng minh, tách hai loại điểm đó [@morse1939]. Chúng tôi trình bày chứng minh theo dạng mà Norton đưa ra [@norton1986].

## Bổ đề

Cho $B \subseteq \mathbb{R}^d$ là một quả cầu compact có bán kính dương và $U \subseteq \mathbb{R}^m$ là một tập mở. Một phép nhúng $C^1$ của $B$ vào $U$ là một ánh xạ $\psi \colon B \to U$ mở rộng được thành một đơn ánh thuộc lớp $C^1$ trên một lân cận của $B$, với các đạo hàm là đơn ánh.

::: lemma lem:msrd-flat (Bổ đề phân tách của Morse) {lean="none: Mathlib không có bổ đề phân tách nào thuộc loại này"}
Cho $m, k \geq 0$ là các số nguyên, cho $U \subseteq \mathbb{R}^m$ là một tập mở và $A \subseteq U$ là một tập con bất kỳ. Khi đó có một tập đếm được $A_0$ và nhiều nhất đếm được các tập $A_1, A_2, \dots$ với $A = A_0 \cup A_1 \cup A_2 \cup \cdots$. Với mỗi $i \geq 1$ có một phép nhúng $C^1$ $\psi_i \colon B_i \to U$ của một quả cầu compact $B_i$ có số chiều $m_i$ với $1 \leq m_i \leq m$ và $A_i \subseteq \psi_i(B_i)$. Các tập $A_i$ và các phép nhúng $\psi_i$ có tính chất sau. Cho $f \colon U \to \mathbb{R}$ thuộc lớp $C^k$ và $f = 0$ trên $A$. Khi đó với mỗi $i$ và mỗi $\varepsilon > 0$ có một $\delta > 0$ sao cho
$$ |f(\psi_i(x))| \leq \varepsilon |x - y|^k \qquad \text{với mọi } x, y \in B_i \text{ mà } \psi_i(y) \in A_i \text{ và } |x - y| < \delta . $$ {#eq:msrd-flat}
:::

Đây là **bổ đề phân tách của Morse**. Các mảnh phụ thuộc vào $A$ và $k$, nhưng không phụ thuộc vào $f$. Trong @fig:msrd-flat một mảnh nằm trên một đường cong.

::: figure fig:msrd-flat {fig=g9-msrd-flat width=0.95}
(a) Một tập $A$ có một phần nằm trong một đường cong $\psi(B)$. (b) Một hàm $f$ với $f = 0$ trên $A$, xét dọc theo đường cong. Ở gần mỗi điểm $y$ của mảnh, đồ thị nằm giữa $-\varepsilon|x - y|^k$ và $\varepsilon|x - y|^k$.
:::

::: proof
Mỗi lần, chứng minh bớt đi một chiều hoặc một đạo hàm. Tại một số điểm của $A$, có một hàm triệt tiêu trên $A$ mà đạo hàm khác $0$. Ở đó $A$ nằm trong một đồ thị, và ta mất một chiều. Tại các điểm còn lại mọi đạo hàm cấp một triệt tiêu, và ta mất một đạo hàm.

Gọi $P(m, k)$ là khẳng định cho các số $m$ và $k$ và cho mọi $U$ và $A$. Với $k = 0$ ta hiểu $|x - y|^0$ là $1$.

*Trường hợp $m = 0$.* Khi đó $U$ có nhiều nhất một điểm, và $A_0 = A$.

*Trường hợp $k = 0$, $m \geq 1$.* Tập mở $U$ là hợp của đếm được các quả cầu compact $B_i \subseteq U$. Lấy $\psi_i$ là phép bao hàm và $A_i = A \cap B_i$. Một hàm liên tục $f$ thì liên tục đều trên $B_i$, và $f(y) = 0$ với $y \in A_i$. Đây chính là @eq:msrd-flat.

*Bước quy nạp.* Cho $m, k \geq 1$, và giả sử $P(m-1, k)$ và $P(m, k-1)$ đúng. Gọi $\mathcal{F}$ là tập các hàm thuộc lớp $C^k$ trên $U$ và triệt tiêu trên $A$. Gọi $A'$ là tập các điểm $p \in A$ sao cho $dg_p \neq 0$ với ít nhất một $g \in \mathcal{F}$, và đặt $A'' = A \setminus A'$. Ta phân tách cả hai tập.

*Các điểm của $A'$.* Cho $p \in A'$ và lấy $g \in \mathcal{F}$ với $dg_p \neq 0$. Mọi điểm của $A$ là không điểm của $g$. Nếu $m = 1$ thì $g$ là đơn ánh ở gần $p$, nên $p$ là một điểm cô lập của $A$. Tập các điểm cô lập của $A$ đếm được, vì $\mathbb{R}$ thỏa tiên đề đếm được thứ hai, và ta đưa các điểm này vào $A_0$. Cho $m \geq 2$. Theo định lý hàm ẩn (@thm:implicit-function) có một lân cận $V$ của $p$ trong $U$, một tập mở $W \subseteq \mathbb{R}^{m-1}$ và một hàm $h \colon W \to \mathbb{R}$ thuộc lớp $C^k$ sao cho điều sau đây đúng. Sau một hoán vị các tọa độ, các không điểm của $g$ trong $V$ là các điểm $(w, h(w))$ với $w \in W$. Vậy $\varphi(w) = (w, h(w))$ là một đơn ánh $W \to U$ thuộc lớp $C^k$ có đạo hàm là đơn ánh, và $A \cap V \subseteq \varphi(W)$. Mỗi tập con của $\mathbb{R}^m$ là một [[lindelof-space|không gian Lindelöf]]. Vì vậy có đếm được tập $V$ như trên phủ $A'$, và chỉ cần phân tách một tập $A \cap V$.

Bây giờ áp dụng $P(m-1, k)$ cho $W$ và tập $E = \varphi^{-1}(A)$. Ta được một tập đếm được $E_0$, các mảnh $E_i$ và các phép nhúng $C^1$ $\chi_i \colon B_i \to W$. Ta lấy $\varphi(E_0)$ làm tập đếm được, lấy các mảnh $\varphi(E_i) \subseteq A$ và các ánh xạ $\psi_i = \varphi \circ \chi_i$. Ánh xạ $\chi_i$ mở rộng được ra một lân cận của $B_i$, và một lân cận nhỏ hơn được đưa vào $W$. Vậy $\psi_i$ là một phép nhúng $C^1$.

Cho $f \in \mathcal{F}$. Khi đó $f \circ \varphi$ thuộc lớp $C^k$ trên $W$ và triệt tiêu trên $E$. Vậy @eq:msrd-flat đúng cho $f \circ \varphi$, $\chi_i$ và $E_i$. Ta có $(f \circ \varphi)(\chi_i(x)) = f(\psi_i(x))$. Vì $\varphi$ là đơn ánh, $\chi_i(y) \in E_i$ có nghĩa giống như $\psi_i(y) \in \varphi(E_i)$. Vậy đây là ước lượng @eq:msrd-flat cho $f$, $\psi_i$ và mảnh $\varphi(E_i)$.

*Các điểm của $A''$.* Áp dụng $P(m, k-1)$ cho $U$ và tập $A''$. Ta được một tập đếm được và các mảnh $D_i \subseteq A''$ với các phép nhúng $C^1$ $\psi_i \colon B_i \to U$. Ta chứng tỏ rằng các mảnh này cũng thỏa mãn @eq:msrd-flat với số mũ $k$. Cho $f \in \mathcal{F}$. Theo định nghĩa của $A''$, các đạo hàm riêng $\partial_1 f, \dots, \partial_m f$ triệt tiêu trên $A''$. Chúng thuộc lớp $C^{k-1}$. Cho $\varepsilon > 0$. Với mỗi $i$ có một $\delta > 0$ sao cho
$$ |\partial_j f(\psi_i(z))| \leq \varepsilon |z - y|^{k-1} \qquad \text{với } z, y \in B_i, \ \psi_i(y) \in D_i, \ |z - y| < \delta \text{ và mọi } j . $$ {#eq:msrd-flat-gradient}
Cho $x, y \in B_i$ với $\psi_i(y) \in D_i$ và $|x - y| < \delta$. Quả cầu $B_i$ lồi, nên các điểm $z_t = y + t(x - y)$ với $0 \leq t \leq 1$ nằm trong $B_i$, và $|z_t - y| = t|x - y|$. Hàm $F(t) = f(\psi_i(z_t))$ thuộc lớp $C^1$. Gọi $\Lambda$ là giá trị lớn nhất của chuẩn của đạo hàm của $\psi_i$ trên $B_i$. Theo quy tắc dây chuyền và @eq:msrd-flat-gradient,
$$ |F'(t)| \leq \sqrt{m} \, \varepsilon |z_t - y|^{k-1} \cdot \Lambda |x - y| \leq \sqrt{m} \, \Lambda \varepsilon |x - y|^k . $$ {#eq:msrd-flat-integral}
Vì $F(0) = f(\psi_i(y)) = 0$, lấy tích phân từ $0$ đến $1$ ta được $|f(\psi_i(x))| \leq \sqrt{m} \, \Lambda \varepsilon |x - y|^k$. Nhân tử $\sqrt{m} \, \Lambda$ chỉ phụ thuộc vào $m$ và $i$, còn $\varepsilon$ tùy ý. Đây chính là @eq:msrd-flat.

Bằng quy nạp theo $m$, và với mỗi $m$ theo $k$, bổ đề được chứng minh.
:::

::: pitfall pit:msrd-c1-parameter (Các phép nhúng chỉ thuộc lớp C¹)
Công thức Taylor cho $f \circ \psi_i$ không chứng minh được @eq:msrd-flat. Ánh xạ $\psi_i$ là hợp thành của các đồ thị có lớp giảm từ $C^k$ xuống $C^1$. Vì vậy trong trường hợp tổng quát $f \circ \psi_i$ chỉ thuộc lớp $C^1$. Chứng minh lấy từng đạo hàm một, và với mỗi đạo hàm chỉ dùng quy tắc dây chuyền một lần.
:::

::: example ex:msrd-flat-mixture (Một chiếc lược)
Đặt $A = C \times \mathbb{R}$ với một tập Cantor $C$. Một hàm $f$ thuộc lớp $C^1$ và triệt tiêu trên $A$ có $\partial_y f = 0$ trên $A$, vì $A$ gồm các đường thẳng đứng. Nó cũng có $\partial_x f = 0$ trên $A$, vì không điểm nào của $C$ là điểm cô lập. Vậy $A' = \varnothing$, và các mảnh nằm trong các đĩa của mặt phẳng. Mỗi đường thẳng có vẻ là một mảnh tự nhiên, nhưng tập các đường thẳng như vậy không đếm được.
:::

::: check chk:msrd-flat
1. Cho $A$ là hợp của hai trục tọa độ trong $\mathbb{R}^2$ và $k = 1$. Hãy tìm $A'$ và $A''$.
2. Cho $m = 1$ và $k = 2$. Hãy mô tả các mảnh khi $A = K$ và khi $A = \mathbb{Z}$.
3. Chứng minh dùng tính lồi của các quả cầu $B_i$ ở chỗ nào?
:::
