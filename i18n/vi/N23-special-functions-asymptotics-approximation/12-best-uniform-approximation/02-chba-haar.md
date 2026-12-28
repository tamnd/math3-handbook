---
title: "Không gian Haar và tính duy nhất"
source: content/N23-special-functions-asymptotics-approximation/12-best-uniform-approximation/02-chba-haar.md
source_hash: "86967adf"
translator: agent
reviewed_by: ""
---

## Sự tồn tại, và nhiều xấp xỉ tốt nhất

Cho $V$ là một không gian con tuyến tính hữu hạn chiều của $C(K)$, và cho $f \in C(K)$. Một [[best-uniform-approximation|xấp xỉ tốt nhất]] của $f$ trong $V$ là một $p \in V$ với $\lVert f - p \rVert = \operatorname{dist}(f, V)$.

::: proposition prop:chba-existence (Sự tồn tại) {lean="none: Mathlib có khoảng cách đến một tập dưới tên Metric.infDist và có tính compact của các hình cầu đóng trong không gian hữu hạn chiều; mệnh đề này sẽ có cùng với tệp Lean của tập này"}
Mỗi $f \in C(K)$ có một xấp xỉ tốt nhất trong $V$.
:::

::: proof
Hình cầu $B = \{ v \in V : \lVert v \rVert \le 2 \lVert f \rVert \}$ đóng và bị chặn trong $V$, nên nó compact (@cor:nsp-finite-dim). Hàm liên tục $v \mapsto \lVert f - v \rVert$ có một giá trị nhỏ nhất trên $B$ (@thm:mcont-extreme-value). Nếu $v \in V$ không thuộc $B$, thì $\lVert f - v \rVert \ge \lVert v \rVert - \lVert f \rVert > \lVert f \rVert = \lVert f - 0 \rVert$, nên $v$ kém hơn phần tử $0 \in B$.
:::

::: example ex:chba-many (Các bội của $x$)
Cho $K = [0, 1]$, $V = \{ \lambda x : \lambda \in \mathbb{R} \}$ và $f = 1$. Tại $x = 0$, mỗi hàm của $V$ đều bằng 0, nên $\lVert 1 - \lambda x \rVert \ge 1$ với mọi $\lambda$. Với $0 \le \lambda \le 2$ ta có $|1 - \lambda x| \le 1$ trên $[0, 1]$. Vậy khoảng cách là 1, và mọi hàm $\lambda x$ với $0 \le \lambda \le 2$ đều là xấp xỉ tốt nhất. Phần bên trái của @fig:chba-haar cho thấy bốn hàm như vậy.
:::

Không gian này có số chiều 1, và các hàm của nó đều có không điểm. Đó là nguyên nhân, như ta sẽ thấy. Một hằng số khác 0 không có không điểm nào, và hằng số tốt nhất là duy nhất: nó là trung bình cộng của giá trị lớn nhất và giá trị nhỏ nhất của $f$.

::: definition def:chba-haar-space (Không gian Haar) {lean="none: Mathlib không có không gian Haar các hàm; định nghĩa này sẽ có cùng với tệp Lean của tập này"}
Cho $V \subseteq C(K)$ là một không gian tuyến tính có số chiều $n \ge 1$, và giả sử $K$ có ít nhất $n$ điểm. Ta gọi $V$ là một **không gian Haar** nếu mỗi $v \in V$ với $v \ne 0$ có nhiều nhất $n - 1$ không điểm trong $K$.
:::

::: example ex:chba-haar-spaces (Ba không gian Haar)
1. Không gian $\mathcal{P}_{n-1}$ trên một đoạn $[a, b]$, hoặc trên một tập compact $K \subseteq \mathbb{R}$ có ít nhất $n$ điểm. Một đa thức khác 0 bậc nhiều nhất là $n - 1$ có nhiều nhất $n - 1$ không điểm.
2. Các [[trigonometric-polynomial|đa thức lượng giác]] thực bậc nhiều nhất là $m$ trên đường tròn, tức là với $\theta$ lấy theo môđun $2\pi$. Số chiều là $2m + 1$, và @exr:chba-trigonometric chỉ ra rằng có nhiều nhất $2m$ không điểm.
3. Các tổng $\sum_{i=1}^n a_i e^{\lambda_i x}$ trên $[a, b]$ với các số thực cố định khác nhau $\lambda_1, \dots, \lambda_n$ (@exr:chba-exponentials).
:::

Không gian Haar là không gian mà trong đó phép nội suy luôn thực hiện được.

::: lemma lem:chba-interpolation (Nội suy) {lean="none: Mathlib có phép nội suy Lagrange cho các đa thức dưới tên Lagrange.interpolate, nhưng không có cho các không gian Haar"}
Cho $V$ là một không gian Haar có số chiều $n$ trên $K$. Cho $x_1, \dots, x_k$ là $k \le n$ điểm khác nhau của $K$, và cho $y_1, \dots, y_k$ là các số thực. Khi đó có một $v \in V$ sao cho $v(x_i) = y_i$ với mọi $i$. Khi $k = n$ có đúng một hàm như vậy.
:::

::: proof
Thêm các điểm để có $k = n$. Ánh xạ tuyến tính $V \to \mathbb{R}^n$, $v \mapsto (v(x_1), \dots, v(x_n))$, là đơn ánh, vì một hàm trong hạt nhân của nó có $n$ không điểm. Hai không gian có cùng số chiều, nên ánh xạ là song ánh.
:::

## Định lý Haar

Ta cần thêm một công cụ. Nếu một hàm $v$ có cùng dấu với sai số ở mọi nơi mà sai số đạt cực trị, thì khi trừ đi một bội nhỏ của $v$, sai số nhỏ đi.

::: lemma lem:chba-descent (Một bước đi xuống) {lean="none: Mathlib có định lý về giá trị lớn nhất dưới tên IsCompact.exists_isMaxOn; bổ đề này sẽ có cùng với tệp Lean của tập này"}
Cho $e \in C(K)$ với $\lVert e \rVert = d > 0$, và đặt $E = \{ x \in K : |e(x)| = d \}$. Nếu $v \in C(K)$ và $e(x) v(x) > 0$ với mọi $x \in E$, thì $\lVert e - tv \rVert < d$ với mọi $t > 0$ đủ nhỏ.
:::

::: proof
Tập $E$ compact và khác rỗng, nên $e v \ge 2\eta$ trên $E$ với một $\eta > 0$ nào đó. Tập $K' = \{ x \in K : e(x) v(x) \le \eta \}$ compact và không giao với $E$. Nếu $K'$ khác rỗng, gọi $d'$ là giá trị lớn nhất của $|e|$ trên $K'$. Khi đó $d' < d$, và với $0 < t < (d - d')/(\lVert v \rVert + 1)$ ta có $|e - tv| \le d' + t \lVert v \rVert < d$ trên $K'$. Với $x \notin K'$ và $0 < t < \eta/\lVert v \rVert^2$,
$$ (e - tv)^2 = e^2 - 2t \, ev + t^2 v^2 \le d^2 - 2t\eta + t^2 \lVert v \rVert^2 < d^2 . $$
Vậy $|e - tv| < d$ tại mỗi điểm của $K$, và giá trị lớn nhất nhỏ hơn $d$.
:::

::: theorem thm:chba-haar (Haar) {lean="none: Mathlib không có định lý nào về tính duy nhất của xấp xỉ đều tốt nhất; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $V \subseteq C(K)$ là một không gian tuyến tính có số chiều $n \ge 1$, và giả sử $K$ có ít nhất $n$ điểm. Khi đó $V$ là một không gian Haar khi và chỉ khi mọi $f \in C(K)$ đều có đúng một xấp xỉ tốt nhất trong $V$.
:::

*Kế hoạch chứng minh.* Nếu một không gian Haar có hai xấp xỉ tốt nhất $p$ và $q$, thì trung bình cộng của chúng cũng là xấp xỉ tốt nhất, và ta sẽ có $p = q$ ở những điểm mà sai số của trung bình cộng này đạt cực trị. Nhờ phép nội suy, có ít nhất $n + 1$ điểm như vậy, tức là quá nhiều không điểm đối với $p - q$. Theo chiều ngược lại, một hàm $v$ có $n$ không điểm cho một hệ thức tuyến tính giữa các giá trị của các hàm của $V$ tại các không điểm này. Ta dựng một hàm $f$ sao cho hệ thức ấy giữ $f$ ở khoảng cách 1 đến $V$, đồng thời còn đủ chỗ để thêm các bội nhỏ của $v$.

::: proof
*Không gian Haar cho tính duy nhất.* Cho $p$ và $q$ là các xấp xỉ tốt nhất của $f$, và đặt $d = \operatorname{dist}(f, V)$. Nếu $d = 0$ thì $p = f = q$. Xét $d > 0$, và đặt $m = \frac12 (p + q)$ và $e = f - m$. Khi đó $|e| \le \frac12 |f - p| + \frac12 |f - q| \le d$, nên $m$ là một xấp xỉ tốt nhất. Đặt $E = \{ |e| = d \}$. Với $x \in E$, hai bất đẳng thức trở thành đẳng thức. Vậy $f(x) - p(x)$ và $f(x) - q(x)$ có cùng giá trị tuyệt đối $d$ và cùng dấu, nên $p(x) = q(x)$.

Tập $E$ có ít nhất $n + 1$ điểm. Giả sử tập này chỉ có $k \le n$ điểm. Theo @lem:chba-interpolation có một $v \in V$ với $v = e$ trên $E$. Khi đó $ev = d^2 > 0$ trên $E$, và theo @lem:chba-descent có một hàm $m + tv \in V$ gần $f$ hơn $m$. Đây là một mâu thuẫn.

Vậy $p - q$ có ít nhất $n + 1$ không điểm, và $p = q$.

*Không có điều kiện Haar thì tính duy nhất không còn đúng.* Giả sử một $v \in V$ nào đó với $v \ne 0$ có $n$ không điểm khác nhau $x_1, \dots, x_n$, và lấy $\lVert v \rVert = 1$. Cả $n$ ánh xạ tuyến tính $u \mapsto u(x_i)$ trên $V$ đều bằng 0 tại $v \ne 0$, nên chúng không sinh ra không gian đối ngẫu của $V$, không gian này có số chiều $n$. Vì vậy các ánh xạ này phụ thuộc tuyến tính: có các số thực $c_1, \dots, c_n$, không phải tất cả bằng 0, với
$$ \sum_{i=1}^n c_i \, u(x_i) = 0 \qquad \text{với mọi } u \in V . $$ {#eq:chba-dependence}
Chọn $g \in C(K)$ với $\lVert g \rVert \le 1$ và $g(x_i) = \operatorname{sgn} c_i$ với mọi $i$. Chẳng hạn, gọi $\delta$ là khoảng cách nhỏ nhất giữa hai trong các điểm $x_i$, hoặc đặt $\delta = 1$ khi $n = 1$. Với mêtric $\rho$ của $K$, lấy $g(x) = \sum_i \operatorname{sgn}(c_i) \max\big( 0, 1 - 2\rho(x, x_i)/\delta \big)$. Tại mỗi $x$ có nhiều nhất một số hạng khác 0. Bây giờ đặt
$$ f = g \, (1 - |v|) , \qquad \text{nên} \quad f(x_i) = \operatorname{sgn} c_i . $$

Khoảng cách từ $f$ đến $V$ ít nhất là 1. Thật vậy, nếu $\lVert f - u \rVert < 1$ với một $u \in V$, thì $|\operatorname{sgn} c_i - u(x_i)| < 1$, nên $c_i u(x_i) > 0$ với mỗi $i$ có $c_i \ne 0$. Điều này mâu thuẫn với @eq:chba-dependence. Mặt khác, với $-1 \le \lambda \le 1$,
$$ |f - \lambda v| \le |g| \, (1 - |v|) + |\lambda| \, |v| \le 1 - |v| + |v| = 1 . $$
Vậy mọi hàm $\lambda v$ với $|\lambda| \le 1$ đều là xấp xỉ tốt nhất của $f$.
:::

::: figure fig:chba-haar {fig=n23-chba-haar width=1}
Hai không gian có nhiều hơn một xấp xỉ tốt nhất. (a) Hàm 1 (nét liền) và các bội $\lambda x$ với $\lambda = 0.5, 1, 1.5, 2$ (nét đứt). Mỗi bội có sai số 1 tại $x = 0$ và không có sai số nào lớn hơn. (b) Hàm $f = \sin \pi x \, (1 - |\cos \pi x|)$ (nét liền) và các xấp xỉ tốt nhất $\pm \cos \pi x$ của nó trong không gian sinh bởi 1 và $\cos \pi x$ (nét đứt). Các sai số tại các điểm được đánh dấu $\pm\frac12$ là $\pm 1$ đối với mỗi hàm của không gian này nằm giữa hai xấp xỉ đó.
:::

::: example ex:chba-cosine (Một không gian có số chiều 2)
Cho $K = [-1, 1]$ và cho $V$ là không gian sinh bởi $1$ và $\cos \pi x$. Hàm $v = \cos \pi x$ có hai không điểm $\pm \frac12$, nên $V$ không phải là không gian Haar. Mỗi $u \in V$ là hàm chẵn, nên @eq:chba-dependence là $u(\frac12) - u(-\frac12) = 0$. Với $g = \sin \pi x$, chứng minh cho $f = \sin \pi x \, (1 - |\cos \pi x|)$. Mọi hàm $\lambda \cos \pi x$ với $|\lambda| \le 1$ đều là xấp xỉ tốt nhất của $f$, với khoảng cách 1. Phần bên phải của @fig:chba-haar cho thấy hai hàm trong số đó.
:::

::: pitfall pit:chba-one-function (Một hàm là chưa đủ)
Định lý Haar nói về mọi $f \in C(K)$. Một không gian không phải là không gian Haar vẫn có thể có đúng một xấp xỉ tốt nhất đối với nhiều hàm $f$. Trong @ex:chba-many hãy lấy $f(x) = x^2$. Khi đó $|x^2 - \lambda x|$ có giá trị $\frac{\lambda^2}{4}$ tại $\frac\lambda2$ và giá trị $1 - \lambda$ tại 1, và đúng một $\lambda$, là $2(\sqrt2 - 1)$, làm cho số lớn hơn trong hai giá trị này nhỏ nhất có thể.
:::

## Các không gian Haar có ở đâu

Ba ví dụ này đều xét trên một đoạn hoặc một đường tròn. Đó không phải là điều ngẫu nhiên. Nếu $n \ge 2$ và $C(K)$ có một không gian Haar có số chiều $n$, thì $K$ đồng phôi với một tập con của một đường tròn. Nếu $n$ chẵn, tập con này không phải là cả đường tròn. Mairhuber chứng minh điều này cho các tập con compact của $\mathbb{R}^m$ [@mairhuber1956], và Curtis cho mọi không gian Hausdorff compact [@curtis1959, Mục 6]. Ta phát biểu định lý và không dùng đến nó. Vậy trên một hình vuông hay trên một đĩa không có không gian Haar nào có số chiều 2 trở lên, và xấp xỉ tốt nhất bằng các đa thức hai biến không duy nhất đối với một số hàm $f$. @exr:chba-disc chứng minh điều này cho đĩa và số chiều 2.

Vì vậy từ đây trở đi, khi ta nói về các dấu xen kẽ thì $K$ là một đoạn $[a, b]$ hoặc một đường tròn.

::: check chk:chba-haar
1. Không gian sinh bởi $x$ và $x^2$ có phải là không gian Haar trên $[0, 1]$ không? Và trên $[1, 2]$ thì sao?
2. Giả sử $K$ có đúng $n$ điểm. Những không gian con nào của $C(K)$ có số chiều $n$ là không gian Haar, và khoảng cách từ $f$ đến chúng là bao nhiêu?
3. Chứng minh tính duy nhất dùng việc $V$ là một không gian tuyến tính ở chỗ nào?
:::
