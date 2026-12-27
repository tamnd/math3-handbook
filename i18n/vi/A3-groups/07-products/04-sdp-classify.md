---
title: Những phép xoắn nào cho cùng một nhóm
source: content/A3-groups/07-products/04-sdp-classify.md
source_hash: "7180de00"
translator: agent
reviewed_by: ""
---

Một tích nửa trực tiếp $N \rtimes_\varphi H$ phụ thuộc vào tác động $\varphi$, và các tác động khác nhau có thể cho cùng một nhóm. Lấy $N = \mathbb{Z}/7$ và $H = \mathbb{Z}/3$. Một tác động được xác định bởi $\varphi_1 = \mu_a$, phép nhân với một phần tử khả nghịch $a$, và nó phải thỏa mãn $\mu_a^3 = \mu_{a^3} = \mu_1$. Vậy $a^3 \equiv 1 \pmod 7$, cho ta $a = 1$, $2$ hoặc $4$. Phần tử $a = 1$ cho tích trực tiếp $\mathbb{Z}/7 \times \mathbb{Z}/3 \cong \mathbb{Z}/21$. Các phần tử 2 và 4 cho hai nhóm cấp 21 không abel. Mục này chứng tỏ rằng hai nhóm đó đẳng cấu, và phân loại các nhóm cấp $pq$.

## Thay đổi phép xoắn

::: proposition prop:sdp-isomorphic-twists (Các phép xoắn đẳng cấu)
Cho $\varphi, \psi \colon H \to \operatorname{Aut}(N)$ là các đồng cấu. Giả sử có các tự đẳng cấu $\alpha$ của $H$ và $\beta$ của $N$ với
$$ \psi_{\alpha(h)} = \beta \circ \varphi_h \circ \beta^{-1} \quad \text{for all } h \in H . $$ {#eq:sdp-twist}
Khi đó $F(n, h) = (\beta(n), \alpha(h))$ là một đẳng cấu từ $N \rtimes_\varphi H$ vào $N \rtimes_\psi H$.
:::

::: proof
Ánh xạ $F$ là một song ánh, vì $\alpha$ và $\beta$ là song ánh. Với hai phần tử,
$$ F\big((n_1, h_1)(n_2, h_2)\big) = F(n_1 \varphi_{h_1}(n_2), h_1 h_2) = (\beta(n_1) \, \beta(\varphi_{h_1}(n_2)), \ \alpha(h_1) \alpha(h_2)) . $$
Trong $N \rtimes_\psi H$,
$$ F(n_1, h_1) F(n_2, h_2) = (\beta(n_1) \, \psi_{\alpha(h_1)}(\beta(n_2)), \ \alpha(h_1) \alpha(h_2)) . $$
Theo @eq:sdp-twist, $\psi_{\alpha(h_1)}(\beta(n_2)) = \beta(\varphi_{h_1}(n_2))$, nên hai kết quả bằng nhau.
:::

::: lean prop:sdp-isomorphic-twists
:::

Hai trường hợp được dùng nhiều nhất. Với $\beta$ là ánh xạ đồng nhất, $\psi = \varphi \circ \alpha^{-1}$: ta đổi tên các phần tử của $H$. Với $\alpha$ là ánh xạ đồng nhất, mỗi $\psi_h$ là liên hợp của $\varphi_h$ bởi $\beta$ trong $\operatorname{Aut}(N)$: ta đổi tên các phần tử của $N$.

Cho $H = \mathbb{Z}/m$. Một đồng cấu $\varphi \colon \mathbb{Z}/m \to \operatorname{Aut}(N)$ được xác định bởi tự đẳng cấu $a = \varphi_1$, mà phải thỏa mãn $a^m = \mathrm{id}$, và khi đó $\varphi_h = a^h$. Đặt $\psi_1 = a^k$ với $\gcd(k, m) = 1$, và cho $l$ là một nghịch đảo của $k$ modulo $m$. Tự đẳng cấu $\alpha(h) = lh$ của $\mathbb{Z}/m$ cho $\psi_{\alpha(1)} = a^{kl} = a = \varphi_1$. Vậy @eq:sdp-twist đúng với $\beta = \mathrm{id}$. Nói cách khác: các phần tử sinh $a$ và $a^k$ của cùng một nhóm con cyclic của $\operatorname{Aut}(N)$ cho các tích đẳng cấu. Với $\mathbb{Z}/7 \rtimes \mathbb{Z}/3$ ta có $4 = 2^2$ và $\gcd(2, 3) = 1$, nên các phần tử 2 và 4 cho cùng một nhóm.

## Nhóm cấp pq

Chương 5 đã chứng minh rằng một nhóm cấp $pq$, với các số nguyên tố $p < q$ và $p \nmid q - 1$, là cyclic (@prop:syl-order-pq-cyclic). Tích nửa trực tiếp giải quyết trường hợp còn lại.

::: proposition prop:sdp-order-pq (Nhóm cấp pq)
Cho $p < q$ là các số nguyên tố với $p \mid q - 1$. Sai khác đẳng cấu, có đúng hai nhóm cấp $pq$: nhóm cyclic $\mathbb{Z}/pq$, và một nhóm $\mathbb{Z}/q \rtimes_\varphi \mathbb{Z}/p$ không abel, với $\varphi_1 = \mu_b$ cho một $b$ bất kỳ có cấp $p$ trong $U(q)$.
:::

::: proof
Cho $|G| = pq$. Số $n_q$ các $q$-nhóm con Sylow chia hết $p$ và bằng $1$ modulo $q$, theo các định lý Sylow của Chương 5. Vì $p < q$, $n_q = 1$, và $q$-nhóm con Sylow $Q$ chuẩn tắc. Cho $P$ là một $p$-nhóm con Sylow. Theo định lý Lagrange $P \cap Q = \{e\}$, và $|P| \cdot |Q| = pq$, nên $P$ là một phần bù của $Q$. Cả hai đều cyclic có cấp nguyên tố (@cor:cos-prime-order). Theo @thm:sdp-internal-semidirect, $G \cong \mathbb{Z}/q \rtimes_\varphi \mathbb{Z}/p$ với một $\varphi$ nào đó.

Theo @prop:hom-aut-cyclic, $\operatorname{Aut}(\mathbb{Z}/q) = \{\mu_a : a \in U(q)\} \cong U(q)$. Vậy $\varphi_1 = \mu_a$ với $a^p = 1$ trong $U(q)$. Nếu $a = 1$, thì $G \cong \mathbb{Z}/q \times \mathbb{Z}/p \cong \mathbb{Z}/pq$ theo @thm:sdp-crt.

Cho $a \neq 1$. Các phần tử $x$ của $U(q)$ với $x^p = 1$ là nghiệm của đa thức $x^p - 1$ trên trường $\mathbb{Z}/q$. Một đa thức bậc $p$ trên một trường có nhiều nhất $p$ nghiệm, theo định lý về nghiệm và nhân tử, như trên $\mathbb{R}$. Vì $p$ chia hết $|U(q)| = q - 1$, định lý Cauchy (@thm:act-cauchy) cho một phần tử $b$ cấp $p$ trong $U(q)$. Các lũy thừa thứ $p$ của nó là nghiệm, nên các nghiệm chính là các phần tử của $\langle b \rangle$. Do đó $a = b^k$ với $0 < k < p$, và $\gcd(k, p) = 1$. Theo thảo luận sau @prop:sdp-isomorphic-twists, $a$ và $b$ cho các tích đẳng cấu. Vậy $G$ đẳng cấu với tích ứng với $b$.

Tích này không abel: $(0, 1)(1, 0) = (b, 1)$, trong khi $(1, 0)(0, 1) = (1, 1)$, và $b \neq 1$. Vậy hai nhóm không đẳng cấu, và cả hai đều tồn tại.
:::

::: example ex:sdp-order-pq (Các cấp nhỏ)
1. Cấp 6, với $p = 2$ và $q = 3$: các nhóm là $\mathbb{Z}/6$ và $\mathbb{Z}/3 \rtimes \mathbb{Z}/2 \cong S_3$.
2. Cấp $2q$ với một số nguyên tố lẻ $q$: phần tử cấp 2 trong $U(q)$ là $-1$, nên các nhóm là $\mathbb{Z}/2q$ và nhóm nhị diện $D_q$, theo @prop:sdp-dihedral.
3. Cấp 21: các nhóm là $\mathbb{Z}/21$ và $\mathbb{Z}/7 \rtimes \mathbb{Z}/3$ với $\varphi_1 = \mu_2$. Nhóm thứ hai có một phần tử cấp 1, sáu phần tử cấp 7 và mười bốn phần tử cấp 3. Nó là nhóm con của nhóm afin của $\mathbb{Z}/7$ gồm các ánh xạ $x \mapsto ax + b$ với $a \in \{1, 2, 4\}$.
4. Cấp $39 = 3 \cdot 13$: ở đây $3 \mid 12$, nên có hai nhóm cấp 39. Cấp $35 = 5 \cdot 7$: ở đây $5 \nmid 6$, nên mọi nhóm cấp 35 đều cyclic.
:::

## Mười sáu phần tử

Mệnh đề không nói rằng các phép xoắn khác nhau luôn cho các nhóm khác nhau, và cũng không nói rằng các nhóm bằng nhau cần các phép xoắn liên hệ với nhau bởi @eq:sdp-twist. Với các trường hợp nhỏ, máy tính có thể so sánh các nhóm. Cho $N = \mathbb{Z}/8$ và $H = \mathbb{Z}/2$. Ở đây $\operatorname{Aut}(\mathbb{Z}/8) \cong U(8) = \{1, 3, 5, 7\}$, và mọi phần tử của $U(8)$ có bình phương bằng 1. Vậy mỗi $a \in U(8)$ cho một tác động $\varphi_1 = \mu_a$, và có bốn tích nửa trực tiếp $G_a = \mathbb{Z}/8 \rtimes \mathbb{Z}/2$. Nhóm $U(8)$ abel, nên phép liên hợp trong $\operatorname{Aut}(N)$ không thay đổi gì, và $\operatorname{Aut}(\mathbb{Z}/2)$ tầm thường. Vậy @prop:sdp-isomorphic-twists không liên hệ hai nhóm nào trong số đó.

Gói `products` xây bốn nhóm và đếm:

| $a$ | tâm | phần tử cấp 2 | phần tử cấp 8 | nhóm |
| --- | --- | --- | --- | --- |
| 1 | 16 | 3 | 8 | $\mathbb{Z}/8 \times \mathbb{Z}/2$ |
| 3 | 2 | 5 | 4 | không abel |
| 5 | 4 | 3 | 8 | không abel |
| 7 | 2 | 9 | 4 | $D_8$ |

Hai nhóm có các số đếm khác nhau thì không đẳng cấu, vì một đẳng cấu bảo toàn tâm và cấp. Vậy bốn nhóm đôi một không đẳng cấu (@exr:sdp-eight-by-two). Hàng cuối là nhóm nhị diện của hình bát giác, theo @prop:sdp-dihedral. Bốn tích này là bốn trong mười bốn nhóm cấp 16.

::: check chk:sdp-classify
1. Liệt kê các $a \in U(13)$ với $a^3 = 1$, và cho biết những phần tử nào trong số đó cho các tích $\mathbb{Z}/13 \rtimes \mathbb{Z}/3$ đẳng cấu.
2. Có bao nhiêu nhóm cấp 15? Cấp 57?
3. Trong $G_7 = \mathbb{Z}/8 \rtimes \mathbb{Z}/2$, tính $(1, 1)^2$ và $(0, 1)(1, 0)(0, 1)^{-1}$.
:::
