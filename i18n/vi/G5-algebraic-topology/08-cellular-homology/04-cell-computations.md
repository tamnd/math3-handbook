---
title: "Các phép tính"
source: content/G5-algebraic-topology/08-cellular-homology/04-cell-computations.md
source_hash: "754fa7cf"
translator: agent
reviewed_by: ""
---

Công thức biên biến mỗi phép tính thành một phép đếm các nghịch ảnh có dấu. Một công cụ làm phần lớn công việc. Cho $f \colon S^n \to S^n$, và cho $g$ là một phép đồng phôi của $S^n$ với $f \circ g = f$. Nếu $x$ là một nghịch ảnh cô lập của một điểm thì $g(x)$ cũng vậy. Gần $g(x)$, ánh xạ $f$ bằng $f \circ g^{-1}$, và $g^{-1}$ biến nhóm địa phương tại $g(x)$ thành nhóm địa phương tại $x$ theo bậc địa phương của nó. Bậc địa phương này là $\deg g^{-1} = \deg g$, theo @lem:cell-local-sum, vì một phép đồng phôi phủ mỗi điểm đúng một lần. Vậy
$$ \deg f |_{g(x)} = \deg g \cdot \deg f |_{x} . $$ {#eq:cell-symmetric}
Nói bằng lời, một phép đối xứng bậc $1$ sao chép bậc địa phương, còn một phép đối xứng bậc $-1$ đổi dấu nó.

## Các không gian xạ ảnh

Theo @prop:cw-projective, $\mathbb{R}P^n$ có một ô $e_k$ trong mỗi số chiều $0 \le k \le n$, và ánh xạ dán của $e_k$ là ánh xạ thương $\varphi \colon S^{k-1} \to \mathbb{R}P^{k-1}$. Vậy $C^{\mathrm{CW}}_k(\mathbb{R}P^n) = \mathbb{Z}$ với $0 \le k \le n$, và mỗi $d_k$ là phép nhân với một số nguyên.

::: proposition prop:cell-rpn (Các không gian xạ ảnh thực) {lean="none: phát biểu dùng phức xích tế bào, mà thư viện này chưa định nghĩa"}
Biên tế bào $d_k \colon C^{\mathrm{CW}}_k(\mathbb{R}P^n) \to C^{\mathrm{CW}}_{k-1}(\mathbb{R}P^n)$ là phép nhân với $\pm (1 + (-1)^k)$, tức là với $0$ khi $k$ lẻ và với $\pm 2$ khi $k$ chẵn. Do đó
$$ H_k(\mathbb{R}P^n) \cong \begin{cases} \mathbb{Z} & k = 0, \text{ or } k = n \text{ odd}, \\ \mathbb{Z}/2 & k \text{ odd}, \ 0 < k < n, \\ 0 & \text{otherwise}. \end{cases} $$
:::

::: proof
Với $k = 1$, ô $1$ chiều là một vòng tại đỉnh duy nhất, nên $d_1 = 0$ theo phần 2 của @thm:cell-boundary-formula. Cho $k \ge 2$, và đặt $f = q \circ \varphi \colon S^{k-1} \to \mathbb{R}P^{k-1} / \mathbb{R}P^{k-2} \cong S^{k-1}$. Ánh xạ $\varphi$ gửi $x$ và $-x$ tới cùng một đường thẳng, nên $f \circ a = f$ với ánh xạ xuyên tâm đối $a$ của $S^{k-1}$. Một điểm $y$ của ô mở $e_{k-1}$ có hai nghịch ảnh $x$ và $-x$, mỗi cái nằm trong một bán cầu mở $x_{k-1} > 0$ và $x_{k-1} < 0$.

Trên bán cầu trên mở, $\varphi$ là một phép đồng phôi lên ô mở $e_{k-1}$, theo chứng minh của @prop:cw-projective. Và $q$ biến ô mở một cách đồng phôi lên mặt cầu bỏ đi điểm bị co lại. Vậy $f$ biến một lân cận của $x$ một cách đồng phôi lên một lân cận của $y$, và $\deg f |_x = \varepsilon = \pm 1$. Theo @eq:cell-symmetric và phần 1 của @prop:cell-antipodal, $\deg f |_{-x} = \deg a \cdot \varepsilon = (-1)^k \varepsilon$. Vậy $d_k = \deg f = \varepsilon (1 + (-1)^k)$ theo @lem:cell-local-sum và @thm:cell-boundary-formula. Với $k \ge 3$ lẻ có một cách ngắn hơn: $d_{k-1} d_k = 0$ và $d_{k-1} = \pm 2$ là đơn ánh, nên $d_k = 0$.

Phức tế bào là
$$ 0 \to \mathbb{Z} \xrightarrow{d_n} \cdots \xrightarrow{0} \mathbb{Z} \xrightarrow{\pm 2} \mathbb{Z} \xrightarrow{0} \mathbb{Z} \xrightarrow{\pm 2} \mathbb{Z} \xrightarrow{0} \mathbb{Z} \to 0 , $$
với $d_k = 0$ khi $k$ lẻ. Với $0 < k < n$ lẻ, $\ker d_k = \mathbb{Z}$ và $\operatorname{im} d_{k+1} = 2 \mathbb{Z}$, điều này cho $\mathbb{Z}/2$. Với $0 < k \le n$ chẵn, $\ker d_k = 0$. Với $k = n$ lẻ, $\ker d_n = \mathbb{Z}$ và không có gì đến từ bậc trên. Và $H_0 = \mathbb{Z}$, vì $d_1 = 0$. @thm:cell-cellular-singular cho các nhóm kỳ dị.
:::

@fig:cell-rpn-boundary cho thấy hai nghịch ảnh khi $k = 2$ và $k = 3$. Khi $k = 3$, ánh xạ xuyên tâm đối của $S^2$ có bậc $-1$, nên hai bán cầu phủ ô $e_2$ với dấu ngược nhau và triệt tiêu nhau. Khi $k = 2$, ánh xạ xuyên tâm đối của $S^1$ là một phép quay, và đường tròn biên của đĩa chạy hai lần quanh $\mathbb{R}P^1$ theo cùng một chiều. Đây là từ $a a$ của @fig:cw-rp2.

::: figure fig:cell-rpn-boundary {fig=g5-cell-rpn-boundary width=0.9}
Ánh xạ dán của ô $k$ chiều của $\mathbb{R}P^n$ nhìn qua hai bán cầu. (a) Khi $k = 2$, cả hai nửa của đường tròn $S^1$ đi một lần quanh $\mathbb{R}P^1$ theo cùng một chiều, và $d_2 = 2$. (b) Khi $k = 3$, hai bán cầu của $S^2$ ánh xạ lên ô $2$ chiều, và ánh xạ xuyên tâm đối, có bậc $-1$, ghép chúng với nhau theo các hướng ngược nhau, nên $d_3 = 1 - 1 = 0$.
:::

Vậy $\mathbb{R}P^5$ có đồng điều $\mathbb{Z}$, $\mathbb{Z}/2$, $0$, $\mathbb{Z}/2$, $0$, $\mathbb{Z}$, và $\mathbb{R}P^4$ có $\mathbb{Z}$, $\mathbb{Z}/2$, $0$, $\mathbb{Z}/2$, $0$. Nhóm trên cùng $H_n(\mathbb{R}P^n)$ là $\mathbb{Z}$ khi $n$ lẻ và $0$ khi $n$ chẵn. Chương 11 đọc điều này như tính định hướng được: $\mathbb{R}P^n$ định hướng được đúng khi $n$ lẻ.

::: proposition prop:cell-cpn (Các không gian xạ ảnh phức) {lean="none: phát biểu dùng phức xích tế bào, mà thư viện này chưa định nghĩa"}
$H_k(\mathbb{C}P^n) \cong \mathbb{Z}$ với $k = 0, 2, \ldots, 2n$, và $H_k(\mathbb{C}P^n) = 0$ với mọi $k$ khác.
:::

::: proof
Theo @prop:cw-projective, $\mathbb{C}P^n$ có một ô trong mỗi số chiều chẵn $0, 2, \ldots, 2n$ và không có ô nào trong các số chiều lẻ. Mỗi $d_k$ xuất phát từ hoặc đi tới một nhóm không, nên mọi biên đều bằng $0$, và $H^{\mathrm{CW}}_k = C^{\mathrm{CW}}_k$. Sau đó dùng @thm:cell-cellular-singular.
:::

Chứng minh này không cần xem xét ánh xạ dán nào. Các xích kỳ dị không thể cho $H_k(\mathbb{C}P^n)$ nhanh như vậy, và ngay cả phức đơn hình của $\mathbb{C}P^2$ có ít đỉnh nhất cũng có $9$ đỉnh và $36$ đơn hình bốn chiều. Gói `cellular` dựng cả hai họ phức này.

::: algorithm alg:cell-projective (Các phức tế bào của các không gian xạ ảnh)
1. đầu vào: $n \ge 1$ và trường $\mathbb{R}$ hoặc $\mathbb{C}$
2. với $\mathbb{R}$: đặt $c_k = 1$ với $0 \le k \le n$, và cho $D_k$ là ma trận cỡ $1 \times 1$ $(1 + (-1)^k)$ với $1 \le k \le n$
3. với $\mathbb{C}$: đặt $c_k = 1$ với $k$ chẵn và $0 \le k \le 2n$ và $c_k = 0$ với $k$ lẻ, và cho mỗi $D_k$ là ma trận rỗng hoặc ma trận không cỡ $c_{k-1} \times c_k$
4. trả về đồng điều của phức $(c, D)$ bằng @alg:shom-homology
:::

Các hàm `RPn` và `CPn` của `examples/G5/cellular/cellular.go` theo đúng @alg:cell-projective, và `Homology` gọi dạng chuẩn Smith của Chương 6. Các phép kiểm thử đối chiếu đồng điều của $\mathbb{R}P^3$, $\mathbb{R}P^4$, $\mathbb{R}P^5$ và $\mathbb{C}P^3$ với @prop:cell-rpn và @prop:cell-cpn. Chúng cũng kiểm tra rằng $\chi$ tính từ các ô của $\mathbb{R}P^n$ và $\mathbb{C}P^n$ là đúng với $n \le 10$.

## Các không gian thấu kính

Cho $L$ là không gian thấu kính của @prop:cw-lens, không gian quỹ đạo của tác động của $\mathbb{Z}/m$ trên $S^{2n-1} \subseteq \mathbb{C}^n$ cho bởi $g(z) = (\zeta^{r_1} z_1, \ldots, \zeta^{r_n} z_n)$, với $\zeta = e^{2 \pi i / m}$ và mỗi $r_i$ nguyên tố cùng nhau với $m$. Nó có một ô trong mỗi số chiều $0, 1, \ldots, 2n - 1$, và $L(m, r)$ là trường hợp $n = 2$, $r_1 = 1$, $r_2 = r$. Ô $(2k - 2)$ chiều là tập các quỹ đạo $\pi(z)$ với $z_j = 0$ khi $j > k$ và $z_k$ thực dương. Quỹ đạo của một số thực dương $z_k$ dưới $g$ gồm $m$ tia, vì $r_k$ nguyên tố cùng nhau với $m$.

Vậy ô mở $(2k - 1)$ chiều là $\pi(W)$, trong đó $W$ là tập các điểm của $S^{2k-1}$ với $0 < \arg z_k < 2 \pi / m$. Hai điểm của $W$ cùng nằm trong một quỹ đạo thì sai khác nhau một $g^j$ với $j r_k \equiv 0 \pmod m$, nên $g^j$ là ánh xạ đồng nhất. Do đó $\pi$ biến $W$ một cách đồng phôi lên ô mở, và $g^0 W, \ldots, g^{m-1} W$ rời nhau.

Ô $2k$ chiều được dán bởi ánh xạ quỹ đạo $\pi \colon S^{2k-1} \to \pi(S^{2k-1})$ (@prop:cw-lens). Co phần bù của ô mở $(2k - 1)$ chiều lại, và gọi ánh xạ hợp là $f$. Một điểm $y$ của ô mở có $m$ nghịch ảnh, mỗi cái trong một tập $g^j W$. Mỗi ánh xạ $g^j$ đồng luân với ánh xạ đồng nhất, bởi $t \mapsto (e^{2 \pi i t j r_1 / m} z_1, \ldots, e^{2 \pi i t j r_k / m} z_k)$, nên $\deg g^j = 1$. Ánh xạ $f$ biến $W$ một cách đồng phôi lên mặt cầu bỏ đi điểm bị co lại, nên bậc địa phương của nó tại nghịch ảnh trong $W$ là một $\varepsilon = \pm 1$ nào đó. Vì $f \circ g = f$, @eq:cell-symmetric cho thấy cả $m$ bậc địa phương đều bằng $\varepsilon$. Vậy $d_{2k} = \pm m$ với $1 \le k \le n - 1$.

Các biên lẻ $d_{2k-1}$ bằng $0$. Với $k = 1$ đây là phần 2 của @thm:cell-boundary-formula, vì $L$ có một đỉnh. Với $k \ge 2$, $d_{2k-2} d_{2k-1} = 0$ và $d_{2k-2} = \pm m$ là đơn ánh, nên $d_{2k-1} = 0$. @exr:cell-lens tìm ra cùng kết quả từ hai bán cầu của phần 3 của @prop:cw-lens. Vậy phức tế bào của $L$ là
$$ 0 \to \mathbb{Z} \xrightarrow{0} \mathbb{Z} \xrightarrow{\pm m} \mathbb{Z} \xrightarrow{0} \cdots \xrightarrow{\pm m} \mathbb{Z} \xrightarrow{0} \mathbb{Z} \to 0 , $$
và $H_k(L)$ là $\mathbb{Z}$ khi $k = 0$ và $k = 2n - 1$, là $\mathbb{Z}/m$ khi $k$ lẻ với $0 < k < 2n - 1$, và là $0$ trong các trường hợp khác. Với $L(m, r)$ điều này là $\mathbb{Z}$, $\mathbb{Z}/m$, $0$, $\mathbb{Z}$, dù $r$ là gì. Đồng điều không phân biệt được $L(5, 1)$ với $L(5, 2)$, mặc dù chúng thậm chí không có cùng kiểu đồng luân. Khi $m = 2$, danh sách này là danh sách của $\mathbb{R}P^{2n-1}$. Hàm `Lens` dựng phức này chỉ từ $m$ và $n$, vì các biên không phụ thuộc vào các $r_i$. Các phép kiểm thử kiểm tra các trường hợp $m = 5$, $n = 2$, bao gồm mọi $L(5, r)$, và $m = 3$, $n = 3$.

## Các mặt đóng

Cho $w$ là một từ của một đa giác (@def:cw-polygon-word), với $E$ chữ cái, và cho $X_w$ là mặt của nó. Theo @prop:cw-word-surface, $X_w$ là một phức CW với $V$ đỉnh, $E$ cạnh và một ô $2$ chiều. Ta gọi một chữ cái $x$ là *xoắn* trong $w$ nếu nó xuất hiện hai lần với cùng một số mũ, để $w$ định hướng được khi không có chữ cái nào xoắn.

::: proposition prop:cell-surfaces (Các mặt đóng) {lean="none: phát biểu dùng phức xích tế bào, mà thư viện này chưa định nghĩa"}
Cho $w$ là một từ của một đa giác với $E$ chữ cái, có mặt $X_w$ với $V$ đỉnh, và cho $e$ là ô $2$ chiều.

1. $d_2(e) = \sum \pm 2 x$, tổng lấy trên các chữ cái xoắn $x$ của $w$, với dấu $+$ khi $x$ xuất hiện dưới dạng $x \ldots x$ và dấu $-$ khi nó xuất hiện dưới dạng $x^{-1} \ldots x^{-1}$.
2. Nếu $w$ định hướng được thì $H_2(X_w) \cong \mathbb{Z}$, và lớp $[X_w]$ với $j_2 [X_w] = e$ sinh ra nhóm này. Ngoài ra $H_1(X_w) \cong \mathbb{Z}^{E - V + 1}$.
3. Nếu $w$ không định hướng được thì $H_2(X_w) = 0$ và $H_1(X_w) \cong \mathbb{Z}^{E - V} \oplus \mathbb{Z}/2$.

Nói riêng, $H_*(S^2) = (\mathbb{Z}, 0, \mathbb{Z})$, $H_*(M_g) = (\mathbb{Z}, \mathbb{Z}^{2g}, \mathbb{Z})$ và $H_*(N_h) = (\mathbb{Z}, \mathbb{Z}^{h-1} \oplus \mathbb{Z}/2, 0)$.
:::

::: proof
Với phần 1, áp dụng @thm:cell-boundary-formula với các bậc địa phương của @sec:cell-cellular. Một điểm bên trong cạnh $x$ có một nghịch ảnh trên mỗi cạnh trong hai cạnh của đa giác được gán nhãn $x$. Gần mỗi nghịch ảnh, ánh xạ dán chạy dọc theo cạnh, xuôi chiều với chữ cái $x$ và ngược chiều với $x^{-1}$. Điều này cho các bậc địa phương $+1$ và $-1$, nên hệ số của $x$ là tổng của hai số mũ. Hệ số đó là $2$ với một chữ cái xuất hiện dưới dạng $x \ldots x$, là $-2$ với một chữ cái xuất hiện dưới dạng $x^{-1} \ldots x^{-1}$, và là $0$ với một chữ cái không xoắn.

Khung $1$ chiều là một đồ thị liên thông, vì biên của đa giác là một đường đi khép kín qua mọi đỉnh và mọi cạnh. Vậy $H_0 \cong \mathbb{Z}$, và $d_1$ có hạng $V - 1$. Hạt nhân $K$ của nó có hạng $E - V + 1$. Nó là một hạng tử trực tiếp của $\mathbb{Z}^E$, vì $\mathbb{Z}^E / K$ nhúng vào nhóm abel tự do $\mathbb{Z}^V$.

Nếu $w$ định hướng được thì $d_2 = 0$. Vậy $H_2 = \ker d_2 = \mathbb{Z} e$, và ánh xạ đơn ánh $j_2$ trong chứng minh của @thm:cell-cellular-singular gửi một phần tử sinh tới $e$. Ngoài ra $H_1 = K \cong \mathbb{Z}^{E - V + 1}$.

Nếu $w$ không định hướng được, cho $u = \sum \pm x$ là tổng các chữ cái xoắn của nó, với các dấu của phần 1. Khi đó $d_2(e) = 2 u \neq 0$, nên $\ker d_2 = 0$ và $H_2 = 0$. Vì $d_1(2 u) = 0$ nên cũng có $u \in K$. Vectơ $u$ có một thành phần $\pm 1$, nên $\mathbb{Z}^E / \mathbb{Z} u$ là tự do, và nhóm con $K / \mathbb{Z} u$ của nó cũng vậy. Vậy $\mathbb{Z} u$ là một hạng tử trực tiếp của $K$, với một phần bù tự do có hạng $E - V$, và $H_1 = K / 2 \mathbb{Z} u \cong \mathbb{Z}^{E - V} \oplus \mathbb{Z}/2$.

Với danh sách, $S^2$ là từ $a a^{-1}$ với $V = 2$ và $E = 1$, còn $M_g$ và $N_h$ có $V = 1$ (@sec:svk-surfaces), với $E = 2 g$ và $E = h$.
:::

@fig:cell-genus-two cho thấy hình bát giác của $M_2$. Tám cạnh của nó đọc thành $a_1 b_1 a_1^{-1} b_1^{-1} a_2 b_2 a_2^{-1} b_2^{-1}$, và mỗi chữ cái xuất hiện một lần xuôi chiều và một lần ngược chiều, nên $d_2 = 0$. Các mặt $M_g$ là các mặt đóng định hướng được trong danh sách của @sec:svk-surfaces. Trên mỗi mặt đó, $[M_g]$ là phần tử sinh của $H_2$ mà ta dùng cho bậc.

::: figure fig:cell-genus-two {fig=g5-cell-genus-two width=0.9}
Mặt $M_2$ có giống $2$ như một phức CW. (a) Hình bát giác với từ $a_1 b_1 a_1^{-1} b_1^{-1} a_2 b_2 a_2^{-1} b_2^{-1}$; cả tám góc là một đỉnh. (b) Các ô: một đỉnh, bốn vòng $a_1, b_1, a_2, b_2$ và một ô $2$ chiều. Mỗi vòng được đi qua một lần theo mỗi chiều, nên $d_2 = 0$, và $H_1 \cong \mathbb{Z}^4$.
:::

Giờ đây lời hứa của @sec:cell-degree có thể được thực hiện. Cho $X = M_g$, và cho $c \colon X \to X / X^1$ co khung $1$ chiều lại. Thương là đĩa với biên bị co lại, một mặt cầu với phần tử sinh cho bởi $\iota_2$. Theo @prop:exc-good-pair-quotient và tính tự nhiên của dãy của cặp, $c_*$ là ánh xạ hợp
$$ H_2(X) \xrightarrow{j_2} H_2(X, X^1) \cong \tilde{H}_2(X / X^1) , $$
gửi $[X]$ tới $e$ rồi tới phần tử sinh. Vậy $c$ có bậc $1$. Cũng như vậy, cho $1 \le h < g$, và thắt $g - h$ quai cuối cùng của $M_g$: co các vòng $a_{h+1}, b_{h+1}, \ldots, a_g, b_g$ về đỉnh. Thương có một đỉnh, $2 h$ cạnh và một ô $2$ chiều, được dán dọc theo từ của $M_h$, nên nó là $M_h$. Ánh xạ thương gửi $e$ tới $e$, nên ánh xạ thắt $M_g \to M_h$ này có bậc $1$.

## Tích của các mặt cầu và các mặt xuyến

Với các phức CW hữu hạn $X$ và $Y$, các tích ô $e_\alpha \times e_\beta$ là các ô của một cấu trúc CW trên $X \times Y$ [@hatcher2002, Theorem A.6]. Các ánh xạ đặc trưng của nó là $\Phi_\alpha \times \Phi_\beta$ trên $D^p \times D^q \cong D^{p+q}$. Mặt cầu $S^n$ có các ô $e^0$ và $e^n$, nên $S^n \times S^m$ có bốn ô $e^0$, $e^n \times e^0$, $e^0 \times e^m$ và $e^n \times e^m$.

Với $n, m \ge 1$, mọi biên tế bào của $S^n \times S^m$ đều bằng $0$. Ô $e^n \times e^0$ được dán bởi một ánh xạ hằng vào đỉnh, điều này cho bậc $0$, hoặc $d_1 = 0$ khi $n = 1$. Điều tương tự đúng với $e^0 \times e^m$. Ô trên cùng chỉ có thể gặp một ô có số chiều thấp hơn một khi $m = 1$ hoặc $n = 1$. Cho $m = 1$, và cho $f$ là ánh xạ dán của nó trên $\partial (D^n \times D^1)$, theo sau bởi phép co lên mặt cầu $e^n \times e^0$. Một điểm của ô mở này có hai nghịch ảnh $(x, -1)$ và $(x, 1)$. Phép đối xứng $r(x, t) = (x, -t)$ của mặt cầu biên hoán đổi chúng, có bậc $-1$ và thỏa mãn $f \circ r = f$. Vậy hai bậc địa phương triệt tiêu nhau theo @eq:cell-symmetric. Do đó
$$ H_k(S^n \times S^m) \cong \mathbb{Z}^{\#\{ i : k_i = k \}}, \qquad (k_1, k_2, k_3, k_4) = (0, n, m, n + m) , $$ {#eq:cell-sphere-product}
nhóm tự do trên các ô có số chiều $k$. Chẳng hạn $S^2 \times S^2$ có $\mathbb{Z}$, $0$, $\mathbb{Z}^2$, $0$, $\mathbb{Z}$, còn $S^2 \times S^1$ là @exr:cell-s2-s1.

Mặt xuyến $n$ chiều $T^n = S^1 \times \cdots \times S^1$ có một ô $e_I$ cho mỗi tập con $I$ của $\{ 1, \ldots, n \}$, với số chiều $|I|$. Ô $e_I$ có thể gặp $e_{I \setminus i}$ với $i \in I$, và cùng phép đối xứng đó theo tọa độ $t_i$ cho thấy các bậc địa phương triệt tiêu nhau theo từng cặp. Vậy mọi biên đều bằng $0$, và
$$ H_k(T^n) \cong \mathbb{Z}^{\binom{n}{k}} . $$ {#eq:cell-torus}
Ở đây $C^{\mathrm{CW}}_*(T^n)$ là đại số ngoài trên $n$ phần tử sinh bậc $1$, xem như một nhóm phân bậc; Chương 10 tìm ra cả phép nhân. Hàm `Product` dựng các ô của một tích với biên $d(e \times f) = d e \times f + (-1)^{\dim e} e \times d f$, công thức mà [@hatcher2002, Section 3.B] chứng minh. Các phép kiểm thử kiểm tra $T^3$, $T^4$, $\mathbb{R}P^2 \times S^1$ và $\mathbb{R}P^2 \times \mathbb{R}P^2$.

::: check chk:cell-computations
1. Hãy viết phức tế bào của $\mathbb{R}P^6$ và đọc ra đồng điều của nó.
2. Chai Klein là $N_2$, với từ $a a b b$. Hãy tìm $d_2$ và $H_1$, và so sánh với từ $a b a b^{-1}$ của @sec:cell-examples.
3. Hãy tìm đồng điều của $S^3 \times S^1 \times S^1$ từ @eq:cell-sphere-product và cùng lập luận đối xứng đó.
:::
