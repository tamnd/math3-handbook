---
title: "Lời giải"
source: content/F10-topos-theory/09-cohen-topos/solutions.md
source_hash: "d08e003a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cotp-opening
Điều kiện $\{2 \mapsto 1, 5 \mapsto 0\}$ cưỡng bức mệnh đề, và mỗi mở rộng của nó vẫn nói rằng $2 \in X$ và $5 \notin X$. Điều kiện $\{2 \mapsto 1\}$ không cưỡng bức mệnh đề lẫn phủ định của nó. Mở rộng $\{2 \mapsto 1, 5 \mapsto 0\}$ cưỡng bức mệnh đề, còn mở rộng $\{2 \mapsto 1, 5 \mapsto 1\}$ không có mở rộng nào cưỡng bức nó. Điều kiện $\{5 \mapsto 1\}$ cưỡng bức phủ định, vì không mở rộng nào của nó nói rằng $5 \notin X$. Mở rộng $\{5 \mapsto 1, 2 \mapsto 1\}$ cưỡng bức “$2 \in X$ hoặc $5 \notin X$”, vì nó cưỡng bức “$2 \in X$”.
:::

::: answer chk:cotp-statement
Đặt $X = \{u_0, \dots, u_{k-1}\}$. Hàm bộ phận $i \mapsto u_i$ với $i < k$ ánh xạ một tập con của $\mathbb{N}$ lên $X$. Đồ thị $R$ của nó là đơn trị, và $u \in X$ khi và chỉ khi $(i, u) \in R$ với một $i$ nào đó. Vậy $\mathrm{C}(X)$ đúng. Với $X = \mathcal{P}(\mathbb{N})$, gọi $S$ là đồ thị của phép chiếu $(u, n) \mapsto u$. Nó đơn trị và xác định trên toàn bộ $X \times \mathbb{N}$. Mỗi $v$ là giá trị tại $(v, 0)$. Vậy $\mathrm{D}(X)$ đúng, và chứng minh không dùng giả thiết nào về $2^{\aleph_0}$.
:::

::: answer chk:cotp-topos
Hợp $\{(b, 1) \mapsto 0, (b, 2) \mapsto 1\}$ là một mở rộng chung. Hai điều kiện kia cho các giá trị khác nhau tại $(b, 1)$, nên không hàm nào chứa cả hai, và chúng không có mở rộng chung. Câu $\forall m \, \exists n \; m < n$ có kiểu hằng và đúng trong $\mathsf{Set}$. Theo phần 4 của @cor:cotp-constants, mỗi điều kiện cưỡng bức nó.
:::

::: answer chk:cotp-generic
Theo phần 3 của @prop:cotp-truth, $p$ cưỡng bức phép tuyển khi và chỉ khi các điều kiện cưỡng bức một trong hai vế là trù mật dưới $p$. Theo phần 1 của @thm:cotp-generic, đó là các điều kiện $r$ với $r(b, 3) = 1$ hoặc $r(b', 3) = 1$. Nếu $p(b, 3) = 1$ hoặc $p(b', 3) = 1$, thì mỗi $r \le p$ là một điều kiện như vậy. Trong trường hợp ngược lại, đặt giá trị $0$ tại các vị trí trong số $(b, 3)$ và $(b', 3)$ mà $p$ không xác định. Kết quả không có mở rộng nào thuộc loại này. Vậy $p$ cưỡng bức phép tuyển khi và chỉ khi $p(b, 3) = 1$ hoặc $p(b', 3) = 1$. Theo phần 4 của @prop:cotp-truth, $p$ cưỡng bức phủ định khi và chỉ khi không mở rộng nào có giá trị $1$ tại một trong hai vị trí, tức là khi $p(b, 3) = p(b', 3) = 0$. Điều kiện rỗng không cưỡng bức câu nào trong hai câu đó, nên câu này không hằng đúng.
:::

::: answer chk:cotp-cardinals
Hai điều kiện $\{x \mapsto i\}$ và $\{y \mapsto k\}$ không tương thích khi và chỉ khi $x = y$ và $i \neq k$. Vậy mọi phần tử của một phản xích các điều kiện như vậy có cùng một vị trí, với các giá trị đôi một khác nhau trong $\{0, 1\}$. Phản xích lớn nhất là $\{x \mapsto 0\}$, $\{x \mapsto 1\}$, với hai phần tử. Đây là cận $2^1$ của phần 1 của @lem:cotp-ccc, nên cận này là chính xác với $n = 1$.
:::

::: answer chk:cotp-failure
Trường hợp $\mathrm{D}(X)$ chỉ dùng $\lvert B \rvert > 2^{\aleph_0}$ ở bước cuối cùng. @thm:cotp-no-epi cho $\lvert B \rvert = \lvert T_{r'} \rvert \le 2^{\aleph_0}$, và điều này mâu thuẫn với cách chọn $B$. Nếu $B$ đếm được, thì bất đẳng thức này đúng, và trường hợp $\mathrm{D}(X)$ không cho mâu thuẫn nào. Trường hợp $\mathrm{C}(X)$ không dùng kích thước của $B$.
:::

::: answer chk:cotp-collapse
Bước “gọi $r$ là một cận dưới của xích” không còn đúng. Lấy $X = g(\hat{b})$. Theo phần 1 của @thm:cotp-generic, một điều kiện quyết định $\hat{n} \in X$ chỉ khi nó xác định tại $(b, n)$. Vậy $r_{n+1}$ xác định tại $(b, 0), \dots, (b, n)$, và một cận dưới của xích sẽ có miền xác định vô hạn. Thật vậy, phần 3 của @thm:cotp-generic chỉ ra rằng $j$ không phải là một toàn cấu trong topos Cohen.
:::

::: answer chk:cotp-filterquotient
Với $\mathcal{F} = \{1\}$, cách chọn duy nhất là $U = 1$, và $1 \times X \cong X$. Hai ánh xạ bằng nhau khi chúng trùng nhau trên $1 \times X$. Vậy $\operatorname{Hom}_{\mathcal{F}}(X, Y) \cong \operatorname{Hom}(X, Y)$, và $\Phi$ là một đẳng cấu phạm trù. Với $\mathcal{F} = \operatorname{Sub}(1)$ ta có $0 \in \mathcal{F}$. Trong một phạm trù đóng Descartes, $0 \times X \cong 0$, nên hai ánh xạ bất kỳ trùng nhau trên $0 \times X$, và $[0, f]$ là một ánh xạ $X \to Y$. Vậy mỗi tập $\operatorname{Hom}_{\mathcal{F}}(X, Y)$ có đúng một phần tử. Mọi vật đều đẳng cấu với nhau, và $\mathcal{E}_{\mathcal{F}}$ là topos tầm thường, trong đó $0 \cong 1$.
:::

::: answer chk:cotp-independence
Cách đọc Tarski của một câu cần một topos có đủ phần tử toàn cục, và @def:etop-etcs cũng vậy. Chứng minh của @thm:cotp-well-pointed dùng phần 2 của @prop:bool-ultrafilter-char: với mỗi $V$ trong $\operatorname{Sub}(1)$, $V$ hoặc $\neg V$ thuộc $\mathcal{F}$. Với một bộ lọc thực sự không phải là siêu lọc, có một $V$ mà cả $V$ lẫn $\neg V$ đều không thuộc $\mathcal{F}$. Theo phần 4 của @thm:cotp-filterquotient, lớp của nó không là $0$ và không là $1$ trong thương, và khi đó thương không có đủ phần tử toàn cục theo phần 2 của @prop:etop-well-pointed. Bản thân topos Cohen hỏng ở hai chỗ. Nó không có đủ phần tử toàn cục, vì $\operatorname{Sub}(1)$ chứa $U_{b, 0}$, mà $U_{b, 0}$ không là $0$ và không là $1$. Vậy nó không phải là một mô hình của ETCS. Các vật của nó cũng tạo thành một lớp thực sự, còn @thm:fnd-soundness nói về các cấu trúc có tập nền là một tập hợp.
:::

## Bài tập

::: solution exr:cotp-first-three
Một phép hội được cưỡng bức ngay tại chính điều kiện đó. Theo phần 1 của @thm:cotp-generic, $p$ cưỡng bức câu khi và chỉ khi $p(b, 0) = p(b, 1) = p(b, 2) = 1$. Theo phần 4 của @prop:cotp-truth, $p$ cưỡng bức phủ định khi và chỉ khi không mở rộng nào của $p$ có ba giá trị này. Nếu $p(b, i) = 0$ với một $i \le 2$ nào đó, thì điều này đúng. Trong trường hợp ngược lại, thêm giá trị $1$ tại các vị trí trong số $(b, 0)$, $(b, 1)$, $(b, 2)$ mà $p$ không xác định, và kết quả cưỡng bức câu. Vậy $p$ cưỡng bức phủ định khi và chỉ khi $p(b, i) = 0$ với một $i \le 2$ nào đó.
:::

::: solution exr:cotp-common-part
Các điều kiện $\{(b, 0) \mapsto 0, (b, 1) \mapsto 0\}$ và $\{(b, 0) \mapsto 0, (b, 1) \mapsto 1\}$ có phần chung $\{(b, 0) \mapsto 0\}$, và chúng khác nhau tại $(b, 1)$. Nếu $r$ mở rộng $p$ và $q$, thì $p \cup q \subseteq r$, nên $p \cup q$ là một hàm. Ngược lại, giả sử $p \cup q$ là một hàm. Nó có miền xác định hữu hạn trong $B \times \mathbb{N}$ và các giá trị trong $\{0, 1\}$. Vậy nó là một điều kiện, và nó mở rộng $p$ và $q$.
:::

::: solution exr:cotp-two-element
Theo phần 3 của @prop:cotp-constant, $L$ bảo toàn các giới hạn hữu hạn và mọi đối giới hạn. Vậy $L(1) \cong 1$, và $\hat{2} = L(1 + 1) \cong L(1) + L(1) \cong 1 + 1$. Topos $\mathsf{Sh}_{\neg\neg}(P)$ là Boole theo @thm:lawt-double-negation, vì tôpô trù mật là $\neg\neg$ (@ex:lawt-poset-not-not). Theo phần 4 của @thm:etop-boolean-forms, $[\top, \bot] \colon 1 + 1 \to \Omega$ là một đẳng cấu. Vậy $\hat{2} \cong \Omega$.
:::

::: solution exr:cotp-equality-truth
Theo phần 1 của @cor:cotp-constants, mỗi điều kiện cưỡng bức $\hat{m} = \hat{n}$ khi $m = n$, và không điều kiện nào cưỡng bức nó khi $m \neq n$. Bây giờ đặt $x = [D, f]$. Theo phần 2 của @thm:intl-kripke-joyal, $p \Vdash x = \hat{3}$ khi và chỉ khi $x|_p = \hat{3}$. Theo phần 1 của @prop:cotp-constant, điều này có nghĩa là $f = 3$ trên một sàng trù mật trên $p$. Các điều kiện $q \le p$ trong $D$ với $f(q) = 3$ là các điều kiện với $q(b, 7) = 1$. Như ở Mục 9.4, chúng trù mật dưới $p$ khi và chỉ khi $p(b, 7) = 1$. Vậy $p \Vdash x = \hat{3}$ khi và chỉ khi $p(b, 7) = 1$.
:::

::: solution exr:cotp-squares
Cố định $m$ và $p$. Theo phần 2 và phần 3 của @cor:cotp-constants, ta phải chỉ ra rằng một số điều kiện là trù mật dưới $p$. Đó là các $r$ cưỡng bức $\hat{m} < \hat{n} \wedge \hat{n} \cdot \hat{n} \in \gamma$ với một $n$ nào đó. Lấy $q \le p$. Chỉ có hữu hạn vị trí $(b, k)$ nằm trong miền xác định của $q$, nên có $n > m$ với $(b, n^2)$ nằm ngoài miền đó. Đặt $r = q \cup \{ (b, n^2) \mapsto 1 \}$. Theo phần 1 của @cor:cotp-constants, $r$ cưỡng bức $\hat{m} < \hat{n}$, và $\hat{n} \cdot \hat{n} = \widehat{n^2}$. Theo phần 1 của @thm:cotp-generic, $r$ cưỡng bức $\widehat{n^2} \in \gamma$.
:::

::: solution exr:cotp-differs
Viết $\theta(n)$ cho $n \in \gamma \Leftrightarrow \neg (n \in \hat{A})$. Như trong @exr:cotp-squares, ta phải tìm, dưới mỗi $q$ và với mỗi $m$, một điều kiện $r$ cưỡng bức $\hat{m} < \hat{n} \wedge \theta(\hat{n})$ với một $n$ nào đó. Lấy $n > m$ với $(b, n)$ nằm ngoài miền xác định của $q$.

Nếu $n \in A$, đặt $r = q \cup \{ (b, n) \mapsto 0 \}$. Theo phần 6 của @cor:cotp-constants, mỗi điều kiện cưỡng bức $\hat{n} \in \hat{A}$, nên không điều kiện nào cưỡng bức $\neg (\hat{n} \in \hat{A})$. Không mở rộng nào của $r$ cưỡng bức $\hat{n} \in \gamma$, theo phần 1 của @thm:cotp-generic. Theo phần 4 của @prop:cotp-truth, $r$ cưỡng bức cả hai phép kéo theo của $\theta(\hat{n})$, vì không mở rộng nào cưỡng bức tiền đề nào trong hai tiền đề đó.

Nếu $n \notin A$, đặt $r = q \cup \{ (b, n) \mapsto 1 \}$. Mỗi mở rộng của $r$ cưỡng bức $\hat{n} \in \gamma$, và mỗi điều kiện cưỡng bức $\neg (\hat{n} \in \hat{A})$ theo phần 6 của @cor:cotp-constants. Vậy mỗi mở rộng cưỡng bức cả hai vế của $\theta(\hat{n})$, và $r$ cưỡng bức $\theta(\hat{n})$. Trong cả hai trường hợp, $r$ cưỡng bức $\hat{m} < \hat{n}$.
:::

::: solution exr:cotp-seventeen
Mười bảy điều kiện, mỗi điều kiện có bốn vị trí, không tạo thành một phản xích, vì phần 1 của @lem:cotp-ccc cho phép nhiều nhất $2^4 = 16$ phần tử. Vậy có hai điều kiện trong số đó tương thích. Với khẳng định thứ hai, lấy $16$ hàm từ $\{(b, 0), (b, 1), (b, 2), (b, 3)\}$ vào $\{0, 1\}$. Chúng có cùng miền xác định, nên hai hàm khác nhau thì khác nhau tại một vị trí chung, và chúng không tương thích. Vậy cận $2^n$ là chính xác.
:::

::: solution exr:cotp-no-epi-reals
Giả sử rằng $e \colon \hat{\mathbb{N}} \to \hat{\mathbb{R}}$ là một toàn cấu. Theo phần 2 của @prop:intl-mono-epi, $\forall y \, \exists x \; e(x) = y$ là hằng đúng. Áp dụng @thm:cotp-no-epi với $r = \varnothing$, $S = \mathbb{N}$, $Y = \hat{\mathbb{R}}$, họ $y_t = \hat{t}$ với $t \in T = \mathbb{R}$, và $\psi(x, y) = (e(x) = y)$. Theo phần 1 của @cor:cotp-constants, không điều kiện nào cưỡng bức $\hat{t} = \hat{t}'$ với $t \neq t'$. Công thức $\psi$ là đơn trị, theo các quy tắc của đẳng thức và @thm:intl-soundness. Theo phần 4 của @prop:cotp-truth, $\varnothing$ cưỡng bức $\exists x \; e(x) = \hat{t}$ với mỗi $t$. Vậy $T_\varnothing = \mathbb{R}$, và $2^{\aleph_0} = \lvert \mathbb{R} \rvert \le \aleph_0 \cdot \aleph_0 = \aleph_0$. Điều này mâu thuẫn với định lý Cantor.
:::

::: solution exr:cotp-no-atom
Các phần tử của $\operatorname{Sub}(1)$ là các tập dưới chính quy, sắp thứ tự theo phép bao hàm, và phép giao là giao của các tập. Trước hết, ${\downarrow} q$ là chính quy với mỗi điều kiện $q$. Giả sử ${\downarrow} q$ trù mật dưới $s$, và giả sử rằng $s \not\le q$. Nếu $s$ và $q$ không tương thích, thì chính $s$ không có mở rộng nào trong ${\downarrow} q$. Trong trường hợp ngược lại, có một vị trí thuộc miền xác định của $q$ nằm ngoài miền xác định của $s$. Gán cho vị trí đó giá trị kia, và mở rộng thu được của $s$ không tương thích với $q$. Cả hai trường hợp đều không thể xảy ra, nên $s \in {\downarrow} q$.

Lấy $U \neq 0$ chính quy, và lấy $p \in U$. Lấy một vị trí $(b, n)$ nằm ngoài miền xác định của $p$, và đặt $q_i = p \cup \{ (b, n) \mapsto i \}$. Các tập dưới ${\downarrow} q_0$ và ${\downarrow} q_1$ là chính quy, khác rỗng và rời nhau, vì $q_0$ và $q_1$ không tương thích. Cả hai đều nằm trong $U$, vì $U$ là một tập dưới. Vậy $0 < {\downarrow} q_0 < U$, và $U$ không phải là một nguyên tử.

Gọi $\mathcal{F}$ là tập các $V \ge u$, và giả sử rằng nó là một siêu lọc. Khi đó $u \neq 0$, vì $\mathcal{F}$ là thực sự. Lấy $v$ với $0 < v < u$. Khi đó $v \notin \mathcal{F}$. Nếu $\neg v \in \mathcal{F}$, thì $u \le \neg v$, và $v = v \wedge u \le v \wedge \neg v = 0$, điều này sai. Điều này mâu thuẫn với phần 2 của @prop:bool-ultrafilter-char.
:::

::: solution exr:cotp-principal
Một vật con của $1$ trong $\mathsf{Set}^I$ là một họ các tập con của $1$, nên $\operatorname{Sub}(1) \cong \mathcal{P}(I)$. Vật $U_X$ có thành phần $X_i$ tại $i \in U$ và $\varnothing$ tại $i \notin U$. Định nghĩa $\Psi \colon \mathcal{E}_{\mathcal{F}} \to \mathsf{Set}$ bởi $\Psi(X) = X_{i_0}$ và $\Psi [U, f] = f_{i_0}$. Ở đây $i_0 \in U$, nên thành phần của $U \times X$ tại $i_0$ là $1 \times X_{i_0} \cong X_{i_0}$. Nếu $f$ và $g$ trùng nhau trên $W \times X$ với $W \in \mathcal{F}$, thì $i_0 \in W$ và $f_{i_0} = g_{i_0}$. Vậy $\Psi$ được định nghĩa tốt, và công thức của các hợp thành chỉ ra rằng nó là một hàm tử.

$\Psi$ là trung thành: nếu $f_{i_0} = g_{i_0}$, thì $f$ và $g$ trùng nhau trên $W \times X$ với $W = \{ i_0 \}$, vì các thành phần khác của $W \times X$ là rỗng. $\Psi$ là đầy: với $h \colon X_{i_0} \to Y_{i_0}$, đặt $U = \{ i_0 \}$, và gọi $f \colon U \times X \to Y$ là ánh xạ có thành phần $h$ tại $i_0$ và các ánh xạ rỗng ở các chỗ khác. Khi đó $\Psi [U, f] = h$. Mỗi tập $S$ là ảnh qua $\Psi$ của họ hằng bằng $S$. Vậy $\Psi$ là một phép tương đương.
:::

::: solution exr:cotp-keep-omega1
Giả sử rằng $e \colon \hat{\mathbb{N}} \to \hat{\omega}_1$ là một toàn cấu. Mọi kết quả của Mục 9.3, trừ phần 4 của @prop:cotp-constant, đúng với tập sắp thứ tự bộ phận làm sụp. Đặt $q_0 = \varnothing$. Theo phần 2 của @prop:cotp-constant, có $q_{n+1} \le q_n$ với $e(\hat{n})|_{q_{n+1}} = \hat{\alpha}_n$ với một $\alpha_n < \omega_1$ nào đó. Tập sắp thứ tự bộ phận làm sụp là $\sigma$-đóng, nên xích có một cận dưới $r$. Đặt $\beta = \sup_n \alpha_n + 1$. Nó là một hợp đếm được các tập đếm được, nên nó đếm được theo @thm:crd-union-bound, và $\beta < \omega_1$.

Theo phần 2 của @prop:intl-mono-epi, $\forall y \, \exists x \; e(x) = y$ là hằng đúng, nên $r \Vdash \exists x \; e(x) = \hat{\beta}$. Theo phần 3 của @cor:cotp-constants, có $r' \le r$ và $n$ với $r' \Vdash e(\hat{n}) = \hat{\beta}$, nên $e(\hat{n})|_{r'} = \hat{\beta}$. Vì $r' \le q_{n+1}$, cũng có $e(\hat{n})|_{r'} = \hat{\alpha}_n$. Vậy $\hat{\alpha}_n = \hat{\beta}$ tại $r'$, với $\alpha_n < \beta$. Điều này mâu thuẫn với phần 2 của @prop:cotp-constant.
:::

::: solution exr:cotp-collapse-omega1
Mọi kết quả của Mục 9.3, trừ phần 4 của @prop:cotp-constant, đúng với $Q$. Với $n \in \mathbb{N}$ và $\alpha < \omega_1$, đặt $U_{n, \alpha} = \{ p : p(n) = \alpha \}$. Nó trù mật dưới $q$ khi và chỉ khi $q(n) = \alpha$. Thật vậy, nếu $q(n)$ không xác định, thì $q \cup \{ n \mapsto \beta \}$ với $\beta \neq \alpha$ không có mở rộng nào trong $U_{n, \alpha}$. Vậy $U_{n, \alpha}$ là chính quy. Như ở Mục 9.4, các giá trị chân lý này cho một vật con $E \rightarrowtail \hat{\mathbb{N}} \times \hat{\omega}_1$ với $p \Vdash \langle \hat{n}, \hat{\alpha} \rangle \in E$ khi và chỉ khi $p(n) = \alpha$.

Ta chứng minh rằng $\forall x \, \exists ! y \; \langle x, y \rangle \in E$ là hằng đúng. Theo phần 6 của @prop:cotp-truth và phần 2 của @cor:cotp-constants, chỉ cần xét $x = \hat{n}$. Về sự tồn tại, các điều kiện xác định tại $n$ là trù mật, và mỗi điều kiện $r$ như vậy cưỡng bức $\langle \hat{n}, \widehat{r(n)} \rangle \in E$. Theo phần 3 của @cor:cotp-constants, mỗi điều kiện cưỡng bức $\exists y \; \langle \hat{n}, y \rangle \in E$. Về tính duy nhất, phần 2 của @cor:cotp-constants chỉ để lại các cặp $\hat{\alpha}$, $\hat{\beta}$. Một điều kiện cưỡng bức $\langle \hat{n}, \hat{\alpha} \rangle \in E$ và $\langle \hat{n}, \hat{\beta} \rangle \in E$ có giá trị $\alpha = \beta$ tại $n$, nên nó cưỡng bức $\hat{\alpha} = \hat{\beta}$. Phần 4 của @prop:cotp-truth cho phép kéo theo.

Theo @thm:intl-unique-choice, $E$ là đồ thị của một ánh xạ $e \colon \hat{\mathbb{N}} \to \hat{\omega}_1$. Với mỗi $\alpha$ và mỗi $q$, lấy $n$ nằm ngoài miền xác định hữu hạn của $q$, và đặt $r = q \cup \{ n \mapsto \alpha \}$. Khi đó $r$ cưỡng bức $\langle \hat{n}, \hat{\alpha} \rangle \in E$, nên nó cưỡng bức $e(\hat{n}) = \hat{\alpha}$. Theo phần 2 và phần 3 của @cor:cotp-constants, $\forall y \, \exists x \; e(x) = y$ là hằng đúng, và $e$ là một toàn cấu theo phần 2 của @prop:intl-mono-epi. Chứng minh của @exr:cotp-keep-omega1 không còn đúng với $Q$, vì một xích các điều kiện hữu hạn không nhất thiết có một cận dưới.
:::

::: solution exr:cotp-not-boolean-quotient
Một vật con của tập một điểm $1$ là $\varnothing$ hoặc $1$, và cả hai đều đóng với ánh xạ đã cho. Vậy $\operatorname{Sub}(1) = \{0, 1\}$, và $\{1\}$ là bộ lọc thực sự duy nhất, nên nó là một siêu lọc. Với $\mathcal{F} = \{1\}$, cách chọn duy nhất là $U = 1$, và hai ánh xạ bằng nhau khi chúng trùng nhau trên $1 \times X \cong X$. Vậy $\Phi \colon \mathcal{E} \to \mathcal{E}_{\{1\}}$ là một đẳng cấu phạm trù. Vậy ta xét $\mathcal{E}$.

Đặt $X = \mathbb{N}$ với phép lấy số kế tiếp $s$. Cả $1_X$ lẫn $s$ đều giao hoán với $s$, nên chúng là các ánh xạ $X \to X$ của $\mathcal{E}$, và chúng khác nhau. Một ánh xạ $1 \to X$ là một điểm bất động của $s$, và $s$ không có điểm bất động nào. Vậy không phần tử toàn cục nào phân biệt $1_X$ và $s$, và $\mathcal{E}$ không có đủ phần tử toàn cục.

Topos $\mathcal{E}$ có một vật số tự nhiên theo @prop:etop-nno-grothendieck. Giả thiết không thỏa mãn là tiên đề chọn ngoại tại. Thật vậy, theo @thm:intl-diaconescu, tiên đề chọn sẽ làm cho $\mathcal{E}$ là Boole. Nhưng vật con $A = \{1, 2, \dots\}$ của $X$ không có phần bù: một phần bù sẽ phải là $\{0\}$, và $\{0\}$ không đóng với $s$.
:::

::: solution exr:cotp-lean-antichain
Ta lấy các vị trí là một kiểu hữu hạn `α`. Điều này không làm mất tính tổng quát: trong phần 1 của @lem:cotp-ccc chỉ hợp hữu hạn $E$ của các miền xác định là quan trọng. Một cặp `(d, f)` là một điều kiện với miền xác định `d`, và `f` bên ngoài `d` không đóng vai trò gì. Chứng minh là chứng minh của @lem:cotp-ccc. Gọi $k$ là số vị trí. Một điều kiện có $n$ vị trí có ít nhất $2^{k - n}$ mở rộng toàn phần, qua một đơn ánh từ các hàm trên các vị trí còn trống. Các điều kiện không tương thích có các tập mở rộng rời nhau. Lấy tổng ta được $\lvert S \rvert \cdot 2^{k - n} \le 2^k$, và ta chia cho $2^{k - n}$.

Chúng tôi đã biên dịch tệp này với Mathlib trên máy thử nghiệm của chúng tôi.

```lean
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-- A condition is a finite domain `d` with values `f` on it; the values of
`f` off `d` play no role. Two conditions are incompatible when they differ
at a common place. -/
def Incompat {α : Type*} (c c' : Finset α × (α → Bool)) : Prop :=
  ∃ x ∈ c.1, x ∈ c'.1 ∧ c.2 x ≠ c'.2 x

theorem antichain_card_le {α : Type*} [Fintype α] [DecidableEq α] (n : ℕ)
    (S : Finset (Finset α × (α → Bool)))
    (hn : ∀ c ∈ S, c.1.card = n)
    (hS : (S : Set (Finset α × (α → Bool))).Pairwise Incompat) :
    S.card ≤ 2 ^ n := by
  classical
  -- the total functions that extend a condition
  let ext : Finset α × (α → Bool) → Finset (α → Bool) := fun c =>
    Finset.univ.filter (fun g => ∀ x ∈ c.1, g x = c.2 x)
  rcases S.eq_empty_or_nonempty with h | ⟨c₀, hc₀⟩
  · simp [h]
  set k := Fintype.card α
  have hnk : n ≤ k := by
    rw [← hn c₀ hc₀]; exact Finset.card_le_univ _
  -- each condition has at least 2^(k-n) extensions
  have hext : ∀ c ∈ S, 2 ^ (k - n) ≤ (ext c).card := by
    intro c hc
    let F : ({x // x ∉ c.1} → Bool) → (α → Bool) := fun h x =>
      if hx : x ∈ c.1 then c.2 x else h ⟨x, hx⟩
    have hF : Function.Injective F := by
      intro h h' e
      funext y
      have := congrFun e y.1
      simpa [F, y.2] using this
    have hcard : Fintype.card ({x // x ∉ c.1} → Bool) = 2 ^ (k - n) := by
      rw [Fintype.card_fun, Fintype.card_bool, Fintype.card_subtype_compl,
        Fintype.card_coe, hn c hc]
    rw [← hcard, ← Finset.card_univ]
    calc (Finset.univ : Finset ({x // x ∉ c.1} → Bool)).card
        = (Finset.univ.image F).card := (Finset.card_image_of_injective _ hF).symm
      _ ≤ (ext c).card := by
          apply Finset.card_le_card
          intro g hg
          obtain ⟨h, -, rfl⟩ := Finset.mem_image.mp hg
          simp only [ext, Finset.mem_filter, Finset.mem_univ, true_and]
          intro x hx
          simp [F, hx]
  -- incompatible conditions have disjoint sets of extensions
  have hdisj : (S : Set (Finset α × (α → Bool))).PairwiseDisjoint ext := by
    intro c hc c' hc' hne
    rw [Function.onFun, Finset.disjoint_left]
    intro g hg hg'
    obtain ⟨x, hx, hx', hne'⟩ := hS hc hc' hne
    simp only [ext, Finset.mem_filter, Finset.mem_univ, true_and] at hg hg'
    exact hne' ((hg x hx).symm.trans (hg' x hx'))
  have hsum : S.card * 2 ^ (k - n) ≤ 2 ^ k := by
    calc S.card * 2 ^ (k - n) = ∑ _c ∈ S, 2 ^ (k - n) :=
          (Finset.sum_const_nat (fun _ _ => rfl)).symm
      _ ≤ ∑ c ∈ S, (ext c).card := Finset.sum_le_sum hext
      _ = (S.biUnion ext).card := (Finset.card_biUnion hdisj).symm
      _ ≤ (Finset.univ : Finset (α → Bool)).card := Finset.card_le_univ _
      _ = 2 ^ k := by simp [k]
  have hk : 2 ^ k = 2 ^ n * 2 ^ (k - n) := by
    rw [← pow_add, Nat.add_sub_cancel' hnk]
  rw [hk] at hsum
  exact Nat.le_of_mul_le_mul_right hsum (Nat.two_pow_pos _)
```
:::

::: solution exr:cotp-symmetry
*1.* Ánh xạ $\pi$ giữ nguyên miền xác định và thay đổi nhiều nhất một giá trị, nên $\pi p$ là một điều kiện, và $\pi \pi p = p$. Nếu $q \supseteq p$, thì $q$ và $p$ thay đổi theo cùng một cách tại $(b_2, m)$ khi $p$ xác định tại đó, nên $\pi q \supseteq \pi p$. Vậy $\pi$ là một tự đẳng cấu thứ tự với $\pi \pi = 1$.

*2.* Với một tiền bó $F$, đặt $(\pi^* F)(p) = F(\pi p)$, với các phép hạn chế của $F$. Một sàng $D$ trên $p$ trù mật dưới $p$ khi và chỉ khi $\pi(D)$ trù mật dưới $\pi p$, vì $\pi$ giữ thứ tự. Một họ tương thích cho $\pi^* F$ trên $D$ là một họ tương thích cho $F$ trên $\pi(D)$. Vậy $\pi^*$ gửi các bó tới các bó. Vì $\pi^* \pi^* = 1$, nó là một đẳng cấu từ phạm trù $\mathsf{Sh}_{\neg\neg}(P)$ lên chính nó. Một đẳng cấu như vậy đưa các tích, $\Omega$ và các vật tập lũy thừa cùng các quan hệ thuộc của chúng tới các cấu trúc cùng loại.

Một phần tử $x \in X(p)$ là một phần tử của $\pi^* X$ tại $\pi p$, vì $(\pi^* X)(\pi p) = X(p)$. Ta chứng minh bằng quy nạp theo $\phi$ rằng $p \Vdash \phi(x)$ khi và chỉ khi $\pi p \Vdash \phi^*(x)$. Với các công thức nguyên tử, $x \in R(p)$ khi và chỉ khi $x \in (\pi^* R)(\pi p)$, và đẳng thức cũng vậy. Một phép hội được cưỡng bức ngay tại chính điều kiện đó. Các mục cho $\vee$ và $\exists$ trong @prop:cotp-truth dùng tính trù mật dưới $p$, và $\pi$ giữ tính chất này. Các mục cho $\Rightarrow$, $\neg$ và $\forall$ dùng các mở rộng $q \le p$ và các phần tử của $X(q)$. Đó là các mở rộng $\pi q \le \pi p$ và các phần tử của $(\pi^* X)(\pi q)$.

*3.* Ta có $\pi^* (\Delta S) = \Delta S$. Ánh xạ $[D, f] \mapsto [\pi(D), f \pi]$ là một đẳng cấu $\pi^* \hat{S} \cong \hat{S}$ theo phần 1 của @prop:cotp-constant. Nó gửi $\hat{s}$ tới $\hat{s}$, nó giao hoán với các ánh xạ $L(f)$ và giữ các vật con $L(R)$. Vậy nó đưa $\phi^*$ về $\phi$. Các vật tập lũy thừa là duy nhất sai khác một đẳng cấu duy nhất tôn trọng quan hệ thuộc, nên $\pi^*(P\hat{\mathbb{N}}) \cong P\hat{\mathbb{N}}$. Qua đẳng cấu này, phần tử toàn cục $g(\hat{b})$ tương ứng với $u$ mà $p \Vdash \hat{n} \in u$ khi và chỉ khi $\pi p \Vdash \hat{n} \in g(\hat{b})$, tức là khi $(\pi p)(b, n) = 1$. Với $b \neq b_2$, điều này là $p(b, n) = 1$. Theo phần 2 của @cor:cotp-constants và tính ngoại diên (phần 2 của @prop:intl-comprehension), $u = g(\hat{b})$. Với $b = b_2$ ta được $\gamma'$, với $p \Vdash \hat{m} \in \gamma'$ khi và chỉ khi $p(b_2, m) = 0$.

*4.* Đặt $\gamma_i = g(\hat{b}_i)$, và giả sử rằng $q$ cưỡng bức $\forall u \, ( \phi(u, \gamma_1) \Leftrightarrow u = \gamma_2 )$. Lấy $m$ với $(b_2, m)$ nằm ngoài miền xác định của $q$. Khi đó $\pi q = q$, nên theo bước 2 và bước 3, $q$ cưỡng bức $\forall u \, ( \phi(u, \gamma_1) \Leftrightarrow u = \gamma' )$. Với $u = \gamma_2$, câu thứ nhất cho $q \Vdash \phi(\gamma_2, \gamma_1)$, và câu thứ hai cho $q \Vdash \gamma_2 = \gamma'$. Đặt $r = q \cup \{ (b_2, m) \mapsto 1 \}$. Theo phần 1 của @thm:cotp-generic, $r \Vdash \hat{m} \in \gamma_2$, nên $r \Vdash \hat{m} \in \gamma'$. Theo bước 3, điều này đòi hỏi $r(b_2, m) = 0$, mà điều đó sai.
:::
