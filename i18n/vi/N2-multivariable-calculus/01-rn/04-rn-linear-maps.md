---
title: Ánh xạ tuyến tính và chuẩn của chúng
source: content/N2-multivariable-calculus/01-rn/04-rn-linear-maps.md
source_hash: "3fdc3065"
translator: agent
reviewed_by: ""
---

Trong N1, đạo hàm của $f$ tại $a$ là một số $f'(a)$, và tiếp tuyến thay đổi một lượng $f'(a) h$ khi $x$ thay đổi một lượng $h$. Chương 4 chứng tỏ rằng với một hàm từ $\mathbb{R}^n$ vào $\mathbb{R}^m$, đạo hàm là một ánh xạ tuyến tính. Để chặn sai số, khi đó ta cần độ lớn của một ánh xạ tuyến tính: nó có thể kéo dãn một vectơ bao nhiêu? Mục này đưa ra độ lớn đó và chặn nó bằng các phần tử của ma trận.

Theo A1, mỗi ánh xạ tuyến tính $T \colon \mathbb{R}^n \to \mathbb{R}^m$ là phép nhân với một ma trận $A$ cỡ $m \times n$, có cột thứ $j$ là $T(\mathbf{e}_j)$ (@thm:matrix-of-map). Ta thường dùng cùng một chữ cái cho ánh xạ và ma trận của nó, và viết $A\mathbf{x}$ thay cho $T(\mathbf{x})$.

Xét phép trượt $S = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$. Nó biến $\mathbf{e}_1$ thành $(1, 0)$, có độ dài 1, và biến $\mathbf{e}_2$ thành $(1, 1)$, có độ dài $\sqrt 2 \approx 1.414$. Vectơ đơn vị $(1, 1)/\sqrt 2$ được biến thành $(2, 1)/\sqrt 2$, có độ dài $\sqrt{5/2} \approx 1.581$. Một số vectơ đơn vị bị kéo dãn nhiều hơn các vectơ khác, và hệ số lớn nhất là độ lớn ta cần. Trước hết ta chứng tỏ rằng các hệ số này bị chặn.

::: proposition prop:operator-norm-bound (Các cận từ các phần tử)
Cho $A = (a_{ij})$ là một ma trận cỡ $m \times n$. Với mỗi $\mathbf{x}$ trong $\mathbb{R}^n$,
$$ \lVert A\mathbf{x} \rVert \le \Big( \sum_{i=1}^{m} \sum_{j=1}^{n} a_{ij}^2 \Big)^{1/2} \lVert \mathbf{x} \rVert , $$ {#eq:rn-frobenius-bound}
và với mỗi $i$ và $j$ có một vectơ đơn vị $\mathbf{x}$ với $\lVert A\mathbf{x} \rVert \ge |a_{ij}|$.
:::

::: proof
Gọi $\mathbf{r}_i$ là hàng thứ $i$ của $A$. Tọa độ thứ $i$ của $A\mathbf{x}$ là $\mathbf{r}_i \cdot \mathbf{x}$, và theo bất đẳng thức Cauchy-Schwarz $(\mathbf{r}_i \cdot \mathbf{x})^2 \le \lVert \mathbf{r}_i \rVert^2 \lVert \mathbf{x} \rVert^2$. Cộng theo $i$ ta được
$$ \lVert A\mathbf{x} \rVert^2 \le \big( \lVert \mathbf{r}_1 \rVert^2 + \dots + \lVert \mathbf{r}_m \rVert^2 \big) \lVert \mathbf{x} \rVert^2 , $$
và tổng trong ngoặc là tổng của mọi $a_{ij}^2$. Với khẳng định thứ hai, lấy $\mathbf{x} = \mathbf{e}_j$. Khi đó $A\mathbf{e}_j$ là cột thứ $j$ của $A$, và chuẩn của nó không nhỏ hơn độ lớn $|a_{ij}|$ của tọa độ thứ $i$ của nó, theo @eq:rn-coordinate-bound.
:::

::: lean prop:operator-norm-bound
:::

Số trong ngoặc ở @eq:rn-frobenius-bound là chuẩn Frobenius $\lVert A \rVert_F$ của A1 (@def:frobenius-norm). Vậy tập các số $\lVert A\mathbf{x} \rVert$ với $\lVert \mathbf{x} \rVert \le 1$ bị chặn trên bởi $\lVert A \rVert_F$, và nó có cận trên đúng theo tính đầy đủ của $\mathbb{R}$.

::: definition def:operator-norm (Chuẩn toán tử)
**Chuẩn toán tử** của một ánh xạ tuyến tính $T \colon \mathbb{R}^n \to \mathbb{R}^m$ là số
$$ \lVert T \rVert = \sup \{ \lVert T\mathbf{x} \rVert : \mathbf{x} \in \mathbb{R}^n, \ \lVert \mathbf{x} \rVert \le 1 \} . $$
Chuẩn toán tử của một ma trận là chuẩn toán tử của ánh xạ của nó.
:::

::: lean def:operator-norm
:::

Với mỗi $\mathbf{x} \ne \mathbf{0}$, vectơ $\mathbf{x} / \lVert \mathbf{x} \rVert$ có chuẩn 1, nên $\lVert T\mathbf{x} \rVert / \lVert \mathbf{x} \rVert \le \lVert T \rVert$. Điều này cho bất đẳng thức mà ta dùng nhiều nhất:
$$ \lVert T\mathbf{x} \rVert \le \lVert T \rVert \, \lVert \mathbf{x} \rVert \quad \text{với mọi } \mathbf{x} \text{ trong } \mathbb{R}^n . $$ {#eq:rn-operator-inequality}
Ngược lại, nếu $\lVert T\mathbf{x} \rVert \le M \lVert \mathbf{x} \rVert$ với mọi $\mathbf{x}$ thì mỗi số trong tập của định nghĩa không vượt quá $M$, và $\lVert T \rVert \le M$. Vậy $\lVert T \rVert$ là số $M$ nhỏ nhất làm cho @eq:rn-operator-inequality đúng. Theo @prop:operator-norm-bound,
$$ \max_{i, j} |a_{ij}| \le \lVert A \rVert \le \lVert A \rVert_F . $$ {#eq:rn-entry-bounds}

A1 đã định nghĩa cùng số này với một giá trị lớn nhất thay cho cận trên đúng: đó là chuẩn phổ (@def:spectral-norm), và theo @thm:norm-sigma nó là giá trị kỳ dị lớn nhất $\sigma_1$ của $A$. Hai định nghĩa trùng nhau, vì A1 chứng tỏ rằng hệ số lớn nhất $\sigma_1$ đạt được tại một vectơ đơn vị. Với nhu cầu của ta, các cận @eq:rn-entry-bounds thường là đủ, và chúng không cần đến giá trị kỳ dị.

::: example ex:rn-shear-norm (Chuẩn của phép trượt)
Với phép trượt $S$ ở trên, $S^{\mathsf T} S = \begin{bmatrix} 1 & 1 \\ 1 & 2 \end{bmatrix}$ có các trị riêng $(3 \pm \sqrt 5)/2$. Vậy $\lVert S \rVert = \sigma_1 = \sqrt{(3 + \sqrt 5)/2} = (1 + \sqrt 5)/2 \approx 1.618$, tỉ số vàng; bạn có thể kiểm tra rằng $\big((1 + \sqrt 5)/2\big)^2 = (3 + \sqrt 5)/2$. Các cận @eq:rn-entry-bounds cho $1 \le \lVert S \rVert \le \sqrt 3 \approx 1.732$. @fig:rn-operator-norm cho thấy ảnh của đường tròn đơn vị, một elip có bán kính dài nhất là $\lVert S \rVert$.
:::

::: figure fig:rn-operator-norm {fig=n2-operator-norm width=0.8}
Phép trượt $S$ biến đường tròn đơn vị (a) thành một elip (b). Vectơ đơn vị $\mathbf{u}$ được biến thành bán kính dài nhất $S\mathbf{u}$ của elip, có độ dài là chuẩn toán tử $\lVert S \rVert = (1 + \sqrt 5)/2 \approx 1.618$. Bán kính ngắn nhất có độ dài $1/\lVert S \rVert \approx 0.618$, vì $\det S = 1$.
:::

::: proposition prop:rn-operator-norm-rules (Các quy tắc của chuẩn toán tử)
Cho $S$ và $T$ là các ánh xạ tuyến tính từ $\mathbb{R}^n$ vào $\mathbb{R}^m$, cho $R$ là một ánh xạ tuyến tính từ $\mathbb{R}^m$ vào $\mathbb{R}^p$, và cho $c$ là một số. Khi đó:

1. $\lVert T \rVert \ge 0$, và $\lVert T \rVert = 0$ chỉ khi $T = 0$;
2. $\lVert cT \rVert = |c| \, \lVert T \rVert$;
3. $\lVert S + T \rVert \le \lVert S \rVert + \lVert T \rVert$;
4. $\lVert R \circ T \rVert \le \lVert R \rVert \, \lVert T \rVert$.
:::

::: proof
Nếu $\lVert T \rVert = 0$ thì $T\mathbf{x} = \mathbf{0}$ với mọi $\mathbf{x}$ theo @eq:rn-operator-inequality, nên $T = 0$. Phần 2 đúng vì $\lVert cT\mathbf{x} \rVert = |c| \, \lVert T\mathbf{x} \rVert$ với mọi $\mathbf{x}$. Với phần 3, $\lVert (S + T)\mathbf{x} \rVert \le \lVert S\mathbf{x} \rVert + \lVert T\mathbf{x} \rVert \le (\lVert S \rVert + \lVert T \rVert) \lVert \mathbf{x} \rVert$, và nhận xét theo chiều ngược lại sau @eq:rn-operator-inequality cho khẳng định. Với phần 4, áp dụng @eq:rn-operator-inequality hai lần: $\lVert R(T\mathbf{x}) \rVert \le \lVert R \rVert \, \lVert T\mathbf{x} \rVert \le \lVert R \rVert \, \lVert T \rVert \, \lVert \mathbf{x} \rVert$.
:::

::: lean prop:rn-operator-norm-rules
:::

Phần 1 đến 3 nói rằng chuẩn toán tử là một chuẩn trên các ma trận cỡ $m \times n$, chúng tạo thành không gian $\mathbb{R}^{mn}$. Theo @thm:norms-equivalent, nó tương đương với mọi chuẩn khác trên đó, và @eq:rn-entry-bounds cho các hằng số đối với chuẩn max của các phần tử và đối với chuẩn Frobenius. Phần 4 không có điều tương tự với hầu hết các chuẩn của $\mathbb{R}^{mn}$, và đó là lý do để ưu tiên chuẩn toán tử: Chương 5 dùng nó để chặn đạo hàm của một hàm hợp.

## Ánh xạ tuyến tính là liên tục

::: proposition prop:linear-maps-continuous (Ánh xạ tuyến tính là liên tục)
Cho $T \colon \mathbb{R}^n \to \mathbb{R}^m$ là tuyến tính. Khi đó
$$ \lVert T\mathbf{x} - T\mathbf{y} \rVert \le \lVert T \rVert \, \lVert \mathbf{x} - \mathbf{y} \rVert \quad \text{với mọi } \mathbf{x}, \mathbf{y} \text{ trong } \mathbb{R}^n . $$
Nói riêng, nếu $\lVert \mathbf{x}_k - \mathbf{a} \rVert \to 0$ thì $\lVert T\mathbf{x}_k - T\mathbf{a} \rVert \to 0$.
:::

::: proof
Theo tính tuyến tính $T\mathbf{x} - T\mathbf{y} = T(\mathbf{x} - \mathbf{y})$, và @eq:rn-operator-inequality chặn chuẩn của nó. Khẳng định thứ hai suy ra từ định lý kẹp (@thm:squeeze).
:::

::: lean prop:linear-maps-continuous
:::

Một hàm với $\lVert \mathbf{f}(\mathbf{x}) - \mathbf{f}(\mathbf{y}) \rVert \le L \lVert \mathbf{x} - \mathbf{y} \rVert$ với một $L$ cố định được gọi là [Lipschitz]{.idx}, với hằng số $L$. Vậy mỗi ánh xạ tuyến tính là Lipschitz, với hằng số $\lVert T \rVert$. Theo ngôn ngữ của Chương 2, nó liên tục, thậm chí liên tục đều: với mỗi $\varepsilon > 0$, số $\delta = \varepsilon / \lVert T \rVert$ dùng được tại mọi điểm cùng lúc, khi $T \ne 0$. Trên các không gian vô hạn chiều, một ánh xạ tuyến tính có thể không liên tục, và đây là thêm một chỗ mà số chiều hữu hạn của $\mathbb{R}^n$ giúp ta.

::: pitfall
Phần tử lớn nhất không phải là chuẩn toán tử. Với ma trận $J$ cỡ $n \times n$ có mọi phần tử bằng 1, phần tử lớn nhất là 1, nhưng $J(1, \dots, 1) = (n, \dots, n)$, nên $\lVert J \rVert \ge \lVert (n, \dots, n) \rVert / \lVert (1, \dots, 1) \rVert = n$. Chuẩn Frobenius ở đây cũng bằng $n$, nên $\lVert J \rVert = n$. Một ma trận có các phần tử nhỏ có thể kéo dãn một vectơ theo một hệ số lớn khi nó có nhiều phần tử.
:::

::: check chk:rn-linear-maps
1. Tính $\lVert A \rVert$ với $A = \begin{bmatrix} 3 & 0 \\ 0 & -5 \end{bmatrix}$ và với một phép quay của mặt phẳng.
2. Chặn trên và chặn dưới $\lVert A \rVert$ bằng @eq:rn-entry-bounds với $A = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$, và so sánh với $\lVert A \rVert = 3$.
3. Cho $\lVert T \rVert = 2$. Chặn $\lVert T\mathbf{x} - T\mathbf{y} \rVert$ khi $\lVert \mathbf{x} - \mathbf{y} \rVert \le 0.01$.
:::
