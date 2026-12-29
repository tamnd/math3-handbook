---
title: "Vũ trụ"
source: content/F11-homotopy-type-theory/01-martin-lof-type-theory/05-mltt-universes.md
source_hash: "080d7dbe"
translator: agent
reviewed_by: ""
---

Một vũ trụ là một kiểu có các phần tử là các kiểu. Khi có một vũ trụ, một họ kiểu trở thành một hàm, và ta có thể định nghĩa một kiểu bằng đệ quy như mọi hàm khác. Câu hỏi mở đầu cũng cần một vũ trụ: đẳng thức $\mathbf{2} = \mathbf{2}$ là một kiểu đồng nhất, nên $\mathbf{2}$ phải là phần tử của một kiểu.

## Tháp vũ trụ

Lý thuyết có một tháp vũ trụ

$$ \mathcal{U}_0 : \mathcal{U}_1 : \mathcal{U}_2 : \cdots $$

Các phần tử của $\mathcal{U}_i$ là các kiểu, không có ánh xạ giải mã nào ở giữa: nếu $A : \mathcal{U}_i$, thì $A$ là một kiểu, và các phần tử của nó được viết là $a : A$. Các vũ trụ là tích lũy (@def:univ-cumulative): từ $A : \mathcal{U}_i$ ta được $A : \mathcal{U}_{i+1}$. Mỗi vũ trụ đóng dưới các phép tạo kiểu của chương này:

1. $\mathbf{0}, \mathbf{1}, \mathbf{2}, \mathbb{N}, \mathbb{Z}$ và mỗi $\mathrm{Fin}(n)$ là các phần tử của $\mathcal{U}_0$;
2. nếu $A : \mathcal{U}_i$ và $B : A \to \mathcal{U}_i$, thì $\Pi(x : A)\, B(x)$ và $\Sigma(x : A)\, B(x)$ là các phần tử của $\mathcal{U}_i$;
3. nếu $A, B : \mathcal{U}_i$, thì $A + B : \mathcal{U}_i$, và $a =_A b : \mathcal{U}_i$ với mọi $a, b : A$.

Nhờ tính tích lũy, một kiểu Π trên $A : \mathcal{U}_i$ với giá trị trong $\mathcal{U}_j$ nằm trong $\mathcal{U}_{\max(i, j)}$. @fig:mltt-universes vẽ ba cấp đầu tiên.

::: figure fig:mltt-universes {fig=f11-mltt-universes width=0.9}
Ba vũ trụ đầu tiên, vẽ thành các miền lồng nhau. Các kiểu $\mathbf{0}$, $\mathbf{1}$, $\mathbf{2}$, $\mathbb{N}$, $\mathbb{Z}$ và $\mathrm{Fin}(3)$ nằm trong $\mathcal{U}_0$. Bản thân vũ trụ $\mathcal{U}_0$ và kiểu $\mathbb{N} \to \mathcal{U}_0$ nằm trong $\mathcal{U}_1$ nhưng không nằm trong $\mathcal{U}_0$. Kiểu $\mathcal{U}_1$ nằm trong $\mathcal{U}_2$. Mỗi miền chứa miền ở bên trong nó, vì tháp là tích lũy.
:::

Vì sao cần một tháp, mà không phải một vũ trụ duy nhất chứa chính nó? F7 đã chứng minh nghịch lý Girard: trong một hệ có một loại $s$, tiên đề $s : s$ và các kiểu Π trên $s$, kiểu $\Pi(q : s)\, q$ có một phần tử đóng (@thm:univ-girard). Giá trị của nó tại $q := \mathbf{0}$ sẽ là một phần tử của $\mathbf{0}$, nên mọi kiểu đều sẽ có phần tử. Trong tháp, $\mathcal{U}_i : \mathcal{U}_{i+1}$ đi lên một cấp, và nghịch lý không thể bắt đầu.

Ta hiếm khi viết cấp. Một phát biểu về một vũ trụ $\mathcal{U}$ đúng cho mỗi cấp $i$ với $\mathcal{U} := \mathcal{U}_i$, như trong cuốn sách năm 2013 [@hottbook2013, Section 1.3].

## Họ kiểu như hàm

Giờ đây một họ kiểu trên $A$ với giá trị trong $\mathcal{U}$ là một hàm $B : A \to \mathcal{U}$, và họ $B(x)$ của @sec:mltt-judgements là phép áp dụng của hàm đó. Vì vậy ta có thể định nghĩa một họ bằng hàm khử của kiểu đáy của nó, với một vũ trụ làm miền đích. Nhờ đó các kiểu hữu hạn của @def:mltt-finite-types trở thành một hàm trong lý thuyết:

$$ \mathrm{Fin} := \mathrm{ind}_{\mathbb{N}}(\lambda n.\, \mathcal{U}_0,\ \mathbf{0},\ \lambda n\, X.\, X + \mathbf{1}) : \mathbb{N} \to \mathcal{U}_0. $$

Các quy tắc @eq:mltt-nat-rules cho $\mathrm{Fin}(0) \equiv \mathbf{0}$ và $\mathrm{Fin}(\mathrm{succ}(n)) \equiv \mathrm{Fin}(n) + \mathbf{1}$, kể cả với một biến $n$. Với một số hạng số, kết quả là kiểu trong @sec:mltt-data. Vì vậy giờ đây ta có thể viết $\Pi(n : \mathbb{N})\, \mathrm{Fin}(n)$, một kiểu không có nghĩa nếu thiếu vũ trụ. Ứng dụng đầu tiên của một họ vào một vũ trụ là chứng minh rằng hai hàm tạo khác nhau.

::: proposition prop:mltt-true-false (Hai phần tử của 2 khác nhau) {lean="none: the proof uses a family into a universe of the type theory of the volume"}
Có một hàm $(0_{\mathbf{2}} = 1_{\mathbf{2}}) \to \mathbf{0}$.
:::

::: proof
Định nghĩa một họ trên $\mathbf{2}$ bằng hai giá trị của nó, nhờ hàm khử của $\mathbf{2}$ vào $\mathcal{U}_0$:

$$ P := \mathrm{ind}_{\mathbf{2}}(\lambda x.\, \mathcal{U}_0,\ \mathbf{1},\ \mathbf{0}), \qquad P(0_{\mathbf{2}}) \equiv \mathbf{1}, \qquad P(1_{\mathbf{2}}) \equiv \mathbf{0}. $$

Một đường mang các phần tử của một họ từ thớ này sang thớ kia. Cụ thể, lấy động cơ $D(x, y, p) := (P(x) \to P(y))$ của J (@def:idty-j) với trường hợp $\lambda x.\, \lambda u.\, u : \Pi(x : \mathbf{2})\, (P(x) \to P(x))$. Ta được một hàm $\mathrm{transport}^P(p, -) : P(x) \to P(y)$ với mỗi đường $p : x = y$, như trong @def:idty-transport. Cho $p : 0_{\mathbf{2}} = 1_{\mathbf{2}}$. Khi đó $\mathrm{transport}^P(p, \star)$ là một phần tử của $P(1_{\mathbf{2}})$, vì $\star : \mathbf{1} \equiv P(0_{\mathbf{2}})$. Vì $P(1_{\mathbf{2}}) \equiv \mathbf{0}$, hàm $\lambda p.\, \mathrm{transport}^P(p, \star)$ có kiểu $(0_{\mathbf{2}} = 1_{\mathbf{2}}) \to \mathbf{0}$.
:::

Mục mở đầu nói rằng $\mathbf{2}$ có hai phần tử. Mệnh đề này chứng minh rằng chúng khác nhau, theo dạng mà lý thuyết phát biểu được: từ một phần tử của $0_{\mathbf{2}} = 1_{\mathbf{2}}$ ta sẽ có một phần tử của $\mathbf{0}$. Công cụ là vũ trụ. Họ $P$ đưa một hàm tạo tới một kiểu có phần tử, và đưa hàm tạo kia tới kiểu rỗng. Cũng phương pháp dùng họ này chỉ ra rằng từ $\mathrm{inl}(a) = \mathrm{inr}(b)$ ta được một phần tử của $\mathbf{0}$, và từ $0 = \mathrm{succ}(n)$ cũng vậy, như câu hỏi cuối của phần tự kiểm tra dưới đây yêu cầu.

## Vũ trụ không phải là gì

Một vũ trụ chứa các kiểu, không phải các tập hợp hay các mệnh đề. Không điều gì trong chương này nói rằng hai phần tử của $\mathcal{U}$ bằng nhau khi chúng có cùng các phần tử, hay khi chúng ghép được với nhau. Kiểu $\mathbf{2} =_{\mathcal{U}} \mathbf{2}$ có phần tử $\mathrm{refl}_{\mathbf{2}}$. Các quy tắc của chương này không cho một phần tử thứ hai, và cũng không chứng minh rằng không có phần tử nào như thế. Tiên đề đơn trị của Chương 4 thêm phần tử thứ hai của mục mở đầu, tức phép đổi chỗ. @sec:mltt-axioms phát biểu tiên đề này cho mỗi vũ trụ.

::: check chk:mltt-universes

1. Hãy tìm vũ trụ nhỏ nhất chứa $\mathbb{N} \to \mathcal{U}_0$, và vũ trụ nhỏ nhất chứa $\mathbb{N} \to \mathbb{N}$.
2. Hãy tính $\mathrm{Fin}(2)$ từ định nghĩa bằng hàm khử của $\mathbb{N}$, và nêu tên quy tắc của mỗi bước.
3. Hãy định nghĩa một họ $Q : \mathbb{N} \to \mathcal{U}_0$ với $Q(0) \equiv \mathbf{1}$ và $Q(\mathrm{succ}(n)) \equiv \mathbf{0}$, và dùng nó để dựng một hàm $(0 = \mathrm{succ}(n)) \to \mathbf{0}$.
:::
