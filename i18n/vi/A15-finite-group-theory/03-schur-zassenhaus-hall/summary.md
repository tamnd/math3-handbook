---
title: "Tóm tắt"
source: content/A15-finite-group-theory/03-schur-zassenhaus-hall/summary.md
source_hash: "383582e1"
translator: agent
reviewed_by: ""
---

- Cho $N \trianglelefteq G$ là abel với $|N|$ nguyên tố cùng nhau với $|G : N|$. Việc lấy trung bình trên các lớp kề cho một phần bù, và mọi phần bù liên hợp với nhau bởi các phần tử của $N$ (@thm:schz-abelian).
- Một $p$-nhóm con chuẩn tắc abel có một phần bù trong $G$ khi và chỉ khi nó có một phần bù trong một $p$-nhóm con Sylow của $G$ (@thm:schz-gaschutz).
- Mọi nhóm con chuẩn tắc $N$ với $|N|$ nguyên tố cùng nhau với $|G : N|$ đều có một phần bù. Nếu $N$ hoặc $G/N$ giải được, mọi phần bù liên hợp với nhau. Theo định lý cấp lẻ, giả thiết này luôn đúng (@thm:schz-existence, @thm:schz-conjugacy).
- Cho $A$ tác động lên $G$ bằng một tác động nguyên tố cùng nhau, với $A$ hoặc $G$ giải được. Khi đó $A$ giữ cố định một điểm trong mỗi $G$-tập bắc cầu tương thích, và có các nhóm con Sylow $A$-bất biến. Các điểm bất động nâng được từ các thương lên, và $G = [G, A]\,C_G(A)$ (@lem:schz-glauberman, @thm:schz-coprime-action, @cor:schz-abelian-split).
- Trong một nhóm giải được, các $\pi$-nhóm con Hall tồn tại với mỗi $\pi$. Chúng liên hợp với nhau, và mỗi $\pi$-nhóm con nằm trong một trong số chúng (@thm:schz-hall).
- Một nhóm có một $p$-phần bù với mỗi số nguyên tố $p$ thì giải được (@lem:schz-three-subgroups, @thm:schz-converse).
- Một nhóm giải được có một hệ các nhóm con Sylow $P_i$ sao cho $P_iP_j = P_jP_i$ với mọi $i$ và $j$, và hai hệ như thế liên hợp với nhau. Nó cũng có đúng một lớp liên hợp các nhóm con lũy linh là chuẩn hóa tử của chính chúng (@thm:schz-sylow-system, @thm:schz-carter).
- Một nhóm là siêu giải được khi và chỉ khi các nhân tử chính của nó có cấp nguyên tố, và khi và chỉ khi các nhóm con tối đại của nó có chỉ số nguyên tố (@prop:schz-chief-prime, @thm:schz-huppert).
- Các phần bù của một nhóm con chuẩn tắc abel sơ cấp là các nghiệm của một hệ tuyến tính trên $\mathbb{F}_p$. Giải một hệ cho mỗi nhân tử chính cho ta một nhóm con Hall (@prop:schz-linear, @alg:schz-hall).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\pi$, $\pi'$ | một tập các số nguyên tố, và tập tất cả các số nguyên tố còn lại | @sec:schz-opening |
| $d(S, T)$ | tích của các thương $st^{-1}$ với hai hệ đại diện | @sec:schz-abelian |
| $a(g)$ | ảnh của $g \in G$ dưới tự đẳng cấu ứng với $a \in A$ | @sec:schz-coprime |
| $C_G(A)$ | nhóm con gồm các phần tử của $G$ mà $A$ giữ cố định | @sec:schz-coprime |
| $[g, a]$, $[G, A]$ | phần tử $g\,a(g)^{-1}$, và nhóm con sinh bởi các phần tử này | @sec:schz-coprime |
| $\mathcal{X}_i$ | tập các $p_i$-phần bù của một nhóm giải được | @sec:schz-systems |
| $g \cdot v$ | ảnh $gvg^{-1}$ của một vectơ $v$ trong một nhóm con chuẩn tắc abel sơ cấp | @sec:schz-computing |
