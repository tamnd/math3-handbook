---
title: Nguyên lý ánh xạ co trong $\mathbb{R}^n$
source: content/N2-multivariable-calculus/08-inverse-implicit/02-inv-contraction.md
source_hash: "3387fe21"
translator: agent
reviewed_by: ""
---

Để đảo ngược một ánh xạ gần một điểm, ta phải giải phương trình $\mathbf{f}(\mathbf{x}) = \mathbf{y}$ theo $\mathbf{x}$ khi $\mathbf{y}$ gần $\mathbf{f}(\mathbf{a})$. Nói chung không có công thức cho nghiệm. Ta viết phương trình thành một bài toán điểm bất động $\mathbf{x} = \mathbf{g}(\mathbf{x})$ và dùng nguyên lý ánh xạ co của N1 (@thm:contraction-fixed-point). Trong N1, nguyên lý này hoạt động trên một khoảng đóng. Ở đây ta chứng minh nó trên một tập đóng của $\mathbb{R}^n$. Chứng minh vẫn như cũ, với chuẩn thay cho giá trị tuyệt đối.

## Định lý

Cho $E \subseteq \mathbb{R}^n$. Một ánh xạ $\mathbf{g} \colon E \to \mathbb{R}^n$ là một ánh xạ co khi có một số $L$ với $0 \le L < 1$ sao cho
$$ \lVert \mathbf{g}(\mathbf{x}) - \mathbf{g}(\mathbf{y}) \rVert \le L \lVert \mathbf{x} - \mathbf{y} \rVert \quad \text{với mọi } \mathbf{x}, \mathbf{y} \in E . $$ {#eq:inv-contraction}
Đây là @def:contraction với chuẩn của $\mathbb{R}^n$. Số $L$ là một hằng số co của $\mathbf{g}$. Một ánh xạ co thì liên tục: nếu $\mathbf{x}_k \to \mathbf{x}$, thì $\lVert \mathbf{g}(\mathbf{x}_k) - \mathbf{g}(\mathbf{x}) \rVert \le L \lVert \mathbf{x}_k - \mathbf{x} \rVert \to 0$.

::: theorem thm:contraction-rn (Định lý ánh xạ co trong $\mathbb{R}^n$)
Cho $E$ là một tập đóng khác rỗng của $\mathbb{R}^n$, và cho $\mathbf{g} \colon E \to E$ là một ánh xạ co với hằng số $L < 1$. Khi đó:

1. ánh xạ $\mathbf{g}$ có đúng một điểm bất động $\mathbf{p}$ trong $E$;
2. với mỗi $\mathbf{x}_0$ thuộc $E$, dãy $\mathbf{x}_{k+1} = \mathbf{g}(\mathbf{x}_k)$ hội tụ về $\mathbf{p}$;
3. sai số thỏa mãn
$$ \lVert \mathbf{x}_k - \mathbf{p} \rVert \le \frac{L^k}{1 - L} \, \lVert \mathbf{x}_1 - \mathbf{x}_0 \rVert \quad \text{với mọi } k \ge 0 . $$ {#eq:inv-contraction-error}
:::

::: proof
Ánh xạ $\mathbf{g}$ biến $E$ vào $E$, nên mọi điểm $\mathbf{x}_k$ đều nằm trong $E$. Theo @eq:inv-contraction, $\lVert \mathbf{x}_{j+1} - \mathbf{x}_j \rVert \le L \lVert \mathbf{x}_j - \mathbf{x}_{j-1} \rVert$, và bằng quy nạp $\lVert \mathbf{x}_{j+1} - \mathbf{x}_j \rVert \le L^j d$ với $d = \lVert \mathbf{x}_1 - \mathbf{x}_0 \rVert$. Với $m > k$, bất đẳng thức tam giác cho
$$ \lVert \mathbf{x}_m - \mathbf{x}_k \rVert \le \sum_{j=k}^{m-1} \lVert \mathbf{x}_{j+1} - \mathbf{x}_j \rVert \le d \, (L^k + L^{k+1} + \dots + L^{m-1}) \le \frac{L^k}{1 - L} \, d . $$
Vế phải dần tới $0$ khi $k \to \infty$, nên $(\mathbf{x}_k)$ là một dãy Cauchy. Theo @prop:top-cauchy-complete, nó hội tụ về một điểm $\mathbf{p}$ của $\mathbb{R}^n$, và vì $E$ đóng nên $\mathbf{p}$ thuộc $E$ (@prop:top-closed-sequences). Ánh xạ $\mathbf{g}$ liên tục, nên
$$ \mathbf{g}(\mathbf{p}) = \lim_{k \to \infty} \mathbf{g}(\mathbf{x}_k) = \lim_{k \to \infty} \mathbf{x}_{k+1} = \mathbf{p} . $$
Vậy $\mathbf{p}$ là một điểm bất động. Nếu $\mathbf{q}$ thuộc $E$ là một điểm bất động khác, thì $\lVert \mathbf{p} - \mathbf{q} \rVert = \lVert \mathbf{g}(\mathbf{p}) - \mathbf{g}(\mathbf{q}) \rVert \le L \lVert \mathbf{p} - \mathbf{q} \rVert$. Vì $L < 1$, điều này buộc $\lVert \mathbf{p} - \mathbf{q} \rVert = 0$. Điều này chứng minh phần 1 và phần 2. Với phần 3, cho $m \to \infty$ trong cận của $\lVert \mathbf{x}_m - \mathbf{x}_k \rVert$. Chuẩn là hàm liên tục, nên $\lVert \mathbf{p} - \mathbf{x}_k \rVert \le L^k d/(1 - L)$.
:::

::: lean thm:contraction-rn
:::

Cận @eq:inv-contraction-error chỉ dùng bước đầu tiên và hằng số $L$. Vậy trước khi tính, bạn đã biết cần bao nhiêu bước cho một độ chính xác cho trước. Cả hai điều kiện của định lý đều quan trọng. Tập $E$ phải đóng: ánh xạ $\mathbf{x} \mapsto \mathbf{x}/2$ là một ánh xạ co của tập $\{\mathbf{x} : 0 < \lVert \mathbf{x} \rVert \le 1\}$ vào chính nó, và nó không có điểm bất động ở đó, vì giới hạn $\mathbf{0}$ của các phép lặp bị thiếu. Và $\mathbf{g}$ phải biến $E$ vào $E$, nếu không các phép lặp có thể rời khỏi tập mà ở đó cận còn đúng.

## Một cận cho đạo hàm

Làm sao tìm một hằng số co? Trong N1, một cận $|g'| \le L$ trên một khoảng cho một hằng số như vậy (@prop:num-derivative-contraction). Trong $\mathbb{R}^n$, chuẩn toán tử của ma trận Jacobi thay cho $|g'|$, và bất đẳng thức giá trị trung bình của Chương 5 (@thm:mean-value-inequality) thay cho định lý giá trị trung bình. Bất đẳng thức đó cần một tập lồi, và một hình cầu đóng là tập lồi.

::: proposition prop:inv-derivative-contraction (Một cận của đạo hàm cho một ánh xạ co)
Cho $U \subseteq \mathbb{R}^n$ mở, cho $\mathbf{g} \colon U \to \mathbb{R}^n$ khả vi, và cho hình cầu đóng $\bar B = \bar B(\mathbf{c}, r)$ nằm trong $U$. Giả sử có một số $L < 1$ với
$$ \lVert D\mathbf{g}(\mathbf{x}) \rVert \le L \quad \text{với mọi } \mathbf{x} \in \bar B, \qquad \text{và} \qquad \lVert \mathbf{g}(\mathbf{c}) - \mathbf{c} \rVert \le (1 - L) \, r . $$
Khi đó $\mathbf{g}$ biến $\bar B$ vào $\bar B$ và là một ánh xạ co của $\bar B$ với hằng số $L$. Vậy $\mathbf{g}$ có đúng một điểm bất động trong $\bar B$.
:::

::: proof
Với $\mathbf{x}, \mathbf{y}$ thuộc $\bar B$, đoạn thẳng $[\mathbf{x}, \mathbf{y}]$ nằm trong $\bar B$, vì hình cầu là tập lồi. Bất đẳng thức giá trị trung bình cho $\lVert \mathbf{g}(\mathbf{x}) - \mathbf{g}(\mathbf{y}) \rVert \le L \lVert \mathbf{x} - \mathbf{y} \rVert$. Với $\mathbf{x}$ thuộc $\bar B$,
$$ \lVert \mathbf{g}(\mathbf{x}) - \mathbf{c} \rVert \le \lVert \mathbf{g}(\mathbf{x}) - \mathbf{g}(\mathbf{c}) \rVert + \lVert \mathbf{g}(\mathbf{c}) - \mathbf{c} \rVert \le L r + (1 - L) r = r . $$
Vậy $\mathbf{g}(\mathbf{x})$ nằm trong $\bar B$. Một hình cầu đóng là một tập đóng, và @thm:contraction-rn cho điểm bất động.
:::

::: lean prop:inv-derivative-contraction
:::

Điều kiện thứ hai nói rằng tâm không bị dời đi quá xa. Nếu $\mathbf{g}$ dời tâm đi một đoạn lớn hơn $(1 - L)r$, hình cầu có thể quá nhỏ để chứa điểm bất động.

::: example ex:inv-contraction-system (Một hệ được giải bằng phép lặp)
Ta giải hệ
$$ x = \tfrac12 \sin(x + y), \qquad y = \tfrac12 \cos(x - y) . $$
Hệ này nói rằng $\mathbf{x} = \mathbf{g}(\mathbf{x})$ với $\mathbf{g}(x, y) = \big(\tfrac12 \sin(x + y), \ \tfrac12 \cos(x - y)\big)$. Ma trận Jacobi là
$$ D\mathbf{g}(x, y) = \frac12 \begin{bmatrix} c & c \\ s & -s \end{bmatrix}, \qquad c = \cos(x + y), \quad s = \sin(x - y) . $$
Với một vectơ $\mathbf{h} = (h_1, h_2)$,
$$ \lVert D\mathbf{g}(x, y)\mathbf{h} \rVert^2 = \tfrac14 \big( c^2 (h_1 + h_2)^2 + s^2 (h_1 - h_2)^2 \big) \le \tfrac14 \big( (h_1 + h_2)^2 + (h_1 - h_2)^2 \big) = \tfrac12 \lVert \mathbf{h} \rVert^2 . $$
Vậy $\lVert D\mathbf{g}(x, y) \rVert \le 1/\sqrt{2}$ tại mọi điểm. Cận của @prop:operator-norm-bound bằng căn bậc hai của tổng bình phương các phần tử chỉ cho $\big(\tfrac14(2c^2 + 2s^2)\big)^{1/2} \le 1/\sqrt2 \cdot \sqrt2 = 1$, không nhỏ hơn $1$. Ở đây cần chính chuẩn toán tử.

Mặt phẳng $\mathbb{R}^2$ đóng và lồi, nên bất đẳng thức giá trị trung bình làm cho $\mathbf{g}$ là một ánh xạ co của $\mathbb{R}^2$ với $L = 1/\sqrt2 \approx 0.7071$. Theo @thm:contraction-rn, hệ có đúng một nghiệm $\mathbf{p}$. Từ $\mathbf{x}_0 = (0, 0)$, các phép lặp là

| $k$ | $x_k$ | $y_k$ |
|---|---|---|
| 0 | 0 | 0 |
| 1 | 0 | 0.5 |
| 2 | 0.23971 | 0.43879 |
| 3 | 0.31381 | 0.49012 |
| 4 | 0.36005 | 0.49225 |
| 5 | 0.37640 | 0.49564 |

và chúng hội tụ về $\mathbf{p} \approx (0.386451, 0.496951)$. Ở đây $\lVert \mathbf{x}_1 - \mathbf{x}_0 \rVert = 0.5$, nên @eq:inv-contraction-error cho $\lVert \mathbf{x}_k - \mathbf{p} \rVert \le 1.7071 \cdot 0.7071^k$. Để sai số nhỏ hơn $10^{-6}$, cận này đòi hỏi $k \ge 42$. Sai số thực sự nhỏ hơn $10^{-6}$ từ $k = 15$ trở đi: cận là an toàn, nhưng không sắc. @fig:inv-contraction-balls cho thấy các hình cầu của cận. Mỗi hình cầu chứa mọi phép lặp sau đó và điểm bất động.
:::

::: figure fig:inv-contraction-balls {fig=n2-contraction-balls width=0.6}
Các phép lặp của ánh xạ co $\mathbf{g}(x, y) = \big(\tfrac12\sin(x + y), \tfrac12\cos(x - y)\big)$ từ $\mathbf{x}_0 = (0, 0)$, và quanh $\mathbf{x}_k$ với $k = 0, \dots, 4$ là hình cầu đóng bán kính $L^k \lVert \mathbf{x}_1 - \mathbf{x}_0 \rVert/(1 - L)$, với $L = 1/\sqrt2$. Các hình cầu lồng vào nhau, và chúng thu hẹp dần về điểm bất động $\mathbf{p}$.
:::

::: check chk:inv-contraction
1. Cho $\mathbf{g}(\mathbf{x}) = A\mathbf{x} + \mathbf{b}$ với $A = \begin{bmatrix} 0.3 & 0.4 \\ 0 & 0.3 \end{bmatrix}$ và $\mathbf{b} = (1, 1)$. Chứng tỏ rằng $\lVert A \rVert < 1$, và tìm điểm bất động của $\mathbf{g}$.
2. Một ánh xạ co của $\mathbb{R}^n$ có $L = 0.5$, và bước đầu tiên của nó có độ dài $\lVert \mathbf{x}_1 - \mathbf{x}_0 \rVert = 2$. @eq:inv-contraction-error đòi hỏi bao nhiêu bước để sai số nhỏ hơn $10^{-3}$?
:::
