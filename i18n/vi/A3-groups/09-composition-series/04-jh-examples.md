---
title: Các nhân tử hợp thành của các nhóm quen thuộc
source: content/A3-groups/09-composition-series/04-jh-examples.md
source_hash: "2a1d3a39"
translator: agent
reviewed_by: ""
---

Để tìm các nhân tử hợp thành của một nhóm, sẽ có ích nếu trước hết ta cắt nhóm tại một nhóm con chuẩn tắc.

::: proposition prop:jh-normal-factors (Các nhân tử của một nhóm con chuẩn tắc và của nhóm thương)
Cho $N$ là một nhóm con chuẩn tắc của một nhóm hữu hạn $G$. Các nhân tử hợp thành của $G$ là các nhân tử hợp thành của $N$ cùng với các nhân tử hợp thành của $G/N$, kể cả bội.
:::

::: proof
Lấy một dãy hợp thành $G/N = Q_0 \supseteq Q_1 \supseteq \dots \supseteq Q_k = \{N\}$ của $G/N$ (@prop:jh-existence). Theo định lý tương ứng (@thm:hom-correspondence), $Q_i = G_i/N$ với một nhóm con $G_i$ của $G$ chứa $N$, với $G_0 = G$ và $G_k = N$. Định lý tương ứng cho nhóm $G_i$ và nhóm con chuẩn tắc $N$ của nó cho thấy $G_{i+1}$ chuẩn tắc trong $G_i$, vì $G_{i+1}/N$ chuẩn tắc trong $G_i/N$. Định lý đẳng cấu thứ ba (@thm:hom-third-isomorphism) cho
$$ G_i / G_{i+1} \cong (G_i/N) / (G_{i+1}/N) = Q_i / Q_{i+1} , $$
là một nhóm đơn. Nối tiếp $G_0 \supseteq \dots \supseteq G_k = N$ bằng một dãy hợp thành của $N$. Kết quả là một dãy hợp thành của $G$ có các nhân tử là các nhân tử của $G/N$ rồi đến các nhân tử của $N$. Theo @thm:jh-jordan-holder, mọi dãy hợp thành của $G$ đều có các nhân tử này.
:::

::: corollary cor:jh-product-factors (Tích)
Các nhân tử hợp thành của $G \times H$, với các nhóm hữu hạn $G$ và $H$, là các nhân tử hợp thành của $G$ cùng với các nhân tử hợp thành của $H$.
:::

::: proof
Phép chiếu $(g, h) \mapsto h$ là một đồng cấu từ $G \times H$ lên $H$ với hạt nhân $G \times \{e\}$ (@sec:sdp-external). Vậy $G \times \{e\}$ chuẩn tắc, nó đẳng cấu với $G$, và nhóm thương đẳng cấu với $H$ theo định lý đẳng cấu thứ nhất (@thm:hom-first-isomorphism). Áp dụng @prop:jh-normal-factors.
:::

## Nhóm cyclic

Cho $n = p_1^{a_1} \cdots p_r^{a_r}$ với các số nguyên tố phân biệt $p_i$, và đặt $k = a_1 + \dots + a_r$. Như với $\mathbb{Z}/60$ trong @ex:jh-z60, một dãy hợp thành của $\mathbb{Z}/n$ chia cấp cho một số nguyên tố ở mỗi bước. Vậy các nhân tử hợp thành là các nhóm $\mathbb{Z}/p_i$, mỗi nhóm $a_i$ lần, và độ dài hợp thành là $k$. Mỗi thứ tự của danh sách các số nguyên tố cho một dãy hợp thành, và do đó có
$$ \frac{k!}{a_1! \, a_2! \cdots a_r!} $$
dãy hợp thành. Với $n = 60 = 2^2 \cdot 3 \cdot 5$, điều này cho $4!/(2! \, 1! \, 1!) = 12$. @fig:jh-opening cho thấy hai trong số đó.

## Nhóm đối xứng và nhóm thay phiên

::: example ex:jh-s4 (Các dãy hợp thành của $S_4$)
@fig:jh-s4-series cho thấy dãy hợp thành
$$ S_4 \supseteq A_4 \supseteq V \supseteq \langle (1\ 2)(3\ 4) \rangle \supseteq \{e\} , $$
với $V = \{e, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$. Ở đây $A_4$ có chỉ số 2 trong $S_4$, nhóm $V$ chuẩn tắc trong $A_4$ (@ex:alt-classes-a4) với nhóm thương cấp 3, và hai bước cuối có chỉ số 2. Các nhân tử hợp thành của $S_4$ là $\mathbb{Z}/2, \mathbb{Z}/3, \mathbb{Z}/2, \mathbb{Z}/2$. Chương trình của @sec:jh-series tìm ra rằng $A_4$ là nhóm con chuẩn tắc tối đại duy nhất của $S_4$, và $V$ là nhóm con chuẩn tắc tối đại duy nhất của $A_4$. Vậy $S_4$ có đúng ba dãy hợp thành, mỗi dãy ứng với một nhóm con cấp 2 của $V$.
:::

::: figure fig:jh-s4-series {fig=a3-jh-s4-series width=0.9}
Một dãy hợp thành của $S_4$, với các nhân tử ghi trên các bước và các cấp ghi dưới các nhóm con. Hai bước cuối có chỉ số 2 và chuẩn tắc trong số hạng đứng trước. Nhóm con $\langle (1\ 2)(3\ 4) \rangle$ không chuẩn tắc trong $S_4$.
:::

Với $n \geq 5$, các nhóm con chuẩn tắc duy nhất của $S_n$ là $\{e\}$, $A_n$ và $S_n$ (@cor:alt-normal-sn), và $A_n$ là đơn (@thm:alt-an-simple). Vậy $S_n \supseteq A_n \supseteq \{e\}$ là dãy hợp thành duy nhất của $S_n$, và các nhân tử của nó là $\mathbb{Z}/2$ và $A_n$. Một nhóm có thể lớn mà vẫn có một dãy hợp thành ngắn: $S_5$ có cấp 120 và độ dài hợp thành 2.

## Nhóm nhị diện

Các phép quay $\langle r \rangle$ tạo thành một nhóm con chỉ số 2 trong $D_n$, nên chúng chuẩn tắc, với $D_n / \langle r \rangle \cong \mathbb{Z}/2$. Theo @prop:jh-normal-factors, các nhân tử hợp thành của $D_n$ là $\mathbb{Z}/2$ và các nhân tử hợp thành của $\langle r \rangle \cong \mathbb{Z}/n$. Với $D_6$, cấp 12, chúng là $\mathbb{Z}/2$, $\mathbb{Z}/2$ và $\mathbb{Z}/3$.

## Nhóm có cấp là lũy thừa nguyên tố

::: proposition prop:jh-p-group-series (Dãy của một p-nhóm)
Cho $G$ là một nhóm cấp $p^n$ với $p$ nguyên tố. Có các nhóm con chuẩn tắc
$$ G = G_0 \supseteq G_1 \supseteq \dots \supseteq G_n = \{e\} $$
của $G$ với $|G_i| = p^{n-i}$. Nói riêng, mọi nhân tử hợp thành của $G$ đều là $\mathbb{Z}/p$.
:::

::: proof
Ta dùng quy nạp theo $n$. Với $n = 0$, không có gì phải chứng minh. Cho $n \geq 1$. Tâm $Z(G)$ có nhiều hơn một phần tử (@prop:act-p-group-center), và cấp của nó là một lũy thừa của $p$, nên theo định lý Cauchy (@thm:act-cauchy) nó có một phần tử $z$ cấp $p$. Nhóm con $N = \langle z \rangle$ chuẩn tắc trong $G$, vì $z$ giao hoán với mọi phần tử. Nhóm thương $G/N$ có cấp $p^{n-1}$. Theo giả thiết quy nạp, nó có các nhóm con chuẩn tắc $G/N = Q_0 \supseteq \dots \supseteq Q_{n-1} = \{N\}$ với $|Q_i| = p^{n-1-i}$. Theo định lý tương ứng, $Q_i = G_i/N$ với một nhóm con chuẩn tắc $G_i$ của $G$ chứa $N$, và $|G_i| = p \cdot |Q_i| = p^{n-i}$. Đặt $G_n = \{e\}$. Mỗi nhân tử có cấp $p$, nên nó là $\mathbb{Z}/p$, một nhóm đơn.
:::

::: lean prop:jh-p-group-series
:::

Với $D_4$, cấp 8, chứng minh bắt đầu từ tâm $\langle r^2 \rangle$, và nó có thể cho dãy của @fig:jh-p-group-series. Cả ba bước đều chuẩn tắc trong $D_4$, chứ không chỉ trong số hạng đứng trước.

::: figure fig:jh-p-group-series {fig=a3-jh-p-group-series width=0.9}
Dãy $D_4 \supseteq \langle r \rangle \supseteq \langle r^2 \rangle \supseteq \{e\}$ gồm các nhóm con chuẩn tắc của $D_4$, vẽ thành các hộp lồng nhau quanh tám phần tử của nó. Mỗi bước có chỉ số 2. Nhóm con $\langle r^2 \rangle$ là tâm của $D_4$.
:::

## Các nhân tử không xác định nhóm

@fig:jh-factor-bars cho thấy các nhóm khác nhau có thể có cùng các nhân tử hợp thành. Các nhóm $S_4$ và $\mathbb{Z}/24$ đều có các nhân tử $\mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/3$, và mọi nhóm cấp 8 đều có các nhân tử $\mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/2$ theo @prop:jh-p-group-series. Các nhân tử hợp thành là các mảnh của một nhóm, và cách chúng ghép lại với nhau là thông tin bổ sung. Tìm mọi nhóm có các nhân tử cho trước là bài toán mở rộng của @sec:sdp-extensions.

::: figure fig:jh-factor-bars {fig=a3-jh-factor-bars width=0.95}
Các nhân tử hợp thành của tám nhóm, vẽ thành các cột chồng. Chiều cao của một khối là $\log_2$ của cấp của nhân tử, nên chiều cao của một cột là $\log_2 |G|$, và cấp $|G|$ được ghi ở trên đỉnh. Các nhóm $S_4$ và $\mathbb{Z}/24$ có cùng các nhân tử, và $Q_8$, $D_4$ và $\mathbb{Z}/8$ cũng vậy.
:::

::: check chk:jh-examples
1. Tìm các nhân tử hợp thành của $D_5$ và của $\mathbb{Z}/2 \times \mathbb{Z}/2 \times \mathbb{Z}/3$.
2. $\mathbb{Z}/72$ có bao nhiêu dãy hợp thành?
3. Tìm các nhân tử hợp thành của $A_4 \times \mathbb{Z}/5$ và của $S_5 \times S_3$.
:::
