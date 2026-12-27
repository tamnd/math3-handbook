---
title: "Bài tập"
source: content/D14-computational-complexity/11-pcp-theorem/exercises.md
source_hash: "a9900a2b"
translator: agent
reviewed_by: ""
---

::: exercise exr:pcpg-log-questions {level=1}
Gọi $\mathrm{PCP}(0, O(\log n))$ là hợp của các lớp $\mathrm{PCP}(0, c \lceil \log_2(n + 2) \rceil)$ theo mọi hằng số $c \geq 1$. Chỉ ra rằng $\mathrm{PCP}(0, O(\log n)) = \mathrm{P}$.
:::

::: exercise exr:pcpg-log-coins {level=1}
Chỉ ra rằng $\mathrm{PCP}(O(\log n), 0) = \mathrm{P}$. Điều gì thay đổi với $\mathrm{PCP}(\mathrm{poly}(n), 0)$?
:::

::: exercise exr:pcpg-small-cycles {level=1}
Cho $n \geq 1$. Chu trình có $n$ đỉnh là một khuyên khi $n = 1$ và là một cặp cạnh song song khi $n = 2$. Tìm giá trị không thỏa mãn của chu trình này với hai màu và với ba màu, trong đó ràng buộc là “khác nhau”.
:::

::: exercise exr:pcpg-four-ones {level=1}
Viết phương trình $x_1 + x_2 + x_3 + x_4 = 1$ trên $\mathbb{F}_2$ thành một công thức $3$-CNF có thêm một biến $z$. Nếu một phép gán vi phạm phương trình, thì phép gán đó vi phạm ít nhất tỉ lệ nào các mệnh đề tuyển?
:::

::: exercise exr:pcpg-length {level=1}
Cho $V$ là một bộ kiểm chứng với $r$ đồng xu và $q$ câu hỏi cho tập $A$. Chỉ ra rằng một máy không tất định quyết định $A$ trong thời gian $2^{r(n)} \cdot p(n)$ với một đa thức $p$ nào đó. Từ đó ta biết gì về $\mathrm{PCP}(\mathrm{poly}(n), O(1))$?
:::

::: exercise exr:pcpg-constants {level=1}
(a) Tính $\log_{10} \kappa$, $\log_{10} \beta$ và số chữ số của $t$ cho một vòng. (b) Chỉ ra rằng $\log_{10} h > 10^{388}$ và $K > 2^{2^h}$. (c) Số $t$ sẽ lớn đến mức nào nếu $\beta$ bằng $1$?
:::

::: exercise exr:pcpg-two-queries {level=2}
(a) Cho $I$ là một thể hiện với $q$ bit trong mỗi ràng buộc. Với $q$ là hằng số, hãy dựng trong thời gian đa thức một đồ thị ràng buộc $G$ với bảng chữ cái $\{0, 1\}^q$ sao cho từ $\mathrm{val}(I) = 1$ suy ra $\mathrm{UNSAT}(G) = 0$, và từ $\mathrm{val}(I) \leq 1 - \varepsilon$ suy ra $\mathrm{UNSAT}(G) \geq \frac{\varepsilon}{q}$. (Giả sử $q \geq 1$; bảng chữ cái cần có hai chữ cái.) (b) Chỉ ra rằng bài toán khoảng cách với $2$ bit và một khoảng cách $0 < \varepsilon < 1$ bất kỳ giải được trong thời gian đa thức.
:::

::: exercise exr:pcpg-three-bits {level=2}
(a) Chỉ ra rằng mỗi $A \in \mathrm{NP}$ có một bộ kiểm chứng với $O(\log n)$ đồng xu, $3$ câu hỏi và tính đầy đủ $1$, bác bỏ mỗi chứng minh cho $x \notin A$ với xác suất ít nhất là $\frac{\varepsilon}{2}$. Ở đây $\varepsilon$ là hằng số của @cor:pcpg-max-three-sat. (b) Giả sử mỗi $A \in \mathrm{NP}$ có một bộ kiểm chứng với $O(\log n)$ đồng xu, $3$ câu hỏi và tính đầy đủ $1$, chấp nhận mỗi chứng minh cho $x \notin A$ với xác suất nhỏ hơn $\frac18$. Chỉ ra rằng $\mathrm{P} = \mathrm{NP}$.
:::

::: exercise exr:pcpg-no-expander {level=2}
Chỉ ra rằng @thm:pcpg-powering cần $\lambda < d$. Với $m \geq 2$, gọi $G_m$ là đồ thị gồm $m$ tam giác rời nhau, có thêm một khuyên tại mỗi đỉnh, và lấy bảng chữ cái có hai chữ cái. Các khuyên luôn được thỏa mãn. Các cạnh của tam giác thứ nhất đòi hỏi các chữ cái khác nhau, còn các cạnh khác đòi hỏi các chữ cái bằng nhau. (a) Tính $d$, $\lambda(G_m)$ và $\mathrm{UNSAT}(G_m)$. (b) Chỉ ra rằng $\mathrm{UNSAT}(G_m^t) \leq \frac1m$ với mọi $t \geq 1$. (c) Chỉ ra rằng không có $\beta > 0$ nào thỏa mãn @eq:pcpg-powering với mọi $G_m$ và mọi $t$.
:::

::: exercise exr:pcpg-self-correction {level=2}
Cho $f \colon \mathbb{F}_2^k \to \mathbb{F}_2$ với $\mathrm{dist}(f) \leq \frac18$. (a) Chỉ ra rằng chỉ một hàm tuyến tính $\ell$ có khoảng cách $\mathrm{dist}(f)$ tới $f$. (b) Cho $0 < \varepsilon < 1$. Tìm $\ell(x)$ với một $x$ cho trước, với xác suất đúng ít nhất là $1 - \varepsilon$, bằng $2 \lceil 8 \ln \frac1\varepsilon \rceil$ câu hỏi đặt cho $f$. (c) Bao nhiêu câu hỏi là đủ để tìm được toàn bộ hàm $\ell$ với xác suất ít nhất là $0.99$?
:::

::: exercise exr:pcpg-tensor-rank {level=2}
Cho $f(y) = u \cdot y$ và $g(B) = w \cdot B$ là các bảng tuyến tính, và giả sử $M = w - u u^T$ có hạng $r$. Chỉ ra rằng Phép kiểm tra 2 của @sec:pcpg-exponential bác bỏ với xác suất đúng bằng $\frac12 (1 - 2^{-r})$. Những giá trị nào có thể xuất hiện khi $M \neq 0$, và kết quả này khớp với @ex:pcpg-two-equations như thế nào?
:::

::: exercise exr:pcpg-random-functions {level=2 compute=true}
(a) Chỉ ra rằng trung bình của xác suất bác bỏ trên mọi hàm $f \colon \mathbb{F}_2^k \to \mathbb{F}_2$ đúng bằng $\frac12$. (b) Lấy $20$ hàm ngẫu nhiên với mỗi $k = 4, 6, 8, 10$. In ra trung bình của xác suất bác bỏ và trung bình của khoảng cách tới các hàm tuyến tính. (c) Dùng bất đẳng thức Hoeffding để giải thích vì sao khoảng cách dần tới $\frac12$.
:::

::: exercise exr:pcpg-parseval {level=2 lean=true}
Chứng minh trong Lean tổng bình phương trong @eq:pcpg-parseval, không có thừa số $2^{-k}$. Với một hàm $f$ nhận giá trị thực trên $\mathbb{F}_2^n$, tổng theo $\alpha$ của $\bigl( \sum_x f(x) \chi_\alpha(x) \bigr)^2$ là $2^n \sum_x f(x)^2$.

```lean
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic

open Finset

def chi {n : ℕ} (a x : Fin n → ZMod 2) : ℝ := if ∑ i, a i * x i = 0 then 1 else -1

theorem parseval {n : ℕ} (f : (Fin n → ZMod 2) → ℝ) :
    ∑ a, (∑ x, f x * chi a x) ^ 2 = 2 ^ n * ∑ x, f x ^ 2 := by
  sorry
```
:::

::: exercise exr:pcpg-lower-curve {level=3}
Cho $f \colon \mathbb{F}_2^k \to \mathbb{F}_2$ có khoảng cách $\eta$ tới một hàm tuyến tính gần nhất $\ell$, và gọi $S$ là tập các điểm $x$ có $f(x) \neq \ell(x)$. (a) Gọi $T$ là xác suất để cả $x$, $y$ và $x + y$ đều thuộc $S$. Chỉ ra rằng xác suất bác bỏ là $\delta = 3 \eta - 6 \eta^2 + 4 T$ với $0 \leq T \leq \eta^2$. (b) Suy ra rằng $\delta \geq \max(\eta, 3 \eta - 6 \eta^2)$. Với những $\eta$ nào thì cận thứ hai tốt hơn? (c) Tìm $T$ cho hai hàm của @ex:pcpg-linearity.
:::

::: exercise exr:pcpg-square-root {level=3}
Bài tập này cho thấy vì sao cửa sổ trong @sec:pcpg-powering có khoảng $\sqrt t$ bước. Cho $M$ và $M'$ có phân phối nhị thức với xác suất $\frac12$ và với số phép thử lần lượt là $k$ và $k + J$, trong đó $k, J \geq 1$. (a) Chỉ ra rằng $\sum_m \min(\Pr[M = m], \Pr[M' = m]) \leq \frac{4 (2k + J)}{J^2}$. (b) Cho $k \geq 100$ và $J \geq 10 \sqrt k$. Chỉ ra rằng tổng này nhiều nhất là $0.12$. (c) Bước nào trong chứng minh của @lem:pcpg-loops không còn đúng với một cửa sổ có độ dài này?
:::

::: exercise exr:pcpg-colour-gap {level=3}
Dùng @cor:pcpg-max-three-sat để chỉ ra một khoảng cách cho bài toán tô màu với $3$ màu. Từ một công thức $\varphi$ có $m \geq 1$ mệnh đề tuyển, mỗi mệnh đề tuyển có ba literal trên ba biến khác nhau, hãy dựng một đồ thị $H$ không có khuyên và có $24m$ cạnh, trong đó một số cạnh là song song. Nếu $\varphi$ thỏa được, thì $H$ có một phép tô màu với ba màu. Nếu mỗi phép gán vi phạm ít nhất $\varepsilon m$ mệnh đề tuyển, thì mỗi phép gán ba màu cho các đỉnh đều đặt hai màu bằng nhau tại hai đầu mút của ít nhất $\varepsilon m$ cạnh. (Gợi ý: dùng một tam giác cho các màu “đúng”, “sai” và “nền” và một tam giác cho mỗi biến. Lặp lại các cạnh của những tam giác này nhiều lần đến mức một vi phạm tại đó tốn kém bằng tất cả các mệnh đề tuyển mà vi phạm này có thể làm hỏng.)
:::

::: exercise exr:pcpg-three-elements {level=3}
Cho $f \colon \mathbb{F}_3^k \to \mathbb{F}_3$. Phép kiểm tra tính tuyến tính vẫn bác bỏ nếu $f(x) + f(y) \neq f(x + y)$. Gọi $\delta$ là xác suất bác bỏ. Chỉ ra rằng có một hàm tuyến tính $x \mapsto \alpha \cdot x$ trùng với $f$ trên ít nhất tỉ lệ $1 - \delta$ các điểm. (Gợi ý: đặt $F(x) = \omega^{f(x)}$ với $\omega = e^{2 \pi i / 3}$, và viết “phép kiểm tra chấp nhận” thành trung bình của ba lũy thừa.)
:::

::: exercise exr:pcpg-long-code {level=3}
Đây là một bộ kiểm tra không dùng phương trình. Với một mạch $C$ có $k$ đầu vào, chứng minh bổ sung là một bảng $L$ có một bit cho mỗi hàm $\varphi \colon \{0, 1\}^k \to \mathbb{F}_2$. Bảng trung thực cho từ $a$ là $L(\varphi) = \varphi(a)$. Xem $C$ và tọa độ $x_i$ là những hàm như vậy. Phép kiểm tra chọn các hàm $\varphi, \psi, \chi$ và $i \leq k$ theo phân phối đều và kiểm tra rằng

1. ta có $L(\varphi) + L(\psi) = L(\varphi + \psi)$;
2. ta có $L(\varphi) L(\psi) = L(\chi + \varphi \psi) + L(\chi)$;
3. ta có $L(\varphi + C) + L(\varphi) = 1$;
4. ta có $L(\varphi + x_i) + L(\varphi) = a_i$.

Chỉ ra rằng đây là một bộ kiểm tra phép gán với $8$ bit và độ mạnh $\frac{1}{20}$. Chứng minh bổ sung dài bao nhiêu?
:::
