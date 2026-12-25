---
title: "Môđun"
source: content/A7-commutative-algebra/04-primary-decomposition/06-pdec-modules.md
source_hash: "b084f493"
translator: agent
reviewed_by: ""
---

Chứng minh của Noether trong A4, @thm:noeth-lasker-noether, tách một iđêan thành các mảnh bất khả quy và chứng tỏ rằng mỗi mảnh là nguyên sơ. Không chỗ nào trong đó cần iđêan nằm bên trong $A$. Mục này chạy lại chính chứng minh đó cho một môđun con $N$ của một môđun Noether $M$, và tìm ra các căn như các iđêan nguyên tố liên kết của $M/N$.

## Môđun con nguyên sơ và môđun con bất khả quy

::: definition def:pdec-primary-submodule (Môđun con nguyên sơ)
Cho $M$ là một $A$-môđun. Một môđun con $N \neq M$ là một **môđun con nguyên sơ** nếu mọi ước của không trên $M/N$ đều lũy linh trên $M/N$. Tức là, nếu $ax \in N$ với một $x \in M \setminus N$ nào đó thì $a^n M \subseteq N$ với một $n \ge 1$ nào đó.
:::

::: lean def:pdec-primary-submodule
:::

Khi $M = A$, đây là một iđêan nguyên sơ. Tổng quát, iđêan $\operatorname{Ann}(M/N)$ là nguyên sơ. Cho $ab \in \operatorname{Ann}(M/N)$ với $b \notin \operatorname{Ann}(M/N)$. Khi đó $bx \notin N$ với một $x \in M$ nào đó, và $a(bx) \in N$, nên $a^n M \subseteq N$ và $a^n \in \operatorname{Ann}(M/N)$. Vậy $\mathfrak{p} = \operatorname{rad}(\operatorname{Ann}(M/N))$ là nguyên tố, và ta gọi $N$ là một môđun con $\mathfrak{p}$-nguyên sơ. Iđêan nguyên tố này là tập các $a$ với $a^n M \subseteq N$ cho một $n$ nào đó. Một giao hữu hạn $N = N_1 \cap \dots \cap N_r$ của các môđun con $\mathfrak{p}$-nguyên sơ là $\mathfrak{p}$-nguyên sơ. Iđêan $\operatorname{Ann}(M/N)$ là giao của các $\operatorname{Ann}(M/N_i)$, nên căn của nó là $\mathfrak{p}$. Nếu $ax \in N$ và $x \notin N$ thì $x \notin N_j$ với một $j$ nào đó, nên $a \in \mathfrak{p}$, và $a^n M \subseteq N$ với một $n$ nào đó.

::: definition def:pdec-irreducible (Môđun con bất khả quy)
Một môđun con $N \neq M$ là một **môđun con bất khả quy** của $M$ nếu $N = N_1 \cap N_2$ với các môđun con $N_1$ và $N_2$ kéo theo $N = N_1$ hoặc $N = N_2$. Khi $M = A$, nó là một **iđêan bất khả quy**.
:::

::: lean def:pdec-irreducible
:::

Trong $\mathbb{Z}$, các iđêan bất khả quy là $(0)$ và các $(p^n)$ với $p$ nguyên tố và $n \ge 1$. Một iđêan bất khả quy là nguyên sơ theo @prop:pdec-irreducible-primary dưới đây, nên nó nằm trong danh sách này. Ngược lại, các iđêan chứa $(p^n)$ lập thành một xích, và $(0)$ không là giao của hai iđêan khác không. Trong $k[x, y]$, các iđêan $(x^2, y)$ và $(x, y^3)$ là bất khả quy (@exr:pdec-staircase), nhưng $(x, y)^2 = (x^2, y) \cap (x, y^2)$ thì không.

::: proposition prop:pdec-irreducible-primary (Môđun con bất khả quy là nguyên sơ)
Cho $M$ là một $A$-môđun Noether.

1. Mọi môđun con $N \neq M$ đều là giao của hữu hạn môđun con bất khả quy.
2. Mọi môđun con bất khả quy của $M$ đều là nguyên sơ.
:::

::: proof
Với phần 1, giả sử tập các môđun con $N \neq M$ không có biểu diễn như vậy là khác rỗng. Vì $M$ là Noether nên tập này có một phần tử tối đại $N$. Khi đó $N$ không bất khả quy, nên $N = N_1 \cap N_2$ với $N_1 \neq N$ và $N_2 \neq N$. Không môđun nào trong hai môđun đó bằng $M$, vì $N = M \cap N_2$ sẽ cho $N = N_2$. Do tính tối đại, cả hai đều là giao hữu hạn của các môđun con bất khả quy, và $N$ cũng vậy, mâu thuẫn.

Với phần 2, cho $N$ là bất khả quy và $\bar M = M/N$. Các môđun con của $\bar M$ tương ứng với các môđun con của $M$ chứa $N$, và sự tương ứng này bảo toàn giao, nên $0$ là bất khả quy trong $\bar M$. Cho $a \in A$ triệt tiêu một $\bar x \neq 0$ nào đó trong $\bar M$. Các hạt nhân $K_n$ của phép nhân với $a^n$ trên $\bar M$ lập thành một xích tăng, nên $K_n = K_{n + 1}$ với một $n$ nào đó. Ta khẳng định $a^n \bar M \cap K_1 = 0$. Nếu $y = a^n z$ và $ay = 0$ thì $z \in K_{n + 1} = K_n$, nên $y = 0$. Bây giờ $K_1 \neq 0$, vì nó chứa $\bar x$. Do $0$ bất khả quy, $a^n \bar M = 0$, tức là $a^n M \subseteq N$.
:::

::: lean prop:pdec-irreducible-primary
:::

Khi $M = A$, đây là chứng minh của A4, @thm:noeth-lasker-noether, với các hạt nhân của $a^n$ thay cho các linh hóa tử $\operatorname{Ann}(b^n)$. Một iđêan nguyên sơ không nhất thiết bất khả quy: $(x, y)^2$ là nguyên sơ theo @prop:pdec-maximal-radical.

## Phân tích của môđun con

::: corollary cor:pdec-modules (Phân tích nguyên sơ của môđun)
Cho $A$ là Noether, $M$ là một $A$-môđun hữu hạn sinh, và $N \neq M$ là một môđun con.

1. Có một phân tích $N = N_1 \cap \dots \cap N_r$ trong đó $N_i$ là một môđun con $\mathfrak{p}_i$-nguyên sơ, các $\mathfrak{p}_i$ đôi một khác nhau, và không $N_i$ nào chứa giao của các môđun còn lại.
2. Với mọi phân tích như vậy, $\{\mathfrak{p}_1, \dots, \mathfrak{p}_r\} = \operatorname{Ass}(M/N)$.
:::

::: proof
Môđun $M$ là Noether theo A4, @prop:noeth-fg-module. Phần 1 của @prop:pdec-irreducible-primary viết $N$ thành một giao hữu hạn của các môđun con bất khả quy, và chúng là nguyên sơ theo phần 2. Gộp các mảnh có cùng một căn, rồi bỏ các mảnh thừa, như với iđêan.

Với phần 2, trước hết ta chứng minh $\operatorname{Ass}(M/N_i) = \{\mathfrak{p}_i\}$. Cho $\bar x \neq 0$ trong $M/N_i$ và $a \bar x = 0$. Khi đó $a^n M \subseteq N_i$ với một $n$ nào đó, nên $a \in \mathfrak{p}_i$. Do đó $\operatorname{Ann}(\bar x) \subseteq \mathfrak{p}_i$. Nếu $\operatorname{Ann}(\bar x) = \mathfrak{p}$ là nguyên tố thì nó chứa $\operatorname{Ann}(M/N_i)$, nên chứa căn $\mathfrak{p}_i$, và $\mathfrak{p} = \mathfrak{p}_i$. Tập $\operatorname{Ass}(M/N_i)$ khác rỗng theo @prop:pdec-ass-nonempty, nên nó bằng $\{\mathfrak{p}_i\}$.

Ánh xạ $M/N \to \bigoplus_i M/N_i$ là đơn ánh, vì hạt nhân của nó là $\bigcap_i N_i / N = 0$. Phần 1 của @prop:pdec-ass-exact cho $\operatorname{Ass}(M/N) \subseteq \operatorname{Ass}(\bigoplus_i M/N_i)$, và bằng quy nạp theo $r$ nó cho thấy tập sau nằm trong $\bigcup_i \operatorname{Ass}(M/N_i) = \{\mathfrak{p}_1, \dots, \mathfrak{p}_r\}$. Ngược lại, cố định $i$ và đặt $N'_i = \bigcap_{j \neq i} N_j$. Khi đó $N'_i \cap N_i = N$, nên $N'_i / N$ được ánh xạ đơn ánh vào $M/N_i$. Nó khác $0$, vì phân tích là tối tiểu. Vậy $\operatorname{Ass}(N'_i/N)$ khác rỗng, và nó nằm trong $\operatorname{Ass}(M/N_i) = \{\mathfrak{p}_i\}$. Vì $N'_i/N \subseteq M/N$, ta được $\mathfrak{p}_i \in \operatorname{Ass}(M/N)$.
:::

::: lean cor:pdec-modules
:::

Với $M = A$ và $N = I$, điều này cho lại @prop:pdec-ass-decomposition, theo một con đường khác. Định lý duy nhất thứ hai cũng đúng cho môđun. Gọi $\mathfrak{p}_i$ là cô lập nếu không có $\mathfrak{p}_j$ nào khác nằm trong nó. Khi đó $N_i$ là tập các $x \in M$ với $sx \in N$ cho một $s \notin \mathfrak{p}_i$ nào đó. Nếu $sx \in N \subseteq N_i$ với $s \notin \mathfrak{p}_i$ thì $x \in N_i$, vì $N_i$ là $\mathfrak{p}_i$-nguyên sơ. Ngược lại, với mỗi $j \neq i$, có một $s_j \in \mathfrak{p}_j \setminus \mathfrak{p}_i$ có một lũy thừa ánh xạ $M$ vào $N_j$. Tích $s$ của các lũy thừa này nằm ngoài $\mathfrak{p}_i$, và $sx \in N$ với mọi $x \in N_i$.

::: example ex:pdec-module-z (Một môđun có iđêan nguyên tố nhúng)
Cho $M = \mathbb{Z} \oplus \mathbb{Z}/2$ và $N = 0$. Phần tử $(1, 0)$ có linh hóa tử $(0)$, và $(0, 1)$ có linh hóa tử $(2)$, nên cả hai iđêan nguyên tố này đều nằm trong $\operatorname{Ass} M$. Các phần 1 và 2 của @prop:pdec-ass-exact, áp dụng cho $0 \to \mathbb{Z} \to M \to \mathbb{Z}/2 \to 0$, chứng tỏ rằng không còn iđêan nào khác. Vậy $\operatorname{Ass} M = \{(0), (2)\}$, và $(2)$ là nhúng. Hai phân tích là
$$ 0 = (0 \oplus \mathbb{Z}/2) \cap (\mathbb{Z} \oplus 0) = (0 \oplus \mathbb{Z}/2) \cap \mathbb{Z}(1, 1) . $$
Thương cho $0 \oplus \mathbb{Z}/2$ là $\mathbb{Z}$, nên mảnh đó là $(0)$-nguyên sơ. Các thương cho $\mathbb{Z} \oplus 0$ và cho $\mathbb{Z}(1, 1)$ đều có hai phần tử, nên các mảnh này là $(2)$-nguyên sơ. Mảnh cô lập $0 \oplus \mathbb{Z}/2$ là môđun con xoắn trong cả hai phân tích, còn mảnh nhúng thì di chuyển.
:::

::: check chk:pdec-modules
1. Chứng minh rằng $2\mathbb{Z} \oplus 3\mathbb{Z} = (2\mathbb{Z} \oplus \mathbb{Z}) \cap (\mathbb{Z} \oplus 3\mathbb{Z})$ là một phân tích nguyên sơ trong $\mathbb{Z}^2$, và tìm $\operatorname{Ass}(\mathbb{Z}^2 / (2\mathbb{Z} \oplus 3\mathbb{Z}))$.
2. Phần tử $0$ có bất khả quy trong $\mathbb{Z}/4$ không? Trong $\mathbb{Z}/6$ thì sao?
3. Với những $a \ge 1$ nào thì $0 = (0 \oplus \mathbb{Z}/2) \cap \mathbb{Z}(a, 1)$ là một phân tích nguyên sơ trong $\mathbb{Z} \oplus \mathbb{Z}/2$?
:::
