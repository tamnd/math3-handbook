---
title: Đồ thị tới hạn nhân tử
source: content/D3-graph-theory/02-general-matchings/04-gmat-factor-critical.md
source_hash: "178c6715"
translator: agent
reviewed_by: ""
---

Trong @fig:gmat-opening, mỗi thành phần lẻ chỉ thiếu một đỉnh là có cặp ghép hoàn hảo, bất kể nó bỏ ra đỉnh nào. Những đồ thị như vậy là các mảnh của định lý cấu trúc ở @sec:gmat-gallai-edmonds.

## Đồ thị tới hạn nhân tử và tai lẻ

::: definition def:gmat-factor-critical (Đồ thị tới hạn nhân tử)
Một đồ thị $G$ là **tới hạn nhân tử** khi $G - v$ có cặp ghép hoàn hảo với mọi đỉnh $v$ của $G$.
:::

::: lean def:gmat-factor-critical
:::

Đồ thị $K_1$, các chu trình lẻ và các đồ thị đầy đủ $K_{2k+1}$ là tới hạn nhân tử. Một đồ thị tới hạn nhân tử có số đỉnh lẻ. Nó cũng liên thông. Nếu $G$ có hai thành phần liên thông $K$ và $L$ thì $G - v$ với $v \in K$ sẽ làm $\lvert L \rvert$ chẵn, và $G - u$ với $u \in L$ sẽ làm $\lvert L \rvert$ lẻ. Một đồ thị hai phía có ít nhất hai đỉnh thì không tới hạn nhân tử: bỏ một đỉnh của phía nhỏ hơn để lại hai phía có cỡ khác nhau.

Các tai mô tả những đồ thị này, như chúng mô tả các đồ thị 2-liên thông ở Chương 1. Nhắc lại từ @def:kcon-ear-decomposition rằng một tai của một đồ thị con $H$ là một đường đi có hai đầu mút trong $H$ và các đỉnh trong nằm ngoài $H$. Một tai đóng của $H$ là một chu trình có đúng một đỉnh trong $H$.

::: definition def:gmat-odd-ear (Phân tích tai lẻ)
Một **phân tích tai lẻ** của một đồ thị $G$ là một dãy $P_0, P_1, \dots, P_k$ các đồ thị con có hợp là $G$. Ở đây $P_0$ là một đỉnh đơn lẻ, và mỗi $P_i$ với $i \ge 1$ là một tai hoặc một tai đóng của $P_0 \cup \dots \cup P_{i-1}$ có số cạnh lẻ.
:::

::: lean def:gmat-odd-ear
:::

Một tai có $\ell$ cạnh mang tới $\ell - 1$ đỉnh mới, một số chẵn. Vậy một đồ thị có phân tích tai lẻ thì có số đỉnh lẻ, và phân tích có $m - n + 1$ tai sau $P_0$. @fig:gmat-odd-ears cho thấy một phân tích tai lẻ có bốn tai.

::: figure fig:gmat-odd-ears {fig=d3-gmat-odd-ears width=0.45}
Một phân tích tai lẻ: $P_0 = w$, tai đóng $P_1 = w\,x\,y\,w$, tai $P_2 = x\,p\,q\,y$, tai đóng $P_3 = w\,s\,t\,w$ và tai $P_4 = qs$. Mỗi tai có số cạnh lẻ.
:::

::: theorem thm:gmat-factor-critical-ears (Định lý tai của Lovász) {lean="none: Mathlib has no odd ear decompositions; the proof is long"}
Một đồ thị là tới hạn nhân tử khi và chỉ khi nó có một phân tích tai lẻ. Khi đó với mỗi đỉnh $w$ có một phân tích tai lẻ với $P_0 = w$.
:::

::: proof
Thêm một tai lẻ hoặc một tai đóng lẻ vào một đồ thị tới hạn nhân tử cho một đồ thị tới hạn nhân tử (@exr:gmat-factor-critical-ears). Bằng quy nạp theo số tai, một đồ thị có phân tích tai lẻ là tới hạn nhân tử, vì $K_1$ là tới hạn nhân tử.

Với chiều ngược lại, cho $G$ tới hạn nhân tử, cho $w$ là một đỉnh, và cho $M$ là một cặp ghép hoàn hảo của $G - w$. Gọi một đồ thị con $H$ là tốt khi nó có một phân tích tai lẻ với $P_0 = w$, và mỗi cạnh của $M$ có một đầu mút trong $H$ là một cạnh của $H$. Đồ thị con $\{w\}$ là tốt, vì $w$ tự do. Cho $H$ là một đồ thị con tốt có số cạnh lớn nhất. Ta chứng minh $H = G$.

Nếu một cạnh $uv$ của $G$ với $u, v \in H$ không nằm trong $H$ thì nó là một tai lẻ của $H$ có một cạnh. Nó không nằm trong $M$, nên $H + uv$ là tốt, một mâu thuẫn. Vậy nếu $H \ne G$ thì $G$ có một đỉnh nằm ngoài $H$, và vì $G$ liên thông nên có một cạnh $uv$ với $u \in H$ và $v \notin H$. Đỉnh $v$ không phải là $w$, nên $M$ phủ nó. Cho $M'$ là một cặp ghép hoàn hảo của $G - v$.

Trong hiệu đối xứng $M \triangle M'$, đỉnh $v$ có bậc 1, vì chỉ $M$ phủ nó, và $w$ cũng vậy. Mọi đỉnh khác có bậc 0 hoặc 2. Vậy thành phần liên thông của $v$ là một đường đi $Q$ từ $v$ tới $w$ có các cạnh lần lượt nằm trong $M$ và $M'$. Cho $z$ là đỉnh đầu tiên của $Q$ nằm trong $H$. Cạnh của $Q$ đi vào $z$ không nằm trong $M$, vì $H$ là tốt, nên nó nằm trong $M'$. Phần của $Q$ từ $v$ tới $z$ bắt đầu bằng một cạnh của $M$ và kết thúc bằng một cạnh của $M'$, nên nó có số cạnh chẵn.

Khi đó $P = u\,v\,Q[v, z]$ có số cạnh lẻ, các đỉnh trong của nó nằm ngoài $H$, và hai đầu mút $u$ và $z$ của nó nằm trong $H$. Nó là một tai của $H$, hoặc một tai đóng khi $u = z$. Mỗi đỉnh mới có cạnh $M$ của nó nằm trên $P$, nên $H \cup P$ là tốt, một mâu thuẫn.
:::

Theo định lý, đồ thị của @fig:gmat-odd-ears là tới hạn nhân tử. Chẳng hạn $G - q$ có cặp ghép hoàn hảo $\{xp, wy, st\}$.

## Bổ đề Gallai

Một đỉnh $v$ bị một cặp ghép cực đại nào đó của $G$ bỏ sót khi và chỉ khi $\nu(G - v) = \nu(G)$. Trong một đồ thị tới hạn nhân tử, mọi đỉnh đều có tính chất này. Với các đồ thị liên thông, điều ngược lại đúng. Bổ đề này của Gallai là bước đi từ các đỉnh đơn lẻ tới cấu trúc của @sec:gmat-gallai-edmonds.

::: lemma lem:gmat-gallai (Bổ đề Gallai) {lean="none: Mathlib has no matching number; the proof is long"}
Cho $G$ liên thông, và cho mỗi đỉnh của $G$ đều bị một cặp ghép cực đại nào đó bỏ sót. Khi đó $G$ là tới hạn nhân tử.
:::

::: proof
Nếu có một cặp ghép cực đại chỉ bỏ sót một đỉnh thì $\nu(G) = (n - 1)/2$. Với mỗi $v$, một cặp ghép cực đại bỏ sót $v$ thì không bỏ sót đỉnh nào khác, nên nó là một cặp ghép hoàn hảo của $G - v$. Vậy giả sử mọi cặp ghép cực đại bỏ sót ít nhất hai đỉnh.

Trong mọi cặp ghép cực đại $M$ và mọi cặp đỉnh $u, v$ mà $M$ bỏ sót, chọn một lựa chọn có khoảng cách giữa $u$ và $v$ nhỏ nhất. Nếu $u$ và $v$ kề nhau thì $M + uv$ sẽ là một cặp ghép lớn hơn, nên khoảng cách ít nhất là 2. Cho $w$ là đỉnh kề của $u$ trên một đường đi ngắn nhất từ $u$ tới $v$. Khi đó $w$ gần $v$ hơn $u$. Cặp ghép $M$ phủ $w$, vì nếu không thì $u$ và $w$ sẽ là một cặp gần hơn.

Cho $N$ là một cặp ghép cực đại bỏ sót $w$, có càng nhiều cạnh chung với $M$ càng tốt. Nếu $N$ bỏ sót $u$ hoặc $v$ thì $w$ cùng đỉnh đó sẽ là một cặp gần hơn. Vậy $N$ phủ $u$ và $v$. Các cặp ghép $M$ và $N$ bỏ sót cùng một số đỉnh. Hai đỉnh bị $M$ bỏ sót được $N$ phủ, nên ngoài $w$ có một đỉnh $x$ bị $N$ bỏ sót và được $M$ phủ.

Trong $M \triangle N$, đỉnh $x$ có bậc 1. Vậy nó là một đầu mút của một đường đi $P$ có các cạnh lần lượt nằm trong $M$ và $N$, bắt đầu bằng cạnh $M$ tại $x$. Nếu $P$ kết thúc bằng một cạnh của $M$ thì nó là một đường tăng đối với $N$, điều này không thể xảy ra. Vậy $P$ kết thúc bằng một cạnh của $N$, tại một đỉnh mà $M$ bỏ sót. Khi đó $P$ có số cạnh của $M$ bằng số cạnh của $N$, và $N' = N \triangle P$ là một cặp ghép cực đại. Đỉnh $w$ không nằm trên $P$: nó có bậc 1, và nó không phải là $x$ cũng không phải là đầu mút của $P$, đỉnh mà $M$ bỏ sót. Vậy $N'$ bỏ sót $w$ và có nhiều cạnh chung với $M$ hơn $N$, một mâu thuẫn.
:::

::: check chk:gmat-factor-critical
1. Cho các phân tích tai lẻ của $C_5$ và của $K_5$.
2. Tìm một cặp ghép hoàn hảo của $G - w$ và của $G - t$ cho đồ thị của @fig:gmat-odd-ears.
3. Một đồ thị có một đỉnh bậc 1 và có ít nhất ba đỉnh. Chứng minh rằng nó không tới hạn nhân tử.
:::
