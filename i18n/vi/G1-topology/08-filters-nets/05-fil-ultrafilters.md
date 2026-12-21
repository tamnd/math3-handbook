---
title: Siêu lọc và tính compact
source: content/G1-topology/08-filters-nets/05-fil-ultrafilters.md
source_hash: "39a58dec"
translator: agent
reviewed_by: ""
---

Trong F3, một siêu lọc trên một tập $X$ là một bộ lọc $\mathcal{U}$ chứa $A$ hoặc $X \setminus A$ với mỗi $A \subseteq X$ (@def:club-ultrafilter). Đây cũng chính là một bộ lọc tối đại, và nó chứa một phần của mỗi hợp mà nó chứa: $A \cup B \in \mathcal{U}$ kéo theo $A \in \mathcal{U}$ hoặc $B \in \mathcal{U}$ (@prop:club-ultrafilter-char). Bằng quy nạp, nếu $X = A_1 \cup \dots \cup A_k$ thì $\mathcal{U}$ chứa một $A_i$ nào đó. Với tiên đề chọn, mỗi bộ lọc nằm trong một siêu lọc, theo bổ đề Zorn (@thm:club-ultrafilter-exists). Siêu lọc chính tại một điểm $a$ là họ các tập chứa $a$. Nó hội tụ tới $a$, vì mỗi lân cận của $a$ chứa $a$. @fig:fil-ultrafilter cho thấy các lựa chọn mà một siêu lọc thực hiện.

::: figure fig:fil-ultrafilter {fig=g1-fil-ultrafilter width=1.0}
Một siêu lọc $\mathcal{U}$ trên hình vuông lấy một phía của mỗi cách chia hình vuông làm hai. (a) Nó lấy nửa bên trái. (b) Nó lấy phần bên ngoài một đĩa. (c) Nó lấy phần phía dưới. (d) Ba tập mà nó đã lấy gặp nhau trong một tập của $\mathcal{U}$, tập này khác rỗng.
:::

## Siêu lọc hội tụ tới các điểm tụ của nó

::: lemma lem:fil-ultra-cluster (Điểm tụ của một siêu lọc)
Một siêu lọc hội tụ tới mỗi điểm tụ của nó.
:::

::: proof
Cho $x$ là một điểm tụ của $\mathcal{U}$, và cho $N$ là một lân cận của $x$. Nếu $N \notin \mathcal{U}$ thì $X \setminus N \in \mathcal{U}$, và $N$ không gặp phần tử này. Điều này sai, nên $N \in \mathcal{U}$, và $\mathcal{U} \to x$.
:::

::: lean lem:fil-ultra-cluster
:::

::: proposition prop:fil-image-ultrafilter (Ảnh của siêu lọc)
Cho $f \colon X \to Y$ là một ánh xạ và $\mathcal{U}$ là một siêu lọc trên $X$. Khi đó $f(\mathcal{U})$ là một siêu lọc trên $Y$.
:::

::: lean prop:fil-image-ultrafilter
:::

Chứng minh là @exr:fil-image-ultra. Chương 9 dùng sự kiện này với các phép chiếu của một tích lên các nhân tử của nó.

Các lưới ứng với các siêu lọc có một tên riêng.

::: definition def:fil-universal-net (Lưới phổ dụng)
Một lưới trong $X$ là một **lưới phổ dụng** khi với mỗi $A \subseteq X$, nó cuối cùng nằm trong $A$ hoặc cuối cùng nằm trong $X \setminus A$.
:::

::: lean def:fil-universal-net
:::

Một lưới là phổ dụng khi và chỉ khi bộ lọc các phần đuôi của nó là một siêu lọc, vì bộ lọc các phần đuôi chứa các tập mà lưới cuối cùng nằm trong. Một lưới là hằng kể từ một chỉ số nào đó thì phổ dụng. Một dãy phổ dụng là hằng kể từ một chỉ số nào đó (@exr:fil-universal-sequence), nên lưới phổ dụng cần các tập chỉ số lớn hơn. Theo @lem:fil-ultra-cluster và phần 1 của @thm:fil-nets-filters, một lưới phổ dụng hội tụ tới mỗi điểm tụ của nó. Năm 1950, J. L. Kelley chứng tỏ rằng mỗi lưới có một lưới con phổ dụng [@kelley1950conv]; @exr:fil-universal-subnet đưa ra chứng minh, chứng minh này lấy một siêu lọc chứa bộ lọc các phần đuôi.

## Tính compact

Tính compact đòi hỏi mỗi phủ mở có một phủ con hữu hạn. Với bộ lọc, nó trở thành một phát biểu về giới hạn.

::: theorem thm:fil-compact-ultrafilters (Tính compact qua bộ lọc)
Với một không gian $X$, các phát biểu sau là tương đương.

1. $X$ compact.
2. Mỗi bộ lọc trên $X$ có một điểm tụ.
3. Mỗi siêu lọc trên $X$ hội tụ.
:::

::: proof
(1) kéo theo (2). Cho $\mathcal{F}$ là một bộ lọc trên $X$. Các tập đóng $\overline{A}$ với $A \in \mathcal{F}$ có tính chất giao hữu hạn, vì $\overline{A_1} \cap \dots \cap \overline{A_k}$ chứa $A_1 \cap \dots \cap A_k$, tập này là một phần tử của $\mathcal{F}$ nên khác rỗng. Theo @thm:tcpt-fip, có một điểm $x$ nằm trong mỗi $\overline{A}$, và nó là một điểm tụ của $\mathcal{F}$.

(2) kéo theo (3). Một siêu lọc có một điểm tụ, và nó hội tụ tới điểm này theo @lem:fil-ultra-cluster.

(3) kéo theo (1). Đây là @exr:fil-compact-proof. Chứng minh bắt đầu từ một họ các tập đóng có tính chất giao hữu hạn và mở rộng bộ lọc mà họ đó sinh ra thành một siêu lọc.
:::

::: lean thm:fil-compact-ultrafilters
:::

Bước từ (3) tới (1) dùng sự tồn tại của siêu lọc, và do đó dùng tiên đề chọn. Bước từ (1) tới (3) không cần phép chọn nào.

*Hình vuông là compact.* Phát biểu 3 cho một chứng minh rằng $[0, 1]^2$ compact. Cho $\mathcal{U}$ là một siêu lọc trên hình vuông. Cắt hình vuông thành bốn hình vuông cạnh $\tfrac12$, mỗi hình vuông có cạnh trái và cạnh dưới và không có cạnh phải và cạnh trên, trừ trên các cạnh ngoài của $[0, 1]^2$. Bốn phần này rời nhau và phủ hình vuông, nên đúng một phần trong số đó thuộc $\mathcal{U}$. Cắt phần này thành bốn theo cùng cách, và cứ thế tiếp tục. Các bao đóng của các hình vuông được chọn lồng nhau và đóng, với cạnh $2^{-k}$, nên chúng gặp nhau tại một điểm $x$. Một hình cầu $B(x, r)$ chứa mỗi hình vuông được chọn với $\sqrt{2} \cdot 2^{-k} < r$, nên nó thuộc $\mathcal{U}$, và $\mathcal{U} \to x$. @fig:fil-compact cho thấy bốn bước.

::: figure fig:fil-compact {fig=g1-fil-compact width=0.6}
Một siêu lọc $\mathcal{U}$ trên $[0, 1]^2$ chọn một trong bốn hình vuông ở mỗi bước. Các hình vuông được chọn có cạnh $\tfrac12$, $\tfrac14$, $\tfrac18$ và $\tfrac1{16}$ được vẽ với sắc độ đậm dần. Chúng thu dần về điểm $x$, và $\mathcal{U}$ hội tụ tới $x$.
:::

Chứng minh dùng hai sự kiện: ta có thể cắt hình vuông thành hữu hạn mảnh nhỏ, và các hình vuông đóng lồng nhau thì gặp nhau. Đó là hai nửa của định lý của N3 rằng một không gian mêtric đầy đủ và hoàn toàn bị chặn là compact. Chương 9 chứng minh bằng siêu lọc rằng mỗi tích của các không gian compact là compact, và @exr:fil-product-convergence cho bước đầu tiên.

::: theorem thm:fil-compact-nets (Tính compact qua lưới)
Một không gian $X$ compact khi và chỉ khi mỗi lưới trong $X$ có một lưới con hội tụ.
:::

::: proof
Cho $X$ compact và cho $(x_d)$ là một lưới trong $X$. Theo @thm:fil-compact-ultrafilters, bộ lọc các phần đuôi của nó có một điểm tụ $x$. Theo phần 1 của @thm:fil-nets-filters, $x$ là một điểm tụ của lưới, và @thm:fil-cluster-subnet cho một lưới con hội tụ tới $x$.

Ngược lại, giả sử mỗi lưới có một lưới con hội tụ, và cho $\mathcal{F}$ là một bộ lọc trên $X$. Lưới của $\mathcal{F}$ có một lưới con hội tụ, nên nó có một điểm tụ $x$ theo @thm:fil-cluster-subnet. Theo các phần 1 và 2 của @thm:fil-nets-filters, $x$ là một điểm tụ của $\mathcal{F}$. Vậy mỗi bộ lọc có một điểm tụ, và $X$ compact theo @thm:fil-compact-ultrafilters.
:::

::: lean thm:fil-compact-nets
:::

So sánh điều này với @prop:tcpt-omega-one: không gian $[0, \omega_1)$ compact theo dãy mà không compact. Mỗi dãy trong nó có một dãy con hội tụ, nhưng lưới $(\alpha)_{\alpha < \omega_1}$ không có điểm tụ nào trong $[0, \omega_1)$. Với mỗi $\beta < \omega_1$, lân cận $[0, \beta + 1)$ của $\beta$ không chứa $x_\alpha$ nào với $\alpha > \beta$. Vậy lưới không có lưới con hội tụ nào.

## Siêu lọc của một đại số Boole {#sec:fil-link-f2 link=F2}

Các tập con của $X$ tạo thành một [[boolean-algebra|đại số Boole]] $\mathcal{P}(X)$, với phép hợp, phép giao và phép lấy phần bù. Một bộ lọc trên $X$ là một [[boolean-filter|lọc]] của đại số này, và một siêu lọc trên $X$ là một [[ultrafilter|siêu lọc]] của nó. F2 đã chứng minh định lý Stone: mỗi đại số Boole $B$ đẳng cấu với một đại số các tập con của tập các siêu lọc của nó. [[stone-representation|Biểu diễn Stone]] gửi $b$ tới tập các siêu lọc chứa $b$. Các tập này tạo thành một cơ sở của một tôpô trên tập các siêu lọc. Với tôpô đó, tập các siêu lọc là một không gian Hausdorff compact, không gian Stone của $B$. Trong không gian này, các tập $\{ \mathcal{U} : b \in \mathcal{U} \}$ vừa mở vừa đóng. Với $B = \mathcal{P}(\mathbb{N})$, không gian Stone là không gian $\beta \mathbb{N}$ các siêu lọc trên $\mathbb{N}$, mà Chương 9 dựng như một compact hóa của $\mathbb{N}$.

::: check chk:fil-ultrafilters
1. Cho $\mathcal{U}$ là một siêu lọc không chính trên $\mathbb{N}$, và xem $\mathbb{N}$ là một không gian con của $\mathbb{R}$. Siêu lọc $\mathcal{U}$ có hội tụ trong $\mathbb{R}$ không? Phát biểu nào của @thm:fil-compact-ultrafilters sai với $\mathbb{R}$?
2. Trên một không gian với tôpô rời rạc, những siêu lọc nào hội tụ?
3. Trong chứng minh rằng $[0, 1]^2$ compact, tại sao $B(x, r)$ chứa hình vuông được chọn cạnh $2^{-k}$ khi $\sqrt{2} \cdot 2^{-k} < r$?
:::
