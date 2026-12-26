---
title: "Bài tập"
source: content/D14-computational-complexity/03-space-complexity/exercises.md
source_hash: "1bb02f13"
translator: agent
reviewed_by: ""
---

::: exercise exr:spcx-palindromes {level=1}
Chỉ ra rằng tập mọi xâu đối xứng trên $\{0, 1\}$ thuộc $\mathrm{L}$. Các bộ đếm của bạn cần bao nhiêu ô với $n = 1000$?
:::

::: exercise exr:spcx-addition {level=1}
Đầu vào là một cặp gồm hai số $x$ và $y$, mỗi số có $n$ chữ số nhị phân. Tính các chữ số của $x + y$ trong không gian lôgarit, bắt đầu từ chữ số ở hàng cao nhất.
:::

::: exercise exr:spcx-l-complement {level=1}
Cho $A, B \in \mathrm{L}$. Chỉ ra rằng phần bù của $A$, hợp $A \cup B$ và giao $A \cap B$ thuộc $\mathrm{L}$. Chứng minh nào trong ba chứng minh này không dùng được cho $\mathrm{NL}$?
:::

::: exercise exr:spcx-tqbf-values {level=1}
Những công thức nào đúng? Trong mỗi trường hợp, nêu một chiến lược thắng cho E hoặc cho A.

1. $\forall x \, \exists y \, \forall z \, \bigl( (x \vee \neg y \vee z) \wedge (\neg x \vee y) \bigr)$
2. $\forall x \, \exists y \, \forall z \, \bigl( (y \vee z) \wedge (x \vee \neg y \vee \neg z) \bigr)$
3. $\exists y \, \forall x \, \forall z \, \bigl( (x \vee \neg y \vee z) \wedge (\neg x \vee y) \bigr)$
:::

::: exercise exr:spcx-two-sat {level=2}
Chỉ ra rằng 2-SAT là NL-đầy đủ. Dùng đồ thị kéo theo trong @prop:ckl-two-sat và dùng @thm:spcx-immerman-szelepcsenyi.
:::

::: exercise exr:spcx-strongly-connected {level=2}
Một đồ thị có hướng là liên thông mạnh nếu có một đường đi từ mỗi đỉnh tới mỗi đỉnh khác. Chỉ ra rằng tập các đồ thị liên thông mạnh là NL-đầy đủ.
:::

::: exercise exr:spcx-loglog {level=2}
Đặt $w_m = \operatorname{bin}(1) \# \operatorname{bin}(2) \# \dots \# \operatorname{bin}(m) \#$, trong đó mỗi ký hiệu trong ba ký hiệu được viết bằng hai bit. Chỉ ra rằng $\{ w_m : m \geq 1 \}$ thuộc $\mathrm{SPACE}(\log \log n)$ và không phải là tập chính quy. (Như mọi khi, một lôgarit được hiểu là ít nhất bằng $1$.)
:::

::: exercise exr:spcx-complete-sets {level=2}
1. Gọi $K_{\mathrm{P}}$ là tập mọi $\langle \langle \alpha, x \rangle, 1^t \rangle$ mà $M_\alpha$ chấp nhận $x$ trong không quá $t$ bước. Chỉ ra rằng $K_{\mathrm{P}} \in \mathrm{P}$ và $A \le_{\ell} K_{\mathrm{P}}$ với mỗi $A \in \mathrm{P}$.
2. Suy ra rằng $\mathrm{L} = \mathrm{P}$ khi và chỉ khi $K_{\mathrm{P}} \in \mathrm{L}$.
3. Tìm một tập NL-đầy đủ tương tự $K_{\mathrm{NL}}$ nói về các máy, không dùng bài toán đồ thị $\mathrm{PATH}$. Vì sao chỉ đặt một cận cho số ô của máy là chưa đủ?
:::

::: exercise exr:spcx-nspace-hierarchy {level=2}
Cho $g$ là một hàm dựng được theo không gian với $g(n) \geq \log n$, và cho $f(n) \geq 1$ với $f(n) = o(g(n))$. Chỉ ra rằng $\mathrm{NSPACE}(f) \subsetneq \mathrm{NSPACE}(g)$.
:::

::: exercise exr:spcx-padding {level=2}
Chỉ ra rằng từ $\mathrm{L} = \mathrm{NL}$ suy ra $\mathrm{SPACE}(n) = \mathrm{NSPACE}(n)$.
:::

::: exercise exr:spcx-mod-three-game {level=2}
Cho $m \geq 1$. Trong trò chơi $\forall x_1 \, \exists x_2 \, \forall x_3 \, \exists x_4 \dots \forall x_{2m-1} \, \exists x_{2m}$, người chơi E thắng nếu $x_1 + x_2 + \dots + x_{2m}$ chia hết cho $3$. Với những $m$ nào thì E có chiến lược thắng? Điều gì thay đổi nếu E chọn trước trong mỗi cặp, tức là khi các lượng từ là $\exists x_1 \, \forall x_2 \dots \exists x_{2m-1} \, \forall x_{2m}$?
:::

::: exercise exr:spcx-power-sums {level=2}
Cho $p$ là một số nguyên tố và $i \geq 0$. Tính $\sum_{\lambda \in \mathbb{F}_p} \lambda^i$, với $0^0 = 1$. Sau đó tìm tổng của $P(\lambda \tau + v)$ với $\lambda = 1, \dots, p - 1$ cho đa thức một biến $P(x) = x^{p-1}$.
:::

::: exercise exr:spcx-squaring {level=3}
Các biểu thức chính quy trên một bảng chữ cái hữu hạn $\Delta$ được dựng từ các chữ cái và $\varepsilon$ bằng phép hợp, phép ghép và phép sao. Ta cũng cho phép dùng bình phương $E^2$, có nghĩa là $EE$. Gọi $\mathrm{EQ}_\Delta$ là tập mọi cặp gồm hai biểu thức như vậy mà mô tả cùng một ngôn ngữ.

1. Chỉ ra rằng $\mathrm{EQ}_\Delta$ quyết định được trong không gian $2^{O(n)}$.
2. Giả sử một máy một băng quyết định $A$ và chỉ dùng $2^N$ ô đầu tiên của băng, với $N = n + c$. Chọn một bảng chữ cái $\Delta$ chỉ phụ thuộc vào máy. Từ một đầu vào $x$ có độ dài $n \geq 1$, dựng một biểu thức $E_x$ trên $\Delta$ có độ dài $O(n^2)$ sao cho $E_x$ mô tả toàn bộ $\Delta^*$ khi và chỉ khi $x \in A$. Biểu thức này mô tả các từ *không* phải là danh sách các cấu hình của một lần chạy bác bỏ.
3. Suy ra rằng $\mathrm{EQ}_\Delta \notin \mathrm{SPACE}(2^{n^{1/3}})$ với một $\Delta$ nào đó. Vậy $\mathrm{EQ}_\Delta \notin \mathrm{PSPACE}$ với $\Delta$ này.
:::

::: exercise exr:spcx-three-registers {level=3}
Ba thanh ghi $R_1, R_2, R_3$ chứa các bit. Một lệnh có dạng $R_i \leftarrow R_i + R_j \cdot c$ modulo $2$, trong đó $i \neq j$ và $c$ là một biến $x_l$ hoặc hằng số $1$. Một công thức được dựng từ các biến và hằng số $1$ bằng $\wedge$, $\oplus$ (tổng modulo $2$) và $\neg$. Lấy một công thức $f$ có độ sâu $d$ và lấy $i \neq j$. Chỉ ra rằng có một chương trình gồm không quá $4^d$ lệnh sao cho chương trình này cộng $R_j \cdot f(x)$ vào $R_i$ và để hai thanh ghi còn lại như lúc đầu. Cần bao nhiêu bộ nhớ để chạy chương trình này?
:::

::: exercise exr:spcx-one-tape-tree {level=3}
Cho $M$ là một máy một băng, với đầu vào được viết trên băng này, và giả sử $M$ quyết định $A$ trong thời gian $T(n) \geq n$.

1. Đi lại từng bước chứng minh của @thm:spcx-williams cho $M$. Chỉ ra rằng mỗi khoảng có không quá hai con.
2. Chỉ ra rằng với $T \geq 16$, không có cách chọn $b \geq 2$ nào làm cho cận $b + \frac Tb \log b$ nhỏ hơn $\frac12 \sqrt{T \log T}$. Vậy chỉ giảm số con thì không đủ để cải thiện định lý.
:::

::: exercise exr:spcx-one-tape-root {level=4}
Cho $M$ như trong @exr:spcx-one-tape-tree. Giả sử $\operatorname{bin}(T(n))$ tính được trong không gian $O(\sqrt{T(n)})$. Chỉ ra rằng $A \in \mathrm{SPACE}(\sqrt T)$. Hãy cắt băng tại những ranh giới cách nhau khoảng $\sqrt T$, được chọn sao cho đầu đọc vượt qua chúng tổng cộng không quá khoảng $\sqrt T$ lần. Lập danh sách các trạng thái tại các lần vượt qua này, và kiểm tra riêng từng mảnh của băng.
:::

::: exercise exr:spcx-count-calls {level=2 compute=true}
Dùng kiểu `Registers` của gói `examples/D14/space` để đếm số lần gọi `Add` cho các cây nhị phân đầy đủ có chiều cao từ $0$ đến $4$ với $p = 5$. Tìm một công thức cho các số này. Sau đó thử $p = 3$, và tìm một đỉnh có hai lá mà kết quả bị sai.
:::

::: exercise exr:spcx-lean-sum {level=2 lean=true}
Chứng minh @lem:spcx-dirty-sum trong Lean cho các đa thức một biến, với $\tau = 1$ và $v = 0$.

```lean
import Mathlib.Algebra.Polynomial.Eval.Degree
import Mathlib.FieldTheory.Finite.Basic

open Polynomial

theorem sum_eval (p : ℕ) [Fact p.Prime] (P : (ZMod p)[X]) (h : P.natDegree < p - 1) :
    ∑ x ∈ Finset.univ.erase 0, P.eval x = -P.eval 0 := by
  sorry
```
:::
