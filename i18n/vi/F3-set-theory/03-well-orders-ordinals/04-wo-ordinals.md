---
title: Số thứ tự von Neumann
source: content/F3-set-theory/03-well-orders-ordinals/04-wo-ordinals.md
source_hash: "a48ee2be"
translator: agent
reviewed_by: ""
---

Định lý so sánh đặt mọi thứ tự tốt trên một đường thẳng, sai khác một đẳng cấu. Ta muốn có một tập đại diện cho mỗi vị trí trên đường đó, giống như số tự nhiên 3 đại diện cho mỗi tập có ba phần tử. Chương 2 đã dựng các số tự nhiên thành các tập: $0 = \varnothing$, và $n + 1 = n \cup \{n\}$, sao cho mỗi số tự nhiên là tập các số nhỏ hơn nó. Mục này đưa ý tưởng đó vượt qua $\omega$.

## Tập bắc cầu

Nhắc lại từ Chương 2 rằng một tập $x$ là *bắc cầu* nếu mỗi phần tử của một phần tử của $x$ là một phần tử của $x$: nếu $z \in y$ và $y \in x$ thì $z \in x$. Nói cách khác, $y \in x$ kéo theo $y \subseteq x$. Các số tự nhiên là các tập bắc cầu, và $\omega$ cũng vậy. Tập $\{\{\varnothing\}\}$ thì không: $\varnothing$ là một phần tử của phần tử $\{\varnothing\}$ của nó nhưng không phải là phần tử của nó.

Từ “bắc cầu” có nghĩa thứ hai trong chương này: một quan hệ $R$ là bắc cầu (@def:transitive) khi $x \mathrel{R} y$ và $y \mathrel{R} z$ cho $x \mathrel{R} z$. Hai nghĩa này gặp nhau. Nếu $x$ là một tập bắc cầu mà các phần tử của nó là các tập bắc cầu thì quan hệ $\in$ trên $x$ bắc cầu: nếu $u \in v$ và $v \in w$ với $w \in x$ thì $u \in w$, vì $w$ là một tập bắc cầu.

## Số thứ tự

::: definition def:wo-ordinal (Số thứ tự)
Một **số thứ tự** là một tập bắc cầu $\alpha$ được sắp tốt bởi quan hệ $\in$, theo nghĩa chặt: quan hệ $\{(x, y) \in \alpha \times \alpha : x \in y\}$ là một thứ tự tốt trên $\alpha$. Ta dùng các chữ cái Hy Lạp thường $\alpha, \beta, \gamma, \dots$ cho các số thứ tự, và viết $\alpha < \beta$ thay cho $\alpha \in \beta$.
:::

::: lean def:wo-ordinal
:::

Đây là định nghĩa của von Neumann, theo dạng của các sách về sau. Bài báo năm 1923 của von Neumann xuất phát từ nguyên tắc rằng mỗi số thứ tự là tập các số thứ tự đứng trước nó. Mệnh đề tiếp theo chỉ ra rằng hai dạng này trùng nhau.

::: example ex:wo-ordinal-examples (Các số thứ tự)
1. Tập rỗng $0 = \varnothing$ là một số thứ tự: nó bắc cầu, và quan hệ rỗng sắp tốt nó.
2. Mỗi số tự nhiên là một số thứ tự. Chẳng hạn $3 = \{0, 1, 2\}$ bắc cầu, và $\in$ trên nó là $0 \in 1 \in 2$, với $0 \in 2$. Thứ tự là $0 < 1 < 2$.
3. Tập $\omega$ các số tự nhiên là một số thứ tự. Nó bắc cầu, và trên nó $m \in n$ đúng khi và chỉ khi $m < n$ theo thứ tự của $\mathbb{N}$, theo kết quả của Chương 2. Vậy $\in$ sắp tốt $\omega$ theo nguyên lý sắp thứ tự tốt (@thm:well-ordering).
4. Tập $\omega + 1 = \omega \cup \{\omega\} = \{0, 1, 2, \dots, \omega\}$ là một số thứ tự. Thứ tự của nó là một bản sao của $\mathbb{N}$ cùng thêm một điểm $\omega$ sau toàn bộ bản sao đó: thứ tự của $\mathbb{N} \cup \{\infty\}$.
5. Tập $\{1\} = \{\{0\}\}$ không phải là một số thứ tự, vì nó không bắc cầu. Tập $\{0, 2\}$ cũng không bắc cầu: $1 \in 2$ và $1 \notin \{0, 2\}$.
:::

@fig:wo-von-neumann vẽ những số thứ tự đầu tiên, với quan hệ $\in$ là các cung.

::: figure fig:wo-von-neumann {fig=f3-wo-von-neumann width=0.95}
Các số thứ tự từ $0$ tới $4$ và $\omega$. Một cung từ một điểm tới một điểm nằm bên trái nó có nghĩa là “là một phần tử của”. Mỗi số thứ tự được nối với mọi số thứ tự đứng trước nó, và không với gì khác: nó là tập các số thứ tự nhỏ hơn nó.
:::

Định nghĩa không có điều khoản nào nói rằng “$\alpha$ không có phần tử $x$ nào với $x \in x$”. Nó không cần điều khoản đó. Quan hệ $\in$ trên $\alpha$ là một thứ tự chặt, nên nó không phản xạ trên $\alpha$: không có $x \in \alpha$ nào với $x \in x$. Ngoài ra $\alpha \notin \alpha$, vì nếu $\alpha \in \alpha$ thì $\alpha$ là một phần tử $x$ của $\alpha$ với $x \in x$. Vậy định nghĩa cho không phần này của tiên đề chính quy.

## Các phần tử của một số thứ tự

::: proposition prop:wo-ordinal-elements (Các phần tử của số thứ tự)
Cho $\alpha$ là một số thứ tự.

1. Mỗi phần tử $\beta$ của $\alpha$ là một số thứ tự, và $\beta = \alpha_\beta$, đoạn của $\alpha$ nằm dưới $\beta$.
2. Nếu $\beta$ là một số thứ tự và $\beta \cong \alpha$ thì $\beta = \alpha$.
:::

::: proof
1. Cho $\beta \in \alpha$. Vì $\alpha$ bắc cầu nên $\beta \subseteq \alpha$. Đoạn dưới $\beta$ là $\alpha_\beta = \{x \in \alpha : x \in \beta\} = \beta \cap \alpha = \beta$. Vậy $\beta$ được sắp tốt bởi $\in$, vì nó là một tập con của $\alpha$. Còn phải chứng tỏ $\beta$ bắc cầu. Cho $z \in y$ và $y \in \beta$. Khi đó $y \in \alpha$, và $z \in \alpha$ vì $\alpha$ bắc cầu. Bây giờ $z \in y$ và $y \in \beta$ là các quan hệ giữa các phần tử của $\alpha$, và $\in$ là một quan hệ bắc cầu trên $\alpha$. Vậy $z \in \beta$.
2. Cho $f : \alpha \to \beta$ là một đẳng cấu. Tập $S = \{x \in \alpha : f(x) \ne x\}$ là một tập con của $\alpha$. Nếu nó khác rỗng, gọi $x$ là phần tử nhỏ nhất của nó. Khi đó $f(y) = y$ với mỗi $y \in x$. Vì $f$ là một đẳng cấu, các phần tử của $\beta$ nằm dưới $f(x)$ là ảnh của các phần tử của $\alpha$ nằm dưới $x$. Theo phần 1, áp dụng cho $\alpha$ và cho $\beta$,
$$ f(x) = \beta_{f(x)} = \{f(y) : y \in x\} = \{y : y \in x\} = x , $$
điều này sai. Vậy $S$ rỗng, $f$ là ánh xạ đồng nhất, và $\alpha = \beta$.
:::

::: lean prop:wo-ordinal-elements
:::

Phần 1 là dạng định nghĩa của von Neumann: một số thứ tự là tập các số thứ tự nằm dưới nó, $\alpha = \{\beta : \beta \in \alpha\}$, và mỗi số thứ tự đó là đoạn mà nó đánh dấu. Phần 2 nói rằng một kiểu đẳng cấu của các thứ tự tốt chứa nhiều nhất một số thứ tự. @sec:wo-order-types chỉ ra rằng nó chứa đúng một số thứ tự.

## Hai số thứ tự bất kỳ đều so sánh được

::: proposition prop:wo-ordinal-trichotomy (Các số thứ tự được sắp tuyến tính)
Với các số thứ tự $\alpha$ và $\beta$, đúng một trong các điều $\alpha \in \beta$, $\alpha = \beta$ và $\beta \in \alpha$ xảy ra. Hơn nữa, $\alpha \in \beta$ khi và chỉ khi $\alpha \subsetneq \beta$.
:::

::: proof
Theo @thm:wo-comparison, $\alpha \cong \beta$, hoặc $\alpha \cong \beta_\gamma$ với một $\gamma \in \beta$ nào đó, hoặc $\alpha_\delta \cong \beta$ với một $\delta \in \alpha$ nào đó. Theo @prop:wo-ordinal-elements, $\beta_\gamma = \gamma$ là một số thứ tự, nên trong trường hợp thứ hai $\alpha = \gamma \in \beta$, theo phần 2 của cùng mệnh đề. Tương tự, trường hợp thứ nhất cho $\alpha = \beta$ và trường hợp thứ ba cho $\beta \in \alpha$. Nhiều nhất một điều xảy ra: $\alpha \in \alpha$ sai, và $\alpha \in \beta \in \alpha$ cho $\alpha \in \alpha$ do tính bắc cầu của $\alpha$.

Nếu $\alpha \in \beta$ thì $\alpha \subseteq \beta$ vì $\beta$ bắc cầu, và $\alpha \ne \beta$. Ngược lại, nếu $\alpha \subsetneq \beta$ thì $\alpha = \beta$ sai, và $\beta \in \alpha$ cho $\beta \in \beta$, vì $\alpha \subseteq \beta$. Vậy $\alpha \in \beta$.
:::

::: lean prop:wo-ordinal-trichotomy
:::

Vậy thứ tự $<$ trên các số thứ tự là $\in$, và $\le$ là $\subseteq$. Bạn có thể đọc $\alpha \le \beta$ theo ba cách: $\alpha$ đứng trước hoặc tại $\beta$, $\alpha$ là một phần của $\beta$, và thứ tự tốt $\alpha$ đẳng cấu với một đoạn đầu của $\beta$ hoặc với $\beta$.

## Tập các số thứ tự

::: proposition prop:wo-sup (Tập các số thứ tự)
1. Mỗi tập khác rỗng $S$ các số thứ tự có một phần tử nhỏ nhất, cụ thể là $\bigcap S$.
2. Một tập bắc cầu gồm các số thứ tự là một số thứ tự.
3. Với mỗi tập $S$ các số thứ tự, $\bigcup S$ là một số thứ tự, và nó là cận trên nhỏ nhất của $S$: số thứ tự $\gamma$ nhỏ nhất với $\alpha \le \gamma$ với mỗi $\alpha \in S$.
:::

::: proof
1. Lấy $\alpha \in S$. Nếu $\alpha \cap S$ rỗng thì không phần tử nào của $S$ nằm dưới $\alpha$, và $\alpha$ là phần tử nhỏ nhất của $S$ theo @prop:wo-ordinal-trichotomy. Nếu không, $\alpha \cap S$ là một tập con khác rỗng của $\alpha$, và nó có một phần tử nhỏ nhất $\beta$ theo thứ tự của $\alpha$. Khi đó $\beta$ là phần tử nhỏ nhất của $S$: một phần tử $\gamma \in S$ với $\gamma \in \beta$ thuộc $\alpha$, vì $\alpha$ bắc cầu, nên nó thuộc $\alpha \cap S$ và nằm dưới $\beta$. Phần tử nhỏ nhất $\mu$ là một tập con của mỗi phần tử của $S$, nên $\mu \subseteq \bigcap S$, và $\bigcap S \subseteq \mu$ vì $\mu \in S$.
2. Cho $T$ là một tập bắc cầu gồm các số thứ tự. Theo @prop:wo-ordinal-trichotomy, quan hệ $\in$ là một thứ tự tuyến tính chặt trên $T$: nó không phản xạ, bắc cầu vì các phần tử của $T$ là các tập bắc cầu, và hai phần tử bất kỳ đều so sánh được. Theo phần 1, mỗi tập con khác rỗng của $T$ có một phần tử nhỏ nhất. Vậy $T$ là một số thứ tự.
3. Tập $\bigcup S$ là một tập các số thứ tự, theo @prop:wo-ordinal-elements. Nó bắc cầu: nếu $y \in x \in \bigcup S$ thì $x \in \alpha$ với một $\alpha \in S$ nào đó, và $y \in \alpha$ vì $\alpha$ bắc cầu. Theo phần 2 nó là một số thứ tự. Mỗi $\alpha \in S$ có $\alpha \subseteq \bigcup S$, nên $\alpha \le \bigcup S$. Nếu $\alpha \le \gamma$ với mỗi $\alpha \in S$ thì $\alpha \subseteq \gamma$ với mỗi $\alpha$, nên $\bigcup S \subseteq \gamma$, tức là $\bigcup S \le \gamma$.
:::

::: lean prop:wo-sup
:::

Ta viết $\sup S$ thay cho $\bigcup S$, cận trên đúng của $S$. Nếu $S$ có một phần tử lớn nhất thì $\sup S$ là phần tử đó. Chẳng hạn $\sup \{2, 5, 3\} = 2 \cup 5 \cup 3 = 5$. Nếu không, $\sup S$ là một số thứ tự mới: $\sup \{0, 2, 4, 6, \dots\} = \omega$, không thuộc tập đó.

Tiên đề hợp (@def:zfc-union) làm cho $\bigcup S$ là một tập. Phần 3 cần $S$ là một tập. Các mục sau chỉ ra rằng không thể bỏ điều kiện này: các số thứ tự không tạo thành một tập, và “cận trên đúng của mọi số thứ tự” không tồn tại.

::: check chk:wo-ordinals
1. Những tập nào sau đây là số thứ tự: $\{0, 1, 3\}$, $\{0, 1, 2, 3\}$, $\{0, \{0\}, \{\{0\}\}\}$, $\omega \setminus \{0\}$?
2. $\sup \{1, 4\}$, $\sup \omega$ và $\sup (\omega + 1)$ bằng bao nhiêu?
3. Chứng tỏ rằng $\alpha \cap \beta$ là một số thứ tự với hai số thứ tự $\alpha$ và $\beta$ bất kỳ, và cho biết đó là số thứ tự nào.
:::
