---
title: "Bài tập"
source: content/D14-computational-complexity/06-circuits/exercises.md
source_hash: "c03c4b8a"
translator: agent
reviewed_by: ""
---

::: exercise exr:ckts-adder {level=1}
Cho hai số có $n \geq 1$ chữ số nhị phân. Mô tả một mạch có $5n - 3$ cổng tính $n + 1$ chữ số của tổng hai số này.
:::

::: exercise exr:ckts-all-variables {level=1}
Giả sử $f$ phụ thuộc vào tất cả $n \geq 1$ biến của mình: với mỗi $i$ có một $x$ sao cho $f(x)$ thay đổi nếu $x_i$ thay đổi. Chỉ ra rằng $f$ có cỡ ít nhất là $n - 1$.
:::

::: exercise exr:ckts-parity {level=1}
(a) Chỉ ra rằng hàm chẵn lẻ của $n \geq 1$ bit có cỡ $n - 1$. (b) Nêu hai hàm khác của $n \geq 2$ biến có cỡ này. (c) Độ sâu của mạch ít nhất phải là bao nhiêu?
:::

::: exercise exr:ckts-undecidable {level=1}
(a) Chỉ ra rằng $\mathrm{P/poly}$ là không đếm được. Từ đó kết luận một lần nữa rằng lớp này chứa một tập mà không máy nào quyết định. (b) Chỉ ra rằng có một tập con của $\{0, 1\}^*$ không thuộc $\mathrm{P/poly}$.
:::

::: exercise exr:ckts-exp-hard {level=2}
Giả sử $\mathrm{P} = \mathrm{NP}$. Chỉ ra rằng có một tập $A \in \mathrm{E}$ sao cho với mọi $n \geq 6$, mỗi mạch quyết định $A$ cho các từ có độ dài $n$ đều có nhiều hơn $2^n / (2n)$ cổng. Gợi ý: xem bảng của một hàm với $N = 2^n$ giá trị là một từ có độ dài $N$.
:::

::: exercise exr:ckts-formula-depth {level=2}
Một *công thức* là một mạch trong đó mỗi cổng là nút của không quá một cổng khác, và chỉ một lần. Chỉ ra rằng một hàm được tính bởi một công thức có $s \geq 1$ cổng cũng có một mạch với độ sâu không vượt quá $2 \lceil \log_{3/2} (s + 1) \rceil + 1$.
:::

::: exercise exr:ckts-monotone-cvp {level=2}
Gọi $\mathrm{MCVP}$ là tập tất cả các $\langle C, x \rangle \in \mathrm{CVP}$ sao cho mọi cổng của $C$ là $\wedge$ hoặc $\vee$. Chỉ ra rằng $\mathrm{MCVP}$ là P-đầy đủ.
:::

::: exercise exr:ckts-bpp-advice {level=2}
Cho $M$ là một máy xác suất chạy trong thời gian đa thức, cho $q$ là một đa thức, và cho $a_0, a_1, \dots$ là các từ với $|a_n| \leq q(n)$. Cho $A$ là một tập sao cho với mỗi $x$, câu trả lời của $M$ trên $\langle x, a_{|x|} \rangle$ cho câu hỏi “$x \in A$” là sai với xác suất không vượt quá $\frac13$. Chỉ ra rằng $A \in \mathrm{P/poly}$.
:::

::: exercise exr:ckts-conp-advice {level=2}
Giả sử $\mathrm{coNP} \subseteq \mathrm{NP/poly}$. Chỉ ra rằng $\mathrm{PH} = \Sigma_3^p$. Gợi ý: đoán lời khuyên, rồi kiểm tra lời khuyên này với mọi từ có cùng một độ dài.
:::

::: exercise exr:ckts-pspace {level=2}
Chỉ ra rằng từ $\mathrm{PSPACE} \subseteq \mathrm{P/poly}$ suy ra $\mathrm{PSPACE} = \Sigma_2^p$.
:::

::: exercise exr:ckts-nc-closed {level=2}
Cho $A \leq_{\ell} B$ và $B \in \mathrm{NC}^i$ với một số $i \geq 1$ nào đó. Chỉ ra rằng $A \in \mathrm{NC}^j$ với $j = \max(i, 2)$.
:::

::: exercise exr:ckts-matrix-product {level=2}
Cho $n \geq 2$ ma trận trên $\mathbb{F}_2$, mỗi ma trận có $n$ hàng và $n$ cột. Chỉ ra rằng một mạch có độ sâu $\lceil \log n \rceil (1 + \lceil \log n \rceil)$ và cỡ đa thức tính mọi phần tử của tích các ma trận này.
:::

::: exercise exr:ckts-a-four {level=2}
Gọi $A_4$ là nhóm gồm $12$ hoán vị chẵn của $\{1, 2, 3, 4\}$. (a) Chỉ ra rằng $p \, q \, p^{-1} q^{-1}$ là hoán vị đồng nhất hoặc là một tích của hai phép đổi chỗ rời nhau, chẳng hạn $(1\,2)(3\,4)$, với mọi $p, q \in A_4$. (b) Kết luận rằng không có tập khác rỗng nào gồm các hoán vị trong $A_4 \setminus \{e\}$ có tính chất của các 5-chu trình trong @lem:ckts-commutator.
:::

::: exercise exr:ckts-log-advice {level=3}
Gọi $S$ là tập tất cả các từ $\langle \varphi, u \, 1 \, 0^{m - |u|} \rangle$ sao cho $\varphi$ là một công thức với $m$ biến, $|u| \leq m$, và có một phép gán thỏa mãn $\varphi$ bắt đầu bằng $u$. Tập này thay cho $\mathrm{SAT}$, vì khi đó mọi câu hỏi về cùng một $\varphi$ có cùng độ dài. Giả sử có một tập $D \in \mathrm{P}$, một hằng số $c$ và các từ $a_n$ với $|a_n| \leq c \log n + c$ khi $n \geq 1$, sao cho $w \in S \iff \langle w, a_{|w|} \rangle \in D$ với mọi $w$. Chỉ ra rằng $\mathrm{P} = \mathrm{NP}$.
:::

::: exercise exr:ckts-kannan-both {level=3}
(a) Chỉ ra rằng có thể chọn tập $A$ trong @thm:ckts-kannan thuộc $\Sigma_2^p \cap \Pi_2^p$. (b) Giả sử có một số $k$ sao cho mỗi tập trong $\mathrm{P}$ được quyết định bởi các mạch với không quá $c \, n^k + c$ cổng, trong đó $c$ có thể phụ thuộc vào tập. Chỉ ra rằng $\mathrm{P} \neq \mathrm{NP}$.
:::

::: exercise exr:ckts-two-ones {level=4 source=schnorr1974}
Đặt $T_n(x) = 1$ nếu ít nhất hai trong $n \geq 2$ bit của $x$ là $1$. Chỉ ra rằng $T_n$ có cỡ ít nhất là $2n - 3$. Gợi ý: lấy một mạch có số cổng nhỏ nhất và xét một cổng đầu tiên có các đầu vào $x_i$ và $x_j$. Ít nhất một trong hai đầu vào này còn là nút của một cổng khác.
:::

::: exercise exr:ckts-compute {level=2 compute=true}
Dùng `Least` và `Formulas` của gói `examples/D14/circuits`. (a) Có hàm nào của ba biến cần nhiều cổng hơn không, nếu giá trị của mỗi cổng chỉ được dùng một lần? (b) Bây giờ ta cấm các cổng $\oplus$ và $\leftrightarrow$, và chỉ dùng mỗi giá trị một lần. Có bao nhiêu hàm cần $0, 1, 2, \dots$ cổng? Hàm chẵn lẻ của ba bit cần bao nhiêu cổng?
:::

::: exercise exr:ckts-lean {level=2 lean=true}
Cho $D$ là một tập hữu hạn gồm các mô tả, chẳng hạn các mạch với không quá $S$ cổng, và gọi `eval d` là hàm được $d$ mô tả. Chứng minh trong Lean: nếu $2 |D| < 2^{2^n}$, thì hơn một nửa số hàm Boole của $n$ biến không có mô tả nào.

```lean
import Mathlib.Data.Fintype.BigOperators

open Finset Classical in
theorem half_hard {n : ℕ} {D : Type*} [Fintype D]
    (eval : D → (Fin n → Bool) → Bool) (h : 2 * Fintype.card D < 2 ^ 2 ^ n) :
    2 ^ 2 ^ n < 2 * #{f : (Fin n → Bool) → Bool | ∀ d, eval d ≠ f} := by
  sorry
```
:::
