---
title: Nhân chứng Henkin
source: content/F2-logic/07-first-order-completeness/02-henk-witnesses.md
source_hash: "e1631f05"
translator: agent
reviewed_by: ""
---

Trong một chứng minh ở F1, một mệnh đề “có một $x$ với $P(x)$” được dùng bằng cách đặt tên cho một phần tử như vậy: “gọi $c$ là phần tử sao cho $P(c)$”. Quy tắc ${\exists}\mathrm{E}$ của Chương 6 là dạng hình thức của bước này bên trong một phép suy dẫn. Trong mục này ta làm bước đó một lần cho xong, cho cả lý thuyết. Mỗi câu $\exists x \, \varphi$ nhận một hằng mới của riêng nó, và một tiên đề nói rằng hằng đó là một ví dụ nếu có ví dụ.

## Ngôn ngữ nhân chứng

Khi ta thêm các hằng cho các câu của $\mathcal{L}$, ngôn ngữ mới có những câu $\exists x \, \varphi$ mới nhắc tới các hằng mới, và các câu này cũng cần nhân chứng. Vì vậy các hằng được thêm vào theo từng tầng, và @fig:henk-witness-chain cho thấy dãy các ngôn ngữ.

::: definition def:henk-witness (Ngôn ngữ nhân chứng và tiên đề nhân chứng)
Cho $\mathcal{L}$ là một ngôn ngữ. Định nghĩa các ngôn ngữ $\mathcal{L}_0 \subseteq \mathcal{L}_1 \subseteq \mathcal{L}_2 \subseteq \cdots$ bằng đệ quy. Đặt $\mathcal{L}_0 = \mathcal{L}$. Với mỗi câu $\sigma$ của $\mathcal{L}_n$ có dạng $\exists x \, \varphi$ mà không phải là câu của $\mathcal{L}_{n - 1}$ (với $n \geq 1$), lấy một ký hiệu hằng mới $c_\sigma$, và cho $\mathcal{L}_{n + 1}$ là $\mathcal{L}_n$ thêm tất cả các hằng này. *Ngôn ngữ nhân chứng* là hợp $\mathcal{L}^{+} = \mathcal{L}_0 \cup \mathcal{L}_1 \cup \mathcal{L}_2 \cup \cdots$. Với một câu $\sigma = \exists x \, \varphi$ của $\mathcal{L}^{+}$, hằng $c_\sigma$ là **nhân chứng Henkin** của $\sigma$, và câu
$$ \exists x \, \varphi \to \varphi[c_\sigma/x] $$
là *tiên đề nhân chứng* của $\sigma$. Tập mọi tiên đề nhân chứng là $W$.
:::

Mỗi câu $\exists x \, \varphi$ của $\mathcal{L}^{+}$ là một xâu gồm hữu hạn ký hiệu, nên nó là một câu của một $\mathcal{L}_n$ nào đó, và $n$ nhỏ nhất như vậy cho nó một nhân chứng trong $\mathcal{L}_{n + 1}$. Vì $\exists x \, \varphi$ là một câu, $\varphi$ không có biến tự do nào khác $x$, và $\varphi[c_\sigma/x]$ là một câu. Một hằng thế được cho mỗi biến, nên không cần điều kiện nào.

::: figure fig:henk-witness-chain {fig=f2-henk-witness-chain width=0.95}
Dãy các ngôn ngữ cho $\mathcal{L} = \{P\}$ với một ký hiệu quan hệ một ngôi. Các câu $\exists x \, P(x)$, $\exists x \, \neg P(x)$ và $\exists x \, (x = x)$ của $\mathcal{L}_0$ nhận các nhân chứng $c_1$, $c_2$ và $c_3$ trong $\mathcal{L}_1$. Các câu $\exists x \, (x = c_1)$ và $\exists x \, (P(x) \wedge x \neq c_2)$ của $\mathcal{L}_1$ nhắc tới các hằng mới, và chúng nhận nhân chứng trong $\mathcal{L}_2$. Mỗi câu của $\mathcal{L}^{+}$ nhận nhân chứng của nó ở tầng ngay sau tầng của các hằng của nó.
:::

Tiên đề nhân chứng không nói rằng $\varphi[c_\sigma/x]$ đúng. Nó nói rằng nếu có phần tử nào thỏa $\varphi$, thì $c_\sigma$ thỏa $\varphi$. Trong một cấu trúc mà $\exists x \, \varphi$ đúng, ta có thể diễn giải $c_\sigma$ bằng một phần tử như vậy, và khi đó tiên đề đúng. Trong một cấu trúc mà $\exists x \, \varphi$ sai, tiên đề đúng với mọi giá trị của $c_\sigma$. Điều này cho một lý do ngữ nghĩa của định lý tiếp theo: mỗi mô hình của $T$ trở thành một mô hình của $T \cup W$ khi ta diễn giải các nhân chứng một cách hợp lý (@exr:henk-witness-semantic). Nhưng ta không thể dùng mô hình để chứng minh định lý đầy đủ, vì sự tồn tại của mô hình chính là điều ta muốn chứng minh. Chứng minh phải là cú pháp.

## Một hằng mới đóng vai một biến

Một hằng không xuất hiện ở đâu trong các giả thiết thì không mang thông tin gì, nên nó hành xử như một biến. Bổ đề tiếp theo nói chính xác điều này.

::: lemma lem:henk-new-constant (Một hằng mới đóng vai một biến)
Cho $D$ là một phép suy dẫn bậc nhất trong một ngôn ngữ có ký hiệu hằng $c$, và cho $y$ là một biến không xuất hiện trong $D$. Thay mỗi lần xuất hiện của $c$ trong $D$ bằng $y$. Kết quả $D'$ là một phép suy dẫn, và kết luận cùng các giả thiết mở của nó là của $D$ với $c$ được thay bằng $y$.
:::

::: proof
Viết $\psi'$ cho $\psi$ với $c$ được thay bằng $y$, và $t'$ cho cùng phép biến đổi đó trên một hạng thức $t$. Mỗi công thức $\psi$ của $D$ không có lần xuất hiện nào của $y$. Mỗi biến $x$ của $D$ khác $y$, nên $(\psi[t/x])' = \psi'[t'/x]$, bằng quy nạp theo $\psi$. Ta dùng quy nạp trên phép suy dẫn (@lem:pnd-induction-derivations) và kiểm tra rằng mỗi bước của $D$ trở thành một bước của cùng quy tắc. Các quy tắc của Chương 3 không có điều kiện nào trên hạng thức, và các phép rút bỏ của chúng không thay đổi. Với ${\forall}\mathrm{E}$ và ${\exists}\mathrm{I}$ với một hạng thức $t$ thế được cho $x$ trong $\varphi$, bước đó trở thành cùng quy tắc với hạng thức $t'$ trong $\varphi'$. Biến mới $y$ của $t'$ thế được, vì không lượng từ nào của $D$ ràng buộc $y$. Điều tương tự đúng với ${=}\mathrm{E}$. Với ${\forall}\mathrm{I}$ và ${\exists}\mathrm{E}$ theo $x$, các biến tự do của $\gamma'$ là các biến tự do của $\gamma$, thêm $y$ nếu $c$ xuất hiện trong $\gamma$. Vì $x \neq y$, $x$ tự do trong $\gamma'$ chỉ khi nó tự do trong $\gamma$, nên các điều kiện biến riêng vẫn đúng.
:::

::: corollary cor:henk-new-constant (Các hằng mà giả thiết không nhắc tới)
Cho $\Gamma$ là một tập công thức và $\varphi$ là một công thức.

1. Nếu $\Gamma \vdash \varphi$, hằng $c$ không xuất hiện trong $\Gamma$, và biến $y$ không xuất hiện trong $\varphi$, thì $\Gamma \vdash \varphi[y/c]$, trong đó $\varphi[y/c]$ là $\varphi$ với mỗi $c$ được thay bằng $y$.
2. Cho $\mathcal{L}'$ là $\mathcal{L}$ thêm các ký hiệu hằng mới. Nếu $\Gamma$ và $\varphi$ nằm trong $\mathcal{L}$ và một phép suy dẫn trong $\mathcal{L}'$ cho $\Gamma \vdash \varphi$, thì có một phép suy dẫn trong $\mathcal{L}$ cho $\Gamma \vdash \varphi$.
:::

::: proof
1. Cho $D$ suy dẫn $\varphi$ từ $\Gamma$, và cho $z$ là một biến không xuất hiện trong $D$ lẫn trong $\varphi$. Theo @lem:henk-new-constant, $D$ với $c$ được thay bằng $z$ suy dẫn $\varphi[z/c]$ từ cùng các giả thiết, vì $c$ không nằm trong chúng. Biến $z$ không tự do trong các giả thiết đó, nên ${\forall}\mathrm{I}$ cho $\forall z \, \varphi[z/c]$. Sau đó ${\forall}\mathrm{E}$ với hạng thức $y$ cho $\varphi[z/c][y/z] = \varphi[y/c]$. Hạng thức $y$ thế được, vì $y$ không xuất hiện trong $\varphi$.
2. Một phép suy dẫn $D$ trong $\mathcal{L}'$ dùng hữu hạn hằng mới. Thay lần lượt từng hằng bằng một biến không xuất hiện trong phép suy dẫn hiện có. Theo @lem:henk-new-constant, mỗi kết quả là một phép suy dẫn. Các giả thiết mở và kết luận không đổi, vì chúng nằm trong $\mathcal{L}$. Kết quả cuối cùng là một phép suy dẫn trong $\mathcal{L}$.
:::

Theo phần 2, một lý thuyết $T$ trong $\mathcal{L}$ suy dẫn ra cùng các câu của $\mathcal{L}$ khi ta xem nó như một lý thuyết trong một ngôn ngữ lớn hơn có thêm các hằng mới. Đặc biệt, $T$ phi mâu thuẫn trong $\mathcal{L}$ khi và chỉ khi nó phi mâu thuẫn trong $\mathcal{L}^{+}$, và ta không cần nói một phép suy dẫn của $\bot$ nằm trong ngôn ngữ nào.

## Nhân chứng giữ tính phi mâu thuẫn

Bổ đề tiếp theo thêm một tiên đề nhân chứng. Chứng minh của nó là dạng hình thức của lập luận “nếu $\exists x \, \varphi$ đúng, gọi $c$ là phần tử sao cho $\varphi(c)$; ngoài điều này ta không biết gì về $c$, nên không mâu thuẫn nào có thể nảy sinh”.

::: lemma lem:henk-one-witness (Một tiên đề nhân chứng)
Cho $S$ là một tập câu phi mâu thuẫn, cho $\exists x \, \varphi$ là một câu, và cho $c$ là một ký hiệu hằng không xuất hiện trong $S$ lẫn trong $\varphi$. Khi đó $S \cup \{\exists x \, \varphi \to \varphi[c/x]\}$ phi mâu thuẫn.
:::

::: proof
Giả sử $S \cup \{\exists x \, \varphi \to \varphi[c/x]\} \vdash \bot$. Theo ${\to}\mathrm{I}$, $S \vdash \neg (\exists x \, \varphi \to \varphi[c/x])$. Cho $y$ là một biến không xuất hiện trong $\varphi$. Theo phần 1 của @cor:henk-new-constant, $S \vdash \neg (\exists x \, \varphi \to \varphi[y/x])$, vì $c$ không nằm trong $\varphi$. Biến $y$ không tự do trong các câu của $S$, nên ${\forall}\mathrm{I}$ cho $S \vdash \chi$ với câu
$$ \chi = \forall y \, \neg (\exists x \, \varphi \to \varphi[y/x]) . $$
Ta chứng minh $\chi \vdash \bot$, để có $S \vdash \bot$, điều này sai. Hai phép suy dẫn ngắn từ Chương 3 cho $\neg (\alpha \to \beta) \vdash \alpha$ và $\neg (\alpha \to \beta), \beta \vdash \bot$ với mọi công thức $\alpha$ và $\beta$ (@exr:henk-two-derivations). Từ $\chi$, ${\forall}\mathrm{E}$ với hạng thức $y$ cho $\neg (\exists x \, \varphi \to \varphi[y/x])$, và phép suy dẫn thứ nhất cho $\exists x \, \varphi$. Giờ dùng ${\exists}\mathrm{E}$ trên $\exists x \, \varphi$ với giả thiết $[\varphi]^1$. Từ $\chi$, ${\forall}\mathrm{E}$ với hạng thức $x$ cho $\neg (\exists x \, \varphi \to \varphi)$. Hạng thức $x$ thế được cho $y$, vì $y$ chỉ xuất hiện ở những chỗ $x$ tự do trong $\varphi$. Cùng với $[\varphi]^1$, phép suy dẫn thứ hai cho $\bot$. Bước ${\exists}\mathrm{E}^1$ kết luận $\bot$. Điều kiện của nó được thỏa, vì $x$ không tự do trong $\bot$ hay trong câu $\chi$.
:::

::: theorem thm:henk-witness-conservative (Nhân chứng giữ tính phi mâu thuẫn)
Cho $T$ là một lý thuyết phi mâu thuẫn trong $\mathcal{L}$. Khi đó $T \cup W$ là một lý thuyết phi mâu thuẫn trong $\mathcal{L}^{+}$. Hơn nữa, với mỗi câu $\sigma$ của $\mathcal{L}$, $T \cup W \vdash \sigma$ khi và chỉ khi $T \vdash \sigma$.
:::

::: proof
Nếu $T \cup W \vdash \bot$, thì một tập hữu hạn $T \cup \{w_1, \dots, w_k\}$ với $w_i \in W$ suy dẫn ra $\bot$. Liệt kê các $w_i$ sao cho tầng của các hằng của chúng không giảm: nếu $w_i$ là tiên đề của một câu của $\mathcal{L}_n$ không nằm trong $\mathcal{L}_{n - 1}$, thì hằng $c_i$ của nó là mới trong $\mathcal{L}_{n + 1}$. Khi đó $c_j$ không xuất hiện trong $T$, vì $T$ nằm trong $\mathcal{L}$. Nó không xuất hiện trong $w_i$ với $i < j$, vì $w_i$ nằm trong $\mathcal{L}_{m + 1}$ với một $m \leq n$ nào đó và $c_i \neq c_j$. Nó cũng không xuất hiện trong công thức $\varphi_j$ của $w_j$, vì công thức này nằm trong $\mathcal{L}_n$. Theo @lem:henk-one-witness và quy nạp theo $j$, mỗi $T \cup \{w_1, \dots, w_j\}$ đều phi mâu thuẫn. Trường hợp $j = k$ mâu thuẫn với cách chọn các $w_i$. Ở đây $T$ phi mâu thuẫn trong $\mathcal{L}^{+}$ ngay từ đầu theo phần 2 của @cor:henk-new-constant.

Với khẳng định thứ hai, $T \vdash \sigma$ cho $T \cup W \vdash \sigma$ bằng cách làm yếu. Ngược lại, giả sử $T \cup W \vdash \sigma$ và $T \nvdash \sigma$. Khi đó $T \cup \{\neg \sigma\}$ là một lý thuyết phi mâu thuẫn trong $\mathcal{L}$, nên $T \cup \{\neg \sigma\} \cup W$ phi mâu thuẫn theo khẳng định thứ nhất. Nhưng nó suy dẫn ra $\sigma$ và $\neg \sigma$, đó là một mâu thuẫn.
:::

Khẳng định thứ hai nói rằng các tiên đề nhân chứng là *bảo toàn* trên $T$: chúng cho phép $T$ chứng minh những điều mới về các hằng mới, và không điều gì mới về các ký hiệu cũ.

::: check chk:henk-witnesses
1. Trong ngôn ngữ $\{P\}$, tầng nào là tầng đầu tiên chứa nhân chứng của $\exists x \, (x = c_{\exists x \, P(x)})$? Tầng nào là tầng đầu tiên chứa nhân chứng của $\exists x \, \exists y \, (x \neq y)$?
2. Vì sao @lem:henk-one-witness không còn đúng nếu $c$ xuất hiện trong $S$? Lấy $S = \{\neg P(c), \exists x \, P(x)\}$.
3. Trong chứng minh của @lem:henk-one-witness, vì sao $y$ không được xuất hiện trong $\varphi$? Thử $\varphi = \exists y \, (x \neq y)$ với $y$ ở chỗ của một biến mới.
:::
