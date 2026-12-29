---
title: "Tóm tắt"
source: content/D13-posets-lattices-matroids/10-matroid-duality-minors/summary.md
source_hash: "94cc2304"
translator: agent
reviewed_by: ""
---

- Phần bù của các cơ sở của một matroid $M$ là các cơ sở của matroid đối ngẫu $M^{*}$, với hạng $r^{*}(A) = \lvert A \rvert - r(E) + r(E \setminus A)$, và $M^{**} = M$ (@thm:mdm-dual).
- Các đối mạch, tức là các mạch của $M^{*}$, là các tập tối tiểu có phần tử chung với mọi cơ sở, và cũng là phần bù của các siêu phẳng (@prop:mdm-cocircuits). Trong một đồ thị, chúng là các lát cắt tối tiểu (@prop:mdm-bonds), và với một đồ thị phẳng đã vẽ liên thông $G$, ta có $M(G^{*}) = M(G)^{*}$ (@prop:mdm-plane-dual).
- Phép xóa $M \setminus T$ và phép co $M / T$ đổi chỗ cho nhau qua phép lấy đối ngẫu, chúng giao hoán với nhau, và mỗi minor có dạng $M / C \setminus D$ (@prop:mdm-minors). Các phẳng của $M / e$ tạo thành đoạn gồm các phẳng nằm trên $\operatorname{cl}(\{e\})$ (@prop:mdm-contraction-flats).
- Một đồ thị là phẳng khi và chỉ khi đối ngẫu của matroid chu trình của nó là matroid đồ thị (@thm:mdm-planar).
- Mỗi matroid biểu diễn được có một ma trận $(I_r \mid D)$ (@prop:mdm-standard-form), và $(-D^{\mathsf{T}} \mid I_{n-r})$ biểu diễn đối ngẫu; minor của một matroid biểu diễn được vẫn biểu diễn được (@prop:mdm-representable-dual). Matroid $U_{2,k}$ biểu diễn được trên một trường có $q$ phần tử khi và chỉ khi $k \le q + 1$ (@prop:mdm-line).
- Một matroid là nhị phân khi và chỉ khi mỗi mạch có chung với mỗi đối mạch một số chẵn phần tử, và khi và chỉ khi nó không có minor nào đẳng cấu với $U_{2,4}$ (@thm:mdm-binary). Các matroid đồ thị và các matroid đối đồ thị là chính quy.
- Matroid $F_7$ biểu diễn được trên một trường khi và chỉ khi $1 + 1 = 0$ trong trường đó, còn $F_7^-$ biểu diễn được khi và chỉ khi $1 + 1 \neq 0$ (@prop:mdm-fano). Các matroid biểu diễn được thỏa mãn bất đẳng thức Ingleton (@lem:mdm-ingleton), còn $V_8$ vi phạm bất đẳng thức đó với 16 so với 15, nên $V_8$ không biểu diễn được trên trường nào (@thm:mdm-vamos).
- Các thành phần của một matroid là các lớp của quan hệ “cùng nằm trong một mạch”. Hai matroid $M$ và $M^{*}$ có cùng các thành phần (@prop:mdm-components). Với một matroid liên thông, $M \setminus e$ hoặc $M / e$ vẫn liên thông (@thm:mdm-connected), và với một đồ thị có ít nhất 3 đỉnh, không có khuyên và không có đỉnh cô lập, $M(G)$ liên thông khi và chỉ khi $G$ là 2-liên thông (@prop:mdm-graph-connected).
- Các minor cấm đã được biết đối với các matroid nhị phân, tam phân, chính quy và đồ thị, và trên $\mathbb{F}_4$. Giả thuyết của Rota nói rằng mỗi trường hữu hạn có một danh sách hữu hạn; một chứng minh đã được thông báo năm 2014 (@sec:mdm-frontier).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $G^{*}$, $e^{*}$ | đồ thị đối ngẫu của một đồ thị phẳng đã vẽ $G$ (từ D3), và cạnh của $G^{*}$ cắt cạnh $e$ | @sec:mdm-opening |
| $M^{*}$ | đối ngẫu của matroid $M$; không phải tập sắp thứ tự đối ngẫu $P^{*}$ của các Chương 2, 3 và 5, cũng không phải dàn đối ngẫu $L^{*}$ của Chương 6 | @sec:mdm-dual |
| $r^{*}$ | hàm hạng của $M^{*}$ | @sec:mdm-dual |
| $c(A)$ | số thành phần của đồ thị $(V, A)$ | @sec:mdm-dual |
| $M \setminus T$ | phép xóa $T$ khỏi $M$, tức là thu hẹp của $M$ lên $E \setminus T$ | @sec:mdm-minors |
| $M / T$ | phép co $T$ trong $M$, với hạng $r(A \cup T) - r(T)$ | @sec:mdm-minors |
| $G \setminus e$, $G / e$ | đồ thị bỏ đi cạnh $e$, và đồ thị có cạnh $e$ được co lại thành một điểm | @sec:mdm-minors |
| $\delta(v)$ | tập các cạnh tại đỉnh $v$ | @exr:mdm-whitney |
| $L(M)$ | dàn các phẳng của $M$ | @sec:mdm-minors |
| $(I_r \mid D)$ | một ma trận có $r$ cột đầu tạo thành ma trận đơn vị | @sec:mdm-representations |
| $A^{*}$ | một ma trận có các hàng tạo thành một cơ sở của không gian null của $A$; nó biểu diễn $M[A]^{*}$ | @sec:mdm-representations |
| $C^{*}(b, B)$ | đối mạch cơ bản của $b \in B$ đối với một cơ sở $B$ | @sec:mdm-binary |
| $N_B$ | ma trận trên $\mathbb{F}_2$ của các mạch cơ bản của một cơ sở $B$ | @sec:mdm-binary |
| $U_X$ | bao tuyến tính của các vectơ của các phần tử của một tập $X$ | @sec:mdm-fano-vamos |
| $x \sim y$ | $x = y$, hoặc có một mạch chứa $x$ và $y$ | @sec:mdm-connected |
| $M_1 \oplus M_2$ | tổng trực tiếp của $M_1$ và $M_2$ | @sec:mdm-connected |
| $\lambda(P)$ | $r(P) + r(E \setminus P) - r(E)$, bằng $0$ khi và chỉ khi $P$ là một hợp của các thành phần | @sec:mdm-connected |
| $F_7^{*}$ | đối ngẫu của matroid Fano | @sec:mdm-frontier |
| $o(n)$ | một đại lượng $f(n)$ thỏa mãn $f(n)/n \to 0$ khi $n \to \infty$ | @sec:mdm-frontier |
