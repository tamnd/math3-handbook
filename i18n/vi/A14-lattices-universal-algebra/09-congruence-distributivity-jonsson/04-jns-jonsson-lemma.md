---
title: "Bổ đề Jónsson"
source: content/A14-lattices-universal-algebra/09-congruence-distributivity-jonsson/04-jns-jonsson-lemma.md
source_hash: "d5e8ce90"
translator: agent
reviewed_by: ""
---

Cho $\mathcal{K}$ là một lớp các đại số, và cho $A$ là một thành viên bất khả quy trực tiếp con của $\mathsf{V}(\mathcal{K})$. Khi đó $A$ là một đại số thương $B/\psi$ của một đại số con $B$ của một tích $\prod_{i \in I} A_i$ với mọi $A_i \in \mathcal{K}$. **Bổ đề Jónsson** nói rằng, khi có tính phân phối, ta có thể thay tích bằng một siêu tích. Với một đại số con $B$ của tích và $J \subseteq I$, viết
$$ \theta_J^B = \theta_J \cap B^2 . $$
Đây là một tương đẳng của $B$, tức là hạt nhân của thu hẹp lên $B$ của đồng cấu trong @lem:jns-theta-j (1). Theo bổ đề đó, $\theta_I^B = \Delta_B$, $\theta_\varnothing^B = \nabla_B$, $J \subseteq K$ cho $\theta_K^B \subseteq \theta_J^B$, và $\theta_{J \cup K}^B = \theta_J^B \cap \theta_K^B$.

Kế hoạch của chứng minh có bốn bước. Viết $A \cong B/\psi$ như trên. Tính bất khả quy trực tiếp con làm cho $\psi$ bất khả quy đối với giao trong $\operatorname{Con} B$. Khi đó tính phân phối làm cho họ $W$ các tập $J$ với $\theta_J^B \subseteq \psi$ thỏa mãn các giả thiết của @lem:jns-ultrafilter-inside. Một siêu lọc $\mathcal{U}$ bên trong $W$ cho $\theta_{\mathcal{U}} \cap B^2 \subseteq \psi$, và do đó $A$ là một đại số thương của ảnh của $B$ trong $\prod_{i \in I} A_i / \mathcal{U}$.

::: theorem thm:jns-jonsson-lemma (Bổ đề Jónsson) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Cho $\mathcal{K}$ là một lớp các đại số sao cho $\mathsf{V}(\mathcal{K})$ có tương đẳng phân phối. Khi đó mỗi đại số bất khả quy trực tiếp con trong $\mathsf{V}(\mathcal{K})$ nằm trong $\mathsf{HSP}_{\mathrm{u}}(\mathcal{K})$. Do đó mỗi thành viên của $\mathsf{V}(\mathcal{K})$ là một tích trực tiếp con của các đại số trong $\mathsf{HSP}_{\mathrm{u}}(\mathcal{K})$.
:::

::: proof
Bước 1: bối cảnh. Cho $A \in \mathsf{V}(\mathcal{K}) = \mathsf{HSP}(\mathcal{K})$ là bất khả quy trực tiếp con. Khi đó $A$ là một ảnh đồng cấu của một đại số nhúng được vào một tích $P = \prod_{i \in I} A_i$ với mọi $A_i \in \mathcal{K}$. Thay đại số này bằng ảnh của nó trong $P$. Vậy có một đại số con $B$ của $P$ và một đồng cấu $h$ từ $B$ lên $A$. Đặt $\psi = \ker h$. Vì $B \in \mathsf{SP}(\mathcal{K}) \subseteq \mathsf{V}(\mathcal{K})$, dàn $\operatorname{Con} B$ phân phối. Bước 3 dùng sự kiện này. Không bước nào khác dùng tính phân phối của tương đẳng.

Bước 2: $\psi$ bất khả quy đối với giao. Tức là $\psi \ne \nabla_B$, và $\psi = \varphi_1 \cap \varphi_2$ với $\varphi_1, \varphi_2 \in \operatorname{Con} B$ cho $\psi = \varphi_1$ hoặc $\psi = \varphi_2$. Trước hết, $\psi \ne \nabla_B$, vì $A$ có nhiều hơn một phần tử. Theo @thm:alc-isomorphism (1), $B/\psi \cong A$, nên $B/\psi$ bất khả quy trực tiếp con và có một monolith $\mu$ (@prop:alc-si-monolith). Giả sử $\psi \subsetneq \varphi_1$ và $\psi \subsetneq \varphi_2$. Theo @prop:alc-correspondence, $\varphi_1/\psi$ và $\varphi_2/\psi$ là các tương đẳng của $B/\psi$ khác $\Delta$, nên cả hai đều chứa $\mu$. Phép tương ứng là một đẳng cấu dàn, nên $(\varphi_1 \cap \varphi_2)/\psi = \varphi_1/\psi \cap \varphi_2/\psi \supseteq \mu$. Do đó $\varphi_1 \cap \varphi_2 \ne \psi$. Đây là chỗ duy nhất dùng tính bất khả quy trực tiếp con.

Bước 3: họ $W$. Cho $W$ là họ các tập $J \subseteq I$ với $\theta_J^B \subseteq \psi$. Ta kiểm tra các giả thiết của @lem:jns-ultrafilter-inside.

- $I \in W$, vì $\theta_I^B = \Delta_B$. Ngoài ra $\varnothing \notin W$, vì $\theta_\varnothing^B = \nabla_B \not\subseteq \psi$. Vậy $I \ne \varnothing$.
- Nếu $J \in W$ và $J \subseteq K$, thì $\theta_K^B \subseteq \theta_J^B \subseteq \psi$, nên $K \in W$.
- Cho $J \cup K \in W$. Khi đó $\theta_J^B \cap \theta_K^B = \theta_{J \cup K}^B \subseteq \psi$. Luật phân phối thứ hai đúng trong $\operatorname{Con} B$ theo @prop:mdi-distributive-dual, nên
$$ \psi = \psi \vee (\theta_J^B \cap \theta_K^B) = (\psi \vee \theta_J^B) \cap (\psi \vee \theta_K^B) . $$
Theo Bước 2, $\psi = \psi \vee \theta_J^B$ hoặc $\psi = \psi \vee \theta_K^B$. Tức là $\theta_J^B \subseteq \psi$ hoặc $\theta_K^B \subseteq \psi$, nên $J \in W$ hoặc $K \in W$.

Bước 4: siêu tích. Theo @lem:jns-ultrafilter-inside, có một siêu lọc $\mathcal{U}$ trên $I$ với $\mathcal{U} \subseteq W$; bước này dùng bổ đề Zorn. Theo @prop:jns-filter-congruence,
$$ \theta_{\mathcal{U}} \cap B^2 = \bigcup_{J \in \mathcal{U}} \theta_J^B \subseteq \psi . $$
Siêu tích là $P/\theta_{\mathcal{U}}$, với ánh xạ tự nhiên $\nu_{\theta_{\mathcal{U}}} \colon P \to P/\theta_{\mathcal{U}}$. Hạt nhân của thu hẹp của nó lên $B$ là $\kappa = \theta_{\mathcal{U}} \cap B^2$. Ảnh $\nu_{\theta_{\mathcal{U}}}(B)$ là một đại số con của siêu tích, và nó đẳng cấu với $B/\kappa$ theo @thm:alc-isomorphism (1). Vì $\kappa \subseteq \ker h$, @lem:alc-factor-through cho một đồng cấu $g \colon B/\kappa \to A$ với $g \circ \nu_\kappa = h$. Nó là toàn ánh, vì $h$ là toàn ánh. Vậy $A \in \mathsf{HSP}_{\mathrm{u}}(\mathcal{K})$.

Với câu cuối, cho $C \in \mathsf{V}(\mathcal{K})$. Theo @thm:alc-birkhoff-subdirect, $C$ là một tích trực tiếp con của các đại số thương bất khả quy trực tiếp con của $C$. Các đại số thương này nằm trong $\mathsf{V}(\mathcal{K})$, nên chúng nằm trong $\mathsf{HSP}_{\mathrm{u}}(\mathcal{K})$.
:::

Chứng minh chỉ dùng hai sự kiện về $A$ và $B$: $\operatorname{Con} B$ phân phối, và $\psi$ bất khả quy đối với giao. Một đại số $A$ là *bất khả quy trực tiếp con hữu hạn* khi $\Delta_A$ bất khả quy đối với giao trong $\operatorname{Con} A$. Theo định lý tương ứng, điều này đúng khi và chỉ khi $\psi$ bất khả quy đối với giao trong $\operatorname{Con} B$. Vậy chứng minh cũng đặt mỗi thành viên bất khả quy trực tiếp con hữu hạn của $\mathsf{V}(\mathcal{K})$ vào $\mathsf{HSP}_{\mathrm{u}}(\mathcal{K})$. Burris và Sankappanavar phát biểu định nghĩa bằng các tương đẳng chính [@burrissankappanavar1981, Chapter V, Definition 4.13, p. 233]. Họ ghi nhận kết luận mạnh hơn này trong chứng minh định lý Baker của họ [@burrissankappanavar1981, Chapter V, proof of Theorem 4.18, p. 237].

Bổ đề này là của Jónsson [@jonsson1967, Lemma 3.1, p. 114], và ông rút ra định lý từ bổ đề [@jonsson1967, Corollary 3.2, p. 115]. Burris và Sankappanavar chứng minh định lý [@burrissankappanavar1981, Chapter IV, Theorem 6.8, pp. 147-149], và họ tách phần siêu lọc của lập luận ra thành bổ đề Jónsson [@burrissankappanavar1981, Chapter IV, Corollary 6.9, p. 149]. Theo ký hiệu của Bước 1, hệ quả của họ và Lemma 3.1 của Jónsson đều cho một siêu lọc $\mathcal{U}$ trên $I$ với $\theta_{\mathcal{U}} \cap B^2 \subseteq \psi$.

Với một số hữu hạn đại số hữu hạn, các siêu tích không thêm gì, theo @prop:jns-finite-ultraproduct.

::: proposition prop:jns-finite-si (Tập sinh gồm một số hữu hạn đại số hữu hạn) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Cho $\mathcal{K}$ là một tập hữu hạn các đại số hữu hạn sao cho $\mathsf{V}(\mathcal{K})$ có tương đẳng phân phối. Khi đó mỗi thành viên bất khả quy trực tiếp con của $\mathsf{V}(\mathcal{K})$ nằm trong $\mathsf{HS}(\mathcal{K})$. Nói riêng, sai khác một đẳng cấu, $\mathsf{V}(\mathcal{K})$ chỉ có hữu hạn thành viên bất khả quy trực tiếp con. Không thành viên nào trong số đó có nhiều phần tử hơn thành viên lớn nhất của $\mathcal{K}$.
:::

::: proof
Theo @prop:jns-finite-ultraproduct, $\mathsf{P}_{\mathrm{u}}(\mathcal{K}) \subseteq \mathsf{I}(\mathcal{K})$, nên $\mathsf{HSP}_{\mathrm{u}}(\mathcal{K}) \subseteq \mathsf{HSI}(\mathcal{K}) = \mathsf{HS}(\mathcal{K})$. Áp dụng @thm:jns-jonsson-lemma. Mỗi $B \in \mathcal{K}$ hữu hạn, nên nó có hữu hạn đại số con, và mỗi đại số con có hữu hạn tương đẳng. Theo @thm:alc-isomorphism (1), mỗi ảnh đồng cấu của một đại số con $C$ của $B$ đẳng cấu với $C/\varphi$ với ít nhất một $\varphi \in \operatorname{Con} C$. Vậy, sai khác một đẳng cấu, $\mathsf{HS}(\{B\})$ có hữu hạn thành viên, mỗi thành viên có nhiều nhất $|B|$ phần tử. Vì $\mathcal{K}$ hữu hạn, điều tương tự đúng cho $\mathsf{HS}(\mathcal{K})$.
:::

Jónsson đưa ra hệ quả này [@jonsson1967, Corollary 3.4, p. 115], và Burris và Sankappanavar cũng vậy [@burrissankappanavar1981, Chapter IV, Corollary 6.10, p. 149]. Phép đếm không cần ngôn ngữ là hữu hạn.

::: example ex:jns-two (Các dàn phân phối bất khả quy trực tiếp con)
Các dàn con của $\mathbf{2}$ là hai dàn có một phần tử và $\mathbf{2}$. Các ảnh của $\mathbf{2}$ là $\mathbf{2}$ và dàn có một phần tử, vì $\operatorname{Con} \mathbf{2} = \{\Delta, \nabla\}$. Vậy các thành viên bất khả quy trực tiếp con của $\mathsf{HS}(\mathbf{2})$ là các bản sao của $\mathbf{2}$. Các dàn lập thành một đa tạp có tương đẳng phân phối (@prop:jns-majority-cd). Theo @prop:jns-finite-si, mỗi thành viên bất khả quy trực tiếp con của $\mathsf{V}(\mathbf{2})$ đẳng cấu với $\mathbf{2}$. Trong @sec:jns-lattice-varieties, ta chứng minh rằng $\mathsf{V}(\mathbf{2})$ là đa tạp các dàn phân phối. Vậy đây là một chứng minh thứ hai của @exr:alc-si-distributive.
:::

::: check chk:jns-jonsson-lemma

1. Cho $A$ là một đại số có một phần tử trong bối cảnh của Bước 1. Bước nào của chứng minh không thực hiện được, và vì sao?
2. Chứng minh của @prop:jns-finite-si dùng việc mỗi thành viên của $\mathcal{K}$ hữu hạn ở đâu, và dùng việc $\mathcal{K}$ hữu hạn ở đâu?
:::
