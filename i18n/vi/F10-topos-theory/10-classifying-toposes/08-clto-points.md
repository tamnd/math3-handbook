---
title: "Điểm và lý thuyết mạch lạc"
source: content/F10-topos-theory/10-classifying-toposes/08-clto-points.md
source_hash: "f7f10bf7"
translator: agent
reviewed_by: ""
---

Một điểm của một topos là một cấu xạ hình học từ $\mathsf{Set}$ (@def:gmor-point). Với một topos phân loại, @thm:clto-classifying-topos với $\mathcal{E} = \mathsf{Set}$ cho
$$ \mathsf{Pt}(\mathsf{Set}[\mathbb{T}]) \simeq \mathsf{Mod}_{\mathbb{T}}(\mathsf{Set}) . $$
Vậy các điểm là các mô hình trong $\mathsf{Set}$. Mục này chỉ ra rằng một lý thuyết mạch lạc có đủ điểm, và rằng một lý thuyết hình học có thể không có điểm nào.

## Site mạch lạc

Cho $\mathbb{T}$ là một lý thuyết mạch lạc. Lặp lại các Mục 10.3 đến 10.6 chỉ với các phép hợp hữu hạn. Một *phép suy dẫn mạch lạc* chỉ dùng các công thức mạch lạc, nên quy tắc 4 có hữu hạn tiền đề. Phạm trù $\mathcal{C}^{\mathrm{coh}}_{\mathbb{T}}$ có các vật là các công thức mạch lạc trong ngữ cảnh, và các mũi tên là các mũi tên mạch lạc sai khác một tương đương chứng minh được bằng suy dẫn mạch lạc. Một sàng phủ theo $J^{\mathrm{coh}}_{\mathbb{T}}$ nếu nó chứa một họ hữu hạn mà các ảnh có phép hợp là $c$. Chứng minh của @prop:clto-syntactic-structure chỉ dùng các phép hợp hữu hạn khi các phép hợp là hữu hạn. Trong phần 2, các vật con khi đó tạo thành một dàn có các phép hợp hữu hạn, không phải một dàn đầy đủ.

Chứng minh của @prop:clto-syntactic-topology cần một thay đổi. Cho $S$ là một sàng phủ, và cho $F \subseteq S$ là một họ hữu hạn mà các ảnh có phép hợp là $c$. Cho trước một họ tương thích $(\theta_f)_{f \in S}$, đặt $\gamma = \bigvee_{f \in F} \exists \vec{z}_f \, (f \wedge \theta_f)$. Đây là một công thức mạch lạc. Như trước, $\gamma$ là một mũi tên mạch lạc, và $\gamma f = \theta_f$ với $f \in F$. Bây giờ cho $g \in S$, và với mỗi $f \in F$ cho $f q = g p$ là tích thớ của $f$ theo $g$. Khi đó $\gamma g p = \gamma f q = \theta_f q = \theta_{g p} = \theta_g p$. Theo tính ổn định, các ảnh của các mũi tên $p$ có phép hợp là nguồn của $g$, nên $\gamma g = \theta_g$. Tính duy nhất như trước.

Vậy $\mathcal{C}^{\mathrm{coh}}_{\mathbb{T}}$ có các giới hạn hữu hạn, và $J^{\mathrm{coh}}_{\mathbb{T}}$ là một tôpô dưới chính tắc. Theo định nghĩa của nó, $(\mathcal{C}^{\mathrm{coh}}_{\mathbb{T}}, J^{\mathrm{coh}}_{\mathbb{T}})$ là một site mạch lạc (@def:gmor-coherent-site).

Chứng minh của @thm:clto-models-functors cũng đúng ở đây. Một công thức mạch lạc chỉ cần các phép hợp hữu hạn, nên một hàm tử liên tục bảo toàn các giới hạn hữu hạn cho một mô hình. Do đó $\mathsf{Sh}(\mathcal{C}^{\mathrm{coh}}_{\mathbb{T}}, J^{\mathrm{coh}}_{\mathbb{T}})$ phân loại cùng các mô hình như $\mathsf{Set}[\mathbb{T}]$, và phần về tính duy nhất của @thm:clto-classifying-topos cho
$$ \mathsf{Sh}(\mathcal{C}^{\mathrm{coh}}_{\mathbb{T}}, J^{\mathrm{coh}}_{\mathbb{T}}) \simeq \mathsf{Set}[\mathbb{T}] . $$
Chứng minh của @thm:clto-completeness trên site mạch lạc cho thấy một dãy suy diễn mạch lạc hằng đúng trong mỗi mô hình thì chứng minh được bằng suy dẫn mạch lạc. Cùng với tính đúng đắn, các phép suy dẫn mạch lạc chứng minh được đúng các dãy suy diễn mạch lạc mà các phép suy dẫn hình học chứng minh được.

## Tính đầy đủ cho các lý thuyết mạch lạc

::: theorem thm:clto-coherent-completeness (Tính đầy đủ cho các lý thuyết mạch lạc) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathbb{T}$ là một lý thuyết mạch lạc, và cho $\varphi \vdash_{\vec{x}} \psi$ là một dãy suy diễn mạch lạc hằng đúng trong mỗi mô hình của $\mathbb{T}$ trong $\mathsf{Set}$. Khi đó $\mathbb{T}$ chứng minh được nó. Nói riêng, nếu $\mathbb{T}$ không có mô hình nào trong $\mathsf{Set}$, thì $\mathbb{T}$ chứng minh được $\top \vdash_{()} \bot$.
:::

::: proof
*Kế hoạch.* Định lý Deligne cho đủ điểm, các điểm là các mô hình trong $\mathsf{Set}$, và phép thử của @prop:gmor-enough-points biến tính hằng đúng tại các điểm thành một phủ.

Theo @thm:gmor-deligne, một tập $\mathcal{P}$ các điểm của $\mathsf{Sh}(\mathcal{C}^{\mathrm{coh}}_{\mathbb{T}}, J^{\mathrm{coh}}_{\mathbb{T}})$ tách các ánh xạ. Tôpô là dưới chính tắc, nên $A_p = p^\ast \mathsf{y}$. Theo @thm:clto-models-functors, $A_p = F_{M_p}$ với một mô hình $M_p$ trong $\mathsf{Set}$, và $A_p\{\vec{x} . \chi\} = [\![ \vec{x} . \chi ]\!]_{M_p}$.

Cho $c = \{\vec{x} . \varphi\}$, và cho $S$ là sàng trên $c$ sinh bởi phép bao hàm của $\{\vec{x} . \varphi \wedge \psi\}$. Mỗi mũi tên của $S$ phân tích qua phép bao hàm này. Vậy theo @eq:gmor-sieve-stalk, $S_p = [\![ \varphi \wedge \psi ]\!]_{M_p}$, và $A_p(c) = [\![ \varphi ]\!]_{M_p}$. Dãy suy diễn là hằng đúng trong $M_p$, nên $S_p = A_p(c)$ với mỗi $p \in \mathcal{P}$. Theo @prop:gmor-enough-points, $S$ phủ $c$. Vậy có một họ hữu hạn trong $S$ mà các ảnh có phép hợp là $\varphi$. Các ảnh này nằm dưới $\varphi \wedge \psi$, nên $\mathbb{T}$ chứng minh được $\varphi \vdash_{\vec{x}} \varphi \wedge \psi$, và do đó $\varphi \vdash_{\vec{x}} \psi$.
:::

Tiên đề chọn đi vào qua định lý Deligne, mà chứng minh của nó dùng tiên đề này ba lần. Với một loại, và khi thêm tiên đề $\top \vdash_{()} \exists x \, \top$, kết quả này cho định lý đầy đủ của Gödel đối với các lý thuyết có các tiên đề là các câu mạch lạc $\forall \vec{x} \, (\varphi \to \psi)$, với một phép suy dẫn mạch lạc thay cho một phép suy dẫn cổ điển. @exr:clto-compactness suy ra định lý compact từ đó.

## Một lý thuyết không có điểm

::: example ex:clto-onto-reals (Một ánh xạ từ N lên các số thực)
Cho $\mathbb{T}$ không có loại nào và có một chữ mệnh đề $p_{n, r}$ cho mỗi $n \in \mathbb{N}$ và $r \in \mathbb{R}$. Các tiên đề của nó là:

1. $\top \vdash \bigvee_{r \in \mathbb{R}} p_{n, r}$ với mỗi $n$;
2. $p_{n, r} \wedge p_{n, s} \vdash \bot$ với mỗi $n$ và $r \ne s$;
3. $\top \vdash \bigvee_{n \in \mathbb{N}} p_{n, r}$ với mỗi $r$.

Trong $\mathsf{Set}$, một chữ mệnh đề là đúng hoặc sai. Theo các tiên đề 1 và 2, một mô hình cho một ánh xạ $g \colon \mathbb{N} \to \mathbb{R}$ với $p_{n, r}$ đúng khi và chỉ khi $g(n) = r$. Theo tiên đề 3, $g$ là ánh xạ lên. Không có ánh xạ như vậy, vì $\mathbb{R}$ không đếm được. Vậy $\mathbb{T}$ không có mô hình nào trong $\mathsf{Set}$, và $\mathsf{Set}[\mathbb{T}]$ không có điểm nào.
:::

Trong một topos $\mathcal{E}$, một chữ mệnh đề có nghĩa là một vật con của $1$. Một mô hình của $\mathbb{T}$ là một họ các phần tử của khung $\operatorname{Sub}(1)$ thỏa mãn các tiên đề ở đó.

::: proposition prop:clto-onto-reals (Một topos không tầm thường và không có điểm nào) {lean="none: chương này không có liên kết với Lean"}
Lý thuyết $\mathbb{T}$ của @ex:clto-onto-reals không chứng minh được $\top \vdash \bot$, và $\mathsf{Set}[\mathbb{T}]$ không tương đương với topos có một vật.
:::

::: proof
*Kế hoạch.* Ta dựng một mô hình trong một topos mà trong đó $0 \not\cong 1$.

Cho $P$ là tập sắp thứ tự bộ phận các ánh xạ bộ phận hữu hạn $q$ từ $\mathbb{N}$ vào $\mathbb{R}$, với $q \le q'$ khi $q$ mở rộng $q'$. Cho $\mathcal{E}$ là topos các bó trên $P$ đối với tôpô trù mật. Theo @ex:lawt-poset-not-not, $\operatorname{Sub}(1)$ là đại số Boole đầy đủ các tập dưới chính quy $U = \neg\neg U$. Phép giao trong đại số này là giao của các tập hợp, còn phép hợp của một họ là $\neg\neg$ của hợp các tập trong họ đó. Một tập dưới $D$ có $\neg\neg D = P$ khi và chỉ khi $D$ trù mật, tức là mỗi $q$ có một mở rộng thuộc $D$.

Đặt $V_{n, r} = \{ q : q(n) = r \}$, một tập dưới. Khi đó $\neg V_{n, r} = \{ q : q(n) \text{ xác định và } q(n) \ne r \}$. Một ánh xạ $q$ nằm ngoài $V_{n, r}$ hoặc có $q(n) \ne r$, hoặc mở rộng được thành một ánh xạ với $q(n) = s \ne r$. Trong cả hai trường hợp $q \notin \neg\neg V_{n, r}$. Vậy $V_{n, r}$ là chính quy. Với tiên đề 1, hợp của các $V_{n, r}$ theo $r$ là tập các $q$ xác định tại $n$, và tập này trù mật. Tiên đề 2 đúng vì $V_{n, r} \cap V_{n, s} = \varnothing$. Với tiên đề 3, hợp theo $n$ là tập các $q$ có $r$ trong tập giá trị. Nó trù mật, vì một ánh xạ hữu hạn mở rộng được tại một điểm mới $n$ với giá trị $r$.

Vậy $\mathcal{E}$ chứa một mô hình, và một cấu xạ hình học $f \colon \mathcal{E} \to \mathsf{Set}[\mathbb{T}]$ phân loại nó. Nếu $\mathsf{Set}[\mathbb{T}]$ là tầm thường, thì ở đó $0 \cong 1$, và $f^\ast$ sẽ cho $0 \cong 1$ trong $\mathcal{E}$. Nhưng tập dưới rỗng là chính quy và khác $P$, vì $P$ chứa ánh xạ rỗng. Vậy $0 \not\cong 1$ trong $\mathcal{E}$. Theo tính đúng đắn, $\mathbb{T}$ không chứng minh được $\top \vdash \bot$.
:::

Theo @thm:clto-coherent-completeness, không có lý thuyết mạch lạc nào hành xử theo cách này. Các phép hợp vô hạn của các tiên đề 1 và 3 là cần thiết.

## Định lý Barr

Một phép toàn ánh hình học $f$ có ảnh ngược trung thành (@def:lawt-surjection). Ta phát biểu một định lý mà không chứng minh. Không có chứng minh nào trong tập sách này dựa vào nó.

::: theorem thm:clto-barr (Định lý Barr) {lean="none: chương này không có liên kết với Lean"}
Với mỗi topos Grothendieck $\mathcal{E}$, có một đại số Boole đầy đủ $B$ và một phép toàn ánh hình học $\mathsf{Sh}(B) \to \mathcal{E}$. Chứng minh có trong [@barr1974].
:::

Cho $f \colon \mathsf{Sh}(B) \to \mathsf{Set}[\mathbb{T}]$ là một phép toàn ánh như vậy. Một hàm tử trung thành bảo toàn các giới hạn hữu hạn thì phản ánh thứ tự của các vật con. Vậy một dãy suy diễn hình học đúng trong mô hình $f^\ast G_{\mathbb{T}}$ thì đúng trong $G_{\mathbb{T}}$, và $\mathbb{T}$ chứng minh được nó. Topos $\mathsf{Sh}(B)$ là Boole, nên logic nội tại của nó là cổ điển. Do đó một dãy suy diễn hình học mà lập luận cổ điển, với các phép hợp trên các tập, chứng minh được từ các tiên đề thì chứng minh được trong logic hình học.

::: check chk:clto-points
1. Mô tả các điểm của topos phân loại vật $[\mathsf{FinSet}, \mathsf{Set}]$.
2. Vì sao chứng minh của @thm:clto-coherent-completeness không dùng được cho lý thuyết của @ex:clto-onto-reals?
:::
