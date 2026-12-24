---
title: Định lý cơ bản
source: content/A5-galois-theory/06-galois-fundamental-theorem/04-ftgt-fundamental.md
source_hash: "168b1dde"
translator: agent
reviewed_by: ""
---

Mọi thành phần nay đã sẵn sàng. Với một mở rộng Galois $L/K$ có nhóm $G$, hai ánh xạ của @sec:ftgt-fixed giữa các nhóm con của $G$ và các trường trung gian của $L/K$ là ngược của nhau. Cặp ánh xạ này là **tương ứng Galois**.

## Phát biểu

Trước hết ta ghi lại cách phép liên hợp trong $G$ di chuyển các trường, một bổ đề hữu ích tự thân nó.

::: proposition prop:ftgt-conjugate-fields (Các trường liên hợp và các nhóm con liên hợp)
Cho $L/K$ là Galois với nhóm $G$, cho $E$ là một trường trung gian, $H$ là một nhóm con của $G$, và $\sigma \in G$. Khi đó
$$ \operatorname{Gal}(L/\sigma(E)) = \sigma\operatorname{Gal}(L/E)\sigma^{-1}, \qquad L^{\sigma H\sigma^{-1}} = \sigma(L^H) . $$
:::

::: proof
Cho $\tau \in G$. Khi đó $\tau$ giữ cố định mọi $\sigma(a)$ với $a \in E$ đúng khi $\sigma^{-1}\tau\sigma$ giữ cố định mọi $a \in E$, tức là khi $\sigma^{-1}\tau\sigma \in \operatorname{Gal}(L/E)$, tức là khi $\tau \in \sigma\operatorname{Gal}(L/E)\sigma^{-1}$. Với phương trình thứ hai, $\sigma h\sigma^{-1}$ giữ cố định $b \in L$ đúng khi $h$ giữ cố định $\sigma^{-1}(b)$. Vậy $b$ được mọi phần tử của $\sigma H\sigma^{-1}$ giữ cố định đúng khi $\sigma^{-1}(b) \in L^H$, tức là khi $b \in \sigma(L^H)$.
:::

::: lean prop:ftgt-conjugate-fields
:::

Vậy các nhóm con liên hợp với $\operatorname{Gal}(L/E)$ (A3, @def:hom-conjugation) ứng với các trường $\sigma(E)$, các trường liên hợp của $E$. Đây là định lý.

::: theorem thm:ftgt-fundamental (Định lý cơ bản của lý thuyết Galois)
Cho $L/K$ là một mở rộng Galois hữu hạn với nhóm $G = \operatorname{Gal}(L/K)$.

1. Các ánh xạ $H \mapsto L^H$ và $E \mapsto \operatorname{Gal}(L/E)$ là các song ánh ngược của nhau giữa các nhóm con $H$ của $G$ và các trường trung gian $E$ của $L/K$. Chúng đảo ngược quan hệ bao hàm.
2. Với mỗi trường trung gian $E$, $[L : E] = \lvert\operatorname{Gal}(L/E)\rvert$ và $[E : K] = [G : \operatorname{Gal}(L/E)]$.
3. $E/K$ là Galois đúng khi $\operatorname{Gal}(L/E)$ là một nhóm con chuẩn tắc của $G$. Khi đó phép thu hẹp $\sigma \mapsto \sigma|_E$ là một toàn cấu $G \to \operatorname{Gal}(E/K)$ với hạt nhân $\operatorname{Gal}(L/E)$, nên
$$ \operatorname{Gal}(E/K) \cong G/\operatorname{Gal}(L/E) . $$
:::

::: proof
1. Cho $E$ là một trường trung gian. Theo @prop:ftgt-galois-over-intermediate, $L/E$ là Galois, nên điều kiện (d) của @thm:ftgt-galois-equiv cho $L/E$ cho $L^{\operatorname{Gal}(L/E)} = E$. Cho $H$ là một nhóm con của $G$. Nó hữu hạn, và phần 2 của @thm:ftgt-artin cho $\operatorname{Gal}(L/L^H) = H$. Vậy hai ánh xạ là ngược của nhau. Ta đã thấy ở @sec:ftgt-fixed rằng cả hai đảo ngược quan hệ bao hàm.

2. Vì $L/E$ là Galois, điều kiện (c) cho $\lvert\operatorname{Gal}(L/E)\rvert = [L : E]$. Theo công thức tháp và định lý Lagrange (A3, @thm:cos-lagrange),
$$ [E : K] = \frac{[L : K]}{[L : E]} = \frac{\lvert G\rvert}{\lvert\operatorname{Gal}(L/E)\rvert} = [G : \operatorname{Gal}(L/E)] . $$

3. Đặt $H = \operatorname{Gal}(L/E)$. Trước hết giả sử $E/K$ là Galois, và cho $\sigma \in G$. Với $a \in E$, $\sigma(a)$ là một nghiệm của $m_a$, và mọi nghiệm của nó nằm trong $E$ vì $E/K$ chuẩn tắc. Vậy $\sigma(E) \subseteq E$, và vì cả hai có cùng bậc trên $K$, $\sigma(E) = E$. Theo @prop:ftgt-conjugate-fields, $\sigma H\sigma^{-1} = \operatorname{Gal}(L/\sigma(E)) = H$. Vậy $H$ chuẩn tắc.

Ngược lại, giả sử $H$ chuẩn tắc, và cho $\sigma \in G$. Theo @prop:ftgt-conjugate-fields, $\sigma(E) = \sigma(L^H) = L^{\sigma H\sigma^{-1}} = L^H = E$. Cho $a \in E$. Theo @prop:ftgt-orbit-minpoly, $m_a$ là tích của các $x - \sigma(a)$ trên các $\sigma(a)$ phân biệt, và chúng đều nằm trong $E$. Vậy $m_a$ phân rã trên $E$ với các nghiệm phân biệt. Do đó $E/K$ chuẩn tắc và tách được.

Trong cả hai trường hợp, $\sigma(E) = E$ với mọi $\sigma \in G$, nên thu hẹp $\sigma|_E$ nằm trong $\operatorname{Gal}(E/K)$. Phép thu hẹp bảo toàn phép hợp thành, nên nó là một đồng cấu $G \to \operatorname{Gal}(E/K)$. Hạt nhân của nó là tập các $\sigma$ giữ cố định $E$, tức là $H$. Theo định lý đẳng cấu thứ nhất (A3, @thm:hom-first-isomorphism), ảnh có cấp $\lvert G\rvert/\lvert H\rvert = [E : K]$. Vì $E/K$ là Galois, cũng có $\lvert\operatorname{Gal}(E/K)\rvert = [E : K]$, nên phép thu hẹp là toàn ánh, và $\operatorname{Gal}(E/K) \cong G/H$.
:::

::: lean thm:ftgt-fundamental
:::

Định lý biến dàn các trường trung gian thành [[subgroup-lattice|dàn các nhóm con]] của $G$ (A3, @def:cos-subgroup-lattice), lộn ngược. Nhóm tầm thường đi tới $L$ và $G$ đi tới $K$. Một trường bậc $d$ trên $K$ đi tới một nhóm con chỉ số $d$. Một bước bậc $d$ trong một dây chuyền các trường trở thành một bước chỉ số $d$ trong dây chuyền các nhóm con.

## Nhóm thương

Phần 3 rõ nhất trong một ví dụ. Lấy $L = \mathbb{Q}(\theta, \omega)$ với $\theta = \sqrt[3]{2}$, $G = S_3$, và $E = \mathbb{Q}(\omega)$. Tự đẳng cấu $\rho$ giữ cố định $\omega$, nên $\operatorname{Gal}(L/E) = \langle\rho\rangle = A_3$, nhóm thay phiên gồm các hoán vị chẵn. Nó có chỉ số 2, nên nó chuẩn tắc, và $E/\mathbb{Q}$ là Galois, như trường phân rã của $x^2 + x + 1$. Thu hẹp về $E$ gửi ba phần tử của $A_3$ tới ánh xạ đồng nhất và ba phép phản xạ $\kappa, \rho\kappa, \rho^2\kappa$ tới phép liên hợp phức trên $\mathbb{Q}(\omega)$ (@fig:ftgt-quotient).

::: figure fig:ftgt-quotient {fig=a5-ftgt-quotient width=0.8}
Phép thu hẹp từ $S_3 = \operatorname{Gal}(\mathbb{Q}(\theta, \omega)/\mathbb{Q})$ về $\mathbb{Q}(\omega)$. Lớp kề $A_3 = \{1, \rho, \rho^2\}$ giữ cố định $\omega$ và đi tới ánh xạ đồng nhất; lớp kề $\kappa A_3$ gửi $\omega$ tới $\omega^2$ và đi tới phép liên hợp phức. Hạt nhân là $A_3 = \operatorname{Gal}(L/\mathbb{Q}(\omega))$.
:::

Bây giờ lấy $E = \mathbb{Q}(\theta)$, với $\operatorname{Gal}(L/E) = \langle\kappa\rangle$ theo @ex:ftgt-fixed-kappa. Nhóm con này không chuẩn tắc: $\rho\kappa\rho^{-1} = \rho^2\kappa$. Vậy $\mathbb{Q}(\theta)/\mathbb{Q}$ không là Galois, như ta đã biết. @prop:ftgt-conjugate-fields nói nhiều hơn. Nhóm con liên hợp $\langle\rho^2\kappa\rangle$ ứng với trường $\rho(\mathbb{Q}(\theta)) = \mathbb{Q}(\omega\theta)$. Ba nhóm con cấp 2 liên hợp với nhau, và ba trường bậc ba $\mathbb{Q}(\theta)$, $\mathbb{Q}(\omega\theta)$ và $\mathbb{Q}(\omega^2\theta)$ cũng vậy. Chúng là các trường phân biệt đẳng cấu với nhau trên $\mathbb{Q}$, mỗi trường sinh bởi một nghiệm của $x^3 - 2$.

::: example ex:ftgt-abelian (Các nhóm abel)
Nếu $G$ là abel thì mọi nhóm con là chuẩn tắc. Vậy mọi trường trung gian của $L/K$ là Galois trên $K$, và nhóm của nó là một nhóm thương của $G$. Điều này áp dụng cho $\mathbb{Q}(\sqrt 2, \sqrt 3)$ với $G = V_4$, cho các trường hữu hạn với $G$ cyclic, và cho $\mathbb{Q}(\zeta_7)$ với $G \cong (\mathbb{Z}/7)^\times$. Chẳng hạn $\operatorname{Gal}(\mathbb{Q}(\sqrt{-7})/\mathbb{Q}) \cong (\mathbb{Z}/7)^\times/\{1, 2, 4\}$, có cấp 2.
:::

## Giao và hợp

Tương ứng đảo ngược quan hệ bao hàm, nên nó hoán đổi hai phép toán của một dàn. Với các trường trung gian $E_1, E_2$, trường lớn nhất nằm trong cả hai là $E_1 \cap E_2$, và trường nhỏ nhất chứa cả hai là trường hợp thành $E_1E_2$ (@def:fext-compositum). Với các nhóm con, các phép toán là $H_1 \cap H_2$ và $\langle H_1, H_2\rangle$, nhóm con sinh bởi cả hai. Với $H_i = \operatorname{Gal}(L/E_i)$,
$$ \operatorname{Gal}(L/E_1E_2) = H_1 \cap H_2, \qquad \operatorname{Gal}(L/E_1 \cap E_2) = \langle H_1, H_2\rangle . $$
Với đẳng thức thứ nhất, một tự đẳng cấu giữ cố định $E_1E_2$ đúng khi nó giữ cố định $E_1$ và $E_2$, vì $E_1E_2$ được sinh bởi hai trường đó. Với đẳng thức thứ hai, $E_1 \cap E_2$ là trường lớn nhất chứa trong cả hai. Theo phần 1, nó ứng với nhóm con nhỏ nhất chứa cả hai $H_i$.

Chẳng hạn, trong $\mathbb{Q}(\theta, \omega)$ các trường $\mathbb{Q}(\theta)$ và $\mathbb{Q}(\omega)$ có các nhóm $\langle\kappa\rangle$ và $\langle\rho\rangle$. Hai nhóm này giao nhau tại $\{1\}$ và sinh ra $S_3$, nên $\mathbb{Q}(\theta)\mathbb{Q}(\omega) = L$ và $\mathbb{Q}(\theta) \cap \mathbb{Q}(\omega) = \mathbb{Q}$.

::: pitfall pit:ftgt-needs-galois (Tương ứng cần một mở rộng Galois)
Với một mở rộng không Galois, hai ánh xạ không phải là các song ánh ngược của nhau. $\mathbb{Q}(\sqrt[3]{2})/\mathbb{Q}$ có hai trường trung gian, $\mathbb{Q}$ và $\mathbb{Q}(\sqrt[3]{2})$, nhưng nhóm của nó là tầm thường, với một nhóm con. Cách chữa là chuyển sang bao đóng chuẩn tắc, ở đây là $\mathbb{Q}(\sqrt[3]{2}, \omega)$. Khi đó các trường của $\mathbb{Q}(\sqrt[3]{2})$ là các trường nằm trong nó, và chúng ứng với các nhóm con chứa $\langle\kappa\rangle$.
:::

::: check chk:ftgt-fundamental
1. Một mở rộng Galois có nhóm $S_3$. Nó có bao nhiêu trường trung gian, và bao nhiêu trường trong số đó là Galois trên trường cơ sở?
2. Cho $L/K$ là Galois bậc 12, và $E$ là một trường trung gian bậc 3 trên $K$. $\lvert\operatorname{Gal}(L/E)\rvert$ bằng bao nhiêu?
3. Trong $\mathbb{Q}(\sqrt 2, \sqrt 3)$, tính $\mathbb{Q}(\sqrt 2) \cap \mathbb{Q}(\sqrt 6)$ và $\mathbb{Q}(\sqrt 2)\mathbb{Q}(\sqrt 6)$ từ các nhóm con.
:::
