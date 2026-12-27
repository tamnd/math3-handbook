---
title: Định lý Jordan-Hölder
source: content/A3-groups/09-composition-series/02-jh-theorem.md
source_hash: "29869797"
translator: agent
reviewed_by: ""
---

Nhóm $\mathbb{Z}/60$ có 12 dãy hợp thành. @fig:jh-opening vẽ hai trong số đó, với các nhân tử $\mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/3, \mathbb{Z}/5$ theo một thứ tự và $\mathbb{Z}/5, \mathbb{Z}/3, \mathbb{Z}/2, \mathbb{Z}/2$ theo một thứ tự khác. Mười dãy còn lại cho cùng bốn nhân tử đó theo các thứ tự khác. Định lý của mục này nói rằng danh sách các nhân tử là như nhau với mọi dãy hợp thành của mọi nhóm hữu hạn.

## Dãy tương đương

::: definition def:jh-equivalent-series (Dãy tương đương)
Hai dãy á chuẩn tắc $G = G_0 \supseteq \dots \supseteq G_m = \{e\}$ và $G = H_0 \supseteq \dots \supseteq H_n = \{e\}$ của một nhóm $G$ là **tương đương** nếu $m = n$ và có một song ánh $\sigma$ của $\{0, 1, \dots, n - 1\}$ với
$$ G_i / G_{i+1} \cong H_{\sigma(i)} / H_{\sigma(i)+1} \qquad \text{for } i = 0, 1, \dots, n - 1 . $$
:::

::: lean def:jh-equivalent-series
:::

Nói bằng lời, hai dãy là tương đương khi chúng có cùng các nhân tử, không kể thứ tự và sai khác đẳng cấu, mỗi nhân tử được đếm theo số lần nó xuất hiện. Sự tương đương của các dãy là một quan hệ tương đương: lấy $\sigma$ là ánh xạ đồng nhất, rồi $\sigma^{-1}$, rồi hợp của hai song ánh. Ba dãy hợp thành của $\mathbb{Z}/12$ trong @fig:jh-z12-paths tương đương với nhau.

## Định lý

::: theorem thm:jh-jordan-holder (Định lý Jordan-Hölder)
Hai dãy hợp thành bất kỳ của một nhóm hữu hạn đều tương đương.
:::

::: proof
Ta dùng quy nạp theo $|G|$. Nếu $|G| = 1$, cả hai dãy đều có độ dài 0. Cho $|G| > 1$, và cho
$$ G = G_0 \supseteq G_1 \supseteq \dots \supseteq G_m = \{e\}, \qquad G = H_0 \supseteq H_1 \supseteq \dots \supseteq H_n = \{e\} $$
là các dãy hợp thành. Khi đó $m, n \geq 1$.

*Trường hợp $G_1 = H_1$.* Hai phần đuôi $G_1 \supseteq \dots \supseteq G_m$ và $H_1 \supseteq \dots \supseteq H_n$ là các dãy hợp thành của $G_1$, và $|G_1| < |G|$. Theo giả thiết quy nạp, chúng tương đương, nên $m = n$. Thêm nhân tử chung $G/G_1$ vào cả hai cho sự tương đương của hai dãy của $G$.

*Trường hợp $G_1 \neq H_1$.* Cả $G_1$ và $H_1$ đều chuẩn tắc trong $G$, nên $G_1 H_1$ là một nhóm con chuẩn tắc của $G$ chứa $G_1$. Nếu $G_1 H_1 = G_1$, thì $H_1 \subseteq G_1 \subsetneq G$, và tính tối đại của $H_1$ (@lem:jh-maximal-simple) cho $H_1 = G_1$, điều này sai. Vậy $G_1 \subsetneq G_1 H_1$, và tính tối đại của $G_1$ cho $G_1 H_1 = G$. Đặt $K = G_1 \cap H_1$, một nhóm con chuẩn tắc của $G$. Định lý đẳng cấu thứ hai (@thm:hom-second-isomorphism) cho
$$ G/G_1 = G_1 H_1 / G_1 \cong H_1 / K, \qquad G/H_1 = H_1 G_1 / H_1 \cong G_1 / K . $$ {#eq:jh-diamond}
Vậy $G_1/K$ và $H_1/K$ là đơn. Theo @prop:jh-existence, $K$ có một dãy hợp thành $K = K_0 \supseteq \dots \supseteq K_r = \{e\}$. Khi đó
$$ G_1 \supseteq K_0 \supseteq K_1 \supseteq \dots \supseteq K_r $$
là một dãy hợp thành của $G_1$ có độ dài $r + 1$. Theo giả thiết quy nạp, nó tương đương với $G_1 \supseteq G_2 \supseteq \dots \supseteq G_m$, nên $m - 1 = r + 1$. Tương tự, $n - 1 = r + 1$, và $H_1 \supseteq K_0 \supseteq \dots \supseteq K_r$ tương đương với $H_1 \supseteq H_2 \supseteq \dots \supseteq H_n$. Vậy bốn dãy sau của $G$ là tương đương, mỗi dãy với dãy tiếp theo:

1. $G \supseteq G_1 \supseteq G_2 \supseteq \dots \supseteq G_m$;
2. $G \supseteq G_1 \supseteq K_0 \supseteq \dots \supseteq K_r$, theo giả thiết quy nạp cho $G_1$;
3. $G \supseteq H_1 \supseteq K_0 \supseteq \dots \supseteq K_r$, vì theo @eq:jh-diamond, hai nhân tử đầu $G/G_1$ và $G_1/K$ của dãy 2 đẳng cấu với nhân tử thứ hai và nhân tử thứ nhất $H_1/K$ và $G/H_1$ của dãy 3;
4. $G \supseteq H_1 \supseteq H_2 \supseteq \dots \supseteq H_n$, theo giả thiết quy nạp cho $H_1$.

Vậy dãy đầu tiên tương đương với dãy cuối cùng.
:::

@fig:jh-proof-diamond cho thấy bước này của chứng minh. Với $G = \mathbb{Z}/6$, $G_1 = \langle 2 \rangle$ và $H_1 = \langle 3 \rangle$, hình thoi có $K = \{0\}$, và các nhân tử là $G/G_1 \cong H_1 \cong \mathbb{Z}/2$ và $G/H_1 \cong G_1 \cong \mathbb{Z}/3$.

::: figure fig:jh-proof-diamond {fig=a3-jh-proof-diamond width=0.6}
Bước của chứng minh. Các nhóm con chuẩn tắc tối đại $G_1$ và $H_1$ giao nhau tại $K$. Các cạnh đối diện của hình thoi mang các nhân tử đẳng cấu, cùng một màu: $G/G_1 \cong H_1/K$ và $G/H_1 \cong G_1/K$. Các đường nét đứt là phần còn lại của ba dãy hợp thành, xuống tới $\{e\}$.
:::

Theo @thm:jh-jordan-holder, độ dài của một dãy hợp thành của một nhóm hữu hạn $G$ và danh sách các nhân tử của nó, kể cả bội, chỉ phụ thuộc vào $G$. Ta gọi chúng là độ dài hợp thành và các nhân tử hợp thành của $G$. @sec:jh-refinement chứng minh lại định lý cho mọi nhóm có dãy hợp thành, hữu hạn hay không.

::: example ex:jh-z60 (Các dãy hợp thành của $\mathbb{Z}/60$)
Các nhóm con của $\mathbb{Z}/60$ là các $\langle 60/d \rangle$ cấp $d$, mỗi ước $d$ của 60 ứng với một nhóm con. Một dãy hợp thành bắt đầu tại cấp 60 và chia cấp cho một số nguyên tố ở mỗi bước, cho tới khi đạt tới 1. Vậy nó chia cho 2, 2, 3 và 5 theo một thứ tự nào đó, và mỗi thứ tự cho một dãy. Có $4!/2! = 12$ thứ tự của danh sách $2, 2, 3, 5$, và do đó có 12 dãy hợp thành, tất cả đều có các nhân tử $\mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/3, \mathbb{Z}/5$.
:::

## Lại nói về phân tích duy nhất

Các số nguyên cho ví dụ đầu tiên của định lý. F1 chứng minh rằng mọi số nguyên $n \geq 2$ là tích các số nguyên tố theo đúng một cách, không kể thứ tự (@thm:fundamental-theorem-arithmetic). Tính duy nhất cũng suy ra từ @thm:jh-jordan-holder.

::: corollary cor:jh-fta (Phân tích duy nhất)
Nếu $n = p_1 p_2 \cdots p_k = q_1 q_2 \cdots q_l$ với các số nguyên tố $p_i$ và $q_j$, thì $k = l$, và các $q_j$ là các $p_i$ theo một thứ tự nào đó.
:::

::: proof
Trong $\mathbb{Z}/n$, nhóm con $\langle d \rangle$ với một ước $d$ của $n$ có cấp $n/d$. Vậy trong chuỗi
$$ \mathbb{Z}/n \supseteq \langle p_1 \rangle \supseteq \langle p_1 p_2 \rangle \supseteq \dots \supseteq \langle p_1 \cdots p_k \rangle = \{0\} $$
nhân tử $\langle p_1 \cdots p_{i-1} \rangle / \langle p_1 \cdots p_i \rangle$ có cấp $p_i$. Một nhóm cấp nguyên tố là cyclic và đơn, nên chuỗi này là một dãy hợp thành với các nhân tử $\mathbb{Z}/p_1, \dots, \mathbb{Z}/p_k$. Các $q_j$ cho một dãy hợp thành thứ hai, với các nhân tử $\mathbb{Z}/q_1, \dots, \mathbb{Z}/q_l$. Theo @thm:jh-jordan-holder, $k = l$ và hai danh sách trùng nhau, không kể thứ tự và sai khác đẳng cấu. Vì $\mathbb{Z}/p \cong \mathbb{Z}/q$ kéo theo $p = q$, các danh sách số nguyên tố trùng nhau, không kể thứ tự.
:::

::: lean cor:jh-fta
:::

::: check chk:jh-theorem
1. Liệt kê các nhân tử hợp thành của $\mathbb{Z}/36$, và đếm các dãy hợp thành của nó.
2. Một nhóm hữu hạn $G$ có một dãy hợp thành với các nhân tử $\mathbb{Z}/2$, $\mathbb{Z}/3$, $\mathbb{Z}/2$. Tìm $|G|$. $G$ có thể có một dãy hợp thành độ dài 2 không?
3. Chứng minh rằng một nhóm hữu hạn là đơn khi và chỉ khi độ dài hợp thành của nó bằng 1.
:::
