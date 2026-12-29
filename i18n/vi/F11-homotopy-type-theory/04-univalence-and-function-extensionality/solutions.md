---
title: "Lời giải"
source: content/F11-homotopy-type-theory/04-univalence-and-function-extensionality/solutions.md
source_hash: "7c410fa3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:uafe-opening
1. Bảng của phép “và” là $0_{\mathbf{2}}, 0_{\mathbf{2}}, 0_{\mathbf{2}}, 1_{\mathbf{2}}$ tại bốn cặp, theo thứ tự này. Phép đổi tên đưa một ô $(x, y) \mapsto z$ tới $(\mathrm{exch}(x), \mathrm{exch}(y)) \mapsto \mathrm{exch}(z)$. Ta được $(1, 1) \mapsto 1$, $(1, 0) \mapsto 1$, $(0, 1) \mapsto 1$ và $(0, 0) \mapsto 0$, và đó là bảng của phép “hoặc”.
2. Cách ghép đồng nhất không đổi ô nào, nên ta lại được bảng của phép “hoặc”.
3. Phép đổi tên đưa $x \mapsto 0_{\mathbf{2}}$ tới $\mathrm{exch}(x) \mapsto \mathrm{exch}(0_{\mathbf{2}}) \equiv 1_{\mathbf{2}}$. Vì $\mathrm{exch}(x)$ chạy qua toàn bộ $\mathbf{2}$, ta được hàm hằng với giá trị $1_{\mathbf{2}}$.
:::

::: answer chk:uafe-univalence
1. Hạng thức $\mathrm{ua}$ là một thành phần của phần tử của $\mathrm{biinv}(\mathrm{idtoeqv})$ mà tiên đề cho. Tiên đề không có quy tắc tính, nên $\mathrm{ua}(\mathrm{id}_A)$ không tính được. Đường $\theta_{\mathrm{refl}_A} : \mathrm{ua}(\mathrm{id}_A) = \mathrm{refl}_A$ thay cho phán đoán đó, vì $\mathrm{idtoeqv}(\mathrm{refl}_A) \equiv \mathrm{id}_A$ (phần 1 của @prop:uafe-ua-laws).
2. Phần 1 của @prop:pths-transport-laws cho một đường tới $\mathrm{transport}(\mathrm{ua}(\mathrm{exch}), \mathrm{transport}(\mathrm{ua}(\mathrm{exch}), 0_{\mathbf{2}}))$. Theo @ex:uafe-exchange, phép vận chuyển ở trong bằng $1_{\mathbf{2}}$, và khi đó phép vận chuyển ở ngoài bằng $0_{\mathbf{2}}$. Vậy kết quả là $0_{\mathbf{2}}$, sai khác một đường.
3. Phần 3 của @prop:uafe-ua-laws cho $\mathrm{ua}(\tau) \bullet \mathrm{ua}(\tau) = \mathrm{ua}(\tau \circ \tau)$. Ánh xạ của $\tau \circ \tau$ là ánh xạ đồng nhất tại mỗi điểm, nên $\tau \circ \tau = \mathrm{id}$ theo @cor:uafe-equal-maps. Vòng này là $\mathrm{ua}(\mathrm{id}) = \mathrm{refl}$, ứng với hoán vị $(0, 1, 2)$.
:::

::: answer chk:uafe-induction
1. Chứng minh dùng tiên đề cho $\mathcal{U}_i$, vũ trụ chứa $A$: mỗi ánh xạ $\mathrm{idtoeqv} : (A = B) \to (A \simeq B)$ với $B : \mathcal{U}_i$ là một tương đương. Khi đó phần 1 của @thm:eqvt-total áp dụng được, với $\mathcal{U}_{i+1}$ làm vũ trụ của Chương 3.
2. Đường $K(c) : c = c$ không nhất thiết là $\mathrm{refl}_c$. Phép vận chuyển dọc theo nó sẽ cho $s(A, \mathrm{id}_A) = \mathrm{transport}^{\hat{P}}(K(c), d)$, và phần tử này không nhất thiết bằng $d$. Đường $K'(c)$ bằng $\mathrm{refl}_c$ nhờ $\nu$, nên giá trị tại tâm là $d$, sai khác một đường.
3. Lấy $P(B, e) := (A \to A) \to (B \to B)$ và $d := \mathrm{id}_{A \to A}$. Quy nạp tương đương cho các ánh xạ này, và ánh xạ ứng với $\mathrm{id}_A$ bằng $\mathrm{id}_{A \to A}$.
:::

::: answer chk:uafe-funext
1. Năm quy tắc làm điều đó. Đó là β cho hai λ-hạng thức, các quy tắc của $\mathrm{pr}_1$ và $\mathrm{pr}_2$, và $\mathrm{happly}(\mathrm{refl}) \equiv \lambda x.\, \mathrm{refl}$, vì $\mathrm{ap}$ tính được trên $\mathrm{refl}$. Hai quy tắc cuối là quy tắc của phép vận chuyển dọc theo $\mathrm{refl}$ và quy tắc η cho hàm.
2. Chứng minh dùng quy nạp tương đương, nên chỉ cần trường hợp $e \equiv \mathrm{id}_A$. Ở đó $\mathrm{id}_A \circ h \equiv \lambda x.\, h(x) \equiv h$ theo β và η, nên ánh xạ này là ánh xạ đồng nhất. Dữ liệu của nó là ánh xạ đồng nhất cùng với các đồng luân $\lambda h.\, \mathrm{refl}_h$, và đó là các đường trong $X \to A$ mà mỗi đường là $\mathrm{refl}$.
3. Tiên đề cho $\mathcal{U}_2$, vì $\max(0, 2) = 2$. Tích $\prod_{x : A} P(x)$ nằm trong $\mathcal{U}_2$.
:::

::: answer chk:uafe-property
1. Nếu chỉ giả thiết rằng $f$ có một nghịch đảo phải thì kiểu $\mathrm{rinv}(f)$ có thể có hai phần tử khác nhau. Lấy $f : \mathbf{2} \to \mathbf{1}$. Với mỗi $h : \mathbf{1} \to \mathbf{2}$, kiểu $\prod_{t : \mathbf{1}} (f(h(t)) = t)$ có một phần tử, vì các đường trong $\mathbf{1}$ có được từ quy nạp trên $\mathbf{1}$. Vậy $h := \lambda t.\, 0_{\mathbf{2}}$ và $h := \lambda t.\, 1_{\mathbf{2}}$ cho hai nghịch đảo phải, và chúng khác nhau, vì các giá trị của chúng tại $\star$ khác nhau. Chứng minh cần sự kiện $f \circ -$ là một tương đương, và @lem:uafe-postcompose chỉ cho điều này với một tương đương $f$.
2. Khi $(g, \varepsilon)$ cố định, cặp $(\eta(x), \tau(x))$ là một điểm của thớ của $\mathrm{ap}_f$ trên đường cố định $\varepsilon(f(x))$. Vậy phần còn lại của dữ liệu là một tích của các thớ, và ánh xạ chọn áp dụng được. Nếu $\eta$ đứng trước thì $\varepsilon$ sẽ là một hàm trên $B$, còn $\tau$ lại lấy chỉ số $x : A$. Khi đó dữ liệu không tách được thành một tích trên $A$.
3. Hai phần tử là $\lambda x.\, \mathrm{refl}_x$ và hàm $k$ với $k(0_{\mathbf{2}}) := \mathrm{refl}$ và $k(1_{\mathbf{2}}) := \mathrm{refl}$, định nghĩa bằng quy nạp trên $\mathbf{2}$. Chúng bằng nhau: quy nạp trên $\mathbf{2}$ cho một đường giữa chúng tại mỗi điểm, với $\mathrm{refl}$ trong mỗi trường hợp, và @thm:uafe-funext cho một đường giữa hai hàm. Thật ra kiểu này co rút được. Nhờ tương đương $\mathbf{2} \simeq \mathbf{1} + \mathbf{1}$ của @sec:uafe-known, @thm:eqvt-ap-equivalence và @thm:pths-coproduct, mỗi $x = x$ tương đương với một kiểu đường trong $\mathbf{1}$. Vậy mỗi kiểu đường đó co rút được, và khi đó @thm:uafe-weak-funext áp dụng được.
:::

::: answer chk:uafe-universal
1. Hợp thành $\varphi \circ \psi$ là ánh xạ đồng nhất theo phép tính: $\varphi(\psi(g, h)) \equiv (g, h)$. Hợp thành $\psi \circ \varphi$ cần @thm:uafe-funext, vì $\psi(\varphi(f))$ chỉ có cùng giá trị với $f$ tại mỗi điểm, nhờ quy nạp trên $A + B$.
2. Tâm là hàm $\lambda x.\, \mathrm{ind}_{\mathbf{0}}(x)$ mà hàm khử của $\mathbf{0}$ cho. Không phải chọn giá trị nào, vì hàm khử của $\mathbf{0}$ không có trường hợp nào.
3. Ta được $\prod_{x : A} \bigl(B(x) \times \mathbf{1}\bigr) \simeq \bigl(\prod_{x : A} B(x)\bigr) \times (A \to \mathbf{1})$. Một hàm lấy giá trị là các cặp $(y, \star)$ tương ứng với một hàm $f$ cùng với hàm $\lambda x.\, \star$.
:::

::: answer chk:uafe-families
1. Vũ trụ $\mathcal{U}_i$ là một phần tử của $\mathcal{U}_{i+1}$ chứ không phải của $\mathcal{U}_i$. Quy tắc cho Π đặt $A \to \mathcal{U}_i$ vào vũ trụ lớn hơn trong hai vũ trụ của $A$ và của $\mathcal{U}_i$, đó là $\mathcal{U}_{i+1}$.
2. Tiên đề cho $\mathcal{U}_i$ biến mỗi tương đương $\mathrm{fib}_{\mathrm{pr}_1}(a) \simeq P(a)$ thành một đường trong $\mathcal{U}_i$. Tiên đề cho $\mathcal{U}_{i+1}$ được dùng qua @thm:uafe-funext, cho hai hàm $A \to \mathcal{U}_i$, với miền đích $\mathcal{U}_i$ nằm trong $\mathcal{U}_{i+1}$.
3. Đó là họ $a \mapsto \sum_{x : \mathrm{Fin}(2)} (1 = a)$. Tại $a := 0$ và $a := 2$, kiểu đường là rỗng theo @thm:pths-coproduct, nên các thớ này rỗng. Tại $a := 1$, kiểu đường co rút được, nên thớ này tương đương với $\mathrm{Fin}(2)$. Các cỡ là $0, 2, 0$.
:::

::: answer chk:uafe-structure
1. Quy nạp đường dùng để chứng minh một phát biểu về một đường là biến, với một đầu tự do. Hạng thức $\mathrm{ua}(e)$ không phải là một biến, và mục tiêu có nhắc tới $e$, vốn không phải là một hàm của đường này. Để dùng quy nạp đường, trước hết ta phải viết $e$ là $\mathrm{idtoeqv}$ của một đường, nhờ $\omega_e$. Quy nạp tương đương làm bước này cho ta.
2. Đặt $T_{B, e}(u) := \lambda b.\, e(u(e^{-1}(b)))$. Tại ánh xạ đồng nhất, $T_{A, \mathrm{id}_A}(u) \equiv \lambda b.\, u(b) \equiv u$ theo β và η, nên $t(u) := \mathrm{refl}_u$.
3. Ở đây $T(m) \equiv \lambda b.\, \lambda b'.\, \mathrm{exch}(0_{\mathbf{2}}) \equiv \lambda b.\, \lambda b'.\, 1_{\mathbf{2}}$. Vậy kết quả của phép vận chuyển bằng phép toán hằng với giá trị $1_{\mathbf{2}}$.
:::

::: answer chk:uafe-known
1. Tiên đề đó đã dùng các nghịch đảo kèm hai đồng luân. Nếu các đường của một kiểu có cấu trúc bậc cao hơn thì một ánh xạ có thể có nhiều dữ liệu khác nhau thuộc loại này (@rem:uafe-qinv). Vậy kiểu này không phải là miền đích thích hợp cho $\mathrm{idtoeqv}$. Với các kiểu mà các đường của chúng không có cấu trúc bậc cao hơn, điều này không tạo ra khác biệt nào, còn với các kiểu khác, tiên đề ở dạng này sai.
2. Mô hình trong các topos bậc cao, trong bản thảo của Shulman, đăng vào tháng 4 năm 2019 [@shulman2019].
3. @thm:uafe-funext giả thiết tiên đề đầy đủ: $\mathrm{idtoeqv}$ là một tương đương. Tính đơn trị phạm trù là một phát biểu yếu hơn. Trong phản mô hình, vũ trụ thỏa phát biểu yếu hơn mà không thỏa tiên đề đầy đủ, nên định lý không áp dụng được ở đó.
:::

## Bài tập

::: solution exr:uafe-ua-id
Đồng luân $\eta : g \circ \mathrm{idtoeqv} \sim \mathrm{id}$ cho $\eta(\mathrm{refl}_A) : g(\mathrm{idtoeqv}(\mathrm{refl}_A)) = \mathrm{refl}_A$, tức là $g(\mathrm{id}_A) = \mathrm{refl}_A$. Phần 1 của @lem:eqvt-biinv-inverse cho $\gamma(\mathrm{id}_A) : g(\mathrm{id}_A) = h(\mathrm{id}_A)$. Vậy $\gamma(\mathrm{id}_A)^{-1} \bullet \eta(\mathrm{refl}_A)$ là một đường $h(\mathrm{id}_A) = \mathrm{refl}_A$. Hai cách chọn $\mathrm{ua}$ bằng nhau tại mỗi điểm nhờ $\gamma$, nên các luật của chương đúng cho cả hai.
:::

::: solution exr:uafe-ua-inverse
1. Ánh xạ của $\mathrm{id}_A^{-1}$ là ánh xạ nghịch đảo trái của $\mathrm{id}_A$, tức là $\lambda x.\, x$. Vậy $\mathrm{id}_A^{-1}$ và $\mathrm{id}_A$ có cùng ánh xạ. Theo @cor:uafe-equal-maps, hai tương đương có cùng ánh xạ thì bằng nhau.
2. Dùng quy nạp đường có gốc theo $p$, với $B$ tự do. Với $p \equiv \mathrm{refl}_A$, ta có $\mathrm{refl}_A^{-1} \equiv \mathrm{refl}_A$, nên vế trái là $\mathrm{idtoeqv}(\mathrm{refl}_A) \equiv \mathrm{id}_A$ và vế phải là $\mathrm{id}_A^{-1}$. Nghịch đảo của đường ở phần 1 là đường cần tìm.
3. Lấy $p := \mathrm{ua}(e)$ trong phần 2. Sau đó áp dụng $k \mapsto k^{-1}$ cho $\omega_e : \mathrm{idtoeqv}(\mathrm{ua}(e)) = e$. Gộp lại, ta được một đường $\mathrm{idtoeqv}(\mathrm{ua}(e)^{-1}) = e^{-1}$. Áp dụng $\mathrm{ua}$ cho đường này, và đặt $\theta_{\mathrm{ua}(e)^{-1}}^{-1}$ ở phía trước:
$$ \mathrm{ua}(e)^{-1} = \mathrm{ua}\bigl(\mathrm{idtoeqv}(\mathrm{ua}(e)^{-1})\bigr) = \mathrm{ua}(e^{-1}). $$
Nghịch đảo của đường này là đường cần tìm.
:::

::: solution exr:uafe-transport-maps
Viết $p := \mathrm{ua}(\mathrm{exch})$ và $t(v) := \mathrm{transport}^{X \mapsto X}(p, v)$. @prop:pths-transport-functions, với $P$ và $Q$ cùng là họ $X \mapsto X$, cho một đường từ kết quả vận chuyển $f$ tới
$$ \lambda v.\, t\bigl(f(\mathrm{transport}^{X \mapsto X}(p^{-1}, v))\bigr). $$
Theo phần 1 của @lem:uafe-transport-ua, $t(v) = \mathrm{exch}(v)$ với mỗi $v$. Theo phần 2 của cùng bổ đề đó, $\mathrm{transport}(p^{-1}, v) = \mathrm{exch}^{-1}(v)$, và $\mathrm{exch}^{-1}(v) \equiv \mathrm{exch}(v)$, vì ánh xạ nghịch đảo trái của $\mathrm{exch}$ là $\mathrm{exch}$ (@ex:uafe-exchange). Với mỗi $v$, dùng $\mathrm{ap}_f$ và $\mathrm{ap}_t$, ta được một đường từ giá trị tại $v$ tới $\mathrm{exch}(f(\mathrm{exch}(v)))$. @thm:uafe-funext cho đường giữa các hàm.

Bốn ánh xạ là $\mathrm{id}$, $\mathrm{exch}$ và hai hàm hằng $c_0$ và $c_1$. Hãy tính $\mathrm{exch} \circ f \circ \mathrm{exch}$ tại mỗi điểm theo từng trường hợp. Kết quả bằng $\mathrm{id}$ với $f := \mathrm{id}$, và bằng $\mathrm{exch}$ với $f := \mathrm{exch}$. Với $f := c_0$, kết quả là $\lambda v.\, \mathrm{exch}(0_{\mathbf{2}}) \equiv c_1$, và với $f := c_1$, kết quả là $c_0$. Vậy phép vận chuyển giữ nguyên hai hoán vị và đổi chỗ hai hàm hằng. Chương trình của `examples/F11/univalence` kiểm tra bảng này.
:::

::: solution exr:uafe-zero-one
1. Hàm khử của $\mathbf{0}$ cho $c : \prod_{x : \mathbf{0}} C(x)$, đó là tâm. Với $f : \prod_{x : \mathbf{0}} C(x)$, hàm khử của $\mathbf{0}$ cũng cho một phần tử của $\prod_{x : \mathbf{0}} (c(x) = f(x))$, không có trường hợp nào cần xét. @thm:uafe-funext biến nó thành một đường $c = f$.
2. Tâm là $\lambda x.\, \star$. Với $f : A \to \mathbf{1}$ và $x : A$, quy nạp trên $\mathbf{1}$ cho một đường $\star = f(x)$, với $\mathrm{refl}_\star$ tại $\star$. @thm:uafe-funext cho một đường $\lambda x.\, \star = f$.
:::

::: solution exr:uafe-two-maps
Đặt $\varphi(h) := (h(0_{\mathbf{2}}), h(1_{\mathbf{2}}))$ và $\psi(a, b) := \lambda x.\, \mathrm{ind}_{\mathbf{2}}(a, b, x)$, đó là ánh xạ với $0_{\mathbf{2}} \mapsto a$ và $1_{\mathbf{2}} \mapsto b$. Khi đó $\varphi(\psi(a, b)) \equiv (a, b)$ theo các quy tắc tính của $\mathbf{2}$, và quy nạp Σ cho một đường $\varphi(\psi(w)) = w$, với $\mathrm{refl}$ tại mỗi cặp. Tiếp theo, $\psi(\varphi(h))(x) = h(x)$ với mỗi $x$ nhờ quy nạp trên $\mathbf{2}$, với $\mathrm{refl}$ trong cả hai trường hợp. Hợp thành này cần @thm:uafe-funext, và định lý đó cho $\psi(\varphi(h)) = h$. Phần 2 của @lem:eqvt-biinv-inverse cho $\mathrm{biinv}(\varphi)$.
:::

::: solution exr:uafe-fin3-loops
Cho $p : \mathrm{Fin}(3) = \mathrm{Fin}(3)$, và đặt $e := \mathrm{idtoeqv}(p)$ với ánh xạ $f$ và nghịch đảo trái $(g, \eta)$. Quy nạp trên $\mathrm{Fin}(3)$ cho, với mỗi $b : \mathrm{Fin}(3)$, một phần tử của $(b = 0) + (b = 1) + (b = 2)$. Áp dụng điều này cho $f(0)$, $f(1)$ và $f(2)$, và chia thành $27$ trường hợp.

Trong một trường hợp có $f(i) = f(j)$ với hai phần tử khác nhau $i$ và $j$, ta được
$$ i = g(f(i)) = g(f(j)) = j $$
từ $\eta(i)^{-1}$, $\mathrm{ap}_g$ và $\eta(j)$. Theo @thm:pths-coproduct, dùng một hoặc hai lần, kiểu $i = j$ tương đương với $\mathbf{0}$. Vậy trường hợp này cho một phần tử của $\mathbf{0}$, và hàm khử của $\mathbf{0}$ kết thúc nó.

Trong sáu trường hợp còn lại, các giá trị là ba phần tử khác nhau, nên chúng tạo thành một hoán vị $\sigma$ của @ex:uafe-fin3 mà $f(k) = \sigma(k)$ với $k = 0, 1, 2$. Quy nạp trên $\mathrm{Fin}(3)$ biến các đường này thành một đồng luân $f \sim \sigma$. Theo @cor:uafe-equal-maps, có một đường $e = \sigma$ giữa các tương đương. Khi đó
$$ p = \mathrm{ua}(\mathrm{idtoeqv}(p)) = \mathrm{ua}(\sigma), $$
nhờ $\theta_p^{-1}$ và $\mathrm{ap}_{\mathrm{ua}}$. @ex:uafe-fin3 chỉ ra rằng sáu vòng $\mathrm{ua}(\sigma)$ khác nhau. Vậy có đúng sáu vòng tại $\mathrm{Fin}(3)$, sai khác các đường.
:::

::: solution exr:uafe-weak-from-pointwise
Viết $H$ cho ánh xạ đã cho. Cho mỗi $P(x)$ có tâm $c_x$ và phép co rút $k_x$. Đặt $c := \lambda x.\, c_x$. Với $f : \prod_{x : A} P(x)$, đồng luân $x \mapsto k_x(f(x))$ đi từ $c$ tới $f$, nên $H(c, f)$ của đồng luân này là một đường $c = f$. Vậy tích co rút được với tâm $c$. Ta không dùng luật nào của $H$.

Chứng minh của @thm:uafe-funext trích dẫn @thm:uafe-weak-funext, @thm:mltt-choice-map, @prop:eqvt-singleton, @prop:eqvt-retract-contractible và @thm:eqvt-fundamental-identity. Chỉ kết quả đầu tiên dùng tiên đề. Thay nó bằng kết quả của đoạn thứ nhất, và chính chứng minh đó chỉ ra rằng mỗi $\mathrm{happly}$ là một tương đương. Vậy một ánh xạ theo chiều từ các đồng luân tới các đường, không kèm luật nào, đã đủ để suy ra tính ngoại diên của hàm ở dạng đầy đủ.
:::

::: solution exr:uafe-function-types
*Bằng quy nạp tương đương.* Cố định $A$ và $B$. Áp dụng @thm:uafe-equivalence-induction cho $(A', e)$ với họ
$$ P(A', e) := \prod_{B' : \mathcal{U}} \ \prod_{e' : B \simeq B'} \bigl((A \to B) \simeq (A' \to B')\bigr). $$
Tại $(A, \mathrm{id}_A)$, ta cần $(A \to B) \simeq (A \to B')$ với mọi $(B', e')$. Áp dụng quy nạp tương đương lần nữa, cho $(B', e')$. Tại $(B, \mathrm{id}_B)$, lấy $\mathrm{id}_{A \to B}$.

*Với tính ngoại diên của hàm.* Gọi $f$ và $f'$ là các ánh xạ của $e$ và $e'$. Gọi $(g, \eta, \varepsilon)$ và $(g', \eta', \varepsilon')$ là các nghịch đảo kèm hai đồng luân có được từ phần 1 của @lem:eqvt-biinv-inverse. Đặt $F(u) := f' \circ u \circ g$ và $G(v) := g' \circ v \circ f$. Với $u : A \to B$ và $x : A$,
$$ G(F(u))(x) \equiv g'(f'(u(g(f(x))))) = u(g(f(x))) = u(x), $$
nhờ $\eta'(u(g(f(x))))$ và $\mathrm{ap}_u(\eta(x))$. Tương tự, $F(G(v))(y) = v(y)$ nhờ $\varepsilon'(v(f(g(y))))$ và $\mathrm{ap}_v(\varepsilon(y))$. @thm:uafe-funext biến cả hai đồng luân thành các đường, và phần 2 của @lem:eqvt-biinv-inverse cho một phần tử của $\mathrm{biinv}(F)$. Chứng minh này không dùng $\mathrm{ua}$. Nó dùng được trong mỗi lý thuyết kiểu có tính ngoại diên của hàm.
:::

::: solution exr:uafe-w-nat
Viết $\mathrm{sup}(a, k)$ với $k : B(a) \to W$. Định nghĩa $\mathit{to} : \mathbb{N} \to W$ là
$$ \mathit{to}(0) := \mathrm{sup}(0_{\mathbf{2}}, z), \qquad \mathit{to}(\mathrm{succ}(n)) := \mathrm{sup}(1_{\mathbf{2}}, \lambda t.\, \mathit{to}(n)), $$
trong đó $z : \mathbf{0} \to W$ có được từ hàm khử của $\mathbf{0}$. Định nghĩa $\mathit{from} : W \to \mathbb{N}$ bằng đệ quy trên $W$ và theo từng trường hợp của nhãn: $\mathit{from}(\mathrm{sup}(0_{\mathbf{2}}, k)) := 0$ và $\mathit{from}(\mathrm{sup}(1_{\mathbf{2}}, k)) := \mathrm{succ}(\mathit{from}(k(\star)))$.

Quy nạp theo $n$ cho $\mathit{from}(\mathit{to}(n)) = n$. Tại $0$, cả hai vế đều được tính thành $0$. Tại $\mathrm{succ}(n)$, vế trái được tính thành $\mathrm{succ}(\mathit{from}(\mathit{to}(n)))$, và $\mathrm{ap}_{\mathrm{succ}}$ của giả thiết quy nạp là đường cần tìm.

Với hợp thành kia, dùng quy nạp trên $W$ vào họ $w \mapsto (\mathit{to}(\mathit{from}(w)) = w)$. Tại $\mathrm{sup}(a, k)$, ta có một giả thiết quy nạp $h : \prod_{b : B(a)} (\mathit{to}(\mathit{from}(k(b))) = k(b))$, và ta dùng quy nạp trên $\mathbf{2}$ theo $a$, với mọi $k$ và $h$.

- Tại $a \equiv 0_{\mathbf{2}}$, vế trái được tính thành $\mathrm{sup}(0_{\mathbf{2}}, z)$. Các ánh xạ $z$ và $k$ đi ra từ $\mathbf{0}$, nên $z = k$ theo phần 1 của @prop:uafe-universal. Đây là lần dùng thứ nhất của tính ngoại diên của hàm. Áp dụng $\mathrm{ap}_{\mathrm{sup}(0_{\mathbf{2}}, -)}$.
- Tại $a \equiv 1_{\mathbf{2}}$, vế trái được tính thành $\mathrm{sup}(1_{\mathbf{2}}, \lambda t.\, \mathit{to}(\mathit{from}(k(\star))))$. Tại mỗi $t : \mathbf{1}$, quy nạp trên $\mathbf{1}$ và $h(\star)$ cho một đường tới $k(t)$. @thm:uafe-funext cho một đường giữa các hàm, và đây là lần dùng thứ hai. Áp dụng $\mathrm{ap}_{\mathrm{sup}(1_{\mathbf{2}}, -)}$.

Phần 2 của @lem:eqvt-biinv-inverse cho $W \simeq \mathbb{N}$. @prop:indt-nat-w cũng có hai lần dùng này của tính ngoại diên của hàm, trong lý thuyết kiểu của Lean. Ở đó tính ngoại diên của hàm là một định lý của Lean, còn ở đây nó là @thm:uafe-funext.
:::

::: solution exr:uafe-sigma-to-a
Cho $A : \mathcal{U}_i$. Các ánh xạ $\mathrm{idtoeqv} : (X = A) \to (X \simeq A)$ tạo thành một họ trên $X : \mathcal{U}_i$, và mỗi ánh xạ trong đó là một tương đương theo tiên đề cho $\mathcal{U}_i$. Phần 1 của @thm:eqvt-total, với $\mathcal{U}_{i+1}$ làm vũ trụ, cho một tương đương
$$ \sum_{X : \mathcal{U}_i} (X = A) \to \sum_{X : \mathcal{U}_i} (X \simeq A). $$
Các ánh xạ $q \mapsto q^{-1}$ từ $X = A$ tới $A = X$ là các tương đương, vì $(q^{-1})^{-1} = q$ theo một luật của @sec:pths-concatenation, và theo chiều ngược lại cũng vậy. Phần 1 của @thm:eqvt-total lại cho một tương đương từ $\sum_{X} (A = X) \equiv \mathrm{singl}(A)$ tới $\sum_X (X = A)$. Kiểu $\mathrm{singl}(A)$ co rút được theo @prop:eqvt-singleton. Một kiểu có một tương đương đi tới nó từ một kiểu co rút được là một cái co rút của kiểu co rút được đó, nhờ một nghịch đảo phải. Vậy @prop:eqvt-retract-contractible, dùng hai lần, chỉ ra rằng $\sum_{X : \mathcal{U}_i} (X \simeq A)$ co rút được.
:::

::: solution exr:uafe-natural-endo
Viết $P(X) := X \to X$ và $p := \mathrm{ua}(\mathrm{exch})$. @def:pths-apd cho $\mathrm{apd}_g(p) : \mathrm{transport}^P(p, g(\mathbf{2})) = g(\mathbf{2})$. Theo @exr:uafe-transport-maps, vế trái bằng $\mathrm{exch} \circ g(\mathbf{2}) \circ \mathrm{exch}$. Áp dụng $\mathrm{happly}$ tại $b$:
$$ \mathrm{exch}\bigl(g(\mathbf{2})(\mathrm{exch}(b))\bigr) = g(\mathbf{2})(b). $$
Áp dụng $\mathrm{ap}_{\mathrm{exch}}$, và dùng đường $\mathrm{exch}(\mathrm{exch}(c)) = c$ có được từ quy nạp trên $\mathbf{2}$. Ta được $g(\mathbf{2})(\mathrm{exch}(b)) = \mathrm{exch}(g(\mathbf{2})(b))$.

Bây giờ quy nạp trên $\mathbf{2}$ cho một phần tử của $(c = 0_{\mathbf{2}}) + (c = 1_{\mathbf{2}})$ với $c := g(\mathbf{2})(0_{\mathbf{2}})$.

- Nếu $g(\mathbf{2})(0_{\mathbf{2}}) = 0_{\mathbf{2}}$, thì $g(\mathbf{2})(1_{\mathbf{2}}) \equiv g(\mathbf{2})(\mathrm{exch}(0_{\mathbf{2}})) = \mathrm{exch}(0_{\mathbf{2}}) \equiv 1_{\mathbf{2}}$. Vậy $g(\mathbf{2}) \sim \mathrm{id}_{\mathbf{2}}$, và @thm:uafe-funext cho $g(\mathbf{2}) = \mathrm{id}_{\mathbf{2}}$.
- Nếu $g(\mathbf{2})(0_{\mathbf{2}}) = 1_{\mathbf{2}}$, thì cùng phép tính đó cho $g(\mathbf{2})(1_{\mathbf{2}}) = 0_{\mathbf{2}}$, nên $g(\mathbf{2}) = \mathrm{exch}$.

Vậy ta được một phần tử của $(g(\mathbf{2}) = \mathrm{id}_{\mathbf{2}}) + (g(\mathbf{2}) = \mathrm{exch})$. Hàm $g := \lambda X.\, \mathrm{id}_X$ cho trường hợp thứ nhất. @exr:uafe-lem-exch chỉ ra rằng trường hợp thứ hai cũng có thể xảy ra, dưới một giả thiết.
:::

::: solution exr:uafe-monoids
*Các luật có nhiều nhất một chứng minh.* Cho $x, y : \mathbf{2}$. Nhờ tương đương $\mathbf{2} \simeq \mathbf{1} + \mathbf{1}$ của @sec:uafe-known, @thm:eqvt-ap-equivalence và @thm:pths-coproduct, kiểu $x = y$ tương đương với một kiểu đường trong $\mathbf{1}$ hoặc với $\mathbf{0}$. Các đường trong $\mathbf{1}$ tạo thành một kiểu co rút được, vì $\mathbf{1}$ co rút được (@sec:eqvt-contractible). Vậy hai phần tử bất kỳ của $x = y$ đều bằng nhau. Mỗi nhân tử của $\mathrm{Laws}(m, u)$ là một tích của các kiểu đường như thế, trên một hoặc ba biến. Hai phần tử của một nhân tử có các giá trị bằng nhau tại mỗi điểm, và @thm:uafe-funext, dùng một lần cho mỗi biến, làm cho chúng bằng nhau. Khi đó @thm:pths-sigma-paths làm cho hai phần tử bất kỳ của $\mathrm{Laws}(m, u)$ bằng nhau.

*Đường cần tìm.* Viết $L(X, m, u) := \mathrm{Laws}(m, u)$, một họ trên $\sum_{X : \mathcal{U}_0} S(X)$ với $S(X) := (X \to X \to X) \times X$. Ánh xạ
$$ r\bigl((X, (m, u)), l\bigr) := (X, (m, (u, l))) $$
đi từ $\sum_{w} L(w)$ tới $\sum_{X : \mathcal{U}_0} \mathrm{Mon}(X)$. @ex:uafe-and-or cho một đường $q : (\mathbf{2}, (\mathrm{and}, 1_{\mathbf{2}})) = (\mathbf{2}, (\mathrm{or}, 0_{\mathbf{2}}))$. Phần tử $\mathrm{transport}^L(q, l)$ nằm trong $\mathrm{Laws}(\mathrm{or}, 0_{\mathbf{2}})$, nên nó bằng $l'$ theo đoạn thứ nhất. @thm:pths-sigma-paths cho một đường từ $((\mathbf{2}, (\mathrm{and}, 1_{\mathbf{2}})), l)$ tới $((\mathbf{2}, (\mathrm{or}, 0_{\mathbf{2}})), l')$. Ảnh của nó qua $\mathrm{ap}_r$ là đường mà ta cần.
:::

::: solution exr:uafe-count-maps
Một ánh xạ $f : \mathrm{Fin}(3) \to \mathrm{Fin}(2)$ là một cách chọn thớ trên $1$, tức là một tập con gồm $k$ điểm trong ba điểm. Vậy các số đếm với $k = 0, 1, 2, 3$ là $1, 3, 3, 1$, với tổng $8 = 2^3$. Ánh xạ $f \circ \sigma$ có một thớ cùng cỡ, và hai ánh xạ có các thớ cùng cỡ thì sai khác nhau một hoán vị. Vậy có bốn lớp, mỗi $k$ một lớp.

Một hoán vị $\sigma$ có $f \circ \sigma = f$ khi và chỉ khi nó đưa thớ trên $1$ tới chính thớ đó, và do vậy cũng đưa thớ trên $0$ tới chính nó. Có $k! \, (3 - k)!$ hoán vị như thế, tức là $6, 2, 2, 6$. Tổng các nghịch đảo là
$$ \tfrac{1}{6} + \tfrac{1}{2} + \tfrac{1}{2} + \tfrac{1}{6} = \tfrac{4}{3} = \tfrac{8}{6} = \tfrac{2^3}{3!}. $$
Đây không phải là ngẫu nhiên. Một lớp với $s$ hoán vị như thế có $6 / s$ phần tử, nên tổng của $1/s$ trên các lớp là số ánh xạ chia cho $6$. Chương trình của `examples/F11/univalence` kiểm tra bốn số đếm và tổng này.
:::

::: solution exr:uafe-lean-group
Trong `Equiv.group`, tích trên `α` là `e.symm (e x * e y)`. Vậy `e (x * y)` là `e (e.symm (e x * e y))`, và `Equiv.apply_symm_apply` kết thúc chứng minh.

```lean
example {α β : Type} [Group β] (e : α ≃ β) :
    letI := e.group
    ∀ x y : α, e (x * y) = e x * e y := by
  intro x y
  exact e.apply_symm_apply _
```

Mỗi định lý về mọi nhóm áp dụng ngay được cho nhóm mới, vì nhóm đó là một thể hiện của `Group`. Một phát biểu nối `α` với `β` thì phải được chứng minh bằng tay. Chẳng hạn, đó là phát biểu rằng `e` đưa `1` tới `1`, và phát biểu rằng `e` là một đẳng cấu nhóm. Một tính chất của riêng nhóm `β` cũng phải được chuyển bằng tay. Chẳng hạn, tính giao hoán của `β` cần được chuyển riêng sang `α`. Với tiên đề đơn trị, @prop:uafe-transport-structure sẽ chuyển mỗi phát biểu về `(β, *)` sang `α` dọc theo một đường. Trong Lean điều này không làm được: ở đó tính đơn trị sai (@thm:idty-not-lean).
:::

::: solution exr:uafe-induction-gives-ua
1. Cố định $A$. Áp dụng giả thiết với $P(B, e) := (A = B)$ và $d := \mathrm{refl}_A$. Ta được $j : \prod_{B} \prod_{e : A \simeq B} (A = B)$ cùng với một đường $c : j(A, \mathrm{id}_A) = \mathrm{refl}_A$. Ta chỉ ra rằng $j_B$ là một nghịch đảo của $\mathrm{idtoeqv}$ kèm hai đồng luân.

    - Với $p : A = B$, quy nạp đường có gốc theo $p$ đưa $j(B, \mathrm{idtoeqv}(p)) = p$ về $j(A, \mathrm{id}_A) = \mathrm{refl}_A$, vì $\mathrm{idtoeqv}(\mathrm{refl}_A) \equiv \mathrm{id}_A$. Đường $c$ là đường cần tìm.
    - Với $e : A \simeq B$, áp dụng giả thiết lần nữa, với $P(B, e) := (\mathrm{idtoeqv}(j(B, e)) = e)$. Tại tâm, ta cần $\mathrm{idtoeqv}(j(A, \mathrm{id}_A)) = \mathrm{id}_A$, và $\mathrm{ap}_{\mathrm{idtoeqv}}(c)$ là một đường như thế.

    Phần 2 của @lem:eqvt-biinv-inverse cho $\mathrm{biinv}(\mathrm{idtoeqv})$.
2. Áp dụng @thm:eqvt-fundamental-identity tại điểm $A$, với họ $B \mapsto (A \simeq B)$ và phần tử $\mathrm{id}_A$, và với vũ trụ ngay trên $\mathcal{U}$ làm vũ trụ của định lý. Các ánh xạ $\mathrm{idtoeqv}$ đưa $\mathrm{refl}_A$ tới $\mathrm{id}_A$ theo phán đoán. Phát biểu 2 đúng theo giả thiết, nên phát biểu 1 đúng: mỗi $\mathrm{idtoeqv}$ là một tương đương.

Cùng với @lem:uafe-equivalences-contractible và @thm:uafe-equivalence-induction, điều này chỉ ra rằng từ mỗi điều trong ba điều sau ta suy ra được hai điều kia: tiên đề, tính co rút được của $\sum_B (A \simeq B)$, và quy nạp tương đương.
:::

::: solution exr:uafe-lem-exch
Viết $\mathrm{lem}(P, w) : P + \neg P$ cho giả thiết, trong đó $w$ là một chứng minh rằng hai phần tử bất kỳ của $P$ đều bằng nhau. Với $X : \mathcal{U}_0$, đặt
$$ F(X) := \sum_{f : X \to X} \ \prod_{x : X} \neg\bigl(f(x) = x\bigr), \qquad Q(X) := \mathrm{isContr}(F(X)). $$
Cả hai đều nằm trong $\mathcal{U}_0$. Hai phần tử bất kỳ của $Q(X)$ đều bằng nhau theo @prop:uafe-contractible-property: phần tử thứ nhất làm cho $Q(X)$ co rút được. Gọi chứng minh này là $w_X$. Định nghĩa $g(X)$ theo từng trường hợp của $\mathrm{lem}(Q(X), w_X)$. Tại $\mathrm{inl}(c)$, đặt $g(X) := \mathrm{pr}_1(\mathrm{pr}_1(c))$, đó là ánh xạ của tâm. Tại $\mathrm{inr}(n)$, đặt $g(X) := \mathrm{id}_X$. Với mỗi $X$, định nghĩa này quyết định xem $F(X)$ có co rút được hay không.

*$F(\mathbf{2})$ co rút được.* Theo @prop:mltt-true-false, và nhờ đảo ngược các đường với kiểu thứ hai, $0_{\mathbf{2}} = 1_{\mathbf{2}}$ và $1_{\mathbf{2}} = 0_{\mathbf{2}}$ là các kiểu rỗng, nên quy nạp trên $\mathbf{2}$ cho $\nu : \prod_{x} \neg(\mathrm{exch}(x) = x)$. Lấy tâm $(\mathrm{exch}, \nu)$. Cho $(f, \mu) : F(\mathbf{2})$. Nếu $f(0_{\mathbf{2}}) = 0_{\mathbf{2}}$, thì $\mu(0_{\mathbf{2}})$ cho một phần tử của $\mathbf{0}$. Vậy, xét từng trường hợp, $f(0_{\mathbf{2}}) = 1_{\mathbf{2}}$, và tương tự $f(1_{\mathbf{2}}) = 0_{\mathbf{2}}$. @thm:uafe-funext cho một đường $\mathrm{exch} = f$. Hai ánh xạ bất kỳ $Y \to \mathbf{0}$ đều bằng nhau, vì một phần tử của $\mathbf{0}$ cho một đường tại mỗi điểm, và @thm:uafe-funext áp dụng được. Do đó hai phần tử bất kỳ của $\prod_x \neg(f(x) = x)$ đều bằng nhau. @thm:pths-sigma-paths cho $(\mathrm{exch}, \nu) = (f, \mu)$. Gọi phần tử thu được là $c_0 : Q(\mathbf{2})$.

*$g(\mathbf{2}) = \mathrm{exch}$.* Dùng quy nạp theo $u$, ta chứng minh rằng với mỗi $u : Q(\mathbf{2}) + \neg Q(\mathbf{2})$, giá trị của phép xét từng trường hợp bằng $\mathrm{exch}$. Với $u \equiv \mathrm{inl}(c)$, phép co rút của $c_0$ cho $(\mathrm{exch}, \nu) = \mathrm{pr}_1(c)$, và $\mathrm{ap}_{\mathrm{pr}_1}$ cho $\mathrm{exch} = \mathrm{pr}_1(\mathrm{pr}_1(c))$. Với $u \equiv \mathrm{inr}(n)$, từ phần tử $n(c_0)$ của $\mathbf{0}$ ta suy ra được bất cứ điều gì. Áp dụng điều này cho $u := \mathrm{lem}(Q(\mathbf{2}), w_{\mathbf{2}})$.
:::
