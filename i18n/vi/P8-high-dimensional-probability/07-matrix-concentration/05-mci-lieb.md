---
title: "Định lý Lieb"
source: content/P8-high-dimensional-probability/07-matrix-concentration/05-mci-lieb.md
source_hash: "4ac88471"
translator: agent
reviewed_by: ""
---

Để chứng minh @eq:mci-wish, ta phải thay $e^{X_1}$ bằng kỳ vọng của nó, trong khi các số hạng khác được giữ cố định. Viết $Y = e^{X_1}$ và gom phần còn lại vào một ma trận đối xứng $H$. Ta muốn có $\mathbb{E} \operatorname{tr} e^{H + \log Y} \le \operatorname{tr} e^{H + \log \mathbb{E} Y}$. Đây là bất đẳng thức Jensen cho hàm $A \mapsto \operatorname{tr} e^{H + \log A}$, nên ta cần biết rằng hàm này lõm. Với các số, đây là hàm tuyến tính $e^H A$. Với các ma trận, tính lõm là một định lý của Elliott Lieb.

Ta viết hàm này dưới dạng một giá trị lớn nhất. Với các ma trận xác định dương $A$ và $B$ cỡ $n \times n$, đặt
$$ D(A \Vert B) = \operatorname{tr}\big( A \log A - A \log B - A + B \big) . $$ {#eq:mci-relative-entropy}
Đây là entropy tương đối của các ma trận. Đối với các ma trận đường chéo có các phần tử là các xác suất của hai phân phối, đây là entropy tương đối của Chương 5.

::: theorem thm:mci-joint-convexity (Tính lồi đồng thời) {lean="none: không có trong Mathlib"}
Ta có $D(A \Vert B) \ge 0$, và dấu bằng chỉ xảy ra khi $A = B$. Hàm $D$ lồi trên các cặp ma trận xác định dương. Tổng quát hơn, cho $(T, Y)$ là một cặp ngẫu nhiên gồm các ma trận xác định dương có các phần tử khả tích. Khi đó
$$ D(\mathbb{E} T \Vert \mathbb{E} Y) \le \mathbb{E} D(T \Vert Y) . $$ {#eq:mci-joint-convexity}
:::

Ý tưởng là viết $D$ thành một tích phân của các giá trị lớn nhất của những hàm tuyến tính theo cặp ma trận. Với một hàm tuyến tính như vậy, có thể đưa kỳ vọng vào bên trong, và giá trị lớn nhất của các kỳ vọng không vượt quá kỳ vọng của giá trị lớn nhất.

::: proof
*Bước 1: các số.* Với $a, b > 0$
$$ a \log \frac ab - a + b = \int_0^\infty \frac{(a - b)^2}{b + sa} \cdot \frac{ds}{(1 + s)^2} . $$ {#eq:mci-scalar-entropy}
Đặt $u = 1 + s$ và $d = b - a$. Khi đó $b + sa = d + au$, và $\frac{d^2}{(d + au) u^2} = \frac{d}{u^2} - \frac au + \frac{a^2}{d + au}$. Tích phân theo $u \ge 1$ bằng $d - a \big[ \log \frac{u}{d + au} \big]_1^\infty = d - a \log \frac ba$.

*Bước 2: các ma trận.* Cho $u_1, \ldots, u_n$ là một cơ sở trực chuẩn với $A u_i = a_i u_i$, và cho $v_1, \ldots, v_n$ là một cơ sở trực chuẩn với $B v_j = b_j v_j$. Các bình phương $\langle u_i, v_j \rangle^2$ có tổng bằng $1$ khi lấy theo $i$ và cả khi lấy theo $j$, và $\operatorname{tr}(A \log B) = \sum_{i,j} a_i \log(b_j) \langle u_i, v_j \rangle^2$. Vậy $D(A \Vert B) = \sum_{i,j} \langle u_i, v_j \rangle^2 \big( a_i \log \frac{a_i}{b_j} - a_i + b_j \big)$. Vì $\langle u_i, (A - B) v_j \rangle = (a_i - b_j) \langle u_i, v_j \rangle$, Bước 1 cho
$$ D(A \Vert B) = \int_0^\infty \sum_{i,j} \frac{\langle u_i, (A - B) v_j \rangle^2}{b_j + s a_i} \, \frac{ds}{(1 + s)^2} . $$ {#eq:mci-entropy-integral}
Vậy $D(A \Vert B) \ge 0$. Nếu $D(A \Vert B) = 0$ thì mọi số $\langle u_i, (A - B) v_j \rangle$ đều bằng $0$, và $A = B$.

*Bước 3: một giá trị lớn nhất.* Với các số $k$ và $c > 0$, ta có $k^2/c = \max_y (2ky - cy^2)$. Lấy một ma trận thực $R$ cỡ $n \times n$ với các tọa độ $y_{ij} = \langle u_i, R v_j \rangle$. Khi đó $\sum_{i,j} a_i y_{ij}^2 = \operatorname{tr}(R^{\mathsf T} A R)$ và $\sum_{i,j} b_j y_{ij}^2 = \operatorname{tr}(R B R^{\mathsf T})$. Vậy tổng trong @eq:mci-entropy-integral là
$$ q_s(A, B) = \max_R \, \ell_{s,R}(A, B) , \qquad \ell_{s,R}(A, B) = 2 \operatorname{tr}\big( R^{\mathsf T} (A - B) \big) - s \operatorname{tr}(R^{\mathsf T} A R) - \operatorname{tr}(R B R^{\mathsf T}) . $$
Với $s$ và $R$ cố định, hàm $\ell_{s,R}$ tuyến tính theo $(A, B)$.

*Bước 4: kỳ vọng.* Ma trận $\mathbb{E} Y$ xác định dương, vì $\langle x, (\mathbb{E} Y) x \rangle = \mathbb{E} \langle x, Yx \rangle > 0$ với $x \ne 0$. Điều tương tự đúng với $\mathbb{E} T$. Do tính tuyến tính, $\ell_{s,R}(\mathbb{E} T, \mathbb{E} Y) = \mathbb{E} \, \ell_{s,R}(T, Y) \le \mathbb{E} \, q_s(T, Y)$ với mọi $R$. Lấy giá trị lớn nhất theo $R$ ở vế trái, rồi lấy tích phân theo $s$. Mọi hàm đều không âm, nên định lý Tonelli (@thm:fub-tonelli) cho @eq:mci-joint-convexity. Hàm $q_s(T, Y)$ đo được đồng thời theo $s$ và theo kết cục, vì cận trên đúng lấy trên các ma trận $R$ có các phần tử hữu tỉ cũng bằng giá trị lớn nhất này. Một cặp nhận hai giá trị, với các xác suất $\theta$ và $1 - \theta$, cho tính lồi.
:::

::: lemma lem:mci-variational (Công thức biến phân) {lean="none: không có trong Mathlib"}
Cho $H$ là một ma trận đối xứng và $A$ là một ma trận xác định dương. Khi đó
$$ \operatorname{tr} e^{H + \log A} = \max_T \big( \operatorname{tr}(TH) + \operatorname{tr} A - D(T \Vert A) \big) , $$ {#eq:mci-variational}
trong đó $T$ chạy qua mọi ma trận xác định dương. Giá trị lớn nhất đạt được tại $T = e^{H + \log A}$ và không đạt được tại $T$ nào khác.
:::

Đây là @thm:lsi-variational cho ma trận, và được suy ra từ $D \ge 0$ (@exr:mci-variational).

::: theorem thm:mci-lieb (Định lý Lieb về tính lõm) {lean="none: không có trong Mathlib"}
Cho $H$ là một ma trận đối xứng $n \times n$. Hàm $f(A) = \operatorname{tr} e^{H + \log A}$ lõm trên tập các ma trận xác định dương $n \times n$. Với mọi ma trận ngẫu nhiên xác định dương $Y$ có các phần tử khả tích
$$ \mathbb{E} \operatorname{tr} e^{H + \log Y} \le \operatorname{tr} e^{H + \log \mathbb{E} Y} . $$ {#eq:mci-lieb}
:::

Đây là **định lý Lieb về tính lõm**, ở dạng mà ta cần.

::: proof
Như trong chứng minh của @thm:mci-joint-convexity, $\mathbb{E} Y$ xác định dương. Gọi $T = e^{H + \log Y}$ là điểm đạt giá trị lớn nhất trong @eq:mci-variational với $A = Y$. Lôgarit liên tục trên tập các ma trận xác định dương, theo @eq:mci-log-integral cho ma trận và định lý hội tụ bị trội (@thm:mct-dominated), nên $T$ là một ma trận ngẫu nhiên. Theo @thm:mci-golden-thompson và @eq:mci-trace-norm, $\operatorname{tr} T \le \operatorname{tr}(e^H Y) \le \lVert e^H \rVert \operatorname{tr} Y$. Vậy các phần tử của $T$ khả tích, và
$$ \mathbb{E} f(Y) = \operatorname{tr}\big( (\mathbb{E} T) H \big) + \operatorname{tr} \mathbb{E} Y - \mathbb{E} D(T \Vert Y) \le \operatorname{tr}\big( (\mathbb{E} T) H \big) + \operatorname{tr} \mathbb{E} Y - D(\mathbb{E} T \Vert \mathbb{E} Y) \le f(\mathbb{E} Y) . $$
Bất đẳng thức thứ nhất là @thm:mci-joint-convexity. Bất đẳng thức thứ hai là @eq:mci-variational với $A = \mathbb{E} Y$, vì $\mathbb{E} T$ là một trong các ma trận được xét khi lấy giá trị lớn nhất. Một ma trận $Y$ nhận hai giá trị cho tính lõm.
:::

@fig:mci-lieb vẽ $f$ trên một đoạn thẳng gồm các ma trận.

::: figure fig:mci-lieb {fig=p8-mci-lieb width=0.85}
Hàm $f$ của @thm:mci-lieb trên đoạn thẳng $(1 - s) A_0 + s A_1$, nét liền, và dây cung của nó, nét đứt. Ở đây $A_0 = \operatorname{diag}(4, \frac1{10})$, $A_1 = \operatorname{diag}(\frac1{10}, 4)$, và $H$ có các hàng $(0, 1)$ và $(1, 0)$. Trục tung bắt đầu từ $4$.
:::

::: theorem thm:mci-master (Bất đẳng thức chính) {lean="none: dựa trên định lý Lieb về tính lõm"}
Cho $X_1, \ldots, X_N$ là các ma trận ngẫu nhiên đối xứng $n \times n$ độc lập sao cho các phần tử của mỗi $e^{X_i}$ đều khả tích. Khi đó
$$ \mathbb{E} \operatorname{tr} \exp\Big( \sum_{i=1}^N X_i \Big) \le \operatorname{tr} \exp\Big( \sum_{i=1}^N \log \mathbb{E} e^{X_i} \Big) . $$ {#eq:mci-master}
:::

::: proof
Đặt $L_i = \log \mathbb{E} e^{X_i}$ và $H_k = \sum_{i < k} X_i + \sum_{i > k} L_i$. Các ma trận $H_k$ và $X_k$ độc lập. Lấy kỳ vọng theo $X_k$ trước, với một giá trị cố định của $H_k$. Định lý Tonelli cho phép làm như vậy. Khi đó @eq:mci-lieb với $H = H_k$ và $Y = e^{X_k}$ cho
$$ \mathbb{E} \operatorname{tr} e^{H_k + X_k} \le \mathbb{E} \operatorname{tr} e^{H_k + L_k} . $$
Với $k = N$, vế trái là vế trái của @eq:mci-master. Vì $H_k + L_k = H_{k-1} + X_{k-1}$, ta tiếp tục với $k - 1$. Sau bước $k = 1$, không còn ma trận ngẫu nhiên nào.
:::

Ở đây các số hạng không cần bị chặn, và các phần tử trong cùng một $X_i$ có thể phụ thuộc lẫn nhau một cách tùy ý. Kết hợp với @prop:mci-laplace, định lý này cho cận sau, với mọi $\lambda > 0$ mà các $e^{\lambda X_i}$ đều khả tích:
$$ \mathbb{P}\Big( \lambda_{\max}\Big( \sum_i X_i \Big) \ge t \Big) \le e^{-\lambda t} \operatorname{tr} \exp\Big( \sum_i \log \mathbb{E} e^{\lambda X_i} \Big) . $$ {#eq:mci-master-tail}

::: check chk:mci-lieb
1. Hãy tính $D(A \Vert B)$ với $n = 1$, và kiểm tra @eq:mci-variational trong trường hợp này.
2. Hàm $f$ trong @thm:mci-lieb là gì khi $H = 0$?
3. Hàm $A \mapsto \operatorname{tr} e^{H + A}$ có lõm trên tập các ma trận đối xứng không? Hãy lấy $n = 1$.
:::
