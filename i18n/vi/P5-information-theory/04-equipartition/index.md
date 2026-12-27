---
title: "Tính chất phân hoạch đều tiệm cận"
source: content/P5-information-theory/04-equipartition/index.md
source_hash: "550d3b5b"
translator: agent
reviewed_by: ""
---

Một đồng xu cho $1$ với xác suất $0.1$. Ta tung nó $1000$ lần và viết ra từ gồm $1000$ bit. Có $2^{1000}$ từ như vậy. Ta thật sự phải quan tâm đến bao nhiêu từ trong số đó?

@fig:aepr-histogram cho thấy phân phối của số chữ số $1$. Hầu như toàn bộ khối lượng của phân phối này nằm gần $100$. Với xác suất $0.898$, từ nhận được có từ $85$ đến $115$ chữ số $1$, và chỉ có khoảng $2^{510}$ từ thuộc loại này. Tất cả các từ khác cộng lại có xác suất $0.102$, mặc dù hầu như toàn bộ $2^{1000}$ từ nằm trong số đó.

::: figure fig:aepr-histogram {fig=p5-aepr-histogram width=1.0}
Phân phối của số chữ số $1$ trong $1000$ lần tung một đồng xu với xác suất $0.1$. Các từ có từ $85$ đến $115$ chữ số $1$, ở trong dải được tô màu, có tổng xác suất $0.898$.
:::

Điều này không chỉ đúng với đồng xu. Một từ dài của một nguồn gồm các chữ cái độc lập với phân phối $p$ hầu như luôn có xác suất gần $2^{-nH(p)}$. Vậy khoảng $2^{nH(p)}$ từ chia nhau hầu như toàn bộ xác suất, và chúng chia gần đều nhau nếu xét theo số mũ. Đây là tính chất phân hoạch đều tiệm cận, và đó chính là luật số lớn cho lôgarit của một xác suất.

Chương này chứng minh tính chất đó và rút ra hệ quả đầu tiên: có thể viết một từ gồm $n$ chữ cái bằng khoảng $nH(p)$ bit, và không thể viết bằng ít bit hơn. Sau đó chương hỏi điều này xảy ra nhanh đến đâu, và phải làm gì nếu không biết phân phối $p$. Nửa sau của chương không còn giả thiết các chữ cái độc lập. Một văn bản hay một cỗ máy có bộ nhớ, và khi đó entropy của một chữ cái được thay bằng tốc độ entropy của nguồn.

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu và chứng minh tính chất phân hoạch đều tiệm cận, với các cận cho mỗi $n$ hữu hạn;
- mô tả tập điển hình, đếm các từ của tập này, và giải thích vì sao đó không phải là tập các từ có xác suất lớn nhất;
- chứng minh rằng $nH$ bit là đủ và cần cho các khối, và tính số hạng hiệu chỉnh cỡ $\sqrt n$;
- đếm các từ theo kiểu của chúng, và dựng một tập từ dùng được cho mọi nguồn có entropy dưới một mức cho trước;
- định nghĩa tốc độ entropy của một nguồn dừng, và tính tốc độ entropy cho một xích Markov;
- kẹp tốc độ entropy của một hàm của một xích giữa hai dãy cận;
- nói nguồn ergodic là gì, và dùng một hỗn hợp của hai đồng xu để chỉ ra điều gì hỏng khi thiếu điều kiện này.

## Kiến thức cần có

Chương 1: @def:entr-entropy, @lem:entr-gibbs, @thm:entr-bounds, @def:entr-conditional, @thm:entr-chain-rule, @thm:entr-conditioning, @cor:entr-subadditivity, @prop:entr-functions. Chương 2: @def:mutu-divergence và @thm:mutu-nonnegative. P1: @thm:chebyshev-inequality, @thm:weak-law, @thm:strong-law-fourth-moment, @thm:clt-mgf cho tốc độ hội tụ, và @def:markov-chain, @def:irreducible-chain, @thm:stationary-exists-unique, @thm:markov-ergodic cho các nguồn có nhớ. N3: @thm:cpt-heine-borel và @thm:mcont-extreme-value, dùng một lần.

Như trước đây, $\mathcal{X}$ là một tập hữu hạn không rỗng, gọi là bảng chữ cái, và $\log$ là lôgarit cơ số $2$. Từ $x_1 x_2 \ldots x_n$ được viết là $x^n$, và $x_i^j$ là từ $x_i \ldots x_j$. Nếu $X_1, \ldots, X_n$ độc lập và có cùng phân phối $p$, thì $p(x^n) = p(x_1) \cdots p(x_n)$ là xác suất của từ $x^n$, và $p^n(A)$ là xác suất của một tập từ $A \subseteq \mathcal{X}^n$. Các cụm từ “với xác suất một” và “theo xác suất” có nghĩa như trong @def:almost-sure-convergence và @def:convergence-in-probability.

Các chương trình của chương nằm trong `examples/P5/typical/`.
