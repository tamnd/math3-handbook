---
title: "Bình phương của toán tử kỳ dị"
source: content/N24-integral-equations/06-cauchy-plemelj/05-plem-involution.md
source_hash: "d4f90a77"
translator: agent
reviewed_by: ""
---

## Các hàm chỉnh hình ở một phía

Những hàm nào trên $\Gamma$ là giá trị biên của một hàm chỉnh hình? Các công thức bước nhảy cho câu trả lời đầy đủ. Để chứng minh, ta cần biết rằng hai hàm chỉnh hình ghép với nhau một cách liên tục dọc theo $\Gamma$ thì tạo thành một hàm chỉnh hình.

::: lemma lem:plem-glue (Dán dọc theo một đường cong) {lean="none: thư viện không có định lý nói rằng một đường cong lớp C1 bỏ được đối với các hàm liên tục"}
Cho $U \subseteq \mathbb{C}$ là một tập mở, và $L \subseteq U$ là một tập đóng trong $U$. Giả sử mỗi điểm của $L$ có một lân cận mà trong đó, sau một phép quay, $L$ nằm trong đồ thị của một hàm thực khả vi liên tục. Nếu $f$ liên tục trên $U$ và chỉnh hình trên $U \setminus L$, thì $f$ chỉnh hình trên $U$.
:::

::: proof
Cho $p \in L$. Sau một phép quay, có một hình tròn đóng $B \subseteq U$ tâm $p$ mà trong đó $L$ nằm trong đồ thị $y = g(x)$, với $|g'| \le G$. Gọi $\omega(r)$ là giá trị lớn nhất của $|f(z) - f(w)|$ với $z, w \in B$ và $|z - w| \le r$. Vì $f$ liên tục đều trên $B$, ta có $\omega(r) \to 0$ khi $r \to 0$.

Cho $T \subseteq B$ là một tam giác đóng. Ta cắt $T$ bằng các đường thẳng đứng thành $n$ dải có cùng độ rộng $\delta$. Trong dải có mút trái $x_j$, đồ thị nằm giữa các độ cao $g(x_j) - G\delta$ và $g(x_j) + G\delta$. Ta cắt phần của $T$ trong dải này dọc theo các đường nằm ngang ở các độ cao $g(x_j) \pm (G + 1)\delta$. Mảnh trên và mảnh dưới là các đa giác lồi không gặp $L$. Vậy $f$ chỉnh hình trên một tập mở lồi chứa mỗi mảnh này, và theo @thm:cint-cauchy-disc, tích phân của $f$ dọc theo biên của mảnh đó bằng 0.

Mảnh giữa $Q$ là một đa giác có nhiều nhất 7 cạnh, nằm trong một hình chữ nhật có các cạnh $\delta$ và $2(G + 1)\delta$. Vậy chu vi của $Q$ không vượt quá $B_1 \delta$, với một số $B_1$ chỉ phụ thuộc vào $G$. Với một điểm $q \in Q$, ta có $\oint_{\partial Q} f(z) \, dz = \oint_{\partial Q} (f(z) - f(q)) \, dz$, và tích phân này có môđun không vượt quá $B_1 \delta \, \omega(B_1 \delta)$.

Tích phân của $f$ dọc theo biên của $T$ là tổng các tích phân dọc theo biên của mọi mảnh, vì mỗi cạnh ở bên trong xuất hiện hai lần với hai hướng ngược nhau. Vậy môđun của tích phân này không vượt quá $n B_1 \delta \, \omega(B_1 \delta)$. Ở đây $n\delta$ là độ rộng của $T$ và không phụ thuộc vào $n$. Khi $n \to \infty$, ta được $\oint_{\partial T} f(z) \, dz = 0$. Theo @thm:cif-morera, $f$ chỉnh hình ở phần trong của $B$.
:::

Đường cong $\Gamma$ thỏa mãn điều kiện đặt cho $L$. Nếu ta quay mặt phẳng sao cho $\gamma'(s) > 0$, thì theo @lem:plem-chord-arc, các điểm của $\Gamma$ ở gần $\gamma(s)$ có tham số gần $s$, và ở đó $\operatorname{Re} \gamma' > 0$.

::: theorem thm:plem-boundary-values (Giá trị biên của các hàm chỉnh hình) {lean="none: mới; thư viện không có giá trị biên của tích phân Cauchy"}
Cho $0 < \alpha < 1$ và $\varphi \in C^\alpha(\Gamma)$.

1. Đẳng thức $S\varphi = \varphi$ đúng khi và chỉ khi $\varphi$ là hạn chế trên $\Gamma$ của một hàm liên tục trên $D \cup \Gamma$ và chỉnh hình trong $D$. Hàm này là $C\varphi$ trong $D$, và khi đó $C\varphi = 0$ ở miền ngoài.
2. Đẳng thức $S\varphi = -\varphi$ đúng khi và chỉ khi $\varphi$ là hạn chế trên $\Gamma$ của một hàm liên tục trên hợp của miền ngoài và $\Gamma$, chỉnh hình ở miền ngoài, và có giới hạn 0 tại $\infty$. Hàm này là $-C\varphi$ ở miền ngoài, và khi đó $C\varphi = 0$ trong $D$.
3. Ta có $S^2 = I$ trên $C^\alpha(\Gamma)$.
4. Có đúng một cặp hàm $\Phi^+$, $\Phi^-$ như trong các phần 1 và 2 sao cho $\varphi = \Phi^+ - \Phi^-$ trên $\Gamma$. Đó là các giá trị của $C\varphi$ ở hai phía.
:::

::: proof
*Tính duy nhất.* Cho $F$ liên tục trên $D \cup \Gamma$ và chỉnh hình trong $D$, và cho $G$ liên tục trên hợp của miền ngoài và $\Gamma$, chỉnh hình ở miền ngoài, với giới hạn 0 tại $\infty$. Nếu $F = G$ trên $\Gamma$, thì $F = 0$ và $G = 0$. Thật vậy, hai hàm này ghép lại thành một hàm liên tục trên mặt phẳng và chỉnh hình ở ngoài $\Gamma$. Theo @lem:plem-glue, hàm ghép này chỉnh hình ở mọi nơi. Hàm này bị chặn, nên là hằng số theo @thm:cif-liouville, và hằng số đó là giới hạn 0 tại $\infty$.

Điều này chứng minh tính duy nhất trong phần 4, vì hiệu của hai cặp là một cặp gồm hai hàm bằng nhau trên $\Gamma$. Sự tồn tại là nội dung của @thm:plem-sokhotski-plemelj. Từ đây trở đi, đặt $\Phi = C\varphi$.

*Phần 1.* Cho $F$ là một hàm có các tính chất trong phần 1, và $F = \varphi$ trên $\Gamma$. Khi đó $F$ và 0 tạo thành một cặp có hiệu là $\varphi$. Cặp $\Phi^+$ và $\Phi^-$ cũng vậy. Do tính duy nhất, $\Phi = F$ trong $D$, và $\Phi = 0$ ở miền ngoài. Vậy $\Phi^- = 0$, và theo @eq:plem-jump, điều này có nghĩa là $S\varphi = \varphi$. Ngược lại, nếu $S\varphi = \varphi$, thì $\Phi^- = 0$ và $\Phi^+ = \varphi$. Vậy $C\varphi$ trong $D$ là hàm cần tìm, và nửa đầu của chứng minh cho $C\varphi = 0$ ở miền ngoài.

*Phần 2.* Tương tự, cặp 0 và $-F$ có hiệu là $\varphi$ nếu $F = \varphi$ trên $\Gamma$. Vậy $\Phi = 0$ trong $D$, tức là $S\varphi = -\varphi$, và $F = -\Phi$ ở miền ngoài. Ngược lại, từ $S\varphi = -\varphi$ suy ra $\Phi^+ = 0$ và $-\Phi^- = \varphi$.

*Phần 3.* Theo @thm:plem-privalov, $\Phi^+$ và $\Phi^-$ thuộc $C^\alpha(\Gamma)$. Đó là các giá trị biên như trong các phần 1 và 2, nên $S\Phi^+ = \Phi^+$ và $S\Phi^- = -\Phi^-$. Ta áp dụng $S$ cho đẳng thức $S\varphi = \Phi^+ + \Phi^-$:
$$ S^2 \varphi = S\Phi^+ + S\Phi^- = \Phi^+ - \Phi^- = \varphi . $$
:::

Các toán tử
$$ P_+ = \tfrac12 (I + S) , \qquad P_- = \tfrac12 (I - S) $$ {#eq:plem-projections}
thỏa mãn $P_+ + P_- = I$, và từ $S^2 = I$ suy ra $P_+^2 = P_+$, $P_-^2 = P_-$ và $P_+ P_- = 0$. Đó là các phép chiếu. Với ký hiệu này, $\Phi^+ = P_+ \varphi$ và $\Phi^- = -P_- \varphi$ (@fig:plem-split). Hãy chú ý dấu trong công thức thứ hai.

::: figure fig:plem-split {fig=n24-plem-split width=0.95}
Một mật độ thực $\varphi$ trên đường tròn đơn vị và hai phần $\Phi^+$ và $-\Phi^-$ của nó, theo góc $s$. Bên trái: các phần thực. Tổng của chúng là $\varphi$. Bên phải: các phần ảo. Tổng của chúng là 0. Hàm $\Phi^+$ mở rộng được vào miền trong, và $\Phi^-$ mở rộng được ra miền ngoài.
:::

::: example ex:plem-one-over (Mật độ có hai cực điểm)
Cho $a \in D$, cho $b$ thuộc miền ngoài, và $\varphi(\tau) = \frac{1}{(\tau - a)(\tau - b)}$. Phân tích thành phân thức đơn giản, ta được
$$ \varphi(\tau) = \frac{1}{a - b} \left( \frac{1}{\tau - a} - \frac{1}{\tau - b} \right) . $$
Phân thức thứ nhất chỉnh hình ở miền ngoài với giá trị 0 tại $\infty$, còn phân thức thứ hai chỉnh hình trong $D$. Vậy $S\varphi(t) = -\frac{1}{a - b} \big( \frac{1}{t - a} + \frac{1}{t - b} \big)$, và ta không cần tính tích phân nào.
:::

::: pitfall pit:plem-infinity (Giá trị tại vô cực)
Hằng số 1 là giá trị biên của một hàm chỉnh hình ở miền ngoài, nhưng $S1 = 1$ chứ không phải $-1$. Không thể bỏ điều kiện giới hạn tại $\infty$ bằng 0. Nếu không có điều kiện này, thì phân tích $\varphi = \Phi^+ - \Phi^-$ chỉ duy nhất sai khác một hằng số được cộng vào cả hai hàm.
:::

## Toán tử chuyển vị

::: proposition prop:plem-pairing (Phép ghép cặp song tuyến) {lean="none: dựa trên thm:plem-boundary-values"}
Với $\varphi, \psi \in C^\alpha(\Gamma)$ và $0 < \alpha < 1$, ta có
$$ \int_\Gamma (S\varphi)(t) \, \psi(t) \, dt = -\int_\Gamma \varphi(t) \, (S\psi)(t) \, dt . $$ {#eq:plem-pairing}
:::

::: proof
Đặt $\Phi = C\varphi$ và $\Psi = C\psi$. Theo @eq:plem-jump-sum,
$$ (S\varphi) \psi + \varphi \, S\psi = (\Phi^+ + \Phi^-)(\Psi^+ - \Psi^-) + (\Phi^+ - \Phi^-)(\Psi^+ + \Psi^-) = 2 \Phi^+ \Psi^+ - 2 \Phi^- \Psi^- . $$ {#eq:plem-products}
Ta chỉ ra rằng cả hai tích đều có tích phân bằng 0. Hàm $\Phi^+ \Psi^+$ thuộc $C^\alpha(\Gamma)$, và là giá trị biên của $\Phi\Psi$ trong $D$. Theo phần 1 của @thm:plem-boundary-values, tích phân Cauchy của hàm này bằng 0 ở miền ngoài. Vậy từ @eq:plem-infinity suy ra $\int_\Gamma \Phi^+ \Psi^+ \, dt = 0$. Hàm $\Phi^- \Psi^-$ là giá trị biên của $\Phi\Psi$ ở miền ngoài, nên theo phần 2, tích phân Cauchy của hàm này ở đó là $-\Phi\Psi$. Theo @eq:plem-infinity, $z \, \Phi(z) \Psi(z) \to 0$ khi $z \to \infty$, và khi áp dụng cũng công thức ấy cho mật độ $\Phi^- \Psi^-$, ta được $\int_\Gamma \Phi^- \Psi^- \, dt = 0$.
:::

Vậy toán tử chuyển vị của $S$ đối với phép ghép cặp $\int_\Gamma \varphi\psi \, dt$ là $-S$. Chương 7 dùng phép ghép cặp này cho phương trình chuyển vị. @exr:plem-transpose yêu cầu một chứng minh bằng cách đổi thứ tự lấy tích phân.

## Đổi thứ tự hai giá trị chính

Ta viết $S^2 \varphi$ bằng hai tích phân:
$$ (S^2 \varphi)(t) = -\frac{1}{\pi^2} \operatorname{PV} \int_\Gamma \frac{d\tau}{\tau - t} \operatorname{PV} \int_\Gamma \frac{\varphi(\tau_1)}{\tau_1 - \tau} \, d\tau_1 . $$
Nếu ta đổi được thứ tự, thì tích phân trong là $\varphi(\tau_1) \operatorname{PV} \int_\Gamma \frac{d\tau}{(\tau - t)(\tau_1 - \tau)}$. Với $\tau_1 \ne t$, ta có
$$ \frac{1}{(\tau - t)(\tau_1 - \tau)} = \frac{1}{\tau_1 - t} \left( \frac{1}{\tau - t} - \frac{1}{\tau - \tau_1} \right) , $$ {#eq:plem-fractions}
và cả hai phân thức có giá trị chính $\pi i$. Vậy tích phân trong bằng 0. Khi đó $S^2 \varphi$ phải bằng 0 với mỗi $\varphi$, nhưng thật ra hàm này bằng $\varphi$. Hai thứ tự cho các kết quả khác nhau, và định lý Fubini không đúng đối với các giá trị chính. Định lý tiếp theo cho hiệu của hai kết quả với một mật độ phụ thuộc vào cả hai biến.

::: theorem thm:plem-poincare-bertrand (Poincaré và Bertrand) {lean="none: mới; thư viện không có tích phân theo giá trị chính"}
Cho $0 < \alpha < 1$, và cho $\varphi \colon \Gamma \times \Gamma \to \mathbb{C}$ thỏa mãn
$$ |\varphi(\tau, \tau_1) - \varphi(\tau', \tau_1')| \le N \big( |\tau - \tau'|^\alpha + |\tau_1 - \tau_1'|^\alpha \big) $$ {#eq:plem-two-variables}
với mọi điểm của $\Gamma$, trong đó $N$ là một số. Khi đó với mỗi $t \in \Gamma$, ta có
$$ \operatorname{PV} \int_\Gamma \frac{d\tau}{\tau - t} \operatorname{PV} \int_\Gamma \frac{\varphi(\tau, \tau_1)}{\tau_1 - \tau} \, d\tau_1 = -\pi^2 \varphi(t, t) + \int_\Gamma d\tau_1 \operatorname{PV} \int_\Gamma \frac{\varphi(\tau, \tau_1)}{(\tau - t)(\tau_1 - \tau)} \, d\tau . $$ {#eq:plem-poincare-bertrand}
Mọi giá trị chính đều tồn tại. Tích phân ngoài ở vế phải hội tụ tuyệt đối.
:::

Đây là **công thức Poincaré-Bertrand**. @fig:plem-triangle cho thấy hai thứ tự lấy tích phân có những phần bỏ ra nào. Kế hoạch của chứng minh gồm bốn bước.

1. Phân tích $\varphi(\tau, \tau_1) = \varphi(\tau_1, \tau_1) + \chi(\tau, \tau_1)$, sao cho $\chi$ bằng 0 trên đường chéo.
2. Với phần thứ nhất, $S^2 = I$ cho $-\pi^2 \varphi(t, t)$ ở vế trái, và theo @eq:plem-fractions, tích phân ở vế phải bằng 0.
3. Với $\chi$, nhân $\frac{\chi(\tau, \tau_1)}{\tau_1 - \tau}$ có kỳ dị yếu, nên định lý Fubini đúng trên miền $|\tau - t| > \varepsilon$.
4. Các tích phân trong có một cận không phụ thuộc vào $\varepsilon$ và khả tích theo $\tau_1$. Vậy ta được phép cho $\varepsilon \to 0$.

::: figure fig:plem-triangle {fig=n24-plem-triangle width=0.95}
Hai thứ tự lấy tích phân, ở gần điểm $(t, t)$. Bên trái: trước hết theo $\tau_1$ trên một đường thẳng đứng, với một phần bỏ ra tại $\tau_1 = \tau$. Bên phải: trước hết theo $\tau$ trên một đường nằm ngang, với các phần bỏ ra tại $\tau = t$ và $\tau = \tau_1$. Hai phần bỏ ra này gặp nhau tại điểm $(t, t)$.
:::

::: proof
Trong chứng minh này, $B$ chỉ phụ thuộc vào $\Gamma$, $\alpha$ và $N$, và số này có thể khác nhau ở mỗi chỗ.

*Bước 1.* Đặt $\omega(\tau_1) = \varphi(\tau_1, \tau_1)$ và $\chi(\tau, \tau_1) = \varphi(\tau, \tau_1) - \omega(\tau_1)$. Khi đó $\omega \in C^\alpha(\Gamma)$, và theo @eq:plem-two-variables,
$$ |\chi(\tau, \tau_1)| \le N |\tau - \tau_1|^\alpha , \qquad |\chi(\tau, \tau_1) - \chi(\tau', \tau_1)| \le N |\tau - \tau'|^\alpha . $$ {#eq:plem-chi}
Cả hai vế của @eq:plem-poincare-bertrand đều tuyến tính theo $\varphi$, nên ta xét lần lượt $\omega$ và $\chi$.

*Bước 2.* Với mật độ $\omega(\tau_1)$, tích phân trong ở vế trái là $\pi i (S\omega)(\tau)$. Theo @thm:plem-privalov, đây là một hàm thuộc $C^\alpha(\Gamma)$, và tích phân ngoài là $(\pi i)^2 (S^2 \omega)(t) = -\pi^2 \omega(t) = -\pi^2 \varphi(t, t)$. Ở vế phải, theo @eq:plem-fractions, tích phân trong là $\frac{\omega(\tau_1)}{\tau_1 - t} (\pi i - \pi i) = 0$ với $\tau_1 \ne t$.

*Bước 3.* Đặt $m(\tau, \tau_1) = \frac{\chi(\tau, \tau_1)}{\tau_1 - \tau}$. Như trong @ex:plem-commutator, từ @eq:plem-chi ta được
$$ |m(\tau, \tau_1)| \le N |\tau - \tau_1|^{\alpha - 1} , \qquad |m(\tau, \tau_1) - m(\tau', \tau_1)| \le B \, \frac{|\tau - \tau'|^\alpha}{|\tau - \tau_1|} \quad \text{nếu } |\tau - \tau_1| \ge 2 |\tau - \tau'| . $$ {#eq:plem-m-bounds}
Theo @prop:plem-weak-kernel, hàm $h(\tau) = \int_\Gamma m(\tau, \tau_1) \, d\tau_1$ thuộc $C^\mu(\Gamma)$ với mỗi $\mu < \alpha$. Vậy giá trị chính ngoài ở vế trái tồn tại. Với $\varepsilon > 0$, hàm $\frac{m(\tau, \tau_1)}{\tau - t}$ khả tích trên tập mọi $(\tau, \tau_1)$ có $|\tau - t| > \varepsilon$, và theo @thm:fub-fubini,
$$ \int_{|\tau - t| > \varepsilon} \frac{h(\tau)}{\tau - t} \, d\tau = \int_\Gamma J_\varepsilon(\tau_1) \, d\tau_1 , \qquad J_\varepsilon(\tau_1) = \int_{|\tau - t| > \varepsilon} \frac{m(\tau, \tau_1)}{\tau - t} \, d\tau . $$ {#eq:plem-j-epsilon}
Cho $\tau_1 \ne t$. Theo @eq:plem-m-bounds, hàm $\tau \mapsto m(\tau, \tau_1)$ thỏa mãn một điều kiện Hölder ở gần $t$, và ở gần $\tau_1$ hàm này khả tích. Vậy khi $\varepsilon \to 0$, $J_\varepsilon(\tau_1)$ hội tụ đến giá trị chính trong ở vế phải của @eq:plem-poincare-bertrand cho $\chi$.

*Bước 4.* Ta chỉ ra rằng $|J_\varepsilon(\tau_1)| \le B |\tau_1 - t|^{\alpha - 1}$ với mọi $\varepsilon > 0$. Khi đó cận này cũng đúng cho giới hạn, và @thm:mct-dominated với $\varepsilon \to 0$ trong @eq:plem-j-epsilon kết thúc chứng minh. Đặt $d = |\tau_1 - t| > 0$. Ta chia tích phân tại $|\tau - t| = \frac d2$ và $|\tau - t| = 2d$.

- Với $|\tau - t| \ge 2d$, ta có $|\tau - \tau_1| \ge \frac12 |\tau - t|$, nên hàm dưới dấu tích phân có môđun không vượt quá $B |\tau - t|^{\alpha - 2}$. Tích phân của hàm này không vượt quá $B d^{\alpha - 1}$, vì $\alpha < 1$.
- Với $\frac d2 \le |\tau - t| < 2d$, ta có $\frac{1}{|\tau - t|} \le \frac2d$ và $|\tau - \tau_1| < 3d$. Tích phân có môđun không vượt quá $\frac{B}{d} \int_{|\tau - \tau_1| < 3d} |\tau - \tau_1|^{\alpha - 1} \, |d\tau| \le B d^{\alpha - 1}$.
- Với $|\tau - t| < \frac d2$, ta viết $m(\tau, \tau_1) = m(t, \tau_1) + (m(\tau, \tau_1) - m(t, \tau_1))$. Theo @eq:plem-m-bounds, số thứ nhất có môđun không vượt quá $N d^{\alpha - 1}$, và theo phần 4 của @prop:plem-principal-value, các tích phân của $\frac{d\tau}{\tau - t}$ trên $\varepsilon < |\tau - t| < \frac d2$ bị chặn. Số hạng thứ hai cho nhiều nhất là $\frac Bd \int_{|\tau - t| < d/2} |\tau - t|^{\alpha - 1} \, |d\tau| \le B d^{\alpha - 1}$.

Phần bỏ ra $|\tau - t| \le \varepsilon$ làm cho ba miền này nhỏ hơn, và không làm thay đổi các cận này.
:::

::: example ex:plem-check-bertrand (Kiểm tra bằng số)
Dấu và hằng số $-\pi^2$ rất dễ bị nhầm, nên ta kiểm tra chúng. Lấy $\varphi(\tau, \tau_1) = \frac{1}{\tau + 2\tau_1 + 7} + \operatorname{Re} \tau \operatorname{Im} \tau_1$ và $t = \gamma(0)$. Một chương trình tính cả hai thứ tự lấy tích phân trong @eq:plem-poincare-bertrand.

| đường cong | trước theo $\tau_1$, sau theo $\tau$ | trước theo $\tau$, sau theo $\tau_1$ | hiệu | $-\pi^2 \varphi(t, t)$ |
| --- | --- | --- | --- | --- |
| đường tròn đơn vị | $-0.98696 + 4.93480 i$ | $4.93480 i$ | $-0.98696$ | $-0.98696$ |
| elip có các bán trục 2 và 1 | $-0.75920 + 10.96623 i$ | $10.96623 i$ | $-0.75920$ | $-0.75920$ |
:::

::: check chk:plem-involution
1. Cho $\Gamma$ là đường tròn đơn vị. Trong các hàm $\tau^3$, $\tau^{-1}$, $1$, $\operatorname{Re} \tau$, những hàm nào thỏa mãn $S\varphi = \varphi$, những hàm nào thỏa mãn $S\varphi = -\varphi$?
2. Toán tử $P_+$ có phải là một phép chiếu trực giao đối với một tích vô hướng mà bạn biết không?
3. Trong @eq:plem-poincare-bertrand, cho $\varphi(\tau, \tau_1) = \tau_1 - \tau$. Tính cả ba số hạng.
:::
