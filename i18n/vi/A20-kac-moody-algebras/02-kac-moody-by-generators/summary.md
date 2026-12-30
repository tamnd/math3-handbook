---
title: "Tóm tắt"
source: content/A20-kac-moody-algebras/02-kac-moody-by-generators/summary.md
source_hash: "25206d4c"
translator: agent
reviewed_by: ""
---

- Một thể hiện của một ma trận $A$ cỡ $n \times n$ là một không gian $\mathfrak{h}$ có chiều $2n - \operatorname{rank} A$, cùng các nghiệm độc lập tuyến tính $\alpha_j \in \mathfrak{h}^*$ và các đối nghiệm độc lập tuyến tính $\alpha_i^\vee \in \mathfrak{h}$, sao cho $\langle \alpha_i^\vee, \alpha_j \rangle = a_{ij}$. Thể hiện tồn tại và duy nhất sai khác một đẳng cấu; đẳng cấu ấy duy nhất chỉ khi $\det A \neq 0$ (@prop:kmal-realization).
- Đại số lớn $\tilde{\mathfrak{g}}(A)$ bằng $\tilde{\mathfrak{n}}_- \oplus \mathfrak{h} \oplus \tilde{\mathfrak{n}}_+$, với hai nửa tự do và các không gian trọng hữu hạn chiều, và nó có một iđêan lớn nhất $\mathfrak{r}$ có giao với $\mathfrak{h}$ bằng $0$ (@thm:kmal-big-algebra).
- $\mathfrak{g}(A) = \tilde{\mathfrak{g}}(A)/\mathfrak{r}$ giữ phân tích tam giác, và $\operatorname{mult}\alpha_i = 1$. Phép đối hợp Chevalley cho $\operatorname{mult}(-\alpha) = \operatorname{mult}\alpha$ (@def:kmal-kac-moody).
- Một phần tử của $\mathfrak{n}_+$ giao hoán với mọi $f_i$ thì bằng $0$ (@lem:kmal-vacuum). Tâm là hạt nhân chung của các $\alpha_i$ trong $\mathfrak{h}$, có chiều $n - \operatorname{rank} A$ (@prop:kmal-centre).
- Các phần tử sinh thỏa các hệ thức, cùng điều kiện không có iđêan khác không nào có giao với $\mathfrak{h}$ bằng $0$, nhận diện được $\mathfrak{g}(A)$ (@prop:kmal-recognition). Một đại số nửa đơn có ma trận Cartan $C$ của A9 là $\mathfrak{g}(C^T)$ (@thm:kmal-finite).
- Với một ma trận Cartan suy rộng, các hệ thức Serre đúng (@thm:kmal-serre), và $\operatorname{ad} e_i$, $\operatorname{ad} f_i$ lũy linh địa phương (@prop:kmal-locally-nilpotent).
- Với $A$ không phân tích được, một iđêan hoặc chứa $\mathfrak{g}'(A)$, hoặc nằm trong tâm (@prop:kmal-ideals), nên $\mathfrak{g}(A)$ đơn khi và chỉ khi có thêm $\det A \neq 0$ (@cor:kmal-simple).
- Ở mỗi bậc, @lem:kmal-vacuum đưa bội về hạng của một ma trận gồm các móc với các $e_j$, và một chương trình tính hạng ấy một cách chính xác (@sec:kmal-examples).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $(\mathfrak{h}, \Pi, \Pi^\vee)$ | một thể hiện, với $\Pi = \{\alpha_i\}$ và $\Pi^\vee = \{\alpha_i^\vee\}$ | @sec:kmal-realization |
| $\Pi^\vee$ | các đối nghiệm đơn $\alpha_1^\vee, \dots, \alpha_n^\vee$ của một thể hiện | @sec:kmal-realization |
| $Q$ | dàn nghiệm $\sum_i \mathbb{Z}\alpha_i$ | @sec:kmal-realization |
| $Q_+$ | các phần tử của $Q$ có mọi hệ số $\ge 0$ | @sec:kmal-realization |
| $d$, $K$ | với một ma trận afin không phân tích được, phần tử thêm vào của $\mathfrak{h}$ và phần tử tâm | @sec:kmal-realization |
| $\tilde{\mathfrak{g}}(A)$, $\tilde{\mathfrak{n}}_\pm$ | đại số lớn và hai nửa tự do của nó | @sec:kmal-big |
| $\operatorname{ht}(\alpha)$ | chiều cao $\sum_i k_i$ của $\alpha = \sum_i k_i\alpha_i$ | @sec:kmal-big |
| $\mathfrak{r}$ | iđêan lớn nhất của $\tilde{\mathfrak{g}}(A)$ có giao với $\mathfrak{h}$ bằng $0$ | @sec:kmal-big |
| $\mathfrak{g}(A)$ | đại số Lie của $A$, là đại số Kac-Moody khi $A$ là một ma trận Cartan suy rộng | @sec:kmal-algebra |
| $\mathfrak{n}_\pm$ | các đại số con sinh bởi các $e_i$ và bởi các $f_i$, ảnh của $\tilde{\mathfrak{n}}_\pm$ | @sec:kmal-algebra |
| $\mathfrak{g}_\alpha$, $\operatorname{mult}(\alpha)$ | không gian nghiệm của $\alpha$ và chiều của nó | @sec:kmal-algebra |
| $\Delta$ | tập các nghiệm của $\mathfrak{g}(A)$ | @sec:kmal-algebra |
| $\Delta_\pm$ | các nghiệm dương và các nghiệm âm | @sec:kmal-algebra |
| $\omega$ | phép đối hợp Chevalley | @sec:kmal-algebra |
| $\mathfrak{c}$ | tâm của $\mathfrak{g}(A)$ | @sec:kmal-algebra |
| $\mathfrak{h}'$, $\mathfrak{g}'(A)$ | bao tuyến tính của các đối nghiệm, và đại số dẫn xuất | @sec:kmal-algebra |
| $x_k$ | móc $(\operatorname{ad} e_i)^k e_j$ | @sec:kmal-serre |
