---
title: Bộ lọc
source: content/G1-topology/08-filters-nets/03-fil-filters.md
source_hash: "d6fbdca7"
translator: agent
reviewed_by: ""
---

Một lưới mang theo một tập chỉ số không liên quan gì tới không gian. Một bộ lọc chỉ giữ lại những gì quan trọng cho giới hạn: họ các tập mà lưới cuối cùng nằm trong. Trong mục này $X$ là một không gian tôpô, và ta viết các bộ lọc bằng chữ viết tay, như $\mathcal{F}$ và $\mathcal{G}$.

Nhắc lại từ F3 (@def:club-filter) rằng một bộ lọc trên một tập $X$ là một họ $\mathcal{F}$ các tập con của $X$ có bốn tính chất. Đó là $X \in \mathcal{F}$, $\emptyset \notin \mathcal{F}$, một tập chứa một phần tử của họ thì thuộc họ, và giao của hai phần tử của họ thì thuộc họ. Hãy đọc $A \in \mathcal{F}$ là “$A$ lớn”. Phần lớn các bộ lọc quá lớn để liệt kê, và một họ nhỏ hơn cho ta chúng.

::: definition def:fil-filter-base (Cơ sở lọc)
Một **cơ sở lọc** trên $X$ là một họ khác rỗng $\mathcal{B}$ các tập con khác rỗng của $X$ sao cho giao của hai phần tử của $\mathcal{B}$ chứa một phần tử của $\mathcal{B}$. Bộ lọc *sinh bởi* $\mathcal{B}$ là họ các tập $A \subseteq X$ chứa một phần tử của $\mathcal{B}$.
:::

::: lean def:fil-filter-base
:::

Họ được sinh ra là một bộ lọc. Nó chứa $X$, và không chứa $\emptyset$, vì các phần tử của $\mathcal{B}$ khác rỗng. Một tập chứa một tập chứa $B$ thì chứa $B$. Nếu $A \supseteq B$ và $A' \supseteq B'$ với $B, B' \in \mathcal{B}$ thì $A \cap A'$ chứa $B \cap B'$, và tập này chứa một phần tử của $\mathcal{B}$. Sau đây là các cơ sở lọc:

- với một dãy $(x_n)$, các phần đuôi $T_n = \{ x_m : m \ge n \}$, vì $T_n \cap T_m \supseteq T_{\max(n, m)}$;
- trên $\mathbb{R}$, các khoảng mở $(x - \varepsilon, x + \varepsilon)$ với $\varepsilon > 0$;
- trên $\mathbb{R}$, các tia $(a, \infty)$, chúng sinh ra bộ lọc gồm các tập chứa một tia.

## Bộ lọc lân cận

::: definition def:fil-neighbourhood-filter (Bộ lọc lân cận)
**Bộ lọc lân cận** của một điểm $x$ là họ $\mathcal{N}(x)$ các lân cận của $x$.
:::

::: lean def:fil-neighbourhood-filter
:::

Nó là một bộ lọc theo các tính chất 1 tới 3 của họ $\mathcal{N}(x)$ trong @def:tsp-neighbourhood: mỗi lân cận chứa $x$, nên không lân cận nào rỗng. Các tập mở quanh $x$ tạo thành một cơ sở lọc sinh ra nó. Một cơ sở lân cận tại $x$ cũng vậy, như các hình cầu $B(x, 1/n)$ trong một không gian mêtric. @fig:fil-neighbourhood-filter vẽ một vài phần tử của nó.

::: figure fig:fil-neighbourhood-filter {fig=g1-fil-neighbourhood-filter width=0.9}
Các phần tử của bộ lọc lân cận của một điểm $x$ trong mặt phẳng. (a) Ba đĩa quanh $x$, một cơ sở lọc. (b) Một hình vuông quanh $x$. (c) Một đĩa có một khe không chạm tới $x$. (d) Giao của các tập của (b) và (c). Mỗi tập từ (b) tới (d) chứa đĩa nét đứt quanh $x$, nên nó là một phần tử của bộ lọc, nhưng nó không phải là một đĩa.
:::

::: definition def:fil-filter-limit (Giới hạn của bộ lọc)
Một bộ lọc $\mathcal{F}$ trên $X$ **hội tụ** tới $x$, viết là $\mathcal{F} \to x$, khi $\mathcal{N}(x) \subseteq \mathcal{F}$. Một điểm $x$ là một *điểm tụ* của $\mathcal{F}$ khi mỗi lân cận của $x$ gặp mỗi phần tử của $\mathcal{F}$, tức là khi $x \in \overline{A}$ với mỗi $A \in \mathcal{F}$.
:::

::: lean def:fil-filter-limit
:::

Một bộ lọc hội tụ tới $x$ khi mỗi lân cận của $x$ là lớn. Một cơ sở lọc $\mathcal{B}$ hội tụ tới $x$ khi bộ lọc của nó hội tụ, tức là khi mỗi lân cận của $x$ chứa một phần tử của $\mathcal{B}$. Một dãy hội tụ tới $x$ khi và chỉ khi các phần đuôi của nó hội tụ tới $x$: cả hai đều nói rằng mỗi lân cận chứa mọi số hạng kể từ một chỉ số nào đó. Ba sự kiện suy ra từ định nghĩa.

- $\mathcal{N}(x) \to x$, và nó là bộ lọc nhỏ nhất hội tụ tới $x$.
- Nếu $\mathcal{F} \to x$ và $\mathcal{F} \subseteq \mathcal{G}$ thì $\mathcal{G} \to x$. Một bộ lọc lớn hơn được gọi là *mịn hơn*.
- Nếu $\mathcal{F} \to x$ thì $x$ là một điểm tụ của $\mathcal{F}$, vì một lân cận $N$ và một phần tử $A$ đều thuộc $\mathcal{F}$, nên $N \cap A \in \mathcal{F}$ khác rỗng.

::: lemma lem:fil-cluster-finer (Điểm tụ và bộ lọc mịn hơn)
Một điểm $x$ là một điểm tụ của một bộ lọc $\mathcal{F}$ khi và chỉ khi có một bộ lọc $\mathcal{G} \supseteq \mathcal{F}$ hội tụ tới $x$.
:::

::: proof
Cho $x$ là một điểm tụ. Các tập $N \cap A$ với $N \in \mathcal{N}(x)$ và $A \in \mathcal{F}$ khác rỗng, và $(N \cap A) \cap (N' \cap A') = (N \cap N') \cap (A \cap A')$ lại có dạng này. Vậy chúng tạo thành một cơ sở lọc. Bộ lọc $\mathcal{G}$ của nó chứa mỗi $A = X \cap A$ và mỗi $N = N \cap X$, nên $\mathcal{G} \supseteq \mathcal{F}$ và $\mathcal{G} \to x$. Ngược lại, nếu $\mathcal{G} \supseteq \mathcal{F}$ hội tụ tới $x$ thì $x$ là một điểm tụ của $\mathcal{G}$, và do đó của họ nhỏ hơn $\mathcal{F}$.
:::

::: lean lem:fil-cluster-finer
:::

Đây là @thm:fil-cluster-subnet trong ngôn ngữ bộ lọc, với một bộ lọc mịn hơn thay cho một lưới con. Chứng minh ngắn hơn, vì nó không cần tập chỉ số mới nào.

Một ánh xạ chuyển một bộ lọc đi tới. Cho $f \colon X \to Y$ và cho $\mathcal{F}$ là một bộ lọc trên $X$. *Bộ lọc ảnh* là
$$ f(\mathcal{F}) = \{ B \subseteq Y : f^{-1}(B) \in \mathcal{F} \} . $$ {#eq:fil-image-filter}
Nó là một bộ lọc: $f^{-1}(Y) = X$, $f^{-1}(\emptyset) = \emptyset$, và nghịch ảnh giữ nguyên quan hệ bao hàm và phép giao. Các tập $f(A)$ với $A \in \mathcal{F}$ tạo thành một cơ sở của $f(\mathcal{F})$, vì $f^{-1}(B) \in \mathcal{F}$ cho $f(f^{-1}(B)) \subseteq B$, và $A \subseteq f^{-1}(f(A))$. Với một dãy $x \colon \mathbb{N} \to X$, ảnh của bộ lọc Fréchet của $\mathbb{N}$ (@def:club-frechet) là bộ lọc các phần đuôi.

## Bao đóng, tính liên tục và giới hạn

Ba định lý của mục trước có dạng bộ lọc, và các chứng minh không cần phép chọn nào.

::: theorem thm:fil-closure-filters (Bao đóng, tính liên tục và giới hạn qua bộ lọc)
1. Một điểm $x$ nằm trong $\overline{A}$ khi và chỉ khi có một bộ lọc chứa $A$ hội tụ tới $x$.
2. Một ánh xạ $f \colon X \to Y$ liên tục tại $x$ khi và chỉ khi $f(\mathcal{N}(x)) \to f(x)$, và khi đó $f(\mathcal{F}) \to f(x)$ với mỗi bộ lọc $\mathcal{F} \to x$.
3. Một không gian $X$ là một không gian Hausdorff khi và chỉ khi mỗi bộ lọc trên $X$ có nhiều nhất một giới hạn.
:::

::: proof
1. Cho $x \in \overline{A}$. Khi đó mỗi lân cận của $x$ gặp $A$, nên $x$ là một điểm tụ của bộ lọc $\{ B : B \supseteq A \}$, và @lem:fil-cluster-finer cho một bộ lọc $\mathcal{G}$ chứa $A$ và hội tụ tới $x$. Ngược lại, nếu $A \in \mathcal{F}$ và $\mathcal{F} \to x$ thì mỗi lân cận $N$ của $x$ thuộc $\mathcal{F}$, nên $N \cap A \ne \emptyset$.

2. Ánh xạ $f$ liên tục tại $x$ khi với mỗi $V \in \mathcal{N}(f(x))$ có một lân cận $U$ của $x$ với $U \subseteq f^{-1}(V)$, tức là khi $f^{-1}(V) \in \mathcal{N}(x)$. Điều này nói rằng $\mathcal{N}(f(x)) \subseteq f(\mathcal{N}(x))$. Nếu $\mathcal{F} \supseteq \mathcal{N}(x)$ thì $f(\mathcal{F}) \supseteq f(\mathcal{N}(x)) \supseteq \mathcal{N}(f(x))$.

3. Cho $X$ là một không gian Hausdorff, và cho $\mathcal{F}$ hội tụ tới $x$ và tới $y \ne x$. Các tập mở rời nhau $U \ni x$ và $V \ni y$ thuộc $\mathcal{F}$, và do đó $U \cap V = \emptyset$ cũng vậy, điều này sai. Ngược lại, nếu không có hai tập mở rời nhau nào tách $x \ne y$ thì các tập $N \cap M$ với $N \in \mathcal{N}(x)$ và $M \in \mathcal{N}(y)$ khác rỗng và tạo thành một cơ sở lọc. Bộ lọc của nó chứa $\mathcal{N}(x)$ và $\mathcal{N}(y)$, nên nó hội tụ tới cả hai điểm.
:::

::: lean thm:fil-closure-filters
:::

## Bộ lọc trong Mathlib

Mathlib phát biểu mọi giới hạn bằng bộ lọc [@mathlib2026]. Một bộ lọc trên một kiểu `X` là một hạng thức của `Filter X`. Mathlib bỏ điều kiện $\emptyset \notin \mathcal{F}$, nên họ mọi tập con cũng là một bộ lọc, và lớp `Filter.NeBot` đòi hỏi một bộ lọc không chứa $\emptyset$. Mathlib sắp các bộ lọc theo quan hệ bao hàm ngược: $\mathcal{F} \le \mathcal{G}$ nghĩa là $\mathcal{G} \subseteq \mathcal{F}$, nên một bộ lọc mịn hơn là một bộ lọc nhỏ hơn. Bộ lọc lân cận là `nhds x`, viết là `𝓝 x`, và $\mathcal{F} \to x$ là `F ≤ 𝓝 x`. Bộ lọc ảnh là `Filter.map f F`.

Khi đó một định nghĩa bao quát mọi giới hạn. `Filter.Tendsto f F G` nghĩa là `Filter.map f F ≤ G`: nghịch ảnh qua $f$ của mỗi phần tử của $\mathcal{G}$ là một phần tử của $\mathcal{F}$. Một dãy $u$ hội tụ tới $x$ khi `Tendsto u atTop (𝓝 x)`, trong đó `Filter.atTop` trên `ℕ` là bộ lọc các phần đuôi. Cùng dạng đó với `atTop` trên một tập định hướng bất kỳ cho giới hạn của một lưới. Một hàm $f$ liên tục tại $x$ khi `Tendsto f (𝓝 x) (𝓝 (f x))`, tức là `ContinuousAt f x` và phần 2 của @thm:fil-closure-filters. Một giới hạn của $f(t)$ khi $t \to a$ với $t \ne a$ dùng bộ lọc `nhdsWithin a {a}ᶜ` gồm các tập chứa $N \setminus \{ a \}$ với một lân cận $N$ nào đó của $a$. Với bộ lọc, một bổ đề về `Tendsto` dùng được cho dãy, cho hàm tại một điểm, cho hàm tại vô cực và cho tổng trên các tập hữu hạn.

::: check chk:fil-filters
1. Họ các khoảng $[x, x + \varepsilon)$ với $\varepsilon > 0$ có phải là một cơ sở lọc trên $\mathbb{R}$ không? Nó sinh ra bộ lọc lân cận nào trong đường thẳng Sorgenfrey?
2. Cho $\mathcal{F}$ là bộ lọc các tập con của $\mathbb{R}$ chứa một tia $(a, \infty)$. Nó có hội tụ trong $\mathbb{R}$ không? Nó có điểm tụ không?
3. Cho $f(x) = x^2$ trên $\mathbb{R}$. Tìm một cơ sở lọc của $f(\mathcal{N}(0))$.
:::
