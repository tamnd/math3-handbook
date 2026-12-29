---
title: "Lời giải"
source: content/F10-topos-theory/01-presheaf-categories/solutions.md
source_hash: "1003ebbe"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pshf-opening
1. Hãy dùng xích $[3]$ với giai đoạn $2$ là ngày thứ nhất. Các tập là bốn tên, rồi ba mục, rồi lại ba mục ấy, và ánh xạ thứ hai là ánh xạ đồng nhất. Các thành viên là Ann và Bo, rồi các mục của Ann và Bo và của Cy, rồi cả ba mục. Nếu hỏi vào ngày thứ nhất, có bốn câu trả lời: bây giờ, từ ngày thứ hai trở đi, từ ngày thứ ba trở đi, và không bao giờ. Ann nhận “bây giờ”, Cy nhận “từ ngày thứ hai trở đi”, và Dee nhận “từ ngày thứ ba trở đi”.
2. Các mục của Ann và Bo bằng nhau vào ngày thứ hai và khác nhau vào ngày thứ nhất. Vậy câu trả lời là “không phải bây giờ, nhưng ngày mai thì có”.
3. Các thành viên tạo thành một phần của mỗi tập, và ánh xạ đưa thành viên tới thành viên. Vậy một thành viên vẫn là thành viên. Nếu người ta có thể rời câu lạc bộ, thì các thành viên của hai ngày chỉ là hai tập con không có điều kiện nào. Khi đó các ngày mà một tên là thành viên không nhất thiết chứa các ngày về sau. Ba câu trả lời không còn mô tả mọi trường hợp.
:::

::: answer chk:pshf-varying-sets
1. $P(1) = \{\mathrm{Ann}, \mathrm{Bo}, \mathrm{Cy}, \mathrm{Dee}\}$ và $P(0) = \{\mathrm{AB}, \mathrm{Cy}, \mathrm{Dee}\}$, trong đó $\mathrm{AB}$ là mục của người có hai tên. Phép hạn chế dọc theo $f \colon 0 \to 1$ đưa Ann và Bo tới $\mathrm{AB}$, Cy tới Cy và Dee tới Dee. Các thành viên là $\{\mathrm{Ann}, \mathrm{Bo}\} \subseteq P(1)$ và $\{\mathrm{AB}, \mathrm{Cy}\} \subseteq P(0)$.
2. $(sr)(tr) = s(rt)r = s 1_V r = sr$, và $(tr)(sr) = t(rs)r = tr$.
3. $\mathsf{y}(\ast)$ là tập $\{1, e\}$ với $x \cdot m = xm$. Vậy $1 \cdot e = e$ và $e \cdot e = e$: phần tử $e$ đưa cả hai phần tử tới $e$.
4. Theo bổ đề Yoneda, các ánh xạ $\mathsf{y}(E) \to X$ là các cạnh của $X$, và các ánh xạ $\mathsf{y}(V) \to X$ là các đỉnh của nó. Vậy có đúng một ánh xạ mỗi loại. Ánh xạ thứ nhất đưa $1_E$ tới khuyên và đưa $s$ và $t$ tới đỉnh.
:::

::: answer chk:pshf-by-stages
1. Các đỉnh là bốn cặp của $s$ và $t$. Các cạnh là các cặp cạnh, nên có một cạnh $(1_E, 1_E)$ từ $(s, s)$ tới $(t, t)$. Các đỉnh $(s, t)$ và $(t, s)$ không có cạnh nào.
2. Một phần tử toàn cục là một đỉnh có một khuyên tại nó. Đồ thị có hai khuyên, nên nó có hai phần tử toàn cục.
3. Các đồ thị con là $\varnothing$, $\{s\}$, $\{t\}$, $\{s, t\}$ và toàn bộ $\mathsf{y}(E)$. Chỉ $\varnothing$ và $\mathsf{y}(E)$ có phần bù là một đồ thị con. Ví dụ, phần bù của $\{s\}$ chứa cạnh nhưng không chứa nguồn $s$ của cạnh ấy.
4. Không. Theo phần 1 của @prop:pshf-mono-epi, một đơn cấu là đơn ánh tại mỗi giai đoạn, cả tại giai đoạn $V$.
:::

::: answer chk:pshf-sieves
1. Trên $0$: $\varnothing$ và $\{0\}$. Trên $1$: $\varnothing$, $\{0\}$ và $\{0, 1\}$. Trên $2$: $\varnothing$, $\{0\}$, $\{0, 1\}$ và $\{0, 1, 2\}$.
2. Các sàng là các iđêan phải $\varnothing$, $\{e\}$ và $M$. Khi đó $e^* \varnothing = \varnothing$, $e^* \{e\} = \{m : em = e\} = M$ và $e^* M = M$.
3. Chỉ giá trị của $a$ thay đổi. Nó trở thành sàng của cả ba mũi tên. Các cạnh $b$ và $c$ vẫn chỉ có một đầu mút trong $A$.
4. $f^* \varnothing = \{ g : fg \in \varnothing \}$, và không có mũi tên nào nằm trong tập rỗng.
:::

::: answer chk:pshf-omega-examples
1. Một sàng $S$ trên $2$ hạn chế về giai đoạn $d$ thành $S \cap \{0, \dots, d\}$. Về giai đoạn $1$: $\{0, 1, 2\}$ và $\{0, 1\}$ đi tới $\{0, 1\}$, còn $\{0\}$ và $\varnothing$ giữ nguyên. Về giai đoạn $0$: ba sàng khác rỗng đi tới $\{0\}$, và $\varnothing$ giữ nguyên.
2. Với $x \ne 1$ ta có $xm = x$ với mỗi $m$. Vậy mỗi tập con của $\{a, b\}$ là một iđêan phải, và một iđêan phải chứa $1$ là $M$. Các sàng là $\varnothing$, $\{a\}$, $\{b\}$, $\{a, b\}$ và $M$, tất cả là năm sàng.
3. Đỉnh đi tới $\top$. Cả hai đầu mút của khuyên nằm trong $A$, nhưng khuyên thì không. Vậy $\chi_A$ đưa khuyên tới khuyên $\{s, t\}$ của $\Omega$.
:::

::: answer chk:pshf-exponentials
1. Nếu $P$ có một phần tử tại mỗi giai đoạn, thì $P = 1$ và $P^P = 1$: một phần tử tại mỗi giai đoạn. Trong trường hợp thứ hai, một ánh xạ $P \to P$ phải đưa $p_0 = p \cdot f$ tới $p_0$, và nó có thể đưa $p_0'$ tới phần tử nào cũng được. Vậy $P^P(1)$ có hai phần tử. $P^P(0)$ là tập của cả bốn hàm $P(0) \to P(0)$.
2. Ở đây $\mathsf{y}(\ast) = G$. Tính tự nhiên của $\theta \colon G \times P \to Q$ nói rằng $\theta(gh, x \cdot h) = \theta(g, x) \cdot h$. Vậy $\theta(g, x) = \theta(1, x \cdot g^{-1}) \cdot g$, và $\theta$ được xác định bởi hàm $\varphi(x) = \theta(1, x)$. Ngược lại, mỗi $\varphi$ cho một $\theta$ tự nhiên theo công thức này. Phép hạn chế là $(\theta \cdot g)(h, x) = \theta(gh, x)$, nên $(\varphi \cdot g)(x) = \theta(g, x) = \varphi(x \cdot g^{-1}) \cdot g$.
3. Nguồn của một cạnh $\theta$ là hàm $j \mapsto \theta(0, j)$. Hàm này đưa $0$ tới $\theta(0, 0) = 0$. Vậy nó không bao giờ là $c_1$ hay $w$.
:::

::: answer chk:pshf-heyting
1. Các tiền bó con tạo thành xích $\varnothing < \{0\} < \{0, 1\} < \{0, 1, 2\}$. Mỗi tiền bó con khác rỗng chứa giai đoạn $0$, và mỗi phần tử hạn chế về giai đoạn $0$. Vậy $\neg A = \varnothing$ với $A \ne \varnothing$, và $\neg \varnothing = P$. Do đó $\neg\neg A = P$ với $A \ne \varnothing$, và $\neg\neg \varnothing = \varnothing$.
2. $\neg b \wedge a \le \neg b \wedge b = 0$. Vậy $\neg b \le (a \Rightarrow 0) = \neg a$.
3. Lấy $A = \{s\}$. Khi đó $\neg A = \{t\}$, vì cạnh hạn chế về $s$. Ngoài ra $\neg\neg A = \{s\}$, nhưng $A \vee \neg A = \{s, t\}$ không có cạnh nào.
:::

::: answer chk:pshf-slices
1. Các vật của $\operatorname{el}(1)$ là các cặp $(c, \ast)$, và mỗi mũi tên $f \colon d \to c$ là một mũi tên $(d, \ast) \to (c, \ast)$. Vậy $\operatorname{el}(1) \cong \mathcal{C}$. Mỗi tiền bó có đúng một ánh xạ vào $1$, và thớ duy nhất của nó trên $\ast$ tại $c$ là $X(c)$. Vậy phép tương đương là $\mathsf{PSh}(\mathcal{C})/1 \simeq \mathsf{PSh}(\mathcal{C})$.
2. Các vật là các phần tử $g \in G$. Một mũi tên $h \colon g' \to g$ là một $h$ với $gh = g'$, nên $h = g^{-1}g'$ là mũi tên duy nhất. Vậy $\operatorname{el}(P)$ tương đương với phạm trù có một vật và một mũi tên, và $\mathsf{PSh}(\mathcal{C})/P \simeq \mathsf{Set}$. Một $G$-tập trên $G$ là $F \times G$, với $G$ tác động lên thừa số thứ hai, trong đó $F$ là thớ trên $1$.
3. Gọi các đỉnh là $u$ và $v$, với các cạnh $e \colon u \to v$ và $e' \colon v \to u$. Khi đó $s$ và $t$ cho các mũi tên từ $(V, u)$ tới $(E, e)$ và $(E, e')$, và cũng vậy từ $(V, v)$. Một đồ thị trên nó có hai loại đỉnh. Mỗi cạnh đi từ một loại tới loại kia, theo một trong hai chiều. Đó là một đồ thị cùng một phép tô hai màu đã chọn cho các đỉnh của nó, tức là một đồ thị hai phía cùng hai phần của nó.
:::

::: answer chk:pshf-change-of-base
1. $i^* X = X(E)$ là tập các cạnh. $i^* \mathsf{y}(V) = \varnothing$ và $i^* \mathsf{y}(E) = \{1_E\}$. Vậy $i_* S$ có một đỉnh, đó là ánh xạ duy nhất $\varnothing \to S$, và một khuyên cho mỗi phần tử của $S$.
2. $\Delta S$ là $S$ trong cả hai ngày cùng ánh xạ đồng nhất. $\Gamma(P) = P(1)$ là tập bốn tên của hôm nay, và $\pi_0(P) = P(0)$ là tập ba mục của ngày mai.
3. $\Gamma$ là một liên hợp phải, và các liên hợp phải bảo toàn mọi giới hạn theo @thm:adj-preserves-limits, nên bảo toàn cả các tích. $\pi_0$ là một liên hợp trái, nên theo mệnh đề đối ngẫu nó bảo toàn các đối giới hạn và các đối tích.
:::

## Bài tập

::: solution exr:pshf-chain-four
Giai đoạn $c$ có $c + 2$ sàng $\{0, \dots, k - 1\}$ với $0 \le k \le c + 1$.

1. Trên $0$: $\varnothing$, $\{0\}$.
2. Trên $1$: $\varnothing$, $\{0\}$, $\{0, 1\}$.
3. Trên $2$: $\varnothing$, $\{0\}$, $\{0, 1\}$, $\{0, 1, 2\}$.
4. Trên $3$: $\varnothing$, $\{0\}$, $\{0, 1\}$, $\{0, 1, 2\}$, $\{0, 1, 2, 3\}$.

Các giai đoạn $3, 2, 1, 0$ là các ngày thứ nhất tới thứ tư. Tại giai đoạn $3$, sàng $\{0, 1, 2, 3\}$ có nghĩa là “bây giờ”, và $\{0, 1, 2\}$ có nghĩa là “từ ngày thứ hai trở đi”. Tiếp theo, $\{0, 1\}$ có nghĩa là “từ ngày thứ ba trở đi”, $\{0\}$ có nghĩa là “vào ngày cuối cùng”, và $\varnothing$ có nghĩa là “không bao giờ”. Phép hạn chế về giai đoạn $1$ lấy giao với $\{0, 1\}$. Ba giá trị đầu trở thành $\{0, 1\}$, tức là “bây giờ”. Giá trị $\{0\}$ giữ nguyên, và bây giờ nó có nghĩa là “ngày mai”. Giá trị $\varnothing$ giữ nguyên.
:::

::: solution exr:pshf-triangle-regular
Theo phần văn bản sau @fig:pshf-negation, $\neg\neg A$ có các đỉnh của $A$ và mọi cạnh có cả hai đầu mút trong $A$. Vậy $\neg\neg A = A$ khi và chỉ khi $A$ chứa mỗi cạnh nối hai đỉnh của nó. Với mỗi tập $W$ các đỉnh có đúng một đồ thị con như thế, đồ thị con có mọi cạnh nối các đỉnh của $W$. Tam giác có $2^3 = 8$ tập các đỉnh.

Về số 18: một đồ thị con là một tập $W$ các đỉnh cùng một số cạnh nối các đỉnh ấy. Một tập không có đỉnh nào, và ba tập có một đỉnh và không có cạnh nối nào. Ba tập có hai đỉnh với một cạnh nối chúng, và một tập có cả ba đỉnh với ba cạnh. Ta được $1 + 3 + 3 \cdot 2 + 2^3 = 18$. Phép thử `TestTriangle` của gói kiểm tra số 8.
:::

::: solution exr:pshf-endomap
Một tiền bó $X$ trên $\mathbb{N}$ cho ánh xạ $\sigma(x) = x \cdot 1$. Quy tắc $x \cdot (m + n) = (x \cdot m) \cdot n$ cho $x \cdot n = \sigma^n(x)$ bằng quy nạp. Ngược lại, mỗi ánh xạ $\sigma$ cho tác động $x \cdot n = \sigma^n(x)$, và tác động này tuân theo cả hai quy tắc. Một ánh xạ giữa các tiền bó là một ánh xạ $\alpha$ với $\alpha \sigma = \sigma \alpha$.

Tiền bó $\mathsf{y}(\ast)$ là $\mathbb{N}$ với $n \cdot m = n + m$, nên $\sigma(n) = n + 1$. Hình vẽ của nó là tia $0 \to 1 \to 2 \to 3 \to \cdots$, với một mũi tên từ $n$ tới $\sigma(n)$.
:::

::: solution exr:pshf-omega-global
Theo @thm:pshf-classifier, các ánh xạ $1 \to \Omega$ tương ứng với các đồ thị con của $1$. Đồ thị $1$ có một đỉnh $v$ và một khuyên $\ell$. Các đồ thị con của nó là $\varnothing$, $\{v\}$ và $\{v, \ell\}$. Nếu tính trực tiếp, một phần tử toàn cục của $\Omega$ là một đỉnh của $\Omega$ có một khuyên tại nó. Đó là khuyên $\varnothing$ tại $\bot$, và các khuyên $\{s, t\}$ và sàng của mọi mũi tên tại $\top$. Chúng là các ánh xạ phân loại của $\varnothing$, $\{v\}$ và $1$, theo thứ tự này. Vậy $\Omega$ có ba phần tử toàn cục.
:::

::: solution exr:pshf-omega-endomap
Một sàng trên $\ast$ là một tập $S \subseteq \mathbb{N}$ với $s + m \in S$ khi $s \in S$. Nếu $S$ khác rỗng, gọi $n$ là phần tử nhỏ nhất của nó. Khi đó $S = \{k : k \ge n\}$. Vậy các sàng là các tập này, mà ta gọi là $n$, và $\varnothing$, mà ta gọi là $\infty$. Tác động của $1$ là phép kéo lùi
$$ 1^* \{k : k \ge n\} = \{ g : 1 + g \ge n \} = \{ g : g \ge n - 1 \} . $$
Vậy $1$ đưa $n$ tới $\max(n - 1, 0)$ và giữ cố định $\infty$. Với $A$ có $\sigma(A) \subseteq A$, giá trị $\chi_A(x) = \{ m : \sigma^m(x) \in A \}$ là số bước mà $x$ cần để tới $A$, hoặc là $\infty$ nếu $x$ không bao giờ tới $A$. Sau một bước, số bước cần thêm bớt đi một.
:::

::: solution exr:pshf-opens
Viết $0 = U \cap V$, $1 = U$, $2 = V$ và $3 = U \cup V$. Đây là bốn tập mở khác nhau, và $0 \le 1, 2 \le 3$, còn $1$ và $2$ không so sánh được. Một sàng trên $c$ là một tập dưới nằm trong $\{d : d \le c\}$, và mỗi tập dưới khác rỗng chứa $0$.

1. Trên $0$: $\varnothing$, $\{0\}$. Hai sàng.
2. Trên $1$: $\varnothing$, $\{0\}$, $\{0, 1\}$. Ba sàng, và cũng vậy có ba sàng trên $2$.
3. Trên $3$: $\varnothing$, $\{0\}$, $\{0, 1\}$, $\{0, 2\}$, $\{0, 1, 2\}$, $\{0, 1, 2, 3\}$. Sáu sàng.

Phép thử `TestSquare` của gói kiểm tra các số này.
:::

::: solution exr:pshf-no-complement
1. Các đồ thị con của $\mathsf{y}(E)$ là $\varnothing$, $\{s\}$, $\{t\}$, $\{s, t\}$ và $\mathsf{y}(E)$. Cho $B$ là một phần bù của $A = \{s\}$. Hợp $A \vee B$ là hợp tại mỗi giai đoạn, nên $B$ chứa cạnh $1_E$. Vì là một đồ thị con, $B$ khi đó chứa $s$, nên $A \wedge B \ne \varnothing$.
2. Cho $a \wedge b = 0$ và $a \vee b = 1$. Khi đó $b \le \neg a$. Theo luật phân phối, $\neg a = \neg a \wedge (a \vee b) = (\neg a \wedge a) \vee (\neg a \wedge b) = \neg a \wedge b \le b$. Vậy $b = \neg a$.
:::

::: solution exr:pshf-peirce
Tiền bó $\mathsf{y}(1)$ có phần tử $1_1$ tại giai đoạn $1$ và phần tử $f \colon 0 \to 1$ tại giai đoạn $0$, với $1_1 \cdot f = f$. Các tiền bó con của nó là $\varnothing < A < P$, trong đó $A$ chỉ chứa $f$. Lấy $B = \varnothing$. Cả hai phần tử của $P$ có phép hạn chế $f \in A$, nên $A \Rightarrow \varnothing = \neg A = \varnothing$ theo @prop:pshf-implication. Khi đó $\varnothing \Rightarrow A = P$, và $P \Rightarrow A = A$. Vậy $((A \Rightarrow B) \Rightarrow A) \Rightarrow A = A \ne P$. Phép thử `TestPeirce` của gói kiểm tra điều này.
:::

::: solution exr:pshf-power-vertex
Theo Mục 1.6, $P\mathsf{y}(V)(c) \cong \operatorname{Sub}(\mathsf{y}(c) \times \mathsf{y}(V))$. Đồ thị $\mathsf{y}(V) \times \mathsf{y}(V)$ là một đỉnh, với hai đồ thị con $\varnothing$ và toàn bộ. Gọi chúng là $0$ và $1$. Đây là các đỉnh. Đồ thị $\mathsf{y}(E) \times \mathsf{y}(V)$ có hai đỉnh $(s, 1_V)$ và $(t, 1_V)$ và không có cạnh nào, vì $\mathsf{y}(V)$ không có cạnh nào. Vậy nó có bốn đồ thị con $W$, mỗi đồ thị con ứng với một tập các đỉnh. Đây là các cạnh.

Nguồn của $W$ là kéo lùi của nó dọc theo $\mathsf{y}(s) \times 1$, ánh xạ đưa đỉnh duy nhất tới $(s, 1_V)$. Vậy nguồn là $1$ nếu $(s, 1_V) \in W$, và là $0$ nếu không. Đích được tìm với $t$ theo cùng cách. Vậy mỗi cặp $(a, b)$ trong $\{0, 1\}^2$ là nguồn và đích của đúng một cạnh. Đây là $K(\{0, 1\})$, với hai đỉnh, bốn cạnh và một khuyên tại mỗi đỉnh. Phép thử `TestExponential` kiểm tra các cỡ $2$ và $4$.
:::

::: solution exr:pshf-groupoid-sum
Với $x \in P(c)$ và $y \in P(d)$, viết $x \sim y$ nếu $y = x \cdot f$ với một $f \colon d \to c$ nào đó. Đây là một quan hệ tương đương: $x = x \cdot 1_c$; nếu $y = x \cdot f$, thì $x = y \cdot f^{-1}$; và $y = x \cdot f$, $z = y \cdot g$ cho $z = x \cdot (fg)$. Với một lớp $K$, đặt $P_K(c) = K \cap P(c)$. Vì $x \cdot f \sim x$, mỗi $P_K$ là một tiền bó con.

Tại mỗi giai đoạn, $P(c)$ là hợp rời của các tập $P_K(c)$. Các đối tích được tính theo từng giai đoạn (@ex:pshf-limits), nên $P \cong \coprod_K P_K$. Bây giờ cố định $x \in K \cap P(c)$ và cho $\hat{x} \colon \mathsf{y}(c) \to P$ là $f \mapsto x \cdot f$. Ảnh của nó là tập mọi $x \cdot f$, và tập này là $P_K$ theo định nghĩa của $\sim$. Theo @prop:pshf-mono-epi, $\mathsf{y}(c) \to P_K$ là một toàn cấu. Với một nhóm, các $P_K$ là các quỹ đạo, và mỗi quỹ đạo là một thương của $G$.
:::

::: solution exr:pshf-triple-negation
Theo @chk:pshf-heyting, nếu $a \le b$ thì $\neg b \le \neg a$. Từ $a \le \neg\neg a$ ta được $\neg\neg\neg a \le \neg a$. Quy tắc $b \le \neg\neg b$ với $b = \neg a$ cho $\neg a \le \neg\neg\neg a$.
:::

::: solution exr:pshf-exp-gsets
Phép thử `TestGroupExponential` của gói tính các số này.

| vật lũy thừa | phần tử | phần tử toàn cục |
| --- | --- | --- |
| $2^{\mathsf{y}}$ | 8 | 2 |
| $\mathsf{y}^2$ | 9 | 0 |
| $\mathsf{y}^1$ | 3 | 0 |
| $\mathsf{y}^{\mathsf{y}}$ | 27 | 3 |

Tính bằng tay: với một nhóm, $Q^P$ là tập mọi hàm $P \to Q$ (@chk:pshf-exponentials). Vậy nó có $|Q|^{|P|}$ phần tử: $2^3$, $3^2$, $3^1$ và $3^3$. Các phần tử toàn cục là các ánh xạ giữa các $G$-tập $P \to Q$. Một ánh xạ $\mathsf{y} \to 2$ là hằng, vì mỗi phần tử của $G$ giữ cố định mỗi điểm của $2$ và $G$ di chuyển $\mathsf{y}$ trong một quỹ đạo: có hai ánh xạ. Một ánh xạ từ $2$ hay $1$ vào $\mathsf{y}$ đưa một điểm bất động tới một điểm bất động, và $\mathsf{y}$ không có điểm bất động nào. Các ánh xạ $\mathsf{y} \to \mathsf{y}$ là ba phần tử của $\mathsf{y}$, theo bổ đề Yoneda.
:::

::: solution exr:pshf-lean-sieves
```lean
import Mathlib.CategoryTheory.Sites.Sieves.Basic

open CategoryTheory

variable {α : Type*} [Preorder α]

/-- The elements `y ≤ x` whose arrow `y ⟶ x` lies in the sieve `S`. -/
def sieveSet {x : α} (S : Sieve x) : Set α :=
  {y | ∃ h : y ≤ x, S.arrows (homOfLE h)}

theorem sieveSet_subset_Iic {x : α} (S : Sieve x) : sieveSet S ⊆ Set.Iic x :=
  fun _ ⟨h, _⟩ => h

theorem sieveSet_lower {x : α} (S : Sieve x) {y z : α} (hyz : y ≤ z)
    (hz : z ∈ sieveSet S) : y ∈ sieveSet S := by
  obtain ⟨h, hS⟩ := hz
  refine ⟨hyz.trans h, ?_⟩
  have h' := S.downward_closed hS (homOfLE hyz)
  rwa [Subsingleton.elim (homOfLE hyz ≫ homOfLE h) (homOfLE (hyz.trans h))] at h'

theorem sieveSet_injective {x : α} : Function.Injective (sieveSet (x := x)) := by
  intro S R hSR
  apply Sieve.ext
  intro y f
  have key : ∀ T : Sieve x, T.arrows f ↔ y ∈ sieveSet T := fun T =>
    ⟨fun hT => ⟨leOfHom f, by rwa [Subsingleton.elim (homOfLE (leOfHom f)) f]⟩,
     fun ⟨h, hT⟩ => by rwa [Subsingleton.elim f (homOfLE h)]⟩
  rw [key S, key R, hSR]

/-- The sieve on `x` of the arrows from the elements of a lower set `D`. -/
def sieveOfSet (x : α) (D : Set α) (hD : ∀ ⦃y z : α⦄, y ≤ z → z ∈ D → y ∈ D) :
    Sieve x where
  arrows := fun y _ => y ∈ D
  downward_closed := fun hy g => hD (leOfHom g) hy

theorem sieveSet_sieveOfSet (x : α) (D : Set α)
    (hD : ∀ ⦃y z : α⦄, y ≤ z → z ∈ D → y ∈ D) (hDx : D ⊆ Set.Iic x) :
    sieveSet (sieveOfSet x D hD) = D := by
  ext y
  exact ⟨fun ⟨_, hy⟩ => hy, fun hy => ⟨hDx hy, hy⟩⟩
```

Tệp này đã được kiểm tra với Lean và Mathlib v4.36.0. Trong một tiền thứ tự có nhiều nhất một mũi tên từ $y$ tới $x$, nên mọi mũi tên $y \to x$ đều bằng `homOfLE h`. Các bước tactic dùng điều này với `Subsingleton.elim`. Bổ đề `sieveSet_lower` là tính đóng của một sàng dưới phép hợp thành, và `sieveSet_injective` nói rằng $D(S)$ xác định $S$. Bổ đề `sieveSet_sieveOfSet` dựng sàng của một tập dưới cho trước. Đây là phần 1 của @ex:pshf-sieves.
:::

::: solution exr:pshf-finite-distributive
1. $L$ hữu hạn, nên mỗi họ có một hợp hữu hạn và một giao hữu hạn, và $L$ là đầy đủ. Mỗi hợp là một hợp hữu hạn, nên luật phân phối cho các hợp hữu hạn cho ta luật ấy cho mọi hợp. Theo @prop:pshf-complete-heyting, $L$ là một đại số Heyting.
2. Viết $\varphi(a) = \{ j \in J : j \le a \}$. Đây là một tập dưới của $J$, và $a \le b$ cho $\varphi(a) \subseteq \varphi(b)$.

   Trước hết, mỗi $a$ là hợp của $\varphi(a)$. Ta dùng quy nạp theo số phần tử nằm dưới $a$. Nếu $a = 0$, nó là hợp rỗng. Nếu $a \in J$, điều này là hiển nhiên. Trong trường hợp còn lại $a = b \vee c$ với $b < a$ và $c < a$. Theo giả thiết quy nạp, $b$ và $c$ là hợp của các phần tử của $J$ nằm dưới chúng, và các phần tử này nằm dưới $a$. Vậy $a = b \vee c \le \bigvee \varphi(a) \le a$. Do đó $\varphi(a) \subseteq \varphi(b)$ cho $a \le b$.

   Tiếp theo, cho $D$ là một tập dưới của $J$ và $a = \bigvee D$. Mỗi $d \in D$ thỏa mãn $d \le a$, nên $D \subseteq \varphi(a)$. Cho $j \in \varphi(a)$. Khi đó $j = j \wedge \bigvee D = \bigvee_{d \in D} (j \wedge d)$. Một phần tử của $J$ là một hợp hữu hạn thì bằng một trong các số hạng, bằng quy nạp theo số các số hạng. Hợp rỗng bị loại, vì $j \ne 0$. Vậy $j = j \wedge d \le d$ với một $d \in D$ nào đó, và $j \in D$. Do đó $\varphi(a) = D$. Vậy $\varphi$ là một song ánh bảo toàn và phản ánh thứ tự, và vì thế nó bảo toàn các giao và các hợp.
3. Hãy xem tập sắp thứ tự bộ phận $J$ như một phạm trù. Một tiền bó con $A$ của $1$ chọn tập các $c$ với $A(c) \ne \varnothing$, và tính đóng dưới phép hạn chế nói rằng tập này là một tập dưới. Thứ tự của $\operatorname{Sub}(1)$ là quan hệ bao hàm. Vậy $\operatorname{Sub}(1)$ là dàn các tập dưới của $J$, và $L \cong \operatorname{Sub}(1)$ theo phần 2.
:::

::: solution exr:pshf-de-morgan
Gọi điều kiện này là (O). Trước hết giả sử (O) đúng, và cho $A \subseteq P$ và $x \in P(c)$ với $x \notin \neg A$. Theo @prop:pshf-implication có $f \colon d \to c$ với $x \cdot f \in A$. Cho $f' \colon d' \to c$ là một mũi tên bất kỳ. Theo (O) có $g$ và $g'$ với $fg = f'g'$. Khi đó $(x \cdot f') \cdot g' = (x \cdot f) \cdot g \in A$, nên $x \cdot f' \notin \neg A$. Điều này đúng với mỗi $f'$, nên $x \in \neg\neg A$. Vậy tại mỗi giai đoạn, mỗi phần tử nằm trong $\neg A$ hoặc trong $\neg\neg A$, và hợp của chúng là $P$.

Ngược lại, giả sử luật này đúng. Lấy $f \colon d \to c$, tiền bó $\mathsf{y}(c)$ và sàng $A = \langle f \rangle$ của mọi $fg$. Phần tử $1_c$ không nằm trong $\neg A$, vì $1_c \cdot f = f \in A$. Vậy $1_c \in \neg\neg A$. Với mỗi $f' \colon d' \to c$, điều này nói rằng $f' \notin \neg A$. Vậy có một $f'g'$ nằm trong $A$, tức là $f'g' = fg$ với một $g$ nào đó.

Các xích, các tập sắp thứ tự bộ phận có phần tử nhỏ nhất như các tập mở của một không gian, các nhóm và các vị nhóm giao hoán thỏa mãn (O). Các đồ thị thì không: $s$ và $t$ chỉ có các hợp thành $s$ và $t$ với các mũi tên vào $V$. Các đồ thị phản xạ cũng không thỏa mãn, theo cùng cách. Vị nhóm $\{1, a, b\}$ với $xy = x$ khi $x \ne 1$ không thỏa mãn, vì $ag = a$ và $bg' = b$.
:::

::: solution exr:pshf-slice-exponential
Trong $\operatorname{el}(P)$, các mũi tên $(d, z) \to (c, x)$ là các $f \colon d \to c$ với $x \cdot f = z$. Vậy $\mathsf{y}(c, x)(d, z)$ là tập các mũi tên này, và $(\pi^* X)(d, z) = X(d)$. Một ánh xạ $\theta \colon \mathsf{y}(c, x) \times \pi^* X \to \pi^* Y$ cho, với mỗi $f \colon d \to c$ và mỗi $w \in X(d)$, một phần tử $\theta(f, w) \in Y(d)$. Vật $(d, x \cdot f)$ được xác định bởi $f$, nên đây là một hàm trên tập các cặp $(f, w)$ trong $(\mathsf{y}(c) \times X)(d)$. Tính tự nhiên dọc theo $g \colon (e, z \cdot g) \to (d, z)$ có dạng $\theta(f, w) \cdot g = \theta(fg, w \cdot g)$, và đây là tính tự nhiên của một ánh xạ $\mathsf{y}(c) \times X \to Y$. Vậy
$$ (\pi^* Y)^{\pi^* X}(c, x) \cong \operatorname{Nat}(\mathsf{y}(c) \times X, Y) = Y^X(c) = \pi^*(Y^X)(c, x) . $$
Ở cả hai vế, phép hạn chế dọc theo $h \colon (d, x \cdot h) \to (c, x)$ đưa $\theta$ tới $(f, w) \mapsto \theta(hf, w)$. Vậy các song ánh tạo thành một đẳng cấu giữa các tiền bó. Cuối cùng, phép chiếu $X \times P \to P$ có thớ $X(c) \times \{x\}$ trên $x \in P(c)$, và thớ này là $(\pi^* X)(c, x)$.
:::

::: solution exr:pshf-monoid-truth
Tiền bó cuối có một phần tử $\ast$. Một tiền bó con chứa nó hoặc không, và cả hai lựa chọn đều đóng dưới tác động. Vậy có hai tiền bó con.

Các giá trị chân lý tại giai đoạn duy nhất là các iđêan phải. Cho $M_k = \{0, 1, \dots, k\}$ với tích $\max(a, b)$. Đây là một vị nhóm với đơn vị $0$. Một iđêan phải $S$ có $\max(s, m) \in S$ khi $s \in S$, nên cùng với mỗi phần tử $s$, nó chứa mọi số lớn hơn $s$. Các tập này là $\varnothing$ và các tập $\{j, \dots, k\}$ với $0 \le j \le k$, nên có $k + 2$ tập. Với $n \ge 2$, lấy $k = n - 2$. Các phép thử của gói kiểm tra các số đếm này với $k \le 5$.

Vậy số các giá trị chân lý tại một giai đoạn có thể lớn, trong khi các giá trị chân lý toàn cục, tức là các tiền bó con của $1$, chỉ có hai. Chỉ $\varnothing$ và $M_k$ được giữ cố định bởi mỗi $m^*$.
:::

::: solution exr:pshf-cauchy
Đây là lập luận của [@moerdijkvanoosten2007, Mục 1.1].

1. Cho $p \colon Y \to Z$ là một toàn cấu và $\zeta \colon \mathsf{y}(c) \to Z$. Theo bổ đề Yoneda, $\zeta$ là một phần tử $z \in Z(c)$. Theo @prop:pshf-mono-epi, $z = p_c(y)$ với một $y \in Y(c)$ nào đó, và $\hat{y}$ có $p \hat{y} = \zeta$. Phần tử $1_c$ cho thấy $\mathsf{y}(c)$ không phải là vật đầu. Các đối tích là các hợp rời tại mỗi giai đoạn (@ex:pshf-limits). Nếu $\mathsf{y}(c) \cong U + V$, thì chẳng hạn $1_c$ nằm trong $U$. Khi đó mỗi $f = 1_c \cdot f$ nằm trong $U$, nên $V$ rỗng.
2. Cho $i \colon X \to Y$ và $r \colon Y \to X$ với $ri = 1$, trong đó $Y$ là xạ ảnh và không phân tích được. Với $p$ và $\zeta \colon X \to Z$ như trên, hãy nâng $\zeta r$ thành $u$ với $pu = \zeta r$. Khi đó $p(ui) = \zeta$. Nếu $X$ là vật đầu, thì ánh xạ $r$ buộc $Y$ phải rỗng, và điều này sai. Cho $X = U + V$. Các nghịch ảnh $r^{-1}(U)$ và $r^{-1}(V)$ là các tiền bó con, và $Y$ là hợp rời của chúng tại mỗi giai đoạn. Vậy một trong hai, chẳng hạn $r^{-1}(V)$, là rỗng. Với $v \in V$ ta có $r(i(v)) = v$, nên $i(v) \in r^{-1}(V)$. Do đó $V$ rỗng.
3. Cho $q \colon \coprod_k \mathsf{y}(c_k) \to X$ là ánh xạ bằng $\hat{x}_k$ trên hạng tử của phần tử $x_k \in X(c_k)$, trong đó $k$ chạy trên mọi phần tử. Ánh xạ này là toàn ánh tại mỗi giai đoạn, vì $x_k = \hat{x}_k(1)$. Vậy nó là một toàn cấu, và vì $X$ là xạ ảnh, $q \sigma = 1$ với một $\sigma$ nào đó. Các tiền bó con $X_k = \sigma^{-1}(\mathsf{y}(c_k))$ cho $X$ là hợp rời của chúng. Nếu hai trong số chúng khác rỗng, thì $X = X_k + \coprod_{l \ne k} X_l$ sẽ cho thấy $X$ không phải là không phân tích được. $X$ không phải là vật đầu, nên đúng một $X_k$ khác rỗng. Khi đó $\sigma$ phân tích thành $\iota_k i$ với $i \colon X \to \mathsf{y}(c_k)$. Với $r = q \iota_k$ ta được $ri = q \sigma = 1$.
4. Ánh xạ $ir \colon \mathsf{y}(c) \to \mathsf{y}(c)$ có $(ir)(ir) = i(ri)r = ir$. Theo @thm:yon-embedding, $ir = \mathsf{y}(e)$ với một mũi tên $e \colon c \to c$ có $ee = e$. Chẻ nó thành $e = jp$ với $p \colon c \to d$, $j \colon d \to c$ và $pj = 1_d$. Đặt $u = r \, \mathsf{y}(j) \colon \mathsf{y}(d) \to X$ và $v = \mathsf{y}(p) \, i \colon X \to \mathsf{y}(d)$. Khi đó $uv = r \, \mathsf{y}(jp) \, i = r i r i = 1$ và $vu = \mathsf{y}(p) \, \mathsf{y}(jp) \, \mathsf{y}(j) = \mathsf{y}(pj \, pj) = 1$. Vậy $X \cong \mathsf{y}(d)$.
5. Cho $\mathcal{C}'$ là phạm trù con đầy của các tiền bó xạ ảnh không phân tích được. Theo các phần 1 tới 4, các vật của nó là các tiền bó đẳng cấu với một $\mathsf{y}(c)$ nào đó. Vậy $\mathsf{y} \colon \mathcal{C} \to \mathcal{C}'$ là đầy đủ và trung thành (@thm:yon-embedding) và toàn ánh cốt yếu, và nó là một tương đương theo @thm:eqv-criterion. Một tương đương $F \colon \mathsf{PSh}(\mathcal{C}) \to \mathsf{PSh}(\mathcal{D})$ bảo toàn mỗi tính chất được định nghĩa chỉ bằng các ánh xạ. Các tính chất này gồm toàn cấu, đối tích và vật đầu, nên gồm cả vật xạ ảnh và vật không phân tích được. Vậy $F$ hạn chế thành một hàm tử đầy đủ và trung thành và toàn ánh cốt yếu $\mathcal{C}' \to \mathcal{D}'$. Do đó $\mathcal{C} \simeq \mathcal{C}' \simeq \mathcal{D}' \simeq \mathcal{D}$.

Không có điều kiện về các mũi tên lũy đẳng, các phần 1 tới 3 vẫn chỉ ra rằng các vật của $\mathcal{C}'$ là các co rút của các tiền bó biểu diễn được. Vậy nói chung phạm trù các tiền bó chỉ xác định $\mathcal{C}$ sai khác các co rút.
:::
