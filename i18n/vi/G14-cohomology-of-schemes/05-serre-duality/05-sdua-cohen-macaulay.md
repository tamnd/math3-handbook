---
title: "Vành địa phương Cohen-Macaulay"
source: content/G14-cohomology-of-schemes/05-serre-duality/05-sdua-cohen-macaulay.md
source_hash: "2b14b102"
translator: agent
reviewed_by: ""
---

## Số phương trình bằng số chiều

Cho $(B, \mathfrak{n})$ là một vành địa phương Noether có số chiều $n$. Một dãy $x_1, \dots, x_s \in \mathfrak{n}$ là chính quy trên một $B$-môđun $M$ nếu mỗi $x_i$ không là ước của không trên $M/(x_1, \dots, x_{i-1})M$. Nếu dãy này chính quy trên $B$ thì mỗi bước làm số chiều giảm đi $1$ (@prop:hsam-hypersurface). Vậy $s \leq n$. Những vành tốt nhất đạt được $s = n$.

::: definition def:sdua-cohen-macaulay (Cohen-Macaulay) {lean="none: không có trong Mathlib ở phiên bản được cố định; ở đó có RingTheory.Sequence.IsRegular"}
Một vành địa phương Noether $B$ có số chiều $n$ là *Cohen-Macaulay* nếu iđêan tối đại của nó chứa một dãy chính quy có độ dài $n$. Một lược đồ Noether địa phương $X$ là một **lược đồ Cohen-Macaulay** nếu mọi vành địa phương $\mathcal{O}_{X, x}$ của nó là Cohen-Macaulay.
:::

Một vành địa phương có số chiều $0$ là Cohen-Macaulay, với dãy rỗng. Một vành địa phương chính quy $A$ cũng vậy: với một hệ tham số chính quy, các vành thương $A/(x_1, \dots, x_{i-1})$ là chính quy theo @prop:rlr-quotient, nên chúng là các miền nguyên (@thm:rlr-domain), và $x_i$ khác $0$ trong đó.

::: example ex:sdua-two-planes-depth (Điểm chung của hai mặt phẳng)
Cho $B$ là vành địa phương của $X = Y_1 \cup Y_2$ tại $P$, tức là của $k[x_0, x_1, x_2, x_3]/(x_0x_2, x_0x_3, x_1x_2, x_1x_3)$ tại gốc tọa độ. Số chiều của nó là $2$. Phần tử $u = x_0 + x_2$ không là ước của không, vì nó khác $0$ trên cả hai mặt phẳng và $B$ là rút gọn. Trong $B/uB$ ta có $x_0 = -x_2$. Vậy $x_0$ triệt tiêu cả bốn tọa độ: $x_0^2 = -x_0x_2 = 0$, $x_0x_1 = -x_2x_1 = 0$, và $x_0x_2 = x_0x_3 = 0$. Nhưng $x_0 \neq 0$ trong $B/uB$. Vậy mọi phần tử của iđêan tối đại đều là ước của không trên $B/uB$, và dãy $u$ dừng lại sau một bước.

Một phần tử đầu tiên khác có thể cho kết quả tốt hơn không? Bổ đề tiếp theo trả lời là không.
:::

::: lemma lem:sdua-depth (Dãy chính quy và Ext) {lean="none: phần 1 là ModuleCat.exists_isRegular_tfae trong Mathlib, định lý Rees; không tìm thấy phần 2 ở phiên bản được cố định"}
Cho $(B, \mathfrak{n})$ là một vành địa phương Noether với trường thặng dư $\kappa$, cho $M \neq 0$ là một $B$-môđun hữu hạn sinh và $s \geq 0$.

1. Có một dãy có độ dài $s$ trong $\mathfrak{n}$ chính quy trên $M$ khi và chỉ khi $\operatorname{Ext}^i_B(\kappa, M) = 0$ với mọi $i < s$.
2. Trong trường hợp này, mỗi dãy trong $\mathfrak{n}$ có độ dài không quá $s$ và chính quy trên $M$ là phần đầu của một dãy chính quy có độ dài $s$.
:::

::: proof
Nhóm $\operatorname{Hom}_B(\kappa, M)$ khác $0$ khi và chỉ khi có một phần tử $m \neq 0$ của $M$ với linh hóa tử $\mathfrak{n}$, tức là khi và chỉ khi $\mathfrak{n} \in \operatorname{Ass} M$. Nếu $\mathfrak{n} \notin \operatorname{Ass} M$ thì $\mathfrak{n}$ không là tập con của hợp của hữu hạn iđêan nguyên tố liên kết (@prop:pdec-ass-finite, @prop:kpit-avoidance), nên $\mathfrak{n}$ chứa một phần tử không là ước của không trên $M$ (@thm:pdec-zero-divisors). Đảo lại, một phần tử không là ước của không trong $\mathfrak{n}$ loại trừ khả năng $\mathfrak{n} \in \operatorname{Ass} M$.

Cho $x \in \mathfrak{n}$ là một phần tử không là ước của không trên $M$. Khi đó $M/xM \neq 0$ theo @thm:jrad-nakayama. Phần tử $x$ tác động như $0$ trên $\operatorname{Ext}^i_B(\kappa, M)$, vì nó tác động như $0$ trên $\kappa$. Vậy dãy khớp dài của $0 \to M \xrightarrow{x} M \to M/xM \to 0$ tách thành các đoạn
$$ 0 \to \operatorname{Ext}^{i-1}_B(\kappa, M) \to \operatorname{Ext}^{i-1}_B(\kappa, M/xM) \to \operatorname{Ext}^i_B(\kappa, M) \to 0 . $$ {#eq:sdua-depth}
Do đó, với $s \geq 1$, các nhóm $\operatorname{Ext}^i_B(\kappa, M)$ triệt tiêu với mọi $i < s$ khi và chỉ khi các nhóm $\operatorname{Ext}^i_B(\kappa, M/xM)$ triệt tiêu với mọi $i < s - 1$. Ở đây $\operatorname{Hom}_B(\kappa, M) = 0$ do có $x$.

Cả hai phần suy ra bằng quy nạp theo $s$. Nếu các nhóm triệt tiêu với $i < s$ và $s \geq 1$ thì có một phần tử $x \in \mathfrak{n}$ không là ước của không. Ta có thể lấy bất kỳ phần tử nào như vậy, chẳng hạn phần tử đầu của một dãy cho trước, rồi tiếp tục với $M/xM$ và $s - 1$. Đảo lại, nếu $x_1, \dots, x_s$ chính quy trên $M$ thì các nhóm của $M/x_1M$ triệt tiêu với $i < s - 1$ theo quy nạp, và do đó các nhóm của $M$ triệt tiêu với $i < s$. $\square$
:::

Vậy mọi dãy chính quy trên $M$ không thể kéo dài thêm đều có cùng độ dài. Độ dài này gọi là *độ sâu* của $M$. Trong @ex:sdua-two-planes-depth, độ sâu là $1$ và số chiều là $2$, nên $B$ không là Cohen-Macaulay.

## Phép kiểm tra từ bên ngoài

Các vành mà ta cần là các vành thương $B = A/I$ của một vành địa phương chính quy $A$, chẳng hạn của một vành địa phương của $\mathbb{P}^N_k$. Trên $A$ có một phép kiểm tra thứ hai, với $B$ ở vị trí thứ nhất của $\operatorname{Ext}$. Phép kiểm tra này phù hợp với tính đối ngẫu.

::: theorem thm:sdua-cm-ext (Phép kiểm tra bằng Ext trên một vành chính quy) {lean="none: không có trong Mathlib ở phiên bản được cố định"}
Cho $(A, \mathfrak{m})$ là một vành địa phương chính quy có số chiều $N$, cho $M \neq 0$ là một $A$-môđun hữu hạn sinh và $s \geq 0$. Có một dãy có độ dài $s$ trong $\mathfrak{m}$ chính quy trên $M$ khi và chỉ khi $\operatorname{Ext}^i_A(M, A) = 0$ với mọi $i > N - s$.

Nói riêng, cho $B = A/I$ có số chiều $n$. Khi đó $B$ là Cohen-Macaulay khi và chỉ khi $\operatorname{Ext}^i_A(B, A) = 0$ với mọi $i > N - n$.
:::

::: proof
Đặt $\kappa = A/\mathfrak{m}$, và cho $x_1, \dots, x_N$ là một hệ tham số chính quy. Ta đã thấy rằng đó là một dãy chính quy. Vậy [[koszul-complex|phức Koszul]] $K$ của $x_1, \dots, x_N$ là một giải thức tự do của $\kappa$ (@thm:exto-koszul-regular). Ta cần hai tính chất của phức này.

*Cận.* Với mỗi $M$ hữu hạn sinh ta có $\operatorname{Ext}^i_A(M, A) = 0$ với $i > N$. Thật vậy, $\operatorname{Tor}_i^A(M, \kappa) = H_i(M \otimes K) = 0$ với $i > N$. Ta xây dựng một giải thức tự do $F_\bullet$ của $M$ trong đó mỗi $F_j$ biến một cơ sở thành một hệ sinh tối tiểu của hạt nhân tiếp theo. Khi đó các ma trận của các vi phân có các phần tử thuộc $\mathfrak{m}$, theo @thm:jrad-nakayama. Vậy $F_\bullet \otimes \kappa$ có vi phân bằng $0$, và $\operatorname{rank} F_i = \dim_\kappa\operatorname{Tor}_i^A(M, \kappa)$. Số này bằng $0$ với $i > N$.

*Trường thặng dư.* Ta có $\operatorname{Ext}^i_A(\kappa, A) = 0$ với $i < N$, và $\operatorname{Ext}^N_A(\kappa, A) \cong \kappa$. Khẳng định thứ nhất là @lem:sdua-depth cho $A$ và $s = N$. Ánh xạ cuối cùng của phức $\operatorname{Hom}_A(K, A)$ là $A^N \to A$ với các phần tử ma trận $\pm x_1, \dots, \pm x_N$, nên đối hạt nhân của nó là $\kappa$.

*Từ dãy đến Ext.* Cho $y_1, \dots, y_s$ là một dãy chính quy trên $M$, và đặt $M_j = M/(y_1, \dots, y_j)M$. Ta chỉ ra rằng $\operatorname{Ext}^i_A(M_j, A) = 0$ với $i > N - s + j$, bằng quy nạp lùi theo $j$. Với $j = s$, đó là cận ở trên. Với $j < s$, dãy $0 \to M_j \xrightarrow{y_{j+1}} M_j \to M_{j+1} \to 0$ cho ta dãy khớp
$$ \operatorname{Ext}^i_A(M_j, A) \xrightarrow{y_{j+1}} \operatorname{Ext}^i_A(M_j, A) \to \operatorname{Ext}^{i+1}_A(M_{j+1}, A) . $$
Với $i > N - s + j$, nhóm cuối bằng $0$. Vậy phép nhân với $y_{j+1}$ là một toàn ánh từ môđun hữu hạn sinh $\operatorname{Ext}^i_A(M_j, A)$ lên chính nó, và theo @thm:jrad-nakayama môđun này bằng $0$. Trường hợp $j = 0$ chính là khẳng định cần chứng minh.

*Từ Ext đến dãy.* Ta dùng quy nạp theo $s$. Với $s = 0$ thì không có gì phải chứng minh. Giả sử $s \geq 1$. Nếu $\mathfrak{m} \in \operatorname{Ass} M$ thì $\kappa \subseteq M$, và dãy $\operatorname{Ext}^N_A(M, A) \to \operatorname{Ext}^N_A(\kappa, A) \to \operatorname{Ext}^{N+1}_A(M/\kappa, A) = 0$ là khớp. Nhóm thứ nhất bằng $0$ theo giả thiết và nhóm thứ hai là $\kappa$, và đây là một mâu thuẫn. Vậy $\mathfrak{m} \notin \operatorname{Ass} M$, và như trong chứng minh của @lem:sdua-depth, có một phần tử $y \in \mathfrak{m}$ không là ước của không trên $M$. Dãy khớp $\operatorname{Ext}^{i-1}_A(M, A) \to \operatorname{Ext}^i_A(M/yM, A) \to \operatorname{Ext}^i_A(M, A)$ cho thấy rằng $\operatorname{Ext}^i_A(M/yM, A) = 0$ với $i > N - (s - 1)$. Theo quy nạp, $M/yM$ có một dãy chính quy có độ dài $s - 1$, và cùng với $y$ nó là một dãy chính quy trên $M$ có độ dài $s$.

Khẳng định cuối cùng là trường hợp $M = B$ và $s = n$, vì một dãy trong $\mathfrak{m}$ tác động trên $B$ thông qua ảnh của nó trong iđêan tối đại của $B$. $\square$
:::

::: example ex:sdua-three-axes (Ba đường thẳng đi qua một điểm)
Cho $X \subset \mathbb{P}^3_k$ là hợp của ba đường thẳng đi qua $P = (0 : 0 : 0 : 1)$ và không cùng nằm trên một mặt phẳng. Trong các tọa độ thích hợp, $X$ có iđêan $(x_0x_1, x_1x_2, x_2x_0)$. Ở gần $P$, đó là hợp của ba trục trong $\mathbb{A}^3$. Ba phần tử sinh có hai hệ thức:
$$ x_2 \cdot (x_0x_1) - x_0 \cdot (x_1x_2) = 0 , \qquad x_0 \cdot (x_1x_2) - x_1 \cdot (x_2x_0) = 0 . $$
Hai hệ thức này sinh ra mọi hệ thức. Giả sử $a \cdot x_0x_1 + b \cdot x_1x_2 + c \cdot x_2x_0 = 0$. Xét modulo $x_2$, $x_0$ và $x_1$, ta thấy $x_2 \mid a$, $x_0 \mid b$ và $x_1 \mid c$. Vậy $a = x_2a'$, $b = x_0b'$, $c = x_1c'$ với $a' + b' + c' = 0$. Như vậy còn lại hai tham số tự do. Trên $P' = \mathbb{P}^3_k$ ta được giải thức
$$ 0 \to \mathcal{O}(-3)^2 \to \mathcal{O}(-2)^3 \to \mathcal{O} \to \mathcal{O}_X \to 0 . $$ {#eq:sdua-three-axes}
Vậy $\mathcal{E}xt^i(\mathcal{O}_X, \omega_{P'}) = 0$ với $i \geq 3$, và $X$ là Cohen-Macaulay theo định lý. Bó đối ngẫu hóa là đối hạt nhân của $\mathcal{O}(-2)^3 \to \mathcal{O}(-1)^2$, cho bởi ma trận chuyển vị. Mọi phần tử của ma trận này đều triệt tiêu tại $P$. Vậy $\omega^\circ_X$ cần hai phần tử sinh tại $P$, và nó không khả nghịch. Với ba đường thẳng đi qua $P$ trong cùng một mặt phẳng thì $\omega^\circ_X$ là $\mathcal{O}_X$, theo @eq:sdua-hypersurface với $N = 2$ và $d = 3$.
:::

Chương trình `examples/G14/duality` tính các môđun phân bậc $\operatorname{Ext}^i_A(A/I, A)$ cho các iđêan sinh bởi các đơn thức trong $A = k[x_0, \dots, x_N]$. Với ba trục, chỉ có $\operatorname{Ext}^2$ là khác $0$. Với iđêan của hai mặt phẳng, chương trình còn tìm được $\operatorname{Ext}^3$, có số chiều $1$ ở mỗi bậc $\geq -4$. Ta gặp lại @eq:sdua-planes-omega: đó là môđun của $k(P)$ ở các bậc mà môđun này khác $0$.

## Các quy tắc

::: proposition prop:sdua-cm-rules (Các quy tắc cho vành Cohen-Macaulay) {lean="none: không có trong Mathlib ở phiên bản được cố định"}
Cho $(B, \mathfrak{n})$ là một vành địa phương Noether có số chiều $n$.

1. Cho $x \in \mathfrak{n}$ là một phần tử không là ước của không trên $B$. Khi đó $B$ là Cohen-Macaulay khi và chỉ khi $B/xB$ là Cohen-Macaulay.
2. Nếu $B$ là Cohen-Macaulay thì $\dim B/\mathfrak{p} = n$ với mỗi iđêan nguyên tố liên kết $\mathfrak{p}$ của $B$. Vậy $B$ không có iđêan nguyên tố nhúng, và mọi thành phần của $\operatorname{Spec} B$ có số chiều $n$.
3. Cho $B$ là Cohen-Macaulay, và cho $x_1, \dots, x_r \in \mathfrak{n}$ với $\dim B/(x_1, \dots, x_r) = n - r$. Khi đó $x_1, \dots, x_r$ là một dãy chính quy, và $B/(x_1, \dots, x_r)$ là Cohen-Macaulay.
4. Nếu $B$ là rút gọn và $n = 1$ thì $B$ là Cohen-Macaulay. Nếu $B$ là một miền nguyên chuẩn tắc và $n \geq 2$ thì $\mathfrak{n}$ chứa một dãy chính quy có độ dài $2$. Vậy các miền nguyên địa phương chuẩn tắc có số chiều $2$ là Cohen-Macaulay.
5. Một lược đồ có kiểu hữu hạn địa phương trên một trường là Cohen-Macaulay nếu các vành địa phương của nó tại các điểm đóng là Cohen-Macaulay.
:::

::: proof

1. Theo @prop:hsam-hypersurface ta có $\dim B/xB = n - 1$. Một dãy chính quy có độ dài $n - 1$ trên $B/xB$ cho ta một dãy chính quy có độ dài $n$ trên $B$ bắt đầu bằng $x$. Đảo lại, nếu $B$ là Cohen-Macaulay thì theo phần 2 của @lem:sdua-depth, dãy $x$ là phần đầu của một dãy chính quy có độ dài $n$.
2. Ta chứng minh nhiều hơn: nếu $\mathfrak{n}$ chứa một dãy chính quy $x_1, \dots, x_s$ trên $B$ thì $\dim B/\mathfrak{p} \geq s$ với mỗi $\mathfrak{p} \in \operatorname{Ass} B$. Với $s = 0$, điều này là hiển nhiên. Giả sử $s \geq 1$, đặt $x = x_1$, và đặt $J = \{b \in B : \mathfrak{p}b = 0\}$, một iđêan khác $0$. Nếu $J \subseteq xB$ thì mỗi $b \in J$ có dạng $xc$, và $\mathfrak{p}xc = 0$ cho ta $\mathfrak{p}c = 0$. Vậy $J = xJ$, và $J = 0$ theo @thm:jrad-nakayama, một mâu thuẫn. Vậy có một phần tử $b \in J$ có ảnh khác $0$ trong $B/xB$. Linh hóa tử của ảnh này chứa $\mathfrak{p}$ và $x$, và nó là tập con của một iđêan nguyên tố liên kết $\mathfrak{q}$ của $B/xB$ (@prop:pdec-ass-nonempty). Ta có $x \notin \mathfrak{p}$, vì $x$ không là ước của không. Vậy $\mathfrak{p} \subsetneq \mathfrak{q}$, và $\dim B/\mathfrak{p} \geq \dim B/\mathfrak{q} + 1 \geq (s - 1) + 1$ theo quy nạp.
3. Theo @prop:hsam-hypersurface, mỗi phần tử trong $r$ phần tử làm số chiều giảm đi nhiều nhất $1$, nên mỗi phần tử làm số chiều giảm đi đúng $1$. Nói riêng, $x_1$ không thuộc iđêan nguyên tố $\mathfrak{p}$ nào với $\dim B/\mathfrak{p} = n$. Theo phần 2, nó không thuộc iđêan nguyên tố liên kết nào, nên nó không là ước của không theo @thm:pdec-zero-divisors. Theo phần 1, vành $B/x_1B$ là Cohen-Macaulay. Ta tiếp tục với $x_2, \dots, x_r$.
4. Nếu $B$ là rút gọn thì các iđêan nguyên tố liên kết của nó là các iđêan nguyên tố tối tiểu: nếu $\mathfrak{p}$ là linh hóa tử của $b \neq 0$ thì một iđêan nguyên tố tối tiểu $\mathfrak{p}'$ với $b \notin \mathfrak{p}'$ sẽ chứa $\mathfrak{p}$. Với $n = 1$, iđêan $\mathfrak{n}$ không tối tiểu, nên nó chứa một phần tử không là ước của không. Bây giờ cho $B$ là một miền nguyên chuẩn tắc với $n \geq 2$, và cho $x \neq 0$ thuộc $\mathfrak{n}$. Theo @lem:lbd-associated, các iđêan nguyên tố liên kết của $B/xB$ có độ cao $1$. Vậy $\mathfrak{n}$ không phải là một trong số đó, và nó chứa một phần tử không là ước của không trên $B/xB$.
5. Câu hỏi có tính địa phương, nên ta giả sử $X = \operatorname{Spec} R$ là một lược đồ con đóng của $\mathbb{A}^N_k$. Cho $y \in X$. Bao đóng của $y$ chứa một điểm đóng $x$ (@prop:mph-closed-points). Gọi $A$ là vành địa phương của $\mathbb{A}^N$ tại $x$, một vành chính quy có số chiều $N$ (@prop:rlr-polynomial-local). Gọi $n$ là số chiều của $B = \mathcal{O}_{X, x}$, và gọi $\mathfrak{q} \subset A$ và $\mathfrak{p} \subset B$ là các iđêan nguyên tố của $y$. Khi đó $A_\mathfrak{q}$ là chính quy theo @prop:rlr-polynomial. Theo @thm:sdua-cm-ext và phép địa phương hóa, $\operatorname{Ext}^i_{A_\mathfrak{q}}(B_\mathfrak{p}, A_\mathfrak{q}) = 0$ với $i > N - n$. Theo @prop:nlst-catenary, mọi xích tối đại gồm các iđêan nguyên tố nằm giữa hai iđêan nguyên tố cho trước của $A$ có cùng độ dài. Vậy $\dim A_\mathfrak{q} = N - \dim A/\mathfrak{q}$, còn $\dim B_\mathfrak{p} \leq n - \dim B/\mathfrak{p}$ thì luôn đúng. Vì $A/\mathfrak{q} = B/\mathfrak{p}$, ta được $\dim A_\mathfrak{q} - \dim B_\mathfrak{p} \geq N - n$. Vậy các nhóm này triệt tiêu với mọi $i > \dim A_\mathfrak{q} - \dim B_\mathfrak{p}$, và $B_\mathfrak{p}$ là Cohen-Macaulay theo @thm:sdua-cm-ext. $\square$
:::

Phần 3 cho một vành chính quy $A$ bao gồm các *giao đầy đủ*: nếu $\dim A/(f_1, \dots, f_r) = \dim A - r$ thì $f_1, \dots, f_r$ là một dãy chính quy và vành thương là Cohen-Macaulay. Vậy có một chiếc thang các điều kiện trên một vành thương của một vành địa phương chính quy (@fig:sdua-ladder).

::: figure fig:sdua-ladder {fig=g14-sdua-ladder width=0.95}
Mỗi điều kiện kéo theo điều kiện tiếp theo. Dưới mỗi bước có một vành địa phương có tính chất bên phải mà không có tính chất bên trái: điểm lùi $y^2 = x^3$, ba trục trong $\mathbb{A}^3$, và hai mặt phẳng trong $\mathbb{A}^4$ có một điểm chung.
:::

Điểm lùi $k[x, y]/(y^2 - x^3)$ là một giao đầy đủ, nhưng tại gốc tọa độ nó không chính quy. Ba trục là Cohen-Macaulay theo phần 4. Chúng không là giao đầy đủ: iđêan $I$ của chúng có độ cao $2$, nhưng $I/\mathfrak{m}I$ có số chiều $3$, nên hai phần tử không thể sinh ra $I$. Hai mặt phẳng lập thành một lược đồ rút gọn, nên không có iđêan nguyên tố nhúng, nhưng điểm chung vẫn là một điểm xấu. Các điều kiện cùng số chiều và không có iđêan nguyên tố nhúng là cần, nhưng không đủ.

::: check chk:sdua-cohen-macaulay

1. Cho $B = k[x, y]/(x^2, xy)$, địa phương hóa tại gốc tọa độ. Phần nào của @prop:sdua-cm-rules cho thấy $B$ không là Cohen-Macaulay?
2. Tìm một dãy chính quy có độ dài $1$ trên vành địa phương của ba trục tại gốc tọa độ, và số chiều trên $k$ của vành thương.
3. Hai mặt phẳng trong $\mathbb{A}^3$ luôn gặp nhau theo một đường thẳng nếu chúng không song song. Hợp của chúng có là Cohen-Macaulay không?
:::
