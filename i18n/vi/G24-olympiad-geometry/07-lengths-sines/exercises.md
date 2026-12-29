---
title: "Bài tập"
source: content/G24-olympiad-geometry/07-lengths-sines/exercises.md
source_hash: "b2b3b773"
translator: agent
reviewed_by: ""
---

Trước khi dùng định lý Ceva dạng sin, hãy nói rõ vì sao các chân nằm bên trong các cạnh. Trước khi dùng định lý Ptolemy, hãy nói rõ hai điểm nào tách hai điểm nào.

::: exercise exr:lgt-ratio-outside {level=1}
Cho tam giác $ABC$ có $\angle A = 60^\circ$, $\lvert AB \rvert = 6$ và $\lvert AC \rvert = 4$. Cho điểm $D$ của đường thẳng $BC$ nằm trên phần kéo dài về phía $C$ với $\angle BAD = 90^\circ$. Dùng @lem:lgt-ratio để tìm $\lvert BD \rvert / \lvert DC \rvert$. Sau đó tìm $a$, $\lvert DC \rvert$ và $\lvert BD \rvert$.
:::

::: exercise exr:lgt-median-stewart {level=1}
Cho tam giác $ABC$ có $a = 14$, $b = 15$, $c = 13$. Dùng @eq:lgt-stewart để tìm độ dài các đường trung tuyến kẻ từ $B$ và từ $C$. Cùng với đường trung tuyến kẻ từ $A$ trong @ex:lgt-cevians-13, hãy kiểm tra rằng tổng các bình phương của ba đường trung tuyến bằng $\tfrac34 (a^2 + b^2 + c^2)$.
:::

::: exercise exr:lgt-pentagon {level=1}
Cho một ngũ giác đều có cạnh $1$. Dùng định lý Ptolemy cho bốn đỉnh của nó để chứng minh rằng đường chéo của nó bằng $\tfrac12 (1 + \sqrt5)$.
:::

::: exercise exr:lgt-ceva-test {level=2}
Cho tam giác $ABC$ có $\angle A = 80^\circ$, $\angle B = 60^\circ$, $\angle C = 40^\circ$. Cho điểm $D$ của cạnh $BC$ với $\angle BAD = 30^\circ$, và cho điểm $E$ của cạnh $CA$ với $\angle CBE = 20^\circ$. Gọi $P$ là giao điểm của hai đường cevian $AD$ và $BE$, và gọi $F$ là giao điểm của $CP$ và $AB$. Tìm $\angle ACF$.
:::

::: exercise exr:lgt-bisector-trig {level=2}
Đường phân giác của góc $A$ của tam giác $ABC$ cắt $BC$ tại $D$. Chia tam giác theo đoạn thẳng $AD$ và dùng @prop:law-area để chứng minh rằng $\lvert AD \rvert = 2bc \cos(\tfrac12 A) / (b + c)$. Kiểm tra rằng kết quả này phù hợp với @cor:lgt-bisector.
:::

::: exercise exr:lgt-heptagon {level=2}
Cho một thất giác đều có cạnh $a$ và hai loại đường chéo có độ dài $b < c$. Chứng minh rằng $1/a = 1/b + 1/c$.
:::

::: exercise exr:lgt-tangent-ratio {level=2}
Cho tam giác $ABC$ có $b \ne c$. Tiếp tuyến của $\Gamma$ tại $A$ cắt đường thẳng $BC$ tại $T$. Chứng minh rằng $T$ không nằm giữa $B$ và $C$, và $\overline{BT} / \overline{TC} = -c^2 / b^2$. Vì sao tiếp tuyến này chắc chắn cắt đường thẳng $BC$?
:::

::: exercise exr:lgt-isogonal-parallel {level=2}
Cho $P$ là một điểm của $\Gamma$, khác $A$, $B$, $C$, và gọi $\ell_A$ và $\ell_B$ lần lượt là các đường đẳng giác của $AP$ và $BP$. Dùng @eq:lgt-isogonal và @thm:dan-concyclic để chứng minh $\measuredangle(\ell_A, \ell_B) \equiv 0$. Đây là một chứng minh khác của @thm:lgt-isogonal (b).
:::

::: exercise exr:lgt-twenty-forty {level=2}
(a) Cho tam giác $ABC$ có $\lvert AB \rvert = \lvert AC \rvert$ và $\angle A = 80^\circ$. Cho điểm $P$ nằm bên trong tam giác với $\angle PBC = 10^\circ$ và $\angle PCB = 30^\circ$. Tìm $\angle PAB$. (b) Cho tam giác $ABC$ có $\lvert AB \rvert = \lvert AC \rvert$ và $\angle A = 100^\circ$. Cho điểm $P$ nằm bên trong tam giác với $\angle PBC = 10^\circ$ và $\angle PCB = 20^\circ$. Tìm $\angle PAB$.
:::

::: exercise exr:lgt-ptolemy-addition {level=2}
Cho đoạn thẳng $AC$ là một đường kính có độ dài $1$ của một đường tròn. Cho hai điểm $B$ và $D$ của đường tròn nằm khác phía đối với $AC$, với $\angle BAC = x$ và $\angle CAD = y$. Tìm sáu khoảng cách giữa các điểm, rồi từ định lý Ptolemy suy ra $\sin(x + y) = \sin x \cos y + \cos x \sin y$. (Ở đây $x$ và $y$ là các góc nhọn. Chứng minh của @thm:lgt-ptolemy trong chương này có dùng các công thức cộng, nên đây không phải là một chứng minh mới của các công thức đó.)
:::

::: exercise exr:lgt-symmedian-distances {level=3}
Cho $X \ne A$ là một điểm của đường đối trung kẻ từ $A$. Chứng minh rằng các khoảng cách từ $X$ đến các đường thẳng $AB$ và $AC$ có tỉ số $c : b$. Từ đó suy ra rằng các khoảng cách từ điểm Lemoine đến $BC$, $CA$, $AB$ có tỉ số $a : b : c$. Tính các khoảng cách này theo $a$, $b$, $c$ và diện tích của tam giác.
:::

::: exercise exr:lgt-distance-product {level=3}
Cho $P$ là một điểm không nằm trên đường thẳng chứa cạnh nào và không nằm trên $\Gamma$, và gọi $P^*$ là điểm liên hợp đẳng giác của $P$. Gọi $d_a(X)$, $d_b(X)$, $d_c(X)$ lần lượt là các khoảng cách từ một điểm $X$ đến $BC$, $CA$, $AB$. Chứng minh rằng $d_a(P) d_a(P^*) = d_b(P) d_b(P^*) = d_c(P) d_c(P^*)$.
:::

::: exercise exr:lgt-fermat {level=3}
Cho tam giác $ABC$, và cho $BCX$ là tam giác đều dựng trên cạnh $BC$ sao cho $X$ và $A$ nằm khác phía đối với $BC$. (a) Chứng minh rằng $\lvert PA \rvert + \lvert PB \rvert + \lvert PC \rvert \ge \lvert AX \rvert$ với mọi điểm $P$. (b) Cho $F$ là một điểm nằm bên trong tam giác $ABC$ với $\angle BFC = \angle CFA = \angle AFB = 120^\circ$. Chứng minh rằng $F$ nằm trên đoạn thẳng $AX$, và dấu bằng trong (a) xảy ra khi $P = F$. (c) Chứng minh rằng nếu có một điểm $F$ như vậy thì mọi góc của tam giác $ABC$ đều nhỏ hơn $120^\circ$. (Ngược lại, khi cả ba góc đều nhỏ hơn $120^\circ$ thì có một điểm như vậy. Ta không chứng minh điều này.) (d) Cho $\angle A \ge 120^\circ$. Chứng minh rằng giá trị nhỏ nhất của $\lvert PA \rvert + \lvert PB \rvert + \lvert PC \rvert$ là $b + c$, đạt được tại $P = A$.
:::

::: exercise exr:lgt-erdos-mordell {level=3}
Cho $P$ là một điểm nằm bên trong hoặc trên cạnh của tam giác $ABC$, và gọi $x$, $y$, $z$ lần lượt là các khoảng cách từ $P$ đến $BC$, $CA$, $AB$. Chứng minh bất đẳng thức Erdős-Mordell $\lvert PA \rvert + \lvert PB \rvert + \lvert PC \rvert \ge 2(x + y + z)$. Chứng minh rằng dấu bằng xảy ra khi và chỉ khi tam giác là tam giác đều và $P$ là tâm của nó.
:::

::: exercise exr:lgt-imo2001-1 {level=4 source=imo2001}
(IMO 2001, Bài 1.) Cho $ABC$ là một tam giác nhọn có tâm đường tròn ngoại tiếp $O$. Gọi $P$ là chân đường cao kẻ từ $A$, nằm trên $BC$. Giả sử $\angle BCA \ge \angle ABC + 30^\circ$. Chứng minh rằng $\angle CAB + \angle COP < 90^\circ$.
:::

::: exercise exr:lgt-imo2001-5 {level=4 source=imo2001}
(IMO 2001, Bài 5.) Cho tam giác $ABC$ có các đường phân giác $AP$ của góc $BAC$ và $BQ$ của góc $ABC$, với $P$ nằm trên $BC$ và $Q$ nằm trên $CA$. Biết rằng $\angle BAC = 60^\circ$ và $\lvert AB \rvert + \lvert BP \rvert = \lvert AQ \rvert + \lvert QB \rvert$. Các góc của tam giác $ABC$ có thể nhận những giá trị nào?
:::

## Cùng trao đổi

- Bổ đề tỉ số và định lý Stewart đều nói về một đường cevian. Bạn sẽ dùng kết quả nào để tìm một góc, và kết quả nào để tìm một độ dài? Hãy giải thích bằng một ví dụ.
- Định lý Ptolemy có một đẳng thức và một bất đẳng thức. Trong chương này, hãy tìm một bài toán được giải nhờ bất đẳng thức, và một bài toán được giải nhờ đẳng thức.
- Trong bài toán mở đầu, bạn có thể đoán được đáp số $60^\circ$ từ một hình vẽ cẩn thận không? Hãy trao đổi xem khi nào việc đoán giúp ích, và khi nào nó làm ta nhầm.
