---
title: "Lời giải"
source: content/F11-homotopy-type-theory/07-truncations-and-images/solutions.md
source_hash: "dded8979"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:trnc-opening
1. Số chiếc tất không phụ thuộc vào chiếc tất mà bạn lấy ra. Nhưng đó không phải là một câu hỏi về $\lVert A \rVert$. Sai khác các đường, kiểu đó có một điểm ngay khi trong ngăn kéo có một chiếc tất, nên nó không phân biệt được hai chiếc tất với sáu chiếc.
2. Hai điểm $\lvert x \rvert_0$ và $\lvert y \rvert_0$ bằng nhau khi tồn tại thuần túy một đường $x = y$. Hai chiếc tất của một đôi được nối bởi một đường, nên chúng cho một điểm. Các chiếc tất của những đôi khác nhau không được nối, nên ba đôi cho ba điểm khác nhau.
3. Không có điểm nào. Kiểu $\mathbf{0}$ là một mệnh đề, nên là một $n$-kiểu với mỗi $n \ge -1$. Phép quy nạp cho họ hằng $\mathbf{0}$, với ánh xạ rỗng trên $A$, cho các ánh xạ $\lVert A \rVert_0 \to \mathbf{0}$ và $\lVert A \rVert \to \mathbf{0}$.
:::

::: answer chk:trnc-propositional
1. Hệ quả cần một chứng minh rằng $B$ là một mệnh đề, mà $B$ không phải là mệnh đề. Thật vậy, không ánh xạ $\lVert B \rVert \to B$ nào có thể đến từ một quy tắc đồng nhất cho mọi kiểu, theo @prop:trnc-no-global-choice.
2. Kiểu $\lVert \mathbf{2} \rVert$ là một mệnh đề nhờ hàm tạo $\tau_{\mathbf{2}}$. Vậy hai điểm bất kỳ của nó bằng nhau, và $\tau_{\mathbf{2}}(\lvert 1_{\mathbf{2}} \rvert, \lvert 0_{\mathbf{2}} \rvert)$ là một đường.
3. Nó là một mệnh đề, nhờ $\tau$. Không có ánh xạ nào như thế. Ánh xạ đó sẽ đưa hai điểm bằng nhau $\lvert w_7 \rvert$ và $\lvert w_{13} \rvert$ tới $7$ và $13$, và @prop:pths-nat-codes bác bỏ $7 = 13$.
:::

::: answer chk:trnc-n
1. Ở bước 1, hai hàm trùng nhau theo phán đoán, và $\mathrm{refl}$ là một đường giữa chúng. Ở bước 2, quy nạp vào các đường chỉ cho một đường tại mỗi điểm, tức là một đồng luân. Một đường giữa hai hàm cần tính ngoại diên của hàm.
2. $\lVert \mathbf{0} \rVert_{-2} \equiv \mathbf{1}$ theo định nghĩa. Ánh xạ $\mathbf{0} \to \mathbf{1}$ không phải là một tương đương: một nghịch đảo sẽ đưa $\star$ tới một phần tử của $\mathbf{0}$.
3. Không. Mỗi $\lVert \mathbf{1} \rVert_{-1}$ co rút được, nên tổng tương đương với $\mathbf{1} + \mathbf{1}$, và kiểu này tương đương với $\mathbf{2}$ nhờ xét từng trường hợp. Kiểu $\mathbf{2}$ không phải là một mệnh đề, vì $0_{\mathbf{2}} \ne 1_{\mathbf{2}}$ theo @prop:mltt-true-false.
:::

::: answer chk:trnc-paths
1. Nó nói rằng $(\lvert 2 \rvert_0 = \lvert 3 \rvert_0) \simeq \lVert 2 = 3 \rVert_{-1}$. Kiểu $2 = 3$ có một ánh xạ tới $\mathbf{0}$ theo @prop:pths-nat-codes, và @cor:trnc-recursion mở rộng ánh xạ này tới $\lVert 2 = 3 \rVert$. Vậy $\lvert 2 \rvert_0 \ne \lvert 3 \rvert_0$.
2. Quy tắc quy nạp của $T = \lVert A \rVert_{n+1}$ chỉ nhận các họ $(n+1)$-kiểu. Họ hằng phải là một $(n+1)$-kiểu. Vũ trụ $\mathcal{U}_i$ không phải là $(n+1)$-kiểu, nhưng $\mathcal{U}_i^{\le n}$ là một $(n+1)$-kiểu, theo @thm:ntyp-type-of-types.
3. Nó nói rằng $\Omega(\lVert A \rVert_0, \lvert a \rvert_0) \simeq \lVert \Omega(A, a) \rVert_{-1}$. Vế phải là một mệnh đề có phần tử $\lvert \mathrm{refl}_a \rvert$, nên nó co rút được. Điều này khớp: không gian vòng của một tập hợp co rút được.
:::

::: answer chk:trnc-connected
1. Thớ của nó trên $\star$ tương đương với $\mathbf{0}$, và $\lVert \mathbf{0} \rVert$ rỗng, nên không co rút được. Vậy ánh xạ không phải là $(-1)$-liên thông. Mọi ánh xạ đều là $(-2)$-liên thông.
2. Ánh xạ $f$ là $(-1)$-liên thông theo @lem:trnc-unit-connected, nhưng $\mathbf{2}$ là một tập hợp và không phải là một mệnh đề. Một ánh xạ $s : \lVert \mathbf{2} \rVert \to \mathbf{2}$ có $s(\lvert 0_{\mathbf{2}} \rvert) = s(\lvert 1_{\mathbf{2}} \rvert)$, nhờ $\mathrm{ap}_s$ của một đường từ $\tau$. Vậy $s \circ f$ không bao giờ là ánh xạ đồng nhất của $\mathbf{2}$, và $\mathrm{pre}_f$ không phải là một tương đương.
3. Một ánh xạ như thế là $1$-liên thông trong cuốn sách này, và là $2$-liên thông theo cách đánh số cổ điển.
:::

::: answer chk:trnc-images
1. Nó là một toàn ánh: thớ của nó trên $\star$ tương đương với $\mathbf{2}$, và $\lvert 0_{\mathbf{2}} \rvert$ là một phần tử của $\lVert \mathbf{2} \rVert$. Nó không phải là một phép nhúng: thớ đó không phải là một mệnh đề, mà @cor:ntyp-embedding-fibres cần các thớ là các mệnh đề.
2. $\mathrm{im}_{-2}(f) \equiv \sum_{b : B} \mathbf{1}$, tương đương với $B$ qua $\mathrm{pr}_1$, và $h_f(a) \equiv (f(a), \star)$. Một ánh xạ là $(-2)$-chặt cụt khi các thớ của nó co rút được, và điều này đúng khi và chỉ khi nó là một tương đương, theo @thm:eqvt-contractible-fibres.
3. Kiểu $Y$ là một $n$-kiểu theo phần 2 của @thm:ntyp-closure, nên $\mathrm{isTrunc}_n(Y)$ có một phần tử. Nó là một mệnh đề theo phần 5 của @thm:ntyp-closure. Một mệnh đề có phần tử thì co rút được.
:::

::: answer chk:trnc-quotients
1. $A / R$ co rút được, với tâm $[0_{\mathbf{2}}]$. Họ $x \mapsto ([0_{\mathbf{2}}] = x)$ là một họ các mệnh đề, nên phần 1 của @prop:trnc-quotient-induction đưa nó về $x \equiv [a]$. Ở đó, $q(0_{\mathbf{2}}, a, \star)$ là đường cần tìm.
2. Ở các bước 2 và 3. Bước 2 dùng $\theta$ để chỉ ra rằng $h_a$ tôn trọng $R$, và bước 3 dùng nó để chỉ ra rằng $k$ tôn trọng $R$.
3. $A / R$ là một tập hợp nhờ hàm tạo $\tau^0$ của phép $0$-chặt cụt. Các kiểu đường của một tập hợp là các mệnh đề.
:::

::: answer chk:trnc-connectivity
1. Với $A := \mathbf{1}$, định lý nói rằng $\mathbf{1} * B$ là $(n + m + 2)$-liên thông với mọi $n$, nếu $B$ là $m$-liên thông. Vì $m \ge -2$, kiểu $\mathbf{1} * B$ là $k$-liên thông với mọi $k$. Riêng định lý này không nói rằng $\mathbf{1} * B$ co rút được.
2. Ở bậc $n - n - 2 = -2$. Vậy $\mathrm{pre}_f$ có các thớ co rút được và là một tương đương, và đó là phần 1 của @thm:trnc-connected-induction.
3. Đường tròn được định nghĩa bởi $\mathrm{base}$ và $\mathrm{loop}$, không phải là $\Sigma \mathbf{2}$, và $S^{n+1} \equiv \Sigma S^n$ chỉ đúng với $n \ge 1$ trong @def:hits-spheres. Phần 1 cho tính liên thông của $\Sigma \mathbf{2}$, và tương đương kia chuyển nó sang $S^1$.
:::

::: answer chk:trnc-known
1. Phân tích một ánh xạ thành một ánh xạ $n$-liên thông và một ánh xạ $n$-chặt cụt, như trong @thm:trnc-image-factorization. Nó ứng với phép $n$-chặt cụt, xem là một toán tử tình thái.
2. Ánh xạ $s \circ \lvert \cdot \rvert$. Với $x, y : X$, $\mathrm{ap}_s$ của đường $\tau_X(\lvert x \rvert, \lvert y \rvert)$ là một đường $s(\lvert x \rvert) = s(\lvert y \rvert)$.
3. Nó là một phép $0$-chặt cụt, và $\lVert \Omega^k(A, a) \rVert_0$ là một tập hợp nhờ hàm tạo $\tau^0$.
:::

## Bài tập

::: solution exr:trnc-inhabited
Kiểu $\lVert A \rVert$ là một mệnh đề nhờ $\tau_A$, và $\lvert a \rvert$ là một phần tử. Một mệnh đề có phần tử thì co rút được, theo @prop:ntyp-prop-characterization. Tâm là $\lvert a \rvert$, và $z \mapsto \tau_A(\lvert a \rvert, z)$ là một phép co rút. Chứng minh không dùng tiên đề nào.
:::

::: solution exr:trnc-prop-itself
Áp dụng @cor:trnc-recursion cho $B := P$ và $f := \mathrm{id}_P$. Nó cho $r : \lVert P \rVert \to P$ với $r(\lvert p \rvert) \equiv p$. Cả $P$ và $\lVert P \rVert$ đều là mệnh đề, kiểu thứ hai nhờ $\tau_P$. Vậy @lem:ntyp-logical-equivalence làm cho $\lvert \cdot \rvert$ là một tương đương với nghịch đảo $r$. Chứng minh không dùng tiên đề nào.
:::

::: solution exr:trnc-surjective-fin
Theo @thm:pths-coproduct, dùng nhiều lần, một kiểu đường giữa hai phần tử của $\mathrm{Fin}(k)$ co rút được nếu hai tên trùng nhau, và có một ánh xạ tới $\mathbf{0}$ nếu chúng khác nhau.

1. Ánh xạ $f$ là một toàn ánh. Xét từng trường hợp của $b : \mathrm{Fin}(3)$ cho phần tử của $\lVert \mathrm{fib}_f(b) \rVert$: lấy $\lvert (0, \mathrm{refl}) \rvert$, $\lvert (1, \mathrm{refl}) \rvert$ và $\lvert (2, \mathrm{refl}) \rvert$ với $b = 0, 1, 2$.
2. Ánh xạ $g$ thì không. Cho $(a, p) : \mathrm{fib}_g(2)$. Khi xét từng trường hợp của $a$, $p$ trở thành một đường $0 = 2$ hoặc $1 = 2$ trong $\mathrm{Fin}(3)$, và mỗi kiểu đó có một ánh xạ tới $\mathbf{0}$. Vậy có một ánh xạ $\mathrm{fib}_g(2) \to \mathbf{0}$, và @cor:trnc-recursion mở rộng nó thành $\lVert \mathrm{fib}_g(2) \rVert \to \mathbf{0}$. Một phần tử của $\prod_b \lVert \mathrm{fib}_g(b) \rVert$ sẽ cho một phần tử của $\mathbf{0}$ tại $b = 2$.
3. So sánh. Sai khác các đường, $\mathrm{fib}_f(0)$ có một phần tử $(0, \mathrm{refl})$ và $\mathrm{fib}_f(2)$ có một phần tử $(2, \mathrm{refl})$. Thớ $\mathrm{fib}_f(1)$ có hai phần tử, $(1, \mathrm{refl})$ và $(3, \mathrm{refl})$, và chúng khác nhau, vì nếu không thì $\mathrm{ap}_{\mathrm{pr}_1}$ sẽ cho $1 = 3$. Một lát cắt $s$ của $\mathrm{fib}_f$ được xác định, sai khác các đường, bởi $s(0)$, $s(1)$ và $s(2)$, nhờ xét từng trường hợp trên $\mathrm{Fin}(3)$ và tính ngoại diên của hàm. Vậy $\prod_b \mathrm{fib}_f(b)$ có hai phần tử: hai lát cắt của $f$. Kiểu $\prod_b \lVert \mathrm{fib}_f(b) \rVert$ là một mệnh đề theo phần 4 của @thm:ntyp-closure, nên nó có một phần tử, sai khác các đường.

Phép chặt cụt không giữ lại việc một lát cắt chọn điểm nào trong hai điểm $1$ và $3$ trên $1$. Một toàn ánh nói rằng mỗi thớ có phần tử theo nghĩa tồn tại thuần túy, và nó không chọn lát cắt nào.
:::

::: solution exr:trnc-join-examples
Theo phần 2 của @cor:trnc-spheres, $S^1$, $S^2$ và $S^3$ lần lượt là $0$-, $1$- và $2$-liên thông. Mọi mặt cầu đều nằm trong $\mathcal{U}_0$.

1. $S^1 * S^1$ là $(0 + 0 + 2)$-liên thông, tức là $2$-liên thông, theo @thm:trnc-join-connectivity.
2. $S^2 * S^3$ là $(1 + 2 + 2)$-liên thông, tức là $5$-liên thông.
3. $S^2 * S^2$ là $4$-liên thông, nên $\Sigma(S^2 * S^2)$ là $5$-liên thông theo phần 1 của @cor:trnc-spheres.

Bây giờ ta kiểm tra. Theo @cor:hits-join-of-spheres, $S^1 * S^1 \simeq S^3$ và $S^2 * S^3 \simeq S^6$. Ngoài ra $S^2 * S^2 \simeq S^5$, và phép treo tôn trọng các tương đương, theo đoạn đầu trong chứng minh của @cor:hits-join-circles. Vậy $\Sigma(S^2 * S^2) \simeq \Sigma S^5 \equiv S^6$. Theo @cor:trnc-spheres, $S^3$ là $2$-liên thông và $S^6$ là $5$-liên thông. Phần 3 của @lem:trnc-functor và phần 2 của @thm:ntyp-closure chuyển tính liên thông dọc theo một tương đương. Vậy cả hai con đường đều cho $2$, $5$ và $5$. Con đường thứ hai dùng tiên đề đơn trị cho $\mathcal{U}_0$.
:::

::: solution exr:trnc-product
Với $n = -2$, ánh xạ là $\star \mapsto (\star, \star)$ từ $\mathbf{1}$ tới $\mathbf{1} \times \mathbf{1}$. Cả hai kiểu đều co rút được, và một ánh xạ giữa hai kiểu co rút được là một tương đương. Cho $n \ge -1$, và đặt $L := \lVert A \times B \rVert_n$ và $M := \lVert A \rVert_n \times \lVert B \rVert_n$. Cả hai đều là $n$-kiểu, trong đó $M$ là $n$-kiểu theo phần 3 của @thm:ntyp-closure.

1. Ánh xạ $\varphi : L \to M$ có được từ quy nạp cho họ hằng $M$, với $d((a, b)) := (\lvert a \rvert_n, \lvert b \rvert_n)$ nhờ quy nạp trên các cặp.
2. Ánh xạ $\psi : M \to L$. Kiểu $\lVert B \rVert_n \to L$ là một $n$-kiểu theo phần 4 của @thm:ntyp-closure, trong đó có dùng tính ngoại diên của hàm cho $\mathcal{U}_i$. Quy nạp theo $u : \lVert A \rVert_n$ vào kiểu đó, với $\lvert a \rvert_n \mapsto \mathrm{ind}_n(\lvert b \rvert_n \mapsto \lvert (a, b) \rvert_n)$, cho $\psi_0 : \lVert A \rVert_n \to (\lVert B \rVert_n \to L)$. Đặt $\psi((u, v)) := \psi_0(u)(v)$. Khi đó $\psi((\lvert a \rvert_n, \lvert b \rvert_n)) \equiv \lvert (a, b) \rvert_n$.
3. $\psi \circ \varphi \sim \mathrm{id}_L$ nhờ quy nạp vào các đường. Tại $\lvert (a, b) \rvert_n$, cả hai vế đều là $\lvert (a, b) \rvert_n$.
4. $\varphi \circ \psi \sim \mathrm{id}_M$. Quy nạp trên các cặp cho $(u, v)$. Với $v$ cố định, họ $u \mapsto (\varphi(\psi((u, v))) = (u, v))$ là một họ các kiểu đường trong $n$-kiểu $M$, nên quy nạp đưa nó về $u \equiv \lvert a \rvert_n$. Quy nạp theo $v$ cũng theo cách đó cho $v \equiv \lvert b \rvert_n$. Ở đó cả hai vế đều là $(\lvert a \rvert_n, \lvert b \rvert_n)$.

Phần 2 của @lem:eqvt-biinv-inverse cho tương đương cần có. Tính ngoại diên của hàm chỉ được dùng ở bước 2, để một kiểu hàm là một $n$-kiểu. Khác với @cor:trnc-sum, ta không cần phép chặt cụt ở bên ngoài, vì tích của các $n$-kiểu là một $n$-kiểu.
:::

::: solution exr:trnc-image-least
Cả hai vế đều là mệnh đề, theo phần 4 của @thm:ntyp-closure, trong đó có dùng tính ngoại diên của hàm. Vậy theo @lem:ntyp-logical-equivalence, chỉ cần đưa ra các ánh xạ theo cả hai chiều.

1. Cho $d : \prod_a S(f(a))$, và cố định $b$. Kiểu $S(b)$ là một mệnh đề, nên @cor:trnc-recursion biến ánh xạ $(a, p) \mapsto \mathrm{transport}^S(p, d(a))$ trên $\mathrm{fib}_f(b)$ thành một ánh xạ $\lVert \mathrm{fib}_f(b) \rVert \to S(b)$.
2. Cho $e : \prod_b (\lVert \mathrm{fib}_f(b) \rVert \to S(b))$. Đặt $d(a) := e(f(a))(\lvert (a, \mathrm{refl}_{f(a)}) \rvert)$.

Một kiểu con của $B$ là một họ $S$ các mệnh đề, với ánh xạ $\mathrm{pr}_1 : \sum_b S(b) \to B$. Một ánh xạ $h : A \to \sum_b S(b)$ với $\mathrm{pr}_1 \circ h \sim f$ cũng chính là một phần tử của $\prod_a S(f(a))$, theo bước 2 trong chứng minh của @thm:trnc-image-factorization. Vậy vế trái nói rằng $f$ được phân tích qua $S$. Vế phải nói rằng mỗi điểm của $\mathrm{im}(f)$ nằm trong $S$. Vì $f \equiv g_f \circ h_f$ được phân tích qua chính $\mathrm{im}(f)$, $\mathrm{im}(f)$ là kiểu con nhỏ nhất mà $f$ được phân tích qua.
:::

::: solution exr:trnc-constant-maps
Gọi $c$ là tâm của kiểu co rút được $\lVert A \rVert_0$.

1. Ánh xạ $\kappa(y) := \lambda w.\, y$ là một tương đương $B \simeq (\lVert A \rVert_0 \to B)$. Nghịch đảo của nó là $g \mapsto g(c)$. Một hợp thành là $\mathrm{id}_B$ theo phán đoán. Với hợp thành kia, $\mathrm{ap}_g$ của một đường $c = w$ cho $g(c) = g(w)$ với mỗi $w$, và tính ngoại diên của hàm cho $\lambda w.\, g(c) = g$.
2. Phép hợp thành với $\lvert \cdot \rvert_0$ áp dụng trước là một tương đương $(\lVert A \rVert_0 \to B) \simeq (A \to B)$, theo phần 2 của @prop:trnc-universal, vì $B$ là một tập hợp.

Hợp thành của hai ánh xạ đưa $y$ tới $\lambda a.\, y \equiv \mathrm{const}(y)$. Hợp thành của các tương đương là một tương đương, theo @prop:eqvt-two-of-three. Chứng minh dùng tính ngoại diên của hàm cho $\mathcal{U}_{\max(i, j)}$, và cũng chứng minh đó dùng được ở mỗi bậc $n$.
:::

::: solution exr:trnc-circle-not-simply
Cho $Y := \mathcal{U}_0^{\le 0} \equiv \sum_{X : \mathcal{U}_0} \mathrm{isTrunc}_0(X)$, một kiểu của $\mathcal{U}_1$. Nó là một $1$-kiểu theo @thm:ntyp-type-of-types, với tiên đề cho $\mathcal{U}_0$. Giả sử $S^1$ là $1$-liên thông. Khi đó @cor:trnc-connected-constant với $j := 1$ làm cho $\mathrm{const} : Y \to (S^1 \to Y)$ là một tương đương, với tính ngoại diên của hàm cho $\mathcal{U}_1$.

1. Ánh xạ. Cho $u : \mathrm{isTrunc}_0(\mathbf{2})$, từ @thm:ntyp-hedberg. Mỗi $\mathrm{isTrunc}_0(X)$ là một mệnh đề theo phần 5 của @thm:ntyp-closure. Vậy theo @prop:ntyp-subtype-paths, có $\ell : (\mathbf{2}, u) = (\mathbf{2}, u)$ với $\mathrm{ap}_{\mathrm{pr}_1}(\ell) = \mathrm{ua}(\mathrm{exch})$. Cho $t := \mathrm{rec}((\mathbf{2}, u), \ell) : S^1 \to Y$, như trong @lem:hits-circle-rec. Khi đó $\mathrm{ap}_t(\mathrm{loop}) = \ell$.
2. Ánh xạ là hằng. Đặt $y := \mathrm{const}^{-1}(t)$. Khi đó $\mathrm{const}(y) = t$, và $\mathrm{happly}$ của đường này cho $H : \prod_x y = t(x)$. Theo @prop:pths-naturality cho $\mathrm{loop}$, $H(\mathrm{base}) \bullet \mathrm{ap}_t(\mathrm{loop}) = \mathrm{ap}_{\mathrm{const}(y)}(\mathrm{loop}) \bullet H(\mathrm{base})$. Ánh xạ $\mathrm{const}(y)$ là hằng, nên $\mathrm{ap}_{\mathrm{const}(y)}(\mathrm{loop}) = \mathrm{refl}$: nhờ quy nạp đường có gốc, một ánh xạ hằng đưa mọi đường tới $\mathrm{refl}$. Giản ước $H(\mathrm{base})$ bằng @thm:idty-groupoid. Vậy $\ell = \mathrm{ap}_t(\mathrm{loop}) = \mathrm{refl}$.
3. Mâu thuẫn. Áp dụng $\mathrm{ap}_{\mathrm{pr}_1}$: $\mathrm{ua}(\mathrm{exch}) = \mathrm{refl}_{\mathbf{2}}$. Vận chuyển $0_{\mathbf{2}}$ dọc theo cả hai vế trong họ $X \mapsto X$. Phần 1 của @lem:uafe-transport-ua cho $\mathrm{exch}(0_{\mathbf{2}}) \equiv 1_{\mathbf{2}}$ ở vế trái, và vế phải cho $0_{\mathbf{2}}$. Vậy $1_{\mathbf{2}} = 0_{\mathbf{2}}$, trái với @prop:mltt-true-false.

Chứng minh này không dùng phép chặt cụt của một kiểu đường, khác với @ex:trnc-circle-truncations. Nó dùng vũ trụ $\mathcal{U}_1$ thay cho các mã của @prop:hits-loop-nontrivial.
:::

::: solution exr:trnc-connected-compose
Với một họ $P$ trên $C$, ta có $\mathrm{pre}_{g \circ f} \equiv \mathrm{pre}_f \circ \mathrm{pre}_g$, trong đó $\mathrm{pre}_g : \prod_c P(c) \to \prod_b P(g(b))$ và $\mathrm{pre}_f : \prod_b P(g(b)) \to \prod_a P(g(f(a)))$. Nếu $P$ là một họ các $n$-kiểu, thì $P \circ g$ cũng vậy.

1. Cho $f$ và $g$ là $n$-liên thông, và cho $P : C \to \mathcal{U}_i$ là một họ các $n$-kiểu. Theo phần 1 của @thm:trnc-connected-induction, $\mathrm{pre}_g$ và $\mathrm{pre}_f$ là các tương đương, nên hợp thành của chúng cũng là một tương đương. Với mỗi $d$, nghịch đảo của nó cho một lát cắt $s$ kèm một đường $s \circ g \circ f = d$, và $\mathrm{happly}$ biến đường đó thành một đồng luân. Phần 2 của @thm:trnc-connected-induction làm cho $g \circ f$ là $n$-liên thông.
2. Cho $f$ và $g \circ f$ là $n$-liên thông. Khi đó $\mathrm{pre}_f$ và $\mathrm{pre}_{g \circ f}$ là các tương đương, nên $\mathrm{pre}_g$ cũng là một tương đương theo @prop:eqvt-two-of-three. Phần 2 của định lý làm cho $g$ là $n$-liên thông, như ở phần 1.

Cả hai phần đều dùng tính ngoại diên của hàm cho $\mathcal{U}_i$, thông qua phần 1 của định lý.
:::

::: solution exr:trnc-base-point
Kiểu $\lVert \mathbf{1} \rVert_0$ co rút được theo @cor:trnc-of-ntype, và $\lVert S^1 \rVert_0$ co rút được theo @ex:trnc-circle-truncations. Một ánh xạ giữa hai kiểu co rút được là một tương đương, nên $\lVert \hat b \rVert_0$ là một tương đương.

Theo @prop:trnc-point-connected với $n := 1$, $S^1$ là $1$-liên thông khi và chỉ khi $\hat b$ là $0$-liên thông. Theo @ex:trnc-circle-truncations, $S^1$ không phải là $1$-liên thông. Vậy $\hat b$ không phải là $0$-liên thông. Bước này dùng các tiên đề đơn trị cho $\mathcal{U}_0$ và $\mathcal{U}_1$.

Với khẳng định cuối, cho $g : S^1 \to \mathbf{1}$. Nó là $0$-liên thông, vì $S^1$ là $0$-liên thông, theo trường hợp thấp số 3 sau @def:trnc-connected. Hợp thành $g \circ \hat b : \mathbf{1} \to \mathbf{1}$ có các thớ co rút được, nên nó là $n$-liên thông với mỗi $n$. Nhưng $\hat b$ không phải là $0$-liên thông. Vậy $g \circ \hat b$ và $g$ là $0$-liên thông trong khi $\hat b$ thì không. Ngoài ra, một ánh xạ là một tương đương trên $\lVert \cdot \rVert_0$ không nhất thiết là $0$-liên thông.
:::

::: solution exr:trnc-suspension-prop
Với $p : P$, cho $e_p : \mathbf{1} \simeq P$ là ánh xạ $\star \mapsto p$. Nó là một tương đương, vì cả hai kiểu đều co rút được.

1. Các mã. Định nghĩa $\mathrm{code} : \Sigma P \to \mathcal{U}_i$ bằng phép quy nạp của @def:hits-pushout cho họ hằng $\mathcal{U}_i$, với $\mathrm{code}(\mathrm{N}) \equiv \mathbf{1}$ và $\mathrm{code}(\mathrm{S}) \equiv P$. Ở phía trên $\mathrm{merid}(p)$, ta cần một đường từ kết quả vận chuyển của $\mathbf{1}$ tới $P$. Phép vận chuyển trong một họ hằng là ánh xạ đồng nhất, chỉ sai khác một đường, nhờ quy nạp đường có gốc, và ta nối đường này với $\mathrm{ua}(e_p)$.
2. Mỗi $\mathrm{code}(x)$ là một mệnh đề. Họ $x \mapsto \mathrm{isProp}(\mathrm{code}(x))$ là một họ các mệnh đề, theo phần 5 của @thm:ntyp-closure. Quy nạp trên $\Sigma P$ vào họ này cần một giá trị tại $\mathrm{N}$ và một giá trị tại $\mathrm{S}$, vì một đường nằm trên $\mathrm{merid}(p)$ trong một họ các mệnh đề luôn tồn tại. Cả $\mathbf{1}$ và $P$ đều là mệnh đề.
3. Mã hóa. Với $q : \mathrm{N} = x$, đặt $\mathrm{encode}_x(q) := \mathrm{transport}^{\mathrm{code}}(q, \star)$.
4. Giải mã. Cho $F(x) := (\mathrm{code}(x) \to (\mathrm{N} = x))$. Đặt $d_{\mathrm{N}}(c) := \mathrm{refl}_{\mathrm{N}}$ và $d_{\mathrm{S}}(v) := \mathrm{merid}(v)$. Ở phía trên $\mathrm{merid}(p)$, ta cần $\mathrm{transport}^F(\mathrm{merid}(p), d_{\mathrm{N}}) = d_{\mathrm{S}}$. Theo @prop:pths-transport-functions, vế trái là $\lambda v.\, \mathrm{transport}^{\mathrm{N} = -}(\mathrm{merid}(p), \mathrm{refl}_{\mathrm{N}})$, vì $d_{\mathrm{N}}$ là hằng. Nhờ quy nạp đường có gốc, $\mathrm{transport}^{\mathrm{N} = -}(r, \mathrm{refl}) = r$ với mỗi đường $r$ đi từ $\mathrm{N}$. Với $v : P$, ta có $p = v$, vì $P$ là một mệnh đề, nên $\mathrm{merid}(p) = \mathrm{merid}(v)$. Tính ngoại diên của hàm cho đường cần tìm. Phép quy nạp cho $\mathrm{decode}_x : F(x)$ với $\mathrm{decode}_{\mathrm{N}} \equiv d_{\mathrm{N}}$.
5. Các hợp thành. Với $c : \mathrm{code}(x)$, có đường $\mathrm{encode}_x(\mathrm{decode}_x(c)) = c$, vì $\mathrm{code}(x)$ là một mệnh đề. Với $q : \mathrm{N} = x$, quy nạp đường có gốc theo $q$ với $x$ tự do đưa $\mathrm{decode}_x(\mathrm{encode}_x(q)) = q$ về $\mathrm{decode}_{\mathrm{N}}(\star) \equiv \mathrm{refl}_{\mathrm{N}}$.

Vậy $(\mathrm{N} = x) \simeq \mathrm{code}(x)$ với mỗi $x$, theo phần 2 của @lem:eqvt-biinv-inverse. Tại $x \equiv \mathrm{S}$, đó là $(\mathrm{N} = \mathrm{S}) \simeq P$.

Bây giờ ta chứng minh $\Sigma P$ là một tập hợp. Họ $x \mapsto \prod_y \mathrm{isProp}(x = y)$ là một họ các mệnh đề, theo các phần 4 và 5 của @thm:ntyp-closure. Vậy quy nạp theo $x$ đưa khẳng định về $x \equiv \mathrm{N}$ và $x \equiv \mathrm{S}$. Với $\mathrm{N}$, mỗi $\mathrm{N} = y$ tương đương với mệnh đề $\mathrm{code}(y)$, nên nó là một mệnh đề theo phần 2 của @thm:ntyp-closure. Với $\mathrm{S}$, lặp lại chứng minh với $\mathrm{N}$ và $\mathrm{S}$ đổi chỗ cho nhau: dùng $\mathrm{code}'(\mathrm{N}) \equiv P$, $\mathrm{code}'(\mathrm{S}) \equiv \mathbf{1}$, đường $\mathrm{ua}(e_p)^{-1}$ ở phía trên $\mathrm{merid}(p)$, và $\mathrm{merid}(v)^{-1}$ thay cho $\mathrm{merid}(v)$. Bước mới là đường nằm trên $\mathrm{merid}(p)$ cho phép giải mã. Kết quả vận chuyển của $v \mapsto \mathrm{merid}(v)^{-1}$ là một hàm trên $\mathbf{1}$. Nó đưa $c$ tới $\mathrm{merid}(p')^{-1} \bullet \mathrm{merid}(p)$ với một $p' : P$ nào đó. Vì $p' = p$, giá trị này bằng $\mathrm{refl}_{\mathrm{S}}$, giá trị của phép giải mã tại $\mathrm{S}$. Chứng minh cho $(\mathrm{S} = y) \simeq \mathrm{code}'(y)$. Chứng minh dùng tiên đề đơn trị cho $\mathcal{U}_i$.
:::

::: solution exr:trnc-diaconescu
Giả sử có $\mathrm{AC}_{i, i}$, và cho $P : \mathcal{U}_i$ là một mệnh đề. Ta chứng minh $P + \neg P$.

1. Đích là một mệnh đề. Kiểu $\neg P \equiv (P \to \mathbf{0})$ là một mệnh đề theo phần 4 của @thm:ntyp-closure. Một cặp trong $P \times \neg P$ cho một phần tử của $\mathbf{0}$. Vậy $P + \neg P$ là một mệnh đề theo @exr:ntyp-sum-prop.
2. Dữ liệu. $X := \Sigma P$ là một tập hợp trong $\mathcal{U}_i$, theo @exr:trnc-suspension-prop. Đặt $Y(x) := \mathrm{fib}_f(x)$. Mỗi $Y(x)$ là một tập hợp, theo phần 3 của @thm:ntyp-closure, vì $\mathbf{2}$ và $\Sigma P$ là các tập hợp.
3. $f$ là một toàn ánh. Họ $x \mapsto \lVert \mathrm{fib}_f(x) \rVert$ là một họ các mệnh đề. Vậy quy nạp trên $\Sigma P$ chỉ cần các giá trị $\lvert (0_{\mathbf{2}}, \mathrm{refl}) \rvert$ tại $\mathrm{N}$ và $\lvert (1_{\mathbf{2}}, \mathrm{refl}) \rvert$ tại $\mathrm{S}$.
4. Phép chọn. $\mathrm{AC}_{i, i}$ cho một phần tử của $\lVert \prod_x \mathrm{fib}_f(x) \rVert$. Theo bước 1 và @cor:trnc-recursion, ta có thể giả sử có một lát cắt $s : \prod_x \mathrm{fib}_f(x)$. Viết $s(x) \equiv (g(x), w(x))$ với $w(x) : f(g(x)) = x$.
5. Các trường hợp. Kiểu $\mathbf{2}$ có đẳng thức quyết định được, theo @lem:ntyp-decidable-closure. Vậy ta có một phần tử của $(g(\mathrm{N}) = g(\mathrm{S})) + \neg(g(\mathrm{N}) = g(\mathrm{S}))$. Trong trường hợp thứ nhất, cho $e : g(\mathrm{N}) = g(\mathrm{S})$. Khi đó $w(\mathrm{N})^{-1} \bullet \mathrm{ap}_f(e) \bullet w(\mathrm{S})$ là một đường $\mathrm{N} = \mathrm{S}$, và @exr:trnc-suspension-prop biến nó thành một phần tử của $P$. Trong trường hợp thứ hai, cho $m : \neg(g(\mathrm{N}) = g(\mathrm{S}))$. Với $p : P$, ta có $\mathrm{ap}_g(\mathrm{merid}(p)) : g(\mathrm{N}) = g(\mathrm{S})$, nên $m(\mathrm{ap}_g(\mathrm{merid}(p))) : \mathbf{0}$. Điều này cho $\neg P$.

Chứng minh dùng tiên đề đơn trị cho $\mathcal{U}_i$, thông qua @exr:trnc-suspension-prop, và dùng tính ngoại diên của hàm. Tập hợp $\Sigma P$ giữ vai trò của thương của $\mathbf{2}$ trong đó $0_{\mathbf{2}}$ và $1_{\mathbf{2}}$ được đồng nhất khi và chỉ khi $P$ đúng. F7 chứng minh cũng phép kéo theo đó trong lý thuyết kiểu của Lean (@thm:lkern-diaconescu). Ở đó phép chọn là tiên đề `Classical.choice`, lấy một phần tử của mỗi kiểu không rỗng, và chứng minh dùng các vị từ trên `Prop` thay cho $\Sigma P$.
:::

::: solution exr:trnc-weakly-constant
Chứng minh đi theo Kraus, Escardó, Coquand và Altenkirch, trong đó chứng minh của phần 1 là của Sattler [@krausescardocoquandaltenkirch2017, Lemma 4.1]. Họ viết $\mathrm{Fix}(f)$ với đường $x = f(x)$, còn ta dùng $f(x) = x$.

Phần 1. Theo @prop:ntyp-prop-characterization, chỉ cần đưa ra một ánh xạ $\mathrm{Fix}(f) \to \mathrm{isContr}(\mathrm{Fix}(f))$. Cho $(x_0, p_0) : \mathrm{Fix}(f)$. Với $x : X$, ánh xạ $q \mapsto c(x_0, x) \bullet q$ đi từ $f(x) = x$ tới $f(x_0) = x$. Nó là một tương đương, với nghịch đảo $q' \mapsto c(x_0, x)^{-1} \bullet q'$, theo @thm:idty-groupoid. Theo phần 1 của @thm:eqvt-total,
$$ \mathrm{Fix}(f) \simeq \sum_{x : X} \bigl(f(x_0) = x\bigr) \equiv \mathrm{singl}(f(x_0)). $$
Vế phải co rút được theo @prop:eqvt-singleton, nên $\mathrm{Fix}(f)$ co rút được theo phần 2 của @thm:ntyp-closure. Chỉ điểm $x_0$ được dùng, còn đường $p_0$ thì không.

Phần 2. Cho $s : \lVert X \rVert \to X$. Khi đó $s \circ \lvert \cdot \rvert$ là hằng yếu, với $c(x, y) := \mathrm{ap}_s(\tau_X(\lvert x \rvert, \lvert y \rvert))$. Ngược lại, cho $f$ là hằng yếu với $c$. Ánh xạ $x \mapsto (f(x), c(f(x), x))$ đi từ $X$ tới $\mathrm{Fix}(f)$, vì $c(f(x), x) : f(f(x)) = f(x)$. Theo phần 1 và @cor:trnc-recursion, nó mở rộng thành $\lVert X \rVert \to \mathrm{Fix}(f)$. Sau đó hợp thành với $\mathrm{pr}_1$.

Không tiên đề nào được dùng. Định lý cho thấy một điều bất ngờ: một ánh xạ $\lVert X \rVert \to X$ chỉ cần một ánh xạ hằng yếu từ $X$ vào chính nó, chứ không cần chọn một điểm [@krausescardocoquandaltenkirch2017, Theorem 4.5].
:::

::: solution exr:trnc-integers
Mỗi $R(x, y)$ là một kiểu đường của tập hợp $\mathbb{N}$ (@ex:ntyp-nat-hedberg), nên là một mệnh đề. Ta dùng các luật của phép cộng trên $\mathbb{N}$: kết hợp, giao hoán, và luật giản ước $m + k = n + k \to m = n$. Mỗi luật có được bằng quy nạp theo biến cuối, và luật giản ước dùng $(\mathrm{succ}(m) = \mathrm{succ}(n)) \simeq (m = n)$ của @prop:pths-nat-codes. Với các luật này, $R$ là phản xạ, đối xứng và bắc cầu.

1. Các đại diện. Cho $\mathrm{rep}(\mathrm{zero}) := (0, 0)$, $\mathrm{rep}(\mathrm{pos}(n)) := (n + 1, 0)$ và $\mathrm{rep}(\mathrm{neg}(n)) := (0, n + 1)$. Nếu $R(\mathrm{rep}(z), \mathrm{rep}(z'))$, thì $z = z'$. Hãy kiểm tra chín trường hợp: chẳng hạn, $R((n + 1, 0), (0, m + 1))$ nói rằng $n + 1 + m + 1 = 0$, và kiểu này có một ánh xạ tới $\mathbf{0}$ theo @prop:pths-nat-codes, còn $R((n + 1, 0), (m + 1, 0))$ cho $n = m$.
2. Ánh xạ đi xuống. Định nghĩa $h : \mathbb{N} \times \mathbb{N} \to \mathbb{Z}$ bởi $h(0, 0) := \mathrm{zero}$, $h(0, b + 1) := \mathrm{neg}(b)$, $h(a + 1, 0) := \mathrm{pos}(a)$ và $h(a + 1, b + 1) := h(a, b)$. Khi đó $h(\mathrm{rep}(z)) \equiv z$ trong mỗi trường hợp.
3. Mỗi cặp có quan hệ với đại diện của nó: $R(x, \mathrm{rep}(h(x)))$. Ta quy nạp theo $a$ với mọi $b$: ba trường hợp đầu là tính phản xạ. Trong trường hợp $(a + 1, b + 1)$, đặt $(c, d) := \mathrm{rep}(h(a, b))$. Giả thiết quy nạp cho $a + d = c + b$. Áp dụng $\mathrm{succ}$ vào hai vế, và dùng các luật của phép cộng để có $(a + 1) + d = c + (b + 1)$.
4. $h$ tôn trọng $R$. Nếu $R(x, y)$, thì tính đối xứng và tính bắc cầu cùng với bước 3 cho $R(\mathrm{rep}(h(x)), \mathrm{rep}(h(y)))$, và bước 1 cho $h(x) = h(y)$.

Kiểu $\mathbb{Z}$ là một tập hợp theo nhận xét sau @ex:ntyp-nat-hedberg. Phần 2 của @prop:trnc-quotient-induction cho $\bar h : (\mathbb{N} \times \mathbb{N}) / R \to \mathbb{Z}$ với các đường $\bar h([x]) = h(x)$. Đặt $\psi(z) := [\mathrm{rep}(z)]$. Khi đó $\bar h(\psi(z)) = h(\mathrm{rep}(z)) \equiv z$. Với $\psi(\bar h(u)) = u$, họ này là một họ các mệnh đề, vì thương là một tập hợp. Phần 1 của @prop:trnc-quotient-induction đưa nó về $u \equiv [x]$. Ở đó, $\mathrm{ap}_\psi$ của đường $\bar h([x]) = h(x)$, tiếp theo là $q$ áp dụng cho dạng đối xứng của bước 3, cho $\psi(\bar h([x])) = [x]$. Phần 2 của @lem:eqvt-biinv-inverse cho tương đương cần có. Chứng minh dùng tính ngoại diên của hàm cho $\mathcal{U}_0$ và không dùng tính đơn trị.
:::

::: solution exr:trnc-generated-relation
Mỗi $\tilde R(a, b)$ là một mệnh đề nhờ $\tau$. Vì $\tilde R$ và các kiểu đường của một thương tập hợp là các mệnh đề, @cor:trnc-recursion cho phép mỗi chứng minh dưới đây bắt đầu từ một phần tử của một $Z_k(a, b)$ nào đó.

1. Tính phản xạ: $\lvert (0, \mathrm{refl}_a) \rvert$.
2. Tính bắc cầu. Một ánh xạ $Z_k(a, b) \times Z_l(b, c) \to Z_{k + l}(a, c)$ có được bằng quy nạp theo $l$. Với $l = 0$, vận chuyển dọc theo đường $b = c$. Với $l + 1$, phần tử là $(c', z, w)$ với $z : Z_l(b, c')$ và $w$ là một bước từ $c'$ tới $c$. Giả thiết quy nạp áp dụng cho $z$ cho $Z_{k + l}(a, c')$, và $w$ kéo dài nó thành $Z_{k + l + 1}(a, c)$.
3. Tính đối xứng. Một ánh xạ $Z_k(a, b) \to Z_k(b, a)$ có được bằng quy nạp theo $k$. Với $k = 0$, lấy nghịch đảo của đường. Với $k + 1$, phần tử là $(c, z, w)$. Bước $w$, sau khi đổi chỗ hai vế của nó, nằm trong $Z_1(b, c)$. Giả thiết quy nạp cho $Z_k(c, a)$, và tính bắc cầu cho $Z_{1 + k}(b, a)$. Đường $1 + k = k + 1$ chuyển nó thành một phần tử của $Z_{k + 1}(b, a)$.

Bây giờ xét hai thương. Ánh xạ $\alpha$ có được từ phần 2 của @prop:trnc-quotient-induction áp dụng cho $a \mapsto [a]_{\tilde R}$. Ánh xạ này tôn trọng $R$, vì $r : R(a, b)$ cho $\lvert (1, (a, \mathrm{refl}_a, \mathrm{inl}(r))) \rvert : \tilde R(a, b)$, và $q$ cho $[a]_{\tilde R} = [b]_{\tilde R}$. Ánh xạ $\beta$ có được từ $a \mapsto [a]_R$. Ánh xạ này tôn trọng $\tilde R$: từ $Z_k(a, b)$, quy nạp theo $k$ cho $[a]_R = [b]_R$. Với $k = 0$, lấy $\mathrm{ap}$ của đường. Với $k + 1$, nối đường $[a]_R = [c]_R$ từ giả thiết quy nạp với $q(c, b, r)$ hoặc với $q(b, c, r)^{-1}$.

Với $\beta(\alpha(x)) = x$, họ này là một họ các mệnh đề, nên phần 1 của @prop:trnc-quotient-induction đưa nó về $x \equiv [a]_R$. Ở đó, $\mathrm{ap}_\beta$ của đường $\alpha([a]_R) = [a]_{\tilde R}$, tiếp theo là đường $\beta([a]_{\tilde R}) = [a]_R$, cho khẳng định. Hợp thành kia cũng làm như vậy. Phần 2 của @lem:eqvt-biinv-inverse cho tương đương cần có, và nó đưa $[a]$ tới $[a]$, chỉ sai khác một đường. Cả hai thương đều dùng tính ngoại diên của hàm, và chứng minh không dùng tính đơn trị.
:::

::: solution exr:trnc-image-count
Một ánh xạ $\mathrm{Fin}(3) \to \mathrm{Fin}(4)$ là một danh sách gồm ba giá trị, nên có $4^3 = 64$ ánh xạ. Một ánh xạ có ảnh đúng bằng một tập $S$ gồm $s$ điểm là một toàn ánh lên $S$. Có $\binom{4}{s}$ cách chọn $S$.

1. $s = 1$: có một toàn ánh lên mỗi điểm, nên có $4$ ánh xạ.
2. $s = 2$: có $2^3 - 2 = 6$ toàn ánh lên một tập gồm hai điểm, nên có $6 \cdot 6 = 36$ ánh xạ.
3. $s = 3$: các toàn ánh từ ba điểm lên ba điểm là $3! = 6$ song ánh, nên có $4 \cdot 6 = 24$ ánh xạ.

Tổng là $4 + 36 + 24 = 64$. Ảnh của $f$ chứa mọi giá trị của $f$, và mỗi tập con chứa mọi giá trị của $f$ đều chứa ảnh. Đây là @exr:trnc-image-least cho các tập hữu hạn.

Chương trình liệt kê mọi ánh xạ từ $n$ điểm tới $k$ điểm. Với mỗi ánh xạ, nó tính ảnh, đếm các ánh xạ theo số điểm của ảnh, và kiểm tra rằng ảnh là tập con nhỏ nhất mà ánh xạ được phân tích qua. Phép kiểm thử so sánh các số đếm với $\binom{k}{s}$ nhân với số toàn ánh lên $s$ điểm, với $n, k \le 4$.

```go file=examples/F11/truncation/truncation.go region=images
// Image returns the sorted list of the values of the map f from the points
// 0 to len(f)-1 to the points 0 to k-1.
func Image(f []int, k int) []int {
    in := make([]bool, k)
    for _, b := range f {
        in[b] = true
    }
    var im []int
    for b, ok := range in {
        if ok {
            im = append(im, b)
        }
    }
    return im
}

// ImageCounts returns a list c with c[s] the number of maps from n points
// to k points whose image has s points.
func ImageCounts(n, k int) []int {
    counts := make([]int, k+1)
    if k == 0 {
        if n == 0 {
            counts[0] = 1
        }
        return counts
    }
    f := make([]int, n)
    for {
        counts[len(Image(f, k))]++
        i := 0
        for i < n && f[i] == k-1 {
            f[i] = 0
            i++
        }
        if i == n {
            return counts
        }
        f[i]++
    }
}

// LeastSubset reports whether the image of f is the least subset of the
// points 0 to k-1 through which f factors. A subset is a bit mask, and f
// factors through it if the mask contains every value of f.
func LeastSubset(f []int, k int) bool {
    im := 0
    for _, b := range Image(f, k) {
        im |= 1 << b
    }
    for s := 0; s < 1<<k; s++ {
        factors := true
        for _, b := range f {
            if s&(1<<b) == 0 {
                factors = false
            }
        }
        if s == im && !factors {
            return false
        }
        if factors && im&^s != 0 {
            return false
        }
    }
    return true
}
```

Phép kiểm tra xét các ánh xạ giữa các tập hữu hạn. Ở đây mỗi $\lVert \mathrm{fib}_f(b) \rVert$ co rút được hoặc rỗng, như trong @ex:trnc-image-fin, nên $\mathrm{im}(f)$ là một tập con theo nghĩa thông thường. Chương trình không kiểm tra điều gì về các kiểu có các đường không tầm thường.
:::

::: solution exr:trnc-lean-range
```lean
import Mathlib.Data.Set.Image

example {α β : Type} (f : α → β) :
    Function.Surjective (Set.rangeFactorization f) ∧
    Function.Injective (Subtype.val : Set.range f → β) ∧
    Subtype.val ∘ Set.rangeFactorization f = f ∧
    ∀ S : Set β, (∀ a, f a ∈ S) → Set.range f ⊆ S := by
  refine ⟨Set.rangeFactorization_surjective, Subtype.val_injective, rfl, ?_⟩
  intro S hS
  exact Set.range_subset_iff.mpr hS
```

Lời giải này đã được kiểm tra bằng Lean 4.36.0 trên máy kiểm thử của chúng tôi.

Trong Lean, `Set.range f` là một tập con của `β` với quan hệ thuộc nằm trong `Prop`, tương ứng với $\mathrm{im}(f)$. Chứng minh tính toàn ánh trong Mathlib mở một phần tử của `∃ a, f a = b`, một mệnh đề, để nêu tên một nghịch ảnh. Đây là bước mà @def:trnc-image làm rõ bằng $\lVert \mathrm{fib}_f(b) \rVert$. Phân tích đúng bằng `rfl`, giống như $g_f \circ h_f \equiv f$ đúng theo phán đoán trong @sec:trnc-images. Lean không có khái niệm nào tương ứng với $n$-ảnh với $n \ge 0$, vì đẳng thức của nó không phân biệt chứng minh.
:::
