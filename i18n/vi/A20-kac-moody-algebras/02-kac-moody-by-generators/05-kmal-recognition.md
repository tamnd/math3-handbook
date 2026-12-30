---
title: "Cách nhận diện đại số"
source: content/A20-kac-moody-algebras/02-kac-moody-by-generators/05-kmal-recognition.md
source_hash: "533a3e45"
translator: agent
reviewed_by: ""
---

Để nhận diện $\mathfrak{g}(A)$, bạn không cần tính $\mathfrak{r}$. Các phần tử sinh, các hệ thức và một tính chất của các iđêan là đủ. Các đại số nửa đơn hữu hạn chiều của A9 là những ví dụ.

Lấy $\mathfrak{sl}_2$ với $h = \operatorname{diag}(1, -1)$, $e = E_{12}$ và $f = E_{21}$. Các phần tử này thỏa các hệ thức của $A = (2)$ với $\mathfrak{h} = \mathbb{C}h$, chúng sinh ra $\mathfrak{sl}_2$, và $\mathfrak{sl}_2$ đơn, nên không có iđêan khác không nào có giao với $\mathfrak{h}$ bằng $0$. Mặt khác, $\mathfrak{r} = 0$ trong $\tilde{\mathfrak{g}}((2)) = \mathfrak{sl}_2$. Mệnh đề sau biến nhận xét này thành một phép thử.

::: proposition prop:kmal-recognition (Nhận diện) {lean="none: planned for Math3/A20/Ch02KacMoody.lean, which is not written yet"}
Cho $A$ là một ma trận phức cỡ $n \times n$ có một thể hiện $(\mathfrak{h}, \Pi, \Pi^\vee)$. Cho $\mathfrak{g}$ là một đại số Lie chứa $\mathfrak{h}$ như một đại số con abel và chứa các phần tử $e_i, f_i$ thỏa các hệ thức @eq:kmal-relations. Giả sử $\mathfrak{h}$ và các $e_i, f_i$ sinh ra $\mathfrak{g}$, và không có iđêan khác không nào của $\mathfrak{g}$ có giao với $\mathfrak{h}$ bằng $0$. Khi đó đồng cấu $\phi\colon \tilde{\mathfrak{g}}(A) \to \mathfrak{g}$, đồng nhất trên các phần tử sinh, có hạt nhân là $\mathfrak{r}$, nên nó cảm sinh một đẳng cấu $\mathfrak{g}(A) \to \mathfrak{g}$.
:::

::: proof
Các hệ thức đúng trong $\mathfrak{g}$, nên $\phi$ tồn tại theo @def:pbw-relations, và nó là toàn ánh vì ảnh của nó chứa các phần tử sinh. Hạt nhân của nó có giao với $\mathfrak{h}$ bằng $0$, vì $\mathfrak{h} \subseteq \mathfrak{g}$. Vậy $\ker\phi \subseteq \mathfrak{r}$. Vì $\phi$ là toàn ánh, $\phi(\mathfrak{r})$ là một iđêan của $\mathfrak{g}$. Lấy $x \in \mathfrak{r}$ sao cho $\phi(x) = h \in \mathfrak{h}$. Khi đó $x - h \in \ker\phi \subseteq \mathfrak{r}$, nên $h \in \mathfrak{r} \cap \mathfrak{h} = 0$. Như vậy $\phi(\mathfrak{r})$ có giao với $\mathfrak{h}$ bằng $0$, nên $\phi(\mathfrak{r}) = 0$ và $\mathfrak{r} \subseteq \ker\phi$.
:::

Bây giờ cho $L$ là một đại số Lie nửa đơn hữu hạn chiều trên $\mathbb{C}$, với một đại số con xuyến tối đại $H$, hệ nghiệm $\Phi$ và cơ sở nghiệm $\alpha_1, \dots, \alpha_n$, như trong A9. Gọi $C = (c_{ij})$ là ma trận Cartan của nó (@def:dynk-cartan-matrix). Chọn $e_i \in L_{\alpha_i}$ và $f_i \in L_{-\alpha_i}$ như trong @prop:dynk-serre-hold, và đặt $h_i = [e_i, f_i]$. Khi đó $\alpha_j(h_i) = c_{ji}$. Theo quy ước @eq:gcmx-entry, phần tử $a_{ij}$ là giá trị của $\alpha_j$ trên đối nghiệm $h_i$, nên ma trận của $L$ trong chương này là $A = C^T$.

::: theorem thm:kmal-finite (Các đại số nửa đơn là đại số Kac-Moody) {lean="none: planned for Math3/A20/Ch02KacMoody.lean, which is not written yet"}
Cho $L$ là một đại số Lie nửa đơn hữu hạn chiều trên $\mathbb{C}$ có ma trận Cartan $C$. Khi đó $L \cong \mathfrak{g}(C^T)$.
:::

::: proof
Kế hoạch: dựng một thể hiện bên trong $L$, lấy các hệ thức từ A9, và chỉ ra rằng mỗi iđêan khác không đều có giao khác không với $H$.

*Một thể hiện.* Đặt $\mathfrak{h} = H$, $\Pi = \{\alpha_1, \dots, \alpha_n\}$ và $\Pi^\vee = \{h_1, \dots, h_n\}$. Các nghiệm sinh ra $H^*$ (@lem:rtsp-root-facts), và mỗi nghiệm là một tổ hợp của cơ sở nghiệm (@def:rsys-base), nên $\Pi$ sinh ra $H^*$. Cơ sở nghiệm là một cơ sở của bao tuyến tính thực $E$ của các nghiệm, và $\dim_{\mathbb{R}} E = \dim_{\mathbb{C}} H$ (@thm:rtsp-euclidean). Vậy $\dim H = n$ và $\Pi$ là một cơ sở của $H^*$. Nếu $\sum_i x_i h_i = 0$ thì $\sum_i c_{ji} x_i = 0$ với mọi $j$, và $\det C > 0$ theo @prop:dynk-det, nên mọi $x_i = 0$. Như vậy $\Pi^\vee$ độc lập tuyến tính. Ngoài ra $\langle h_i, \alpha_j \rangle = c_{ji}$, chính là phần tử $(i, j)$ của $C^T$, và $\dim H = n = 2n - \operatorname{rank} C^T$.

*Các hệ thức và tính sinh.* Theo @prop:dynk-serre-hold, $[e_i, f_j] = \delta_{ij} h_i$, không gian $H$ là abel, và các $e_i, f_i, h_i$ sinh ra $L$. Vì $e_i \in L_{\alpha_i}$ và $f_i \in L_{-\alpha_i}$, ta có $[h, e_i] = \alpha_i(h) e_i$ và $[h, f_i] = -\alpha_i(h) f_i$ với mọi $h \in H$. Chứng minh của @prop:dynk-serre-hold trong A9 không dùng định lý Serre.

*Các iđêan.* Cho $I \neq 0$ là một iđêan của $L$. Đại số $L$ bằng $H \oplus \bigoplus_{\alpha \in \Phi} L_\alpha$ (@prop:rtsp-decomposition), nên @lem:kmal-weight-parts cho thấy $I$ là tổng các phần của nó trong $H$ và trong các $L_\alpha$. Nếu $I \cap H = 0$ thì có một phần $I \cap L_\alpha$ khác không. Khi đó $L_\alpha \subseteq I$, vì $\dim L_\alpha = 1$ theo @thm:rtsp-dim-one. Với $e_\alpha \in L_\alpha$ và $f_\alpha \in L_{-\alpha}$ như trong @thm:rtsp-sl2-of-root, phần tử $h_\alpha = [e_\alpha, f_\alpha]$ nằm trong $I \cap H$, và $h_\alpha \neq 0$ vì $\alpha(h_\alpha) = 2$. Đây là một mâu thuẫn, nên $I \cap H \neq 0$.

Bây giờ @prop:kmal-recognition cho $\mathfrak{g}(C^T) \cong L$.
:::

Chứng minh này không dùng định lý Serre, cũng không dùng định lý đẳng cấu của A9 Chương 9. Vậy ta có một chứng minh đầy đủ rằng $L$ được xác định bởi $C$: hai đại số nửa đơn có cùng ma trận Cartan đều đẳng cấu với $\mathfrak{g}(C^T)$. Chứng minh trong A9 dựa vào định lý Serre, một định lý mà A9 chỉ phát biểu, không chứng minh. Chiều ngược lại, rằng mỗi ma trận kiểu hữu hạn cho một đại số hữu hạn chiều, cần nhóm Weyl và được chứng minh trong Chương 4.

::: pitfall pit:kmal-transpose-order
Ma trận của $L$ trong chương này là $C^T$, không phải $C$. Với $B_n$, $C_n$, $F_4$ và $G_2$, hai ma trận này khác nhau, vì A9 chia cho bình phương độ dài của nghiệm ứng với cột (@pit:gcmx-transpose). Khi bạn so một kết quả của chương này với một bảng của A9, hãy chuyển vị trước.
:::

::: check chk:kmal-recognition

1. @thm:kmal-finite cho ma trận $A$ nào với $L = \mathfrak{sl}_2 \times \mathfrak{sl}_2$?
2. Trong chứng minh của @thm:kmal-finite, $\det C \neq 0$ được dùng ở đâu?
:::
