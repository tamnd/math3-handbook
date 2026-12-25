---
title: Hàm hữu tỉ và hàm phân hình
source: content/D2-combinatorics/11-coefficient-asymptotics/03-acf-poles.md
source_hash: "0cde4bcf"
translator: agent
reviewed_by: ""
---

Tốc độ tăng là phần đầu tiên của @eq:acf-shape. Với một hàm hữu tỉ, phân tích thành phân thức đơn giản của D1 cho toàn bộ công thức, và cùng ý tưởng đó dùng được cho một hàm mà các điểm kỳ dị gần nhất là những điểm nơi một mẫu số bằng không.

::: definition def:acf-dominant-singularity (Điểm kỳ dị trội)
Cho $A(z) = \sum a_n z^n$ có bán kính hội tụ $R$ với $0 < R < \infty$. Một **điểm kỳ dị trội** của $A$ là một điểm $\zeta$ với $\lvert \zeta \rvert = R$ sao cho $A$ không thể mở rộng thành một hàm giải tích trên bất kỳ đĩa nào quanh $\zeta$.
:::

::: lean def:acf-dominant-singularity
:::

Với một hàm hữu tỉ $P/Q$ ở dạng tối giản, các điểm kỳ dị là các nghiệm của $Q$, là các [cực điểm]{.idx} của $A$, và các điểm kỳ dị trội là các nghiệm có giá trị tuyệt đối nhỏ nhất. Với một chuỗi có các hệ số không âm, chính $R$ là một điểm kỳ dị trội theo @thm:acf-pringsheim.

## Hàm hữu tỉ

::: theorem thm:acf-rational-asymptotics (Hàm hữu tỉ) {lean="none: needs partial fractions over `ℂ`"}
Cho $A(x) = P(x)/Q(x)$ với $P$ và $Q$ không có nghiệm chung và $Q(0) \ne 0$. Cho $\rho$ là một nghiệm của $Q$ có giá trị tuyệt đối nhỏ nhất, với bội $m$, và giả sử mỗi nghiệm khác của $Q$ có giá trị tuyệt đối $\lvert \rho \rvert$ đều có bội nhỏ hơn $m$. Viết $Q(x) = (1 - x/\rho)^m Q_1(x)$. Khi đó
$$ a_n = \frac{P(\rho)}{Q_1(\rho) \, (m - 1)!} \, n^{m-1} \rho^{-n} \bigl( 1 + O(1/n) \bigr) . $$ {#eq:acf-rational}
Với một nghiệm đơn, $m = 1$, hằng số là $P(\rho)/Q_1(\rho) = -P(\rho)/\bigl(\rho \, Q'(\rho)\bigr)$.
:::

::: proof
Theo phân tích thành phân thức đơn giản (@rem:gf-partial-fractions),
$$ A(x) = E(x) + \sum_{\zeta} \sum_{k=1}^{m_\zeta} \frac{c_{\zeta, k}}{(1 - x/\zeta)^k} , $$
trong đó $E$ là một đa thức và $\zeta$ chạy trên các nghiệm của $Q$ với bội $m_\zeta$ của chúng. Theo @eq:gf-negative-powers, hệ số của $x^n$ trong $(1 - x/\zeta)^{-k}$ là $\binom{n + k - 1}{k - 1} \zeta^{-n}$, một đa thức theo $n$ bậc $k - 1$ với hệ số cao nhất $1/(k - 1)!$, nhân với $\zeta^{-n}$. Vậy số hạng với $\zeta = \rho$ và $k = m$ là $c_{\rho, m} \, n^{m-1} \rho^{-n} / (m - 1)! \cdot (1 + O(1/n))$. Mỗi số hạng khác là $O(n^{m-2} \lvert \rho \rvert^{-n})$ hoặc nhỏ hơn: nó có bậc theo $n$ nhỏ hơn, hoặc một nghiệm $\zeta$ với $\lvert \zeta \rvert > \lvert \rho \rvert$, và khi đó $\lvert \zeta \rvert^{-n} n^{k} = O(\lvert \rho \rvert^{-n} / n)$. Để tìm $c_{\rho, m}$, nhân phân tích thành phân thức đơn giản với $(1 - x/\rho)^m$ và cho $x \to \rho$. Mọi số hạng dần tới 0 trừ $c_{\rho, m}$, và ở vế trái $(1 - x/\rho)^m A(x) = P(x)/Q_1(x) \to P(\rho)/Q_1(\rho)$. Với $m = 1$, đạo hàm của $Q = (1 - x/\rho) Q_1$ tại $\rho$ là $Q'(\rho) = -Q_1(\rho)/\rho$.
:::

@fig:acf-poles cho thấy các nghiệm của ba mẫu số. Ở mẫu số thứ nhất, $x/(1 - x - x^2)$, các nghiệm là $1/\varphi \approx 0.618$ và $-\varphi$. Với $\rho = 1/\varphi$, $P(\rho) = \rho$ và $Q'(\rho) = -1 - 2\rho = -\sqrt5$, nên hằng số là $1/\sqrt5$ và $F_n = \varphi^n/\sqrt5 + O(\varphi^{-n})$. Sai số nhỏ tới mức $F_n$ là số nguyên gần $\varphi^n / \sqrt5$ nhất với mọi $n \ge 0$.

::: figure fig:acf-poles {fig=d2-acf-poles width=1.0}
Các nghiệm của ba mẫu số trong mặt phẳng phức, với đường tròn đơn vị vẽ nét đứt. Vòng tròn tô màu đánh dấu nghiệm cho tốc độ tăng. Bên trái: $1 - x - x^2$, với một nghiệm trội tại $1/\varphi$. Ở giữa: $(1 - x)(1 - x^2)(1 - x^3)$, với mọi nghiệm trên đường tròn đơn vị, và nghiệm bội ba tại 1 thắng nhờ bội của nó. Bên phải: $1 - 4x^2 + x^4$, với hai nghiệm trội $\pm 0.518$, và các hệ số bằng 0 khi $n$ lẻ.
:::

Ở khung giữa, các phân hoạch của $n$ thành các phần 1, 2 và 3 có hàm sinh $1/\bigl((1 - x)(1 - x^2)(1 - x^3)\bigr)$. Mọi cực điểm của nó nằm trên đường tròn đơn vị: $1$ với bội 3, $-1$ với bội 2, và hai căn bậc ba $e^{\pm 2\pi i/3}$ của 1. Nghiệm 1 có bội lớn nhất, nên nó thắng. Ở đây $Q_1(x) = (1 + x)(1 + x + x^2)$ có $Q_1(1) = 6$, và @eq:acf-rational cho $n^2/12$. Số đếm chính xác là số nguyên gần $(n + 3)^2/12$ nhất, và thừa số $1 + O(1/n)$ trong @eq:acf-rational là cần thiết.

Ở khung bên phải, mẫu số là một đa thức theo $x^2$. Nó là mẫu số của các cách lát domino một dải $3 \times n$ trong @eq:tfm-domino-3n. Hai nghiệm trội $\pm\rho$ của nó có cùng bội, và định lý không áp dụng được. Hai số hạng $c \rho^{-n}$ và $c' (-\rho)^{-n}$ triệt tiêu nhau khi $n$ lẻ và cộng lại khi $n$ chẵn. Tổng quát, nhiều điểm kỳ dị trội cho các thừa số tuần hoàn, và công cụ đúng là viết $A(x) = B(x^2)$, hoặc cộng các đóng góp của tất cả chúng.

## Hàm phân hình

Một hàm là [phân hình]{.idx} trên một đĩa khi nó giải tích ở đó trừ tại các điểm cô lập nơi nó có dạng $f(z)/(z - \zeta)^m$ với $f$ giải tích và $f(\zeta) \ne 0$. Một điểm như vậy là một cực điểm cấp $m$. Thương của các hàm giải tích là phân hình, với các cực điểm tại các không điểm của mẫu số. Định lý sau xử lý một cực điểm đơn, và chứng minh dùng hai sự kiện đã phát biểu trong mục Liên kết về bán kính.

::: theorem thm:acf-meromorphic (Một cực điểm đơn) {lean="none: needs Cauchy estimates for the remainder; long"}
Cho $A(z)$ giải tích trên đĩa $\lvert z \rvert < R'$ trừ tại một điểm $\rho$ với $0 < \lvert \rho \rvert < R'$, và giả sử $(1 - z/\rho) A(z)$ dần tới một số $c \ne 0$ khi $z \to \rho$. Khi đó với mỗi $r$ thỏa mãn $\lvert \rho \rvert < r < R'$,
$$ a_n = c \, \rho^{-n} + O(r^{-n}) . $$ {#eq:acf-meromorphic}
:::

::: proof
Hàm $B(z) = A(z) - c/(1 - z/\rho)$ giải tích trên đĩa $\lvert z \rvert < R'$ có thể trừ tại $\rho$. Gần $\rho$ nó bằng $\bigl((1 - z/\rho) A(z) - c\bigr) / (1 - z/\rho)$, và tử số giải tích và bằng 0 tại $\rho$. Theo sự kiện 2, tử số là một chuỗi lũy thừa theo $z - \rho$ gần $\rho$, không có số hạng tự do. Vậy thương cũng là một chuỗi lũy thừa theo $z - \rho$, và $B$ mở rộng thành một hàm giải tích tại $\rho$. Theo sự kiện 2 của mục Liên kết về bán kính, chuỗi của $B$ có bán kính ít nhất là $R'$. Vậy các hệ số của nó có tốc độ tăng nhiều nhất là $1/R'$ theo @thm:acf-growth-radius, và chúng là $O(r^{-n})$ với mỗi $r < R'$. Các hệ số của $c/(1 - z/\rho)$ là $c \rho^{-n}$.
:::

Số hạng sai số nhỏ hơn số hạng chính theo cấp mũ. Cực điểm tiếp theo quyết định $R'$, và cùng với nó là độ lớn của sai số. Định lý mở rộng được cho nhiều cực điểm trên đường đi: mỗi cực điểm cấp $m$ thêm một số hạng giống @eq:acf-rational, và sai số đến từ điểm kỳ dị tiếp theo.

::: proposition prop:acf-surjections (Phân hoạch tập hợp có thứ tự) {lean="none: rests on thm:acf-meromorphic"}
Số $a_n$ các phân hoạch tập hợp có thứ tự của $[n]$ thỏa mãn
$$ \frac{a_n}{n!} = \frac{1}{2 (\log 2)^{n+1}} + O(r^{-n}) $$
với mỗi $r < \lvert \log 2 + 2\pi i \rvert \approx 6.3213$. Vậy $a_n \sim n! / \bigl( 2 (\log 2)^{n+1} \bigr)$.
:::

::: proof
Theo @eq:lbl-fubini, $\sum a_n z^n / n! = 1/(2 - e^z)$. Hàm $e^z$ giải tích ở mọi nơi, nên $A$ giải tích trừ những nơi $e^z = 2$, tức là tại $z_k = \log 2 + 2 \pi i k$ với các số nguyên $k$. Điểm gần nhất là $z_0 = \log 2 \approx 0.6931$, và các điểm tiếp theo là $z_{\pm 1}$, ở khoảng cách $R' = \sqrt{(\log 2)^2 + 4\pi^2} \approx 6.3213$. Gần $\log 2$, $2 - e^z = 2 - 2 e^{z - \log 2} = -2(z - \log 2) + O\bigl((z - \log 2)^2\bigr)$, nên
$$ (1 - z/\log 2) A(z) = \frac{-(z - \log 2)/\log 2}{2 - e^z} \to \frac{1}{2 \log 2} . $$
@thm:acf-meromorphic với $c = 1/(2 \log 2)$ cho công thức.
:::

@fig:acf-surjections cho thấy công thức tốt tới mức nào. Sai số tương đối của nó giảm khoảng $\log 2 / 6.32 \approx 0.11$ lần sau mỗi bước, như các cực điểm tiếp theo dự đoán. Tại $n = 10$ công thức lệch $5 \cdot 10^{-11}$ giá trị, và làm tròn nó cho đúng $a_n$ với mọi $n \le 16$.

::: figure fig:acf-surjections {fig=d2-acf-surjections width=0.9}
Sai số tương đối của $n!/\bigl(2 (\log 2)^{n+1}\bigr)$ khi xấp xỉ số các phân hoạch tập hợp có thứ tự của $[n]$, trên thang lôgarit, với $n$ từ 1 tới 20. Các điểm nằm trên một đường thẳng tô màu có hệ số góc khoảng $\log_{10} 0.1097 \approx -0.96$, mà cặp cực điểm $\log 2 \pm 2 \pi i$ dự đoán. Dấu của sai số theo mẫu $+, +, -, -$ với chu kỳ khoảng $4.3$, khi các đóng góp của hai cực điểm phức này xoay vòng.
:::

::: proposition prop:acf-derangements (Hoán vị không điểm bất động) {lean="none: thư viện này chỉ có giới hạn, chưa có số hạng sai số và số nguyên gần nhất"}
Số $D_n$ các [[derangement|hoán vị không điểm bất động]] của $[n]$ thỏa mãn $D_n / n! = e^{-1} + O(r^{-n})$ với mỗi $r > 1$, và $D_n$ là số nguyên gần $n!/e$ nhất với $n \ge 1$.
:::

::: proof
Theo @cor:lbl-derangements-egf, $\sum D_n z^n/n! = e^{-z}/(1 - z)$. Hàm này giải tích trừ tại $z = 1$, nơi $(1 - z) A(z) \to e^{-1}$. @thm:acf-meromorphic áp dụng được với mỗi $R' > 1$. Với khẳng định thứ hai, $D_n/n! = \sum_{k=0}^{n} (-1)^k / k!$, nên $\lvert D_n - n!/e \rvert = n! \, \bigl\lvert \sum_{k > n} (-1)^k / k! \bigr\rvert < n!/(n + 1)! = 1/(n + 1)$, vì các dấu luân phiên và các số hạng giảm dần. Với $n \ge 1$, số này không vượt quá $\tfrac12$.
:::

Các ví dụ này cho thấy nguyên lý thứ hai của chương. Vị trí của điểm kỳ dị trội cho $K$ trong @eq:acf-shape, và bản chất của nó cho thừa số $n^\beta$: một cực điểm đơn cho $n^0$, một cực điểm cấp $m$ cho $n^{m-1}$. @sec:acf-singularity chỉ ra rằng một căn bậc hai cho $n^{-3/2}$. Khi không có điểm kỳ dị nào, như với $e^z$, hai mục tiếp theo thay nó bằng một điểm yên ngựa.

::: check chk:acf-poles
1. Tìm dạng tiệm cận của các hệ số của $1/\bigl((1 - x)^2 (1 - 2x)\bigr)$ và của $1/(1 - 2x)^2$.
2. Các toàn ánh từ $[n]$ lên $[2]$ có $2^n - 2$ cái. Phần nào của @thm:acf-rational-asymptotics cho $2^n$, và phần nào cho $-2$?
3. Tìm các điểm kỳ dị trội của $1/(1 - x^3)$ và của $1/\bigl((1 - x^3)(1 - 2x)\bigr)$.
:::
