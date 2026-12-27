---
title: "Bài tập"
source: content/D14-computational-complexity/10-interactive-proofs/exercises.md
source_hash: "096235c4"
translator: agent
reviewed_by: ""
---

::: exercise exr:ipsp-three-graphs {level=1}
Ba đồ thị $G_0, G_1, G_2$ có các đỉnh $1, \dots, n$ với $n \geq 1$. Bạn muốn được thuyết phục rằng không có hai đồ thị nào trong số đó đẳng cấu. Bạn chọn $i \in \{0, 1, 2\}$ và một hoán vị $\pi$ với phân phối đều, gửi $\pi(G_i)$ và chấp nhận câu trả lời $i$. Cơ hội tốt nhất của một bên chứng minh là bao nhiêu nếu đúng hai trong ba đồ thị đẳng cấu, và nếu cả ba đẳng cấu? Bao nhiêu lần chạy đưa sai số xuống nhiều nhất là $\frac13$?
:::

::: exercise exr:ipsp-few-coins {level=1}
Chỉ ra rằng $\mathrm{NP} \subseteq \mathrm{MA}$ với sai số $0$. Sau đó chỉ ra rằng: nếu $D$ trong Phần 1 của @def:ipsp-am chỉ xem $\lfloor c \log n \rfloor$ chữ cái đầu tiên của $r$, với một hằng số $c$ và mọi $n \geq 2$, thì tập đó thuộc $\mathrm{NP}$.
:::

::: exercise exr:ipsp-product {level=1}
Cho $A, B \in \mathrm{IP}$. Chỉ ra rằng $A \cap B$ và $A \cup B$ thuộc $\mathrm{IP}$ bằng cách chạy hai bộ kiểm chứng lần lượt, bộ này sau bộ kia.
:::

::: exercise exr:ipsp-clause {level=1}
Tìm đa thức của mệnh đề tuyển $x_1 \lor \lnot x_2 \lor x_3$ theo @eq:ipsp-arithmetic rồi khai triển. Tổng của đa thức này trên $\{0, 1\}^3$ là bao nhiêu, và vì sao? Với $x_1 \lor x_1$, quy tắc của $\lor$ cho kết quả gì?
:::

::: exercise exr:ipsp-colours {level=2}
Bạn có một quả bóng đỏ và một quả bóng xanh lục, ngoài màu ra thì giống hệt nhau. Một người bạn của bạn không phân biệt được màu và không tin rằng hai quả bóng khác nhau. Mô tả một giao thức thuyết phục được người đó với sai số nhiều nhất là $10^{-6}$. Cái gì tương ứng với các đồ thị, với hoán vị và với đồng xu trong @thm:ipsp-gni? Đến cuối, còn điều gì mà người đó vẫn chưa biết?
:::

::: exercise exr:ipsp-one-sided {level=2}
(a) Chỉ ra rằng mỗi tập trong $\mathrm{IP}$ có một bộ kiểm chứng với tính đầy đủ có xác suất $1$. (b) Chỉ ra rằng một tập thuộc $\mathrm{NP}$ nếu tập đó có một bộ kiểm chứng với sai số $0$ ở tính đúng đắn và xác suất $\frac23$ ở tính đầy đủ.
:::

::: exercise exr:ipsp-gap {level=2}
Cho $s$ là một đa thức với $s(n) \geq 1$, và cho $a(n)$ là một số hữu tỉ trong $[0, 1]$ được tính từ $1^n$ trong thời gian đa thức. Thay đổi Phần 1 của @def:ipsp-am như sau: với $x \in A$, có một $y$ được chấp nhận với xác suất ít nhất là $a(n) + \frac{1}{s(n)}$, và với $x \notin A$, mỗi $y$ được chấp nhận với xác suất nhiều nhất là $a(n)$. Chỉ ra rằng lớp thu được vẫn là $\mathrm{MA}$.
:::

::: exercise exr:ipsp-conp-am {level=2}
Giả sử tập các 3-CNF không có phép gán thỏa mãn có một giao thức với đồng xu công khai và nhiều nhất $100$ thông điệp, với các sai số nhiều nhất là $\frac13$. Chỉ ra rằng $\mathrm{PH} = \Sigma_2^p$. Vì sao @sec:ipsp-sum-check không cho một giao thức như vậy?
:::

::: exercise exr:ipsp-triangles {level=2}
Một đồ thị có $n = 2^l$ đỉnh với $l \geq 1$, và tên của các đỉnh là các từ có độ dài $l$. Viết số tam giác của đồ thị dưới dạng một tổng trên $\{0, 1\}^{3l}$ của một đa thức có bậc nhiều nhất là $2$ theo mỗi biến. Đưa ra một giao thức với $3l$ vòng và sai số nhiều nhất là $\frac13$, trong đó bên chứng minh trung thực chạy trong thời gian đa thức theo $n$, còn bộ kiểm chứng thực hiện $O(n^2 l)$ phép nhân và phép cộng, không kể việc tìm một số nguyên tố.
:::

::: exercise exr:ipsp-three-values {level=2}
Thay đổi giao thức kiểm tra tổng cho các tổng trên $\{0, 1, 2\}^n$ thay cho $\{0, 1\}^n$, với một số nguyên tố $p \geq 3$. Sai số là bao nhiêu? Với những $p$ nào thì giao thức chứng minh được số các $x \in \{0, 1, 2\}^n$ có $g(x) = 1$, nếu ở đó $g$ chỉ có các giá trị $0$ và $1$?
:::

::: exercise exr:ipsp-prover-power {level=2}
Chỉ ra rằng một lời sấm trong $\mathrm{\#P}$ là đủ cho bên chứng minh trung thực của @thm:ipsp-sharp-sat: một máy tất định có lời sấm như vậy tính được các câu trả lời trong thời gian đa thức.
:::

::: exercise exr:ipsp-degree {level=2}
Cho $n \geq 2$. (a) Tính $\forall_2 \forall_3 \cdots \forall_n \, x_1$ khi không tuyến tính hóa, dưới dạng một đa thức trên các số nguyên. (b) Tính dãy $\Lambda_1 \forall_2 \Lambda_1 \forall_3 \cdots \Lambda_1 \forall_n \, x_1$. (c) Một bộ kiểm chứng dùng một số nguyên tố $p \leq 2^{n-1}$ và không tuyến tính hóa. Vì sao chứng minh của tính đúng đắn không cho biết gì?
:::

::: exercise exr:ipsp-np-bpp {level=2}
Chỉ ra rằng $\mathrm{NP}^{\mathrm{BPP}} \subseteq \mathrm{MA}$, trong đó $\mathrm{NP}^{\mathrm{BPP}}$ là hợp của tất cả các lớp $\mathrm{NP}^B$ với $B \in \mathrm{BPP}$.
:::

::: exercise exr:ipsp-perfect {level=3}
Chỉ ra rằng mỗi tập trong $\mathrm{MA}$ có một giao thức như trong @def:ipsp-am, trong đó với mỗi $x \in A$ có một $y$ được chấp nhận với xác suất $1$. Suy ra rằng $\mathrm{MA} \subseteq \Sigma_2^p$. (Gợi ý: Merlin gửi thêm các phép tịnh tiến, như trong @thm:bppr-sigma-two.)
:::

::: exercise exr:ipsp-no-toda {level=3}
Chứng minh $\mathrm{PH} \subseteq \mathrm{IP}$ theo hai cách mà không dùng @thm:shrp-toda và không dùng @thm:spcx-tqbf: (a) từ @lem:ipsp-shen và các tập đầy đủ của @thm:phie-sigma-sat; (b) từ @thm:ipsp-sharp-sat và @thm:shrp-ph-parity.
:::

::: exercise exr:ipsp-upper {level=4}
Cho $S \subseteq \{0, 1\}^m$ với $S \neq \emptyset$. Bộ kiểm chứng có một phần tử ngẫu nhiên $r$ của $S$, với phân phối đều, mà bên chứng minh không thấy. Bên chứng minh khẳng định $|S| \leq K$ với một số nguyên $K \geq 1$. Bộ kiểm chứng chọn $k$ với $2^{k-1} < 4K \leq 2^k$ và một ánh xạ afin ngẫu nhiên $h(y) = (a_1 \cdot y + b_1, \dots, a_k \cdot y + b_k)$ theo môđun $2$. Bộ kiểm chứng gửi $h$ và $h(r)$, và chấp nhận nếu bên chứng minh trả lời $r$.

1. Chỉ ra rằng với $|S| \leq K$, có một bên chứng minh trả lời đúng với xác suất ít nhất là $\frac34$.
2. Chỉ ra rằng với mỗi $S$ và mỗi bên chứng minh, xác suất nhiều nhất là $\frac{2^k}{|S|}$. Suy ra được gì với $|S| \geq 32K$?
3. Bên chứng minh có thể làm gì nếu thấy $r$?
:::

::: exercise exr:ipsp-liar {level=2 compute=true}
Lấy tổng của @ex:ipsp-sum với $p = 101$ và khẳng định sai $5$. Các bậc theo $x_1, x_2, x_3$ là $2, 1, 1$. (a) Chạy `SumCheck` $100\,000$ lần với đối thủ là `Liar`, dùng một nguồn `rand.New(rand.NewPCG(10, 7))` cho cả hai. Bên chứng minh gian dối thắng bao nhiêu lần? (b) Tính xác suất thắng lớn nhất mà một bên chứng minh gian dối có thể đạt được. (c) Tìm số nguyên tố nhỏ nhất mà với số này cận $\frac{2 + 1 + 1}{p}$ nhiều nhất là $\frac{1}{1000}$.
:::

::: exercise exr:ipsp-lean {level=2 lean=true}
Chứng minh trong Lean rằng một vòng của giao thức kiểm tra tổng có tính đúng đắn. Giả sử thông điệp $t$ và đa thức đúng $s$ có bậc nhiều nhất là $d$, và tổng các giá trị tại $0$ và $1$ của $t$ khác tổng đó của $s$. Khi đó hai đa thức này trùng nhau tại không quá $d$ điểm của trường hữu hạn $F$.

```lean
import Mathlib.Algebra.Polynomial.Roots

open Polynomial

theorem one_round {F : Type*} [Field F] [Fintype F] [DecidableEq F] (s t : F[X]) (d : ℕ)
    (hs : s.natDegree ≤ d) (ht : t.natDegree ≤ d)
    (h : t.eval 0 + t.eval 1 ≠ s.eval 0 + s.eval 1) :
    (Finset.univ.filter fun r => t.eval r = s.eval r).card ≤ d := by
  sorry
```
:::
