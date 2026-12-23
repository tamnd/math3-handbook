---
title: Lời giải
source: content/A3-groups/09-composition-series/solutions.md
source_hash: "768ad93f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:jh-series
1. $\mathbb{Z}/30 \supseteq \langle 2 \rangle \supseteq \langle 6 \rangle \supseteq \{0\}$, với các cấp $30, 15, 5, 1$, có các nhân tử $\mathbb{Z}/2$, $\mathbb{Z}/3$, $\mathbb{Z}/5$.
2. Không. Nhân tử cuối $\langle r \rangle \cong \mathbb{Z}/4$ không đơn, vì nó có nhóm con $\langle r^2 \rangle$ cấp 2. Xích $D_4 \supseteq \langle r \rangle \supseteq \langle r^2 \rangle \supseteq \{e\}$ là một dãy hợp thành, với ba nhân tử $\mathbb{Z}/2$.
3. Các nhóm con chuẩn tắc của $S_3$ là $\{e\}$, $A_3$ và $S_3$, nên $A_3$ là nhóm con chuẩn tắc tối đại duy nhất. Vì $A_3 \cong \mathbb{Z}/3$ là nhóm đơn, $S_3 \supseteq A_3 \supseteq \{e\}$ là dãy hợp thành duy nhất.
:::

::: answer chk:jh-theorem
1. $36 = 2^2 \cdot 3^2$, nên các nhân tử là $\mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/3, \mathbb{Z}/3$. Mỗi dãy lần lượt chia cấp cho $2, 2, 3, 3$ theo một thứ tự nào đó, và có $4!/(2! \, 2!) = 6$ thứ tự, nên có 6 dãy hợp thành.
2. $|G| = 2 \cdot 3 \cdot 2 = 12$. Không thể có dãy hợp thành độ dài 2, vì theo @thm:jh-jordan-holder mọi dãy hợp thành của $G$ đều có độ dài 3.
3. Nếu $G$ đơn thì $G \supseteq \{e\}$ là một dãy hợp thành độ dài 1. Nếu $G$ có độ dài hợp thành 1 thì $G \supseteq \{e\}$ là một dãy hợp thành, nên $G \cong G/\{e\}$ là nhóm đơn.
:::

::: answer chk:jh-refinement
1. Gọi $H$ là dãy với các cấp $12, 3, 1$ và $K$ là dãy với các cấp $12, 2, 1$. Các số hạng $H_{i,j}$ có các cấp $12, 6, 3, 1, 1$, với các nhân tử $\mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/3, \{0\}$. Các số hạng $K_{j,i}$ có các cấp $12, 6, 2, 1, 1$, với các nhân tử $\mathbb{Z}/2, \mathbb{Z}/3, \mathbb{Z}/2, \{0\}$. Nhân tử ở vị trí $(0, 1)$ của dãy thứ nhất, $\mathbb{Z}/2$, khớp với nhân tử ở vị trí $(1, 0)$ của dãy thứ hai, và nhân tử $\mathbb{Z}/3$ ở vị trí $(1, 0)$ khớp với nhân tử ở vị trí $(0, 1)$.
2. Như trong chứng minh của @prop:jh-z-no-series, số hạng cuối $G_{n-1}$ của một dãy hợp thành sẽ là một nhóm con đơn của $\mathbb{Q}$ khác $\{0\}$. Lấy $x \neq 0$ trong đó. Khi đó $\langle 2x \rangle$ là một nhóm con của $G_{n-1}$ khác $\{0\}$, và nó không chứa $x$. Vậy $G_{n-1}$ không đơn.
3. Với các lựa chọn này, $A^*(A \cap B) = A$, $A^*(A \cap B^*) = A \cap N$, $B^*(A \cap B) = NA$ và $B^*(A^* \cap B) = N$. Vậy bổ đề nói rằng $A \cap N$ chuẩn tắc trong $A$ và $A/(A \cap N) \cong AN/N$, đó chính là định lý đẳng cấu thứ hai.
:::

::: answer chk:jh-examples
1. $D_5$ có các nhân tử $\mathbb{Z}/2$ và $\mathbb{Z}/5$. Nhóm $\mathbb{Z}/2 \times \mathbb{Z}/2 \times \mathbb{Z}/3$ có các nhân tử $\mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/3$, theo @cor:jh-product-factors.
2. $72 = 2^3 \cdot 3^2$, nên có $5!/(3! \, 2!) = 10$ dãy hợp thành.
3. $A_4 \times \mathbb{Z}/5$ có các nhân tử $\mathbb{Z}/3, \mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/5$. $S_5 \times S_3$ có các nhân tử $\mathbb{Z}/2, A_5, \mathbb{Z}/2, \mathbb{Z}/3$.
:::

::: answer chk:jh-simple
1. Các nhóm có đúng một nhân tử hợp thành là các nhóm đơn, theo câu hỏi thứ ba của phần tự kiểm tra trong @sec:jh-theorem.
2. $S_5$ có các nhân tử $\mathbb{Z}/2$ và $A_5$, còn $\mathbb{Z}/6$ có các nhân tử $\mathbb{Z}/2$ và $\mathbb{Z}/3$. Vậy $S_5 \times \mathbb{Z}/6$ có các nhân tử $\mathbb{Z}/2, A_5, \mathbb{Z}/2, \mathbb{Z}/3$.
3. $\mathbb{Z}/9$ và $\mathbb{Z}/3 \times \mathbb{Z}/3$. Chỉ nhóm thứ nhất có phần tử cấp 9.
:::

## Bài tập

::: solution exr:jh-cyclic-count
$\mathbb{Z}/105 \supseteq \langle 3 \rangle \supseteq \langle 15 \rangle \supseteq \{0\}$, với các cấp $105, 35, 7, 1$, có các nhân tử $\mathbb{Z}/3, \mathbb{Z}/5, \mathbb{Z}/7$. Vì $105 = 3 \cdot 5 \cdot 7$, có $3! = 6$ dãy hợp thành. Nhóm $\mathbb{Z}/16$ có đúng một nhóm con với mỗi cấp $16, 8, 4, 2, 1$, nên nó có đúng một dãy hợp thành, $\mathbb{Z}/16 \supseteq \langle 2 \rangle \supseteq \langle 4 \rangle \supseteq \langle 8 \rangle \supseteq \{0\}$, với bốn nhân tử $\mathbb{Z}/2$.
:::

::: solution exr:jh-which-series
1. Không. Nhân tử cuối $V \cong \mathbb{Z}/2 \times \mathbb{Z}/2$ không đơn.
2. Có. Các nhân tử là $\mathbb{Z}/2, \mathbb{Z}/3, \mathbb{Z}/2, \mathbb{Z}/2$.
3. Không. Nhân tử đầu $(\mathbb{Z}/8)/\langle 4 \rangle$ có cấp 4, nên nó không đơn.
4. Không. Số hạng lặp lại cho một nhân tử tầm thường, và nhóm tầm thường không đơn.
:::

::: solution exr:jh-d6-series
Gọi $r$ là phép quay cấp 6. Khi đó $D_6 \supseteq \langle r \rangle \supseteq \langle r^2 \rangle \supseteq \{e\}$, với các cấp $12, 6, 3, 1$, có các nhân tử $\mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/3$. Dãy $D_6 \supseteq \langle r \rangle \supseteq \langle r^3 \rangle \supseteq \{e\}$, với các cấp $12, 6, 2, 1$, có các nhân tử $\mathbb{Z}/2, \mathbb{Z}/3, \mathbb{Z}/2$.
:::

::: solution exr:jh-q8-series
Phần tử cấp 2 duy nhất trong $Q_8$ là $-1$. Vậy mọi dãy hợp thành đều kết thúc bằng $\langle -1 \rangle \supseteq \{1\}$, và số hạng cấp 4 là $\langle i \rangle$, $\langle j \rangle$ hoặc $\langle k \rangle$. Mỗi nhóm con này có chỉ số 2, nên chuẩn tắc, và chứa $\langle -1 \rangle$ với chỉ số 2. Vậy có đúng ba dãy, mỗi dãy có ba nhân tử $\mathbb{Z}/2$.
:::

::: solution exr:jh-pq-squared
$\mathbb{Z}/p^2 q$ có đúng một nhóm con với mỗi cấp chia hết $p^2 q$. Mỗi dãy hợp thành lần lượt chia cấp cho $p, p, q$ theo một thứ tự nào đó, và có ba thứ tự. Các dãy có các cấp
$$ p^2 q, \ pq, \ q, \ 1; \qquad p^2 q, \ pq, \ p, \ 1; \qquad p^2 q, \ p^2, \ p, \ 1 . $$
Mỗi dãy có hai nhân tử $\mathbb{Z}/p$ và một nhân tử $\mathbb{Z}/q$, nên chúng tương đương.
:::

::: solution exr:jh-dihedral
Các phép quay tạo thành một nhóm con chuẩn tắc $\langle r \rangle \cong \mathbb{Z}/n$ chỉ số 2. Theo @prop:jh-normal-factors, các nhân tử của $D_n$ là các nhân tử của $\mathbb{Z}/n$ cùng với $D_n / \langle r \rangle \cong \mathbb{Z}/2$. Vì $30 = 2 \cdot 3 \cdot 5$, độ dài hợp thành của $D_{30}$ là $3 + 1 = 4$.
:::

::: solution exr:jh-length-bound
Theo định lý Lagrange, $|G|$ là tích các cấp của các nhân tử hợp thành, và mỗi cấp đều ít nhất là 2. Một nhân tử cấp $m$ đóng góp $\Omega(m) \geq 1$ thừa số nguyên tố vào $|G|$, nên độ dài không vượt quá $\Omega(|G|)$. Dấu bằng xảy ra khi và chỉ khi mọi nhân tử đều có cấp nguyên tố, và một nhóm cấp nguyên tố là nhóm cyclic.
:::

::: solution exr:jh-order-eight
Mỗi nhóm có cấp $2^3$, nên mỗi nhóm có ba nhân tử $\mathbb{Z}/2$ theo @prop:jh-p-group-series. Ba nhóm abel không đẳng cấu với nhau theo Chương 8. Các nhóm $D_4$ và $Q_8$ không abel, và $D_4$ có năm phần tử cấp 2 trong khi $Q_8$ có một. Vậy các nhân tử hợp thành không xác định được nhóm.
:::

::: solution exr:jh-abelian-finite
Một nhóm abel đơn $S$ là nhóm cyclic cấp nguyên tố. Mọi nhóm con của $S$ đều chuẩn tắc, nên $S = \langle g \rangle$ với mọi $g \neq e$. Nó không thể vô hạn, vì khi đó $\langle g^2 \rangle$ là một nhóm con thực sự khác $\{e\}$. Một nhóm cyclic $\mathbb{Z}/n$ là nhóm đơn chỉ khi $n$ nguyên tố. Nếu một nhóm abel $G$ có dãy hợp thành thì mọi nhân tử đều abel và đơn, do đó hữu hạn, và $|G|$ là tích các cấp của các nhân tử. Ngược lại, mọi nhóm hữu hạn đều có dãy hợp thành theo @prop:jh-existence. Các nhóm $\mathbb{Z}$ và $\mathbb{Q}$ vô hạn và abel.
:::

::: solution exr:jh-series-compute
1. Số dãy là 7 với $D_4$, 3 với $A_4$ và 9 với $\mathbb{Z}/2 \times \mathbb{Z}/6$.
2. $D_4$ có ba nhóm con chỉ số 2: $\langle r \rangle$ và hai nhóm bốn Klein $\{e, r^2, s, r^2 s\}$ và $\{e, r^2, rs, r^3 s\}$. Mỗi nhóm con này đều chuẩn tắc. Nhóm cyclic $\langle r \rangle$ có một nhóm con chỉ số 2, còn mỗi nhóm bốn Klein có ba. Vậy có $1 + 3 + 3 = 7$ dãy.
3. Cấp của các nhân tử là $2, 2, 3$ hoặc $2, 3, 2$ hoặc $3, 2, 2$ trong mọi dãy.
:::

::: solution exr:jh-subgroup-series
1. Với $h \in H \cap G_i$ và $x \in H \cap G_{i+1}$, phần tử $h x h^{-1}$ nằm trong $H$, và nằm trong $G_{i+1}$ vì $G_{i+1}$ chuẩn tắc trong $G_i$.
2. Áp dụng định lý đẳng cấu thứ hai trong $G_i$ cho nhóm con $H \cap G_i$ và nhóm con chuẩn tắc $G_{i+1}$. Vì $(H \cap G_i) \cap G_{i+1} = H \cap G_{i+1}$, định lý cho $(H \cap G_i)/(H \cap G_{i+1}) \cong (H \cap G_i) G_{i+1} / G_{i+1}$, một nhóm con của $G_i / G_{i+1}$.
3. $A_5$ có độ dài hợp thành 1, còn $A_4$ có độ dài hợp thành 3, với các nhân tử $\mathbb{Z}/3, \mathbb{Z}/2, \mathbb{Z}/2$. Nhóm con $A_4$ của nhóm đơn $A_5$ không đơn.
:::

::: solution exr:jh-quotient-series
Ánh xạ $G_i \to G_i N / G_{i+1} N$, $g \mapsto g G_{i+1} N$, là toàn ánh, vì $G_i N = G_i (G_{i+1} N)$. Ở đây $G_{i+1} N$ chuẩn tắc trong $G_i N$, vì cả $G_i$ và $N$ đều chuẩn hóa nó. Hạt nhân chứa $G_{i+1}$. Vậy $G_i N/G_{i+1} N$ là một nhóm thương của nhóm đơn $G_i/G_{i+1}$, nên nó tầm thường hoặc đẳng cấu với nhóm đơn đó. Theo định lý đẳng cấu thứ ba, nó đẳng cấu với $(G_i N/N)/(G_{i+1} N/N)$. Bỏ đi các số hạng lặp lại, ta còn lại một dãy hợp thành của $G/N$. Vậy số nhân tử không tầm thường bằng độ dài hợp thành của $G/N$, và theo @prop:jh-normal-factors số nhân tử tầm thường bằng độ dài hợp thành của $N$.
:::

::: solution exr:jh-p-group-orders
1. Số hạng $G_{n-k}$ của @prop:jh-p-group-series có cấp $p^k$ và chuẩn tắc trong $G$.
2. Phía dưới $H$, dùng @prop:jh-p-group-series cho $H$. Phía trên $H$, ta chứng minh bằng quy nạp theo $|G|$ rằng một nhóm con thực sự $H$ nằm với chỉ số $p$ trong một nhóm con $H'$ mà trong đó nó chuẩn tắc. Gọi $Z$ là tâm của $G$, tâm này không tầm thường (@prop:act-p-group-center). Nếu $Z \not\subseteq H$ thì $H$ chuẩn tắc trong $HZ$ và $H \subsetneq HZ$. Lấy một nhóm con của $HZ/H$ có cấp $p$ và nghịch ảnh của nó. Nếu $Z \subseteq H$, áp dụng giả thiết quy nạp cho $H/Z$ trong $G/Z$, rồi nâng trở lại theo định lý tương ứng. Lặp lại bước này cho tới khi đạt tới $G$.
:::

::: solution exr:jh-direct-cancel
Theo @cor:jh-product-factors, các nhân tử của $G \times K$ là các nhân tử của $G$ và của $K$, còn các nhân tử của $H \times K$ là các nhân tử của $H$ và của $K$. Theo @thm:jh-jordan-holder hai danh sách này trùng nhau, nên bỏ đi các nhân tử của $K$ ta được cùng một danh sách cho $G$ và $H$. Với chiều ngược lại, lấy $G = \mathbb{Z}/4$ và $H = \mathbb{Z}/2 \times \mathbb{Z}/2$. Cả hai đều có các nhân tử $\mathbb{Z}/2, \mathbb{Z}/2$, và $\mathbb{Z}/4 \times \mathbb{Z}/2$ có một phần tử cấp 4 trong khi $(\mathbb{Z}/2)^3$ không có.
:::

::: solution exr:jh-two-maximal
Như trong chứng minh của @thm:jh-jordan-holder, $MN = G$, và định lý đẳng cấu thứ hai cho $G/M = NM/M \cong N/(M \cap N)$. Ánh xạ $G \to G/M \times G/N$, $g \mapsto (gM, gN)$, là một đồng cấu với hạt nhân $M \cap N$. Nó là toàn ánh: với $(aM, bN)$ cho trước, viết $a^{-1} b = mn$ với $m \in M$ và $n \in N$, rồi đặt $g = am = bn^{-1}$. Khi đó $gM = aM$ và $gN = bN$. Định lý đẳng cấu thứ nhất hoàn tất chứng minh.
:::

::: solution exr:jh-chief-series
1. Nếu $G \neq \{e\}$, chọn một nhóm con chuẩn tắc $G_1 \neq G$ của $G$ có cấp lớn nhất. Sau đó chọn một nhóm con chuẩn tắc $G_2$ của $G$ nằm trong $G_1$, khác $G_1$, có cấp lớn nhất, và cứ tiếp tục như vậy. Các cấp giảm dần, nên chuỗi đạt tới $\{e\}$.
2. Tích và giao của các nhóm con chuẩn tắc của $G$ đều chuẩn tắc trong $G$.
3. Theo phần 2, các làm mịn của hai dãy chính trong @thm:jh-schreier gồm các nhóm con chuẩn tắc của $G$. Như trong chứng minh của @cor:jh-any-group, một làm mịn của một dãy chính bằng các nhóm con chuẩn tắc của $G$ chỉ lặp lại các số hạng. Bỏ đi các nhân tử tầm thường ở cả hai phía, ta khớp được các nhân tử của hai dãy chính.
4. $S_4 \supsetneq A_4 \supsetneq V \supsetneq \{e\}$. Ba nhóm con cấp 2 của $V$ liên hợp với nhau trong $S_4$, nên không có nhóm con chuẩn tắc nào của $S_4$ nằm thực sự giữa $V$ và $\{e\}$. Một nhóm con nằm thực sự giữa $A_4$ và $V$ sẽ có cấp là bội của 4, chia hết 12 và nằm thực sự giữa 4 và 12, mà không có số nào như vậy. Nhóm con $A_4$ có chỉ số 2 trong $S_4$. Nhân tử $V \cong \mathbb{Z}/2 \times \mathbb{Z}/2$ không đơn.
:::

::: solution exr:jh-zassenhaus-cyclic
1. Nhóm con $A^*(A \cap B)$ là tổng của các nhóm con cấp $a^*$ và $\gcd(a, b)$, nên nó có cấp $\operatorname{lcm}(a^*, \gcd(a, b))$. Ba nhóm con còn lại được tìm theo cách tương tự.
2. Nhóm thương thứ nhất có cấp $\operatorname{lcm}(4, 30) / \operatorname{lcm}(4, 5) = 60/20 = 3$, và nhóm thương thứ hai có cấp $\operatorname{lcm}(5, 30)/\operatorname{lcm}(5, \gcd(4, 30)) = 30/10 = 3$.
3. Cố định một số nguyên tố, và cho $\alpha^* \leq \alpha$ và $\beta^* \leq \beta$ là các số mũ của nó trong $a^*, a, b^*, b$. Số mũ trong cấp thứ nhất là $\max(\alpha^*, \min(\alpha, \beta)) - \max(\alpha^*, \min(\alpha, \beta^*))$. Nếu $\min(\alpha, \beta) \leq \max(\alpha^*, \beta^*)$, hãy kiểm tra rằng nó bằng $0$. Trong trường hợp còn lại nó bằng $\min(\alpha, \beta) - \max(\alpha^*, \beta^*)$. Cấp thứ hai cho cùng giá trị theo tính đối xứng, vì công thức $\max(0, \min(\alpha, \beta) - \max(\alpha^*, \beta^*))$ không thay đổi khi ta đổi chỗ $\alpha$ với $\beta$ và $\alpha^*$ với $\beta^*$.
:::

::: solution exr:jh-refine-to-composition
1. Bỏ đi các số hạng lặp lại. Với mỗi bước $G_i \supsetneq G_{i+1}$, nhóm $G_i/G_{i+1}$ có một dãy hợp thành theo @prop:jh-existence. Các số hạng của dãy đó có dạng $K/G_{i+1}$ với các nhóm con $K$ nằm giữa $G_{i+1}$ và $G_i$, và định lý đẳng cấu thứ ba cho thấy các $K$ này cho các nhân tử đơn, như trong chứng minh của @prop:jh-normal-factors. Chèn chúng vào giữa $G_i$ và $G_{i+1}$.
2. Một làm mịn của dãy thành một dãy hợp thành có độ dài ít nhất bằng độ dài của dãy. Theo @thm:jh-jordan-holder, độ dài của nó bằng độ dài hợp thành của $G$.
3. Theo @prop:jh-normal-factors, các nhân tử của $G$ là các nhân tử của $N$ và của $G/N$, tính cả bội. Đếm chúng.
:::
