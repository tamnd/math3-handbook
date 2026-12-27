---
title: "Cái bóng của một tập"
source: content/F8-model-theory/04-quantifier-elimination/01-qelm-opening.md
source_hash: "b34c5237"
translator: agent
reviewed_by: ""
---

Câu hỏi về $x^2 + bx + c = 0$ có nghĩa trong mỗi trường. Công thức vẫn như cũ, nhưng cái bóng thay đổi. Mục này tính cái bóng trên ba trường, và trên các số hữu tỉ ta gặp một tập mà không phép khử nào mô tả được.

## Một lượng từ là một phép chiếu

Cho $\varphi(x, y)$ là một công thức, trong đó $x$ là một biến và $y$ là một bộ $n$ biến. Công thức này định nghĩa tập $\varphi(\mathfrak{M}) \subseteq M^{1 + n}$. Công thức $\exists x \, \varphi(x, y)$ định nghĩa tập mọi $b \in M^n$ sao cho $(a, b) \in \varphi(\mathfrak{M})$ với một $a \in M$ nào đó. Đây là ảnh của $\varphi(\mathfrak{M})$ qua phép chiếu bỏ đi tọa độ thứ nhất. Ta gọi ảnh này là *cái bóng* của $\varphi(\mathfrak{M})$.

Các bước khác trong việc xây dựng một công thức không cần phép chiếu nào. Các ký hiệu $\neg$, $\wedge$ và $\vee$ ứng với phần bù, giao và hợp. Vậy một công thức không có lượng từ định nghĩa một tập được dựng bằng ba phép toán này từ các tập của những công thức nguyên tử. Khử lượng từ $\exists x$ có nghĩa là mô tả một cái bóng theo cách này.

## Ba trường

::: example ex:qelm-three-fields (Các phương trình bậc hai có nghiệm)
Đặt $S = \{(b, c) : x^2 + bx + c = 0 \text{ có nghiệm } x\}$, trên một trường trong đó $2 \neq 0$. Ta có
$$ 4 (x^2 + bx + c) = (2x + b)^2 - (b^2 - 4c) . $$
Vậy phương trình có nghiệm khi và chỉ khi $b^2 - 4c$ là số chính phương trong trường: từ $d^2 = b^2 - 4c$ ta được nghiệm $x = (d - b) / 2$.

1. Trong $\mathbb{C}$, mỗi số là một số chính phương, nên $S$ là cả mặt phẳng. Công thức không có lượng từ là $b = b$.
2. Trong $\mathbb{R}$, các số chính phương là các số $\geq 0$, nên $S$ là tập $b^2 \geq 4c$. Công thức này dùng thứ tự. Công thức $\exists x \, (x^2 + bx + c = 0)$ thì không dùng thứ tự.
3. Trong $\mathbb{Q}$, số $b^2 - 4c$ phải là bình phương của một số hữu tỉ. Điểm $(1, -1)$ thỏa mãn $b^2 \geq 4c$, nhưng không thuộc $S$, vì $\sqrt{5}$ không phải là số hữu tỉ.
:::

@fig:qelm-three-fields cho thấy ba câu trả lời trên cùng một tập điểm.

::: figure fig:qelm-three-fields {fig=f8-qelm-three-fields width=0.98}
Các điểm $(b, c)$ với các số nguyên $\lvert b \rvert, \lvert c \rvert \leq 4$. Một điểm đặc có nghĩa là $x^2 + bx + c = 0$ có nghiệm trong trường. Đường cong là $b^2 = 4c$. Hình vẽ bỏ qua các điểm có tọa độ không nguyên. Trên $\mathbb{Q}$, ở gần mỗi điểm nằm dưới đường cong đều có cả hai loại điểm.
:::

Trên $\mathbb{R}$ và $\mathbb{C}$, ta đã khử được lượng từ khỏi một công thức. Chương 5 và 6 chứng minh rằng ta làm được như vậy với mọi công thức. Trên $\mathbb{Q}$, ngay với công thức này ta đã không làm được.

::: proposition prop:qelm-rational-squares (Không khử được trên các số hữu tỉ)
Trong trường có thứ tự $(\mathbb{Q}, +, -, \cdot, 0, 1, <)$, không công thức không có lượng từ nào, kể cả khi có tham số, định nghĩa được tập $S$ các cặp $(b, c)$ sao cho $x^2 + bx + c = 0$ có nghiệm.
:::

::: proof
Giả sử $\theta(b, c)$ định nghĩa $S$. Khi đó $\theta(0, c)$ định nghĩa tập $S_0$ các số $c$ sao cho $-c$ là bình phương của một số hữu tỉ. Một công thức nguyên tử theo một biến $c$, có tham số, tương đương với $p(c) = 0$ hoặc với $p(c) > 0$, trong đó $p$ là một đa thức có hệ số hữu tỉ. Nếu $p$ khác $0$, đa thức này có hữu hạn nghiệm thực, và giữa hai nghiệm kề nhau, dấu của $p$ không đổi, theo định lý giá trị trung gian trong $\mathbb{R}$ (@thm:intermediate-value). Lấy các nghiệm của mọi đa thức khác $0$ xuất hiện trong $\theta(0, c)$. Cho $u$ là một số nhỏ hơn mọi nghiệm ấy. Khi đó chân trị của $\theta(0, c)$ là như nhau với mọi số hữu tỉ $c < u$. Nhưng điều này sai với $S_0$. Chọn một số nguyên $n \geq 1$ thỏa mãn $-n^2 < u$. Khi đó $-n^2 \in S_0$, và $-2n^2 \notin S_0$, vì $\sqrt{2}$ không phải là số hữu tỉ.
:::

Chứng minh này cho thấy một quy luật. Một công thức không có lượng từ theo một biến chỉ định nghĩa được những tập đơn giản. Vậy một lý thuyết có tính chất khử lượng từ chỉ khi mọi tập định nghĩa được của lý thuyết ấy đều đơn giản theo cùng nghĩa đó. Và nếu lý thuyết có tính chất khử lượng từ, thì ta biết các tập định nghĩa được.

## Điều gì phụ thuộc vào ngôn ngữ

Trong trường $\mathbb{R}$ không có ký hiệu cho thứ tự, tập $S$ vẫn định nghĩa được, nhưng ta không có công thức $b^2 \geq 4c$. Lại đặt $b = 0$. Không có thứ tự, một công thức nguyên tử theo $c$ nói rằng $p(c) = 0$, nên công thức này định nghĩa một tập hữu hạn hoặc toàn bộ $\mathbb{R}$. Khi đó một công thức không có lượng từ định nghĩa một tập hữu hạn hoặc phần bù của một tập hữu hạn. Tập các $c$ mà $-c$ là số chính phương là nửa đường thẳng $c \leq 0$, và tập này không thuộc loại nào trong hai loại ấy. Vậy ta không khử được lượng từ khỏi công thức này trong trường $\mathbb{R}$, nhưng khử được trong trường có thứ tự. Hai cấu trúc có cùng các tập định nghĩa được, vì $u \leq v$ đúng khi và chỉ khi $v - u$ là số chính phương (@ex:dfn-reals). Khử lượng từ là một tính chất của ngôn ngữ cũng như của các tập.

::: check chk:qelm-opening

1. Trên $\mathbb{R}$, tìm cái bóng của tập $xy = 1$ trên trục của $y$, và cái bóng của $x^2 + y^2 = 1$. Viết cả hai mà không dùng lượng từ.
2. Với những số nguyên $c$ nào thỏa mãn $\lvert c \rvert \leq 10$ thì phương trình $x^2 + 3x + c = 0$ có nghiệm hữu tỉ?
3. Trên trường có hai phần tử, với những $(b, c)$ nào thì phương trình $x^2 + bx + c = 0$ có nghiệm? Vì sao công thức của @ex:qelm-three-fields không giúp được gì?
:::
