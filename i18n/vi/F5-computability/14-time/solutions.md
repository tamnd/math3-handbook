---
title: "Lời giải"
source: content/F5-computability/14-time/solutions.md
source_hash: "67900ad4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pnp-time
1. $5 \cdot 6 / 2 + 1 = 16$, trên $0000$, $0110$, $1001$ và $1111$.
2. $x = 2^n - 1$ có độ dài $n$ và mất $2^n$ bước, nên thời gian là $2^n$.
3. $R_1$ được nhắc tới ba lần và $\ell(12) = 4$, nên chi phí là $1 + 3 \cdot 4 = 13$.
:::

::: answer chk:pnp-invariance
1. $O(t^2) = O(n^4)$, số mũ là $4$.
2. Nếu $i = j$ hoặc $i = k$, việc ghi vào $R_i$ sẽ phá hỏng một toán hạng còn đang được đọc.
3. $256$, với chi phí đơn vị $13$.
:::

::: answer chk:pnp-feasible
1. Một bộ đếm nhị phân đếm các chữ số $1$. Theo chiều ngược lại, máy ghi $t \ge 2^{k - 1}$ ký hiệu cho một biểu diễn có độ dài $k$.
2. Để tìm một mã $u$ của $N$ với $p(|u|) < 2^{|u|}$.
3. Không phải như đã viết, vì nó dùng cận thời gian của $D$. Khi bỏ các đồng hồ, nó trở thành chứng minh của @thm:halt-halting.
:::

::: answer chk:pnp-cook-levin
1. Theo bất biến, mỗi hàng có đúng một đầu đọc, nên những cửa sổ như vậy không bao giờ xuất hiện, và $f$ không cần được định nghĩa trên chúng.
2. $(2 + 1)^2 \cdot 12 = 108$.
3. Cần $T \ge n + p(n)$ để chứa được $x \# y$, và khi đó việc dừng trong vòng $T$ bước phải có nghĩa là dừng trong vòng $p(n)$ bước.
:::

::: answer chk:pnp-relativize
1. Với lời sấm, một truy vấn một bước quyết định được quan hệ thuộc. Không có lời sấm thì @prop:pnp-bounded-halting-decidable áp dụng.
2. Để từ được thêm vào ở giai đoạn $i$ không làm thay đổi các câu trả lời mà những máy trước đã thấy.
:::

## Bài tập

::: solution exr:pnp-successor
Theo @prop:turm-binary-successor, số bước trung bình là $2n + 2 + 2^{-n}$, so với $t_{\mathrm{Succ}}(n) = 2n + 3$.
:::

::: solution exr:pnp-polynomial
Khẳng định thứ nhất là tính bắc cầu của $O$. Với phần bù, ta thêm các hàng đổi chỗ $0$ và $1$ ở cuối, tốn thêm hai bước. Với hợp và giao, một máy hai băng chạy mỗi máy trên một bản sao của đầu vào rồi kết hợp các câu trả lời; @thm:pnp-multitape cho ta một băng.
:::

::: solution exr:pnp-bh
Pal mất $16$ bước trên xâu đối xứng $0110$, nên từ thứ nhất không thuộc $\mathrm{BH}$ còn từ thứ hai thì thuộc.
:::

::: solution exr:pnp-pal-two-tapes
Một hàng $p, (a, b) \mapsto (a', b'), D_1 D_2, p'$ tác động lên cả hai băng. $\mathit{copy}$ có $(x, \sqcup) \mapsto (x, x)$, RR, và $(\sqcup, \sqcup)$, LL, sang $\mathit{rewind}$: $n + 1$ bước. $\mathit{rewind}$ di chuyển LS qua đầu vào, rồi RS sang $\mathit{cmp}$: $n + 1$ bước. Trong $\mathit{cmp}$, $(x, x) \mapsto (\sqcup, x)$, RL, và $(x, y) \mapsto (\sqcup, y)$, RS, sang $\mathit{rej}$ với $x \ne y$; $\mathit{rej}$ xóa phần còn lại với RS. Như vậy là $n$ bước. Trên $(\sqcup, y)$, $\mathit{cmp}$ ghi $1$ còn $\mathit{rej}$ ghi $0$, di chuyển L sang $\mathit{fin}$, và $\mathit{fin}$ di chuyển R rồi dừng: $2$ bước. Tổng cộng là $3n + 4$ trên mọi từ.
:::

::: solution exr:pnp-simulation
$197 \cdot (128 + 392 + 4 + 5) + 131 = 104\,344$, khoảng bốn lần $26\,467$. Cận này cho phép các dấu đánh dấu đi ra xa ở mọi vòng, điều mà thực tế chúng không làm.
:::

::: solution exr:pnp-np-sigma
Với $A \cup B$, một chứng chỉ là một bit chỉ ra một bộ kiểm chứng, theo sau là chứng chỉ của nó; với $A \cap B$, đó là một cặp. Nếu $f$ quy dẫn $A$ về $B$ trong thời gian $r(n)$, thì $V_B(f(x), y)$ là một bộ kiểm chứng cho $A$ với các chứng chỉ có độ dài $p(r(|x|))$.
:::

::: solution exr:pnp-two-step
$9 \cdot 67 + 3 + 2(126 + 270) + 1 = 1399$. Parity dừng trên $1$ sau $2$ bước, nên công thức thỏa được.
:::

::: solution exr:pnp-unit-add
$\mathrm{inc}$ và $\mathrm{add}$ làm thanh ghi dài nhất dài thêm không quá một chữ số, và các lệnh còn lại không làm thanh ghi nào dài hơn thanh ghi dài nhất. Vậy mọi thanh ghi có không quá $n + U$ chữ số, và mỗi lệnh tốn không quá $1 + 3(n + U)$.
:::

::: solution exr:pnp-bh-exp
Với một bộ đếm nhị phân, $t < 2^m$ bước được mô phỏng, mỗi bước tốn $O(m)$, tổng cộng $O(m 2^m)$ trên ba băng và bình phương của nó trên một băng.
:::

::: solution exr:pnp-multitape-general
Với $n \le t$ và $t + 1 \le 2t$, ta có $(t + 1)(4t + 2k + 5) \le 8t^2 + (4k + 10)t \le (4k + 18) t^2$ và $2t + 3 \le 5t^2$. Nếu $t < n$, cận không vượt quá $(t + 1)(4n + 2k + 5) + 2n + 3 = O(n (t + 1))$, nên thời gian là $O((n + t)^2)$ trong mọi trường hợp.
:::

::: solution exr:pnp-register-div
Phép chia đặt tính so sánh và trừ $R_k$ đã dịch một lần cho mỗi chữ số trong $b$ chữ số của $R_j$, mỗi lần $O(\lambda)$ bước. Vậy nó tốn $O(\lambda^2)$, như $\mathrm{mul}$, và cận $c(n + C)^2$ vẫn giữ nguyên.
:::

::: solution exr:pnp-two-way-tableau
Ta dùng các ô $-T, \dots, T$, và quy tắc cục bộ không có trường hợp đặc biệt ở ô $0$. Trong @eq:pnp-tableau-count, ta thay $(T + 1)^2$ ô của (a) bằng $(T + 1)(2T + 1)$, $T + 1$ mệnh đề tuyển (b) bằng $2T + 1$, và $T - 1$ ô bên trong của (c) bằng $2T - 1$. Số mệnh đề tuyển vẫn là $O(T^2)$.
:::

::: solution exr:pnp-conp
Cho $A$ là NP-đầy đủ với $A \in \mathrm{coNP}$. Với $B \in \mathrm{NP}$, $B \le_p A$ cho $\overline{B} \le_p \overline{A} \in \mathrm{NP}$, nên $\overline{B} \in \mathrm{NP}$ theo @exr:pnp-np-sigma và $B \in \mathrm{coNP}$. Vậy $\mathrm{NP} \subseteq \mathrm{coNP}$. Nếu $B \in \mathrm{coNP}$, thì $\overline{B} \in \mathrm{NP} \subseteq \mathrm{coNP}$, nên $B \in \mathrm{NP}$.
:::

::: solution exr:pnp-bh-np-complete
Chứng chỉ là $y$, với $|y| = t$, được kiểm tra như trong @prop:pnp-bounded-halting-decidable. Với $A \in \mathrm{NP}$ cùng $M$ và $p$ của @prop:pnp-np-sigma-one, ánh xạ $x \mapsto \langle M \rangle \# x \# 1^{p(|x|)}$ quy dẫn $A$ về $\mathrm{BH}_N$.
:::

::: solution exr:pnp-cook1971
Một phép gán làm công thức sai chứng nhận rằng công thức đó không hằng đúng. Với $A \in \mathrm{coNP}$, cho $f$ quy dẫn $\overline{A}$ về CNF-SAT. Khi đó $x \in A$ đúng khi $\neg f(x)$ là hằng đúng, và luật De Morgan biến $\neg f(x)$ thành dạng DNF trong thời gian tuyến tính.
:::

::: solution exr:pnp-baker1975
Ta liệt kê các máy có lời sấm $M_1, M_2, \dots$ với đồng hồ $n^i$, mỗi máy xuất hiện vô hạn lần. Đặt $n_0 = 0$ và $B_0 = \emptyset$. Ở giai đoạn $i$, ta chọn $n_i > n_{i - 1}^{i - 1}$ với $n_i^i < 2^{n_i}$. $M_i$ truy vấn không quá $n_i^i$ từ trên $1^{n_i}$, tất cả đều có độ dài không quá $n_i^i < n_{i + 1}$. Nếu nó trả lời $1$, đặt $B_i = B_{i - 1}$; nếu không, ta thêm một từ có độ dài $n_i$ mà nó chưa truy vấn. $B = \bigcup B_i$ trùng với $B_{i - 1}$ trên các từ mà $M_i$ truy vấn, nên $M_i^B$ trả lời như ở giai đoạn $i$ và sai trên $1^{n_i}$. Mỗi máy chạy trong thời gian đa thức là một $M_i$ nào đó, nên $L_B \notin \mathrm{P}^B$.
:::

::: solution exr:pnp-compute
1. $8$, đó là các từ có số lẻ chữ số $1$.
2. $8449$, $12\,147$, $16\,519$, $21\,565$, $27\,285$ và $33\,679$, đúng như @eq:pnp-tableau-count cho. Vì $337 (T + 1)^2 - N = 683 T + 268$, tỉ số tiến tới $337 = 67 + 270$, tức là số mệnh đề tuyển (a) của một ô và (c) của một ô bên trong.
:::

::: solution exr:pnp-lean
```lean
import Mathlib.Computability.TuringMachine.Computable

open Turing Computability

example : Nonempty (TM2ComputableInPolyTime encodeBool encodeBool (id : Bool → Bool)) :=
  ⟨idComputableInPolyTime encodeBool⟩

example : (idComputableInPolyTime encodeBool).time = 1 := rfl
```
:::
