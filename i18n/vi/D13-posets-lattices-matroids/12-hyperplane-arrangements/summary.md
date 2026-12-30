---
title: "Tóm tắt"
source: content/D13-posets-lattices-matroids/12-hyperplane-arrangements/summary.md
source_hash: "acc2382f"
translator: agent
reviewed_by: ""
---

- Ba đường thẳng trong mặt phẳng có bốn vị trí. Tập sắp thứ tự các giao của chúng cùng hàm Möbius của nó cho một đa thức. Giá trị của đa thức tại $t = -1$ là số phần, và giá trị của nó tại một số nguyên tố $p$ đếm các điểm của $\mathbb{F}_p^2$ không nằm trên đường thẳng nào (@sec:har-opening).
- Một sắp xếp siêu phẳng là một tập hữu hạn các siêu phẳng của $\mathbb{K}^n$. Nó là sắp xếp tâm nếu các siêu phẳng có một điểm chung, và là sắp xếp cốt yếu nếu các vectơ pháp tuyến sinh ra $\mathbb{K}^n$ (@def:har-arrangement). Nó ở vị trí tổng quát nếu bất kỳ $k \le n$ siêu phẳng nào trong số đó cũng có giao với số chiều $n - k$, và không có $n + 1$ siêu phẳng nào có điểm chung (@def:har-general-position). Mỗi sắp xếp có hạng $r$ có một dạng cốt yếu trong $\mathbb{K}^r$ (@prop:har-essential).
- Tập sắp thứ tự các giao $L(\mathcal{A})$ được sắp theo quan hệ bao hàm ngược. Mọi đoạn của nó là dàn hình học. Với một sắp xếp tâm, nó đẳng cấu với dàn các phẳng của matroid vectơ của các vectơ pháp tuyến (@def:har-intersection-poset, @prop:har-geometric).
- Đa thức đặc trưng là $\chi(\mathcal{A}, t) = \sum_x \mu(x) t^{\dim x}$ (@def:har-characteristic). Nó bằng tổng Whitney theo các tập con tâm (@prop:har-whitney), nó thỏa mãn $\chi(\mathcal{A}) = \chi(\mathcal{A}') - \chi(\mathcal{A}'')$ với phép xóa và phép hạn chế (@thm:har-recursion), và khi chuyển sang nón, nó được nhân với $t - 1$ (@prop:har-cone).
- Với một sắp xếp trên $\mathbb{Q}$ có các phương trình với hệ số nguyên, và với mỗi số nguyên tố $p$ không chia hết một số $N$ được chỉ rõ, số điểm của $\mathbb{F}_p^n$ không nằm trên siêu phẳng rút gọn nào là $\chi(\mathcal{A}, p)$. Đây là phương pháp trường hữu hạn (@thm:har-finite-field).
- Sắp xếp của đồ thị $G$ có tập sắp thứ tự các giao là dàn lát cắt $L_G$ và có đa thức đặc trưng là đa thức sắc độ. Sắp xếp bện có $L \cong \Pi_n$ và $\chi = t(t - 1) \cdots (t - n + 1)$ (@def:har-graphical, @prop:har-graphical).
- Các cách xếp chỗ quanh một bàn tròn cho $\chi(\mathcal{S}_n, t) = t (t - n)^{n-1}$ với sắp xếp Shi và $t (t - n - 1) \cdots (t - 2n + 1)$ với sắp xếp Catalan (@thm:har-shi, @prop:har-catalan).
- Một xích môđula của $L(\mathcal{A})$ tách $\chi$ thành các nhân tử $t - e_i$, và các đồ thị dây cung cho các xích như vậy (@thm:har-supersolvable). Theo định lý Terao, các sắp xếp tự do cũng có các nhân tử như vậy (@thm:har-terao). Giả thuyết Terao phát biểu rằng, với một trường cố định, tính tự do chỉ phụ thuộc vào $L(\mathcal{A})$. Một bản thảo tháng 11 năm 2026 tuyên bố có một phản ví dụ trên trường có $121$ phần tử (@sec:har-supersolvable).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $a_H$, $b_H$ | vectơ pháp tuyến và hằng số của phương trình $a_H \cdot x = b_H$ được chọn cho $H$ | @sec:har-arrangements |
| $\mathcal{A}$ | một sắp xếp siêu phẳng trong $\mathbb{K}^n$ | @sec:har-arrangements |
| $\bigcap \mathcal{B}$ | giao của các siêu phẳng thuộc $\mathcal{B}$, với $\bigcap \emptyset = \mathbb{K}^n$ | @sec:har-arrangements |
| $\operatorname{rank} \mathcal{B}$ | số chiều của bao tuyến tính của các vectơ pháp tuyến của $\mathcal{B}$ | @sec:har-arrangements |
| $A_{\mathcal{B}}$, $b_{\mathcal{B}}$ | ma trận có các hàng $a_H$ với $H \in \mathcal{B}$, và cột có các phần tử $b_H$ với $H \in \mathcal{B}$ | @sec:har-arrangements |
| $\mathcal{A} \times \mathcal{B}$ | tích của hai sắp xếp | @sec:har-arrangements |
| $W$, $U$, $\varphi$ | không gian null chung của các vectơ pháp tuyến, một phần bù của nó, và một song ánh tuyến tính $\mathbb{K}^r \to U$ | @sec:har-arrangements |
| $H^{e}$, $\mathcal{A}^{e}$ | một siêu phẳng của một dạng cốt yếu, và dạng cốt yếu đó | @sec:har-arrangements |
| $L(\mathcal{A})$ | tập sắp thứ tự các giao, sắp theo quan hệ bao hàm ngược | @sec:har-intersections |
| $\mathcal{A}_x$ | các siêu phẳng của $\mathcal{A}$ chứa $x$ | @sec:har-intersections |
| $\rho(x)$ | hạng $n - \dim x$ của $x$ trong $L(\mathcal{A})$ | @sec:har-intersections |
| $\mu(x)$ | giá trị Möbius $\mu(\hat{0}, x)$ trong $L(\mathcal{A})$ | @sec:har-intersections |
| $\chi(\mathcal{A}, t)$ | đa thức đặc trưng của $\mathcal{A}$ | @sec:har-intersections |
| $\mathcal{A}'$, $\mathcal{A}''$ | hai sắp xếp mà phép xóa và phép hạn chế tại một siêu phẳng $H$ cho ra | @sec:har-recursion |
| $\psi$ | một song ánh afin từ $\mathbb{K}^{n-1}$ lên $H$ | @sec:har-recursion |
| $c_K$ | vectơ pháp tuyến của siêu phẳng $\psi^{-1}(K \cap H)$ của $\mathbb{K}^{n-1}$ | @sec:har-recursion |
| $\mathcal{A}'_H$, $\pi(K)$ | các $K \in \mathcal{A}'$ cắt $H$, và siêu phẳng $\psi^{-1}(K \cap H)$ của $\mathcal{A}''$ | @sec:har-recursion |
| $c\mathcal{A}$, $cH$, $H_0$ | nón, nón trên một siêu phẳng, và siêu phẳng $x_{n+1} = 0$ | @sec:har-recursion |
| $\bar{a}_H$, $\bar{b}_H$, $H_p$ | các số dư của $a_H$ modulo $p$, số dư của $b_H$ modulo $p$, và siêu phẳng rút gọn của $\mathbb{F}_p^n$ | @sec:har-finite-field |
| $m_{\mathcal{B}}$, $m'_{\mathcal{B}}$, $N$ | các định thức con khác không được chọn, và tích của chúng, tích này cho biết các số nguyên tố xấu | @sec:har-finite-field |
| $\mathcal{A}_p$, $\mathcal{B}_p$ | sắp xếp rút gọn trong $\mathbb{F}_p^n$, và tập con rút gọn của một tập con $\mathcal{B}$ | @sec:har-finite-field |
| $\mathcal{A}_G$ | sắp xếp của một đồ thị $G$ | @sec:har-graphs |
| $\mathcal{B}_n$ | sắp xếp bện trong $\mathbb{K}^n$ | @sec:har-graphs |
| $\mathcal{S}_n$, $\mathcal{C}_n$ | sắp xếp Shi và sắp xếp Catalan trong $\mathbb{Q}^n$ | @sec:har-deformations |
| $\alpha$, $s_k$, $B_k$ | ghế của người $1$, các ghế trống và các khối của một cách xếp chỗ | @sec:har-deformations |
| $e_i$ | số siêu phẳng chứa $x_i$ mà không chứa $x_{i-1}$, trong một xích môđula | @sec:har-supersolvable |
| $\mathbb{K}[x]$, $\alpha_H$ | vành các đa thức theo $x_1, \dots, x_n$, và đa thức bậc nhất $a_H \cdot x$ | @sec:har-supersolvable |
| $D(\mathcal{A})$ | môđun gồm các bộ $(p_1, \dots, p_n)$ tương thích với mỗi $H$ | @sec:har-supersolvable |
