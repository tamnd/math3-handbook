---
title: Một phản ví dụ
source: content/S11-expressions-and-equations/04-same-expressions/02-one-counterexample.md
source_hash: "d59fad00"
translator: agent
reviewed_by: ""
---

Mia nói: “$(a + b)^2$ là $a^2 + b^2$. Bạn chỉ cần bình phương từng phần.” Bạn ấy có đúng không? Thử $a = 3$ và $b = 2$. Khi đó $(a + b)^2 = 5^2 = 25$, nhưng $a^2 + b^2 = 9 + 4 = 13$. @fig:sam-square-sum biểu diễn hai số này bằng các hình vuông ghép từ ô vuông nhỏ.

::: figure fig:sam-square-sum {fig=s11-sam-square-sum width=0.6}
(a) Hình vuông cạnh $3 + 2$ chứa 25 ô vuông nhỏ. (b) Hai hình vuông cạnh 3 và cạnh 2 chỉ chứa 13 ô. Hai hình chữ nhật màu xám ở (a) bị thiếu.
:::

Một cặp số là đủ. Mia khẳng định rằng hai biểu thức bằng nhau với mọi cặp số, và cặp $a = 3$, $b = 2$ bác bỏ khẳng định đó.

::: definition def:sam-counterexample (Phản ví dụ) {lean="none: a word for a way to disprove a claim, not a statement"}
Một khẳng định nói rằng một điều gì đó đúng với mọi số. Một **phản ví dụ** cho khẳng định đó là một số, hoặc một cách chọn số cho các chữ, mà với nó khẳng định sai.
:::

Để chỉ ra hai biểu thức không tương đương, bạn cần một phản ví dụ. Để chỉ ra chúng tương đương thì bao nhiêu ví dụ cũng không đủ: bạn cần một chứng minh. @fig:sam-counter-table kiểm tra khẳng định của Mia với năm cặp số.

::: figure fig:sam-counter-table {fig=s11-sam-counter-table width=0.65}
$(a + b)^2$ và $a^2 + b^2$ với năm cặp số. Các cột có khung cho giá trị bằng nhau, vì $a = 0$ hoặc $b = 0$. Mỗi cột tô đậm là một phản ví dụ.
:::

Bảng này chứa một lời cảnh báo. Nếu Mia chỉ thử những cặp có số 0, bạn ấy sẽ không tìm thấy phản ví dụ nào. Chọn số thử không khéo có thể che mất sự thật.

::: example ex:sam-counterexamples (Ba phản ví dụ)
Mỗi khẳng định sau đều sai. Ta đưa ra một phản ví dụ và kiểm tra nó.

1. Khẳng định: $2(x + 3) = 2x + 3$. Lấy $x = 0$. Vế trái bằng $2 \cdot 3 = 6$. Vế phải bằng $3$.
2. Khẳng định: $\frac{x}{2} + \frac{x}{3} = \frac{x}{5}$. Lấy $x = 6$. Vế trái bằng $3 + 2 = 5$. Vế phải bằng $\frac{6}{5}$.
3. Khẳng định: $-(x - 3) = -x - 3$. Lấy $x = 0$. Vế trái bằng $-(-3) = 3$. Vế phải bằng $-3$.
:::

::: example ex:sam-not-counter (Không phải phản ví dụ)
Khẳng định: $(2x)^2 = 4x^2$. Ben thử $x = 3$. Vế trái bằng $6^2 = 36$. Vế phải bằng $4 \cdot 9 = 36$. Hai giá trị bằng nhau, nên $x = 3$ không phải là phản ví dụ. Thật ra khẳng định này đúng, vì $(2x)^2 = 2x \cdot 2x = 4 \cdot x \cdot x$.
:::

## Cách tìm một phản ví dụ

Hai biểu thức có thể bằng nhau tại một số giá trị và khác nhau tại những giá trị khác. @fig:sam-test-numbers biểu diễn $2x$ và $x^2$. Chúng bằng nhau tại $0$ và tại $2$, nhưng chúng không tương đương.

::: figure fig:sam-test-numbers {fig=s11-sam-test-numbers width=0.55}
$2x$ và $x^2$ bằng nhau ở các cột có khung, tại $x = 0$ và $x = 2$. Cột $x = 1$ là một phản ví dụ.
:::

Hãy làm theo các bước sau.

1. Thử $x = 0$, $x = 1$ và $x = 2$. Các số này dễ tính.
2. Nếu các giá trị bằng nhau, hãy thử $x = 3$, một số âm và một phân số.
3. Khi các giá trị khác nhau, hãy tính lại cẩn thận cả hai vế.
4. Viết phản ví dụ kèm theo cả hai giá trị.

Nếu mọi lần thử đều cho giá trị bằng nhau, đừng vội kết luận “tương đương”. Hãy tìm một chứng minh, như trong @sec:proofs-with-letters.

::: pitfall pit:sam-square-sum (Bình phương của một tổng)
$(a + b)^2$ không phải là $a^2 + b^2$. Bình phương của một tổng còn chứa hai hình chữ nhật $ab$ của @fig:sam-square-sum. Trong @sec:proofs-with-letters, ta chứng minh rằng $(a + b)^2 = a^2 + 2ab + b^2$.
:::

::: pitfall pit:sam-check-counter (Kiểm tra phản ví dụ hai lần)
Leo kiểm tra khẳng định $(2x)^2 = 4x^2$ tại $x = 3$. Bạn ấy tính $4x^2$ thành $(4 \cdot 3)^2 = 144$ và nói rằng khẳng định sai. Lỗi của bạn ấy nằm ở thứ tự thực hiện phép tính: lũy thừa được tính trước, nên $4x^2 = 4 \cdot 9 = 36$. Một phản ví dụ sai còn tệ hơn không có phản ví dụ nào. Hãy tính lại từng vế, có dấu ngoặc, trước khi bạn nói “phản ví dụ”.
:::

::: check chk:sam-counter
1. Tìm một phản ví dụ cho khẳng định $3(x + 1) = 3x + 1$.
2. $x = 2$ có phải là phản ví dụ cho khẳng định $x^2 = 2x$ không? Còn $x = 5$ thì sao?
3. Tìm một phản ví dụ cho khẳng định $(a - b)^2 = a^2 - b^2$.
:::
