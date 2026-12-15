---
title: Chứng minh bằng phản đảo
source: content/F1-proofs/03-proofs/03-proof-by-contrapositive.md
source_hash: "c927e1a6"
translator: agent
reviewed_by: ""
---

Hãy thử chứng minh trực tiếp: nếu $n^2$ là số chẵn thì $n$ là số chẵn. Giả thiết cho ta $n^2 = 2k$ với một số nguyên $k$. Kết luận cần $n = 2j$. Từ $n^2 = 2k$ ta được $n = \pm\sqrt{2k}$, và đến đây ta bị kẹt. Một căn bậc hai không cho ta biết gì về thừa số 2.

Hãy lật ngược mệnh đề. Ở @prop:contrapositive, Chương 1 đã chỉ ra rằng “nếu $P$ thì $Q$” và “nếu không $Q$ thì không $P$” tương đương logic. Vậy một chứng minh của mệnh đề này cũng là một chứng minh của mệnh đề kia. Ở đây mệnh đề phản đảo là “nếu $n$ không chẵn thì $n^2$ không chẵn”. Theo @prop:even-or-odd, câu này nói rằng: nếu $n$ lẻ thì $n^2$ lẻ. Và đó chính là @prop:pf-odd-product với $m = n$.

Một **chứng minh bằng phản đảo** của “nếu $P$ thì $Q$” là một chứng minh trực tiếp của “nếu không $Q$ thì không $P$”. Nó có ích khi “không $Q$” cho bạn nhiều thứ để làm việc hơn so với $P$. Ở đây “$n$ lẻ” cho công thức $n = 2k + 1$, dễ bình phương, còn “$n^2$ chẵn” cho một công thức khó gỡ ngược lại.

::: proposition prop:square-even-iff (Bình phương chẵn)
Cho $n$ là một số nguyên. Khi đó $n^2$ là số chẵn khi và chỉ khi $n$ là số chẵn.
:::

::: proof
Một mệnh đề “khi và chỉ khi” là hai phép kéo theo (@prop:stmt-iff-two-implications), nên ta chứng minh từng phép kéo theo.

Nếu $n$ chẵn thì $n = 2k$ với một số nguyên $k$, và $n^2 = 4k^2 = 2(2k^2)$ là số chẵn. Chiều này là một chứng minh trực tiếp.

Với chiều còn lại, ta chứng minh mệnh đề phản đảo: nếu $n$ không chẵn thì $n^2$ không chẵn. Cho $n$ không chẵn. Theo @prop:even-or-odd, $n$ lẻ. Theo @prop:pf-odd-product với $m = n$, bình phương $n^2$ là số lẻ, nên theo @prop:even-or-odd nó không chẵn.
:::

::: lean prop:square-even-iff
:::

@fig:pf-contrapositive vẽ hai cách đọc chiều thứ hai trên các số nguyên từ 0 đến 9. Cả hai hình đóng khung cùng những số nguyên đó, nhìn từ hai phía.

::: figure fig:pf-contrapositive {fig=f1-contrapositive-arrows width=0.95}
Các số nguyên từ 0 đến 9 và bình phương của chúng. (a) Các số nguyên có bình phương chẵn được đóng khung, và mỗi số trong đó đều chẵn. (b) Các số nguyên lẻ được đóng khung, và bình phương của mỗi số đó đều lẻ. Hai mệnh đề là mệnh đề phản đảo của nhau.
:::

::: example ex:pf-contra-sum (Tổng của hai số thực)
Khẳng định: cho $x$ và $y$ là các số thực. Nếu $x + y \ge 2$ thì $x \ge 1$ hoặc $y \ge 1$.

Một chứng minh trực tiếp thì khó viết, vì ta không biết điều nào trong hai điều đó đúng. Mệnh đề phản đảo là: nếu không ($x \ge 1$ hoặc $y \ge 1$) thì $x + y < 2$. Theo luật De Morgan (@prop:de-morgan-logic), giả thiết là “$x < 1$ và $y < 1$”. Bây giờ cộng hai bất đẳng thức: $x + y < 1 + 1 = 2$. Như vậy mệnh đề phản đảo được chứng minh, và do đó khẳng định cũng được chứng minh.
:::

Ví dụ này cho thấy dấu hiệu thứ hai rằng mệnh đề phản đảo có thể có ích. Khi kết luận là một mệnh đề “hoặc”, phủ định của nó là một mệnh đề “và”, và một mệnh đề “và” cho bạn hai điều để làm việc.

::: pitfall pit:pf-converse (Mệnh đề đảo là một mệnh đề khác)
Mệnh đề đảo của “nếu $P$ thì $Q$” là “nếu $Q$ thì $P$”. Nó không tương đương với mệnh đề ban đầu, như Chương 1 đã chỉ ra. Nếu bạn chứng minh “nếu $n$ chẵn thì $n^2$ chẵn”, bạn chưa chứng minh “nếu $n^2$ chẵn thì $n$ chẵn”. Trong một chứng minh bằng phản đảo, cả hai phần đều thay đổi: giả thiết trở thành “không $Q$” và kết luận trở thành “không $P$”.
:::

::: check chk:pf-contrapositive
1. Hãy viết mệnh đề phản đảo của “nếu $n^2$ lẻ thì $n$ lẻ”. Hãy chứng minh nó.
2. Cho $m$ và $n$ là các số nguyên. Hãy viết mệnh đề phản đảo của “nếu $mn$ lẻ thì $m$ lẻ và $n$ lẻ”, và chứng minh nó.
3. Một bạn học sinh chứng minh “nếu $n$ chẵn thì $n + 1$ lẻ” và nói rằng điều này chứng minh “nếu $n + 1$ lẻ thì $n$ chẵn”. Lập luận đó sai ở đâu? Mệnh đề thứ hai có đúng không?
:::
