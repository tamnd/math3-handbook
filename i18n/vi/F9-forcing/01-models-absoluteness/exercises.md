---
title: "Bài tập"
source: content/F9-forcing/01-models-absoluteness/exercises.md
source_hash: "f87c192f"
translator: agent
reviewed_by: ""
---

::: exercise exr:absm-union {level=1}
1. Tính $\bigcup A$ với $A = V_3$, và chỉ ra rằng tiên đề hợp đúng trong $V_4$.
2. Chỉ ra rằng tiên đề này sai trong tập bắc cầu $\{0, 1, \{1\}, \{1, \{1\}\}\}$.
:::

::: exercise exr:absm-code {level=1}
Tìm mã của $\{0, \{1\}\}$. Tập nào có mã 20? Trong hai tập này có tập nào bắc cầu không?
:::

::: exercise exr:absm-natural {level=1}
Viết “$x$ là một số tự nhiên” dưới dạng một công thức $\Delta_0$. Sau đó tìm phần nào trong công thức của bạn là sai với $x = \{1\}$.
:::

::: exercise exr:absm-pairing-infinity {level=1}
Tìm một tập bắc cầu trong đó tiên đề cặp đúng và tiên đề vô hạn sai. Một tập như vậy có thể hữu hạn không?
:::

::: exercise exr:absm-onto {level=2}
Viết “$f$ là một hàm từ $a$ lên $b$” dưới dạng một công thức $\Delta_0$. Tìm một tập $M'$ không bắc cầu, có các phần tử $f, a, b$, sao cho công thức này đúng trong $\mathbf{V}$ và sai trong $M'$.
:::

::: exercise exr:absm-countable {level=2}
Cho $M \subseteq N$ là các mô hình bắc cầu của ZFC.

1. Cho $x \in M$ đếm được trong $M$. Chỉ ra rằng $x$ đếm được trong $N$.
2. Chỉ ra rằng chiều ngược lại có thể sai, với một $M$ đếm được và $N = \mathbf{V}$. Dùng một số thứ tự làm $x$.
3. Khái niệm “$x$ không đếm được” đi theo chiều nào?
:::

::: exercise exr:absm-h-omega {level=2}
Chứng minh rằng $H(\omega) = V_\omega$. Tiên đề nào của ZFC sai trong tập này?
:::

::: exercise exr:absm-h-omega-one {level=2}
Chứng minh rằng $|H(\omega_1)| = 2^{\aleph_0}$. Với cận trên, lấy một hàm $f$ từ $\omega$ lên $\{x\} \cup \operatorname{TC}(x)$ với $f(0) = x$, và mã hóa $x \in H(\omega_1)$ bằng quan hệ $\{(m, n) : f(m) \in f(n)\}$ trên $\omega$.
:::

::: exercise exr:absm-v-omega-one {level=2}
Chỉ ra rằng tiên đề thay thế sai trong $V_{\omega_1}$. Dùng tập mọi thứ tự tốt trên $\omega$.
:::

::: exercise exr:absm-intersection {level=2}
Cho $M$ và $N$ là các tập bắc cầu trong đó tiên đề cặp đúng.

1. Giả sử $\{a, b\} \in M$ với mọi $a, b \in M$, và giả sử $N$ cũng có tính chất này. Chỉ ra rằng tiên đề cặp đúng trong $M \cap N$.
2. Đặt $N_0 = \{0, 1, \{1\}\}$, $N_{n+1} = N_n \cup \{N_n\}$ và $N = \bigcup_n N_n$. Chỉ ra rằng tiên đề cặp đúng trong $\omega$ và trong $N$, và sai trong $\omega \cap N$.
:::

::: exercise exr:absm-cofinality {level=2}
Cho $M \subseteq N$ là các mô hình bắc cầu của ZFC, và cho $\lambda \in M$ là một số thứ tự giới hạn.

1. Chỉ ra rằng $\operatorname{cf}^N(\lambda) \le \operatorname{cf}^M(\lambda)$. Vậy “$\lambda$ là một bản số chính quy” đi xuống từ $N$ đến $M$.
2. Cho một ví dụ trong đó hai độ đồng cuối này khác nhau.
:::

::: exercise exr:absm-height {level=2}
Cho $M$ là một tập bắc cầu, và cho $\alpha$ là số thứ tự nhỏ nhất không thuộc $M$.

1. Chỉ ra rằng $\alpha = M \cap \mathbf{Ord}$. Tìm $\alpha$ với $M = V_{\omega + \omega}$ và với $M = H(\omega_1)$.
2. Giả sử mọi tiên đề của ZF, trừ tiên đề tập lũy thừa, đều đúng trong $M$. Chỉ ra rằng $\alpha$ đóng đối với tổng, tích và lũy thừa của các số thứ tự. Số $\alpha$ có thể là $\omega^\omega$ không?
:::

::: exercise exr:absm-compute {level=2 compute=true}
Một tập con bắc cầu khác rỗng của $V_4$ có không quá 6 phần tử là một mô hình nhỏ. Liệt kê các tập này bằng một chương trình, hoặc dùng gói `examples/F9/models`. Có bao nhiêu tập với mỗi lực lượng? Mỗi tiên đề đúng trong bao nhiêu tập? Những tập nào trong số đó thỏa nhiều tiên đề nhất?
:::

::: exercise exr:absm-lean {level=2 lean=true}
Mathlib định nghĩa cặp có thứ tự bằng `ZFSet.pair x y = {{x}, {x, y}}`. Các bổ đề `ZFSet.rank_singleton` và `ZFSet.rank_pair` cho hạng của $\{x\}$ và của $\{x, y\}$. Chứng minh trong Lean rằng hạng của `ZFSet.pair x y` là $\max(\operatorname{rank}(x), \operatorname{rank}(y)) + 2$.
:::

::: exercise exr:absm-wrong-numbers {level=3}
Cho $\Lambda$ là một danh sách hữu hạn các định lý của ZF chứa các tiên đề ngoại diên và vô hạn, và đủ dài. Cho $(M, E)$ là một tập với một quan hệ trong đó $\Lambda$ đúng. Ta viết $\omega^M$ cho phần tử mà $(M, E)$ coi là $\omega$. Xét các phần tử $n$ của $M$ với $n \mathrel{E} \omega^M$, cùng với quan hệ $E$. Mô hình này có các số tự nhiên sai nếu các phần tử đó không đẳng cấu với $\omega$.

1. Chỉ ra rằng một mô hình với quan hệ $E$ bị chặn dưới tốt không có các số tự nhiên sai.
2. Dùng định lý compact để chỉ ra rằng $\Lambda$ có một mô hình với các số tự nhiên sai.
:::

::: exercise exr:absm-inaccessible-ctm {level=3}
Chỉ ra rằng nếu có một bản số không đạt tới được thì có một tập bắc cầu đếm được trong đó mọi tiên đề của ZFC đúng. Chứng minh cần ở đâu việc đây là một câu duy nhất về một tập?
:::

::: exercise exr:absm-least-model {level=3}
Giả sử có một $V_\alpha$ nào đó là mô hình của ZFC, và cho $\alpha$ là số thứ tự nhỏ nhất như vậy. Chứng minh rằng $\operatorname{cf}(\alpha) = \omega$. Nếu độ đồng cuối lớn hơn, hãy dựng các số thứ tự $\beta_0 < \beta_1 < \cdots$ nhỏ hơn $\alpha$ sao cho $V_\beta \preccurlyeq V_\alpha$ với cận trên nhỏ nhất $\beta$ của chúng.
:::

::: exercise exr:absm-quine-atom {level=4 source=rieger1957}
Ta làm việc trong ZF và dựng một thế giới có một tập $x = \{x\}$. Cho $F$ là hàm lớp đổi chỗ $0$ với $1$ và cố định mọi tập khác. Định nghĩa một quan hệ mới bằng $x \mathrel{E} y \iff x \in F(y)$. Với một công thức $\varphi$, đặt $\varphi^E$ là $\varphi$ với $E$ thay cho $\in$.

1. Chỉ ra rằng $0$ là tập $x$ duy nhất với $x \mathrel{E} 0$. Tập nào là tập rỗng trong thế giới mới?
2. Chỉ ra rằng với mỗi tập $s$, có đúng một $y$ sao cho $x \mathrel{E} y \iff x \in s$ với mọi $x$. Suy ra rằng tiên đề ngoại diên đúng với $E$.
3. Chứng minh $\sigma^E$ với các tiên đề cặp, hợp, tập lũy thừa, tách và thay thế.
4. Chứng minh $\sigma^E$ với tiên đề vô hạn. Nếu tiên đề chọn đúng, chứng minh nó cho $E$ ở dạng cho các họ rời nhau.
5. Suy ra rằng nếu ZF phi mâu thuẫn thì ZF không có tiên đề chính quy là phi mâu thuẫn với câu $\exists x\, (x = \{x\})$.
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao một tập đếm được có thể nói rằng đường thẳng thực không đếm được. Tập đó thiếu hàm nào?
- Trong toán học hằng ngày của bạn, những khái niệm nào là tuyệt đối, và những khái niệm nào không? Hãy phân loại mười khái niệm.
- *Dạy lại.* Dùng $V_4$ để chỉ ra vì sao tiên đề ngoại diên đúng trong một tập bắc cầu, và vì sao tiên đề cặp sai.
- Dự án: Vẽ các tập bắc cầu có không quá 4 phần tử, và đánh dấu những tiên đề nào đúng trong mỗi tập.
