---
title: Không gian con và tích
source: content/G1-topology/06-countability-separation/04-sax-products.md
source_hash: "f743583d"
translator: agent
reviewed_by: ""
---

Phần lớn các tính chất của chương này chuyển sang không gian con và sang tích, với chú ý về số nhân tử. Tính chuẩn tắc là ngoại lệ: nó không đúng ngay cả với tích của hai bản sao của đường thẳng Sorgenfrey.

::: proposition prop:sax-products (Không gian con và tích)
1. Các tính chất $T_0$, $T_1$, Hausdorff, chính quy, đếm được thứ nhất và đếm được thứ hai chuyển sang mỗi không gian con. Tính chuẩn tắc và tính chất Lindelöf chuyển sang mỗi không gian con đóng.
2. Các tính chất $T_0$, $T_1$, Hausdorff và chính quy chuyển sang mỗi tích. Các tính chất đếm được thứ nhất, đếm được thứ hai và khả li chuyển sang mỗi tích đếm được.
:::

::: proof
Ta chứng minh một vài phần; các phần còn lại tương tự, và @exr:sax-subspace-regular cùng @exr:sax-closed-subspace-normal xét hai trong số đó. Với một tích $X = \prod_i X_i$ các không gian chính quy, cho $x \in U$ với $U$ mở. Khi đó $U$ chứa một tập cơ sở $\prod_i U_i$ chứa $x$ với $U_i = X_i$ với mọi $i$ ở ngoài một tập hữu hạn $J$. Với $i \in J$, chọn một tập mở $V_i$ với $x_i \in V_i \subseteq \overline{V_i} \subseteq U_i$, và đặt $V_i = X_i$ với $i \notin J$. Theo @prop:spq-product-closure, bao đóng của $\prod_i V_i$ là $\prod_i \overline{V_i}$, tập này nằm trong $U$. Vậy $X$ chính quy theo @prop:sax-regular-nbhd. Với một tích đếm được các không gian thỏa tiên đề đếm được thứ hai có các cơ sở đếm được $\mathcal{B}_i$, các tích $\prod_i B_i$ với $B_i \in \mathcal{B}_i$ cho hữu hạn $i$ và $B_i = X_i$ cho mọi $i$ khác tạo thành một cơ sở đếm được.
:::

::: lean prop:sax-products
:::

Tính khả li không chuyển sang không gian con, còn tính chuẩn tắc và tính chất Lindelöf không chuyển sang tích. Một lập luận đếm cho thấy cả ba điều đó. Nó so sánh các tập con của một tập rời rạc đóng với các tập con của một tập đếm được trù mật.

::: theorem thm:sax-jones (Bổ đề Jones)
Cho $X$ là một không gian chuẩn tắc khả li, và cho $D$ là một tập con đóng của $X$ có tôpô không gian con là rời rạc. Khi đó $2^{|D|} \le 2^{\aleph_0}$. Nói riêng, $|D| < \mathfrak{c}$.
:::

::: proof
Cho $Q$ là một tập con đếm được trù mật. Cho $A \subseteq D$. Mỗi tập con của $D$ đóng trong $D$, vì $D$ rời rạc, và do đó đóng trong $X$, vì $D$ đóng. Vậy $A$ và $D \setminus A$ là hai tập đóng rời nhau, và có các tập mở rời nhau $U_A \supseteq A$ và $V_A \supseteq D \setminus A$. Ta chứng minh rằng ánh xạ $A \mapsto U_A \cap Q$ là đơn ánh. Cho $A \ne B$, chẳng hạn có một điểm $a \in A \setminus B$. Khi đó $a \in U_A$, và $a \in D \setminus B \subseteq V_B$. Vậy $U_A \cap V_B$ là một tập mở khác rỗng, và nó chứa một điểm $q \in Q$. Khi đó $q \in U_A$, và $q \notin U_B$, vì $U_B$ không giao $V_B$. Vậy $U_A \cap Q \ne U_B \cap Q$. Điều này cho một đơn ánh từ các tập con của $D$ vào các tập con của $Q$, và $|\mathcal{P}(Q)| = 2^{\aleph_0}$. Nếu $|D| = \mathfrak{c}$ thì $2^{|D|} = 2^{\mathfrak{c}} > \mathfrak{c} = 2^{\aleph_0}$ theo @thm:cantor-power-set và @prop:crd-continuum, điều này không thể xảy ra.
:::

@fig:sax-jones minh họa chứng minh trong mặt phẳng Moore ở dưới. Mặt phẳng Sorgenfrey $\mathbb{R}_{\ell}^2$ là tích của hai bản sao của đường thẳng Sorgenfrey. Các tập mở cơ sở của nó là các hình vuông $[a, b) \times [c, d)$.

::: proposition prop:sax-sorgenfrey-plane (Mặt phẳng Sorgenfrey)
Mặt phẳng Sorgenfrey khả li và chính quy, nhưng không chuẩn tắc. Vậy tích của hai không gian chuẩn tắc có thể không chuẩn tắc, và tích của hai không gian Lindelöf có thể không phải là không gian Lindelöf.
:::

::: proof
Đường thẳng Sorgenfrey khả li và chính quy, nên bình phương của nó cũng vậy, theo @prop:sax-products. Cho $L = \{ (x, -x) : x \in \mathbb{R} \}$, đường chéo phụ. Nó đóng trong mặt phẳng thông thường, và tôpô của $\mathbb{R}_{\ell}^2$ mịn hơn, nên $L$ đóng. Hình vuông $[x, x + 1) \times [-x, -x + 1)$ chỉ giao $L$ tại $(x, -x)$: một điểm $(y, -y)$ trong nó có $y \ge x$ và $-y \ge -x$, nên $y = x$ (@fig:sax-sorgenfrey-plane). Vậy $L$ rời rạc, và $|L| = |\mathbb{R}| = \mathfrak{c}$. Theo @thm:sax-jones, không gian không chuẩn tắc. Đường thẳng Sorgenfrey chuẩn tắc và Lindelöf theo @sec:sax-normal. Nếu mặt phẳng là một không gian Lindelöf thì @thm:sax-lindelof-normal sẽ làm cho nó chuẩn tắc.
:::

::: figure fig:sax-sorgenfrey-plane {fig=g1-sax-sorgenfrey-plane width=0.7}
Đường chéo phụ $L$ của mặt phẳng Sorgenfrey. Mỗi điểm $(x, -x)$ có một hình vuông cơ sở $[x, x + 1) \times [-x, -x + 1)$ với góc tại điểm đó, ở đây vẽ nhỏ. Hình vuông nằm ở phía trên và bên phải điểm, và nó chỉ giao $L$ tại góc của nó.
:::

Đường chéo phụ cũng cho thấy tính khả li không chuyển sang không gian con: $L$ là một không gian con rời rạc không đếm được của một không gian khả li. Ví dụ thứ hai về một không gian chính quy không chuẩn tắc nằm trong nửa mặt phẳng trên đóng.

::: definition def:sax-moore-plane (Mặt phẳng Moore)
Cho $\Gamma = \{ (x, y) \in \mathbb{R}^2 : y \ge 0 \}$. Một điểm với $y > 0$ có các lân cận cơ sở là các hình tròn mở tâm tại nó nằm trong $y > 0$. Một điểm $(x, 0)$ có các lân cận cơ sở là các tập $\{ (x, 0) \} \cup D$, với $D$ là hình tròn mở bán kính $r > 0$ tâm $(x, r)$. Các tập này tạo thành một cơ sở của một tôpô trên $\Gamma$. Không gian $\Gamma$ là **mặt phẳng Moore**, còn gọi là mặt phẳng Niemytzki.
:::

Hình tròn $D$ chỉ chạm trục $y = 0$ tại điểm $(x, 0)$. Vậy một lân cận cơ sở của $(x, 0)$ không chứa điểm nào khác của trục. @fig:sax-moore-plane vẽ các tập này.

::: figure fig:sax-moore-plane {fig=g1-sax-moore-plane width=0.9}
Mặt phẳng Moore. Một điểm ở trên trục có các hình tròn mở nhỏ tâm tại nó. Một điểm của trục có các hình tròn mở tiếp xúc với trục tại điểm đó, mỗi hình có thêm chính điểm đó. Tại điểm $a$ có hai hình được vẽ, với bán kính $r$ và $r/2$, và tại điểm $b$ có một hình.
:::

::: proposition prop:sax-moore-plane (Mặt phẳng Moore)
Mặt phẳng Moore khả li, thỏa tiên đề đếm được thứ nhất và chính quy. Nó không chuẩn tắc và không phải là không gian Lindelöf.
:::

::: proof
Mỗi tập cơ sở chứa một hình tròn mở trong $y > 0$, nên các điểm có tọa độ hữu tỉ và $y > 0$ tạo thành một tập đếm được trù mật. Các tập cơ sở bán kính $1/n$ cho các cơ sở lân cận đếm được. Tính chính quy là @exr:sax-moore-regular. Trục $L = \mathbb{R} \times \{ 0 \}$ là đóng, vì nửa mặt phẳng $y > 0$ là mở, và nó rời rạc, vì một lân cận cơ sở của $(x, 0)$ chỉ giao $L$ tại $(x, 0)$. Vậy $|L| = \mathfrak{c}$, và @thm:sax-jones cho thấy $\Gamma$ không chuẩn tắc. Khi đó theo @thm:sax-lindelof-normal, $\Gamma$ không phải là không gian Lindelöf.
:::

::: figure fig:sax-jones {fig=g1-sax-jones width=0.9}
Bổ đề Jones trong mặt phẳng Moore. Các điểm của trục được chia thành một tập $A$ và phần bù của nó. Tập mở $U_A$ là hợp của các hình tròn tiếp xúc tại các điểm của $A$, và $V_A$ là hợp của các hình tròn tiếp xúc tại các điểm còn lại. Một điểm hữu tỉ $q$ trong $U_A$ ghi lại cách chia.
:::

Định lý phạm trù Baire (@thm:baire-category) cho nhiều hơn: các điểm hữu tỉ của trục và các điểm còn lại của trục là hai tập đóng, và không có hai tập mở rời nhau nào chứa chúng [@steen1978]. Jones chứng minh bổ đề của ông trong một nghiên cứu về các không gian giống như không gian này, với các họ đếm được các phủ mở co về các điểm [@jones1937].

::: check chk:sax-products
1. Chứng minh rằng không gian con $\mathbb{Z} \times \{ 0 \}$ của mặt phẳng Moore là đóng và rời rạc. Bổ đề Jones có loại trừ các tập mở rời nhau chứa $\{ (n, 0) : n \text{ chẵn} \}$ và $\{ (n, 0) : n \text{ lẻ} \}$ không?
2. Mặt phẳng Sorgenfrey có thỏa tiên đề đếm được thứ nhất không? Có thỏa tiên đề đếm được thứ hai không?
3. Chứng minh rằng tập đóng $L$ của @prop:sax-sorgenfrey-plane không phải là một không gian Lindelöf.
:::
