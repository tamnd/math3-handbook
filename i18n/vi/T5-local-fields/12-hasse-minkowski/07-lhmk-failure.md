---
title: "Khi nguyên lý không còn đúng"
source: content/T5-local-fields/12-hasse-minkowski/07-lhmk-failure.md
source_hash: "edf43f49"
translator: agent
reviewed_by: ""
---

Với các dạng toàn phương, nếu có nghiệm tại mọi chỗ thì có nghiệm hữu tỉ. Điều này có đúng với các phương trình khác không? Chỉ cần tăng bậc thêm một chút là đã quá nhiều. Lind năm 1940 và Reichardt năm 1942 đã tìm ra ví dụ đầu tiên.

::: theorem thm:lhmk-lind-reichardt (Lind và Reichardt) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Phương trình
$$ 2y^2 = x^4 - 17z^4 $$ {#eq:lhmk-lind}
có nghiệm khác $(0, 0, 0)$ trong $\mathbb{R}$ và trong $\mathbb{Q}_p$ với mỗi số nguyên tố $p$. Nó không có nghiệm nào như vậy trong $\mathbb{Q}$.
:::

Ta gọi @eq:lhmk-lind là **phương trình Lind-Reichardt**. Nếu $(x, y, z)$ là một nghiệm thì $(\lambda x, \lambda^2y, \lambda z)$ cũng là một nghiệm.

::: proof
*Không có nghiệm hữu tỉ.* Giả sử có một nghiệm như vậy. Ta nhân nó với một số thích hợp để $x$ và $z$ là hai số nguyên không có ước nguyên tố chung. Điều này làm được, vì $x = z = 0$ sẽ cho $y = 0$. Khi đó $2y^2$ là số nguyên, nên $y$ là số nguyên. Nếu $y = 0$ thì $17$ là lũy thừa bậc bốn trong $\mathbb{Q}$, và điều này sai. Vậy ta có thể lấy $y > 0$.

Trước hết, $17$ không là ước của $y$. Thật vậy, nếu $17 \mid y$ thì $17 \mid x$, nên $17^2$ là ước của $17z^4$ và $17 \mid z$, mâu thuẫn. Bây giờ cho $p$ là một ước nguyên tố lẻ của $y$. Khi đó $x^4 \equiv 17z^4 \pmod p$. Nếu $p \mid z$ thì $p \mid x$, và điều này không thể xảy ra. Vậy $17$ là bình phương modulo $p$. Theo luật thuận nghịch, $p$ là bình phương modulo $17$, vì $17 \equiv 1 \pmod 4$. Số $2 \equiv 6^2$ cũng là bình phương modulo $17$. Vậy $y$ là tích của các bình phương modulo $17$, và $y \equiv w^2 \pmod{17}$ với $17 \nmid w$. Khi đó @eq:lhmk-lind cho
$$ 2w^4 \equiv x^4 \pmod{17} . $$
Vậy $2$ là lũy thừa bậc bốn modulo $17$. Nhưng các lũy thừa bậc bốn khác $0$ modulo $17$ là $1$, $4$, $13$ và $16$. Ta gặp mâu thuẫn.

*Nghiệm tại mọi chỗ.* Tại mỗi chỗ, ta nêu một nghiệm có một tọa độ bằng $0$, hoặc một nghiệm trơn modulo $p$ khác $(0, 0, 0)$. Theo @prop:lhen-smooth, nghiệm loại thứ hai nâng được lên $\mathbb{Z}_p$.

- *Trên $\mathbb{R}$, với $p = 17$ và với $p \equiv \pm 1 \pmod 8$.* Ở đây $2$ là bình phương, $2 = c^2$, và $(c, c, 0)$ là một nghiệm: $2c^2 = c^4$.
- *Với $p = 2$.* Vì $17 \equiv 1 \pmod 8$, có $u \in \mathbb{Z}_2$ với $u^2 = 17$. Bình phương của $3 + 8k$ hoặc $5 + 8k$ là $9$ modulo $16$. Vậy $u \equiv \pm 1 \pmod 8$, và ta chọn dấu sao cho $u \equiv 1$. Khi đó $u = c^2$ với $c \in \mathbb{Z}_2$, và $17 = c^4$. Nghiệm là $(c, 0, 1)$.
- *Với $p \equiv 5 \pmod 8$.* Nhóm $\mathbb{F}_p^\times$ là nhóm cyclic, và cấp của nó chia hết cho $4$ nhưng không chia hết cho $8$. Vậy $-1$ là bình phương nhưng không là lũy thừa bậc bốn, và $2$ không là bình phương. Nếu $17$ không là bình phương modulo $p$ thì $-17 \cdot 2$ là bình phương, và $2y^2 = -17$ có nghiệm trong $\mathbb{Z}_p$. Điều này cho $(0, y, 1)$. Nếu $17$ là bình phương thì hoặc $17$ hoặc $-17$ là lũy thừa bậc bốn modulo $p$, vì các lũy thừa bậc bốn có chỉ số $2$ trong các bình phương. Nếu $17 \equiv c^4$ thì theo bổ đề Hensel, $17$ là lũy thừa bậc bốn trong $\mathbb{Z}_p$, và ta lấy $y = 0$. Nếu $-17 \equiv c^4$ thì $c^4 - 17 \equiv 2c^4$, nên $(c, c^2, 1)$ là một nghiệm modulo $p$. Nghiệm này trơn, vì đạo hàm $4y = 4c^2$ khác $0$.
- *Với $p \equiv 3 \pmod 8$.* Theo @prop:lqfm-finite, đường cônic $2Y^2 = X^2 - 17Z^2$ có một nghiệm $(X, Y, Z) \neq 0$ trên $\mathbb{F}_p$. Ta có thể đổi dấu của $X$ và $Z$. Vì $-1$ không là bình phương modulo $p$, một trong hai số $X$ và $-X$ là một bình phương $x^2$, và một trong hai số $Z$ và $-Z$ là một bình phương $z^2$. Vậy $(x, Y, z)$ là một nghiệm của @eq:lhmk-lind modulo $p$. Các đạo hàm là $4Y$, $4x^3$ và $68z^3$, nếu không kể dấu, và $p$ không là ước của $68$. Vậy nghiệm này trơn, và nó nâng lên được.
:::

@fig:lhmk-lind-reichardt cho thấy đường cong và các chỗ. Ví dụ tiếp theo nêu một nghiệm cho một vài số nguyên tố nhỏ.

::: figure fig:lhmk-lind-reichardt {fig=t5-lhmk-lind-reichardt width=0.95}
Đường cong $2y^2 = x^4 - 17$ trên $\mathbb{R}$, và lý do để có nghiệm trong $\mathbb{Q}_p$ với một vài số nguyên tố. Mỗi trường địa phương có một nghiệm, và các nghiệm này thuộc nhiều loại khác nhau. Không có điểm hữu tỉ nào trên đường cong.
:::

::: example ex:lhmk-lind-local (Một vài chỗ)
- Với $p = 3$: ở đây $17 \equiv 2$, và $(1, 1, 1)$ là một nghiệm modulo $3$, vì $1 - 17 = -16 \equiv 2$.
- Với $p = 5$: số $17 \equiv 2$ không là bình phương, và $2y^2 = -17$ có nghiệm $y \equiv 2 \pmod 5$, vì $8 \equiv -17 \equiv 3$.
- Với $p = 13$: số $17 \equiv 4$ là bình phương, và $-17 \equiv 9 \equiv 4^4$. Vậy $(4, 16, 1)$ là một nghiệm modulo $13$: $2 \cdot 256 = 512 \equiv 5$ và $256 - 17 = 239 \equiv 5$.
- Với $p = 17$: ta có $2 \equiv 6^2$, và một căn bậc hai $c \equiv 6$ của $2$ trong $\mathbb{Z}_{17}$ cho $(c, c, 0)$.
:::

Trở ngại nằm ở đâu? Đặt $X = x^2$ và $Z = z^2$. Đường cônic $2Y^2 = X^2 - 17Z^2$ có điểm hữu tỉ, chẳng hạn $(X, Y, Z) = (5, 2, 1)$, vì $25 - 17 = 8$. Vậy nó có vô số điểm hữu tỉ. Một nghiệm của @eq:lhmk-lind đòi hỏi một điểm sao cho $XZ$ là bình phương. Tại mỗi chỗ, có những điểm có tính chất này. Nhưng với mỗi điểm hữu tỉ, luật thuận nghịch cho thấy tính chất này sai tại một chỗ nào đó. Trở ngại lại là một công thức tích, nhưng nó bị che giấu, và không một chỗ riêng lẻ nào cho ta thấy nó.

Các phương trình bậc ba cũng có thể vi phạm nguyên lý. Năm 1951, Selmer chứng minh rằng phương trình
$$ 3x^3 + 4y^3 + 5z^3 = 0 $$ {#eq:lhmk-selmer}
có nghiệm trên $\mathbb{R}$ và trên mỗi $\mathbb{Q}_p$, và không có nghiệm nào trên $\mathbb{Q}$ [@selmer1951]. Chứng minh cần đến số học của các trường bậc ba. Trong cả hai ví dụ, phương trình mô tả một đường cong giống $1$, và T4 nghiên cứu vì sao nguyên lý không còn đúng với các đường cong như vậy.

::: pitfall pit:lhmk-one-prime (Hãy xét nhiều hơn một số nguyên tố)
Khi một phương trình không có nghiệm hữu tỉ, có thể không có chứng minh nào bằng một đồng dư thức. Với @eq:lhmk-lind, không modulo $m$ nào dùng được. Các nghiệm địa phương cho một nghiệm modulo $m$ mà trong đó, với mỗi số nguyên tố $p \mid m$, các số $x$, $y$ và $z$ không cùng chia hết cho $p$. Vậy tìm lâu hơn một modulo tốt cũng không giúp được gì. Chứng minh ở trên dùng một ước nguyên tố chưa biết của một số $y$ chưa biết, rồi dùng luật thuận nghịch.
:::

::: check chk:lhmk-failure
1. Phần đầu của chứng minh dùng việc $2$ là bình phương modulo $17$ ở đâu, và dùng việc $2$ không là lũy thừa bậc bốn ở đâu?
2. Tìm một nghiệm của @eq:lhmk-lind modulo $7$ và modulo $11$ với $x$, $y$, $z$ không đồng thời bằng $0$.
3. Phương trình $2y^2 = x^4 - 17$ có nghiệm với $x \in \mathbb{Z}_{17}$ và $y \in \mathbb{Z}_{17}$ không?
:::
