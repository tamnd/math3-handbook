---
title: "Bài tập"
source: content/T5-local-fields/02-completions/exercises.md
source_hash: "260aade9"
translator: agent
reviewed_by: ""
---

::: exercise exr:lcmp-digits {level=1}
Hãy tìm sáu chữ số đầu của $\frac17$ và của $-1$ trong $\mathbb{Q}_5$, với các chữ số 0, 1, 2, 3, 4.
:::

::: exercise exr:lcmp-series-coefficients {level=1}
Hãy tìm sáu hệ số đầu của $\frac{1}{1 + t + t^3}$ trong $\mathbb{F}_2[[t]]$. Chu kỳ của dãy tất cả các hệ số là bao nhiêu?
:::

::: exercise exr:lcmp-residue-field {level=1}
Gọi $K$ là bổ sung đầy đủ của $\mathbb{F}_2(t)$ tại chỗ của $P = t^2 + t + 1$. Hãy mô tả trường thặng dư của $K$, cho một hệ đại diện, và tìm các chữ số của $t^3$. $\lvert P \rvert_K$ bằng bao nhiêu?
:::

::: exercise exr:lcmp-which-converge {level=1}
Những chuỗi nào sau đây hội tụ trong $\mathbb{Q}_3$?
$$ \text{(a)} \;\; \sum_{n \geq 1} \frac{3^n}{n^2} \qquad \text{(b)} \;\; \sum_{n \geq 0} \bigl( 2^{3^n} + 1 \bigr) \qquad \text{(c)} \;\; \sum_{n \geq 1} \frac{1}{n(n + 1)} $$
:::

::: exercise exr:lcmp-exponential {level=2}
Hãy chứng tỏ rằng chuỗi $\sum_{n \geq 0} \frac{p^n}{n!}$ hội tụ trong $\mathbb{Q}_p$ với mỗi số nguyên tố lẻ $p$ và phân kỳ với $p = 2$.
:::

::: exercise exr:lcmp-product {level=2}
Cho $K$ đầy đủ với một giá trị tuyệt đối phi Archimedes, và cho $a_n \in K$ với $1 + a_n \neq 0$ với mọi $n \geq 0$. Hãy chứng tỏ rằng các tích $P_n = (1 + a_0)(1 + a_1) \cdots (1 + a_n)$ hội tụ tới một giới hạn khác 0 khi và chỉ khi $a_n \to 0$.
:::

::: exercise exr:lcmp-density {level=2}
Cho $x \in \mathbb{R}$, $y \in \mathbb{Q}_2$, $\varepsilon > 0$ và $N \geq 1$. Hãy tìm một số hữu tỉ $r$ với $\lvert r - x \rvert < \varepsilon$ trong $\mathbb{R}$ và $\lvert r - y \rvert_2 \leq 2^{-N}$. Vậy $\mathbb{Q}$, được nhúng bởi $r \mapsto (r, r)$, trù mật trong $\mathbb{R} \times \mathbb{Q}_2$. Gợi ý: thay đổi $r$ bằng các số $\frac{2^Nj}{3^M}$. Sau đó hãy cho một số $r$ như vậy với $x = 1$, $y = 0$, $\varepsilon = \frac{1}{10}$ và $N = 3$.
:::

::: exercise exr:lcmp-compact-subgroup {level=2}
Cho $K$ là một trường với một giá trị tuyệt đối phi Archimedes và $H$ là một nhóm con compact của $K^\times$. Hãy chứng tỏ rằng $H \subseteq U_K$. Vậy với một trường địa phương, $U_K$ là nhóm con compact lớn nhất của $K^\times$.
:::

::: exercise exr:lcmp-index {level=2}
Cho $K$ có định giá rời rạc với phần tử đơn trị hóa $\pi$, và giả sử trường thặng dư của nó có $q$ phần tử. Hãy chứng tỏ rằng $\mathcal{O}_K/\pi^n\mathcal{O}_K$ có $q^n$ phần tử. Từ đó suy ra rằng với một trường địa phương $K$, số $\lvert x \rvert_K^{-1}$ là chỉ số của $x\mathcal{O}_K$ trong $\mathcal{O}_K$, với mọi $x \in \mathcal{O}_K$ có $x \neq 0$.
:::

::: exercise exr:lcmp-not-isomorphic {level=2}
Cho $p$ và $l$ là hai số nguyên tố khác nhau.

1. Cho $p$ lẻ. Hãy chứng tỏ rằng cấp của mỗi căn của đơn vị trong $\mathbb{Q}_p$ là một ước của $p - 1$.
2. Hãy chứng tỏ rằng các trường $\mathbb{Q}_p$ và $\mathbb{Q}_l$ không đẳng cấu. Dùng @prop:padl-roots-of-unity nếu cả hai số nguyên tố đều lẻ, và dùng @prop:padl-squares nếu một trong hai số là 2.
:::

::: exercise exr:lcmp-infinite-algebraic {level=3}
Cho $K$ là một trường địa phương và $L$ là một trường chứa $K$, với một giá trị tuyệt đối thác triển giá trị tuyệt đối của $K$. Giả sử $L$ là compact địa phương. Hãy chứng tỏ rằng $L$ là một mở rộng hữu hạn của $K$. Vậy không có mở rộng đại số vô hạn nào của $K$ là compact địa phương.
:::

::: exercise exr:lcmp-transcendental {level=3}
Cho $k$ là một trường. Hãy chứng tỏ rằng chuỗi $x = \sum_{i \geq 1} t^{i!}$ trong $k((t))$ không đại số trên $k(t)$. Với $k$ hữu hạn hoặc đếm được, hãy chứng tỏ bằng cách đếm rằng tập các phần tử của $k((t))$ không đại số trên $k(t)$ là không đếm được.
:::

::: exercise exr:lcmp-no-subsequence {level=3}
Cho $K$ là một trường với một giá trị tuyệt đối phi Archimedes không tầm thường. Hãy chứng tỏ trực tiếp rằng $\mathcal{O}_K$ không compact trong mỗi trường hợp sau.

1. Trường thặng dư là vô hạn. Hãy tìm một dãy trong $\mathcal{O}_K$ không có dãy con hội tụ, và một hàm liên tục $\mathcal{O}_K \to \mathbb{R}$ không bị chặn.
2. Định giá không rời rạc. Hãy tìm một dãy trong $\mathfrak{m}_K$ không có dãy con hội tụ, và một hàm liên tục $\mathcal{O}_K \to \mathbb{R}$ bị chặn mà không có giá trị lớn nhất.
:::

::: exercise exr:lcmp-finite-index {level=3}
1. Cho $K$ là một trường địa phương có đặc số 0. Hãy chứng tỏ rằng nhóm cộng của $K$ không có nhóm con nào có chỉ số hữu hạn ngoài $K$.
2. Hãy chứng tỏ rằng nhóm cộng của $\mathbb{F}_q((t))$ có vô hạn nhóm con mở có chỉ số $q$.
:::

::: exercise exr:lcmp-closed-subgroups {level=3}
Hãy chứng tỏ rằng mỗi nhóm con đóng của nhóm cộng $\mathbb{Z}_p$ là một iđêan của $\mathbb{Z}_p$, và liệt kê tất cả các nhóm con đó. Hãy tìm một nhóm con đóng của $\mathbb{F}_p[[t]]$ không phải là một iđêan.
:::

::: exercise exr:lcmp-rational-exponents {level=4 source=hahn1907}
Cho $k$ là một trường. Ta xét các tổng hình thức $x = \sum_{r \in \mathbb{Q}} a_rt^r$ với $a_r \in k$. *Giá* của $x$ là tập các $r$ có $a_r \neq 0$. Với $x \neq 0$, gọi $v(x)$ là phần tử nhỏ nhất của giá, nếu có, và đặt $\lvert x \rvert = c^{-v(x)}$ với $c > 1$.

1. Gọi $K$ là tập các tổng mà giá chỉ có hữu hạn phần tử ở dưới mỗi cận. Hãy chứng tỏ rằng $K$ là một trường, rằng nó đầy đủ, rằng nhóm giá trị của nó trù mật trong các số thực dương, và rằng trường thặng dư của nó là $k$.
2. Hãy tìm một phần tử của $K$ không thuộc trường nào trong các trường $k((t^{1/n}))$.
3. Một tập các số hữu tỉ là *sắp tốt* nếu mỗi tập con khác rỗng của nó có một phần tử nhỏ nhất. Hahn nghiên cứu các tổng trên các tập sắp tốt [@hahn1907]. Hãy chứng tỏ rằng tích của hai tổng có giá sắp tốt được xác định và có giá sắp tốt.
4. Cho $k$ có đặc số $p > 0$ và đặt $y = \sum_{n \geq 1} t^{-1/p^n}$. Hãy chứng tỏ rằng $y^p - y = \frac1t$, và $y \notin K$.
:::

::: exercise exr:lcmp-thousand-digits {level=2 compute=true}
Cho $x \in \mathbb{Z}_7$ có chữ số 1 tại các vị trí $0, 1, 4, 9, 16, \ldots$, tức là các số chính phương, và chữ số 0 tại mọi vị trí khác. Cho $y \in \mathbb{F}_7[[t]]$ có cùng các chữ số đó. Hãy tính 1000 chữ số đầu của $\frac1x$ và của $\frac1y$ bằng @alg:lcmp-inverse, và kiểm tra chúng bằng một phép nhân. Hãy cho mười chữ số đầu và năm chữ số cuối. Có bao nhiêu chữ số bằng 0?
:::

::: exercise exr:lcmp-lean {level=2 lean=true}
Hãy chứng minh phần đầu của @prop:lcmp-series trong Lean: trong một trường đầy đủ với giá trị tuyệt đối phi Archimedes, các tổng riêng hội tụ nếu các số hạng tiến tới 0. Trong Mathlib, giả thiết về giá trị tuyệt đối là `IsUltrametricDist`.

```lean
import Mathlib

open Filter Topology

example {K : Type*} [NormedField K] [IsUltrametricDist K] [CompleteSpace K]
    (a : ℕ → K) (h : Tendsto a atTop (𝓝 0)) :
    ∃ s, Tendsto (fun n => ∑ i ∈ Finset.range n, a i) atTop (𝓝 s) := by
  sorry
```
:::

::: lean exr:lcmp-lean
:::

## Thảo luận

1. Trong $\mathbb{Q}_p$, một chuỗi hội tụ ngay khi các số hạng của nó tiến tới 0. Những điều nào trong một khóa học về chuỗi số thực trở nên dễ hơn, và những điều nào trở thành sai?
2. Các vành $\mathbb{Z}_2$ và $\mathbb{F}_2[[t]]$ là cùng một không gian mêtric. Những câu hỏi nào về một vành trả lời được chỉ bằng mêtric, và những câu hỏi nào cần tới các số nhớ?
3. Một trường địa phương có vô hạn phần tử đơn trị hóa, và không có phần tử nào tốt hơn các phần tử khác. So sánh điều này với việc chọn một đơn vị độ dài, hoặc chọn một cơ sở trong một không gian vectơ. Những công thức nào của chương này phụ thuộc vào cách chọn?
4. Định nghĩa trường địa phương đòi hỏi trường thặng dư hữu hạn. Ta sẽ mất gì nếu cho phép cả $\mathbb{C}((t))$?
5. *Dạy lại.* Hãy giải thích cho một người bạn, chỉ với một cây bút chì và không dùng công thức nào cho giới hạn, vì sao tổng $1 + 2 + 4 + 8 + \cdots$ là $-1$ trong $\mathbb{Q}_2$. Hãy dùng hình vẽ các đĩa, và để bạn ấy tự tìm tổng $1 + 3 + 9 + \cdots$ trong $\mathbb{Q}_3$.

Một dự án nhỏ: xét các mở rộng bậc hai của $\mathbb{Q}$ sinh bởi $\sqrt{-1}$, $\sqrt2$, $\sqrt{-2}$, $\sqrt3$, $\sqrt{-3}$, $\sqrt5$ và $\sqrt7$. Với mỗi số nguyên tố $p \leq 13$, hãy tìm các bổ sung đầy đủ của trường tại các chỗ nằm trên $p$. Hãy lập một bảng cho thấy với những $p$ nào thì có hai chỗ, và tìm một quy luật theo các thặng dư của $p$.
