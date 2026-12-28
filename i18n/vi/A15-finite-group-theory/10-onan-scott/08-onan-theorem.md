---
title: "Định lý"
source: content/A15-finite-group-theory/10-onan-scott/08-onan-theorem.md
source_hash: "be0bf406"
translator: agent
reviewed_by: ""
---

Bây giờ ta có năm kiểu: kiểu afin, kiểu hầu đơn, kiểu đường chéo, kiểu tích và kiểu tích vòng hoa xoắn. Mỗi kiểu được định nghĩa cho một nhóm nguyên thủy, qua đế và tác động của nó. Trong mục này, ta chứng minh rằng mỗi nhóm nguyên thủy hữu hạn thuộc đúng một trong các kiểu đó.

## Tọa độ từ một nhóm con ổn định có dạng tích

Vẫn còn thiếu một bước. Nếu $N_x$ là một tích của các nhóm con của các phần của $N$, ta muốn tìm các tọa độ trên $X$. Bàn cờ của Mục 10.1 cho thấy cách làm. Ở đó $N_x = A_4 \times A_4$, và tọa độ thứ nhất của một ô là một lớp kề của $A_4$ trong nhân tử thứ nhất $A_5$. Nhóm tác động lên tọa độ này lớn hơn $A_5$. Nó gồm mọi thứ mà $G$ làm với nhân tử thứ nhất.

::: lemma lem:onan-coordinates (Tọa độ) {lean="none: không có trong Mathlib"}
Cho $G \le \operatorname{Sym}(X)$ là nguyên thủy với đế không abel $N$, và cho $x \in X$. Giả sử $N = M_1 \times \dots \times M_l$ với $l \ge 2$, phép liên hợp bởi $G$ hoán vị bắc cầu $M_1, \dots, M_l$, và
$$
N_x = S_1 \times \dots \times S_l , \qquad S_i \le M_i , \qquad 1 \ne S_1 \ne M_1 .
$$ {#eq:onan-stabilizer-product}
Cho $H$ và $Q$ là các ảnh của $N_G(M_1)$ và $N_{G_x}(M_1)$ trong $\operatorname{Aut}(M_1)$ dưới phép liên hợp, và cho $Y = H/Q$. Khi đó $H$ tác động trung thành và nguyên thủy lên $Y$. Đế của nó là $\operatorname{Inn}(M_1) \cong M_1$, và nhóm con ổn định của điểm $Q$ trong đế này là ảnh của $S_1$. Nhóm $G$ đẳng cấu hoán vị với một nhóm $G'$ với $\operatorname{Soc}(H)^l \le G' \le H \wr S_l$ trong tác động tích lên $Y^l$, và $\operatorname{Soc}(G') = \operatorname{Soc}(H)^l$.
:::

Chứng minh có hai phần. Phần thứ nhất nghiên cứu $H$, dùng @lem:onan-maximal-invariant cho $G$ rồi dùng lại cho $H$. Phần thứ hai viết ra phép nhúng. Để làm điều này, ta chọn các phần tử của $G_x$ đưa $M_1$ tới các $M_i$ khác.

::: proof
Vì $N$ bắc cầu, $G = NG_x$, và $N$ chuẩn hóa mỗi $M_i$. Vậy $G_x$ hoán vị bắc cầu $M_1, \dots, M_l$. Chọn $g_i \in G_x$ với $g_iM_1g_i^{-1} = M_i$ và $g_1 = 1$. Vì $S_i = N_x \cap M_i$, ta cũng có $g_iS_1g_i^{-1} = S_i$.

Cho $\pi \colon N_G(M_1) \to H$ là tác động lên $M_1$. Tâm của $M_1$ là $1$, nên $\pi$ là đơn ánh trên $M_1$, và ta đồng nhất $M_1$ với $\pi(M_1) = \operatorname{Inn}(M_1)$. Các nhóm $M_2, \dots, M_l$ nằm trong $\ker \pi$, nên $\pi(N) = M_1$. Từ $N_G(M_1) = N \cdot N_{G_x}(M_1)$, ta được $H = M_1Q$.

*Bước 1: trải ra.* Cho $R \le M_1$ là $Q$-bất biến, và cho $J = \prod_i g_iRg_i^{-1}$. Ta khẳng định rằng $J$ là $G_x$-bất biến. Cho $g \in G_x$ và $gM_ig^{-1} = M_j$. Khi đó $g_j^{-1}gg_i$ nằm trong $N_{G_x}(M_1)$, nên nó chuẩn hóa $R$. Do đó $g$ biến $g_iRg_i^{-1}$ thành $g_jRg_j^{-1}$.

*Bước 2: $S_1$ tối đại trong số các nhóm con $Q$-bất biến của $M_1$ khác $M_1$.* Nó là $Q$-bất biến, vì $G_x$ chuẩn hóa $N_x$. Cho $S_1 \le R \le M_1$ với một nhóm $R$ là $Q$-bất biến. Nhóm $J$ của Bước 1 chứa $N_x$. Theo @lem:onan-maximal-invariant, $J = N_x$ hoặc $J = N$, nên $R = S_1$ hoặc $R = M_1$.

*Bước 3: một nhóm con chuẩn tắc $R$ của $H$ với $R \le S_1$ là $1$.* Nhóm $J$ của Bước 1 là $G_x$-bất biến. Nó chuẩn tắc trong $N$, vì $R$ chuẩn tắc trong $M_1$. Vậy $J$ chuẩn tắc trong $G = NG_x$. Nó nằm trong $N_x$, nên nó giữ cố định $x$, và khi đó nó giữ cố định mọi điểm. Do đó $J = 1$.

*Bước 4: $Q \cap M_1 = S_1$.* Nhóm $Q \cap M_1$ là $Q$-bất biến và chứa $S_1$. Nếu nó không phải là $S_1$, thì nó là $M_1$ theo Bước 2. Khi đó $M_1 \le Q$ chuẩn hóa $S_1$, và $S_1$ chuẩn tắc trong $M_1Q = H$. Theo Bước 3, điều này cho $S_1 = 1$, trái với giả thiết.

*Bước 5: $H$ tác động nguyên thủy và trung thành lên $Y$.* Vì $H = M_1Q$, nhóm con chuẩn tắc $M_1$ bắc cầu trên $Y$. Nhóm con ổn định của điểm $Q$ trong $M_1$ là $S_1$ theo Bước 4. Theo Bước 2 và @lem:onan-maximal-invariant, $H$ là nguyên thủy. Cho $R$ là hạt nhân của tác động. Khi đó $R \cap M_1$ chuẩn tắc trong $H$ và nằm trong $S_1$, nên nó là $1$ theo Bước 3. Do đó $R$ giao hoán với mọi phần tử của $M_1$ (@lem:sdp-commute). Một tự đẳng cấu $\alpha$ của $M_1$ giao hoán với mọi $c_t$ thỏa mãn $c_{\alpha(t)} = c_t$ theo @eq:gfit-inner-conjugate, nên $\alpha = 1$. Vậy $C_H(M_1) = 1$ và $R = 1$.

*Bước 6: $\operatorname{Soc}(H) = M_1$.* Một nhóm con chuẩn tắc tối tiểu của $H$ không nằm trong $M_1$ sẽ giao hoán với mọi phần tử của $M_1$, và $C_H(M_1) = 1$. Vậy $\operatorname{Soc}(H) \le M_1$. Là một nhóm con chuẩn tắc của $M_1$, nó là một tích của một số nhân tử đơn của $M_1$. Tích của các nhân tử khác cũng chuẩn tắc trong $H$. Nếu tích này khác $1$, nó sẽ chứa một nhóm con chuẩn tắc tối tiểu của $H$ nằm ngoài đế. Vậy $\operatorname{Soc}(H) = M_1$.

*Bước 7: phép nhúng.* Với $g \in G$, cho $\sigma \in S_l$ là hoán vị với $gM_ig^{-1} = M_{\sigma(i)}$. Phần tử
$$
u_i(g) = g_i^{-1} \, g \, g_{\sigma^{-1}(i)}
$$ {#eq:onan-embedding-entry}
biến $M_1$ thành $M_{\sigma^{-1}(i)}$, rồi thành $M_i$, rồi trở lại $M_1$. Vậy nó nằm trong $N_G(M_1)$. Ta định nghĩa
$$
\Phi(g) = \big(\pi(u_1(g)), \dots, \pi(u_l(g))\big) \, \sigma \ \in \ H \wr S_l .
$$ {#eq:onan-embedding-map}
Cho $h \in G$ có hoán vị $\rho$. Phần tử của $\Phi(g)\Phi(h)$ ở vị trí $i$ là $\pi(u_i(g)) \, \pi(u_{\sigma^{-1}(i)}(h))$. Tích của hai đối số là
$$
g_i^{-1} \, g \, g_{\sigma^{-1}(i)} \cdot g_{\sigma^{-1}(i)}^{-1} \, h \, g_{\rho^{-1}\sigma^{-1}(i)} = g_i^{-1} \, gh \, g_{(\sigma\rho)^{-1}(i)} = u_i(gh) .
$$
Vậy $\Phi$ là một đồng cấu. Nếu $\Phi(g) = 1$, thì $\sigma = 1$ và mỗi $g_i^{-1}gg_i$ giao hoán với mọi phần tử của $M_1$. Vậy $g$ giao hoán với mọi phần tử của mọi $M_i$, và $g \in C_G(N) = 1$ theo @prop:onan-embedding. Do đó $\Phi$ là đơn ánh. Với $n = m_1 \cdots m_l$, trong đó $m_i \in M_i$, phần tử ở vị trí $i$ là $g_i^{-1}m_ig_i \in M_1$. Vậy $\Phi(N) = M_1^l = \operatorname{Soc}(H)^l$.

*Bước 8: tác động.* Cho $G' = \Phi(G)$ và $y = (Q, \dots, Q) \in Y^l$. Với $g \in G_x$, mọi $u_i(g)$ nằm trong $N_{G_x}(M_1)$, nên $\Phi(g)$ giữ cố định $y$. Nhóm $\Phi(N) = M_1^l$ bắc cầu trên $Y^l$, và $|Y| \ge 2$. Vậy nhóm con ổn định của $y$ trong $G'$ không phải là $G'$, và nó chứa $\Phi(G_x)$. Vì $G_x$ tối đại trong $G$, nhóm con ổn định là $\Phi(G_x)$. Theo @prop:prim-cosets, tác động của $G$ lên $X$ và tác động của $G'$ lên $Y^l$ đều là tác động lên các lớp kề của $G_x$. Vậy chúng tương đương với nhau, và đế của $G'$ là $\Phi(N)$.
:::

Bước 4 dùng $S_1 \ne 1$. Với $N$ chính quy, phép dựng vẫn cho một nhóm $H$, nhưng $Q \cap M_1$ có thể là cả $M_1$. Điều này xảy ra trong @ex:onan-twisted-a6, ở đó $H = Q$ và $Y$ chỉ là một điểm.

## Phát biểu và chứng minh

::: theorem thm:onan-scott (O'Nan-Scott) {lean="none: không có trong Mathlib"}
Cho $X$ là một tập hữu hạn, $G \le \operatorname{Sym}(X)$ là một nhóm nguyên thủy, $N = \operatorname{Soc}(G)$ và $x \in X$. Khi đó $G$ thuộc đúng một trong năm kiểu trong bảng.

| Kiểu | Đế $N$ | Nhóm con ổn định $N_x$ | Bậc $\lvert X \rvert$ |
| --- | --- | --- | --- |
| 1. Kiểu afin | $(\mathbb{Z}/p)^d$ | $1$ | $p^d$ |
| 2. Kiểu hầu đơn | $T$ | $T_x \ne T$ | $\lvert T : T_x \rvert$ |
| 3. Kiểu đường chéo | $T^k$, $k \ge 2$ | nhóm con chéo đầy đủ, $\cong T$ | $\lvert T \rvert^{k-1}$ |
| 4. Kiểu tích | $T^k$, $k = lm$, $l \ge 2$ | $S^l$, trong đó $1 \ne S < T^m$ | $\lvert T^m : S \rvert^l$ |
| 5. Kiểu tích vòng hoa xoắn | $T^k$, $k \ge 2$ | $1$ | $\lvert T \rvert^k$ |

Ở đây $T$ là một nhóm đơn không abel. Trong kiểu 4, nhóm $S$ là nhóm con ổn định của một điểm trong đế $T^m$ của một nhóm nguyên thủy $H$. Nhóm $H$ này thuộc kiểu hầu đơn nếu $m = 1$, và thuộc kiểu đường chéo nếu $m \ge 2$.

Giả sử giả thuyết Schreier đúng. Khi đó ta còn có $T_x \ne 1$ trong kiểu 2, và $k \ge 6$ trong kiểu 5.
:::

Đây là **định lý O'Nan-Scott**. Chứng minh đi theo ba hình dạng của $N_x$ trong Mục 10.2. Nếu $N_x = 1$, ta có kiểu tích vòng hoa xoắn. Nếu $N_x \ne 1$ và các phép chiếu của $N_x$ lên các nhân tử không phải là toàn ánh, thì $N_x$ là một tích, và ta dùng @lem:onan-coordinates. Nếu chúng là toàn ánh, bổ đề Scott cho các khối. Một khối dẫn tới kiểu đường chéo, và nhiều khối lại dẫn tới bổ đề kia. @fig:onan-types cho thấy thứ tự của các câu hỏi.

::: proof
Nếu $N$ abel, thì $G$ thuộc kiểu afin theo định nghĩa, và $N$ chính quy. Từ đây trở đi, cho $N = T_1 \times \dots \times T_k$ với $T_i \cong T$ là nhóm đơn không abel. Nếu $k = 1$, thì $G$ thuộc kiểu hầu đơn theo định nghĩa. Cho $k \ge 2$. Cho $R_i$ là ảnh của phép chiếu của $N_x$ lên $T_i$.

*Trường hợp A: $N_x = 1$.* Khi đó $G$ thuộc kiểu tích vòng hoa xoắn theo định nghĩa.

*Trường hợp B: $N_x \ne 1$ và $R_i \ne T_i$ với một $i$ nào đó.* Nếu $G$ có hai nhóm con chuẩn tắc tối tiểu, thì mọi $R_i$ sẽ bằng $T_i$ theo @prop:onan-two-minimal. Vậy $N$ là một nhóm con chuẩn tắc tối tiểu, và $G$ hoán vị bắc cầu các nhân tử. Theo Mục 10.2, ta có $N_x = R_1 \times \dots \times R_k$ với $1 \ne R_i \ne T_i$ cho mọi $i$. Ta áp dụng @lem:onan-coordinates với $l = k$, $M_i = T_i$ và $S_i = R_i$. Nhóm $H$ có đế $T_1$, nên nó thuộc kiểu hầu đơn. Nhóm con ổn định $R_1$ trong đế khác $1$, nên đế không chính quy. Do đó $G$ thuộc kiểu tích với $m = 1$.

*Trường hợp C: $R_i = T_i$ với mọi $i$.* Khi đó $N_x$ là một tích trực tiếp con. Theo @lem:onan-scott, có đúng một phân hoạch của các nhân tử thành các khối $\Delta_1, \dots, \Delta_r$ sao cho $N_x = D_1 \times \dots \times D_r$ với các nhóm con chéo đầy đủ $D_j$. Phân hoạch này là duy nhất, nên $G_x$ hoán vị các khối. Tác động này là bắc cầu: nếu $N$ là một nhóm con chuẩn tắc tối tiểu, thì $G_x$ thậm chí bắc cầu trên các nhân tử, còn nếu không, @prop:onan-two-minimal nói điều đó. Vậy mọi khối có cùng một cỡ $m$, và $k = rm$. Ta có $m \ge 2$, vì $N_x \ne N$.

*Trường hợp C1: $r = 1$.* Khi đó $N_x$ gồm các phần tử $(\alpha_1(t), \dots, \alpha_k(t))$ với các đẳng cấu $\alpha_i \colon T \to T_i$. Ta dùng các $\alpha_i$ để đồng nhất $N$ với $T^k$, và $N_x$ trở thành nhóm con chéo tiêu chuẩn $D$. Vì $N$ bắc cầu, ta có thể đồng nhất $X$ với $T^k/D$. Nhóm $G$ chuẩn hóa $N$, nên $G \le W(T, k)$ theo @prop:onan-normalizer. Do đó $G$ thuộc kiểu đường chéo.

*Trường hợp C2: $r \ge 2$.* Cho $M_j$ là tích của các $T_i$ với $i \in \Delta_j$. Ta áp dụng @lem:onan-coordinates với $l = r$ và $S_j = D_j$. Ở đây $D_1 \ne 1$, và $D_1 \ne M_1$ vì $m \ge 2$. Bổ đề cho một nhóm nguyên thủy $H$ với đế $M_1 \cong T^m$, và nhóm con ổn định trong đế là nhóm con chéo đầy đủ $D_1$. Theo Trường hợp C1, nhóm $H$ thuộc kiểu đường chéo. Vậy $G$ thuộc kiểu tích.

*Nhiều nhất một kiểu.* Kiểu 1 là kiểu duy nhất có đế abel, và kiểu 2 là kiểu duy nhất có $N$ không abel và $k = 1$. Với các kiểu khác, ta xét $N_x$. Trong kiểu 5, nó là $1$. Trong kiểu 3, nó đẳng cấu với $T$. Trong kiểu 4, nó là nhóm con ổn định của một điểm trong $\operatorname{Soc}(H)^l$, và nhóm này là $S^l$ với $S$ là nhóm con ổn định trong $\operatorname{Soc}(H)$. Ở đây $S \ne 1$, vì $\operatorname{Soc}(H)$ không chính quy. Vậy $N_x$ là một tích trực tiếp của $l \ge 2$ nhóm không tầm thường, và nó không đơn.

Các bậc là $|N : N_x|$. Câu cuối cùng của định lý là @prop:onan-inner.
:::

::: figure fig:onan-types {fig=a15-onan-types width=0.95}
Các câu hỏi của chứng minh dưới dạng một cây quyết định. Mỗi câu hỏi nói về đế $N \cong T^k$ và nhóm con ổn định $N_x$. Nhánh bên trái luôn là câu trả lời "có". Năm lá là năm kiểu.
:::

Sự phân loại các nhóm đơn hữu hạn xuất hiện ở đâu? Nó chỉ xuất hiện qua giả thuyết Schreier, trong câu cuối cùng của phát biểu. Danh sách năm kiểu không cần đến nó.

Một nhóm có hai nhóm con chuẩn tắc tối tiểu $M$ và $C$ có $N_x$ với các khối cỡ 2 (@prop:onan-two-minimal). Nếu $M$ đơn, thì có đúng một khối, và $G$ thuộc kiểu đường chéo với $k = 2$ và nhóm đỉnh $1$. Nếu không, thì có nhiều khối, và $G$ thuộc kiểu tích. Trong trường hợp đó, $H$ thuộc kiểu đường chéo với đế $T^2$.

## Kiểu nào xuất hiện ở bậc nào

Mỗi kiểu xuất hiện ở những bậc nào? Đến bậc 1000, định lý và một phép tính ngắn trả lời câu hỏi này, xem @fig:onan-degrees.

- *Kiểu afin*: với mỗi lũy thừa nguyên tố $n = p^d$, có nhóm $\mathrm{AGL}_d(p)$. Có 193 lũy thừa nguyên tố không vượt quá 1000.
- *Kiểu hầu đơn*: với mỗi $n \ge 5$, có $S_n$. Với $n \le 4$, không có nhóm nào như thế, vì $S_4$ giải được.
- *Kiểu đường chéo*: bậc là $|T|^{k-1}$, và $|T|^2 \ge 3600$. Vậy $k = 2$, và bậc là cấp của một nhóm đơn không abel. Đến 1000, các cấp này là 60, 168, 360, 504 và 660. Mục 4.7 phát biểu kết quả cổ điển này, và ta không chứng minh nó trong cuốn sách này [@burnside1895].
- *Kiểu tích*: bậc là $|Y|^l$ với $l \ge 2$. Nếu $H$ thuộc kiểu đường chéo, thì $|Y| \ge 60$ và $|Y|^2 \ge 3600$. Vậy $H$ là hầu đơn và $|Y| \ge 5$. Ngược lại, $S_m \wr S_l$ có bậc $m^l$ với mỗi $m \ge 5$. Điều này cho 32 số: các lũy thừa $m^l$ với $m \ge 5$ và $l \ge 2$.
- *Kiểu tích vòng hoa xoắn*: bậc là $|T|^k \ge 60^2$. Không có nhóm nào đến bậc 1000, và điều này không cần giả thuyết nào.

::: figure fig:onan-degrees {fig=a15-onan-degrees width=0.95}
Các bậc không vượt quá 1000 mà tại đó mỗi kiểu có một nhóm nguyên thủy. Mỗi vạch là một bậc. Với kiểu hầu đơn, các vạch lấp đầy cả đường từ 5 trở đi. Đường của kiểu tích vòng hoa xoắn trống.
:::

Nếu $n$ không phải là số nguyên tố, không phải là một lũy thừa $m^l$ với $l \ge 2$, và cũng không phải là cấp của một nhóm đơn, thì chỉ kiểu hầu đơn là có thể. Vậy phần khó của một danh sách các nhóm nguyên thủy là danh sách các nhóm con tối đại của các nhóm hầu đơn.

::: check chk:onan-theorem
1. Những kiểu nào có thể có với một nhóm nguyên thủy bậc 60? Với bậc 49?
2. Một nhóm nguyên thủy bậc $3600$ có đế $A_5^4$. Tìm kiểu của nó và các số $k$, $l$ và $m$.
3. Một nhóm nguyên thủy giải được có thể thuộc những kiểu nào?
:::
