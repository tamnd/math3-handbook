---
title: "Tóm tắt"
source: content/G14-cohomology-of-schemes/09-hilbert-polynomials/summary.md
source_hash: "c728fce2"
translator: agent
reviewed_by: ""
---

- Với một bó mạch lạc $\mathcal{F}$ trên $\mathbb{P}^n_k$, hàm $\chi(\mathcal{F}(m))$ là một đa thức $P_\mathcal{F}$ có bậc $\dim\operatorname{Supp}\mathcal{F}$ (@thm:hpol-polynomial). Với một lược đồ con đóng $X$, đa thức $P_X$ bằng hàm Hilbert khi $m$ đủ lớn, và hiệu của chúng là một tổng đan dấu của số chiều các nhóm đối đồng điều (@prop:hpol-agreement).
- Một đường cong bậc $d$ có đa thức $dm + 1 - p_a$.
- Với các phân thớ đường $\mathcal{L}_1, \dots, \mathcal{L}_r$ trên một lược đồ riêng, $\chi(\mathcal{F} \otimes \mathcal{L}_1^{z_1} \otimes \dots \otimes \mathcal{L}_r^{z_r})$ là một đa thức theo $z_1, \dots, z_r$ (@thm:hpol-snapper). Các hệ số của nó cho ta các số giao (@prop:hpol-intersection).
- Trên một cơ sở Noether nguyên, một họ trong $\mathbb{P}^n$ là phẳng khi và chỉ khi mọi thớ có cùng một đa thức Hilbert (@thm:hpol-flat). Vậy một giới hạn là đúng ngay khi đa thức của nó đúng (@cor:hpol-limit).
- Mỗi lược đồ con đóng có một suy biến phẳng thành lược đồ con của iđêan khởi đầu của nó, và đa thức Hilbert đếm các đơn thức chuẩn (@thm:hpol-initial).
- Một đường cong nguyên bậc $d$ trên một trường đóng đại số có $p_a \leq \frac{(d-1)(d-2)}{2}$ (@thm:hpol-genus-bound).
- Định lý Macaulay liệt kê mọi đa thức Hilbert (@thm:hpol-macaulay). Số các số hạng trong công thức của ông là một cận cho chỉ số chính quy (@thm:hpol-gotzmann). Ta phát biểu cả hai định lý mà không chứng minh.
- Với $n$ và $P$ cố định, cùng một số $m_0$ là cận cho chỉ số chính quy của mọi $X \subseteq \mathbb{P}^n$ có $P_X = P$ (@thm:hpol-mumford). Vậy mọi $X$ này là các điểm của cùng một đa tạp Grassmann (@cor:hpol-grassmannian).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $P_\mathcal{F}$, $P_X$ | đa thức Hilbert của $\mathcal{F}$ và của $\mathcal{O}_X$ | @sec:hpol-polynomial |
| $H_X$ | hàm Hilbert của $X \subseteq \mathbb{P}^n_k$ | @sec:hpol-polynomial |
| $(\mathcal{L}_1 \cdots \mathcal{L}_n \cdot \mathcal{F})$ | số giao của các phân thớ đường trên $\mathcal{F}$ | @sec:hpol-snapper |
| $\operatorname{in}(I)$ | iđêan khởi đầu của $I$ đối với một thứ tự đơn thức | @sec:hpol-initial |
| $m_0(n, P)$ | một số sao cho bó iđêan của mọi lược đồ con đóng của $\mathbb{P}^n$ có đa thức Hilbert $P$ là $m_0(n, P)$-chính quy | @sec:hpol-bounded |
