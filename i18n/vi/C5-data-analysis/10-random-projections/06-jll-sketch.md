---
title: "Phác thảo rồi giải"
source: content/C5-data-analysis/10-random-projections/06-jll-sketch.md
source_hash: "f5a3aee0"
translator: agent
reviewed_by: ""
---

Một bài toán bình phương tối thiểu có số hàng nhiều hơn số cột rất nhiều có thể được thay bằng một bài toán nhỏ hơn: nhân ma trận và biến đáp ứng với một ma trận ngẫu nhiên có ít hàng. Một phép nhúng không gian con bảo đảm một lời giải gần tối ưu.

## Phương pháp và bảo đảm của nó

::: definition def:jll-sketch (Phác thảo rồi giải)
Cho $X$ là một ma trận $n \times p$ có hạng $p$, cho $y \in \mathbb{R}^n$, và cho $\hat b$ cực tiểu hóa $\lVert Xb - y \rVert$ (@thm:normal-equations). Cho $S$ là một ma trận ngẫu nhiên cỡ $m \times n$ với $p \le m \le n$. Phương pháp **phác thảo rồi giải** trả về một điểm cực tiểu $\tilde b$ của
$$ \lVert S(Xb - y) \rVert = \lVert (SX) b - Sy \rVert , $$
một bài toán bình phương tối thiểu có $m$ hàng. Ma trận $SX$ và vectơ $Sy$ là bản phác thảo của bài toán.
:::

::: lean def:jll-sketch
:::

::: theorem thm:jll-sketch (Sarlós)
Cho $S$ là một $\varepsilon$-phép nhúng không gian con cho không gian cột của $[X \ y]$. Khi đó $SX$ có hạng $p$, nên $\tilde b$ duy nhất, và
$$ \lVert X \tilde b - y \rVert^2 \le \frac{1 + \varepsilon}{1 - \varepsilon} \, \lVert X \hat b - y \rVert^2 . $$ {#eq:jll-sketch}
:::

::: proof
Cho $V$ là không gian cột của $[X \ y]$. Với mỗi $b$, phần dư $Xb - y = [X \ y] \begin{bmatrix} b \\ -1 \end{bmatrix}$ nằm trong $V$, và $Xc$ cũng vậy với mỗi $c$. Nếu $SXc = 0$, thì $(1 - \varepsilon) \lVert Xc \rVert^2 \le \lVert SXc \rVert^2 = 0$ theo @eq:jll-embedding, nên $Xc = 0$ và $c = 0$, vì $X$ có hạng $p$. Vậy $SX$ có hạng $p$. Bây giờ
$$ (1 - \varepsilon) \lVert X \tilde b - y \rVert^2 \le \lVert S(X \tilde b - y) \rVert^2 \le \lVert S(X \hat b - y) \rVert^2 \le (1 + \varepsilon) \lVert X \hat b - y \rVert^2 . $$
Bước đầu và bước cuối là @eq:jll-embedding, và bước giữa đúng vì $\tilde b$ cực tiểu hóa phần dư sau khi phác thảo.
:::

::: lean thm:jll-sketch
:::

T. Sarlós đã chứng minh các cận loại này [@sarlos2006]. Theo @thm:jll-subspace với $d = p + 1$, một bản phác thảo Gauss với
$$ m \ge \frac{24}{\varepsilon^2} \Big( (p + 1) \ln 9 + \ln \frac{2}{\delta} \Big) $$
hàng cho @eq:jll-sketch với xác suất ít nhất $1 - \delta$, dù $n$ là bao nhiêu. Theo chuẩn, phần dư của $\tilde b$ không quá $\sqrt{(1 + \varepsilon)/(1 - \varepsilon)}$ lần phần dư nhỏ nhất.

::: algorithm alg:jll-sketch-ls (Bình phương tối thiểu sau khi phác thảo)
1. rút một ma trận $S$ cỡ $m \times n$ gồm các dấu độc lập
2. tính $SX$ và $Sy$
3. $\tilde b \leftarrow$ lời giải bình phương tối thiểu của $(SX) b \approx Sy$, bằng phân tích QR (@thm:least-squares-qr)
4. trả về $\tilde b$
:::

Hàm `SketchRatios` của `examples/C5/sketch/ls.go` rút một ma trận dấu, dùng $m$ hàng đầu của nó cho mỗi $m$ trong một danh sách, và trả về các tỉ số của các chuẩn phần dư. Nó bỏ qua thừa số $1/\sqrt{m}$, vì thừa số này không làm thay đổi $\tilde b$.

## Hai bài toán

Bài toán thứ nhất là mô phỏng, với $n = 5000$ hàng và $p = 10$ cột gồm các số độc lập theo phân phối chuẩn tắc. Biến đáp ứng của mỗi hàng là tổng các phần tử của hàng đó cộng với một nhiễu chuẩn tắc (hạt giống 13). Bài toán thứ hai là dữ liệu rượu vang của @sec:jll-subspace, với $[\mathbf{1} \ X]$ có $p = 12$ cột và phần dư nhỏ nhất $\lVert X \hat b - y \rVert = 25.815$. @fig:jll-sketch cho thấy 20 bản phác thảo dấu của mỗi bài toán.

::: figure fig:jll-sketch {fig=c5-jll-sketch width=1}
Bình phương tối thiểu sau khi phác thảo bằng các ma trận dấu. Mỗi chấm là tỉ số $\lVert X \tilde b - y \rVert / \lVert X \hat b - y \rVert$ của một trong 20 bản phác thảo, với $m$ trên thang lôgarit. Đường liền nối các giá trị giữa, tức là tỉ số thứ 11 trong 20 tỉ số. Trái: bài toán mô phỏng (các bản phác thảo với hạt giống 14). Phải: dữ liệu rượu vang (các bản phác thảo với hạt giống 16).
:::

Tại $m = 100$ tỉ số giữa là 1.052 với bài toán mô phỏng và 1.059 với dữ liệu rượu vang, và cả 20 tỉ số mô phỏng đều không quá 1.088. Các tỉ số gần 1 hơn nhiều so với điều định lý hứa, vì định lý đòi bản phác thảo giữ mọi vectơ của $V$.

## Chi phí và một bộ tiền điều kiện

Một bản phác thảo dấu đầy tốn $mnp$ phép cộng, nhiều hơn $2np^2$ phép toán của một phân tích QR khi $m > 2p$. Vậy phác thảo chỉ có lợi với một bản phác thảo nhanh hoặc thưa [@ailon2009], hoặc khi các hàng đến theo một luồng.

Cho $S$ là một $\varepsilon$-phép nhúng không gian con cho không gian cột của $X$, và cho $SX = QR$. Khi đó $\lVert c \rVert^2 = \lVert SXR^{-1}c \rVert^2$ nằm trong phạm vi các thừa số $1 \pm \varepsilon$ của $\lVert XR^{-1}c \rVert^2$. Vậy $R^{\mathsf T} R$ là một bộ tiền điều kiện cho $X^{\mathsf T} X$ (@def:itm-preconditioner), và $XR^{-1}$ có số điều kiện (@def:condition-number) không quá $\sqrt{(1 + \varepsilon)/(1 - \varepsilon)}$. Khi đó phương pháp gradient liên hợp đạt tới đúng $\hat b$ sau một số bước chỉ phụ thuộc vào $\varepsilon$ và độ chính xác.

::: check chk:jll-sketch
1. Vì sao mỗi phần dư $Xb - y$ nằm trong không gian cột của $[X \ y]$?
2. Vì sao thừa số $1/\sqrt{m}$ của một bản phác thảo không làm thay đổi $\tilde b$?
3. Với $\varepsilon = 0.5$, @eq:jll-sketch cho cận nào cho tỉ số của các chuẩn phần dư?
:::
