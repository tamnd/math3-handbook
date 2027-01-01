---
title: "Bài tập"
source: content/G25-incidence-geometry-and-buildings/05-finite-planes/exercises.md
source_hash: "d44bfcee"
translator: agent
reviewed_by: ""
---

::: exercise exr:fnpl-det-three {level=1}
Dùng @prop:fnpl-matrix để tính $|\det A|$ với ma trận liên thuộc $A$ của mặt phẳng cấp $3$ và của mặt phẳng cấp $4$. Những số nguyên tố nào chia hết mỗi số đó?
:::

::: exercise exr:fnpl-excluded-sixty {level=1}
1. Liệt kê các cấp $n \le 60$ mà @thm:fnpl-bruck-ryser loại trừ.
2. Liệt kê các cấp $n \le 60$ không phải là lũy thừa của số nguyên tố và không bị định lý loại trừ. Với cấp nào trong số đó thì chương này cho câu trả lời?
:::

::: exercise exr:fnpl-four-squares {level=1}
1. Viết $7$, $23$ và $2026$ thành tổng của bốn bình phương của các số nguyên.
2. Chứng minh rằng $7$ và $23$ không phải là tổng của ba bình phương. Dùng các bình phương modulo $8$.
:::

::: exercise exr:fnpl-difference-31 {level=1}
Cho $D = \{1, 5, 11, 24, 25, 27\}$ trong $\mathbb{Z}/31$.

1. Chứng minh rằng $D$ là một tập hiệu phẳng. Cấp của tập này là bao nhiêu?
2. Tính $5 D$, và tìm $s$ với $5 D = D + s$, như trong @thm:fnpl-multiplier.
:::

::: exercise exr:fnpl-nucleus-four {level=1}
Lấy cônic $C_0 = \{ [x : y : z] : y^2 = x z \}$ trong $\mathbf{P}^2(\mathbb{F}_4)$, trong đó $\mathbb{F}_4 = \{0, 1, \omega, \omega^2\}$ với $\omega^2 = \omega + 1$.

1. Liệt kê năm điểm của cônic này.
2. Tìm tiếp tuyến tại mỗi điểm bằng @eq:fnpl-conic-tangent, và tìm hạch.
3. Siêu oval nào chứa $C_0$?
:::

::: exercise exr:fnpl-frobenius-fixed {level=2}
Cho $\phi$ là ánh xạ $[x_1 : x_2 : x_3] \mapsto [x_1^2 : x_2^2 : x_3^2]$ của $\mathbf{P}^2(\mathbb{F}_4)$.

1. Chứng minh rằng $\phi$ là một phép cộng tuyến.
2. Tìm các điểm bất động và các đường thẳng được cố định bởi $\phi$, và so sánh các số đếm với @cor:fnpl-orbits.
3. Chứng minh rằng các điểm bất động và các đường thẳng được cố định tạo thành một mặt phẳng con cấp $2$.
:::

::: exercise exr:fnpl-cyclic-six {level=2}
Giả sử có một tập hiệu phẳng $D$ cấp $6$ modulo $43$.

1. Tính bằng tay cấp của $2$ modulo $43$. Gợi ý: tính $2^7$.
2. Tìm kích thước của các quỹ đạo của $i \mapsto 2 i$ trên $\mathbb{Z}/43$.
3. Dùng @thm:fnpl-multiplier để chứng minh rằng $D$ không tồn tại.
:::

::: exercise exr:fnpl-rank-coprime {level=2}
Cho $\Pi$ là một mặt phẳng xạ ảnh cấp $n$ với ma trận liên thuộc $A$, và đặt $v = n^2 + n + 1$. Cho $p$ là một số nguyên tố.

1. Nếu $p$ không chia hết $n (n + 1)$, chứng minh rằng hạng của $A$ trên $\mathbb{F}_p$ là $v$.
2. Nếu $p$ chia hết $n + 1$, chứng minh rằng hạng của $A$ trên $\mathbb{F}_p$ là $v - 1 = n (n + 1)$.
3. Dùng phần 2 để tìm hạng của ma trận của $\mathbf{P}^2(\mathbb{F}_2)$ trên $\mathbb{F}_3$, và hạng của ma trận của $\mathbf{P}^2(\mathbb{F}_3)$ trên $\mathbb{F}_2$.
:::

::: exercise exr:fnpl-conic-seven {level=2}
Trong $\mathbf{P}^2(\mathbb{F}_7)$, lấy năm điểm
$$ [1 : 0 : 0], \quad [0 : 1 : 0], \quad [0 : 0 : 1], \quad [1 : 1 : 1], \quad [1 : 2 : 3] . $$

1. Chứng minh rằng không có ba điểm nào trong số đó cùng nằm trên một đường thẳng.
2. Tìm cônic đi qua năm điểm đó. Viết phương trình của cônic dưới dạng $a x^2 + b y^2 + c z^2 + d x y + e x z + f y z = 0$.
3. Liệt kê mọi điểm của cônic này.
:::

::: exercise exr:fnpl-polarity-odd {level=2}
Cho $\pi$ là một phép đối cực của một mặt phẳng cấp $n$. Một đường thẳng $L$ là tuyệt đối nếu $\pi(L) \in L$.

1. Chứng minh rằng một đường thẳng tuyệt đối chứa đúng một điểm tuyệt đối.
2. Cho $L$ là một đường thẳng không tuyệt đối. Với một điểm $X \in L$, đặt $f(X) = L \cap \pi(X)$. Chứng minh rằng $f$ là một ánh xạ từ $L$ vào $L$ với $f(f(X)) = X$, và các điểm bất động của $f$ là các điểm tuyệt đối trên $L$.
3. Bây giờ cho $n$ lẻ, và giả sử $\pi$ có đúng $n + 1$ điểm tuyệt đối. Chứng minh rằng các điểm này tạo thành một oval.
:::

::: exercise exr:fnpl-polarity-even {level=2}
Cho $\pi$ là một phép đối cực của một mặt phẳng cấp $n$, trong đó $n$ chẵn, và giả sử $\pi$ có đúng $n + 1$ điểm tuyệt đối. Dùng phần 1 và phần 2 của @exr:fnpl-polarity-odd.

1. Chứng minh rằng mỗi đường thẳng chứa ít nhất một điểm tuyệt đối.
2. Cho $a_i$ là số đường thẳng có đúng $i$ điểm tuyệt đối. Tính $\sum_i a_i$, $\sum_i i a_i$ và $\sum_i i (i - 1) a_i$.
3. Chứng minh rằng các điểm tuyệt đối tạo thành một đường thẳng. Gợi ý: tính $\sum_i (i - 1)(n + 1 - i) a_i$.
:::

::: exercise exr:fnpl-ovals-five {level=2 compute=true}
1. Chứng minh rằng mỗi tập gồm năm điểm của $\mathbf{P}^2(\mathbb{F}_5)$ không có ba điểm nào cùng nằm trên một đường thẳng nằm trên đúng một cônic. Đếm các tập năm điểm này, và tìm số cônic.
2. Đếm các oval của $\mathbf{P}^2(\mathbb{F}_5)$ bằng chương trình, và so sánh. @thm:fnpl-segre nói gì về hai số này?
:::

::: exercise exr:fnpl-lean-six {level=2 lean=true}
Chứng minh của @ex:fnpl-br-six cần sự kiện $6$ không phải là tổng hai bình phương của các số hữu tỉ. Hãy chứng minh điều này trong Lean. Trước hết chứng minh rằng $x^2 + y^2 = 6 z^2$ trong các số nguyên buộc $z = 0$. Nếu $3$ chia hết $x^2 + y^2$, thì $3$ chia hết $x$ và $y$, và khi đó $3$ chia hết $z$. Vậy bạn có thể dùng quy nạp theo $|z|$.

```lean
import Mathlib

theorem six_sq (x y z : ℤ) (h : x ^ 2 + y ^ 2 = 6 * z ^ 2) : z = 0 := by
  sorry

theorem six_not_sum_two_sq (a b : ℚ) : a ^ 2 + b ^ 2 ≠ 6 := by
  sorry
```

Với định lý thứ hai, viết $a$ và $b$ với các mẫu số `a.den` và `b.den`. Bổ đề `Rat.num_div_den` nói rằng `a.num / a.den` bằng $a$.
:::

::: exercise exr:fnpl-blocking {level=3}
Một tập chặn của một mặt phẳng xạ ảnh cấp $n$ là một tập $B$ gồm các điểm cắt mọi đường thẳng. Cho $B$ là một tập chặn không chứa đường thẳng nào, và giả sử $|B| = n + k$.

1. Chứng minh rằng mỗi đường thẳng cắt $B$ tại nhiều nhất $k$ điểm.
2. Chứng minh rằng $k \ge 1 + \sqrt{n}$, nên $|B| \ge n + \sqrt{n} + 1$.
3. Cho $n = q^2$. Chứng minh rằng các điểm của một mặt phẳng con $\mathbf{P}^2(\mathbb{F}_q)$ của $\mathbf{P}^2(\mathbb{F}_{q^2})$ tạo thành một tập chặn có $n + \sqrt{n} + 1$ điểm và không chứa đường thẳng nào.
:::

::: exercise exr:fnpl-unital {level=3}
Cho $q = s^2$, và cho $\pi$ là phép đối cực của $\mathbf{P}^2(\mathbb{F}_q)$ biến điểm $[x]$ thành đường thẳng có tọa độ $(x_1^s, x_2^s, x_3^s)$, như trong @ex:fnpl-absolute-counts.

1. Chứng minh rằng $[x]$ là tuyệt đối khi và chỉ khi $x_1^{s + 1} + x_2^{s + 1} + x_3^{s + 1} = 0$.
2. Chứng minh rằng $N(t) = t^{s + 1}$ biến $\mathbb{F}_q$ vào $\mathbb{F}_s$, và mỗi $c \ne 0$ trong $\mathbb{F}_s$ bằng $N(t)$ với đúng $s + 1$ phần tử $t$.
3. Chứng minh rằng $\pi$ có đúng $s^3 + 1$ điểm tuyệt đối.
:::

::: exercise exr:fnpl-cyclic-twelve {level=3 compute=true}
Chứng minh rằng không có mặt phẳng cyclic nào cấp $12$, $14$ hoặc $15$. Với mỗi cấp $n$ và mỗi số nguyên tố $p$ chia hết $n$, tính kích thước của các quỹ đạo của $i \mapsto p i$ trên $\mathbb{Z}/(n^2 + n + 1)$, bằng tay hoặc bằng chương trình. @thm:fnpl-bruck-ryser đã loại trừ những cấp nào trong số này?
:::

::: exercise exr:fnpl-order-three {level=3}
Cho $\Pi$ là một mặt phẳng xạ ảnh cấp $3$.

1. Đếm các bộ bốn có thứ tự $(A, B, C, D)$ gồm các điểm của $\Pi$ không có ba điểm nào cùng nằm trên một đường thẳng.
2. Dùng chứng minh của @thm:fnpl-small để chứng minh rằng với hai bộ bốn như vậy, có đúng một phép cộng tuyến biến bộ thứ nhất thành bộ thứ hai.
3. Tìm cấp của nhóm các phép cộng tuyến của $\Pi$, và so sánh cấp này với cấp của $\mathrm{PGL}_3(\mathbb{F}_3)$.
:::

## Cùng trao đổi

- Định lý của Bruck và Ryser chỉ dùng phương trình ma trận $A^{\mathsf T} A = n I + J$. Định lý này bỏ qua tính chất nào của một mặt phẳng? Hãy tìm một tính chất của các mặt phẳng mà phương trình này không thấy được.
- Cuộc tìm kiếm mặt phẳng cấp $10$ kết thúc bằng một chứng minh bằng máy tính, và về sau bằng các chứng chỉ mà một chương trình khác có thể kiểm tra. Điều gì sẽ làm bạn tin một chứng minh như vậy? Hãy so sánh với một chứng minh trên giấy dài $200$ trang.
- Với $q$ lẻ, mỗi oval của $\mathbf{P}^2(\mathbb{F}_q)$ là một cônic, nhưng từ $q = 8$ trở đi có các oval khác (@prop:fnpl-pointed-conic). Một mặt phẳng không phải là $\mathbf{P}^2(\mathbb{F}_q)$ không có cônic. Với một mặt phẳng như vậy, khái niệm nào tốt hơn, và tại sao?
- *Dạy lại cho người khác.* Vẽ đường tròn của @fig:fnpl-singer với tập $\{0, 1, 3, 9\}$ trên giấy trong suốt. Xoay đường tròn này từng bước một trên một bản sao thứ hai, và để người nghe đếm các điểm chung ở mỗi bước.
- Dự án: Viết một chương trình tìm một mặt phẳng xạ ảnh cấp $6$ theo từng đường thẳng, bằng một phép tìm kiếm quay lui khi một đường thẳng thất bại. Đếm các mặt phẳng bộ phận ở mỗi độ sâu, và so sánh công sức này với công sức cho cấp $5$.
