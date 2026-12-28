---
title: "Mỗi mức tăng nhanh đến đâu"
source: content/F13-proof-theory/08-fragments/07-frag-functions.md
source_hash: "2f09d789"
translator: agent
reviewed_by: ""
---

Các hàm toàn phần chứng minh được của $\mathsf{I}\Sigma_1$ là các hàm đệ quy nguyên thủy, và mỗi hàm ấy ở dưới một $F_k$ nào đó với một số $k$. Đối với $\mathsf{PA}$, các cận là các $F_\alpha$ với $\alpha < \varepsilon_0$ (@thm:ptot-classification). Câu trả lời cho các mức ở giữa là gì? Mỗi mức quy nạp mới đặt thêm một $\omega$ vào tháp. Trong mục này, ta chứng minh điều đó, và ta không để mất một tầng số mũ nào.

## Định lý

Đặt $e_0 = \omega$ và $e_{k + 1} = \omega^{e_k}$. Vậy $e_1 = \omega^\omega$ và $e_2 = \omega^{\omega^\omega}$, và $\varepsilon_0$ là cận trên đúng của các $e_k$.

::: theorem thm:frag-classification (Các hàm toàn phần chứng minh được của $\mathsf{I}\Sigma_n$) {lean="none: Mathlib không có các mảnh của số học"}
Cho $n \ge 1$. Đối với một hàm $f \colon \mathbb{N} \to \mathbb{N}$, các điều sau tương đương.

1. Hàm $f$ là toàn phần chứng minh được trong $\mathsf{I}\Sigma_n$.
2. Có một chương trình tính $f$ và một mã $\alpha < e_{n - 1}$ sao cho với mỗi $x$, thời gian chạy trên đầu vào $x$ nhiều nhất bằng $F_\alpha(x + 1)$.

Nếu $\mathsf{I}\Sigma_n \vdash \mathrm{Tot}(\bar{e})$ thì chính chương trình $e$ có một $\alpha$ như vậy. Đối với một mã $\alpha$ dưới $\varepsilon_0$, hàm $F_\alpha$ là toàn phần chứng minh được trong $\mathsf{I}\Sigma_n$ khi và chỉ khi $\alpha < e_{n - 1}$.
:::

Với $n = 1$, các mã dưới $e_0 = \omega$ là các số, và ta lại được các hàm đệ quy nguyên thủy. Tất cả các mức gộp lại cho ta @thm:ptot-classification, vì mỗi mã dưới $\varepsilon_0$ ở dưới một $e_{n - 1}$ nào đó.

::: example ex:frag-levels (Bốn hàm và các mức của chúng)

- Hàm $F_3$ là đệ quy nguyên thủy, nên $\mathsf{I}\Sigma_1$ chứng minh rằng nó toàn phần.
- Hàm $F_\omega$ tăng như hàm Ackermann. Vì $e_0 = \omega \le \omega < \omega^\omega = e_1$, hàm này là toàn phần chứng minh được trong $\mathsf{I}\Sigma_2$ nhưng không phải trong $\mathsf{I}\Sigma_1$.
- Hàm $F_{\omega^2}$ lớn hơn nhiều, nhưng $\omega^2 < \omega^\omega$. Vậy $\mathsf{I}\Sigma_2$ là đủ. Mọi $F_{\omega^k}$ với một số $k$ đều ở trong $\mathsf{I}\Sigma_2$.
- Hàm $F_{\omega^\omega}$ không phải là toàn phần chứng minh được trong $\mathsf{I}\Sigma_2$, vì $\omega^\omega = e_1$. Nó ở trong $\mathsf{I}\Sigma_3$, vì $\omega^\omega < e_2$.
:::

@fig:frag-functions cho thấy toàn cảnh.

::: figure fig:frag-functions {fig=f13-frag-functions width=1.0}
Hệ thống phân cấp tăng nhanh, được chia ra tại các tháp. Mỗi hộp chứa các hàm mà lý thuyết ở bên cạnh hộp chứng minh là toàn phần còn lý thuyết ở dưới thì không. Hàm có chỉ số là cái tháp ở ranh giới thuộc về hộp kế tiếp.
:::

## Phép quy nạp với một chiều cao tốt hơn

Cận trên đi theo kế hoạch của @sec:ptot-classification: một tên cho chứng minh, phép khử các phép cắt, đường đi sai. Nhưng các tên của @sec:gent-names quá lớn đối với một câu trả lời chính xác. Ở đó mỗi tiên đề quy nạp là một công thức cắt riêng, và hạng cắt đếm mọi ký hiệu. Với một chứng minh trong $\mathsf{I}\Sigma_2$, điều này có thể cho một tháp có chiều cao tùy ý. Ta tiết kiệm được các tầng số mũ ở ba chỗ.

1. *Trước khi sang phép tính vô hạn, ta khử các phép cắt tự do.* Khi đó mọi công thức cắt có nhiều nhất $n$ lượng từ.
2. *Ta viết các công thức không có lượng từ dưới dạng các đẳng thức.* Khi đó chỉ các lượng từ được tính vào hạng.
3. *Ta dừng lại một bước trước khi kết thúc.* Các phép cắt trên các literal có thể ở lại, vì trên một đường đi sai ta quyết định được chúng.

Sau đây là các chi tiết. Theo @prop:frag-signs, ta có thể viết một công thức thuộc $\Sigma_n$ hoặc $\Pi_n$ với nhiều nhất $n$ lượng từ luân phiên nhau, mỗi lượng từ có một biến, đứng trước một đẳng thức hoặc phủ định của một đẳng thức. Gọi $\Phi$ là tập các công thức này. Tập ấy phù hợp với @def:frag-free-cut. Vậy giả sử $\mathsf{I}\Sigma_n$ chứng minh $\mathrm{Tot}(\bar{e})$. Theo @thm:frag-free-cut, có một phép suy dẫn $d$ của
$$ \exists s \, R(v, s) $$ {#eq:frag-run-equation}
mà mọi công thức đều thuộc $\Phi$, trong đó $v$ là một biến tự do và $R(v, s)$ là một đẳng thức tương đương với $\mathrm{Run}(\bar{e}, v, s)$. Các quy tắc cho $\wedge$ và $\vee$ không xuất hiện trong $d$. Chỉ hữu hạn ký hiệu hàm xuất hiện trong $d$. Vậy giá trị của một hạng thức đóng với các ký hiệu này là một hàm đệ quy nguyên thủy của mã của nó. Vì thế ta có thể làm việc với từng phép suy dẫn một cùng với mọi ký hiệu mà nó cần.

Phép tính vô hạn có các công thức đóng của $\Phi$, với các số hạng số ở chỗ của các hạng thức đóng. Một tiên đề là một dãy suy diễn có một literal đúng. Các quy tắc là quy tắc ω cho $\forall$, quy tắc cho $\exists$ với một số, phép cắt và phép lặp. Ta viết $\operatorname{rk}(A)$ cho số các lượng từ của $A$.

::: lemma lem:frag-names (Tên cho các phép suy dẫn có quy tắc quy nạp) {lean="none: dự kiến có trong math3-lean cho một phép tính viết dưới dạng kiểu quy nạp"}
Cho $d$ như ở trên, với chiều cao $k \ge 1$. Đặt $t_0 = \omega \cdot k$ và $t_{i + 1} = 2^{t_i}$ (@exr:onot-two-power). Với mỗi số $x$, có một tên $h(x)$, đệ quy nguyên thủy theo $x$, có dãy suy diễn cuối $\exists s \, R(x, s)$ và số thứ tự $t_n$. Các quy tắc cuối, các dãy suy diễn cuối, các số thứ tự và các phần của tên là đệ quy nguyên thủy, @thm:gent-names đúng với chúng, và mỗi phép cắt ở trên $h(x)$ là một phép cắt trên một literal.
:::

::: proof
Ta dùng các tên của @def:gent-names với một số thay đổi. Các tên $\mathsf{T}(A)$, $\mathsf{Comb}(A)$, $\mathsf{Ind}(B)$, $\mathsf{And}$ và $\mathsf{Or}^i$ không cần đến. Tên $\mathsf{Id}(A)$ vẫn như trước: với một literal, nó là một tiên đề, vì $A$ hoặc $\neg A$ đúng, và $o(\mathsf{Id}(A)) = 2 \operatorname{rk}(A)$.

*Các phép suy dẫn hữu hạn.* Cho $d_1$ là một phần của $d$ có chiều cao $k_1$, và cho $\sigma$ gán các số cho các biến tự do. Tên $\mathsf{F}(d_1, \sigma)$ có số thứ tự $\omega \cdot k_1$. Nếu quy tắc cuối của $d_1$ là một quy tắc cho một lượng từ, một phép cắt hoặc một tiên đề thì quy tắc cuối và các phần là như trong @lem:gent-finite. Bây giờ giả sử nó là một quy tắc quy nạp với tiền đề $d_2$ có chiều cao $k_2 < k_1$, các công thức ngữ cảnh $\Gamma$, công thức $A(y)$ và hạng thức $t$. Gọi $m$ là giá trị của $t$. Khi đó quy tắc cuối của $\mathsf{F}(d_1, \sigma)$ là một phép lặp với phần $\mathsf{J}(m)$. Ở đây $\mathsf{J}(j)$ là một tên mới với dãy suy diễn cuối $\Gamma\sigma, \neg A(0), A(j)$ cho mỗi số $j$. Ta định nghĩa:

- quy tắc cuối, các phần và số thứ tự của $\mathsf{J}(0)$ là của $\mathsf{Id}(A(0))$;
- quy tắc cuối của $\mathsf{J}(j + 1)$ là một phép cắt trên $A(j)$ với các phần $\mathsf{J}(j)$ và $\mathsf{F}(d_2, \sigma[y := j])$.

Phần thứ hai có dãy suy diễn cuối $\Gamma\sigma, \neg A(j), A(j + 1)$, nên phép cắt là đúng. Với $j \ge 1$, đặt
$$ o(\mathsf{J}(j)) = \omega \cdot k_2 + 2 n + j . $$ {#eq:frag-ladder-height}
Số thứ tự này lớn hơn $o(\mathsf{J}(j - 1))$ và lớn hơn $\omega \cdot k_2$. Và nó nhỏ hơn $\omega \cdot (k_2 + 1)$, do đó nhỏ hơn $\omega \cdot k_1$. Vậy các số thứ tự giảm từ mỗi tên xuống các phần của nó.

*Các phép toán.* Phép nghịch đảo và phép rút gọn là các phép toán của @def:gent-names. Trong phép rút gọn, $C$ bắt đầu bằng $\forall$ hoặc là một literal đúng. Trường hợp (c) không xảy ra: nếu $\operatorname{End}(h_1)$ có một literal đúng thì literal ấy không phải là $\neg C$, nên trường hợp (a) áp dụng được. Với phép khử, ta lấy một số thứ tự nhỏ hơn. Với $\alpha = \lambda + m$, trong đó $\lambda$ là một số thứ tự giới hạn hoặc $\lambda = 0$, đặt $4^\alpha = 2^{\lambda + 2 m}$, và đặt $o(\mathsf{E} h) = 4^{o(h)}$. Ở một phép cắt, các phần của $h$ có số thứ tự nhiều nhất bằng $\gamma$ với một $\gamma < o(h)$ nào đó. Ta cần $4^\gamma \oplus 4^\gamma < 4^{o(h)}$. Nếu $\gamma = \lambda + m$ thì theo @exr:onot-two-power,
$$ 4^\gamma \oplus 4^\gamma = 2^{\lambda + 2 m + 1} < 2^{\lambda + 2 (m + 1)} = 4^{\gamma + 1} \le 4^{o(h)} . $$ {#eq:frag-four-power}
Mọi phần khác của chứng minh của @thm:gent-names giữ nguyên.

*Tên cần tìm.* Các công thức thuộc $\Phi$ có nhiều nhất $n$ lượng từ. Vậy $c(\mathsf{F}(d, \sigma)) = n + 1$ là một cận đúng cho các hạng của những phép cắt. Gọi $h(x)$ là $\mathsf{F}(d, [v := x])$ với $n$ ký hiệu $\mathsf{E}$ ở phía trước. Mỗi ký hiệu làm $c$ giảm 1. Vậy $c(h(x)) = 1$, và mọi công thức cắt ở trên $h(x)$ có hạng 0. Số thứ tự của $\mathsf{F}(d, [v := x])$ là $t_0$. Đó là một số thứ tự giới hạn, và các lũy thừa $t_i$ cũng vậy. Với các số thứ tự giới hạn, $4^{t_i} = 2^{t_i}$. Vậy $o(h(x)) = t_n$.
:::

Số thứ tự $t_n$ lớn đến đâu? Với $n = 1$, ta được $t_1 = 2^{\omega \cdot k} = \omega^k$. Tổng quát, $2^\alpha \le \omega^\alpha$. Vậy $t_i < e_i$ kéo theo $t_{i + 1} < e_{i + 1}$, và $t_1 = \omega^k < \omega^\omega = e_1$. Với $n \ge 1$, ta có $t_n = \omega^\delta$ với một $\delta$ nào đó, và $t_n < e_n = \omega^{e_{n - 1}}$ cho ta $\delta < e_{n - 1}$.

::: example ex:frag-height-two (Một chứng minh trong $\mathsf{I}\Sigma_2$)
Cho $d$ có chiều cao 5 và $n = 2$. Khi đó $t_0 = \omega \cdot 5$, $t_1 = \omega^5$ và $t_2 = 2^{\omega^5} = \omega^{\omega^4}$. Vậy $\delta = \omega^4$, và thời gian chạy sẽ được chặn bằng $F_{\omega^4 + c}$ với một số $c$ nào đó. Một chứng minh dài hơn chỉ làm thay đổi các số 4 và $c$. Tháp không cao lên.
:::

::: proof {of=thm:frag-classification}
*Từ một chứng minh đến một cận.* Giả sử $\mathsf{I}\Sigma_n \vdash \mathrm{Tot}(\bar{e})$, và lấy $h(x)$ từ @lem:frag-names. Như trong @lem:ptot-false-path, ta đi lên từ $h(x)$ dọc theo các tên mà dãy suy diễn cuối của chúng không có literal đúng nào và, ngoài các literal sai, chỉ có công thức $\exists s \, R(x, s)$. Ta xét quy tắc cuối.

- Quy tắc ấy không thể là một tiên đề, và cũng không thể là một quy tắc ω, vì không công thức nào của dãy suy diễn bắt đầu bằng $\forall$.
- Ở một phép lặp, hãy đi đến phần duy nhất.
- Ở một phép cắt trên một literal $L$, hãy đi đến phần có literal sai trong hai literal $L$ và $\neg L$. Tính đúng của các literal là quyết định được, nên ta không phải khử các phép cắt này.
- Ở một bước cho $\exists$ với số $s$, hãy xét $R(x, s)$. Nếu công thức này đúng, hãy dừng. Ta đã tìm được mã $s$ của lần chạy. Nếu nó sai, hãy đi đến phần duy nhất.

Các số thứ tự giảm, nên đường đi kết thúc, và nó chỉ có thể kết thúc với một lần chạy. Theo lập luận của phần 3 trong @lem:ptot-false-path, có một hàm đệ quy nguyên thủy $g$ sao cho các số thứ tự trên đường đi là một dãy giảm có kiểm soát đối với $g$. Dãy này bắt đầu ở $t_n = \omega^\delta$, và hạn mức của nó là mã của $h(x)$, một số đệ quy nguyên thủy theo $x$. Theo @eq:ptot-length, độ dài của đường đi nhỏ hơn
$$ H_{\omega^{\delta + r}}(q(x)) = F_{\delta + r}(q(x)) $$ {#eq:frag-path-length}
với một số $r$ và một hàm đệ quy nguyên thủy $q$. Mã $s$ và thời gian chạy bị chặn bởi các hàm đệ quy nguyên thủy của $x$ và của độ dài này, như trong chứng minh của @thm:ptot-classification. Vậy thời gian chạy bị chặn bởi một phép hợp của các hàm đệ quy nguyên thủy, là các hàm có cận với mã hữu hạn, và một $F_{\delta + r}$. Chứng minh của @lem:ptot-bounds ghép các cận như vậy lại và chỉ cộng một số vào mã lớn nhất. Mã $\delta$ ở dưới $e_{n - 1}$, và $e_{n - 1}$ là một số thứ tự giới hạn. Vậy ta được một cận $F_\alpha(x + 1)$ với $\alpha < e_{n - 1}$.

*Từ một cận đến một chứng minh, $n = 1$.* Bây giờ $\alpha$ là một số, và $F_\alpha$ là đệ quy nguyên thủy. Vậy $f(x)$, tức đầu ra của chương trình sau $F_\alpha(x + 1)$ bước, là một hàm đệ quy nguyên thủy của $x$. Theo @cor:frag-primitive-recursive, hàm ấy là toàn phần chứng minh được trong $\mathsf{I}\Sigma_1$.

*Từ một cận đến một chứng minh, $n \ge 2$.* Trong @lem:frag-ti ở dưới, ta chỉ ra rằng $\mathsf{I}\Sigma_n$ chứng minh $F_\alpha$ toàn phần với mỗi $\alpha < e_{n - 1}$. Chính xác hơn, lý thuyết này chứng minh rằng với mỗi $x$, đường đi Hardy từ $\hat{\omega}^{\bar\alpha}$ với số $x$ kết thúc. Đó là tất cả những gì mà chương trình có đồng hồ trong chứng minh của @thm:ptot-classification cần. Chương trình ấy tính $f$, và nó là toàn phần chứng minh được trong $\mathsf{I}\Sigma_n$.

*Các hàm $F_\alpha$.* Nếu $\alpha < e_{n - 1}$ thì $F_\alpha$ là toàn phần chứng minh được, theo @prop:ptot-primitive-recursive khi $n = 1$ và theo @lem:frag-ti khi $n \ge 2$. Bây giờ giả sử $F_\alpha$ là toàn phần chứng minh được. Khi đó một chương trình cho hàm này có thời gian chạy nhiều nhất bằng $F_\beta(x + 1)$ với $\beta < e_{n - 1}$. Trong một bước, một thanh ghi tăng nhiều nhất 1. Vậy đầu ra nhiều nhất bằng đầu vào cộng với thời gian. Với mọi $x$ đủ lớn, @eq:ptot-shift và @thm:ptot-domination cho ta
$$ F_\alpha(x) \le x + F_\beta(x + 1) \le x + F_{\beta + 1}(x) \le F_{\beta + 1}(F_{\beta + 1}(x)) \le F_{\beta + 2}(x) . $$
Nếu $\alpha \ge e_{n - 1}$ thì $\beta + 2 < \alpha$, và $F_\alpha$ trội hơn $F_{\beta + 2}$ theo @thm:ptot-domination. Đó là một mâu thuẫn. Vậy $\alpha < e_{n - 1}$.
:::

## Leo lên khi bớt đi một lượng từ

Còn phải chỉ ra trong $\mathsf{I}\Sigma_n$ có bao nhiêu quy nạp siêu hạn. Trong Chương 4, bước nhảy biến $\mathrm{TI}(\alpha, A')$ thành $\mathrm{TI}(\omega^\alpha, A)$. Mỗi bước nhảy tốn một lượng từ, và bây giờ ta chỉ có $n$ lượng từ. Vì vậy ta phải đếm.

::: lemma lem:frag-ti (Quy nạp siêu hạn trong các mảnh) {lean="none: Mathlib không có các mảnh của số học"}

1. Cho $m \ge 1$ và cho $A(x)$ thuộc $\Pi_m$. Với mỗi số $k$, $\mathsf{I}\Sigma_m$ chứng minh $\mathrm{TI}(\omega^k, A)$.
2. Cho $m \ge 1$ và cho $A(x)$ thuộc $\Pi_m$. Bước nhảy $A'$ là $\Pi_{m + 1}$ trong mọi mảnh, và $\mathsf{I}\Sigma_m$ chứng minh $\mathrm{TI}(\alpha, A') \rightarrow \mathrm{TI}(\omega^\alpha, A)$ cho mọi mã $\alpha$.
3. Cho $n \ge 2$ và $\alpha < e_{n - 1}$. Khi đó $\mathsf{I}\Sigma_n$ chứng minh rằng đường đi Hardy từ $\hat{\omega}^{\bar\alpha}$ kết thúc với mỗi số bắt đầu. Vậy $F_\alpha$ là toàn phần chứng minh được trong $\mathsf{I}\Sigma_n$.
:::

::: proof

1. Giả sử $\mathrm{Prog}(A)$. Ta chỉ ra $A'(k)$, tức là với mỗi $\eta$: nếu $A$ đúng ở dưới $\eta$ thì $A$ đúng ở dưới $\eta + \omega^k$. Đây là một phép quy nạp theo $k$ ở bên ngoài lý thuyết. Với $k = 0$, đó là $\mathrm{Prog}(A)$. Giả sử $A'(k)$ đã được chứng minh, và giả sử $A$ đúng ở dưới $\eta$. Cho $B(j)$ là
$$ \forall \zeta \; \bigl( \zeta \prec \eta + \omega^k \cdot j \rightarrow A(\zeta) \bigr) . $$ {#eq:frag-block-induction}
   Công thức $B(0)$ đúng, và theo $A'(k)$ cho vị trí $\eta + \omega^k \cdot j$, công thức $B(j)$ kéo theo $B(j + 1)$. Công thức $B$ là $\Pi_m$, vì lượng từ mới của nó nhập vào khối đầu tiên của $A$. Vậy $\mathsf{I}\Sigma_m$ có phép quy nạp cho nó, theo @thm:frag-induction-least. Mỗi mã dưới $\eta + \omega^{k + 1}$ ở dưới một $\eta + \omega^k \cdot j$ nào đó. Đây là $A'(k + 1)$. Với $\eta = 0$, ta được $\mathrm{TI}(\omega^k, A)$. Trong @ex:gent-omega-square, đó là các bước cho $k = 2$.
2. Trong @eq:gent-jump, bước nhảy $A'(\xi)$ là $\forall \eta$ đứng trước một phép kéo theo giữa hai công thức $\Pi_m$. Phủ định của công thức thứ nhất là $\Sigma_m$. Một phép tuyển của một công thức $\Pi_m$ và một công thức $\Sigma_m$ là $\Pi_{m + 1}$. Để thấy điều này, hãy đưa các lượng từ ra phía trước. Trước hết lấy khối $\forall$ của công thức $\Pi_m$. Sau đó lấy khối $\exists$ của nó cùng với khối đầu tiên của công thức $\Sigma_m$, và cứ thế tiếp tục. Chứng minh của @lem:gent-jump dùng phép quy nạp thông thường một lần, cho một công thức như @eq:frag-block-induction với $\omega^{\xi'}$ ở chỗ của $\omega^k$. Công thức ấy là $\Pi_m$. Các tính chất khác của các mã là những định lý của $\mathsf{PRA}$.
3. Cho $W(a)$ nói rằng với mỗi $x$, đường đi Hardy từ $\hat{\omega}^a$ với số $x$ kết thúc, tức là $\forall x \, \exists i \; \operatorname{cd}(\hat{\omega}^a, x, i) = 0$. Đây là một công thức $\Pi_2$.

   *Công thức $W$ lũy tiến.* Ta lập luận trong $\mathsf{I}\Sigma_1$ và dùng @lem:ptot-graph. Công thức $W(0)$ đúng, vì $F_0(x) = x + 1$. Nếu $a$ là một mã giới hạn thì $W(a[x])$ cho số $x$ cho ta $W(a)$ đối với $x$. Nếu $a = b + 1$, ta cần $x + 1$ giá trị của $F_b$, hết giá trị này đến giá trị khác. Theo quy nạp $\Sigma_1$ theo $j$, mã của một danh sách gồm $j$ giá trị và thời gian đầu tiên tồn tại. Lập luận này dùng $W(b)$ trong mỗi bước. Vậy $W(b + 1)$ đúng.

   *Các bước nhảy.* Đặt $W_0 = W$, và gọi $W_{j + 1}$ là bước nhảy của $W_j$. Theo phần 2, $W_j$ là $\Pi_{2 + j}$, nên $W_{n - 2}$ là $\Pi_n$. Theo phần 1, $\mathsf{I}\Sigma_n$ chứng minh $\mathrm{TI}(\omega^k, W_{n - 2})$ với mỗi $k$. Bây giờ hãy đi xuống bằng phần 2, $n - 2$ lần. Mỗi bước đặt một $\omega$ ở dưới số thứ tự. Cuối cùng ta có $\mathrm{TI}(\beta, W)$ cho các tháp $\beta$ gồm $n - 2$ ký hiệu $\omega$ với $\omega^k$ ở trên đỉnh. Với $n = 2$, đó chính là các $\omega^k$. Vì $\alpha + 1 < e_{n - 1}$, một trong các tháp này ở trên $\alpha + 1$. Vì $W$ lũy tiến, ta suy ra $W(\bar\alpha)$.
:::

::: example ex:frag-omega-two (Hàm $F_{\omega^2}$ trong $\mathsf{I}\Sigma_2$)
Lấy $W$ từ chứng minh ở trên. Với $n = 2$, không có bước nhảy nào. Bản thân công thức $W$ là $\Pi_2$, và $\mathsf{I}\Sigma_2$ có phép quy nạp cho các công thức $\Pi_2$. Giả sử $W$ đúng với mọi mã dưới $\eta$. Khi đó ta có $W(\eta)$, $W(\eta + 1)$ và cứ thế tiếp tục. Bằng một phép quy nạp, $W$ đúng ở dưới $\eta + \omega$. Bằng một phép quy nạp thứ hai, $W$ đúng ở dưới $\eta + \omega \cdot j$ với mọi $j$, nên đúng ở dưới $\eta + \omega^2$. Với $\eta = 0$, $W$ đúng ở dưới $\omega^2$, và do đó $W(\omega^2)$ đúng, vì $W$ lũy tiến. Vậy $F_{\omega^2}$ là toàn phần, và hai phép quy nạp lồng nhau của cùng một lớp là đủ.

Với $\omega^\omega$, ta sẽ cần mệnh đề “với mọi $k$, $W$ nhảy qua được $\omega^k$” và một phép quy nạp theo $k$. Mệnh đề này là $W'(k)$ cho mọi $k$, và $W'$ là $\Pi_3$. Đây là chỗ mà $\mathsf{I}\Sigma_2$ dừng lại và $\mathsf{I}\Sigma_3$ đi tiếp. Theo định lý, đây không phải là một điểm yếu của chứng minh.
:::

Cận trên trả một phép lấy lũy thừa cho mỗi lượng từ trong một công thức cắt. Cận dưới được lợi một phép lấy lũy thừa cho mỗi lượng từ mà lớp công thức có còn công thức $W$ không cần đến. Hai phía gặp nhau ở $e_{n - 1}$.

::: check chk:frag-functions

1. Lý thuyết $\mathsf{I}\Sigma_n$ đầu tiên chứng minh rằng $F_{\omega^{\omega + 1}}$ toàn phần là lý thuyết nào?
2. Hãy tính $t_0, t_1, t_2, t_3$ cho một phép suy dẫn có chiều cao 3.
3. Vì sao trong phép khử ta dùng $4^{o(h)}$ chứ không dùng $2^{o(h)}$?
4. Giả sử $d$ vẫn còn một phép cắt tự do trên một công thức có $n + 1$ lượng từ. Khi đó chứng minh cho ta cận nào?
:::
