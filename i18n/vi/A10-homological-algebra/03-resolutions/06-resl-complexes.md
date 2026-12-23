---
title: "Giải thức của một phức"
source: content/A10-homological-algebra/03-resolutions/06-resl-complexes.md
source_hash: "21570784"
translator: agent
reviewed_by: ""
---

## Cả một phức cùng một lúc

Một giải thức nội xạ $\eta\colon M \to I$ là một tựa đẳng cấu từ một phức có một số hạng. Bây giờ ta làm điều tương tự cho một phức $C$ có nhiều số hạng. Nếu ta nhúng mỗi $C^i$ vào một vật nội xạ, các số hạng mới mang theo đối đồng điều mới. Vậy chứng minh thêm từng số hạng một, và một đối tích thớ tạo ra số hạng đúng (@fig:resl-complex).

::: lemma lem:resl-pushout (Đối tích thớ của một đơn cấu) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Trong một phạm trù abel, cho $v\colon Y \to X$ là đơn cấu và $e\colon Y \to C$ là một cấu xạ. Cho $S$ là đối hạt nhân của $(v, -e)\colon Y \to X \oplus C$, với các cấu xạ $j_X\colon X \to S$ và $j_C\colon C \to S$. Khi đó

1. $j_Xv = j_Ce$, và $j_C$ là đơn cấu;
2. $v$ cảm sinh một đẳng cấu $\ker e \to \ker j_X$;
3. $j_C$ cảm sinh một đẳng cấu $C/\operatorname{im} e \to S/\operatorname{im} j_X$.
:::

::: proof
Phương trình ở phần 1 là định nghĩa của $S$. Ta săn bằng phủ (@prop:chcx-covers). Cho $(x, c)$ là một cặp với $j_Xx + j_Cc = 0$. Sau một phủ nó là $(vy, -ey)$ với $y$ nào đó, vì $Y \to X \oplus C \to S$ là khớp tại $X \oplus C$. Nếu $x = 0$ thì $y = 0$, vì $v$ là đơn cấu, và $c = 0$. Vậy $j_C$ là đơn cấu. Nếu $c = 0$ thì $ey = 0$ và $x = vy$. Vậy $\ker e \to \ker j_X$ là toàn cấu, và nó là đơn cấu vì $v$ là đơn cấu. Với phần 3, cả $S/\operatorname{im} j_X$ và $C/\operatorname{im} e$ đều là thương của $X \oplus C$ theo $X$ và ảnh của $(v, -e)$.
:::

::: theorem thm:resl-complex-injective (Giải thức nội xạ của một phức) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $\mathcal{A}$ là một phạm trù abel có đủ vật nội xạ, và cho $C$ là một phức với $C^i = 0$ với mọi $i < m$. Có một phức $I$ các vật nội xạ với $I^i = 0$ với $i < m$, và một tựa đẳng cấu $u\colon C \to I$ là đơn cấu ở từng bậc.
:::

::: figure fig:resl-complex {fig=a10-resl-complex width=0.95}
Bậc thang của chứng minh. Bước có màu tạo ra $I^{n+1}$ từ đối tích thớ $S$ của $I^n/B^n(I)$ và $C^{n+1}$ trên $C^n/B^n(C)$. Vi phân của $I$ và mũi tên dọc mới đều đi qua $S$.
:::

::: proof
Ta dùng quy nạp. Giả sử ta có $I^i$, $u^i$ và $d^{i-1}\colon I^{i-1} \to I^i$ với mọi $i \leq n$, sao cho $u$ giao hoán với $d$, mỗi $u^i$ là đơn cấu, và

- (a) $H^i(u)$ là một đẳng cấu với $i < n$;
- (b) $u^n$ cảm sinh một đơn cấu $v\colon C^n/B^n(C) \to I^n/B^n(I)$.

Với $n = m - 1$ mọi vật đều là $0$. Với bước tiếp theo, đặt $Y = C^n/B^n(C)$ và $X = I^n/B^n(I)$. Cho $e\colon Y \to C^{n+1}$ là cấu xạ cảm sinh bởi $d$. Khi đó $\ker e = H^n(C)$ và $\operatorname{im} e = B^{n+1}(C)$. Cho $S$ như trong @lem:resl-pushout, và chọn một đơn cấu $S \to I^{n+1}$ vào một vật nội xạ. Định nghĩa $d^n$ và $u^{n+1}$ là các hợp thành
$$ I^n \to X \xrightarrow{j_X} S \to I^{n+1}, \qquad C^{n+1} \xrightarrow{j_C} S \to I^{n+1} . $$
Khi đó $d^nd^{n-1} = 0$, và $u^{n+1}$ là đơn cấu. Từ $j_Xv = j_Ce$ ta được $d^nu^n = u^{n+1}d$. Hạt nhân của $X \to I^{n+1}$ là $H^n(I)$, và nó là $\ker j_X$. Vậy phần 2 của bổ đề nói rằng $H^n(u)$ là một đẳng cấu, và (a) đúng với $n + 1$. Ảnh của $d^n$ là $\operatorname{im} j_X$, nên phần 3 cho $C^{n+1}/B^{n+1}(C) \cong S/\operatorname{im} j_X \subseteq I^{n+1}/B^{n+1}(I)$, tức là (b) với $n + 1$.
:::

## Phức các vật nội xạ

Giữa các phức bị chặn dưới các vật nội xạ, một tựa đẳng cấu là một tương đương đồng luân. Lý do là một dạng thứ hai của định lý so sánh.

::: lemma lem:resl-acyclic-maps (Ánh xạ từ một phức acyclic) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $A$ là một phức acyclic, và cho $I$ là một phức bị chặn dưới các vật nội xạ. Khi đó mỗi cấu xạ $f\colon A \to I$ đồng luân với $0$.
:::

::: proof
Ta dựng $s^i\colon A^i \to I^{i-1}$ với $f^i = ds^i + s^{i+1}d$ với mọi $i$. Với $i$ đủ nhỏ ta có $I^i = 0$ và $I^{i-1} = 0$, và ta lấy $s^i = 0$. Giả sử $s^i$ đã có với $i \leq n$, với phương trình đúng với $i < n$. Cho $g = f^n - ds^n\colon A^n \to I^n$. Khi đó $gd = df^{n-1} - ds^nd = df^{n-1} - d(f^{n-1} - ds^{n-1}) = 0$. Vậy $g$ xác định trên $A^n/B^n(A) = A^n/Z^n(A)$, một vật con của $A^{n+1}$ qua $d$. Vì $I^n$ là nội xạ, $g$ mở rộng được thành $s^{n+1}\colon A^{n+1} \to I^n$ với $s^{n+1}d = g$.
:::

::: theorem thm:resl-injective-qis (Tựa đẳng cấu giữa các phức nội xạ) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $I$ và $J$ là các phức bị chặn dưới các vật nội xạ. Khi đó mỗi tựa đẳng cấu $f\colon I \to J$ là một tương đương đồng luân.
:::

::: proof
Nón $E$ của $f$ có các số hạng $I^{i+1} \oplus J^i$. Chúng là nội xạ, và $E$ bị chặn dưới. Theo @cor:lexh-cone-qis $E$ là acyclic, nên đồng nhất của nó đồng luân với $0$ theo @lem:resl-acyclic-maps. Do đó $E$ co rút được, và $f$ là một tương đương đồng luân (@thm:lexh-cone-contractible).
:::

::: proposition prop:resl-qis-hom (Ánh xạ vào một phức các vật nội xạ) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $s\colon A \to B$ là một tựa đẳng cấu giữa các phức, và cho $I$ là một phức bị chặn dưới các vật nội xạ. Khi đó ánh xạ $\operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(B, I) \to \operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(A, I)$ với $g \mapsto gs$ là song ánh.
:::

::: proof
Dãy khớp dài các lớp đồng luân cho nón $E$ của $s$ (@cor:lexh-hom-sequence) có ánh xạ đã cho nằm giữa $\operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(E, I)$ và $\operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(E, I[1])$. Nón $E$ là acyclic (@cor:lexh-cone-qis), nên cả hai nhóm bằng $0$ theo @lem:resl-acyclic-maps.
:::

Bây giờ cho $u\colon C \to I$ và $u'\colon C \to I'$ là hai tựa đẳng cấu đến các phức bị chặn dưới các vật nội xạ. Mệnh đề cho đúng một lớp $g\colon I \to I'$ trong $\mathsf{K}(\mathcal{A})$ với $gu = u'$, và nó là một đẳng cấu trong $\mathsf{K}(\mathcal{A})$. Theo cùng cách, một cấu xạ $C \to C'$ cho đúng một lớp $I \to I'$. Chương 12 dựng phạm trù dẫn xuất từ hai sự kiện này.

::: example ex:resl-two-term (Một phức có hai số hạng)
Cho $C$ là $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ ở các bậc $0$ và $1$. Ta làm theo chứng minh.

1. Ở bậc $0$ lấy $I^0 = \mathbb{Q}$, với $u^0$ là phép nhúng.
2. Đối tích thớ là $S = (\mathbb{Q} \oplus \mathbb{Z})/\langle (1, -2) \rangle$. Ánh xạ $(x, c) \mapsto (2x + c,\ c + 2\mathbb{Z})$ là một đẳng cấu từ $S$ đến $\mathbb{Q} \oplus \mathbb{Z}/2$. Ta nhúng nó vào $I^1 = \mathbb{Q} \oplus \mathbb{Q}/\mathbb{Z}$, và được $d^0(x) = (2x, 0)$ và $u^1(c) = (c, \tfrac{c}{2})$.
3. Bây giờ $X = I^1/\operatorname{im} d^0 = \mathbb{Q}/\mathbb{Z}$ và $C^2 = 0$. Vậy $S$ là thương của $\mathbb{Q}/\mathbb{Z}$ theo $\{0, \tfrac12\}$. Nó lại là $\mathbb{Q}/\mathbb{Z}$, với $j_X = 2$. Vậy $I^2 = \mathbb{Q}/\mathbb{Z}$ và $d^1(q, r) = 2r$, và $d^1$ là toàn ánh.

Kết quả là $\mathbb{Q} \to \mathbb{Q} \oplus \mathbb{Q}/\mathbb{Z} \to \mathbb{Q}/\mathbb{Z}$. Đối đồng điều duy nhất của nó là $\{r : 2r = 0\} \cong \mathbb{Z}/2$ ở bậc $1$, như với $C$. Ánh xạ thứ nhất tách ra một phức co rút được $\mathbb{Q} \to \mathbb{Q}$. Phần còn lại là giải thức nội xạ $\mathbb{Q}/\mathbb{Z} \xrightarrow{2} \mathbb{Q}/\mathbb{Z}$ của $\mathbb{Z}/2$, chuyển đến bậc $1$.
:::

## Các khẳng định đối ngẫu

Trong $\mathcal{A}^{\mathrm{op}}$ các khẳng định của mục này nói như sau.

::: corollary cor:resl-complex-projective (Giải thức xạ ảnh của một phức) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $\mathcal{A}$ là một phạm trù abel.

1. Nếu $\mathcal{A}$ có đủ vật xạ ảnh và $C^i = 0$ với mọi $i > m$, có một phức $P$ các vật xạ ảnh với $P^i = 0$ với $i > m$, và một tựa đẳng cấu $P \to C$ là toàn cấu ở từng bậc.
2. Cho $P$ là một phức bị chặn trên các vật xạ ảnh. Mỗi cấu xạ từ $P$ đến một phức acyclic đồng luân với $0$. Với mỗi tựa đẳng cấu $s\colon A \to B$, ánh xạ $\operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(P, A) \to \operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(P, B)$ là song ánh.
3. Một tựa đẳng cấu giữa các phức bị chặn trên các vật xạ ảnh là một tương đương đồng luân.
:::

Các điều kiện bị chặn là cần thiết. Phức acyclic của @prop:chcx-not-contractible có số hạng $\mathbb{Z}/4$ ở mọi bậc và mọi ánh xạ là $2$. Trên $\mathbb{Z}/4$ môđun này là xạ ảnh và nội xạ (@exr:resl-zn-injective). Cấu xạ đến $0$ là một tựa đẳng cấu, nhưng không là tương đương đồng luân, vì phức này không co rút được.

::: check chk:resl-complexes
1. Cho $C$ là acyclic và bị chặn dưới. Bạn có thể nói gì về phức $I$ của @thm:resl-complex-injective?
2. Chứng minh của @lem:resl-acyclic-maps dùng việc $I$ bị chặn dưới ở đâu?
3. Suy ra @cor:resl-unique cho các giải thức nội xạ từ @prop:resl-qis-hom.
:::
