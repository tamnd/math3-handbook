---
title: "Tóm tắt"
source: content/D13-posets-lattices-matroids/09-geometric-lattices/summary.md
source_hash: "b22b941a"
translator: agent
reviewed_by: ""
---

- Các phẳng của matroid chu trình của $K_4$ và các phân hoạch của tập $\{1, 2, 3, 4\}$ lập thành hai thứ tự đẳng cấu. Ánh xạ cho mỗi tập cạnh tương ứng với phân hoạch thành các thành phần liên thông của nó (@sec:glt-opening).
- Các phẳng của một matroid $M$, sắp theo quan hệ bao hàm, lập thành dàn các phẳng $L(M)$ (@def:glt-lattice-of-flats). Một dàn hình học là một dàn hữu hạn vừa nửa môđula vừa là dàn nguyên tử (@def:glt-geometric).
- Mỗi dàn các phẳng là dàn hình học, và mỗi dàn hình học $L$ là dàn các phẳng của matroid đơn $M_L$ trên các nguyên tử của nó. Vậy các matroid đơn và các dàn hình học tương ứng một đối một với nhau (@thm:glt-correspondence). Cả hai luật của một dàn hình học đều cần thiết (@pit:glt-two-laws).
- Dàn Boole, dàn lát cắt $L_G$ của một đa đồ thị, dàn phân hoạch $\Pi_n$, dàn các không gian con $L_n(p)$ và dàn các không gian con afin của $\mathbb{F}_p^n$ là các dàn các phẳng (@def:glt-bond-lattice, @prop:glt-examples). Mỗi đoạn của một dàn hình học là dàn hình học (@prop:glt-intervals).
- Các số Whitney $W_k$ đếm các phần tử có hạng $k$, và mỗi số $w_k$ là tổng của các giá trị $\mu(\hat{0}, x)$ theo các phần tử $x$ có hạng $k$. Đa thức đặc trưng là $\chi(L, t) = \sum_k w_k t^{r-k}$ (@def:glt-characteristic).
- Đa thức đặc trưng của một matroid là một tổng có dấu theo mọi tập con (@prop:glt-subsets). Với một đồ thị, $P(G, t) = t^{c} \chi(M(G), t)$, nên đa thức sắc độ là một đa thức của dàn các phẳng (@prop:glt-chromatic). Quy tắc xóa và co cũng áp dụng được cho $\chi$ (@eq:glt-deletion-contraction).
- Cố định một thứ tự toàn phần trên $E$. Một mạch khuyết là một mạch đã bỏ đi phần tử nhỏ nhất. Các hệ số của $\chi(M, t)$ đếm các tập NBC, với dấu xen kẽ (@def:glt-broken-circuit, @thm:glt-broken-circuits). Vậy dấu của các số $w_k$ xen kẽ, không số $w_k$ nào bằng $0$, và $(-1)^{r(F)} \mu(F)$ đếm các tập NBC có bao đóng $F$ (@cor:glt-nbc-mobius).
- Một phần tử môđula $x$ thỏa mãn đẳng thức về hạng với mọi phần tử (@def:glt-modular-flat). Khi đó $\chi([\hat{0}, x], t)$ chia hết $\chi(L, t)$ (@thm:glt-modular-factor). Nếu $x$ là môđula trong $L$, thì mỗi phần tử môđula của $[\hat{0}, x]$ là môđula trong $L$ (@lem:glt-transitive).
- Một dàn siêu giải được có một xích tối đại gồm các phần tử môđula, và đa thức đặc trưng của nó có các nghiệm nguyên dương $e_1, \dots, e_r$ (@def:glt-supersolvable, @cor:glt-supersolvable). Một đồ thị dây cung cho một dàn siêu giải được, và đa thức sắc độ của nó là $\prod (t - d_i)$ (@prop:glt-chordal).
- Một dàn hình học có một hoán vị $\tau$ sao cho $x \vee \tau(x) = \hat{1}$ với mọi $x$ (@lem:glt-permutation). Hoán vị đó gửi các hạng thấp vào các hạng cao, nên $W_1 + \dots + W_k \le W_{r-k} + \dots + W_{r-1}$ (@thm:glt-levels). Số đường thẳng của một matroid đơn có hạng 3 không ít hơn số điểm của nó (@cor:glt-lines).
- Các số $\lvert w_k \rvert$ là lõm lôgarit (@thm:glt-log-concave), và $W_k \le W_{r-k}$ với $k \le r/2$ (@thm:glt-top-heavy). Cả hai định lý đều được chứng minh từ năm 2015 trở về sau, và chương này phát biểu chúng mà không chứng minh.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\pi(F)$ | phân hoạch của tập đỉnh thành các thành phần liên thông của đồ thị có tập cạnh $F$ | @sec:glt-opening |
| $E(\sigma)$ | tập gồm các cạnh có hai đầu mút nằm trong cùng một khối của phân hoạch $\sigma$ | @sec:glt-opening |
| $L(M)$ | dàn các phẳng của một matroid $M$, sắp theo quan hệ bao hàm | @sec:glt-flats |
| $\operatorname{At}(L)$ | tập các nguyên tử của một dàn hữu hạn $L$ | @sec:glt-flats |
| $\operatorname{At}_x$ | tập các nguyên tử $a$ của $L$ có $a \le x$ | @sec:glt-flats |
| $M_L$ | matroid đơn trên các nguyên tử của một dàn hình học $L$, trong đó hạng của một tập $S$ là $\rho(\bigvee S)$ | @sec:glt-flats |
| $L_G$ | dàn lát cắt của một đa đồ thị $G$: các phân hoạch của tập đỉnh thành các khối liên thông | @sec:glt-examples |
| $L_n(p)$ | dàn các không gian con của $\mathbb{F}_p^n$ | @sec:glt-examples |
| $A_n(p)$ | matroid trên các điểm của $\mathbb{F}_p^n$ có các phẳng là các không gian con afin và $\emptyset$ | @sec:glt-examples |
| $\mu(x)$ | giá trị $\mu(\hat{0}, x)$ của hàm Möbius của một dàn hữu hạn | @sec:glt-characteristic |
| $W_k$ | số Whitney loại hai: số phần tử có hạng $k$ | @sec:glt-characteristic |
| $w_k$ | số Whitney loại một: tổng của $\mu(x)$ theo các phần tử $x$ có hạng $k$ | @sec:glt-characteristic |
| $\chi(L, t)$ | đa thức đặc trưng $\sum_{x} \mu(x) \, t^{r - \rho(x)}$ của một dàn hình học $L$ | @sec:glt-characteristic |
| $\chi(M, t)$ | đa thức đặc trưng của một matroid: $\chi(L(M), t)$, hoặc $0$ nếu $M$ có một phần tử khuyên | @sec:glt-characteristic |
| $N_k$ | số tập NBC có $k$ phần tử | @sec:glt-broken-circuits |
| $A_{>e}$ | tập gồm các phần tử của $A$ đứng sau $e$ theo thứ tự của $E$ | @sec:glt-broken-circuits |
| $D(A)$ | tập gồm các phần tử $e$ có $e \in \operatorname{cl}(A_{>e})$ | @sec:glt-broken-circuits |
| $e_i$ | số nguyên tử nằm dưới $x_i$ và không nằm dưới $x_{i-1}$ trong một xích môđula | @sec:glt-modular-flats |
| $d_i$ | số đỉnh kề với $v_i$ trong số $v_{i+1}, \dots, v_n$ theo một thứ tự khử hoàn hảo | @sec:glt-modular-flats |
| $\tau$ | một hoán vị của một dàn hình học sao cho $x \vee \tau(x) = \hat{1}$ với mọi $x$ | @sec:glt-levels |
| $Z$ | ma trận với $Z_{xy} = 1$ nếu $x \vee y = \hat{1}$ và $Z_{xy} = 0$ trong trường hợp còn lại | @sec:glt-levels |
