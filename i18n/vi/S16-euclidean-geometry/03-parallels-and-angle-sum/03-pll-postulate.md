---
title: Tiên đề song song
source: content/S16-euclidean-geometry/03-parallels-and-angle-sum/03-pll-postulate.md
source_hash: "0bd6d9c7"
translator: agent
reviewed_by: ""
---

Theo @cor:pll-parallel-exists, qua một điểm $P$ không nằm trên đường thẳng $\ell$ có ít nhất một đường thẳng song song với $\ell$. Có phải chỉ có một không? Hãy vẽ nó, và câu trả lời có vẻ rõ ràng: mọi đường thẳng khác đi qua $P$ đều nghiêng, và nó cắt $\ell$ ở đâu đó, có thể ở rất xa (@fig:pll-playfair). Nhưng “rất xa” thì nằm ngoài mọi hình vẽ. Vào thế kỷ mười chín, các nhà toán học đã chứng minh rằng Tiên đề 1 đến 5 không thể quyết định câu hỏi này. Có một hình học trong đó mọi Tiên đề 1 đến 5 đều đúng, và trong đó có nhiều đường thẳng đi qua $P$ không cắt $\ell$. Phần ghi chú của chương kể câu chuyện này. Vì vậy ta phải quyết định bằng một tiên đề mới.

::: figure fig:pll-playfair {fig=s16-pll-playfair width=0.6}
Một đường thẳng $\ell$ và một điểm $P$ không nằm trên nó. Đường thẳng $m$ đi qua $P$ song song với $\ell$. Tiên đề 6 nói rằng mọi đường thẳng khác đi qua $P$, như hai đường màu xám, đều cắt $\ell$.
:::

::: definition def:pll-axiom-parallel (Tiên đề 6: tiên đề song song)
Cho $\ell$ là một đường thẳng và $P$ là một điểm không nằm trên $\ell$. Có nhiều nhất một đường thẳng đi qua $P$ và song song với $\ell$.
:::

Tiên đề 6 là **tiên đề song song** ở dạng mà John Playfair đưa ra năm 1795. Euclid phát biểu nó ở một dạng khác, mà ta chứng minh ở @thm:pll-euclid-fifth bên dưới. Cùng với @cor:pll-parallel-exists, Tiên đề 6 nói rằng qua $P$ có đúng một đường thẳng song song với $\ell$.

Từ đây trở đi, một định lý có dùng Tiên đề 6 sẽ nói rõ điều đó trong chứng minh của nó. Định lý đầu tiên là mệnh đề đảo của @thm:pll-alternate-parallel.

::: theorem thm:pll-parallel-alternate (Hai đường thẳng song song tạo ra các góc so le trong bằng nhau)
Nếu một cát tuyến cắt hai đường thẳng song song thì mỗi cặp góc so le trong bằng nhau, mỗi cặp góc đồng vị bằng nhau, và mỗi cặp góc trong cùng phía có tổng bằng $180^\circ$.
:::

::: proof
Cho $\ell$ và $m$ song song, và cho $t$ cắt $\ell$ tại $P$ và cắt $m$ tại $Q$. Cho $\alpha$ là một trong hai góc so le trong tại $P$, nằm giữa $\ell$ và $m$. Theo @lem:pll-angle-pairs, ta chỉ cần chỉ ra rằng góc so le trong với nó tại $Q$ bằng $\alpha$.

| Khẳng định | Lý do |
| --- | --- |
| 1. Có một đường thẳng $m'$ đi qua $Q$ mà góc so le trong với $\alpha$ bằng $\alpha$ | chép góc $\alpha$ sang $Q$ ở phía bên kia của $t$, @def:prf-axiom-protractor |
| 2. $m'$ song song với $\ell$ | 1 và @thm:pll-alternate-parallel |
| 3. $m$ song song với $\ell$, và $Q$ nằm trên $m$ và trên $m'$ | giả thiết, và 1 |
| 4. $m' = m$ | 2, 3 và Tiên đề 6, @def:pll-axiom-parallel |
| 5. Góc so le trong với $\alpha$ tại $Q$ bằng $\alpha$ | 1 và 4 |

Vậy các góc so le trong bằng nhau, và @lem:pll-angle-pairs cho phần còn lại.
:::

Chứng minh ngắn vì phần việc khó nằm ở @thm:pll-alternate-parallel và ở tiên đề. Đây là một cách làm mà ta gặp thường xuyên: để chứng minh một mệnh đề đảo, hãy dựng một đối tượng có tính chất đó, rồi chỉ ra rằng nó chính là đối tượng mà ta đã bắt đầu.

::: corollary cor:pll-transitive (Hai đường thẳng cùng song song với một đường thẳng)
Cho $\ell$ và $m$ là hai đường thẳng khác nhau, cùng song song với một đường thẳng $n$. Khi đó $\ell$ và $m$ song song.
:::

::: proof
Giả sử $\ell$ và $m$ cắt nhau tại một điểm $P$. Điểm $P$ không nằm trên $n$, vì $\ell$ không cắt $n$. Khi đó $\ell$ và $m$ là hai đường thẳng khác nhau đi qua $P$, cùng song song với $n$. Điều này trái với Tiên đề 6. Vậy $\ell$ và $m$ không cắt nhau.
:::

::: corollary cor:pll-perp-to-parallel (Vuông góc với một đường thì vuông góc với cả hai)
Cho $\ell$ và $m$ là hai đường thẳng song song, và cho $t$ là một đường thẳng vuông góc với $\ell$. Khi đó $t$ cắt $m$, và $t$ vuông góc với $m$.
:::

::: proof
Cho $t$ cắt $\ell$ tại $P$. Nếu $t$ không cắt $m$ thì $t$ và $\ell$ sẽ là hai đường thẳng đi qua $P$, cùng song song với $m$. Theo Tiên đề 6, chúng sẽ là cùng một đường thẳng, điều này sai, vì $t$ vuông góc với $\ell$. Vậy $t$ cắt $m$ tại một điểm $Q$, và $t$ là một cát tuyến của $\ell$ và $m$. Theo @thm:pll-parallel-alternate, các góc đồng vị tại $P$ và $Q$ bằng nhau, và góc tại $P$ bằng $90^\circ$.
:::

Euclid không phát biểu Tiên đề 6. Định đề thứ năm của ông nói khi nào hai đường thẳng cắt nhau, và cắt nhau ở phía nào [@heath1908]. Trong cuốn sách của chúng ta, nó là một định lý.

::: theorem thm:pll-euclid-fifth (Định đề thứ năm của Euclid)
Nếu một cát tuyến của hai đường thẳng tạo ra hai góc trong cùng phía ở một phía có tổng nhỏ hơn $180^\circ$ thì hai đường thẳng đó cắt nhau ở phía đó của cát tuyến.
:::

::: proof
Cho $t$ cắt $\ell$ tại $P$ và cắt $m$ tại $Q$, và cho hai góc trong cùng phía $\angle 1$ tại $P$ và $\angle 2$ tại $Q$, ở một phía của $t$, có $\angle 1 + \angle 2 < 180^\circ$. Nếu $\ell$ và $m$ song song thì theo @thm:pll-parallel-alternate, $\angle 1 + \angle 2 = 180^\circ$. Vậy chúng cắt nhau tại một điểm $R$. Giả sử $R$ nằm ở phía bên kia của $t$. Hai góc trong cùng phía ở phía đó là $180^\circ - \angle 1$ và $180^\circ - \angle 2$, và chúng là hai góc của tam giác $PQR$. Tổng của chúng bằng $360^\circ - (\angle 1 + \angle 2) > 180^\circ$, trái với @cor:pll-two-angles. Vậy $R$ nằm ở phía đã cho.
:::

Đặt hai chiều cạnh nhau sẽ giúp ta thấy rõ hơn.

| Khẳng định | Mệnh đề đảo | Cần Tiên đề 6? |
| --- | --- | --- |
| Các góc so le trong bằng nhau, nên hai đường thẳng song song (@thm:pll-alternate-parallel) | Hai đường thẳng song song, nên các góc so le trong bằng nhau (@thm:pll-parallel-alternate) | khẳng định thì không; mệnh đề đảo thì có |
| Hai đường thẳng cùng vuông góc với một đường thẳng thì song song (@cor:pll-corresponding-parallel) | Một đường thẳng vuông góc với một trong hai đường thẳng song song thì vuông góc với đường thẳng kia (@cor:pll-perp-to-parallel) | khẳng định thì không; mệnh đề đảo thì có |

::: example ex:pll-find-angles
Hai đường thẳng $\ell$ và $m$ song song, và một cát tuyến $t$ cắt $\ell$ tại $P$ theo một góc $58^\circ$. Ta tìm bốn góc tại điểm $Q$ mà $t$ cắt $m$. Theo @thm:pll-parallel-alternate, góc đồng vị tại $m$ bằng $58^\circ$. Góc kề với nó trên $m$ bằng $180^\circ - 58^\circ = 122^\circ$ vì hai góc kề bù, và các góc đối đỉnh cho hai góc còn lại: $58^\circ$ và $122^\circ$. Mỗi bước đều có lý do, và chỉ bước đầu tiên cần $\ell$ và $m$ song song.
:::

::: pitfall pit:pll-not-parallel (Các góc chỉ bằng nhau ở hai đường thẳng song song)
Trong một hình có nhiều đường thẳng, rất dễ viết “hai góc so le trong, nên chúng bằng nhau” cho hai đường thẳng chỉ trông có vẻ song song. @thm:pll-parallel-alternate cần hai đường thẳng song song, như một sự kiện đã cho hoặc đã chứng minh. Nếu chưa biết chúng song song thì các góc so le trong có thể khác nhau, như trong @fig:pll-angle-names. Trước khi dùng định lý, hãy gọi tên hai đường thẳng song song và cát tuyến.
:::

::: check chk:pll-postulate
1. Hãy phát biểu Tiên đề 6 bằng lời của bạn. @cor:pll-parallel-exists thêm gì vào nó?
2. Hai đường thẳng $\ell$ và $m$ song song, và một cát tuyến tạo với $\ell$ một góc $73^\circ$. Tìm góc trong cùng phía với nó tại $m$.
3. Hai góc trong cùng phía của một cát tuyến bằng $85^\circ$ và $92^\circ$. Hai đường thẳng có cắt nhau không? Ở phía nào?
:::
