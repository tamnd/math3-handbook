---
title: "Đa thức của Euler"
source: content/T2-algebraic-number-theory/08-quadratic-fields/09-qfld-euler.md
source_hash: "7886ef18"
translator: agent
reviewed_by: ""
---

Năm 1772 Euler nhận xét rằng $x^2 - x + 41$ là một số nguyên tố với $x = 1, \dots, 40$ [@euler1772]. Với $n = x - 1$, đây là $n^2 + n + 41$ với $n = 0, \dots, 39$. Bốn mươi số nguyên tố liên tiếp từ một đa thức (@fig:qfld-euler) hẳn phải có lý do. Lý do là một trường có số lớp $1$.

## Các số nguyên tố và các iđêan chính

Giá trị $n^2 + n + q$ là chuẩn của $n + \omega$ với $\omega = (1 + \sqrt{1 - 4q})/2$. Nếu mọi giá trị cho tới một cận nào đó là số nguyên tố thì các số nguyên tố nhỏ không chia hết một chuẩn nào, nên chúng trơ. Một trường không có iđêan nhỏ thì có ít lớp.

::: theorem thm:qfld-rabinowitsch (Rabinowitsch) {lean="none: tiêu chuẩn Rabinowitsch cần số lớp bằng một cho biệt thức 1 trừ 4q và sự phân rã của các nguyên tố nhỏ, một chứng minh dài mà Mathlib không có"}
Cho $q \geq 2$ là một số nguyên mà $d = 1 - 4q$ là một biệt thức cơ bản. Khi đó $n^2 + n + q$ là một số nguyên tố với mọi số nguyên $0 \leq n \leq q - 2$ khi và chỉ khi $h(d) = 1$.
:::

::: proof
Với $\omega = (1 + \sqrt d)/2$ ta có $\operatorname{N}(x + y\omega) = x^2 + xy + qy^2$.

*Cho $h(d) = 1$.* Giả sử $v = n^2 + n + q$ không phải số nguyên tố với một $0 \leq n \leq q - 2$ nào đó. Khi đó $1 < v \leq (q - 2)(q - 1) + q = q^2 - 2q + 2 < q^2$ với $q > 1$. Vậy $v$ có một ước nguyên tố $p < q$. Tích của $n + \omega$ và liên hợp của nó chia hết cho $p$, nhưng không thừa số nào trong hai thừa số như vậy. Vậy $p\mathcal{O}_K$ không phải một iđêan nguyên tố, và có một iđêan có chuẩn $p$. Nó là iđêan chính, nên $p = x^2 + xy + qy^2$ với các số nguyên $x, y$, hay $4p = (2x + y)^2 + (4q - 1)y^2$. Ở đây $y \neq 0$, vì $p$ không phải một bình phương. Do đó $4p \geq 4q - 1$, nên $p \geq q$. Đây là một mâu thuẫn.

*Cho mọi giá trị là số nguyên tố.* Giả sử $h(d) > 1$. Theo @prop:idfn-class-bound, mọi lớp chứa một iđêan của $\mathcal{O}_K$ có chuẩn nhiều nhất là $\sqrt{\lvert d \rvert/3}$. Vậy một iđêan nguyên tố nào đó có chuẩn không quá cận này không phải iđêan chính. Một nguyên tố trơ là iđêan chính, nên iđêan này có chuẩn là một số nguyên tố $p$, và theo @prop:idfn-quadratic-ideals nó là $\mathbb{Z}p + \mathbb{Z}(b + \omega)$ với $0 \leq b \leq p - 1$ và $p \mid \operatorname{N}(b + \omega) = b^2 + b + q$. Ta có
$$ p \leq \sqrt{\frac{4q - 1}{3}} < q, \qquad \text{vì } 3q^2 - 4q + 1 = (3q - 1)(q - 1) > 0 . $$
Vậy $b \leq q - 2$, và $b^2 + b + q$ là một số nguyên tố theo giả thiết. Nó chia hết cho $p$, nên nó bằng $p$. Nhưng $b^2 + b + q \geq q > p$. Đây là một mâu thuẫn.
:::

Với $q = 2$, định lý nói rằng giá trị duy nhất $n = 0$ cho số nguyên tố $2$, và $h(-7) = 1$. Cận $q - 2$ là tốt nhất có thể, vì với $n = q - 1$ giá trị là $q^2$.

::: figure fig:qfld-euler {fig=t2-qfld-euler width=0.9}
Các giá trị $n^2 + n + 41$ với $0 \leq n \leq 45$. Một điểm đặc là một số nguyên tố, và một điểm rỗng là một giá trị không phải số nguyên tố. Hai giá trị đầu tiên như vậy là $41^2$ tại $n = 40$ và $41 \cdot 43$ tại $n = 41$.
:::

::: example ex:qfld-lucky (Các số may mắn của Euler)
Các biệt thức cơ bản $1 - 4q$ với $q \geq 2$ và số lớp $1$ trong phạm vi $\lvert d \rvert < 10000$ là $-7, -11, -19, -43, -67, -163$. Chúng cho $q = 2, 3, 5, 11, 17, 41$. Với $q = 41$, các giá trị $n^2 + n + 41$ chạy từ $41$ tới $39 \cdot 40 + 41 = 1601$, và cả $40$ giá trị đều là số nguyên tố (@fig:qfld-euler). Với $q = 7$, số $1 - 4q = -27$ không phải một biệt thức cơ bản, và $n = 1$ cho $9$. Với $q = 6$ ta có $h(-23) = 3$, và $n = 0$ cho $6$.
:::

## Số lớp tăng thế nào

Có số $q$ nào lớn hơn, với $1 - 4q$ là biệt thức cơ bản, mà $n^2 + n + q$ là một số nguyên tố với mọi $0 \leq n \leq q - 2$ không? Theo định lý, câu hỏi này hỏi về một trường khác có số lớp $1$. Câu trả lời đã mất hơn một thế kỷ, và ta phát biểu nó mà không chứng minh.

::: theorem thm:qfld-class-number-one (Heegner, Baker, Stark) {lean="none: Mathlib không có định lý Heegner, Baker và Stark"}
Có đúng chín trường bậc hai ảo có số lớp $1$. Biệt thức của chúng là
$$ -3, \ -4, \ -7, \ -8, \ -11, \ -19, \ -43, \ -67, \ -163 . $$
:::

Các chứng minh là của Heegner [@heegner1952], Baker [@baker1966] và Stark [@stark1967]. @fig:qfld-class-numbers cho thấy các số lớp với $-1000 < d < 0$. Có $305$ biệt thức cơ bản trong phạm vi này. Số lớp lớn nhất là $36$, tại $d = -959$. Cả chín trường của định lý đều nằm bên trái. Số lớp bằng $2$ với $18$ biệt thức
$$ \begin{gathered} -15, -20, -24, -35, -40, -51, -52, -88, -91, \\ -115, -123, -148, -187, -232, -235, -267, -403, -427 , \end{gathered} $$
và không với biệt thức nào khác xuống tới $-10000$.

::: figure fig:qfld-class-numbers {fig=t2-qfld-class-numbers width=0.95}
Các số lớp $h(d)$ của $305$ biệt thức cơ bản với $-1000 < d < 0$. Các điểm lớn hơn là chín trường có $h(d) = 1$ và mười tám trường có $h(d) = 2$. Đường cong là $\sqrt{\lvert d \rvert}$.
:::

Hình vẽ gợi ý rằng $h(d)$ tăng như $\sqrt{\lvert d \rvert}$, với những bước nhảy lớn. Siegel đã chứng minh một khẳng định thuộc loại này [@siegel1935]. Với mọi $\delta > 0$ có một hằng số $c > 0$ sao cho $h(d) > c\lvert d \rvert^{1/2 - \delta}$ với mọi biệt thức cơ bản $d < 0$. Vậy mỗi số lớp chỉ ứng với hữu hạn trường ảo. Chứng minh không cho cách nào để tính $c$.

Với các trường thực thì bức tranh khác hẳn. Trong $302$ biệt thức cơ bản với $0 < d < 1000$ có $176$ biệt thức có số lớp $1$. Người ta chưa biết có vô hạn trường bậc hai thực có số lớp $1$ hay không. Lý do của sự khác biệt là phần tử khả nghịch $\varepsilon$, vốn có thể lớn. Một chu trình dài dùng hết nhiều dạng rút gọn.

::: check chk:qfld-euler
1. Chứng tỏ trực tiếp rằng $n^2 + n + 17$ là số nguyên tố với $0 \leq n \leq 15$. Điều này cho số lớp nào?
2. Chứng tỏ rằng $n^2 + n + 41$ chia hết cho $41$ với vô hạn $n$, và không chia hết cho số nguyên tố $p < 41$ nào với bất kỳ $n$ nào.
3. Với $q = 11$, tìm $n > 9$ đầu tiên mà $n^2 + n + 11$ lại là một số nguyên tố.
:::
