---
title: "Bậc nhìn từ các vòng"
source: content/F11-homotopy-type-theory/05-n-types-hierarchy/07-ntyp-loops.md
source_hash: "b9e7ae7b"
translator: agent
reviewed_by: ""
---

Định nghĩa của $\mathrm{isTrunc}_{n+1}$ hỏi về mọi kiểu đường $x = y$. Mục này chỉ ra rằng chỉ cần xét các vòng. Một kiểu là một $n$-kiểu khi các không gian vòng chiều $n + 1$ của nó co rút được, tại mọi điểm. Vậy một kiểu bậc $n$ không có thông tin nào trong các vòng có chiều lớn hơn $n$.

## Hai bổ đề

::: lemma lem:ntyp-level-inhabited (Bậc có được từ một phần tử) {lean="none: every type of Lean is a set, so only the levels below 0 say something there, and math3-lean has no tie yet"}
Cho $n \ge -1$. Nếu $A \to \mathrm{isTrunc}_n(A)$ có một phần tử thì $A$ là một $n$-kiểu.
:::

::: proof
Viết $n = m + 1$ và cho $h : A \to \mathrm{isTrunc}_{m+1}(A)$. Với $x, y : A$, hạng thức $h(x)(x, y)$ là một phần tử của $\mathrm{isTrunc}_m(x = y)$. Vậy $\lambda x\, y.\, h(x)(x, y)$ là một phần tử của $\mathrm{isTrunc}_{m+1}(A)$.
:::

Điều kiện này là cần thiết: $\mathbf{0} \to \mathrm{isContr}(\mathbf{0})$ có một phần tử, nhờ quy nạp trên $\mathbf{0}$, nhưng $\mathbf{0}$ không co rút được.

::: lemma lem:ntyp-loops-level (Lên một bậc nhờ các vòng) {lean="none: every type of Lean is a set, so both sides of the statement hold there, and math3-lean has no tie yet"}
Cho $n \ge -1$. Một kiểu $A$ là một $(n + 1)$-kiểu khi và chỉ khi mỗi kiểu vòng $a = a$, với $a : A$, là một $n$-kiểu.
:::

::: proof
Nếu $A$ là một $(n + 1)$-kiểu thì các kiểu đường của nó là các $n$-kiểu theo định nghĩa, và $a = a$ là một trong số đó. Ngược lại, cho mỗi $a = a$ là một $n$-kiểu, và cho $y, z : A$. Ta đưa ra một ánh xạ $(y = z) \to \mathrm{isTrunc}_n(y = z)$, và khi đó @lem:ntyp-level-inhabited áp dụng được, vì $n \ge -1$. Cho $p : y = z$. Ánh xạ $q \mapsto q \bullet p^{-1}$ từ $y = z$ tới $y = y$ có nghịch đảo $q' \mapsto q' \bullet p$, với các đồng luân lấy từ các luật của @thm:idty-groupoid. Vậy $y = z$ tương đương với $n$-kiểu $y = y$, và nó là một $n$-kiểu theo phần 2 của @thm:ntyp-closure.
:::

Ở đây điều kiện này cũng cần thiết. Trong $\mathbf{2}$, mỗi kiểu vòng co rút được, vì $\mathbf{2}$ là một tập hợp (@lem:ntyp-decidable-closure và @thm:ntyp-hedberg), nên mỗi kiểu vòng là một $(-2)$-kiểu. Nhưng $\mathbf{2}$ không phải là một $(-1)$-kiểu, vì $0_{\mathbf{2}} = 1_{\mathbf{2}}$ rỗng (@prop:mltt-true-false). Các vòng không nhìn thấy việc hai điểm không được nối với nhau.

## Mọi không gian vòng đều giống nhau

Với một kiểu có điểm gốc $(A, a)$ và một vòng $p : a = a$, hai kiểu có điểm gốc $(a = a, p)$ và $(a = a, \mathrm{refl}_a)$ có cùng kiểu nền nhưng có điểm gốc khác nhau. Xem như các kiểu có điểm gốc, chúng bằng nhau.

::: lemma lem:ntyp-loops-homogeneous (Tính thuần nhất của các kiểu vòng) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $A : \mathcal{U}_i$, $a : A$ và $p : a = a$. Có một đường $(a = a, p) = (a = a, \mathrm{refl}_a)$ trong kiểu $\mathcal{U}_{i,\bullet}$ các kiểu có điểm gốc của $\mathcal{U}_i$. Chứng minh dùng tiên đề cho $\mathcal{U}_i$.
:::

::: proof
Đặt $\varphi(q) := q \bullet p^{-1}$, một tương đương từ $a = a$ tới chính nó, như trong chứng minh của @lem:ntyp-loops-level. Theo @thm:pths-sigma-paths, một đường trong $\mathcal{U}_{i,\bullet} \equiv \sum_{X : \mathcal{U}_i} X$ được dựng từ một đường $e : (a = a) = (a = a)$ trong $\mathcal{U}_i$ và một đường $\mathrm{transport}^{X \mapsto X}(e, p) = \mathrm{refl}_a$. Lấy $e := \mathrm{ua}(\varphi)$. Theo @lem:uafe-transport-ua, $\mathrm{transport}^{X \mapsto X}(e, p) = \varphi(p) \equiv p \bullet p^{-1}$, và luật $p \bullet p^{-1} = \mathrm{refl}_a$ của @thm:idty-groupoid kết thúc chứng minh.
:::

Không gian vòng bậc cao $\Omega^k$ của @def:pths-loops là một hàm $\mathcal{U}_{i,\bullet} \to \mathcal{U}_{i,\bullet}$, được định nghĩa bằng đệ quy theo $k$. Áp dụng $\mathrm{ap}$ của $\mathrm{pr}_1 \circ \Omega^k$ cho đường của bổ đề. Ta được một đường giữa kiểu nền của $\Omega^k(a = a, p)$ và kiểu nền của $\Omega^k(a = a, \mathrm{refl}_a)$ trong $\mathcal{U}_i$, và $\mathrm{idtoeqv}$ biến đường này thành một tương đương. Với $k := 0$, cả hai vế là kiểu $a = a$. Nhắc lại rằng $\Omega^{k+1}(A, a) \equiv \Omega^k(a = a, \mathrm{refl}_a)$ theo @def:pths-loops.

## Tiêu chuẩn

::: proposition prop:ntyp-loop-criterion (Tiêu chuẩn vòng) {lean="none: every type of Lean is a set, so only the levels below 0 say something there, and math3-lean has no tie yet"}
Cho $n \ge -1$ và $A : \mathcal{U}_i$. Khi đó $A$ là một $n$-kiểu khi và chỉ khi kiểu nền của $\Omega^{n+1}(A, a)$ co rút được với mọi $a : A$. Với $n \ge 0$, chứng minh dùng tiên đề cho $\mathcal{U}_i$.
:::

Với $n = -1$, ta có $\Omega^0(A, a) \equiv (A, a)$, và phát biểu nói rằng $A$ là một mệnh đề khi và chỉ khi mỗi $a : A$ làm cho $A$ co rút được. Với $n = 0$, phát biểu nói rằng $A$ là một tập hợp khi và chỉ khi mỗi kiểu $a = a$ co rút được, và đó là một dạng khác của @lem:ntyp-set-loops.

::: proof
Đặt $k := n + 1$, vậy $k \ge 0$ là một số tự nhiên và $n$ là bậc với $n + 1 \equiv k$. Ta chứng minh phát biểu cho mọi kiểu $A : \mathcal{U}_i$ cùng một lúc, nhờ quy nạp theo $k$.

Với $k = 0$, phát biểu chính là phát biểu của @prop:ntyp-prop-characterization rằng 1 và 2 kéo theo lẫn nhau.

Với bước quy nạp, giả sử phát biểu đúng với $k$ và với mọi kiểu, và cho $A : \mathcal{U}_i$. Ở đây $k \ge 0$, nên $k$ là bậc $n + 1$ với $n \ge -1$. Theo @lem:ntyp-loops-level, $A$ là một $k$-kiểu khi và chỉ khi mỗi $a = a$ là một $n$-kiểu, với $n + 1 \equiv k$. Theo giả thiết quy nạp, áp dụng cho kiểu $a = a$, điều này đúng khi và chỉ khi kiểu nền của $\Omega^k(a = a, p)$ co rút được với mọi $p : a = a$. Theo @lem:ntyp-loops-homogeneous và nhận xét sau đó, kiểu này tương đương với kiểu nền của $\Omega^k(a = a, \mathrm{refl}_a) \equiv \Omega^{k+1}(A, a)$, với mọi $p$. Vậy điều kiện này đúng với mọi $p$ khi và chỉ khi $\Omega^{k+1}(A, a)$ co rút được, theo phần 2 của @thm:ntyp-closure. Đó là phát biểu cho $k + 1$.
:::

@fig:ntyp-loops vẽ tiêu chuẩn này theo từng bậc.

::: figure fig:ntyp-loops {fig=f11-ntyp-loops width=0.85}
Tiêu chuẩn vòng cho các bậc đầu tiên. Cột $n$ ghi các kiểu $\Omega^k(A, a)$ với một điểm $a$ của một $n$-kiểu $A$. Các ô tô bóng là các kiểu co rút được, ứng với trường hợp $k \ge n + 1$. Một mệnh đề co rút được tại mỗi điểm của nó. Một tập hợp có các kiểu vòng co rút được. Một $1$-kiểu có thể có các vòng, như đường tròn, nhưng các kiểu vòng giữa các vòng của nó thì co rút được.
:::

::: example ex:ntyp-universe-not-set (Vũ trụ không phải là một tập hợp)
Áp dụng tiêu chuẩn cho $\mathcal{U}_0$ với $n = 0$. Nếu $\mathcal{U}_0$ là một tập hợp thì $\Omega(\mathcal{U}_0, \mathbf{2})$, với kiểu nền là $\mathbf{2} = \mathbf{2}$, sẽ co rút được. Khi đó hai vòng bất kỳ tại $\mathbf{2}$ sẽ bằng nhau. Nhưng @prop:uafe-universe-not-set cho một ánh xạ $(\mathrm{refl}_{\mathbf{2}} = \mathrm{ua}(\mathrm{exch})) \to \mathbf{0}$. Vậy $\mathcal{U}_0$ không phải là một tập hợp, và chỉ cần một điểm có một vòng không tầm thường là đủ để chỉ ra điều này.

Điểm $\mathbf{2}$ không cho ta thêm điều gì. Kiểu $\mathbf{2} = \mathbf{2}$ tương đương với $\mathbf{2}$ (@ex:uafe-two-matchings), và $\mathbf{2}$ là một tập hợp. Vậy $\Omega^2(\mathcal{U}_0, \mathbf{2})$ co rút được theo tiêu chuẩn cho $\mathbf{2} = \mathbf{2}$ với $n = 0$. Tiêu chuẩn cho một $1$-kiểu đòi hỏi điều này tại mọi điểm của $\mathcal{U}_0$, và một điểm không đủ để quyết định.
:::

::: check chk:ntyp-loops

1. Hãy phát biểu tiêu chuẩn với $n = 1$ bằng lời, dùng $\Omega^2$.
2. Vì sao @lem:ntyp-loops-level sai với $n = -2$? Hãy đưa ra kiểu đã dùng trong bài.
3. Trong @ex:ntyp-universe-not-set, không gian vòng nào của $\mathcal{U}_0$ tại $\mathbf{2}$ co rút được, và không gian vòng nào thì không?
:::
