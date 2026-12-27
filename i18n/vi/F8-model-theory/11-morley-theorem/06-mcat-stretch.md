---
title: "Tới mọi cỡ không đếm được"
source: content/F8-model-theory/11-morley-theorem/06-mcat-stretch.md
source_hash: "454e66a7"
translator: agent
reviewed_by: ""
---

Ta có một mô hình cỡ $\aleph_1$ có một tập định nghĩa được vô hạn đếm được. Bây giờ ta muốn có một mô hình với cỡ lớn hơn tùy ý mà vẫn giữ nguyên tập đếm được ấy. Để làm điều này, ta dùng việc $T$ là ω-ổn định. Mô hình phải lớn lên, nhưng chỉ bằng những phần tử không mang lại điều gì mới cho các tập công thức đếm được.

::: lemma lem:mcat-careful-extension (Mở rộng cẩn thận)
Cho $T$ là một lý thuyết ω-ổn định trong một ngôn ngữ đếm được, và cho $\mathfrak{M}$ là một mô hình không đếm được của $T$. Khi đó có một mở rộng sơ cấp $\mathfrak{N}$ của $\mathfrak{M}$ với $N \neq M$ và $\lvert N \rvert = \lvert M \rvert$, có tính chất sau. Nếu một tập đếm được $\Gamma(w)$ các $\mathcal{L}(M)$-công thức theo $w = (w_1, \dots, w_n)$ được thực hiện trong $\mathfrak{N}$, thì nó được thực hiện trong $\mathfrak{M}$.
:::

::: proof
**Một công thức không tách được.** Trong chứng minh này, ta gọi một công thức một biến là *lớn* nếu tập nghiệm của nó trong $\mathfrak{M}$ là không đếm được. Ta khẳng định rằng có một $\mathcal{L}(M)$-công thức lớn $\varphi(x)$ sao cho không có $\mathcal{L}(M)$-công thức $\psi(x)$ nào để cả $\varphi \wedge \psi$ và $\varphi \wedge \neg \psi$ đều lớn.

Giả sử không phải như vậy. Khi đó mỗi công thức lớn tách thành hai công thức lớn. Ta bắt đầu với $x = x$, công thức này lớn vì $M$ không đếm được, và nhận được một công thức lớn $\varphi_s$ cho mỗi dãy hữu hạn $s$ gồm các số không và số một, với
$$ \varphi_{s0} = \varphi_s \wedge \psi_s \quad\text{và}\quad \varphi_{s1} = \varphi_s \wedge \neg \psi_s . $$
Số các dãy $s$ là đếm được, nên các tham số của tất cả các $\varphi_s$ thuộc một tập đếm được $A \subseteq M$. Theo @lem:omty-binary-tree cho lý thuyết $\operatorname{Th}(\mathfrak{M}_A)$, ta có $\lvert S_1(A) \rvert = 2^{\aleph_0}$. Điều này mâu thuẫn với việc $T$ là ω-ổn định.

**Kiểu của phần tử mới.** Cố định một công thức $\varphi$ như vậy. Gọi $p$ là tập tất cả các $\mathcal{L}(M)$-công thức $\psi(x)$ sao cho $\varphi \wedge \neg \psi$ không lớn. Nói bằng lời, $\psi$ đúng với mọi nghiệm của $\varphi$ trong $\mathfrak{M}$, trừ một số ngoại lệ, và số ngoại lệ này nhiều nhất là đếm được.

*(+) Với mỗi tập đếm được $\Delta \subseteq p$, có một phần tử $c' \in M$ thỏa mãn $\varphi$ và mọi công thức của $\Delta$.* Mỗi $\psi \in \Delta$ loại đi một số đếm được các nghiệm của $\varphi$, nên tất cả chúng gộp lại cũng chỉ loại đi một số đếm được. Nhưng tập nghiệm của $\varphi$ là không đếm được.

Theo (+), mỗi phần hữu hạn của $p$ có một nghiệm. Với mỗi $\psi$, một trong hai công thức $\varphi \wedge \psi$ và $\varphi \wedge \neg \psi$ không lớn, nên $\psi$ hoặc $\neg \psi$ thuộc $p$. Do đó $p \in S_1(M)$. Với mỗi $m \in M$, công thức $x \neq m$ thuộc $p$.

**Mở rộng.** Theo @prop:mtyp-realize, có một $\mathfrak{M}^* \succcurlyeq \mathfrak{M}$ có một phần tử $c$ thực hiện $p$. Khi đó $c \notin M$. Theo @thm:mcat-prime-over, có một cấu trúc con sơ cấp $\mathfrak{N}$ của $\mathfrak{M}^*$ chứa $M \cup \{c\}$ và được dựng trên tập này. Vì $\mathfrak{M}$ và $\mathfrak{N}$ là các cấu trúc con sơ cấp của $\mathfrak{M}^*$ và $M \subseteq N$, ta có $\mathfrak{M} \preccurlyeq \mathfrak{N}$. Theo phần 4 của định lý ấy, $\lvert N \rvert \leq \lvert M \rvert + \aleph_0 = \lvert M \rvert$.

**Không có gì mới cho các tập đếm được.** Cho $b \in N^n$ thỏa mãn mọi công thức của một tập đếm được $\Gamma(w)$ các $\mathcal{L}(M)$-công thức. Theo phần 3 của @thm:mcat-prime-over, kiểu của $b$ trên $M \cup \{c\}$ là cô lập. Vậy có một $\mathcal{L}(M)$-công thức $\theta(w, x)$ sao cho $\theta(w, c)$ cô lập kiểu ấy. Khi đó các $\mathcal{L}(M)$-công thức sau đúng với $c$, nên chúng thuộc $p$:
$$ \exists w \, \theta(w, x) \quad\text{và}\quad \forall w \, (\theta(w, x) \to \gamma(w)) \text{ với mỗi } \gamma \in \Gamma . $$
Số các công thức này là đếm được. Theo (+), có $c' \in M$ thỏa mãn tất cả các công thức ấy. Theo công thức đầu tiên, có một bộ $b'$ trong $M$ với $\mathfrak{M} \models \theta(b', c')$. Theo các công thức còn lại, $b'$ thỏa mãn mỗi $\gamma \in \Gamma$ trong $\mathfrak{M}$.
:::

Số $\aleph_0$ có mặt hai lần. Tập $\Gamma$ đếm được, và các ngoại lệ của mỗi công thức trong $p$ cũng đếm được. Với hai lớp của @ex:mcat-pair-classes, trong đó $\lvert C_0 \rvert = \aleph_0$ và $\lvert C_1 \rvert = \aleph_1$, một công thức là lớn khi và chỉ khi nó đúng với mọi phần tử của $C_1$, trừ hữu hạn phần tử. Phần tử mới $c$ rơi vào lớp $C_1$, đúng như nó phải thế.

::: theorem thm:mcat-stretch (Kéo dãn một mô hình)
Cho $T$ là một lý thuyết ω-ổn định trong một ngôn ngữ đếm được. Cho $\mathfrak{M}$ là một mô hình không đếm được của $T$ và $\varphi(x)$ là một $\mathcal{L}(M)$-công thức sao cho $\varphi(\mathfrak{M})$ là vô hạn đếm được. Khi đó với mỗi bản số $\kappa \geq \lvert M \rvert$, có một mở rộng sơ cấp $\mathfrak{K}$ của $\mathfrak{M}$ cỡ $\kappa$ với $\varphi(\mathfrak{K}) = \varphi(\mathfrak{M})$.
:::

::: proof
Ta xây dựng một xích sơ cấp $(\mathfrak{M}_\alpha)_{\alpha < \kappa}$ với $\mathfrak{M}_0 = \mathfrak{M}$. Lấy $\mathfrak{M}_{\alpha + 1}$ là một mở rộng của $\mathfrak{M}_\alpha$ như trong @lem:mcat-careful-extension, và tại các số thứ tự giới hạn, ta lấy hợp. Bằng quy nạp, $\lvert M_\alpha \rvert \leq \lvert M \rvert + \lvert \alpha \rvert \leq \kappa$.

*Khẳng định: mỗi tập đếm được $\Gamma(w)$ các $\mathcal{L}(M)$-công thức được thực hiện trong $\mathfrak{M}_\alpha$ thì cũng được thực hiện trong $\mathfrak{M}$.* Ta dùng quy nạp theo $\alpha$. Với $\alpha = 0$, không có gì phải chứng minh. Nếu $\Gamma$ được thực hiện trong $\mathfrak{M}_{\alpha + 1}$, thì theo bổ đề, nó được thực hiện trong $\mathfrak{M}_\alpha$, nên theo giả thiết quy nạp, nó được thực hiện trong $\mathfrak{M}$. Nếu $\alpha$ là một số thứ tự giới hạn và $b$ thực hiện $\Gamma$ trong $\mathfrak{M}_\alpha$, thì $b$ nằm trong $M_\beta$ với một $\beta < \alpha$ nào đó, và $b$ thực hiện $\Gamma$ trong $\mathfrak{M}_\beta$.

Bây giờ cho $\Gamma(x)$ gồm $\varphi(x)$ và các công thức $x \neq b$ với mọi $b \in \varphi(\mathfrak{M})$. Tập này đếm được, và nó không được thực hiện trong $\mathfrak{M}$. Vậy nó không được thực hiện trong $\mathfrak{M}_\alpha$ nào, và $\varphi(\mathfrak{M}_\alpha) = \varphi(\mathfrak{M})$. Gọi $\mathfrak{K}$ là hợp của xích. Khi đó $\varphi(\mathfrak{K}) = \varphi(\mathfrak{M})$. Có $\kappa$ bước, và mỗi bước thêm một phần tử, nên $\lvert K \rvert = \kappa$.
:::

## Không có cặp Vaught

Còn phải tìm một mô hình cỡ $\kappa$ thuộc loại ngược lại.

::: lemma lem:mcat-large-sets (Một mô hình có các tập định nghĩa được lớn)
Cho $T$ là một lý thuyết đầy đủ có mô hình vô hạn trong một ngôn ngữ đếm được, và cho $\kappa$ là một bản số không đếm được. Khi đó $T$ có một mô hình $\mathfrak{M}$ cỡ $\kappa$ mà trong đó mỗi tập định nghĩa được vô hạn có cỡ $\kappa$.
:::

::: proof
Ta xây dựng một xích sơ cấp $(\mathfrak{M}_\alpha)_{\alpha < \kappa}$ gồm các mô hình cỡ $\kappa$, và lấy hợp tại các số thứ tự giới hạn. Khi đã có $\mathfrak{M}_\alpha$, với mỗi $\mathcal{L}(M_\alpha)$-công thức $\varphi(x)$ mà $\varphi(\mathfrak{M}_\alpha)$ vô hạn, ta xét tập gồm công thức $\varphi(x)$ và các công thức $x \neq b$ với mọi bộ $b$ trong $M_\alpha$. Hữu hạn công thức trong số đó có một nghiệm chung. Có nhiều nhất $\kappa$ tập như vậy, nên theo phần 2 của @prop:mtyp-realize, tất cả chúng được thực hiện trong một mở rộng sơ cấp $\mathfrak{M}_{\alpha + 1}$ cỡ $\kappa$.

Gọi $\mathfrak{M}$ là hợp. Cỡ của nó là $\kappa \cdot \kappa = \kappa$. Giả sử $\varphi(\mathfrak{M})$ vô hạn. Các tham số của $\varphi$ thuộc một $M_\alpha$ nào đó, và $\varphi(\mathfrak{M}_\beta)$ vô hạn với mỗi $\beta \geq \alpha$. Vậy $\varphi$ có thêm một nghiệm mới tại mỗi bước $\beta$ với $\alpha \leq \beta < \kappa$. Tổng cộng có $\kappa$ nghiệm.
:::

::: corollary cor:mcat-no-pair (Không có cặp Vaught)
Cho $T$ là một lý thuyết đầy đủ có mô hình vô hạn trong một ngôn ngữ đếm được. Nếu $T$ là $\kappa$-phạm trù với một $\kappa$ không đếm được nào đó, thì $T$ không có cặp Vaught nào.
:::

::: proof
Theo @thm:mcat-omega-stable, $T$ là ω-ổn định. Giả sử $T$ có một cặp Vaught. Theo @thm:mcat-two-cardinal, có một mô hình cỡ $\aleph_1$ có một tập định nghĩa được vô hạn đếm được. Theo @thm:mcat-stretch, có một mô hình $\mathfrak{K}$ như vậy với cỡ $\kappa$. Gọi $\mathfrak{M}$ là mô hình trong @lem:mcat-large-sets. Một đẳng cấu $\mathfrak{K} \to \mathfrak{M}$ đưa các tập định nghĩa được tới các tập định nghĩa được, nhưng $\mathfrak{M}$ không có tập định nghĩa được nào là vô hạn đếm được. Vậy hai mô hình cỡ $\kappa$ này không đẳng cấu.
:::

Đến đây kết thúc phần của chứng minh có dùng tính phạm trù. Từ giờ trở đi, ta biết rằng $T$ là ω-ổn định và không có cặp Vaught nào, và ta quên cỡ $\kappa$ đi.

::: check chk:mcat-stretch

1. Trong chứng minh của @lem:mcat-careful-extension, vì sao $x \neq m$ thuộc $p$ với mỗi $m \in M$?
2. Vì sao $\mathfrak{M}$ phải không đếm được trong bổ đề?
3. Trong chứng minh của @cor:mcat-no-pair, vì sao ta cần một mô hình mà *mỗi* tập định nghĩa được vô hạn trong đó đều lớn, với các tham số bất kỳ?
:::
