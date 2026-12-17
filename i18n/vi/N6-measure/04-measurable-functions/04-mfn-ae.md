---
title: Hầu khắp nơi
source: content/N6-measure/04-measurable-functions/04-mfn-ae.md
source_hash: "c36395f0"
translator: agent
reviewed_by: ""
---

Tích phân không nhìn thấy các tập không. Thay đổi một hàm tại đếm được điểm của $\mathbb{R}$, và tích phân Lebesgue của nó sẽ không đổi. Vì vậy ta muốn coi hai hàm trùng nhau bên ngoài một tập không là cùng một hàm. Mục này cho biết khi nào làm vậy là an toàn đối với tính đo được.

## Các hàm bằng nhau hầu khắp nơi

Cho $(X, \mathcal{A}, \mu)$ là một không gian độ đo. Theo @def:salg-null-set, $f = g$ $\mu$-hầu khắp nơi khi tập $\{f \ne g\}$ nằm trong một tập không. Với độ đo Lebesgue, đây chính là [[almost-everywhere|hầu khắp nơi]] của N3 (@def:leb-almost-everywhere). Chẳng hạn, hàm Dirichlet $\mathbf{1}_{\mathbb{Q}}$ bằng $0$ hầu khắp nơi trên $\mathbb{R}$, vì $\mathbb{Q}$ đếm được.

Bằng nhau h.k.n. là một quan hệ tương đương. Chỉ tính bắc cầu cần một lời giải thích: nếu $f = g$ ngoài một tập không $Z_1$ và $g = h$ ngoài một tập không $Z_2$ thì $f = h$ ngoài $Z_1 \cup Z_2$, là một tập không. Tương tự, $f_n \to f$ h.k.n. nghĩa là $f_n(x) \to f(x)$ với mỗi $x$ nằm ngoài một tập không.

@ex:salg-not-complete đã cho thấy rắc rối: một hàm bằng $0$ hầu khắp nơi không nhất thiết đo được. Cách chữa là một độ đo đầy đủ.

::: proposition prop:mfn-ae-change (Thay đổi trên một tập không)
Cho $(X, \mathcal{A}, \mu)$ là một không gian độ đo đầy đủ.

1. Nếu $f : X \to \overline{\mathbb{R}}$ đo được và $g = f$ h.k.n. thì $g$ đo được.
2. Nếu các $f_n$ đo được và $f_n \to f$ h.k.n. thì $f$ đo được.
:::

::: proof
1. Cho $Z$ là một tập không chứa $\{f \ne g\}$. Với mỗi $t$,
$$ \{g > t\} = \big(\{f > t\} \setminus Z\big) \cup \big(\{g > t\} \cap Z\big) . $$
Tập thứ nhất đo được. Tập thứ hai là một tập con của tập không $Z$, nên nó đo được vì $\mu$ đầy đủ.
2. Cho $Z$ là một tập không mà ngoài nó $f_n \to f$. Các hàm $f_n \mathbf{1}_{X \setminus Z}$ đo được theo @thm:mfn-operations, và chúng hội tụ tại mỗi điểm tới $f \mathbf{1}_{X \setminus Z}$. Giới hạn này đo được theo @thm:mfn-limits, và nó bằng $f$ ngoài $Z$. Phần 1 kết thúc chứng minh.
:::

## Hàm đo được Borel và hàm đo được Lebesgue

Trên $\mathbb{R}$ có hai σ-đại số cùng tham gia. Một hàm $f : \mathbb{R} \to \mathbb{R}$ là đo được Borel khi các tập $\{f > t\}$ của nó là tập Borel, và nó là một hàm đo được Lebesgue khi chúng là các [[lebesgue-measurable-set|tập đo được Lebesgue]] (@def:omeas-lebesgue-measure). Mọi hàm đo được Borel đều đo được Lebesgue. Độ đo Lebesgue đầy đủ, nên @prop:mfn-ae-change áp dụng được cho nó, và đây là lý do chính để dùng nó.

Chiều ngược lại sai. Theo @exr:omeas-non-borel có một tập đo được Lebesgue $A$ có độ đo $0$ mà không phải tập Borel. Khi đó $\mathbf{1}_A$ đo được Lebesgue, và nó bằng $0$ hầu khắp nơi, nhưng nó không đo được Borel. Đây là loại khác biệt duy nhất, như kết quả tiếp theo cho thấy.

::: proposition prop:mfn-borel-version (Một hàm Borel trong mỗi lớp)
Cho $f : \mathbb{R} \to \mathbb{R}$ đo được Lebesgue. Khi đó có một hàm đo được Borel $g$ với $f = g$ hầu khắp nơi.
:::

::: proof
Với mỗi số hữu tỉ $q$, tập $\{f > q\}$ đo được Lebesgue. Theo @cor:omeas-borel-modulo-null nó là $B_q \cup N_q$ với $B_q$ là một tập Borel và $N_q$ nằm trong một tập không Borel $Z_q$. Đặt $Z = \bigcup_q Z_q$, một tập không Borel. Đặt $g = f$ ngoài $Z$ và $g = 0$ trên $Z$. Vì $N_q \subseteq Z$, ta có $\{f > q\} \setminus Z = B_q \setminus Z$. Một điểm có $f(x) > t$ đúng khi $f(x) > q$ với một số hữu tỉ $q > t$ nào đó. Vậy với $t$ thực,
$$ \{g > t\} = \bigcup_{q > t} \big(B_q \setminus Z\big) \ \cup \ \big(Z \text{ nếu } t < 0\big) , $$
trong đó $q$ chạy trên các số hữu tỉ. Đây là một tập Borel, nên $g$ đo được Borel, và $\{f \ne g\} \subseteq Z$.
:::

Vậy với các câu hỏi về tích phân, vốn không nhìn thấy các tập không, hàm đo được Borel và hàm đo được Lebesgue là như nhau. Sự khác biệt hiện ra ở phép hợp. Nếu $g$ đo được Borel và $f$ đo được Lebesgue thì $g \circ f$ đo được Lebesgue theo @prop:mfn-composition, nhưng $f \circ g$ không nhất thiết đo được (@exr:mfn-composition-lebesgue). Đây là lý do nhiều sách đòi hàm ngoài của một phép hợp phải là hàm Borel.

::: check chk:mfn-ae
1. Cho $f = \mathbf{1}_{\mathbb{Q}}$ và $g = \mathbf{1}_{\mathbb{Q} \cap [0, 1]} + 2 \cdot \mathbf{1}_{\{\sqrt 2\}}$ trên $\mathbb{R}$. $f$ và $g$ có bằng nhau Lebesgue hầu khắp nơi không? Chúng có bằng nhau $\delta_{\sqrt 2}$-hầu khắp nơi không?
2. Cho $f_n(x) = x^n$ trên $[0, 1]$. Tìm một hàm là giới hạn của $f_n$ hầu khắp nơi và liên tục.
:::
