---
title: "Hệ tuyến tính với hệ số tốt"
source: content/N11-elliptic-equations/12-elliptic-systems/04-esy-linear.md
source_hash: "7063ebdc"
translator: agent
reviewed_by: ""
---

## Năng lượng cho ta những gì

Lý thuyết chính quy của Chương 4 và Chương 6 bắt đầu bằng bất đẳng thức Caccioppoli. Chứng minh của nó dùng hàm thử $\zeta^2 (u - m)$, và điều này cũng làm được với một vectơ $m \in \mathbb{R}^N$. Với điều kiện Legendre-Hadamard thì có một điểm khác: ta không thể dùng cận dưới tại từng điểm. Ta phải dùng nó cho tích phân, tức là cho một hàm bằng $0$ trên biên.

::: lemma lem:esy-caccioppoli (Bất đẳng thức Caccioppoli cho hệ)
Cho $0 < \rho < R \le 1$, và cho $B_\rho$, $B_R$ là các hình cầu có cùng tâm. Giả sử $A$ bị chặn bởi $a_1$ trên $B_R$, và một trong các điều sau đúng với $a_0$:

- (a) $A$ đo được và thỏa mãn điều kiện Legendre;
- (b) $A$ là hằng và thỏa mãn điều kiện Legendre-Hadamard;
- (c) $A$ liên tục trên $\bar B_R$ và thỏa mãn điều kiện Legendre-Hadamard.

Cho $u \in H^1(B_R; \mathbb{R}^N)$ là một nghiệm yếu của $-\operatorname{div}(A \nabla u) = f - \operatorname{div} F$ trong $B_R$ với $f$ và $F$ thuộc $L^2$. Khi đó với mỗi $m \in \mathbb{R}^N$
$$ \int_{B_\rho} |\nabla u|^2 \, dx \le \frac{C}{(R - \rho)^2} \int_{B_R} |u - m|^2 \, dx + C (R - \rho)^2 \int_{B_R} |f|^2 \, dx + C \int_{B_R} |F|^2 \, dx . $$ {#eq:esy-caccioppoli}
Trong các trường hợp (a) và (b), $C$ chỉ phụ thuộc vào $n$, $N$, $a_0$ và $a_1$, và không cần $R \le 1$. Trong trường hợp (c), nó còn phụ thuộc vào môđun liên tục của $A$.
:::

::: proof
Lấy $\zeta \in C_c^\infty(B_R)$ với $\zeta = 1$ trên $B_\rho$, $0 \le \zeta \le 1$ và $|\nabla \zeta| \le \frac{2}{R - \rho}$. Đặt $w = u - m$, $Q = w \otimes \nabla \zeta$ và $G = \nabla (\zeta w) = \zeta \nabla u + Q$. Hàm thử $\varphi = \zeta^2 w \in H_0^1(B_R; \mathbb{R}^N)$ có gradient $\zeta^2 \nabla u + 2\zeta Q = \zeta (G + Q)$. Vậy $A \nabla u : \nabla \varphi = A (G - Q) : (G + Q)$, và @eq:esy-weak nói rằng
$$ \int A G : G \, dx = \int \big( \zeta^2 f \cdot w + \zeta F : (G + Q) \big) \, dx + \int \big( A Q : G - A G : Q + A Q : Q \big) \, dx . $$ {#eq:esy-caccioppoli-identity}
Hàm $\zeta w$ thuộc $H_0^1(B_R; \mathbb{R}^N)$. Theo @eq:esy-legendre, theo @eq:esy-garding-constant hoặc theo @eq:esy-garding, vế trái ít nhất là $\frac{a_0}{2} \int |G|^2 \, dx - C' \int |\zeta w|^2 \, dx$, trong đó $C' = 0$ trong các trường hợp (a) và (b). Ở vế phải, ta dùng $2st \le \varepsilon s^2 + \frac1\varepsilon t^2$ cho các tích có $G$, và chuyển $\frac{a_0}{4} \int |G|^2 \, dx$ sang vế trái. Phần còn lại không vượt quá
$$ C \int |Q|^2 \, dx + C \int_{B_R} |F|^2 \, dx + (R - \rho)^2 \int_{B_R} |f|^2 \, dx + \frac{1}{(R - \rho)^2} \int_{B_R} |w|^2 \, dx . $$
Cuối cùng, $|Q|^2 \le \frac{4}{(R - \rho)^2} |w|^2$, trong trường hợp (c) ta có $C' \le C' (R - \rho)^{-2}$, và $G = \nabla u$ trên $B_\rho$.
:::

Với một ánh xạ hằng, đây đã là bước chính để đi tới tính trơn.

::: lemma lem:esy-decay (Hệ số hằng)
Cho $A_0$ là hằng, bị chặn bởi $a_1$, và thỏa mãn điều kiện Legendre-Hadamard với $a_0$. Các hằng số $C$ chỉ phụ thuộc vào $n$, $N$, $a_0$ và $a_1$, và mọi hình cầu có cùng tâm.

1. Cho $v \in H^1(B_R; \mathbb{R}^N)$ là một nghiệm yếu của $-\operatorname{div}(A_0 \nabla v) = 0$ trong $B_R$. Khi đó $v$ trơn trong $B_R$, và với $0 < r \le R$
$$ \int_{B_r} |\nabla v|^2 \, dx \le C \Big( \frac rR \Big)^n \int_{B_R} |\nabla v|^2 \, dx , \qquad J(\nabla v, B_r) \le C \Big( \frac rR \Big)^{n+2} J(\nabla v, B_R) . $$ {#eq:esy-decay}
2. Cho $w \in H^1(B_R; \mathbb{R}^N)$ là một nghiệm yếu của $-\operatorname{div}(A_0 \nabla w) = g - \operatorname{div} F$ trong $B_R$ với $g$ và $F$ thuộc $L^2$. Khi đó với $0 < r \le R$
$$ J(\nabla w, B_r) \le C \Big( \frac rR \Big)^{n+2} J(\nabla w, B_R) + C \, J(F, B_R) + C R^2 \int_{B_R} |g|^2 \, dx , $$ {#eq:esy-comparison}
$$ \int_{B_r} |\nabla w|^2 \, dx \le C \Big( \frac rR \Big)^n \int_{B_R} |\nabla w|^2 \, dx + C \, J(F, B_R) + C R^2 \int_{B_R} |g|^2 \, dx . $$ {#eq:esy-comparison-size}
:::

::: proof
*Phần 1.* Các bất đẳng thức không thay đổi qua phép đổi biến $x \mapsto Rx$, nên ta lấy $R = 1$. Với $r \ge \frac12$, chúng là tầm thường với $C = 2^{n+2}$. Cho $\eta_\delta$ là một nhân làm trơn. Với $\delta$ nhỏ, hàm $v_\delta = \eta_\delta * v$ là một nghiệm trơn trên $B_{7/8}$, vì $A_0$ là hằng, và mọi đạo hàm của $v_\delta$ cũng là nghiệm. Ta dùng @lem:esy-caccioppoli (b) với $f = 0$, $F = 0$ và $m = 0$ cho $v_\delta$ và các đạo hàm của nó, trên hữu hạn hình cầu nằm giữa $B_{1/2}$ và $B_{3/4}$. Với mọi $k$, điều này cho $\lVert v_\delta \rVert_{H^k(B_{1/2})} \le C_k \lVert v_\delta \rVert_{L^2(B_{3/4})}$. Với $k > \frac n2 + 1$ và @thm:esm-embedding, ta được
$$ \sup_{B_{1/2}} \big( |v_\delta| + |\nabla v_\delta| \big) \le C \lVert v_\delta \rVert_{L^2(B_{3/4})} . $$ {#eq:esy-smooth-bound}
Điều tương tự đúng với $v_\delta - v_{\delta'}$. Vậy khi $\delta \to 0$, các hàm $v_\delta$ hội tụ trong $H^k(B_{1/2})$, và $v$ trơn trên hình cầu này. Cùng chứng minh đó dùng được quanh mỗi điểm của $B_1$, nên $v$ trơn trong $B_1$.

Bây giờ, với mỗi vectơ $m$, hàm $\partial_k v - m$ là một nghiệm. Áp dụng @eq:esy-smooth-bound cho hàm này, ta được $\sup_{B_{1/2}} |\partial_k v| \le C \lVert \partial_k v \rVert_{L^2(B_1)}$, và khi $m$ là giá trị trung bình của $\partial_k v$ trên $B_1$, ta được $\sup_{B_{1/2}} |\nabla \partial_k v|^2 \le C J(\partial_k v, B_1)$. Với $r \le \frac12$ ta có $\int_{B_r} |\nabla v|^2 \, dx \le \omega_n r^n \sup_{B_{1/2}} |\nabla v|^2$ và $J(\nabla v, B_r) \le \omega_n r^n \cdot r^2 \sup_{B_{1/2}} |D^2 v|^2$.

*Phần 2.* Gọi $F_B$ là giá trị trung bình của $F$ trên $B_R$. Ta có thể thay $F$ bằng $F - F_B$, vì $\int F_B : \nabla \varphi \, dx = 0$ với $\varphi \in H_0^1(B_R; \mathbb{R}^N)$. Theo @cor:esy-existence với $d = 2R$, tồn tại $h \in H_0^1(B_R; \mathbb{R}^N)$ thỏa mãn $-\operatorname{div}(A_0 \nabla h) = g - \operatorname{div} F$ và
$$ \int_{B_R} |\nabla h|^2 \, dx \le C \, J(F, B_R) + C R^2 \int_{B_R} |g|^2 \, dx . $$
Phần 1 áp dụng được cho $v = w - h$. Sau đó dùng $J(\nabla w, B_r) \le 2 J(\nabla v, B_r) + 2 \int_{B_R} |\nabla h|^2 \, dx$, và bất đẳng thức tương tự với $v$ và $w$ đổi chỗ cho nhau ở bán kính $R$, theo các quy tắc @eq:esc-oscillation-rules. Bất đẳng thức thứ hai được suy ra theo cùng cách.
:::

Đây là các phát biểu của @lem:esc-decay và @lem:esc-comparison, bây giờ cho gradient của các hàm vectơ.

## Hai định lý cùng một lúc

::: theorem thm:esy-linear (Tính chính quy cho hệ tuyến tính)
Cho $A$ thỏa mãn điều kiện Legendre-Hadamard với $a_0$ trong $B_1$, và cho $u \in H^1(B_1; \mathbb{R}^N)$ là một nghiệm yếu của $-\operatorname{div}(A \nabla u) = f - \operatorname{div} F$ trong $B_1$.

1. Giả sử các hệ số bị chặn bởi $\Lambda$ và liên tục Lipschitz với hằng số $\Lambda$ trên $\bar B_1$, $f \in L^2(B_1; \mathbb{R}^N)$ và $F = 0$. Khi đó $u \in H^2(B_{1/2}; \mathbb{R}^N)$, và
$$ \lVert u \rVert_{H^2(B_{1/2})} \le C \big( \lVert u \rVert_{L^2(B_1)} + \lVert f \rVert_{L^2(B_1)} \big) . $$ {#eq:esy-linear-energy}
2. Giả sử $0 < \gamma < 1$, các hệ số thuộc $C^{0,\gamma}(\bar B_1)$ với chuẩn không vượt quá $\Lambda$, $f \in L^\infty(B_1; \mathbb{R}^N)$ và $F \in C^{0,\gamma}(\bar B_1; \mathbb{R}^{N \times n})$. Khi đó $u \in C^{1,\gamma}(\bar B_{1/2}; \mathbb{R}^N)$, và
$$ \lVert u \rVert_{C^{1,\gamma}(\bar B_{1/2})} \le C \big( \lVert u \rVert_{L^2(B_1)} + \sup |f| + \lVert F \rVert_{C^{0,\gamma}(\bar B_1)} \big) . $$ {#eq:esy-linear-schauder}

Các hằng số $C$ chỉ phụ thuộc vào $n$, $N$, $a_0$, $\Lambda$ và, trong phần 2, vào $\gamma$.
:::

*Kế hoạch.* Phần 1 dùng tỉ sai phân như trong Chương 4. Một tỉ sai phân của $u$ là nghiệm của một hệ cùng loại, và @lem:esy-caccioppoli chặn gradient của nó. Phần 2 đóng băng hệ số như trong chứng minh của @thm:esc-divergence. Ba bước của chứng minh đó chỉ dùng các bất đẳng thức so sánh, bổ đề lặp và định lý Campanato.

::: proof
*Phần 1.* Cố định một hướng $k$ và $0 < |h| < \frac{1}{16}$, và đặt $W = D_k^h u$ trên $B_{3/4}$. Với $\varphi \in H_0^1(B_{3/4}; \mathbb{R}^N)$, thác triển bằng $0$, lấy $D_k^{-h} \varphi$ làm hàm thử trong hệ. Phép lấy tổng từng phần chuyển tỉ sai phân sang thừa số kia, với dấu $-1$. Ngoài ra $D_k^h (A \nabla u) = A^h \nabla W + (D_k^h A) \nabla u$ với $A^h(x) = A(x + h e_k)$, và $D_k^{-h} \varphi(x) = \int_0^1 \partial_k \varphi(x - t h e_k) \, dt$. Vậy
$$ \int A^h \nabla W : \nabla \varphi \, dx = - \int \Big( (D_k^h A) \nabla u + f_h \otimes e_k \Big) : \nabla \varphi \, dx , \qquad f_h(x) = \int_0^1 f(x + t h e_k) \, dt . $$ {#eq:esy-quotient}
Biểu thức trong ngoặc có chuẩn trong $L^2(B_{3/4})$ không vượt quá $C ( \lVert \nabla u \rVert_{L^2(B_{7/8})} + \lVert f \rVert )$, vì $|D_k^h A| \le C\Lambda$. Ánh xạ $A^h$ thỏa mãn điều kiện Legendre-Hadamard với $a_0$, và có môđun liên tục $C \Lambda t$. Theo @lem:esy-caccioppoli (c) cho $W$, và theo phần 1 của @prop:edq-quotients,
$$ \lVert \nabla D_k^h u \rVert_{L^2(B_{1/2})} \le C \big( \lVert D_k^h u \rVert_{L^2(B_{3/4})} + \lVert \nabla u \rVert_{L^2(B_{7/8})} + \lVert f \rVert \big) \le C \big( \lVert \nabla u \rVert_{L^2(B_{7/8})} + \lVert f \rVert \big) . $$
Cũng bổ đề này, dùng cho $u$, chặn vế phải bởi $C ( \lVert u \rVert + \lVert f \rVert )$. Điều này đúng với mọi $h$ nhỏ. Theo phần 2 của @prop:edq-quotients, các đạo hàm $\partial_k \partial_i u$ tồn tại trong $L^2(B_{1/2})$ với cận này.

*Phần 2, chuẩn bị.* Gọi $K$ là biểu thức trong ngoặc ở vế phải của @eq:esy-linear-schauder. Theo @lem:esy-caccioppoli (c), $\int_{B_{7/8}} |\nabla u|^2 \, dx \le CK^2$. Cho $x_0 \in B_{3/4}$ và $0 < r \le R \le R_0 \le \frac18$. Mọi hình cầu đều có tâm $x_0$. Với $A_0 = A(x_0)$ ta có
$$ -\operatorname{div}(A_0 \nabla u) = f - \operatorname{div} F_1 , \qquad F_1 = F + (A_0 - A) \nabla u , $$
$$ J(F_1, B_R) + R^2 \int_{B_R} |f|^2 \, dx \le C K^2 R^{n + 2\gamma} + C R^{2\gamma} \int_{B_R} |\nabla u|^2 \, dx . $$ {#eq:esy-frozen-error}
*Bước 1.* Đặt $\varphi(r) = \int_{B_r} |\nabla u|^2 \, dx$. Theo @eq:esy-comparison-size và @eq:esy-frozen-error,
$$ \varphi(r) \le C \Big( \Big( \frac rR \Big)^n + R_0^{2\gamma} \Big) \varphi(R) + C K^2 R^{n + 2\gamma} . $$
Đặt $\delta = \frac\gamma4$. Với $R_0$ đủ nhỏ, @lem:esc-iteration áp dụng được với $a = n$ và $b = n - 2\delta$, và nó cho $\varphi(r) \le C K^2 r^{n - 2\delta}$ với $r \le R_0$. Từ đây trở đi $R_0$ cố định.

*Bước 2.* Đặt $\psi(r) = J(\nabla u, B_r)$. Theo @eq:esy-comparison, @eq:esy-frozen-error và Bước 1, ta có $\psi(r) \le C (\frac rR)^{n+2} \psi(R) + C K^2 R^{n + 2\gamma - 2\delta}$. Dùng @lem:esc-iteration với $a = n + 2$ và $b = n + 2\gamma - 2\delta$, ta được $\psi(r) \le C K^2 r^{n + 2(\gamma - \delta)}$ với mọi $x_0 \in B_{3/4}$. Áp dụng @thm:esc-campanato cho từng phần tử của $\nabla u$, ta được $\sup_{B_{3/4}} |\nabla u| \le CK$.

*Bước 3.* Cho $x_0 \in B_{1/2}$. Bây giờ $\varphi(R) \le C K^2 R^n$ với $R \le R_0$, và vế phải của @eq:esy-frozen-error không vượt quá $C K^2 R^{n + 2\gamma}$. Lặp lại Bước 2 với $\delta = 0$, ta được $\psi(r) \le C K^2 r^{n + 2\gamma}$. Theo @thm:esc-campanato, $|\nabla u(x) - \nabla u(y)| \le C K |x - y|^\gamma$ với $x, y \in B_{1/2}$ mà $|x - y| \le \frac12 R_0$. Với các khoảng cách lớn hơn, chỉ cần cận của $|\nabla u|$. Cận của $|u|$ được suy ra từ các cận của $\nabla u$ và của $\lVert u \rVert_{L^2(B_1)}$.
:::

Các ước lượng khác của Chương 4, 6 và 7 cũng được chuyển sang hệ theo cùng cách. Với $A$, $f$ và $F$ trơn, nghiệm cũng trơn, vì có thể dùng phần 1 cho các đạo hàm. Các ước lượng trong $L^p$ đúng với hệ số liên tục, vì chúng đến từ một toán tử tích phân có nhân là một ma trận.

::: check chk:esy-linear
1. Trong các trường hợp (a) và (b), chứng minh của @lem:esy-caccioppoli dùng việc $\zeta w$ có giá trị biên bằng $0$ ở đâu?
2. Kết quả nào của Chương 6 không còn đúng cho hệ, vì chứng minh của nó dùng nguyên lý cực đại?
3. Trong phần 2 của @lem:esy-decay, vì sao ta được trừ một ma trận hằng khỏi $F$?
4. Bước 1 mất bao nhiêu ở số mũ, và vì sao cuối cùng điều đó không quan trọng?
:::
