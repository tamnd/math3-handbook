---
title: "Không hoặc một"
source: content/T8-diophantine-approximation/11-metric-approximation/02-dmet-zero-one.md
source_hash: "486affee"
translator: agent
reviewed_by: ""
---

Để chứng tỏ rằng $W(\psi)$ có độ đo toàn phần, chỉ cần chứng tỏ rằng độ đo của nó dương. Đây là một định lý của Gallagher từ năm 1961 [@gallagher1961]. Công cụ thứ nhất của nó nói rằng một thừa số hằng trong $\psi$ không quan trọng.

::: lemma lem:dmet-cassels (Các khoảng dài hơn) {lean="none: Mathlib has it only inside a more general lemma on blow-ups"}
Cho $I_1, I_2, \dots$ là các khoảng bị chặn trên đường thẳng, có độ dài dương tiến đến $0$. Cho $\delta > 0$, và cho $U_k \subseteq I_k$ là các tập đo được với $\operatorname{leb}(U_k) \geq \delta\operatorname{leb}(I_k)$. Khi đó hầu mọi số nằm trong vô hạn $I_k$ cũng nằm trong vô hạn $U_k$.
:::

::: proof
Với $j \geq 1$, gọi $D_j$ là tập các $x$ nằm trong vô hạn $I_k$ nhưng không nằm trong $U_k$ nào với $k \geq j$. Một số nằm trong vô hạn $I_k$ và chỉ trong hữu hạn $U_k$ thì thuộc một $D_j$ nào đó. Vậy ta chứng tỏ $\operatorname{leb}(D_j) = 0$. Nếu không, $D_j$ chứa một điểm mật độ $x$ của $D_j$ (N6, @thm:ldiff-density). Có vô hạn $k \geq j$ với $x \in I_k$. Đặt $\ell_k = \operatorname{leb}(I_k)$. Khi đó $I_k$ nằm trong khoảng $[x - \ell_k, x + \ell_k]$, và phần của khoảng này nằm ngoài $D_j$ có độ đo không quá $\frac\delta2\ell_k$ nếu $k$ đủ lớn. Nhưng $U_k$ nằm trong phần này, và độ đo của nó ít nhất là $\delta\ell_k$. Đây là một mâu thuẫn.
:::

Công cụ thứ hai đếm các số nguyên nguyên tố cùng nhau với $q$. Ta cần nó hai lần trong chương này.

::: lemma lem:dmet-count (Các số nguyên nguyên tố cùng nhau với $q$ trong một khoảng) {lean="none: Mathlib has the count only for intervals of length q"}
Cho $q \geq 1$, và cho $I$ là một khoảng có độ dài $L$. Số các số nguyên trong $I$ nguyên tố cùng nhau với $q$ khác $L\frac{\varphi(q)}q$ không quá $5q^{1/4}$. Hơn nữa, $\varphi(q) \geq \frac15q^{3/4}$.
:::

::: proof
Gọi $\omega$ là số các ước nguyên tố của $q$. Với mỗi ước $d$ của $q$ mà $d$ không có ước chính phương, lấy $\pm1$ nhân với số các bội của $d$ trong $I$, với dấu $+$ nếu $d$ có một số chẵn thừa số nguyên tố. Tổng của các số này là số các số nguyên trong $I$ nguyên tố cùng nhau với $q$. Số các bội khác $\frac Ld$ không quá $1$. Tổng của các số $\pm\frac Ld$ là $L\frac{\varphi(q)}q$ (T1, @prop:arf-phi-mobius). Vậy sai số không quá $2^\omega$. Cuối cùng,
$$ \frac{4^\omega}{\sqrt q} \leq \prod_{p \mid q}\frac4{\sqrt p} \leq \prod_{p \leq 13}\frac4{\sqrt p} = 23.63\ldots < 25 , $$ {#eq:dmet-omega}
vì thừa số nhỏ hơn $1$ khi $p > 16$. Vậy $2^\omega \leq 5q^{1/4}$. Vì $1 - \frac1p \geq \frac12$ với mỗi số nguyên tố $p$, ta cũng có $\varphi(q) \geq q2^{-\omega} \geq \frac15q^{3/4}$.
:::

Với một số nguyên $b \geq 2$ và $c \in [0, 1)$, gọi $T$ là ánh xạ $x \mapsto bx + c$ trên đường tròn. Trên một khoảng có độ dài $b^{-k}$, ánh xạ $T^k$ là đơn ánh, không kể hai đầu mút, và nó phủ đường tròn đúng một lần. Nó nhân độ đo của mỗi phần đo được với $b^k$. @fig:dmet-zero-one cho thấy điều này làm gì với một tập gần như lấp đầy một khoảng như vậy.

::: lemma lem:dmet-spread (Một tập mà một ánh xạ bảo toàn) {lean="none: Mathlib has the ergodicity of the maps x -> bx + c, which implies this"}
Cho $E$ là một tập con đo được của đường tròn với $\operatorname{leb}(E) > 0$ và $T(E) \subseteq E$. Khi đó $\operatorname{leb}(E) = 1$.
:::

::: proof
Cho $x$ là một điểm mật độ của $E$, và cho $\varepsilon > 0$. Nếu $k$ đủ lớn, khoảng $I$ có tâm $x$ và độ dài $b^{-k}$ thỏa mãn $\operatorname{leb}(E \cap I) \geq (1 - \varepsilon)b^{-k}$. Khi đó $\operatorname{leb}(E) \geq \operatorname{leb}(T^k(E \cap I)) \geq 1 - \varepsilon$.
:::

::: figure fig:dmet-zero-one {fig=t8-dmet-zero-one width=0.9}
Ánh xạ $x \mapsto 3x$ và một khoảng có độ dài $3^{-2}$ mà một tập $E$ (màu đậm) lấp đầy, trừ một khe hở nhỏ. Hai bước của ánh xạ kéo giãn khoảng này ra toàn bộ đường tròn. Khe hở vẫn chiếm cùng một tỉ lệ.
:::

::: theorem thm:dmet-gallagher (Gallagher) {lean="none: Mathlib có định lý này trên đường tròn cho các bán kính tiến đến 0, là AddCircle.addWellApproximable_ae_empty_or_univ; chưa có liên kết"}
Với mọi $\psi \geq 0$, độ đo của $W(\psi)$ là $0$ hoặc $1$.
:::

Đây là **luật 0-1 Gallagher**. Với mỗi số nguyên tố $p$, ta chia các phân số thành ba lớp, theo lũy thừa của $p$ trong mẫu số. Trên hai lớp có một ánh xạ kéo giãn $p$ lần tác động, và trên lớp thứ ba có một phép tịnh tiến theo $\frac1p$ tác động.

::: proof
*Khi $\psi(q)/q$ không tiến đến $0$.* Khi đó có $\varepsilon > 0$ với $\psi(q)/q \geq \varepsilon$ cho vô hạn $q$. Với một $q$ như vậy và mỗi $\xi$, khoảng có độ dài $\varepsilon q$ và tâm $q\xi$ chứa ít nhất $\varepsilon\varphi(q) - 5q^{1/4}$ số nguyên nguyên tố cùng nhau với $q$. Theo @lem:dmet-count, số này dương nếu $q$ đủ lớn, và một số nguyên $a$ như vậy cho @eq:dmet-approximable. Vậy $W(\psi) = [0, 1)$.

*Ba lớp.* Bây giờ cho $\psi(q)/q \to 0$, và cho $p$ là một số nguyên tố. Gọi $W_0(\psi)$, $W_1(\psi)$ và $W_2(\psi)$ là các tập điểm $\xi$ của đường tròn nằm trong $A_q$ với vô hạn $q$ thỏa mãn lần lượt $p \nmid q$, thỏa mãn $p \mid q$ và $p^2 \nmid q$, và thỏa mãn $p^2 \mid q$. Hợp của chúng là $W(\psi)$.

1. Cho $p \nmid q$. Nếu $\frac aq$ tối giản thì $\frac{pa}q$ cũng tối giản. Nếu $\xi$ cách $\frac aq$ một khoảng nhỏ hơn $\psi(q)/q$, thì $p\xi$ cách $\frac{pa}q$ một khoảng nhỏ hơn $p\psi(q)/q$. Vậy $x \mapsto px$ đưa $W_0(\psi)$ vào $W_0(p\psi)$.
2. Cho $q = pq'$ với $p \nmid q'$. Ánh xạ $x \mapsto px + \frac1p$ đưa $\frac aq$ đến $\frac{pa + q'}q$. Phân số này tối giản: $p$ không chia hết $q'$, và một ước nguyên tố của $q'$ không chia hết $pa$. Vậy ánh xạ này đưa $W_1(\psi)$ vào $W_1(p\psi)$.
3. Cho $p^2 \mid q$. Ánh xạ $x \mapsto x + \frac1p$ đưa $\frac aq$ đến $\frac{a + q/p}q$. Mỗi ước nguyên tố của $q$ chia hết $\frac qp$, nên phân số này tối giản. Ánh xạ này đưa $W_2(\psi)$ lên chính nó.

*Các lớp 0 và 1.* Với $i = 0, 1$, gọi $W_i^*$ là hợp của các tập $W_i(p^k\psi)$ với $k \geq 0$. Theo hai bước đầu, ánh xạ của lớp $i$ đưa $W_i^*$ vào chính nó, và theo @lem:dmet-spread, độ đo của nó là $0$ hoặc $1$. Với mỗi $k$, các khoảng của $p^k\psi$ có độ dài tiến đến $0$, còn các khoảng của $\psi$ có cùng tâm và có độ dài bằng $p^{-k}$ lần độ dài ấy. Vậy theo @lem:dmet-cassels, các tập $W_i(p^k\psi)$ và $W_i(\psi)$ sai khác nhau một tập có độ đo $0$. Do đó $\operatorname{leb}(W_i(\psi)) = \operatorname{leb}(W_i^*)$ là $0$ hoặc $1$.

*Kết thúc.* Nếu với một số nguyên tố $p$ nào đó, một trong hai độ đo này là $1$, thì $\operatorname{leb}(W(\psi)) = 1$. Nếu không, $W(\psi)$ sai khác $W_2(\psi)$ một tập có độ đo $0$, với mọi số nguyên tố $p$. Khi đó $W(\psi)$ có cùng độ đo trong mỗi khoảng có độ dài $\frac1p$ và trong khoảng tịnh tiến của nó theo $\frac1p$. Đường tròn gồm $p$ khoảng tịnh tiến như vậy, nên mỗi khoảng có độ dài $\frac1p$ chứa đúng phần $\frac1p\operatorname{leb}(W(\psi))$. Giả sử $\operatorname{leb}(W(\psi)) > 0$, và cho $\xi$ là một điểm mật độ. Trong khoảng có độ dài $\frac1p$ và tâm $\xi$, tỉ lệ của $W(\psi)$ là $\operatorname{leb}(W(\psi))$ với mọi $p$, và nó tiến đến $1$ khi $p \to \infty$. Vậy $\operatorname{leb}(W(\psi)) = 1$.
:::

Luật này không nói giá trị nào trong hai giá trị xảy ra. Nó cũng đúng nếu các phân số không nhất thiết tối giản. Cassels chứng minh trường hợp đó vào năm 1950 [@cassels1950], và với nó chỉ cần một ánh xạ $x \mapsto px$.

::: check chk:dmet-zero-one
1. Chứng minh của @lem:dmet-cassels dùng việc các độ dài tiến đến $0$ ở đâu?
2. Lấy $p = 2$ và $\frac aq = \frac56$. Ánh xạ của lớp chứa nó đưa nó đến đâu?
3. Vì sao ánh xạ $x \mapsto px$ không dùng được cho lớp $p \mid q$?
:::
