---
title: "Lời giải"
source: content/D14-computational-complexity/11-pcp-theorem/solutions.md
source_hash: "9ca5efa8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pcpg-opening
1. Cần $69$ lượt chọn, vì $0.99^{68} = 0.5049\ldots$ và $0.99^{69} = 0.4998\ldots$.
2. Số lượng tăng gấp một trăm lần, còn tỉ lệ vẫn như cũ.
3. Ít nhất là tỉ lệ $\frac1m$, vì có ít nhất một mệnh đề tuyển bị vi phạm.
:::

::: answer chk:pcpg-verifiers
1. Nhiều nhất là $3 \cdot 2^{10} = 3072$.
2. Nhiều nhất là $2^3 - 1 = 7$: một vị trí thứ nhất, hai vị trí thứ hai có thể có và bốn vị trí thứ ba có thể có.
3. Giá trị là $1$. Chứng minh mà $V$ chấp nhận với mọi kết quả tung đồng xu thỏa mãn mọi ràng buộc. Với một tính đầy đủ $c < 1$ nhỏ hơn, ta chỉ biết rằng $\mathrm{val}(I_x) \geq c$.
:::

::: answer chk:pcpg-constraint-graphs
1. Giá trị này là $\frac13$. Hai trong ba đỉnh nhận cùng một màu, và một cạnh bị vi phạm là đủ.
2. Chứng minh đếm các cạnh giữa một tập $S_a$ và phần bù của tập này. Tổng theo mọi chữ cái $a$ tính mỗi cạnh nhiều nhất hai lần, với mọi số lượng chữ cái.
3. Một phép gán tốt nhất có thể dùng một chữ cái mà một khuyên nào đó bác bỏ. Khi đó giá trị không thỏa mãn $0$ sẽ không giữ được là $0$, và phải tính lại thừa số mất mát trong Phần 3. Ngoài ra, @thm:pcpg-powering cũng cần những khuyên như vậy.
:::

::: answer chk:pcpg-powering
1. Ta có $n d^t = 10 \cdot 4^3 = 640$.
2. Các cặp $(J, k_0)$ là $(0, 0)$, $(1, 0)$, $(0, 1)$ và $(3, 3)$.
3. Trong mômen bậc hai. Tổng các lũy thừa của $\frac{\lambda}{d}$ nhiều nhất là $\frac{d}{d - \lambda}$, và cận này không phụ thuộc vào $t$. Với $\lambda = d$, tổng sẽ tăng như độ dài của cửa sổ.
:::

::: answer chk:pcpg-linearity
1. Có một hàm tuyến tính trùng với $f$ tại ít nhất ba phần tư số điểm.
2. Phép kiểm tra so sánh $1 + 1 = 0$ với $1$, nên $\delta = 1$. Hàm này khác với $0 \cdot x$ tại mọi điểm và khác với mỗi hàm tuyến tính còn lại tại một nửa số điểm. Vậy $\mathrm{dist}(f) = \frac12$.
3. Vị trí $x$ được cho trước, và $f$ có thể sai tại đó. Cả hai vị trí $z$ và $x + z$ đều có phân phối đều, nên $f$ sai tại mỗi vị trí này với xác suất nhiều nhất là $\eta$.
:::

::: answer chk:pcpg-exponential
1. Hai bảng có $2^5 + 2^{25} = 33\,554\,464$ bit.
2. Phương trình là $z_1 z_2 + z_3 = 1$.
3. Ma trận $A_c$ không có phân phối đều. Với một hệ gồm một phương trình, ma trận này là $0$ hoặc $A_1$. Bảng $g$ có thể sai tại một vị trí như vậy, và các phép kiểm tra khác chỉ phát hiện ra chỗ sai đó với xác suất nhỏ.
:::

::: answer chk:pcpg-testers
1. Khoảng cách tương đối là $\frac12$. Ít nhất tỉ lệ $\frac{1}{400}$ các cạnh bị vi phạm.
2. Không đòi hỏi gì. Mỗi từ $a$ đều được chấp nhận, nên từ này có khoảng cách $0$ tới một từ được chấp nhận, và không phải là $\delta$-xa với bất kỳ $\delta > 0$ nào.
3. Chỉ Phép kiểm tra 4.
:::

::: answer chk:pcpg-composition
1. Ta có $h = 10$, vì $2^9 < 1000 \leq 2^{10}$. Một từ dài có $2^{10} = 1024$ bit.
2. Chứng minh của Phần 3 dùng việc mỗi từ được chấp nhận gồm hai từ dài. Nếu $D_e$ chấp nhận các từ khác, thì một khối có thể chứa một từ phù hợp với mọi cạnh tại đỉnh của khối mà không ứng với chữ cái nào.
3. Trong bước “$a \neq \sigma(u)$ hoặc $b \neq \sigma(v)$” với $u = v$. Một từ được chấp nhận có thể có $a \neq b$. Nhưng $(\sigma(v), \sigma(v)) \notin C_e$, nên một trong hai chữ cái khác với $\sigma(v)$, và nửa từ ứng với chữ cái này ở xa $w_v$.
:::

::: answer chk:pcpg-proof
1. Chứng minh dùng $\lceil \log_2 1000 \rceil = 10$ vòng.
2. Kích thước sau tất cả các vòng bị chặn bởi $K |E_0|^{1 + \log_2 K}$. Nếu $K$ tăng theo $|E_0|$, thì cận này không phải là một đa thức.
3. Ràng buộc bác bỏ $2^{20} - 2^{10} = 1\,047\,552$ từ. Mỗi từ cho $18$ mệnh đề tuyển, tổng cộng là $18\,855\,936$.
:::

::: answer chk:pcpg-link-codes
1. Từ này có $2^{30} = 1\,073\,741\,824$ chữ cái.
2. Nếu không lặp lại, phần bổ sung có thể chiếm gần như toàn bộ từ. Bộ kiểm tra không nói điều gì xảy ra với một từ $(a, \pi)$ có $a \in C_0$ và có $\pi$ ở xa $\pi_a$. Một từ như vậy ở xa mã, và phép kiểm tra có thể chấp nhận từ này gần như luôn luôn.
:::

## Bài tập

::: solution exr:pcpg-log-questions
Giả sử $V$ không có đồng xu và có $q = c \lceil \log_2(n + 2) \rceil$ câu hỏi. Với $x$ cho trước, chỉ có một danh sách vị trí. Một máy chạy $V$ với mọi câu trả lời trong $\{0, 1\}^q$ có các bit bằng nhau tại các vị trí bằng nhau. Có nhiều nhất $2^q \leq (2n + 4)^c$ câu trả lời như vậy. Nếu $x \in A$, thì một trong các câu trả lời đó được chấp nhận. Nếu $x \notin A$, thì mỗi chứng minh bị bác bỏ với xác suất ít nhất là $\frac12$, và khi không có đồng xu, việc bác bỏ này luôn xảy ra. Vậy máy quyết định $A$ trong thời gian đa thức.

Ngược lại, với $A \in \mathrm{P}$, bộ kiểm chứng tự quyết định $x$. Bộ kiểm chứng hỏi vị trí $1$ lặp đi lặp lại cho tới khi danh sách đầy, và bỏ qua các câu trả lời.
:::

::: solution exr:pcpg-log-coins
Khi không có câu hỏi, chứng minh không có ảnh hưởng gì. Một máy chạy $V$ với tất cả $2^{r(n)}$ từ gồm các kết quả tung, và số từ này là đa thức. Với $x \in A$, mọi từ đều dẫn tới chấp nhận, và với $x \notin A$, ít nhất một nửa số từ dẫn tới bác bỏ. Vậy $A \in \mathrm{P}$. Đối với bao hàm còn lại, cho $V$ tự quyết định $A$ và bỏ qua các đồng xu.

Với $\mathrm{poly}(n)$ đồng xu, có quá nhiều từ gồm các kết quả tung. Khi đó lớp này gồm các tập có một máy xác suất chạy trong thời gian đa thức, luôn chấp nhận các từ thuộc tập và bác bỏ mỗi từ khác với xác suất ít nhất là $\frac12$. Đó là các tập có phần bù thuộc $\mathrm{RP}$.
:::

::: solution exr:pcpg-small-cycles
*Hai màu.* Với $n$ chẵn, các màu xen kẽ nhau, và giá trị không thỏa mãn là $0$. Trường hợp này gồm cả $n = 2$. Với $n$ lẻ, các màu không thể xen kẽ nhau, nên có ít nhất một cạnh bị vi phạm. Tô xen kẽ hai màu cho các đỉnh dọc theo chu trình. Khi đó chỉ cạnh cuối bị vi phạm, và giá trị không thỏa mãn là $\frac1n$. Với $n = 1$, khuyên luôn bị vi phạm, và $\frac1n = 1$ vẫn đúng.

*Ba màu.* Với $n = 1$, giá trị là $1$. Với $n \geq 2$, giá trị là $0$: dùng xen kẽ hai màu, và với $n \geq 3$ lẻ, cho đỉnh cuối màu thứ ba.
:::

::: solution exr:pcpg-four-ones
Lấy $z = x_1 + x_2$ và $z + x_3 + x_4 = 1$. Phương trình thứ nhất sai đúng với các từ $(z, x_1, x_2)$ có một số lẻ chữ số một, và phương trình thứ hai sai đúng với các từ $(z, x_3, x_4)$ có một số chẵn chữ số một. Mỗi từ bị loại bởi một mệnh đề tuyển:
$$ (\neg z \vee x_1 \vee x_2) \wedge (z \vee \neg x_1 \vee x_2) \wedge (z \vee x_1 \vee \neg x_2) \wedge (\neg z \vee \neg x_1 \vee \neg x_2) , $$
$$ (z \vee x_3 \vee x_4) \wedge (z \vee \neg x_3 \vee \neg x_4) \wedge (\neg z \vee x_3 \vee \neg x_4) \wedge (\neg z \vee \neg x_3 \vee x_4) . $$
Nếu phương trình đúng, thì $z = x_1 + x_2$ thỏa mãn cả tám mệnh đề tuyển. Nếu phương trình sai, thì với mỗi $z$, ít nhất một trong hai phương trình có $z$ sai, và khi đó đúng một trong bốn mệnh đề tuyển của phương trình ấy bị vi phạm. Tổng của hai phương trình là phương trình đã cho, nên đúng một trong hai phương trình sai. Vậy đúng một trong tám mệnh đề tuyển bị vi phạm, với cả hai giá trị của $z$.
:::

::: solution exr:pcpg-length
Với đầu vào $x$, máy chạy $V$ với mọi từ gồm các kết quả tung và liệt kê các vị trí. Có nhiều nhất $q(n) \, 2^{r(n)}$ vị trí. Máy đoán một bit cho mỗi vị trí, chạy lại $V$ với mọi từ gồm các kết quả tung và với các bit này, rồi chấp nhận nếu lần nào $V$ cũng chấp nhận. Với $x \in A$, có một cách đoán đúng. Với $x \notin A$, mỗi cách đoán bị bác bỏ với một từ nào đó gồm các kết quả tung. Vì $V$ viết ra danh sách của mình trong thời gian đa thức, $q$ không vượt quá một đa thức. Một lần chạy cùng với việc tìm trong danh sách tốn thời gian đa thức nếu danh sách được sắp xếp, vì có thể tìm các vị trí của lần chạy đó bằng $O(r(n) + \log q(n))$ phép so sánh. Vậy thời gian nhiều nhất là $2^{r(n)} p(n)$.

Với $r(n) = n^c + c$, thời gian này nhiều nhất là $2^{p'(n)}$ với một đa thức $p'$. Vậy $\mathrm{PCP}(\mathrm{poly}(n), O(1))$ là tập con của $\mathrm{NEXP}$, lớp các tập mà một máy không tất định quyết định được trong thời gian như vậy.
:::

::: solution exr:pcpg-constants
(a) Với $p = \frac12$ và $s = 1024$
$$ \begin{aligned} \log_{10} \kappa &= - \frac{\ln 2048 + 2 (4 + \sqrt{2048})}{\ln 10} = -46.093\ldots , \\ \log_{10} \beta &= 4 \log_{10} \kappa - \log_{10} \Bigl( 4 + \frac{520}{8 - 5 \sqrt 2} \Bigr) = -187.125\ldots . \end{aligned} $$
Vậy $\log_{10} t = 2 (\log_{10} 13\,440\,000 - \log_{10} \beta) = 388.507\ldots$, và $t$ có $389$ chữ số. Phép kiểm thử `TestRoundConstants` trong `examples/D14/pcp` tính lại các số này.

(b) Ta có $h > 130^t$, nên $\log_{10} h > t \log_{10} 130 > 2t > 10^{388}$. Các mạch $D_e$ có $k = 2 \cdot 2^h$ đầu vào, và hệ của bộ kiểm tra có $s \geq k$ biến. Vậy $K \geq K_h = 10 R > 2^{2 s^2} \geq 2^{8 \cdot 2^{2h}} > 2^{2^h}$.

(c) Khi đó $t = 13\,440\,000^2 = 180\,633\,600\,000\,000$, khoảng $1.8 \cdot 10^{14}$.
:::

::: solution exr:pcpg-two-queries
(a) Lấy một đỉnh cho mỗi biến và một đỉnh cho mỗi ràng buộc. Bit đầu tiên trong chữ cái của một biến là giá trị của biến đó. Chữ cái của một ràng buộc đề xuất $q$ câu trả lời. Với mỗi $h \leq q$, có một cạnh từ ràng buộc tới biến thứ $h$ của ràng buộc. Cạnh này được thỏa mãn nếu các câu trả lời được đề xuất được chấp nhận và câu trả lời thứ $h$ là giá trị của biến. Đây là cách dựng của @lem:pcpg-tester-graph. Một phép gán của $I$ thỏa mãn mọi ràng buộc cho ta một phép gán của $G$ không vi phạm cạnh nào. Ngược lại, lấy một phép gán bất kỳ của $G$. Các giá trị trong phép gán này vi phạm ít nhất $\varepsilon m$ ràng buộc của $I$, và mỗi ràng buộc đó có ít nhất một cạnh bị vi phạm. Có $qm$ cạnh, nên $\mathrm{UNSAT}(G) \geq \frac{\varepsilon}{q}$.

(b) Ta quyết định xem $\mathrm{val}(I) = 1$ hay không. Việc này tách được hai tập của bài toán có hứa hẹn. Một ràng buộc với hai bit bác bỏ nhiều nhất bốn từ, và mỗi từ bị bác bỏ bị loại bởi một mệnh đề tuyển có hai literal. Vậy $\mathrm{val}(I) = 1$ nói rằng một công thức có nhiều nhất $4m$ mệnh đề tuyển, mỗi mệnh đề tuyển có hai literal, là thỏa được. Nếu hai biến của một ràng buộc bằng nhau, thì một mệnh đề tuyển có thể chứa một literal hai lần, hoặc chứa một biến và phủ định của biến đó. Trường hợp thứ nhất là một mệnh đề tuyển có một literal, và trường hợp thứ hai là một mệnh đề tuyển luôn đúng. Theo @prop:ckl-two-sat, việc này quyết định được trong thời gian đa thức.
:::

::: solution exr:pcpg-three-bits
(a) Công thức $\varphi_x$ của @cor:pcpg-max-three-sat là một thể hiện với ba bit trong mỗi ràng buộc. Giá trị của thể hiện này là $1$ khi $x \in A$ và nhiều nhất là $1 - \varepsilon$ khi $x \notin A$. Phần thứ hai trong chứng minh của @thm:pcpg-equivalence cho ta một bộ kiểm chứng với $O(\log n)$ đồng xu. Một lần chạy đọc ba bit và bác bỏ với xác suất ít nhất là $\frac{\varepsilon}{2}$.

(b) Cho $V$ là một bộ kiểm chứng như vậy cho $A$. Số từ gồm các kết quả tung là đa thức. Với mỗi từ đó, liệt kê các câu trả lời trong $\{0, 1\}^3$ mà $V$ chấp nhận và có các bit bằng nhau tại các vị trí bằng nhau. Ta khẳng định: $x \in A$ khi và chỉ khi không có danh sách nào rỗng. Điều kiện này kiểm tra được trong thời gian đa thức.

Nếu $x \in A$, thì chứng minh tốt cho ta một phần tử của mỗi danh sách. Bây giờ giả sử không có danh sách nào rỗng, và chọn các bit của chứng minh độc lập theo phân phối đều. Với mỗi từ gồm các kết quả tung, chứng minh khớp với một phần tử cố định của danh sách tại ba vị trí với xác suất ít nhất là $\frac18$. Vậy kỳ vọng của tỉ lệ các từ dẫn tới chấp nhận ít nhất là $\frac18$, và có một chứng minh được chấp nhận với xác suất ít nhất là $\frac18$. Khi đó, theo giả thiết, $x \in A$. Vậy mỗi $A \in \mathrm{NP}$ thuộc $\mathrm{P}$.
:::

::: solution exr:pcpg-no-expander
(a) Mỗi đỉnh có hai cạnh trong tam giác của đỉnh đó và một khuyên, nên $d = 3$. Hàm có giá trị $1$ trên tam giác thứ nhất, $-1$ trên tam giác thứ hai và $0$ trên các tam giác khác trực giao với $\mathbf{1}$ và ứng với trị riêng $3$. Vậy $\lambda(G_m) = 3 = d$. Có $6m$ cạnh. Trong tam giác thứ nhất có một cạnh bị vi phạm, và không cần nhiều hơn. Vậy $\mathrm{UNSAT}(G_m) = \frac{1}{6m}$.

(b) Cho mọi ý kiến về mọi đỉnh là chữ cái thứ nhất. Một hành trình bắt đầu ở ngoài tam giác thứ nhất luôn ở ngoài tam giác đó, và mọi ràng buộc của hành trình đều được thỏa mãn. Chỉ có tỉ lệ $\frac{1}{m}$ các hành trình bắt đầu trong tam giác thứ nhất.

(c) Giả sử $\beta > 0$ thỏa mãn bất đẳng thức với mọi $m$ và $t$. Với $m = t \geq 2$, bất đẳng thức này nói rằng
$$ \frac1t \geq \beta \sqrt t \, \min \Bigl( \frac{1}{6t}, \frac1t \Bigr) = \frac{\beta \sqrt t}{6 t} . $$
Vậy $\sqrt t \leq \frac{6}{\beta}$ với mọi $t \geq 2$. Kết luận này sai khi $t > \frac{36}{\beta^2}$.
:::

::: solution exr:pcpg-self-correction
(a) Giả sử hai hàm tuyến tính có khoảng cách nhiều nhất là $\frac18$ tới $f$. Khi đó khoảng cách giữa hai hàm này nhiều nhất là $\frac14$. Các hàm tuyến tính khác nhau có khoảng cách $\frac12$. Vậy hai hàm này bằng nhau.

(b) Đặt $r = \lceil 8 \ln \frac1\varepsilon \rceil$. Chọn $z_1, \dots, z_r$ độc lập theo phân phối đều, và lấy giá trị xuất hiện nhiều hơn trong các số $f(x + z_i) + f(z_i)$. Theo @lem:pcpg-correct, mỗi giá trị này đúng với xác suất ít nhất là $\frac34$. Câu trả lời chỉ sai nếu có nhiều nhất $\frac r2$ giá trị đúng, tức là ít hơn kỳ vọng của số giá trị đúng ít nhất $\frac r4$. Theo @thm:hoeffding, việc này có xác suất nhiều nhất là $\exp \bigl( - \frac{2 (r/4)^2}{r} \bigr) = e^{-r/8} \leq \varepsilon$.

(c) Hàm cần tìm là $\ell(x) = u \cdot x$ với $u_i = \ell(e_i)$. Tìm từng giá trị trong $k$ giá trị này với $\varepsilon = \frac{1}{100k}$. Theo cận hợp, tất cả các giá trị đều đúng với xác suất ít nhất là $0.99$. Cách này cần $2k \lceil 8 \ln(100k) \rceil$ câu hỏi.
:::

::: solution exr:pcpg-tensor-rank
Vì các bảng là tuyến tính, $g(B + y {y'}^T) + g(B) = w \cdot y {y'}^T$ với mọi $B$. Theo @eq:pcpg-tensor, phép kiểm tra bác bỏ khi và chỉ khi $M \cdot y {y'}^T = y^T M y' = 1$. Các từ $y$ có $y^T M = 0$ tạo thành một không gian con có số chiều $s - r$, nên chúng chiếm tỉ lệ $2^{-r}$ trong tất cả các $y$. Với mỗi $y$ còn lại, đúng một nửa số $y'$ cho giá trị $1$. Vậy xác suất là $\frac12 (1 - 2^{-r})$.

Với $M \neq 0$, hạng là $1, 2, \dots, s$, và các giá trị là $\frac14, \frac38, \frac{7}{16}, \dots$ Giá trị nhỏ nhất là $\frac14$. Trong @ex:pcpg-two-equations, $u u^T$ có phần tử $1$ duy nhất ở vị trí $(1, 1)$, nên $M$ có phần tử $1$ duy nhất ở vị trí $(1, 2)$ và có hạng $1$. Từ đó ta được $\frac14 \cdot 16\,384 = 4096$ từ gồm các kết quả tung.
:::

::: solution exr:pcpg-random-functions
(a) Cố định $x$ và $y$. Nếu $x$, $y$ và $x + y$ là ba điểm khác nhau, thì ba giá trị của một hàm có phân phối đều là độc lập, và tổng của chúng là $1$ với xác suất $\frac12$. Nếu $x = y$ hoặc một trong hai điểm $x, y$ là $0$, thì hai trong ba điểm bằng nhau và điểm thứ ba là $0$. Khi đó tổng là $f(0)$, và tổng này là $1$ với xác suất $\frac12$. Mỗi cặp bị bác bỏ bởi một nửa số hàm, nên trung bình của $\delta$ là $\frac12$.

(b) Phép kiểm thử `TestRandomFunctions` trong `examples/D14/pcp` dùng bộ sinh PCG với hạt giống $(11, 2026)$ và tìm được các trung bình sau.

| $k$ | $4$ | $6$ | $8$ | $10$ |
| --- | --- | --- | --- | --- |
| xác suất bác bỏ | $0.4875$ | $0.5097$ | $0.5029$ | $0.5002$ |
| khoảng cách | $0.2750$ | $0.3578$ | $0.4117$ | $0.4504$ |

(c) Cố định $\alpha$. Số điểm có $f(x) \neq \alpha \cdot x$ là tổng của $2^k$ bit cân đối độc lập. Theo @thm:hoeffding, số này nhiều nhất là $(\frac12 - s) 2^k$ với xác suất nhiều nhất là $e^{-2 s^2 2^k}$. Cận hợp theo mọi $\alpha$ cho ta
$$ \Pr \bigl[ \mathrm{dist}(f) \leq \tfrac12 - s \bigr] \leq 2^k e^{- 2 s^2 2^k} , $$
và cận này dần tới $0$ với mỗi $s > 0$ cố định. Mặt khác, luôn có $\mathrm{dist}(f) \leq \frac12$. Nếu $\mathrm{dist}(f) > \frac12$, thì mọi hệ số đều âm. Khi đó các giá trị tuyệt đối của chúng có tổng $|F(0)| = 1$ theo @eq:pcpg-parseval, và các bình phương của chúng cũng có tổng $1$. Vậy chỉ một hệ số khác $0$, nhưng có ít nhất hai hệ số.
:::

::: solution exr:pcpg-parseval
Khai triển bình phương và đổi thứ tự các tổng. Tích $\chi_\alpha(x) \chi_\alpha(y)$ là $\chi_\alpha(x + y)$. Với $z = x + y \neq 0$, có một vị trí $i$ với $z_i = 1$. Thay đổi $\alpha_i$ làm đổi dấu $\chi_\alpha(z)$, nên tổng theo $\alpha$ là $0$. Với $x = y$, tổng này là $2^n$.

```lean
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic

open Finset

def chi {n : ℕ} (a x : Fin n → ZMod 2) : ℝ := if ∑ i, a i * x i = 0 then 1 else -1

theorem parseval {n : ℕ} (f : (Fin n → ZMod 2) → ℝ) :
    ∑ a, (∑ x, f x * chi a x) ^ 2 = 2 ^ n * ∑ x, f x ^ 2 := by
  have two : ∀ u v : ZMod 2, (if u = 0 then (1 : ℝ) else -1) * (if v = 0 then 1 else -1)
      = if u + v = 0 then 1 else -1 := by
    intro u v
    have h : ∀ w : ZMod 2, w = 0 ∨ w = 1 := by decide
    have h2 : (1 : ZMod 2) + 1 = 0 := by decide
    rcases h u with rfl | rfl <;> rcases h v with rfl | rfl <;> simp [h2]
  have mul : ∀ a x y : Fin n → ZMod 2, chi a x * chi a y = chi a (x + y) := fun a x y => by
    simp only [chi, two, Pi.add_apply, mul_add, sum_add_distrib]
  have flip : ∀ z : Fin n → ZMod 2, z ≠ 0 → ∑ a, chi a z = 0 := fun z hz => by
    obtain ⟨i, hi⟩ := Function.ne_iff.1 hz
    have h1 : z i = 1 := (by decide : ∀ u : ZMod 2, u ≠ 0 → u = 1) _ hi
    have step : ∀ a, chi (a + Pi.single i 1) z = -chi a z := fun a => by
      have e : ∑ j, (a + Pi.single i 1 : Fin n → ZMod 2) j * z j = ∑ j, a j * z j + 1 := by
        simp [add_mul, sum_add_distrib, Pi.single_apply, h1]
      rw [chi, e, ← two, chi]
      simp
    have := Equiv.sum_comp (Equiv.addRight (Pi.single i (1 : ZMod 2))) fun a => chi a z
    simp only [Equiv.coe_addRight, step, sum_neg_distrib] at this
    linarith
  have same : ∀ x y : Fin n → ZMod 2, ∑ a, chi a (x + y) = if x = y then 2 ^ n else 0 := by
    intro x y
    have add0 : x + y = 0 ↔ x = y := by
      rw [add_eq_zero_iff_eq_neg, show -y = y from funext fun i => ZMod.neg_eq_self_mod_two _]
    split_ifs with h
    · rw [add0.2 h]
      simp [chi]
    · exact flip _ fun h0 => h (add0.1 h0)
  calc ∑ a, (∑ x, f x * chi a x) ^ 2
      = ∑ a, ∑ x, ∑ y, f x * f y * chi a (x + y) := by
        refine sum_congr rfl fun a _ => ?_
        rw [sq, sum_mul_sum]
        exact sum_congr rfl fun x _ => sum_congr rfl fun y _ => by rw [← mul a x y]; ring
    _ = ∑ x, ∑ y, f x * f y * ∑ a, chi a (x + y) := by
        rw [sum_comm]
        refine sum_congr rfl fun x _ => ?_
        rw [sum_comm]
        exact sum_congr rfl fun y _ => (mul_sum _ _ _).symm
    _ = 2 ^ n * ∑ x, f x ^ 2 := by
        simp only [same, mul_ite, mul_zero, sum_ite_eq, mem_univ, ite_true, mul_sum]
        exact sum_congr rfl fun x _ => by ring
```
:::

::: solution exr:pcpg-lower-curve
(a) Vì $\ell$ là tuyến tính, phép kiểm tra bác bỏ khi và chỉ khi một số lẻ trong ba điểm $x$, $y$, $x + y$ thuộc $S$. Gọi $X_1, X_2, X_3$ là các biến chỉ báo của ba biến cố này. Với các số $X_i \in \{0, 1\}$, biểu thức
$$ X_1 + X_2 + X_3 - 2 (X_1 X_2 + X_1 X_3 + X_2 X_3) + 4 X_1 X_2 X_3 $$
là $1$ nếu tổng lẻ và là $0$ nếu tổng chẵn: với một, hai và ba số bằng một, biểu thức lần lượt là $1$, $2 - 2 = 0$ và $3 - 6 + 4 = 1$. Mỗi điểm trong ba điểm có phân phối đều, và hai điểm bất kỳ trong đó là độc lập. Vậy trung bình là $3 \eta - 6 \eta^2 + 4T$. Biến cố ứng với $T$ được chứa trong biến cố “$x \in S$ và $y \in S$”, nên $T \leq \eta^2$.

(b) Cận thứ nhất là @thm:pcpg-blr, và cận thứ hai là Phần (a) với $T \geq 0$. Ta có $3 \eta - 6 \eta^2 > \eta$ khi và chỉ khi $0 < \eta < \frac13$.

(c) Với hàm đa số, ta có $\eta = \frac14$ và $3 \eta - 6 \eta^2 = \frac38 = \delta$, nên $T = 0$. Với $x_1 x_2 + x_3 x_4$, ta có $\eta = \frac38$, nên $3 \eta - 6 \eta^2 = \frac{9}{32}$ và $\delta = \frac{15}{32}$. Vậy $T = \frac14 \cdot \frac{6}{32} = \frac{3}{64}$.
:::

::: solution exr:pcpg-square-root
(a) Đặt $c = \frac k2 + \frac J4$. Trong tổng, dùng $\Pr[M = m]$ với $m \geq c$ và $\Pr[M' = m]$ với $m < c$. Vậy tổng nhiều nhất là $\Pr[M \geq c] + \Pr[M' < c]$. Các kỳ vọng là $\frac k2$ và $\frac{k + J}{2}$, cả hai đều cách $c$ một khoảng $\frac J4$, và các phương sai là $\frac k4$ và $\frac{k + J}{4}$. Theo @thm:chebyshev-inequality, tổng nhiều nhất là
$$ \frac{k / 4}{J^2 / 16} + \frac{(k + J)/4}{J^2 / 16} = \frac{4 (2k + J)}{J^2} . $$

(b) Cận này là $\frac{8k}{J^2} + \frac4J \leq \frac{8}{100} + \frac{4}{100}$, vì $J^2 \geq 100 k$ và $J \geq 10 \sqrt{k} \geq 100$.

(c) Chứng minh so sánh các xác suất $P_{k_0 + j}(m)$ và $P_{k_0}(m)$ với các số $m$ điển hình, bằng @eq:pcpg-ratio. Số mũ ở đó chứa $\frac{j^2}{k_0 p}$. Số này bị chặn chỉ khi $j$ nhiều nhất là một hằng số nhân với $\sqrt{k_0}$. Theo Phần (b), đây không phải là điểm yếu của phép ước lượng. Với một cửa sổ dài hơn nhiều, các giá trị điển hình của số bước không phải là bước nghỉ, ứng với hai độ dài, gần như rời nhau. Vậy một chữ cái phổ biến sau $k_0$ bước có thể trở nên hiếm sau $k_0 + j$ bước, trong phạm vi mà phép so sánh này cho biết được.
:::

::: solution exr:pcpg-colour-gap
*Cách dựng.* Đồ thị $H$ có ba đỉnh $T$, $F$, $B$, có hai đỉnh $x$ và $\neg x$ cho mỗi biến $x$, và có sáu đỉnh cho mỗi mệnh đề tuyển. Đồ thị có các cạnh sau.

- Tam giác $T, F, B$, mỗi cạnh lặp lại $m$ lần. Đó là $3m$ cạnh.
- Với mỗi biến $x$, tam giác $x, \neg x, B$, mỗi cạnh lặp lại đúng bằng số lần $x$ xuất hiện trong $\varphi$. Các biến xuất hiện tổng cộng $3m$ lần, nên đó là $9m$ cạnh.
- Với mệnh đề tuyển $\lambda_1 \vee \lambda_2 \vee \lambda_3$, hai tam giác $p, q, r$ và $p', q', r'$ cùng với các cạnh $\lambda_1 p$, $\lambda_2 q$, $r p'$, $\lambda_3 q'$, $r' F$, $r' B$. Đó là $12$ cạnh cho mỗi mệnh đề tuyển.

Tổng cộng có $24m$ cạnh.

*Một tam giác đóng vai một phép OR.* Giả sử màu của $T, F, B$ khác nhau, và gọi các màu này bằng chính các tên đó. Giả sử $\lambda_1, \lambda_2$ có màu trong $\{T, F\}$, và không có cạnh nào của tam giác thứ nhất cũng như không có cạnh nào nối $\lambda_1$ và $\lambda_2$ với tam giác này bị vi phạm. Nếu cả hai có màu $F$, thì $p, q$ có các màu $T, B$, và $r$ có màu $F$. Nếu một trong hai có màu $T$, thì $r$ có thể có màu $T$: $p$ và $q$ nhận các màu $F$ và $B$, trong đó đỉnh kề với một đỉnh màu $F$ nhận màu $B$.

*Các công thức thỏa được.* Tô màu các literal theo giá trị của chúng. Trong mỗi mệnh đề tuyển, cho $r$ giá trị của $\lambda_1 \vee \lambda_2$ và cho $r'$ giá trị $T$. Làm được như vậy theo đoạn vừa rồi. Không có cạnh nào bị vi phạm.

*Khoảng cách.* Lấy một phép gán màu bất kỳ, và giả sử phép gán này vi phạm $k$ cạnh. Nếu $k \geq m$, thì không có gì phải chỉ ra, vì $\varepsilon \leq 1$. Giả sử $k < m$. Khi đó tam giác $T, F, B$ không có cạnh nào bị vi phạm, vì mỗi cạnh ở đó được tính $m$ lần. Gọi một biến là *hỏng* nếu tam giác của biến đó có một cạnh bị vi phạm. Với mỗi biến còn lại, một trong hai màu $T$ và $F$ nằm ở $x$ và màu kia nằm ở $\neg x$. Từ đó các biến này có giá trị. Các biến hỏng nhận giá trị tùy ý.

Một mệnh đề tuyển không có biến hỏng và không có cạnh nào bị vi phạm trong $12$ cạnh của nó thì được thỏa mãn. Thật vậy, nếu mọi literal của mệnh đề tuyển này có màu $F$, thì $r$ sẽ có màu $F$ và sau đó $r'$ cũng vậy, trái với cạnh $r' F$. Vậy mỗi mệnh đề tuyển bị vi phạm có một cạnh riêng bị vi phạm hoặc có một biến hỏng. Một biến hỏng xuất hiện trong $o$ mệnh đề tuyển làm tốn ít nhất $o$ cạnh bị vi phạm. Vậy có nhiều nhất $k$ mệnh đề tuyển bị vi phạm, và $k \geq \varepsilon m$.

Trong trường hợp này, giá trị không thỏa mãn của đồ thị ràng buộc ít nhất là $\frac{\varepsilon}{24}$. Vậy việc phân biệt các đồ thị có một phép tô màu với $3$ màu với các đồ thị mà mỗi phép gán ba màu vi phạm ít nhất tỉ lệ $\frac{\varepsilon}{24}$ các cạnh là $\mathrm{NP}$-khó, trong đó các cạnh song song đều được tính.
:::

::: solution exr:pcpg-three-elements
Đặt $\chi_\alpha(x) = \omega^{\alpha \cdot x}$ và $\hat F(\alpha) = 3^{-k} \sum_x F(x) \overline{\chi_\alpha(x)}$. Với $z \neq 0$, tổng $\sum_\alpha \chi_\alpha(z)$ là $0$, và với $z = 0$, tổng này là $3^k$. Vậy
$$ \sum_\alpha |\hat F(\alpha)|^2 = 3^{-2k} \sum_{x, y} F(x) \overline{F(y)} \sum_\alpha \chi_\alpha(y - x) = 3^{-k} \sum_x |F(x)|^2 = 1 , $$
và tương tự $F = \sum_\alpha \hat F(\alpha) \chi_\alpha$.

Với $a \in \mathbb{F}_3$, số $\frac13 (1 + \omega^a + \omega^{-a}) = \frac13 (1 + 2 \, \mathrm{Re} \, \omega^a)$ là $1$ khi $a = 0$ và là $0$ trong trường hợp còn lại. Lấy $a = f(x) + f(y) - f(x + y)$ và lấy trung bình theo $x$ và $y$. Khi thay các tổng cho $F$ vào, chỉ còn lại các chỉ số bằng nhau, như trong @thm:pcpg-blr, và
$$ 1 - \delta = \frac13 \Bigl( 1 + 2 \, \mathrm{Re} \sum_\alpha \hat F(\alpha)^2 \, \overline{\hat F(\alpha)} \Bigr) = \frac13 \Bigl( 1 + 2 \sum_\alpha |\hat F(\alpha)|^2 \, \mathrm{Re} \, \hat F(\alpha) \Bigr) \leq \frac13 \Bigl( 1 + 2 \max_\alpha \mathrm{Re} \, \hat F(\alpha) \Bigr) . $$
Bây giờ lấy $a = f(x) - \alpha \cdot x$ và lấy trung bình theo $x$. Tỉ lệ các điểm mà tại đó $f$ trùng với $\alpha \cdot x$ là $\frac13 (1 + 2 \, \mathrm{Re} \, \hat F(\alpha))$. Với $\alpha$ tốt nhất, tỉ lệ này ít nhất là $1 - \delta$.
:::

::: solution exr:pcpg-long-code
Các hàm $\varphi \colon \{0, 1\}^k \to \mathbb{F}_2$ là các vectơ của một không gian có số chiều $2^k$, nên bảng $L$ có $N = 2^{2^k}$ bit. Phép kiểm tra đọc tám bit $L(\varphi)$, $L(\psi)$, $L(\varphi + \psi)$, $L(\chi)$, $L(\chi + \varphi \psi)$, $L(\varphi + C)$, $L(\varphi + x_i)$ và $a_i$.

*Các từ được chấp nhận.* Giả sử $C(a) = 1$ và $L(\varphi) = \varphi(a)$. Khi đó cả bốn đẳng thức đều đúng, trong đó đẳng thức thứ ba đúng vì $C(a) = 1$.

*Các từ ở xa.* Giả sử $a$ là $\delta$-xa đối với $C$, lấy $L$ là một bảng bất kỳ, và đặt $\theta = \frac{1}{20}$. Nếu $\mathrm{dist}(L) \geq \theta$, thì Phép kiểm tra 1 bác bỏ với xác suất ít nhất là $\theta$, theo @thm:pcpg-blr. Trong trường hợp còn lại, $L$ có khoảng cách nhỏ hơn $\theta$ tới một hàm tuyến tính $\Lambda$. Các hàm tuyến tính trên không gian này là $\Lambda(\varphi) = \sum_{w \in T} \varphi(w)$ với các tập con $T$ của $\{0, 1\}^k$.

- *Tập $T$ có ít nhất hai phần tử.* Khi đó $\Lambda(\varphi) \Lambda(\psi) + \Lambda(\varphi \psi)$ là tổng của $\varphi(w) \psi(w')$ theo mọi $w \neq w'$ trong $T$. Đây là một dạng song tuyến tính khác không. Như trong chứng minh của @lem:pcpg-long-proof, dạng này có giá trị $1$ với xác suất ít nhất là $\frac14$. Cả hai giá trị $L(\varphi)$, $L(\psi)$ đều là giá trị của $\Lambda$ với xác suất ít nhất là $1 - 2 \theta$, và $L(\chi + \varphi \psi) + L(\chi) = \Lambda(\varphi \psi)$ với xác suất ít nhất là $1 - 2\theta$, theo @lem:pcpg-correct. Vậy Phép kiểm tra 2 bác bỏ với xác suất ít nhất là $\frac14 - 4 \theta = \frac{1}{20}$.
- *Tập $T$ rỗng, hoặc $T = \{w\}$ với $C(w) = 0$.* Khi đó $\Lambda(C) = 0$, và theo @lem:pcpg-correct, Phép kiểm tra 3 bác bỏ với xác suất ít nhất là $1 - 2 \theta = \frac{9}{10}$.
- *Ta có $T = \{w\}$ với $C(w) = 1$.* Khi đó $\Lambda(x_i) = w_i$, và $a_i \neq w_i$ với ít nhất tỉ lệ $\delta$ các chỉ số $i$. Với mỗi $i$ như vậy, Phép kiểm tra 4 bác bỏ với xác suất ít nhất là $\frac{9}{10}$, nên tính chung với xác suất ít nhất là $\frac{9}{10} \delta$.

Nếu $C$ không chấp nhận từ nào, thì trường hợp cuối không xảy ra. Trong mọi trường hợp, xác suất ít nhất là $\frac{\delta}{20}$. Chứng minh bổ sung có $2^{2^k}$ bit. Độ dài này không phụ thuộc vào số cổng của mạch.
:::
