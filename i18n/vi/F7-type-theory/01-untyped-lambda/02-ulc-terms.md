---
title: Các λ-hạng thức thuần
source: content/F7-type-theory/01-untyped-lambda/02-ulc-terms.md
source_hash: "9b39bc45"
translator: agent
reviewed_by: ""
---

Mục này định nghĩa các hạng thức, vẽ chúng thành cây, và định nghĩa các biến tự do và các biến ràng buộc của chúng. Mục kết thúc với quy ước coi hai hạng thức chỉ khác nhau ở tên của các biến ràng buộc là bằng nhau.

## Hạng thức và cây

::: definition def:ulc-term (λ-hạng thức thuần)
Cố định một tập vô hạn các biến $x, y, z, x', y', \dots$. Các **λ-hạng thức thuần** được định nghĩa bởi các quy tắc sau:

1. mỗi biến $x$ là một λ-hạng thức thuần;
2. nếu $M$ và $N$ là các λ-hạng thức thuần, thì phép áp dụng $(M N)$ là một λ-hạng thức thuần;
3. nếu $x$ là một biến và $M$ là một λ-hạng thức thuần, thì phép trừu tượng hóa $(\lambda x.M)$ là một λ-hạng thức thuần.

Không có λ-hạng thức thuần nào khác. Trong chương này “hạng thức” nghĩa là λ-hạng thức thuần.
:::

::: lean def:ulc-term
:::

Các dấu ngoặc được bỏ đi theo ba quy ước. Các dấu ngoặc ngoài cùng được bỏ. Phép áp dụng kết hợp về bên trái, nên $M N P$ là $((M N) P)$. Thân của một $\lambda$ kéo dài sang phải xa nhất có thể, nên $\lambda x.M N$ là $\lambda x.(M N)$ chứ không phải $(\lambda x.M) N$. Ta cũng viết $\lambda x y.M$ thay cho $\lambda x.\lambda y.M$. Ví dụ, $\lambda x.x(\lambda y.yx)z$ là $(\lambda x.((x (\lambda y.(y x))) z))$.

Một hạng thức là một cây. Một biến là một lá. Một phép áp dụng là một nút có hai con, hàm ở bên trái và đối số ở bên phải. Một phép trừu tượng hóa $\lambda x.M$ là một nút có một con, thân $M$. @fig:ulc-tree vẽ cây của $\lambda x.x(\lambda y.yx)z$. Vì các hạng thức được dựng bằng các quy tắc, ta chứng minh các điều về mọi hạng thức bằng quy nạp theo các quy tắc đó, và ta định nghĩa các hàm trên hạng thức bằng đệ quy theo chúng ([[recursive-definition|định nghĩa đệ quy]]). Kích thước của một hạng thức là số nút của cây của nó. Một biến có kích thước $1$, hạng thức $M N$ có kích thước bằng $1$ cộng các kích thước của $M$ và $N$, và $\lambda x.M$ có kích thước bằng $1$ cộng kích thước của $M$. Hạng thức của @fig:ulc-tree có kích thước $9$.

::: figure fig:ulc-tree {fig=f7-ulc-tree width=0.8}
Cây của $\lambda x.x(\lambda y.yx)z$. Một nút áp dụng @ có hàm ở bên trái và đối số ở bên phải. Một cung nét đứt nối mỗi lần xuất hiện ràng buộc của một biến với $\lambda$ ràng buộc nó, tức là $\lambda$ gần nhất phía trên nó có cùng tên. Biến $z$, vẽ bằng màu thứ hai, là tự do.
:::

## Biến tự do và biến ràng buộc

Một lần xuất hiện của $x$ trong một hạng thức là ràng buộc khi nó nằm trong thân của một $\lambda x$ nào đó phía trên nó trong cây, và là tự do trong trường hợp ngược lại. $\lambda x$ ràng buộc nó là toán tử gần nhất phía trên nó. Đây là [[bound-variable|biến ràng buộc]] của F1 cho một toán tử ràng buộc mới, và là [[free-occurrence|xuất hiện tự do]] của F2.

::: definition def:ulc-free-variables (Biến tự do)
Tập $\operatorname{FV}(M)$ các biến tự do của một hạng thức $M$ được định nghĩa bằng đệ quy theo $M$:
$$ \operatorname{FV}(x) = \{ x \}, \qquad \operatorname{FV}(M N) = \operatorname{FV}(M) \cup \operatorname{FV}(N), \qquad \operatorname{FV}(\lambda x.M) = \operatorname{FV}(M) \setminus \{ x \}. $$
Một hạng thức $M$ là đóng khi $\operatorname{FV}(M) = \varnothing$.
:::

::: lean def:ulc-free-variables
:::

Với hạng thức của @fig:ulc-tree, $\operatorname{FV}(\lambda y.yx) = \{ x \}$ và $\operatorname{FV}(\lambda x.x(\lambda y.yx)z) = \{ z \}$. Một biến có thể vừa xuất hiện tự do vừa xuất hiện ràng buộc trong cùng một hạng thức: trong $x(\lambda x.x)$, biến $x$ thứ nhất là tự do và biến thứ hai là ràng buộc.

## Đổi tên biến ràng buộc

Các hạng thức $\lambda x.x$ và $\lambda y.y$ là hai cây khác nhau, nhưng cả hai đều biểu thị hàm đồng nhất, như $\int_0^1 t^2 \, dt$ và $\int_0^1 s^2 \, ds$ là cùng một số. Đổi tên một biến ràng buộc là an toàn khi tên mới không xuất hiện trong thân. Ta viết $M\{y/x\}$ cho $M$ với mỗi lần xuất hiện tự do của $x$ được thay bằng $y$; đây là một phép thay đơn giản một biến bằng một biến khác, không có đổi tên nào.

::: definition def:ulc-alpha (Tương đương α)
Quan hệ $M =_\alpha N$ được định nghĩa bằng đệ quy theo kích thước của $M$:

1. $x =_\alpha x$ với mỗi biến $x$;
2. $M N =_\alpha M' N'$ khi $M =_\alpha M'$ và $N =_\alpha N'$;
3. $\lambda x.M =_\alpha \lambda y.N$ khi $M\{z/x\} =_\alpha N\{z/y\}$ với một biến $z$ không xuất hiện trong $M$ lẫn trong $N$.

Hai hạng thức với $M =_\alpha N$ là tương đương α.
:::

::: lean def:ulc-alpha
:::

Điều kiện 3 so sánh các thân sau khi cả hai biến ràng buộc được đổi tên thành cùng một biến mới $z$; các thân đã đổi tên nhỏ hơn các phép trừu tượng hóa, nên phép đệ quy kết thúc. Vậy $\lambda x.x =_\alpha \lambda y.y$, và $\lambda x.\lambda y.x y =_\alpha \lambda y.\lambda x.y x$: đổi tên thành $z$ rồi thành $w$, và cả hai vế trở thành $z w$. Nhưng $\lambda x.x y \neq_\alpha \lambda y.y y$, vì các thân đã đổi tên $z y$ và $z z$ khác nhau. Trong điều kiện 3, cách chọn $z$ không quan trọng: nếu các thân khớp nhau với một biến mới, thì chúng khớp nhau với mọi biến không xuất hiện trong cả hai hạng thức, bằng quy nạp theo kích thước.

::: proposition prop:ulc-alpha (Các tính chất của tương đương α)
1. Quan hệ $=_\alpha$ là một [[equivalence-relation|quan hệ tương đương]].
2. Nếu $M =_\alpha N$, thì $\operatorname{FV}(M) = \operatorname{FV}(N)$.
3. Với mỗi hạng thức $M$ và mỗi tập hữu hạn $X$ các biến, có một hạng thức $N =_\alpha M$ mà các biến ràng buộc của nó đôi một khác nhau và khác các biến của $X$.
:::

::: proof
1. Tính phản xạ và tính đối xứng suy ra bằng quy nạp theo kích thước, vì các điều kiện 1 tới 3 là đối xứng. Với tính bắc cầu, cho $M =_\alpha N$ và $N =_\alpha P$, và quy nạp theo kích thước của $M$. Trong điều kiện 3, chọn một biến $z$ không xuất hiện trong cả ba hạng thức; nó dùng được cho cả hai cặp, vì cách chọn không quan trọng, và giả thiết quy nạp nối các thân đã đổi tên.
2. Bằng quy nạp theo kích thước của $M$. Trong điều kiện 3, $\operatorname{FV}(\lambda x.M) = \operatorname{FV}(M\{z/x\}) \setminus \{ z \}$ vì $z$ không xuất hiện trong $M$, và điều tương tự đúng cho $\lambda y.N$; giả thiết quy nạp cho $\operatorname{FV}(M\{z/x\}) = \operatorname{FV}(N\{z/y\})$.
3. Trước hết, nếu $A =_\alpha B$ và một biến $v$ không xuất hiện trong $A$ lẫn trong $B$, thì $A\{v/u\} =_\alpha B\{v/u\}$ với mỗi biến $u$. Ta chứng minh điều này bằng quy nạp theo kích thước của $A$, với một biến mới trong điều kiện 3 khác $u$ và $v$. Bây giờ quy nạp theo kích thước của $M$. Một biến không có biến ràng buộc nào. Nếu $M = P Q$, giả thiết quy nạp cho $P' =_\alpha P$ với tập $X$, rồi cho $Q' =_\alpha Q$ với $X$ có thêm các biến của $P'$, và điều kiện 2 cho $P' Q' =_\alpha P Q$. Nếu $M = \lambda x.P$, lấy một biến $z$ không xuất hiện trong $M$ lẫn trong $X$; có một biến như vậy, vì tập các biến là vô hạn. Hạng thức $P\{z/x\}$ có kích thước của $P$, nên giả thiết quy nạp cho $P' =_\alpha P\{z/x\}$ mà các biến ràng buộc của nó đôi một khác nhau và khác $X \cup \{ z \}$. Khi đó $\lambda z.P' =_\alpha \lambda x.P$ theo điều kiện 3: với một biến $w$ không xuất hiện trong cả hai hạng thức, sự kiện ở đầu phần này cho $P'\{w/z\} =_\alpha P\{z/x\}\{w/z\} = P\{w/x\}$.
:::

::: lean prop:ulc-alpha
:::

Từ nay ta coi các hạng thức tương đương α là bằng nhau, và ta viết $M = N$ thay cho $M =_\alpha N$. Với phần 3 của @prop:ulc-alpha, ta cũng theo quy ước của Barendregt [@barendregt1984, Section 2.1]. Trong một chứng minh hoặc một định nghĩa có hữu hạn hạng thức, các biến ràng buộc của chúng được chọn khác nhau và khác các biến tự do của chúng. Mọi định nghĩa dưới đây cho các kết quả tương đương α trên các hạng thức tương đương α, nên quy ước này là an toàn; @sec:ulc-de-bruijn làm cho điều này chính xác bằng một cách ký hiệu trong đó các hạng thức tương đương α là trùng nhau.

Lean xử lý tên ràng buộc theo cùng cách. Các hạng thức của nó giữ tên của các biến ràng buộc chỉ như gợi ý để in ra (@sec:ulc-de-bruijn), nên hai hàm chỉ khác nhau ở tên ràng buộc là cùng một hạng thức, và `rfl` chứng minh chúng bằng nhau.

```lean
example : (fun x : Nat => x) = (fun y : Nat => y) := rfl
example : (fun (f : Nat → Nat) (x : Nat) => f x) = (fun (g : Nat → Nat) (y : Nat) => g y) := rfl
```

Lean chấp nhận cả hai dòng mà không có thông báo nào.

::: check chk:ulc-terms
1. Hãy đặt mọi dấu ngoặc vào $\lambda x y.x y x$, và cho biết kích thước của nó.
2. Hãy tìm $\operatorname{FV}(\lambda x.x y(\lambda y.y z))$.
3. $\lambda x.x y$ và $\lambda y.y x$ có tương đương α không? Còn $\lambda x.\lambda y.y$ và $\lambda y.\lambda y.y$ thì sao?
:::
