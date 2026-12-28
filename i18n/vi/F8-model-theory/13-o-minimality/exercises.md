---
title: "Bài tập"
source: content/F8-model-theory/13-o-minimality/exercises.md
source_hash: "b562ea36"
translator: agent
reviewed_by: ""
---

Nếu không nói gì khác, $\mathfrak{M}$ là một cấu trúc o-cực tiểu và “định nghĩa được” có nghĩa là định nghĩa được trong $\mathfrak{M}$ với tham số lấy từ $M$.

::: exercise exr:omin-square {level=1}
Tìm một phép phân tích của $\mathbb{R}^2$ thành các ô tương thích với hình vuông $[0, 1]^2$ và có càng ít ô càng tốt. Phép phân tích ấy có bao nhiêu ô, và bao nhiêu ô trong số đó là tập con của hình vuông? Tính $E([0, 1]^2)$ từ các ô này.
:::

::: exercise exr:omin-which {level=1}
Trong các cấu trúc $(\mathbb{Q}, <)$, $(\mathbb{Z}, <)$ và $(\mathbb{R}, <, \mathbb{Q})$, những cấu trúc nào là o-cực tiểu theo nghĩa của @def:omin-structure? Cấu trúc thứ ba có một tên cho tập con $\mathbb{Q}$.
:::

::: exercise exr:omin-segment {level=1}
Đặt $S = \{(x, x) \in \mathbb{R}^2 : 0 \leq x < 1\}$. Tính $\dim S$ và $E(S)$. Có song ánh định nghĩa được nào từ $S$ tới $S \cup \{(1, 1)\}$ trong trường sắp thứ tự $\mathbb{R}$ không?
:::

::: exercise exr:omin-two-cuts {level=1}
Tìm một hàm liên tục $f \colon \mathbb{R} \to \mathbb{R}$ định nghĩa được trong thứ tự thuần túy $(\mathbb{R}, <)$ sao cho với hàm này, @thm:omin-monotonicity cần đúng hai chỗ cắt.
:::

::: exercise exr:omin-subgroup {level=2}
Cho $\mathfrak{M}$ là một mở rộng ngôn ngữ o-cực tiểu của nhóm có thứ tự $(\mathbb{R}, +, <)$.

1. Không dùng @thm:omin-groups-fields, chỉ ra rằng một nhóm con định nghĩa được của $(\mathbb{R}, +)$ là $\{0\}$ hoặc $\mathbb{R}$.
2. Cho $f \colon \mathbb{R} \to \mathbb{R}$ là một hàm định nghĩa được thỏa mãn $f(x + y) = f(x) + f(y)$ với mọi $x, y$. Nếu phép nhân định nghĩa được trong $\mathfrak{M}$, chỉ ra rằng $f(x) = f(1) x$ với mọi $x$.
:::

::: exercise exr:omin-circle-bijection {level=2}
Tìm một song ánh từ $[0, 1)$ tới đường tròn đơn vị định nghĩa được trong trường sắp thứ tự $\mathbb{R}$. Bạn có thể tìm một song ánh liên tục không? Ánh xạ ngược của nó có liên tục không?
:::

::: exercise exr:omin-inverse {level=2}
Cho $f \colon (a, b) \to M$ là một hàm định nghĩa được và tăng ngặt.

1. Chỉ ra rằng hàm ngược $f^{-1}$ trên $f((a, b))$ là định nghĩa được và tăng ngặt.
2. Chỉ ra rằng $f((a, b))$ là một khoảng khi và chỉ khi $f$ liên tục.
:::

::: exercise exr:omin-isolated {level=2}
Cho $A \subseteq M$ là một tập định nghĩa được. Một điểm $a \in A$ được gọi là *cô lập* trong $A$ nếu có một khoảng $J$ thỏa mãn $J \cap A = \{a\}$. Chỉ ra rằng $A$ chỉ có hữu hạn điểm cô lập. Không dùng công thức viết $A$ thành một hợp.
:::

::: exercise exr:omin-closure {level=2}
Chỉ ra rằng bao đóng của một tập định nghĩa được $X \subseteq M^n$ là định nghĩa được. Bao đóng của một ô có phải là một ô không?
:::

::: exercise exr:omin-boundary {level=2}
Cho $X \subseteq M^2$ là một tập định nghĩa được. *Biên* của $X$ là tập các điểm của $M^2$ mà mỗi hộp quanh điểm ấy gặp cả $X$ lẫn $M^2 \setminus X$.

1. Chỉ ra rằng biên của $X$ có số chiều không quá $1$.
2. Nêu một tập mở trong $\mathbb{R}^2$ mà biên của nó có số chiều $0$.
:::

::: exercise exr:omin-two-lines {level=2}
Cho hai đường thẳng khác nhau trong $\mathbb{R}^2$ xác định bởi các phương trình có hệ số hữu tỉ. @alg:omin-plane-cells trả về bao nhiêu ô? Hãy xét mọi vị trí của hai đường thẳng.
:::

::: exercise exr:omin-rational-plane {level=2}
Chỉ ra rằng có đúng $2^{13}$ tập con của $\mathbb{Q}^2$ định nghĩa được trong $(\mathbb{Q}, <)$ mà không dùng tham số nào ngoài $0$. Gợi ý: chia mặt phẳng thành $13$ mảnh, và di chuyển các điểm của một mảnh bằng các tự đẳng cấu.
:::

::: exercise exr:omin-sine-integers {level=2}
Cho $\mathfrak{M}$ là một mở rộng ngôn ngữ của trường sắp thứ tự $\mathbb{R}$, không nhất thiết là o-cực tiểu, trong đó hàm sin trên toàn bộ $\mathbb{R}$ là định nghĩa được. Chỉ ra rằng $\mathbb{Z}$ và $\mathbb{Q}$ định nghĩa được trong $\mathfrak{M}$.
:::

::: exercise exr:omin-same-numbers {level=3}
Cho $\mathfrak{M}$ là một mở rộng ngôn ngữ o-cực tiểu của một trường đóng thực. Cho $X \subseteq M^n$ và $Y \subseteq M^k$ là các tập định nghĩa được thỏa mãn $\dim X = \dim Y = 1$ và $E(X) = E(Y)$. Chỉ ra rằng có một song ánh định nghĩa được $X \to Y$. Gợi ý: một khoảng là hợp của hai khoảng và một điểm.
:::

::: exercise exr:omin-real-power {level=3}
Đặt $g(x) = x^{\sqrt{2}}$ với $x > 0$.

1. Chỉ ra rằng $g$ định nghĩa được trong $\mathbb{R}_{\mathrm{exp}}$. Cấu trúc gồm $\mathbb{R}$ cùng với $+$, $\cdot$, $<$ và $g$ có là o-cực tiểu không?
2. Chỉ ra rằng $g$ không định nghĩa được trong trường sắp thứ tự $\mathbb{R}$. Gợi ý: một hàm nửa đại số thỏa mãn $P(x, g(x)) = 0$ trên một khoảng $(c, \infty)$ nào đó, với một đa thức $P \neq 0$.
3. @thm:omin-miller nói gì về cấu trúc trong phần 1? Chỉ riêng $g$ có cho biết trường hợp nào trong hai trường hợp xảy ra không?
:::

::: exercise exr:omin-circle-group {level=3}
Với $x, y \in G = [0, 1)$, đặt $x \oplus y$ là $x + y$ nếu $x + y < 1$, và là $x + y - 1$ nếu không.

1. Chỉ ra rằng $(G, \oplus)$ là một nhóm, định nghĩa được trong $(\mathbb{R}, +, <)$.
2. Chỉ ra rằng $\oplus$ không liên tục đối với tôpô thông thường trên $G$.
3. Chỉ ra rằng không phép toán nhóm nào trên tập $G$ liên tục đối với tôpô này. Gợi ý: bỏ đi một điểm của $G$.
4. Tìm một song ánh từ $G$ tới đường tròn đơn vị biến $\oplus$ thành một phép toán liên tục.
:::

::: exercise exr:omin-patterns {level=4}
Cho $Z \subseteq M^{m+1}$ là một tập định nghĩa được. Số *mẫu hình* của họ này trên một tập hữu hạn $F \subseteq M$ là số các tập khác nhau $F \cap Z_x$ với $x \in M^m$. Ta chỉ ra rằng số này không vượt quá một đa thức theo $\lvert F \rvert$.

1. Gọi $p_1 < \dots < p_n$ là các phần tử của $F$. Một khối là một tập khác rỗng $\{p_i, p_{i+1}, \dots, p_j\}$. Chỉ ra rằng có $k$, chỉ phụ thuộc vào $Z$, sao cho mỗi $F \cap Z_x$ là hợp của nhiều nhất $k$ khối.
2. Chỉ ra rằng có đúng $\binom{n+1}{2j}$ tập con của $F$ là hợp của $j$ khối và không là hợp của ít khối hơn.
3. Kết luận rằng có nhiều nhất $2 (n+1)^{2k}$ mẫu hình trên $F$.
4. Bây giờ đặt $S_a = \{x \in \mathbb{R} : \sin(ax) > 0\}$ với $a \in \mathbb{R}$. Chỉ ra rằng họ này có đủ $2^n$ mẫu hình trên tập các điểm $10^{-1}, \dots, 10^{-n}$. Gợi ý: $a = \pi (1 + \sum_i \varepsilon_i 10^i)$ với $\varepsilon_i \in \{0, 1\}$.
5. Do đó, những cấu trúc nào không o-cực tiểu?
:::

::: exercise exr:omin-two-circles {level=2 compute=true}
Hai đường tròn có bán kính $1$, và khoảng cách giữa hai tâm là $d > 0$. Dùng gói `cad` để đếm các ô ứng với các tâm $(0, 0)$ và $(d, 0)$, với $d = 1$, $2$ và $3$. Sau đó tìm số ô bằng tay với mỗi $d > 0$.
:::

## Cùng trao đổi

- Một người bạn của bạn nói: “O-cực tiểu có nghĩa là có ít tập định nghĩa được.” Câu này đúng theo nghĩa nào, và @thm:omin-wilkie cho ta điều gì để phản bác câu ấy?
- *Giảng lại.* Lấy đường tròn và giải thích cho một người bạn vì sao có các số $1, 3, 5, 3, 1$, và vì sao hình tròn đóng có đặc trưng Euler $1$ với mọi cách chọn các chỗ cắt.
- Dự án: Dùng gói `cad` cho một đường cong do bạn chọn có hệ số hữu tỉ, chẳng hạn $y^2 = x^3 + x^2$ hoặc $x^4 + y^4 = 1$. Vẽ các ô, và kiểm tra đặc trưng Euler của đường cong bằng một phép phân tích thứ hai.
