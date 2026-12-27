---
title: "Cận tốt đến mức nào?"
source: content/C7-combinatorial-optimization/11-semidefinite/04-sdpr-bound.md
source_hash: "9376e886"
translator: agent
reviewed_by: ""
---

## Hằng số

Với một cạnh, ta so sánh hai hàm của góc, $\frac\theta\pi$ và $\frac12 (1 - \cos\theta)$. Một số giá trị:

| $\theta$ tính bằng độ | 60 | 90 | 120 | 144 | 180 |
| --- | ---: | ---: | ---: | ---: | ---: |
| mặt phẳng, $\theta / \pi$ | 0.333 | 0.5 | 0.667 | 0.8 | 1 |
| bài toán quy hoạch, $\frac12 (1 - \cos\theta)$ | 0.25 | 0.5 | 0.75 | 0.905 | 1 |
| thương | 1.333 | 1 | 0.889 | 0.884 | 1 |

Đến 90 độ, xác suất để mặt phẳng tách cạnh lớn hơn giá trị mà bài toán quy hoạch gán cho cạnh đó. Phần mất nằm ở các góc trên 90 độ, và nó lớn nhất ở đâu đó giữa 120 và 144.

::: proposition prop:sdpr-constant (Hằng số của Goemans và Williamson) {lean="none: một phép tính với sin và cosin trên một khoảng, không gắn với Mathlib"}
Hàm $h(\theta) = \frac{\theta}{1 - \cos\theta}$ trên $(0, \pi]$ nhỏ nhất tại đúng một điểm $\theta^*$. Điểm này là nghiệm duy nhất của $1 - \cos\theta = \theta \sin\theta$ trong $(0, \pi]$. Nó nằm giữa $133.563$ và $133.564$ độ, và
$$ \alpha_{\mathrm{GW}} = \frac2\pi \cdot \frac{1}{\sin\theta^*} , \qquad 0.87856 < \alpha_{\mathrm{GW}} < 0.87858 . $$
:::

::: proof
Đạo hàm là $h'(\theta) = \frac{\psi(\theta)}{(1 - \cos\theta)^2}$ với $\psi(\theta) = 1 - \cos\theta - \theta \sin\theta$. Ta có $\psi(0) = 0$ và $\psi'(\theta) = -\theta \cos\theta$. Vậy $\psi$ giảm trên $[0, \frac\pi2]$ từ 0 đến một số âm. Trên $[\frac\pi2, \pi]$ nó tăng, và nó kết thúc với $\psi(\pi) = 2$. Do đó nó có đúng một không điểm $\theta^*$ trong $(0, \pi]$. Trước $\theta^*$, hàm $h$ giảm, và sau $\theta^*$ nó tăng (@prop:derivative-sign-monotone). Tại $\theta^*$, ta có thể thay $1 - \cos\theta^*$ bằng $\theta^* \sin\theta^*$, và $h(\theta^*) = \frac{1}{\sin\theta^*}$.

Để có các chữ số thập phân, hãy tính $\psi$ tại hai đầu: nó bằng $-0.0000132\ldots$ tại $133.563$ độ và $+0.0000147\ldots$ tại $133.564$ độ. Vậy $\theta^*$ nằm giữa hai góc này. Hàm sin giảm ở đó, và $\frac{2}{\pi \sin\theta}$ có các giá trị $0.878560\ldots$ và $0.878574\ldots$ tại hai đầu.
:::

Chia đôi khoảng nhiều lần thì được thêm chữ số: $\theta^* = 133.5634\ldots$ độ và $\alpha_{\mathrm{GW}} = 0.878567\ldots$ Hàm `Constant` làm việc này. @fig:sdpr-constant cho thấy ý nghĩa của điểm đó. Đường thẳng đi từ gốc tọa độ và tiếp xúc từ phía trên với đường cong của bài toán quy hoạch thì tiếp xúc tại $\theta^*$.

::: figure fig:sdpr-constant {fig=c7-sdpr-constant width=0.86}
Đường cong nét liền là giá trị mà bài toán quy hoạch gán cho một cạnh, $\frac12 (1 - \cos\theta)$. Đường nét đứt là xác suất $\theta / \pi$ để mặt phẳng tách cạnh. Đường chấm là $\theta / (\alpha_{\mathrm{GW}} \pi)$. Nó tiếp xúc với đường cong nét liền tại 133.56 độ, và không ở đâu nó nằm dưới đường cong này.
:::

Trung bình trên mọi cạnh chỉ xấu bằng $\alpha_{\mathrm{GW}}$ nếu gần như toàn bộ giá trị của bài toán quy hoạch đến từ các cạnh có góc gần $\theta^*$. @exr:sdpr-near-bipartite cho một kết quả tốt hơn với các đồ thị gần như là đồ thị hai phía.

## Một cận từ một trị riêng

Bài toán đối ngẫu yêu cầu tìm $n$ số $y_i$. Cách thử đơn giản nhất là lấy mọi số bằng nhau. Khi đó $\operatorname{Diag}(y) - \frac14 L \succeq 0$ nói rằng $y_i$ ít nhất là $\frac14 \lambda_{\max}(L)$.

::: proposition prop:sdpr-eigenvalue-bound (Cận theo trị riêng lớn nhất) {lean="none: Mathlib có SimpleGraph.lapMatrix, nhưng không có bài toán quy hoạch này"}
Cho $L$ là ma trận Laplace có trọng số của một đồ thị có $n$ đỉnh, và $\lambda$ là trị riêng lớn nhất của nó.

1. $\operatorname{opt} \le \operatorname{sdp}(G, w) \le \frac{n \lambda}{4}$.
2. Giả sử với hai đỉnh $i$ và $j$ bất kỳ có một hoán vị của các đỉnh đưa $i$ đến $j$ và giữ nguyên mọi trọng số. Khi đó $\operatorname{sdp}(G, w) = \frac{n \lambda}{4}$.
:::

::: proof
*Phần 1.* Các số $y_i = \frac\lambda4$ chấp nhận được cho @eq:sdpr-cut-dual, và tổng của chúng là $\frac{n\lambda}{4}$. Dùng phần 1 của @prop:sdpr-cut-duality.

*Phần 2.* Gọi $P$ là ma trận chiếu lên không gian gồm mọi $x$ có $Lx = \lambda x$, và gọi $k \ge 1$ là số chiều của không gian này. Khi đó $P \succeq 0$, $LP = \lambda P$, và $\operatorname{tr} P = k$. Cho $Q$ là ma trận của một hoán vị giữ nguyên mọi trọng số. Khi đó $QL = LQ$, nên $Q$ biến không gian này thành chính nó, và $Q P Q^{\mathsf T} = P$. Nếu hoán vị đưa $i$ đến $j$, thì từ đó $p_{ii} = p_{jj}$. Vậy mọi phần tử trên đường chéo của $P$ bằng nhau, và mỗi phần tử là $\frac kn$. Ma trận $X = \frac nk P$ chấp nhận được cho bài toán quy hoạch, và giá trị của nó là $\frac14 \langle L, X \rangle = \frac{n}{4k} \operatorname{tr}(LP) = \frac{n}{4k} \cdot \lambda k = \frac{n\lambda}{4}$. Theo phần 1, đây là giá trị lớn nhất.
:::

Cận này đã được biết trước phép làm tròn [@delormepoljak1993]. Nói chung, bài toán quy hoạch tốt hơn. Một hình sao có ba lá có các trị riêng Laplace là 0, 1, 1, 4, nên cận theo trị riêng là $\frac{4 \cdot 4}{4} = 4$. Bài toán quy hoạch cho 3, vì không số hạng nào lớn hơn 1, và 3 là lát cắt lớn nhất.

::: example ex:sdpr-petersen (Đồ thị Petersen)
Đồ thị Petersen (@def:graph-petersen) có 10 đỉnh bậc 3 và 15 cạnh. Hai đỉnh kề nhau không có đỉnh kề chung nào, và hai đỉnh khác nhau không kề nhau có đúng một đỉnh kề chung. Với ma trận kề $A$ và ma trận $J$ có mọi phần tử bằng 1, điều này nói rằng $A^2 = 3I + (J - I - A)$, hay $A^2 + A - 2I = J$. Lấy một vectơ riêng có tổng các tọa độ bằng 0, với trị riêng $\mu$. Khi đó $\mu^2 + \mu - 2 = 0$, nên $\mu$ là 1 hoặc $-2$. Vectơ có mọi tọa độ bằng 1 có trị riêng 3. Vết của $A$ bằng 0, nên $-2$ phải xuất hiện.

Vì vậy, với $L = 3I - A$, trị riêng lớn nhất là $3 + 2 = 5$. Mỗi cặp phần tử của một tập có năm phần tử có thể được đưa đến mỗi cặp khác, nên phần 2 áp dụng được: giá trị của bài toán quy hoạch là $\frac{10 \cdot 5}{4} = 12.5$. Một lát cắt có số cạnh nguyên, nên không lát cắt nào có nhiều hơn 12 cạnh. Phép tìm kiếm qua cả $2^9$ cách chia tìm được một cách có 12 cạnh.
:::

## Mọi chu trình

::: proposition prop:sdpr-cycle (Giá trị với các chu trình) {lean="none: Mathlib có SimpleGraph.cycleGraph, nhưng không có bài toán quy hoạch này"}
Cho $n \ge 3$, và cho mọi trọng số của chu trình $C_n$ bằng 1. Khi đó
$$ \operatorname{sdp}(C_n) = \begin{cases} n & \text{nếu } n \text{ chẵn,} \\ \frac n2 \bigl( 1 + \cos \frac\pi n \bigr) & \text{nếu } n \text{ lẻ.} \end{cases} $$
Lát cắt lớn nhất có $n$ cạnh với $n$ chẵn và $n - 1$ cạnh với $n$ lẻ.
:::

::: proof
*Lát cắt.* Khi đi một vòng quanh chu trình, phía đổi một số chẵn lần. Vậy với $n$ lẻ, nhiều nhất $n - 1$ cạnh bị cắt, và các dấu xen kẽ đạt được số này. Với $n$ chẵn, các dấu xen kẽ cắt cả $n$ cạnh.

*Cận với $n$ chẵn.* Không số hạng nào lớn hơn 1, nên giá trị nhiều nhất là $n$, và lát cắt lớn nhất có giá trị này.

*Các vectơ với $n$ lẻ.* Đặt $\varphi = \frac{n-1}{n} \pi$, và đặt $v_j = (\cos j\varphi, \sin j\varphi)$. Vì $n\varphi = (n-1)\pi$ là một bội của $2\pi$, bước từ $v_n$ đến $v_1$ cũng là một phép quay góc $\varphi$. Vậy mỗi cạnh được tính là $\frac12 (1 - \cos\varphi) = \frac12 (1 + \cos\frac\pi n)$.

*Cận với $n$ lẻ.* Với $k = 0, \dots, n - 1$, gọi $z_k$ là vectơ phức có các tọa độ $e^{2\pi i k j / n}$ với $j = 1, \dots, n$. Khi đó
$$ (L z_k)_j = 2 z_k(j) - z_k(j-1) - z_k(j+1) = \Bigl( 2 - 2 \cos \frac{2\pi k}{n} \Bigr) z_k(j) . $$
Hai vectơ $z_k$ khác nhau thì trực giao, theo tổng của một cấp số nhân. Vậy $n$ số này là tất cả các trị riêng của $L$. Trị riêng lớn nhất ứng với $k$ làm cho $\frac{2\pi k}{n}$ gần $\pi$ nhất. Đó là $k = \frac{n-1}{2}$, và $\lambda = 2 - 2\cos\varphi = 2 + 2\cos\frac\pi n$. Theo @prop:sdpr-eigenvalue-bound, giá trị nhiều nhất là $\frac{n\lambda}{4} = \frac n2 (1 + \cos\frac\pi n)$.
:::

Với $n$ lẻ, giá trị của bài toán quy hoạch nhỏ hơn $n$ một lượng $\frac n2 (1 - \cos\frac\pi n)$, và lượng này gần bằng $\frac{\pi^2}{4n}$. Lát cắt kém $n$ đúng 1. Thương của lát cắt và bài toán quy hoạch là $0.8889$ với $n = 3$, $0.8845$ với $n = 5$ và $0.9018$ với $n = 7$. Với $n$ lẻ lớn hơn, thương này ít nhất là $\frac{n-1}{n} \ge \frac89$, nên $n = 5$ là chu trình xấu nhất. @fig:sdpr-cycles so sánh hai tỉ lệ.

::: figure fig:sdpr-cycles {fig=c7-sdpr-cycles width=0.9}
Giá trị của bài toán quy hoạch chia cho số cạnh (đường nét liền với các hình tròn) và tỉ lệ các cạnh mà một lát cắt lớn nhất có (đường nét đứt với các hình vuông), với các chu trình có từ 3 đến 15 đỉnh. Với các chu trình chẵn, cả hai bằng 1. Với các chu trình lẻ, hai tỉ lệ có một khoảng cách, và khoảng cách này thu hẹp khi chu trình dài ra.
:::

## Hằng số là tốt nhất có thể với bài toán quy hoạch này

Chu trình có năm đỉnh có thương $0.8845$, gần $\alpha_{\mathrm{GW}} = 0.8786$ nhưng ở trên nó. Có đồ thị nào có thương nhỏ hơn không? Feige và Schechtman đã trả lời câu hỏi này [@feigeschechtman2002]. Ta phát biểu định lý của họ mà không chứng minh: với mỗi $\varepsilon > 0$ có một đồ thị với $\operatorname{opt} < (\alpha_{\mathrm{GW}} + \varepsilon) \operatorname{sdp}(G)$. Các đồ thị của họ có nhiều đỉnh trải trên một mặt cầu trong nhiều chiều. Hai đỉnh được nối nếu góc của chúng gần $\theta^*$ hoặc lớn hơn. Vậy không thể cải thiện bất đẳng thức bên trái trong @eq:sdpr-sandwich. Một chứng minh cho một hằng số tốt hơn phải dùng một cận mạnh hơn $\operatorname{sdp}(G, w)$. Điều này không nói gì về các thuật toán khác, xem Mục 11.9.

::: check chk:sdpr-bound
1. Tìm $\operatorname{sdp}(C_4)$ và một nghiệm tối ưu của bài toán đối ngẫu.
2. Bài toán quy hoạch có giá trị 100 với một đồ thị có các trọng số bằng 1. Bạn biết gì về lát cắt lớn nhất?
3. Đồ thị đầy đủ $K_4$ có các trị riêng Laplace là 0, 4, 4, 4. Tìm giá trị của bài toán quy hoạch và lát cắt lớn nhất.
4. Vì sao chứng minh phần 2 của @prop:sdpr-eigenvalue-bound không dùng được cho hình sao có ba lá?
:::
