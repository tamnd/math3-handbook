---
title: "Tóm tắt"
source: content/T2-algebraic-number-theory/02-norm-trace-discriminant/summary.md
source_hash: "5f500c8a"
translator: agent
reviewed_by: ""
---

- Chuẩn và vết của $\alpha$ là tích và tổng của các ảnh của nó qua các phép nhúng, cả trong một tháp (@prop:nrmd-embeddings). Các số nguyên của $K$ có chuẩn và vết trong $\mathbb{Z}$, và một số nguyên là phần tử khả nghịch khi và chỉ khi chuẩn của nó là $1$ hoặc $-1$ (@prop:nrmd-units).
- Biệt thức của một cơ sở là $\det(\operatorname{Tr}(w_iw_j)) = \det(\sigma_i(w_j))^2$ (@prop:nrmd-square). Một phép đổi cơ sở $P$ nhân nó với $\det(P)^2$ (@prop:nrmd-change).
- Mọi cơ sở nguyên của $K$ có cùng biệt thức, và đó là biệt thức $d_K$ của trường (@def:nrmd-field-discriminant).
- Cơ sở $1, a, \dots, a^{n-1}$ có biệt thức của đa thức tối tiểu $f(x)$ của $a$, bằng $(-1)^{n(n-1)/2}\operatorname{N}(f'(a))$ (@prop:nrmd-power-basis). Với $x^n + ax + b$ có một công thức (@prop:nrmd-trinomial).
- Một dàn có chỉ số $m$ trong $\mathcal{O}_K$ có biệt thức $m^2d_K$ (@thm:nrmd-index). Vậy một cơ sở gồm các số nguyên có biệt thức không có nhân tử bình phương là một cơ sở nguyên (@cor:nrmd-squarefree).
- Nếu $p$ chia hết chỉ số, thì còn thiếu một số nguyên có mẫu số $p$ (@prop:nrmd-test). Phép tìm số đó cho một cơ sở nguyên (@alg:nrmd-basis). Tại một số nguyên tố $p$ mà đa thức là Eisenstein, phép tìm kiếm là không cần thiết (@lem:nrmd-eisenstein).
- Các số nguyên của $\mathbb{Q}(\zeta_p)$ là $\mathbb{Z}[\zeta_p]$ (@ex:nrmd-cyclotomic). Với $\mathbb{Q}(\sqrt[3]{hk^2})$ biệt thức là $-27h^2k^2$ hoặc $-3h^2k^2$, và thặng dư của $hk^2$ modulo $9$ quyết định (@prop:nrmd-pure-cubic).
- Dấu của $d_K$ là $(-1)^{r_2}$ (@prop:nrmd-sign), và $d_K$ là $0$ hoặc $1$ modulo $4$ (@thm:nrmd-stickelberger).
- Nếu $[KL : \mathbb{Q}] = [K : \mathbb{Q}][L : \mathbb{Q}]$ và $d_K$, $d_L$ nguyên tố cùng nhau, thì các tích của hai cơ sở nguyên là một cơ sở nguyên của $KL$ (@thm:nrmd-composite).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{N}_{L/K}(\alpha)$ | chuẩn của $\alpha$ từ $L$ xuống $K$ | @sec:nrmd-norm |
| $\operatorname{Tr}_{L/K}(\alpha)$ | vết của $\alpha$ từ $L$ xuống $K$ | @sec:nrmd-norm |
| $\operatorname{N}(\alpha)$ | chuẩn từ $K$ xuống $\mathbb{Q}$ | @sec:nrmd-norm |
| $\operatorname{Tr}(\alpha)$ | vết từ $K$ xuống $\mathbb{Q}$ | @sec:nrmd-norm |
| $\operatorname{disc}(w_1, \dots, w_n)$ | biệt thức của một cơ sở | @sec:nrmd-basis |
| $d_K$ | biệt thức của trường số $K$, kèm dấu của nó | @sec:nrmd-basis |
| $\operatorname{disc} f$ | biệt thức của đa thức $f(x)$ | @sec:nrmd-polynomial |
| $\operatorname{disc}\mathbb{Z}[a]$ | biệt thức của cơ sở $1, a, \dots, a^{n-1}$ | @sec:nrmd-polynomial |
| $[\mathcal{O}_K : \Lambda]$ | chỉ số của một dàn $\Lambda$ trong $\mathcal{O}_K$ | @sec:nrmd-index |
