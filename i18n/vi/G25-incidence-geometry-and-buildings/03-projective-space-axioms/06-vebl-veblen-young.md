---
title: "Định lý của Veblen và Young"
source: content/G25-incidence-geometry-and-buildings/03-projective-space-axioms/06-vebl-veblen-young.md
source_hash: "f424a236"
translator: agent
reviewed_by: ""
---

Bây giờ ta có thể nói các tiên đề V1, V2 và V3 mô tả điều gì. Khi số chiều ít nhất là $3$, chúng mô tả các không gian $\mathbf{P}(V)$ và không gì khác. Đây là @thm:vebl-veblen-young ở cuối mục. Ta làm lại chứng minh của @thm:dsrg-coordinates, với một siêu phẳng ở vô cực thay cho đường thẳng ở vô cực. Mọi bước khó đã được làm xong trong các mặt phẳng.

Giả sử số chiều của $\mathcal{P}$ ít nhất là $3$. Ta chọn một siêu phẳng $H$ và một điểm $O$ không thuộc $H$. Với $C \in H$, cho $T_C = \Gamma(C, H)$, và cho $T$ là hợp của mọi $T_C$. Các phần tử của $T$ là các phép elation với trục $H$, cùng với phép đồng nhất. Kế hoạch:

1. $T$ là một nhóm abel, và với hai điểm bất kỳ ngoài $H$, $T$ chuyển điểm thứ nhất tới điểm thứ hai theo đúng một cách.
2. Các tự đồng cấu của $T$ biến mỗi $T_C$ vào chính nó tạo thành một vành chia $K$, và mỗi $T_C$ có số chiều $1$ trên $K$.
3. Điểm $\tau(O)$ trở thành vectơ $(\tau, 1)$, và điểm $C$ của $H$ trở thành không gian con $T_C$.
4. Các đường thẳng được biến thành các đường thẳng, vì điều này đúng trong mỗi mặt phẳng.

Luôn có một siêu phẳng và một điểm ngoài siêu phẳng đó. Lấy một cơ sở của $\mathcal{P}$ theo @thm:vebl-basis, chọn một điểm $O$ của cơ sở, và cho $H$ là không gian con sinh bởi các điểm còn lại. Khi đó $O \notin H$ và $\langle H, O \rangle = \mathcal{P}$. Một không gian con lớn hơn $H$ chứa một điểm $Q \notin H$, và theo phần 2 của @lem:vebl-join, $\langle H, Q \rangle = \langle H, O \rangle$.

::: lemma lem:vebl-translations (Các phép tịnh tiến của một không gian) {lean="none: this library has not stated it yet"}
Cho $\dim \mathcal{P} \ge 3$, với $H$, $O$, $T_C$ và $T$ như trên.

1. Với hai điểm bất kỳ $P$ và $P'$ không thuộc $H$, có đúng một $\tau \in T$ với $\tau(P) = P'$.
2. $T$ là một nhóm abel, và mỗi $\tau \ne 1$ trong $T$ thuộc đúng một trong các nhóm $T_C$.
3. Với một đường thẳng $k \subseteq H$, cho $T_k$ là hợp của các $T_C$ với $C \in k$, và cho $E = \langle O, k \rangle$. Khi đó $T_k$ là một nhóm con của $T$. Phép thu hẹp lên $E$ là một đẳng cấu từ $T_k$ tới nhóm các phép elation của mặt phẳng $E$ với trục $k$, cùng với phép đồng nhất. Nếu $C \ne G$ là các điểm của $k$, thì $T_k = T_C \oplus T_G$.
:::

::: proof
*Phần 1.* Nếu $P \ne P'$, cho $C = PP' \cap H$. Theo @thm:vebl-central, có một $\tau \in T_C$ thỏa $\tau(P) = P'$. Với $P = P'$, lấy $\tau = 1$. Bây giờ cho $\sigma \in T_G$ cũng thỏa $\sigma(P) = P'$. Nếu $P = P'$, thì theo @lem:vebl-determined, $\sigma = 1$. Nếu $P \ne P'$, thì đường thẳng $GP$ được $\sigma$ cố định, nên nó chứa $P'$, và $G = C$. Vậy theo cùng bổ đề đó, $\sigma = \tau$.

*Phần 2, các tích.* Cho $\tau \in T_C$ và $\sigma \in T_G$. Ta chỉ ra rằng $\rho = \sigma \tau$ thuộc $T$. Nếu $C = G$, điều này đúng vì $T_C$ là một nhóm. Cho $C \ne G$ và cho $P$ là một điểm không thuộc $H$. Mặt phẳng $E = \langle P, C, G \rangle$ cắt $H$ theo đường thẳng $CG$. Mặt phẳng này chứa các tâm của $\tau$ và $\sigma$, nên cả hai phép cộng tuyến đều biến $E$ lên $E$. Các thu hẹp của chúng là $1$ hoặc là các phép elation của $E$ với trục $CG$. Theo @thm:plax-elation-group, thu hẹp của $\rho$ cũng là $1$ hoặc là một phép elation như vậy. Theo phần 1, có một $\rho' \in T$ với $\rho'(P) = \rho(P)$. Nếu $\rho(P) \ne P$, thì tâm của $\rho'$ nằm trên đường thẳng $P \rho(P)$ của $E$ và thuộc $H$, nên nó nằm trên $CG$. Vậy $\rho'$ cũng biến $E$ lên $E$, và trên $E$, nó là một phép elation với trục $CG$ hoặc là $1$. Theo phần 1 của @lem:dsrg-translations, các phép elation của $E$ có cùng một trục được xác định bởi một ảnh. Vậy $\rho$ và $\rho'$ trùng nhau trên $E$.

Cho $\gamma = \rho'^{-1} \rho$. Phép cộng tuyến này cố định mỗi điểm của $H$ và mỗi điểm của $E$. Một đường thẳng qua $P$ cắt $H$, nên đường thẳng đó có hai điểm bất động và được cố định. Vậy $\gamma \in \Gamma(P, H)$. Mặt phẳng $E$ có một điểm không phải là $P$ và không thuộc $H$, và $\gamma$ cố định điểm này. Theo @lem:vebl-determined, $\gamma = 1$, và $\rho = \rho' \in T$. Nghịch đảo của một phần tử của $T_C$ thuộc $T_C$. Vậy $T$ là một nhóm.

*Phần 2, tính giao hoán.* Cho $\tau \in T_C$ và $\sigma \in T_G$. Lấy một điểm $P$ ngoài $H$ và một mặt phẳng $E$ chứa $P$, $C$ và $G$. Trên $E$, cả hai phép cộng tuyến đều là các phép elation với trục $E \cap H$ hoặc là $1$. Mặt phẳng $E$ là mặt phẳng Desargues, nên theo phần 2 của @lem:dsrg-translations, các thu hẹp này giao hoán. Vậy $\sigma \tau (P) = \tau \sigma (P)$. Cả hai tích đều thuộc $T$, nên theo phần 1, chúng bằng nhau. Nếu $\tau \ne 1$ thuộc $T_C$ và thuộc $T_G$, thì $\tau(P) \ne P$, và $C$ và $G$ đều là $P \tau(P) \cap H$.

*Phần 3.* Các phần tử của $T_k$ biến $E$ lên $E$, vì $E$ chứa các tâm của chúng. Một phần tử của $T_k$ được xác định bởi ảnh của $O$, nên phép thu hẹp là đơn ánh. Cho $\varepsilon$ là một phép elation của $E$ với trục $k$. Theo phần 1, có một $\tau \in T$ thỏa $\tau(O) = \varepsilon(O)$, và tâm của $\tau$ là $O \varepsilon(O) \cap H$, điểm này nằm trên $k$. Vậy $\tau \in T_k$, và trên $E$, $\tau$ trùng với $\varepsilon$, vì cả hai có cùng ảnh của $O$. Vậy phép thu hẹp là một song ánh lên nhóm các phép elation này. Nếu $\tau, \sigma \in T_k$ và $\sigma \tau \ne 1$, thì tâm của $\sigma \tau$ nằm trên đường thẳng $O \sigma \tau(O)$ của $E$, nên nó nằm trên $k$. Vậy $T_k$ là một nhóm con. Mệnh đề cuối là phần 3 của @lem:dsrg-translations cho mặt phẳng $E$.
:::

Từ đây trở đi, ta viết $T$ theo lối cộng. Cho $K$ là tập mọi tự đồng cấu $\kappa$ của $T$ sao cho $\kappa(T_C) \subseteq T_C$ với mọi $C \in H$. Với một mặt phẳng, đây là hạt nhân của @def:dsrg-kernel.

::: lemma lem:vebl-kernel (Hạt nhân của một không gian) {lean="none: this library has not stated it yet"}
$K$ là một vành chia, và mỗi $T_C$ là một không gian vectơ có số chiều $1$ trên $K$.
:::

::: proof
Tổng và tích của các phần tử của $K$ thuộc $K$, nên $K$ là một vành với $1 \ne 0$. Cho $\kappa \in K$ với $\kappa \ne 0$. Với một đường thẳng $k \subseteq H$, ánh xạ $\kappa$ biến $T_k = T_C \oplus T_G$ vào chính nó. Theo phần 3 của @lem:vebl-translations, thu hẹp $\kappa_k$ của $\kappa$ lên $T_k$ là một phần tử của hạt nhân của mặt phẳng $\langle O, k \rangle$. Theo @lem:dsrg-kernel, hạt nhân này là một vành chia. Vậy $\kappa_k$ là $0$, hoặc $\kappa_k$ là song ánh và biến mỗi $T_C$ với $C \in k$ lên $T_C$.

Giả sử rằng $\kappa_k = 0$ với một đường thẳng $k$. Cho $C \in k$, và cho $G$ là một điểm bất kỳ của $H$ không nằm trên $k$. Trên đường thẳng $CG$, ánh xạ $\kappa$ bằng $0$ trên $T_C$, và $T_C \ne 0$, nên $\kappa$ bằng $0$ trên $T_{CG}$. Vậy $\kappa$ bằng $0$ trên mỗi $T_G$, và $\kappa = 0$. Đây là một mâu thuẫn. Vậy mọi $\kappa_k$ đều là song ánh. Mỗi điểm của $H$ nằm trên một đường thẳng của $H$, nên $\kappa$ biến mỗi $T_C$ lên chính nó và là đơn ánh trên mỗi $T_C$. Vậy $\kappa$ là song ánh, và $\kappa^{-1} \in K$. Vậy $K$ là một vành chia.

Cho $\tau, \tau' \in T_C$ khác $0$. Các điểm $P = \tau(O)$ và $P' = \tau'(O)$ nằm trên đường thẳng $OC$. Chúng không phải là $O$ và không thuộc $H$. Theo @thm:vebl-central, có một $\delta \in \Gamma(O, H)$, là một phép vị tự xạ ảnh hoặc phép đồng nhất, với $\delta(P) = P'$. Với $\sigma \in T_G$, phép cộng tuyến $\delta \sigma \delta^{-1}$ thuộc $\Gamma(\delta(G), \delta(H)) = T_G$. Vậy $\sigma \mapsto \delta \sigma \delta^{-1}$ là một phần tử $\kappa_\delta$ của $K$. Như trong @eq:dsrg-conjugate, $\delta \tau \delta^{-1}(O) = \delta(P) = P' = \tau'(O)$, nên $\kappa_\delta(\tau) = \tau'$. Vậy $T_C$ có số chiều $1$ trên $K$.
:::

::: theorem thm:vebl-veblen-young (Veblen và Young) {lean="none: this library has not stated it yet"}
Cho $\mathcal{P}$ là một không gian xạ ảnh tổng hợp có số chiều ít nhất là $3$, hữu hạn hay vô hạn, hoặc là một mặt phẳng Desargues.

1. $\mathcal{P}$ đẳng cấu với $\mathbf{P}(V)$ với một không gian vectơ phải $V$ trên một vành chia $D$.
2. Vành chia $D$ là duy nhất sai khác một đẳng cấu.
3. Nếu $\mathcal{P}$ có số chiều hữu hạn $d$, thì $\dim V = d + 1$, và $\mathcal{P}$ đẳng cấu với $\mathbf{P}^d(D)$.
:::

Đây là **định lý Veblen-Young**. Một đẳng cấu là một song ánh trên các điểm biến các đường thẳng lên các đường thẳng, theo cả hai chiều.

::: proof
Với một mặt phẳng Desargues, định lý là @thm:dsrg-coordinates. Giả sử số chiều ít nhất là $3$, và lấy $H$, $O$, $T$ và $K$ như trên.

*Phần 1, các điểm.* Cho $D = K^{\mathrm{op}}$. Như trong @thm:dsrg-coordinates, ta xem $T$ là một không gian vectơ phải trên $D$, và ta đặt $V = T \oplus D$. Với một điểm $\tau(O)$ ngoài $H$, cho $f(\tau(O))$ là không gian con sinh bởi $(\tau, 1)$. Với $C \in H$, cho $f(C) = T_C \oplus 0$. Mỗi không gian con có số chiều $1$ của $V$ là $f(P)$ với đúng một điểm $P$. Nếu không gian con đó không nằm trong $T \oplus 0$, thì nó chứa đúng một vectơ $(\tau, 1)$, và các điểm ngoài $H$ tương ứng với các phần tử $\tau$ của $T$. Nếu không gian con đó được sinh bởi $(\tau, 0)$ với $\tau \ne 0$, thì nó là $T_C \oplus 0$ với tâm $C$ của $\tau$, vì $T_C$ có số chiều $1$.

*Phần 1, các đường thẳng.* Cho $k$ là một đường thẳng không nằm trong $H$, cho $C$ là điểm của $k$ trong $H$, và cho $\tau(O)$ là một điểm khác của $k$. Các điểm của $k$ ngoài $H$ là các điểm $(\tau + \rho)(O)$ với $\rho \in T_C$. Ảnh của chúng là các không gian con sinh bởi các vectơ $(\tau + \rho, 1)$. Cùng với $f(C)$, đây là mọi điểm của đường thẳng ứng với không gian con sinh bởi $T_C \oplus 0$ và $(\tau, 1)$. Bây giờ cho $k$ là một đường thẳng trong $H$, và cho $C \ne G$ là hai điểm của nó. Theo @lem:vebl-translations, hợp của các $T_M$ với $M \in k$ là $T_k = T_C \oplus T_G$, một không gian con có số chiều $2$. Vậy $f(k)$ là đường thẳng ứng với $T_k \oplus 0$.

Mỗi đường thẳng của $\mathbf{P}(V)$ đều nhận được theo cách này. Cho $V'$ là một không gian con có số chiều $2$ của $V$. Nếu $V' \subseteq T \oplus 0$, thì $V'$ chứa hai không gian khác nhau $T_C \oplus 0$ và $T_G \oplus 0$, và $V'$ là $T_k \oplus 0$ với $k = CG$. Nếu không, thì $V' \cap (T \oplus 0)$ có số chiều $1$, nên nó là một $T_C \oplus 0$ nào đó, và $V'$ chứa một vectơ $(\tau, 1)$. Khi đó $V'$ ứng với đường thẳng qua $C$ và $\tau(O)$. Vậy $f$ là một đẳng cấu từ $\mathcal{P}$ tới $\mathbf{P}(V)$.

*Phần 3.* Một đẳng cấu biến các cơ sở thành các cơ sở. Vậy theo @prop:vebl-linear-dimension, $d = \dim V - 1$, và một cơ sở của $V$ cho một đẳng cấu tới $\mathbf{P}^d(D)$.

*Phần 2.* Cho $\mathbf{P}(V)$ và $\mathbf{P}(V')$ đẳng cấu, với $V$ trên $D$ và $V'$ trên $D'$. Đẳng cấu biến một mặt phẳng của $\mathbf{P}(V)$ lên một mặt phẳng của $\mathbf{P}(V')$. Vậy $\mathbf{P}^2(D)$ và $\mathbf{P}^2(D')$ đẳng cấu. Theo phần 3 của @thm:dsrg-coordinates, $D$ và $D'$ đẳng cấu.
:::

Số chiều đã đi đâu? Số chiều ẩn trong bước đầu tiên. Các mặt phẳng có mọi hình Desargues thì có mọi phép cộng tuyến có tâm, và không gian làm cho các hình khép kín. Sau đó, phần còn lại của chứng minh không cần biết $H$ là một đường thẳng hay là một siêu phẳng có số chiều vô hạn.

::: corollary cor:vebl-finite (Các không gian hữu hạn) {lean="none: this library has not stated it yet"}
Cho $\mathcal{P}$ là một không gian xạ ảnh tổng hợp hữu hạn có số chiều $d \ge 3$. Khi đó $\mathcal{P}$ đẳng cấu với $\mathbf{P}^d(\mathbb{F}_q)$ với một lũy thừa nguyên tố $q$. Mỗi đường thẳng có $q + 1$ điểm, và $\mathcal{P}$ có $(q^{d + 1} - 1) / (q - 1)$ điểm.
:::

::: proof
Theo @thm:vebl-veblen-young, $\mathcal{P}$ đẳng cấu với $\mathbf{P}^d(D)$. Một đường thẳng có $|D| + 1$ điểm, nên $D$ hữu hạn. Theo @thm:csa-little-wedderburn, $D$ là một trường. Trường này là một không gian vectơ trên trường con nguyên tố $\mathbb{F}_p$, với $p$ là đặc số của $D$, nên nó có $q = p^e$ phần tử, và theo @thm:ffld-uniqueness, $D \cong \mathbb{F}_q$. Không gian $\mathbb{F}_q^{d + 1}$ có $q^{d + 1} - 1$ vectơ khác không, và mỗi điểm chứa $q - 1$ vectơ trong số đó. Điều này cho số điểm.
:::

Vậy không có không gian nào có số chiều ít nhất là $3$ mà mỗi đường thẳng có bảy điểm, vì $6$ không phải là một lũy thừa nguyên tố. Với các mặt phẳng, việc xác định số điểm trên một đường thẳng có thể bằng bao nhiêu khó hơn nhiều, và Chương 5 bàn về câu hỏi này.

::: example ex:vebl-polynomials (Một không gian có số chiều vô hạn)
Cho $V$ là không gian của mọi đa thức thực một biến. Các điểm của $\mathbf{P}(V)$ là các đa thức $\ne 0$, sai khác một thừa số. Các điểm của đường thẳng qua $[1]$ và $[x]$ được cho bởi các hằng số và các đa thức bậc $1$. Không gian này không có cơ sở hữu hạn nào. Các điểm $[1], [x], [x^2], \dots$ là một cơ sở. Các đa thức với $p(0) = 0$ cho một siêu phẳng, và định lý tìm lại $\mathbb{R}$ từ các điểm và các đường thẳng.
:::

::: pitfall pit:vebl-line (Một đường thẳng không biết gì)
Định lý không nói gì về các không gian có số chiều $1$. Một đường thẳng là một tập điểm không có thêm cấu trúc nào. Một tập $7$ điểm thỏa V1, V2 và V3 khi được xem là một đường thẳng, dù không có $\mathbf{P}^1(D)$ nào có $7$ điểm. Một đường thẳng chỉ nhận được các số của nó từ mặt phẳng hoặc không gian bao quanh nó.
:::

::: check chk:vebl-veblen-young
1. Với $\mathcal{P} = \mathbf{P}^3(\mathbb{F}_3)$, $T$, $T_C$, $T_k$ và $K$ có bao nhiêu phần tử?
2. Trong chứng minh của phần 2 của @lem:vebl-translations, vì sao biết rằng $\rho$ cố định mỗi điểm của $H$ là chưa đủ?
3. Có một không gian xạ ảnh tổng hợp có số chiều $3$ trong đó mọi đường thẳng có $11$ điểm không? Còn $10$ điểm thì sao?
:::
