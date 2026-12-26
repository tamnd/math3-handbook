---
title: Chuỗi lũy thừa và bán kính hội tụ
source: content/N1-calculus/15-power-series/01-ps-radius.md
source_hash: "65720cd1"
translator: agent
reviewed_by: ""
---

Ba chuỗi sau cho thấy các kiểu hành vi có thể xảy ra. Chuỗi hình học $\sum x^n$ hội tụ khi và chỉ khi $|x| < 1$. Chuỗi $\sum x^n/n!$ hội tụ với mọi $x$, theo tiêu chuẩn tỉ số: tỉ số của hai số hạng là $|x|/(n + 1) \to 0$. Chuỗi $\sum n!\, x^n$ chỉ hội tụ tại $x = 0$: với $x \ne 0$, tỉ số là $(n + 1)|x| \to \infty$. Mỗi tập hội tụ là một khoảng đối xứng qua 0, không kể các đầu mút của nó, và mục này chứng minh rằng điều đó luôn đúng.

::: definition def:power-series (Chuỗi lũy thừa)
Cho $c_0, c_1, c_2, \dots$ là các số thực và $a \in \mathbb{R}$. **Chuỗi lũy thừa** với các hệ số $c_n$ và tâm $a$ là chuỗi
$$ \sum_{n=0}^\infty c_n (x - a)^n = c_0 + c_1 (x - a) + c_2 (x - a)^2 + \cdots , $$
với $x \in \mathbb{R}$, trong đó $(x - a)^0 = 1$ cả tại $x = a$. Tổng $f(x)$ của nó được xác định tại mỗi $x$ mà chuỗi hội tụ.
:::

::: lean def:power-series
:::

Một chuỗi lũy thừa hội tụ tại tâm của nó, với tổng $c_0$. Phép thế $y = x - a$ đưa tâm về 0, nên ta phát biểu các định lý với $a = 0$. Một đa thức là một chuỗi lũy thừa chỉ có hữu hạn hệ số $\ne 0$.

::: example ex:ps-series-examples (Các chuỗi lũy thừa)
1. Chuỗi hình học $\sum_{n=0}^\infty x^n$ có $c_n = 1$, và tổng của nó là $1/(1 - x)$ với $|x| < 1$.
2. Chuỗi $\sum_{n=0}^\infty (-1)^n x^{2n}$ của @fig:ps-opening có $c_{2n} = (-1)^n$ và $c_{2n+1} = 0$.
3. Chuỗi $\sum_{n=0}^\infty (x - 2)^n / 3^n$ có tâm 2. Đây là chuỗi hình học theo $(x - 2)/3$, nên nó hội tụ khi và chỉ khi $|x - 2| < 3$, tức là trên $(-1, 5)$.
:::

Chuỗi hàm $\sum_{n=1}^\infty 1/(1 + x^2)^n$ không phải là một chuỗi lũy thừa. Nó là chuỗi hình học theo $1/(1 + x^2)$, nên nó hội tụ khi và chỉ khi $x \ne 0$, và tập này không phải là một khoảng. Bổ đề tiếp theo cho thấy điều này không thể xảy ra với một chuỗi lũy thừa.

::: lemma lem:ps-domination (Hội tụ tại một điểm)
Nếu $\sum c_n x_0^n$ hội tụ thì $\sum c_n x^n$ hội tụ tuyệt đối với mọi $x$ mà $|x| < |x_0|$.
:::

::: proof
Các số hạng $c_n x_0^n$ dần tới 0 theo @prop:ser-terms-to-zero, nên chúng bị chặn: $|c_n x_0^n| \le B$ với mọi $n$. Cho $|x| < |x_0|$ và đặt $q = |x|/|x_0| < 1$. Khi đó
$$ |c_n x^n| = |c_n x_0^n| \, q^n \le B q^n . $$
Chuỗi hình học $\sum B q^n$ hội tụ, và $\sum |c_n x^n|$ hội tụ theo @thm:comparison-test.
:::

::: lean lem:ps-domination
:::

Vậy hội tụ tại một điểm kéo theo hội tụ tại mọi điểm gần 0 hơn, và biên giới là một số duy nhất.

::: definition def:radius-of-convergence (Bán kính hội tụ)
**Bán kính hội tụ** của $\sum c_n x^n$ là
$$ R = \sup \Bigl\{ |x| : \sum c_n x^n \text{ hội tụ} \Bigr\} , $$
với $R = \infty$ khi tập này không bị chặn trên. Tập này không bao giờ rỗng, vì nó chứa 0, nên $0 \le R \le \infty$.
:::

::: lean def:radius-of-convergence
:::

::: proposition prop:ps-radius (Bên trong và bên ngoài bán kính)
Cho $R$ là bán kính hội tụ của $\sum c_n x^n$. Chuỗi hội tụ tuyệt đối khi $|x| < R$, và phân kỳ khi $|x| > R$.
:::

::: proof
Cho $|x| < R$. Theo @prop:reals-sup-approx, hoặc vì tập đó không bị chặn khi $R = \infty$, tồn tại một điểm hội tụ $x_0$ với $|x_0| > |x|$. Theo @lem:ps-domination, chuỗi hội tụ tuyệt đối tại $x$. Cho $|x| > R$. Nếu chuỗi hội tụ tại $x$ thì $|x|$ thuộc tập trong định nghĩa, và $|x| \le R$. Vậy chuỗi phân kỳ.
:::

::: lean prop:ps-radius
:::

Mệnh đề không nói gì về hai điểm $x = \pm R$. Do đó tập hội tụ là một trong các khoảng $(-R, R)$, $[-R, R)$, $(-R, R]$ và $[-R, R]$ khi $0 < R < \infty$. Tập này là **khoảng hội tụ**. Với $R = 0$ nó là $\{0\}$, và với $R = \infty$ nó là $\mathbb{R}$. Cả bốn trường hợp đều xảy ra, ngay cả với $R = 1$, như @fig:ps-radius cho thấy.

::: figure fig:ps-radius {fig=n1-radius width=1}
Khoảng hội tụ của bốn chuỗi lũy thừa có bán kính 1. Bên trong $(-1, 1)$, mỗi chuỗi hội tụ tuyệt đối, và bên ngoài $[-1, 1]$, mỗi chuỗi phân kỳ. Tại các đầu mút, cả bốn trường hợp xảy ra: một điểm tô đặc chỉ sự hội tụ, một điểm rỗng chỉ sự phân kỳ.
:::

::: example ex:ps-ends (Bốn trường hợp tại các đầu mút)
Mỗi chuỗi dưới đây có $R = 1$, theo @prop:ps-ratio-radius ở dưới.

1. $\sum x^n$: tại $x = \pm 1$, các số hạng không dần tới 0. Khoảng hội tụ là $(-1, 1)$.
2. $\sum x^n/n$: tại $x = 1$, đây là chuỗi điều hòa, phân kỳ (@prop:harmonic-diverges). Tại $x = -1$, nó hội tụ theo @thm:alternating-series-test. Khoảng hội tụ là $[-1, 1)$.
3. $\sum (-1)^{n+1} x^n/n$: cùng chuỗi đó với $-x$ thay cho $x$. Khoảng hội tụ là $(-1, 1]$.
4. $\sum x^n/n^2$: tại $x = \pm 1$, chuỗi các giá trị tuyệt đối là $\sum 1/n^2$, hội tụ theo @prop:p-series. Khoảng hội tụ là $[-1, 1]$.
:::

Tiêu chuẩn tỉ số cho bán kính trong phần lớn các ví dụ.

::: proposition prop:ps-ratio-radius (Công thức tỉ số)
Cho $c_n \ne 0$ với mọi $n$, và giả sử $|c_{n+1}|/|c_n| \to L$, trong đó $L$ là một số $\ge 0$ hoặc $\infty$. Khi đó $R = 1/L$, với $1/0 = \infty$ và $1/\infty = 0$.
:::

::: proof
Với $x \ne 0$, đặt $a_n = |c_n x^n| > 0$. Khi đó $a_{n+1}/a_n \to L|x|$. Nếu $L|x| < 1$ thì $\sum a_n$ hội tụ theo @thm:ratio-test. Nếu $L|x| > 1$ thì $a_{n+1} > a_n$ kể từ một chỉ số nào đó, nên các số hạng không dần tới 0, và chuỗi phân kỳ theo @prop:ser-terms-to-zero. Vậy $R = 1/L$.
:::

::: lean prop:ps-ratio-radius
:::

Công thức tỉ số không dùng được khi có vô hạn hệ số bằng 0, như trong $\sum (-1)^n x^{2n}$. Tiêu chuẩn căn với giới hạn trên của Chương 3 thì luôn dùng được, với $\limsup b_n = \infty$ khi $(b_n)$ không bị chặn trên.

::: theorem thm:cauchy-hadamard (Công thức Cauchy-Hadamard)
Đặt $\rho = \limsup_{n \to \infty} \sqrt[n]{|c_n|}$, một số $\ge 0$ hoặc $\infty$. Bán kính hội tụ của $\sum c_n x^n$ là
$$ R = \frac{1}{\rho} , \qquad\text{với } \frac10 = \infty \text{ và } \frac{1}{\infty} = 0 . $$ {#eq:ps-cauchy-hadamard}
:::

::: proof
Cố định $x \ne 0$ và đặt $b_n = \sqrt[n]{|c_n x^n|} = |x| \sqrt[n]{|c_n|}$. Nhân một dãy với hằng số $|x| > 0$ thì giới hạn trên của nó được nhân với $|x|$, nên $\limsup b_n = \rho |x|$, kể cả khi cả hai bằng $\infty$.

Giả sử $\rho |x| < 1$, và chọn $q$ với $\rho |x| < q < 1$. Theo điều kiện 1 của @prop:limsup-characterization, tồn tại $N$ sao cho $b_n < q$ với $n \ge N$, tức là $|c_n x^n| < q^n$. Chuỗi $\sum |c_n x^n|$ hội tụ khi so sánh với $\sum q^n$ (@thm:comparison-test).

Giả sử $\rho |x| > 1$. Nếu $\rho < \infty$, điều kiện 2 của @prop:limsup-characterization với $\varepsilon = \rho |x| - 1$ cho $b_n > 1$ với vô hạn $n$. Nếu $\rho = \infty$, dãy $(b_n)$ không bị chặn trên, và một lần nữa $b_n > 1$ với vô hạn $n$. Với các $n$ này, $|c_n x^n| > 1$, nên các số hạng không dần tới 0, và chuỗi phân kỳ theo @prop:ser-terms-to-zero.

Vậy chuỗi hội tụ khi $|x| < 1/\rho$ và phân kỳ khi $|x| > 1/\rho$. Theo @def:radius-of-convergence, $R = 1/\rho$.
:::

::: lean thm:cauchy-hadamard
:::

Khi các tỉ số có giới hạn $L$ với $0 < L < \infty$, các căn $\sqrt[n]{|c_n|}$ cũng dần tới $L$ (@exr:ser-root-stronger), nên hai công thức cho cùng kết quả.

::: example ex:ps-gap-series (Một chuỗi có lỗ hổng)
Tìm bán kính hội tụ của $\sum_{n=0}^\infty 2^n x^{2n} = 1 + 2x^2 + 4x^4 + \cdots$.

Các hệ số là $c_{2n} = 2^n$ và $c_{2n+1} = 0$, nên công thức tỉ số không áp dụng được. Các căn là $\sqrt[2n]{2^n} = \sqrt 2$ ở các vị trí chẵn và 0 ở các vị trí lẻ. Giới hạn trên của chúng là $\rho = \sqrt 2$, nên $R = 1/\sqrt 2 \approx 0.7071$ theo @thm:cauchy-hadamard. Để kiểm tra lại: chuỗi là chuỗi hình học theo $2x^2$, và nó phân kỳ tại cả hai đầu mút.
:::

::: pitfall pit:ps-ends
Bán kính không cho biết gì về các đầu mút. Tiêu chuẩn tỉ số tại $x = R$ cho tỉ số 1 và không quyết định được, nên hãy dùng các tiêu chuẩn của Chương 4, như trong @ex:ps-ends. Lỗi thứ hai là về tâm: với $\sum c_n (x - a)^n$, các đầu mút là $a - R$ và $a + R$.
:::

::: check chk:ps-radius
1. Tìm bán kính hội tụ của $\sum_{n=0}^\infty n^2 x^n / 3^n$.
2. Tìm khoảng hội tụ của $\sum_{n=1}^\infty (x - 2)^n / (n \, 2^n)$.
3. Một chuỗi lũy thừa $\sum c_n x^n$ có thể hội tụ tại $x = 3$ và phân kỳ tại $x = -2$ không?
:::
