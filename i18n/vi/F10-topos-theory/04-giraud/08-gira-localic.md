---
title: "Các topos đến từ các khung"
source: content/F10-topos-theory/04-giraud/08-gira-localic.md
source_hash: "50ee4080"
translator: agent
reviewed_by: ""
---

Một không gian cho một khung các tập mở, và một khung $L$ cho topos $\mathsf{Sh}(L, J)$ với tôpô hợp của @prop:gtop-join-topology. Những topos nào đến từ các khung? Định lý Giraud trả lời bằng một tập sinh thuộc một loại đặc biệt.

Một vật $U$ của $\mathcal{E}$ là một *vật dưới cuối* (subterminal) nếu ánh xạ $U \to 1$ là một đơn cấu. Khi đó từ mỗi vật có nhiều nhất một ánh xạ vào $U$. Sai khác đẳng cấu, các vật dưới cuối là các phần tử của $\operatorname{Sub}(1)$.

::: definition def:gira-localic (Topos locale) {lean="none: chương này không có liên kết với Lean"}
Một topos Grothendieck là một **topos locale** nếu nó tương đương với $\mathsf{Sh}(L, J)$ với một khung $L$ và tôpô hợp của nó.
:::

::: theorem thm:gira-localic (Các topos locale) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ là một topos Grothendieck.

1. $\operatorname{Sub}(1)$ là một khung. Hợp của một họ là ảnh của tổng các thành viên của họ, và giao của hai thành viên là tích thớ của chúng.
2. $\mathcal{E}$ là một topos locale khi và chỉ khi các vật dưới cuối sinh $\mathcal{E}$. Khi đó $\mathcal{E} \simeq \mathsf{Sh}(\operatorname{Sub}(1), J)$ với tôpô hợp.
:::

::: proof
1. Theo @prop:gira-well-powered, $\operatorname{Sub}(1)$ là một tập, và ta chọn một vật dưới cuối trong mỗi lớp. Cho $(V_i)$ là một họ các vật dưới cuối. Theo @lem:gira-image, ánh xạ $\coprod_i V_i \to 1$ phân tích thành một toàn cấu theo sau bởi một đơn cấu $V \to 1$, và $V$ là vật con nhỏ nhất của $1$ mà mỗi $V_i$ phân tích qua. Vậy $V = \bigvee_i V_i$, và $\operatorname{Sub}(1)$ là một dàn đầy đủ. Tích thớ $U \times V$ của hai vật con của $1$ là giao của chúng. Để chứng minh luật phân phối, kéo lùi toàn cấu $\coprod_i V_i \to V$ theo đơn cấu $U \times V \to V$. Kéo lùi của $V_i$ là $U \times V_i$, theo bổ đề dán (@prop:lim-pasting). Theo (G2) và (G4), kết quả là một toàn cấu $\coprod_i (U \times V_i) \to U \times V$. Vậy $U \wedge \bigvee_i V_i = \bigvee_i (U \wedge V_i)$, và $\operatorname{Sub}(1)$ là một khung.

2. Cho các vật dưới cuối sinh, và cho $\mathcal{G}$ là các vật dưới cuối đã chọn. Giữa hai vật trong chúng có nhiều nhất một ánh xạ, và một ánh xạ $U \to V$ tồn tại khi và chỉ khi $U \le V$. Vậy $\mathcal{C}_{\mathcal{G}}$ là tập sắp thứ tự bộ phận $\operatorname{Sub}(1)$. Một họ $(V_i \to U)$ là toàn cấu đồng thời khi và chỉ khi $\coprod_i V_i \to U$ là một toàn cấu. Theo @lem:gira-image điều này đúng khi và chỉ khi ảnh là $U$, tức là khi $\bigvee_i V_i = U$. Vậy $J_{\mathcal{G}}$ là tôpô hợp, và @thm:gira-giraud cho $\mathcal{E} \simeq \mathsf{Sh}(\operatorname{Sub}(1), J)$.

   Ngược lại, cho $\mathcal{E} \simeq \mathsf{Sh}(L, J)$ với tôpô hợp. Phần tử lớn nhất $\top$ là vật cuối trong $L$, nên $\mathsf{y}(\top)$ là vật cuối trong $\mathsf{PSh}(L)$. Mỗi $\mathsf{y}(a)$ là một vật con của $\mathsf{y}(\top)$, vì $\mathsf{y}(a)(b)$ có một phần tử nếu $b \le a$ và là rỗng trong trường hợp ngược lại. Các bó $\mathbf{a}\,\mathsf{y}(a)$ sinh (@ex:gira-generators). Chúng là các vật dưới cuối, vì $\mathbf{a}$ bảo toàn các giới hạn hữu hạn (@thm:shfs-sheafification) nên giữ nguyên các đơn cấu và vật cuối. Một phép tương đương giữ nguyên các vật dưới cuối và các tập sinh.
:::

Lập luận của chiều ngược lại không dùng luật nào của khung. Với mỗi tập sắp thứ tự bộ phận $P$ có một tôpô $J$, các bó $\mathbf{a}\,\mathsf{y}(p)$ là các vật dưới cuối và sinh. Vậy $\mathsf{Sh}(P, J)$ là một topos locale, và theo phần 2 nó tương đương với phạm trù các bó trên khung $\operatorname{Sub}(1)$, khung này có thể khác $P$.

::: example ex:gira-localic (Topos locale và không phải topos locale)
1. *Một tập.* Cho $I$ là một tập. Phạm trù lát cắt $\mathsf{Set}/I$ tương đương với $\mathsf{Set}^I$, phạm trù các họ tập hợp. Các vật dưới cuối của nó là các tập con của $I$, và các tập con một điểm sinh. Nó là topos các bó trên không gian rời rạc $I$.
2. *Không gian Sierpiński.* Cho $S = \{0, 1\}$ với các tập mở $\varnothing$, $\{1\}$ và $S$. Một bó $F$ có $F(\varnothing) = 1$, và điều kiện bó không cho ràng buộc nào khác. Vậy một bó là một ánh xạ giữa các tập $F(S) \to F(\{1\})$, và $\mathsf{Sh}(S)$ là phạm trù các ánh xạ giữa các tập.
3. *Một nhóm.* Cho $G$ là một nhóm không tầm thường, và cho $\mathcal{E}$ là topos các tập có một tác động trái của $G$. Một $G$-tập dưới cuối là rỗng hoặc là một điểm. Ánh xạ đồng nhất của $G$ và ánh xạ $x \mapsto xg$ với một $g \ne 1$ là hai $G$-ánh xạ khác nhau $G \to G$. Một điểm không có ánh xạ nào đến $G$, nên ánh xạ duy nhất từ một vật dưới cuối vào $G$ là ánh xạ từ $\varnothing$, và nó không tách hai ánh xạ ấy. Vậy $\mathcal{E}$ không phải là topos locale.
4. *Các đồ thị.* Topos các đồ thị không phải là topos locale (@exr:gira-graph-subterminal).
:::

Trong phần 3 các vật sinh $\{G\}$ có nhiều ánh xạ giữa chúng, và site không phải là một tập sắp thứ tự bộ phận. Đây là dấu hiệu đầu tiên cho thấy một topos là nhiều hơn một không gian.

Một ánh xạ liên tục $X \to Y$ cho một ánh xạ khung $\mathsf{Open}(Y) \to \mathsf{Open}(X)$. Với các khung $L$ và $M$, các ánh xạ khung $M \to L$ tương ứng với các cấu xạ hình học $\mathsf{Sh}(L) \to \mathsf{Sh}(M)$, sai khác đẳng cấu. Chương 7 định nghĩa các cấu xạ hình học, và Mục 7.5 chứng minh phát biểu này. Vậy các topos locale cùng các cấu xạ hình học của chúng mang cùng thông tin như các locale của Chương 2 cùng các ánh xạ của chúng. Các locale nằm bên trong các topos giống như các không gian nằm bên trong các locale.

::: check chk:gira-localic
1. Trong topos các bó trên một không gian $X$, các vật dưới cuối là gì, và $\operatorname{Sub}(1)$ là gì?
2. Trong phần 2 của @ex:gira-localic, liệt kê các bó dưới cuối dưới dạng các ánh xạ giữa các tập.
3. Cho $P$ là tập sắp thứ tự bộ phận $\{a, b, c\}$ với $a < c$ và $b < c$, với tôpô tầm thường. Liệt kê các phần tử của $\operatorname{Sub}(1)$ trong $\mathsf{PSh}(P)$.
:::
