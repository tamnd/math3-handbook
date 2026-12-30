---
title: "Những lớp nào có tiên đề"
source: content/F8-model-theory/03-ultraproducts/05-ulpr-classes.md
source_hash: "1112e852"
translator: agent
reviewed_by: ""
---

Một tập câu mô tả lớp các nhóm, hoặc lớp các trường đặc số 0. Những lớp cấu trúc nào có một mô tả như vậy? Câu trả lời không nhắc tới câu nào: câu trả lời ấy dùng hai phép toán biến các cấu trúc thành các cấu trúc.

## Hai phép toán

Một lớp $\mathcal{C}$ các $\mathcal{L}$-cấu trúc là *đóng đối với siêu tích* nếu mỗi siêu tích của các phần tử của $\mathcal{C}$ đều thuộc $\mathcal{C}$, với mọi tập chỉ số không rỗng và mọi siêu lọc. Lớp $\mathcal{C}$ là *đóng đối với quan hệ tương đương sơ cấp* nếu $\mathfrak{M} \in \mathcal{C}$ và $\mathfrak{N} \equiv \mathfrak{M}$ kéo theo $\mathfrak{N} \in \mathcal{C}$. Các cấu trúc đẳng cấu thì tương đương sơ cấp, nên tính chất thứ hai bao gồm tính đóng đối với quan hệ đẳng cấu. Một lớp là tiên đề hóa được nếu lớp ấy là lớp mọi mô hình của một tập câu (@def:dfn-axiomatizable).

::: theorem thm:ulpr-elementary-class (Các lớp có tiên đề)
Một lớp $\mathcal{C}$ các $\mathcal{L}$-cấu trúc là tiên đề hóa được khi và chỉ khi $\mathcal{C}$ đóng đối với siêu tích và đóng đối với quan hệ tương đương sơ cấp.
:::

::: lean thm:ulpr-elementary-class
:::

Chứng minh dùng lần lượt hai phép toán, như ở @fig:ulpr-classes.

::: figure fig:ulpr-classes {fig=f8-ulpr-classes width=0.9}
Một cấu trúc $\mathfrak{M}$ thỏa mãn mọi câu đúng trong toàn bộ lớp $\mathcal{C}$. Với mỗi tập hữu hạn $\Delta$ gồm các câu đúng trong $\mathfrak{M}$, có một phần tử $\mathfrak{N}_\Delta$ của $\mathcal{C}$ trong đó các câu ấy cũng đúng. Phép toán thứ nhất dẫn tới một siêu tích $\mathfrak{N}$ của các phần tử này, và phép toán thứ hai dẫn tới $\mathfrak{M}$. Hình vẽ chỉ cho thấy ba trong số các phần tử $\mathfrak{N}_\Delta$.
:::

::: proof
Giả sử $\mathcal{C}$ là lớp các mô hình của $T$. Theo định lý Łoś, một siêu tích của các mô hình của $T$ là một mô hình của $T$. Một cấu trúc tương đương sơ cấp với một mô hình của $T$ là một mô hình của $T$.

Ngược lại, giả sử $\mathcal{C}$ đóng đối với cả hai phép toán. Gọi $T$ là tập mọi câu đúng trong mỗi phần tử của $\mathcal{C}$. Khi đó mọi phần tử của $\mathcal{C}$ là mô hình của $T$. Ta chỉ ra rằng mỗi mô hình $\mathfrak{M}$ của $T$ thuộc $\mathcal{C}$.

Gọi $I$ là tập các tập con hữu hạn của $\operatorname{Th}(\mathfrak{M})$. Với mỗi $\Delta \in I$, có một phần tử của $\mathcal{C}$ trong đó mọi câu của $\Delta$ đều đúng. Nếu không có phần tử nào như vậy, thì phủ định của hội của $\Delta$ đúng trong mỗi phần tử của $\mathcal{C}$. Khi đó phủ định này thuộc $T$, và đúng trong $\mathfrak{M}$, mâu thuẫn với $\Delta \subseteq \operatorname{Th}(\mathfrak{M})$. Chọn một phần tử $\mathfrak{N}_\Delta$ như vậy cho mỗi $\Delta$.

Với $\sigma \in \operatorname{Th}(\mathfrak{M})$, đặt $X_\sigma = \{\Delta \in I : \sigma \in \Delta\}$. Hữu hạn tập trong số này luôn có một phần tử chung, nên theo @lem:lsk-fip có một siêu lọc $U$ trên $I$ chứa tất cả các tập ấy. Đặt $\mathfrak{N} = \prod_{\Delta \in I} \mathfrak{N}_\Delta / U$. Với $\Delta \in X_\sigma$, câu $\sigma$ đúng trong $\mathfrak{N}_\Delta$, nên $\sigma$ đúng trong $\mathfrak{N}$. Do đó $\mathfrak{N}$ thỏa mãn mỗi câu của $\operatorname{Th}(\mathfrak{M})$, và $\mathfrak{N} \equiv \mathfrak{M}$. Bây giờ $\mathfrak{N} \in \mathcal{C}$ theo tính chất đóng thứ nhất, và $\mathfrak{M} \in \mathcal{C}$ theo tính chất đóng thứ hai.
:::

Lớp $\mathcal{C}$ có thể là một lớp thực sự, nhưng $I$ là một tập gồm các tập câu hữu hạn. Theo @thm:mstr-downward, ta có thể chọn mỗi $\mathfrak{N}_\Delta$ có nhiều nhất $\lvert \mathcal{L} \rvert$ phần tử, nên các cấu trúc này cũng được lấy từ một tập. Lớp rỗng đóng đối với cả hai phép toán, và $\neg \exists x \, (x = x)$ là một tiên đề của lớp này.

::: corollary cor:ulpr-finite-axioms (Hữu hạn tiên đề)
Cho $\mathcal{C}$ là một lớp các $\mathcal{L}$-cấu trúc, và gọi $\mathcal{C}'$ là lớp các $\mathcal{L}$-cấu trúc không thuộc $\mathcal{C}$. Khi đó $\mathcal{C}$ là lớp các mô hình của một câu khi và chỉ khi cả $\mathcal{C}$ lẫn $\mathcal{C}'$ đều đóng đối với siêu tích và đối với quan hệ tương đương sơ cấp.
:::

::: proof
Nếu $\mathcal{C}$ là lớp các mô hình của $\sigma$, thì $\mathcal{C}'$ là lớp các mô hình của $\neg \sigma$, và định lý áp dụng được cho cả hai lớp.

Ngược lại, theo định lý, $\mathcal{C}$ là lớp các mô hình của một tập câu $T$, và $\mathcal{C}'$ là lớp các mô hình của một tập câu $T'$. Không cấu trúc nào là mô hình của $T \cup T'$. Theo tính compact, có một tập hữu hạn $T_0 \subseteq T$ sao cho $T_0 \cup T'$ không có mô hình. Gọi $\sigma$ là hội của $T_0$, hoặc là $\forall x \, (x = x)$ nếu $T_0$ rỗng. Mỗi phần tử của $\mathcal{C}$ là một mô hình của $\sigma$. Một mô hình của $\sigma$ không phải là mô hình của $T'$, nên mô hình ấy không thuộc $\mathcal{C}'$, và do đó thuộc $\mathcal{C}$.
:::

::: lean cor:ulpr-finite-axioms
:::

Chẳng hạn, lớp mọi tập vô hạn có các tiên đề $\lambda_n$ của @prop:fol-at-least-n, và không có danh sách tiên đề hữu hạn nào. Phần bù của lớp này, tức là các tập hữu hạn, không đóng đối với siêu tích, theo @thm:ulpr-size-countable.

## Các lớp không có tiên đề

Để chỉ ra rằng một lớp không có tiên đề, ta tìm một siêu tích của các phần tử của lớp mà bản thân siêu tích ấy không thuộc lớp.

::: example ex:ulpr-no-axioms (Nhóm xoắn và thứ tự tốt)
Trong một *nhóm xoắn*, mỗi phần tử có cấp hữu hạn. Các nhóm $\mathbb{Z}/n$ với $n \geq 1$ là các nhóm xoắn. Trong siêu tích $\prod_{n \geq 1} (\mathbb{Z}/n) / U$ với một siêu lọc không chính $U$, gọi $e$ là lớp của hàm có giá trị $1$ tại mỗi $n$. Với $k \geq 1$, đẳng thức $k \cdot 1 = 0$ trong $\mathbb{Z}/n$ chỉ đúng nếu $n$ chia hết $k$, tức là chỉ đúng với hữu hạn $n$. Do đó $k e \neq 0$ với mỗi $k \geq 1$, và lớp các nhóm xoắn không có tiên đề.

Mỗi thứ tự tuyến tính hữu hạn là một thứ tự tốt. Đặt $L_n = \{0 < 1 < \dots < n - 1\}$ với $n \geq 1$, và đặt $L = \prod_{n \geq 1} L_n / U$ với một siêu lọc không chính $U$. Với $k \in \mathbb{N}$, đặt $z_k(n) = n - 1 - k$ nếu $n > k$, và $z_k(n) = 0$ trong trường hợp còn lại. Khi đó $[z_0] > [z_1] > [z_2] > \cdots$ là một dãy giảm vô hạn trong $L$. Vậy $L$ không phải là một thứ tự tốt, và lớp các thứ tự tốt không có tiên đề.
:::

::: example ex:ulpr-cycles (Một siêu tích của các chu trình)
Với $n \geq 3$, gọi $C_n$ là chu trình có các đỉnh $0, 1, \dots, n - 1$, trong đó $x$ và $y$ được nối với nhau nếu $y = x \pm 1$ theo môđun $n$. Đặt $G = \prod_{n \geq 3} C_n / U$ với một siêu lọc không chính $U$.

Một câu nói rằng mỗi đỉnh có đúng hai đỉnh kề, và câu này đúng trong mỗi $C_n$. Với $k \geq 3$, một câu nói rằng không có chu trình nào có $k$ đỉnh, và câu này đúng trong $C_n$ với mọi $n > k$. Vậy trong $G$ mỗi đỉnh có đúng hai đỉnh kề, và không có chu trình nào. Vậy mỗi thành phần liên thông của $G$ là một đường đi vô hạn về cả hai phía, như ở @fig:ulpr-cycles.

Một thành phần liên thông là đếm được, và $G$ có $2^{\aleph_0}$ đỉnh theo @thm:ulpr-size-countable. Vậy $G$ có $2^{\aleph_0}$ thành phần liên thông. Nói riêng, $G$ không liên thông, và lớp các đồ thị liên thông không có tiên đề. Sai khác một đẳng cấu, $G$ không phụ thuộc vào $U$.
:::

::: figure fig:ulpr-cycles {fig=f8-ulpr-cycles width=0.95}
Các chu trình có 4, 6, 9 và 13 đỉnh, và ở bên phải là một vài thành phần liên thông của một siêu tích $G$ của các chu trình. Một mảnh nhỏ của một chu trình lớn trông như một mảnh của một đường đi. Trong $G$, mỗi thành phần liên thông là cả một đường đi không có đầu mút. Hình vẽ cho thấy bốn trong số $2^{\aleph_0}$ thành phần liên thông, và không cạnh nào nối hai thành phần trong số đó.
:::

Các đỉnh $0$ và $\lfloor n/2 \rfloor$ được nối bằng một đường đi trong mỗi $C_n$, nhưng độ dài của đường đi ấy không bị chặn. Một câu có thể đòi hỏi một đường đi có độ dài nhiều nhất 100, và không câu nào có thể đòi hỏi một đường đi có độ dài hữu hạn mà không nêu một cận.

::: check chk:ulpr-classes
1. Lớp mọi nhóm hữu hạn có đóng đối với quan hệ tương đương sơ cấp không? Lớp này có đóng đối với siêu tích không?
2. Lớp các trường đặc số 0 là tiên đề hóa được. Hãy dùng $\mathbb{K}$ để chỉ ra rằng không có một câu nào, cùng với các tiên đề của trường, làm thành hệ tiên đề cho lớp này.
3. Vì sao chứng minh của @thm:ulpr-elementary-class phải dùng một siêu lọc chứa mọi tập $X_\sigma$, mà không dùng một siêu lọc tùy ý trên $I$?
:::
