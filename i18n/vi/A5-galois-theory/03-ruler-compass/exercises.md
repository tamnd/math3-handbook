---
title: Bài tập
source: content/A5-galois-theory/03-ruler-compass/exercises.md
source_hash: "465e4a34"
translator: agent
reviewed_by: ""
---

::: exercise exr:rcc-sqrt-2-sqrt-3 {level=1}
Chứng minh rằng $\sqrt{2 + \sqrt 3} = \frac{\sqrt 6 + \sqrt 2}{2}$. Mô tả một phép dựng một đoạn thẳng có độ dài $\sqrt{2 + \sqrt 3}$ từ một đoạn thẳng đơn vị, và cho một tháp mở rộng bậc hai chứa nó.
:::

::: exercise exr:rcc-which-polygons {level=1}
Trong các $n$-giác đều với $n = 6, 9, 10, 15$ và $18$, những đa giác nào dựng được? Với mỗi đa giác dựng được, hãy nói cách nhận được nó từ tam giác đều và ngũ giác đều.
:::

::: exercise exr:rcc-cos-22 {level=1}
Chứng minh rằng $\cos 22.5^\circ = \frac12\sqrt{2 + \sqrt 2}$, và góc $22.5^\circ$ dựng được. Bậc của $\cos 22.5^\circ$ trên $\mathbb{Q}$ là bao nhiêu?
:::

::: exercise exr:rcc-golden {level=1}
Đường chéo của một ngũ giác đều cạnh 1 là tỉ số vàng $\phi = \frac{1 + \sqrt 5}{2}$. Chứng minh rằng $\phi = 1 + 2\cos 72^\circ$ và $\phi^2 = \phi + 1$. Cho tháp mở rộng bậc hai có độ dài 1 chứa $\phi$.
:::

::: exercise exr:rcc-first-step {level=1}
Bắt đầu từ các điểm 0 và 1. Vẽ đường thẳng qua hai điểm đó, đường tròn tâm 0 đi qua 1, và đường tròn tâm 1 đi qua 0. Tìm mọi điểm mà hai trong ba đường này cắt nhau, và chứng minh rằng chúng nằm trên $\mathbb{Q}(\sqrt 3)$. @prop:rcc-new-point-degree dự đoán trường nào?
:::

::: exercise exr:rcc-trisect-some {level=2}
Chứng minh rằng các góc $90^\circ$, $45^\circ$ và $3\theta$, với mọi góc dựng được $\theta$, chia ba được. Sau đó dùng @eq:rcc-triple để chứng minh rằng góc $\varphi$ với $\cos\varphi = \frac{11}{16}$ chia ba được. (Gợi ý: tìm một nghiệm $c = \frac{a}{4}$ của $4c^3 - 3c = \frac{11}{16}$ với $a$ nguyên.)
:::

::: exercise exr:rcc-nine-gon {level=2}
Chứng minh rằng $2\cos 40^\circ$ là một nghiệm của $x^3 - 3x + 1$, đa thức bậc ba này bất khả quy trên $\mathbb{Q}$, và kết luận rằng cửu giác đều không dựng được. Kiểm tra câu trả lời của bạn với @lem:rcc-prime-power.
:::

::: exercise exr:rcc-fourth-root {level=2}
Chứng minh rằng $\sqrt[4]{2}$ dựng được còn $\sqrt[3]{2}$ thì không. $\sqrt[4]{2} + \sqrt[3]{2}$ có dựng được không? $\sqrt[3]{2}\cdot\sqrt[3]{4}$ thì sao?
:::

::: exercise exr:rcc-cos-2pi-9 {level=2}
Tìm bậc của $\cos(2\pi/9)$ trên $\mathbb{Q}$, và bậc của $e^{2\pi i/9}$. Giải thích vì sao bậc thứ hai gấp đôi bậc thứ nhất.
:::

::: exercise exr:rcc-quartic-tower {level=2}
Cho $\beta$ là một nghiệm của $x^4 - 10x^2 + 1$. Chứng minh rằng $\beta$ dựng được bằng cách giải tìm $\beta^2$, và cho một tháp mở rộng bậc hai có $\beta$ ở đỉnh. So sánh với $\sqrt 2 + \sqrt 3$.
:::

::: exercise exr:rcc-polygon-list {level=2 compute=true}
Dùng `Phi` và `Constructible` của gói `examples/A5/construct` để liệt kê, với $n \leq 300$, các $n$ mà $\varphi(n)$ là một lũy thừa của 2. Kiểm tra rằng đó là danh sách các $n$ vượt qua @alg:rcc-polygon-test, và đếm chúng. Số lẻ nhỏ nhất $n > 100$ trong danh sách là số nào?
:::

::: exercise exr:rcc-lean-power-of-two {level=2 lean=true}
@thm:rcc-cube dựa trên sự kiện 3 không chia hết một lũy thừa của 2. Hãy chứng minh điều đó trong Lean. Bổ đề `Nat.Prime.dvd_of_dvd_pow` nói rằng một số nguyên tố chia hết $m^n$ thì chia hết $m$, và chiến thuật `omega` kết thúc một mục tiêu về tính chia hết cho các hằng số.

```lean
example (n : ℕ) : ¬ (3 ∣ 2 ^ n) := by
  sorry
```
:::

::: lean exr:rcc-lean-power-of-two
:::

::: exercise exr:rcc-phi-power-two {level=3}
Cho $n \geq 3$. Chứng minh rằng $\varphi(n)$ là một lũy thừa của 2 đúng khi $n = 2^k p_1 \cdots p_r$ với $p_1, \dots, p_r$ là các số nguyên tố Fermat phân biệt. (Dùng $\varphi(n) = \prod p^{a-1}(p - 1)$ lấy trên các lũy thừa nguyên tố $p^a$ chia hết đúng $n$.)
:::

::: exercise exr:rcc-trisect-criterion {level=3}
Cho một góc $\varphi$ bởi các điểm 0, 1 và $e^{i\varphi}$, và cho $F = \mathbb{Q}(\cos\varphi, \sin\varphi)$ chứa tọa độ của các điểm đã cho.

1. Chứng minh rằng @thm:rcc-tower vẫn đúng khi thay $\mathbb{Q}$ bằng $F$: một điểm dựng được từ 0, 1 và $e^{i\varphi}$ đúng khi nó nằm ở đỉnh của một tháp mở rộng bậc hai của $F(i)$.
2. Chứng minh rằng $\varphi$ chia ba được đúng khi $4x^3 - 3x - \cos\varphi$ có một nghiệm trong $F$. (Gợi ý: một đa thức bậc ba trên một trường mà không có nghiệm trong trường đó thì bất khả quy, và một nghiệm bậc 3 không thể nằm trong một tháp bậc $2^n$.)
:::

::: exercise exr:rcc-fermat-form {level=3}
1. Chứng minh rằng nếu $2^m + 1$ là số nguyên tố thì $m$ là một lũy thừa của 2.
2. Chứng minh rằng $641 = 5 \cdot 2^7 + 1 = 5^4 + 2^4$, và suy ra rằng $641$ chia hết $2^{32} + 1$. (Gợi ý: $5 \cdot 2^7 \equiv -1$ mod 641, nên $5^4 \cdot 2^{28} \equiv 1$; sau đó dùng $5^4 \equiv -2^4$.)
3. Chứng minh rằng hai số phân biệt $2^{2^j} + 1$ và $2^{2^k} + 1$ nguyên tố cùng nhau.
:::

::: exercise exr:rcc-countable {level=3}
Chứng minh rằng tập các số dựng được là đếm được, bằng cách liệt kê các phép dựng. Suy ra rằng có một số thực không dựng được. Sau đó chứng minh rằng trường các số dựng được không phải là một mở rộng hữu hạn của $\mathbb{Q}$, nhưng mọi phần tử của nó đều đại số.
:::

::: exercise exr:rcc-wantzel {level=4 source=wantzel1837}
Bài báo năm 1837 của Wantzel không có trường và không có bậc của mở rộng. Nó làm việc với các phương trình và các chuỗi căn bậc hai.

1. Giả sử một nghiệm của một phương trình hệ số hữu tỉ được cho bởi một chuỗi căn bậc hai có độ dài $n$, mỗi căn là căn của một số được xây từ các căn trước đó. Chứng minh rằng chuỗi này cho một tháp mở rộng bậc hai, và bậc của phương trình bất khả quy của nghiệm chia hết $2^n$. Đây là @thm:rcc-wantzel trong ngôn ngữ của ông.
2. Áp dụng điều này cho $x^3 - 2 = 0$ và cho $4x^3 - 3x - a = 0$, trong đó $a = \cos 3\theta$. Chứng minh rằng đa thức bậc ba không có nghiệm hữu tỉ với $a = \pm\frac12, \pm\frac14, \pm\frac34$, và có một nghiệm hữu tỉ với $a = \pm\frac{11}{16}$. So sánh với @exr:rcc-trisect-some.
3. Từ @lem:rcc-prime-power, chứng minh rằng $p$-giác đều với $p$ nguyên tố đòi hỏi $p - 1$ là một lũy thừa của 2, và $p^2$-giác đều với $p$ lẻ không bao giờ dựng được.
:::

::: exercise exr:rcc-gauss {level=4 source=gauss1801}
Trong phần cuối của Disquisitiones Arithmeticae, Gauss phát biểu rằng $n$-giác đều dựng được khi $n$ là một lũy thừa của 2 nhân với các số nguyên tố phân biệt có dạng $2^m + 1$. Ông cũng khẳng định rằng không có $n$ nào khác thỏa mãn, nhưng không công bố chứng minh.

1. Kiểm tra danh sách các $n \leq 300$ của ông bằng chương trình của @exr:rcc-polygon-list.
2. Chứng minh rằng khẳng định mà ông không chứng minh chính là @thm:rcc-polygon-necessary.
3. Cho $\zeta = e^{2\pi i/17}$, và cho $S = \{1, 2, 4, 8, 9, 13, 15, 16\}$ là các bình phương khác không mod 17. Chứng minh rằng $\sum_{k \in S}\zeta^k$ và tổng của $\zeta^k$ trên tám thặng dư khác không còn lại là các nghiệm của $x^2 + x - 4$. Đây là bước đầu tiên trong phép dựng đa giác đều 17 cạnh của Gauss.
:::
