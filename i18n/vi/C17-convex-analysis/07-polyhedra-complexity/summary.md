---
title: "Tóm tắt"
source: content/C17-convex-analysis/07-polyhedra-complexity/summary.md
source_hash: "afae6d73"
translator: agent
reviewed_by: ""
---

- Một mặt của một tập đa diện $P = \{ x : A x \le b \}$ là tập rỗng hoặc tập các điểm cực tiểu của một hàm tuyến tính trên $P$. Với $P$ khác rỗng, mỗi mặt khác rỗng $F$ là $F_{I(F)}$ và có số chiều $n - \operatorname{rank} A_{I(F)}$. Một điểm của $P$ là một đỉnh khi các hàng chặt tại nó có hạng $n$, và hai đỉnh kề nhau khi các hàng chặt chung của chúng có hạng $n - 1$ (@def:lpcx-face, @prop:lpcx-faces). Nếu $P$ có số chiều $n$ và hệ không thừa, thì các hàng ứng với các mặt tối đa (@prop:lpcx-facets).
- Nếu $A x \le b$ có nghiệm, thì $c^{\mathsf T} x \le \delta$ đúng với mọi nghiệm của nó khi và chỉ khi $c = A^{\mathsf T} y$ và $b^{\mathsf T} y \le \delta$ với một $y \ge 0$ nào đó (@thm:lpcx-affine-farkas). Cho một bài toán quy hoạch ở dạng chuẩn và bài toán đối ngẫu của nó đều có điểm chấp nhận được. Khi đó có một cặp tối ưu với $x + s > 0$, và từ đó có phân hoạch tối ưu $B$, $N$ của các biến (@def:lpcx-strict-complementarity, @thm:lpcx-goldman-tucker).
- Với $P = \{ z : A z \le b \}$ khác rỗng và mỗi $x$, $d(x, P) \le H(A) \lVert (A x - b)_+ \rVert$, trong đó $H(A)$ là giá trị lớn nhất của $1/\sigma_{\min}(A_J)$ trên các tập khác rỗng $J$ gồm các hàng độc lập. Số $H(A)$ không phụ thuộc vào $b$ (@def:lpcx-hoffman, @thm:lpcx-hoffman).
- Cho $A x \le b$ là hữu tỉ với độ dài bit $L$, và $L_0 = L - 2 m (n + 1)$. Mỗi đỉnh có dạng $\alpha/\beta$ với các số nguyên có giá trị tuyệt đối nhỏ hơn $2^{L_0}$, và nếu $P \ne \emptyset$, thì $P$ có một điểm như vậy (@def:lpcx-bit-size, @lem:lpcx-vertex-bits). Với $\varepsilon = 2^{-2L}$, hệ $A x \le b + \varepsilon \mathbf{1}$ có nghiệm khi và chỉ khi $A x \le b$ có nghiệm, và khi đó tập nghiệm của nó chứa một hình cầu bán kính $2^{-3L}$ nằm trong $B(0, 2^L)$ (@lem:lpcx-relaxation).
- Với một ellipsoid $E(z, Q)$ trong $\mathbb{R}^n$ với $n \ge 2$ và $c \ne 0$, ellipsoid $E(z', Q')$ của @eq:lpcx-update chứa $\{ x \in E : c^{\mathsf T} x \le c^{\mathsf T} z \}$, và tỉ số thể tích nhỏ hơn $e^{-1/(2(n + 1))}$ (@lem:lpcx-half-ellipsoid). Với một hệ hữu tỉ có $n \ge 1$ ẩn và độ dài bit $L$, $6 n (n + 1) L$ bước với số học chính xác quyết định được hệ có nghiệm hay không. Nếu hệ có nghiệm, thì nhiều nhất $m + 1$ lần chạy trên các hệ có độ dài bit nhiều nhất $2L$, cùng với phép khử Gauss, tìm ra một nghiệm hữu tỉ (@thm:lpcx-khachiyan). Với dữ liệu hữu tỉ có độ dài bit $L$, phương pháp quyết định được bài toán $\max \{ c^{\mathsf T} x : A x \le b \}$ không chấp nhận được, không bị chặn, hay đạt được giá trị lớn nhất. Nó tìm ra $x$ và $y$ tối ưu, và số phép toán và phép khai căn của nó là đa thức theo $L$ (@cor:lpcx-optimization). Phương pháp có làm tròn được phát biểu mà không chứng minh (@thm:lpcx-rounded).
- Cho $P$ là một tập đa diện có một đỉnh. Nếu $c^{\mathsf T} x$ bị chặn trên trên $P$, thì mỗi đỉnh không phải là điểm cực đại có một đỉnh kề tốt hơn, nên $G(P)$ liên thông (@lem:lpcx-connected). $\Delta(d, n)$ là đường kính lớn nhất của một tập đa diện số chiều $d$ trong $\mathbb{R}^d$ có một đỉnh và có nhiều nhất $n$ mặt tối đa, và các tập đa diện đơn đạt giá trị này (@def:lpcx-diameter, @prop:lpcx-simple). Với $d \ge 2$, $\Delta(d, n) \le \Delta(d - 1, n - 1)$ nếu $d < n < 2d$, và $\Delta(d, n) \le \Delta(d - 1, n - 1) + 2 \Delta(d, \lfloor n/2 \rfloor) + 2$ nếu $d \le \lfloor n/2 \rfloor$ (@lem:lpcx-recursion). Với $1 \le d \le n$, $\Delta(d, n) \le (n - d)^{\log_2 d}$, và $\Delta(2, n) = n - 2$ với $n \ge 2$ (@thm:lpcx-diameter).
- Cho $P$ là một đa diện lồi $0/1$. Khi đó $\delta(P) \le \dim P$, và $\delta(P) \le n - d$ nếu $\dim P = d$ và $P$ có $n$ mặt tối đa (@prop:lpcx-zero-one).
- Một đa diện con thoi số chiều $d$ là một đa diện lồi số chiều $d$ trong $\mathbb{R}^d$ có hai đỉnh, gọi là các đỉnh mút, sao cho mỗi mặt tối đa chứa đúng một trong hai đỉnh đó. Độ dài của nó là khoảng cách giữa hai đỉnh mút (@def:lpcx-spindle). Một đa diện con thoi số chiều $d$ có $n > 2d$ mặt tối đa và độ dài $l$ cho một đa diện con thoi số chiều $d + 1$ có $n + 1$ mặt tối đa và độ dài ít nhất $l + 1$, bằng một phép nghiêng, một hình nêm và một phép cắt (@lem:lpcx-cut, @lem:lpcx-wedge, @lem:lpcx-step). Vậy một đa diện con thoi số chiều $d$ có $n$ mặt tối đa và độ dài $l$ cho một đa diện con thoi số chiều $n - d$ có $2n - 2d$ mặt tối đa và độ dài ít nhất $l + n - 2d$ (@thm:lpcx-d-step).
- Nếu một đa diện con thoi số chiều $d$ có $n$ mặt tối đa có độ dài $l > d$, thì có một đa diện lồi số chiều $n - d$ có $2n - 2d$ mặt tối đa và đường kính vượt quá cận Hirsch. Có một đa diện con thoi số chiều $5$ có $48$ mặt tối đa và độ dài $6$, nên có một đa diện lồi số chiều $43$ có $86$ mặt tối đa và đường kính ít nhất $44$ (@cor:lpcx-hirsch-fails).
- Chỉ phát biểu: có một thuật toán đa thức cho $\max \{ c^{\mathsf T} x : A x \le b \}$ với dữ liệu hữu tỉ, mà số phép toán số học của nó bị chặn bởi một đa thức theo $\operatorname{size}(A)$ (@thm:lpcx-tardos). Cho $n > d \ge 3$, và làm nhiễu dữ liệu bằng nhiễu Gauss có độ lớn tương đối $\sigma$. Khi đó kỳ vọng của số bước của phương pháp đơn hình đỉnh bóng hai pha không vượt quá một đa thức theo $d$, $n$ và $1/\min(\sigma, \sigma_0)$ (@thm:lpcx-smoothed).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $I(x)$ | các hàng chặt tại một điểm $x$; với một tập $F$, các hàng chặt trên cả $F$, viết là $I(F)$ | @sec:lpcx-faces |
| $F_I$ | mặt $\{ x \in P : A_I x = b_I \}$ | @sec:lpcx-faces |
| $B$, $N$ | phân hoạch tối ưu của các biến của một quy hoạch tuyến tính | @sec:lpcx-faces |
| $r_+$ | vectơ có các phần tử $\max(r_i, 0)$ | @sec:lpcx-hoffman |
| $\sigma_{\min}(M)$ | giá trị kỳ dị nhỏ nhất của một ma trận $M$ có các hàng độc lập | @sec:lpcx-hoffman |
| $H(A)$ | số Hoffman của một ma trận $A$ | @sec:lpcx-hoffman |
| $\operatorname{size}(r)$ | độ dài bit của một số, vectơ hay ma trận hữu tỉ $r$ | @sec:lpcx-bits |
| $L$ | độ dài bit của một hệ $A x \le b$ | @sec:lpcx-bits |
| $L_0$ | số $L - 2 m (n + 1)$ của một hệ $A x \le b$ | @sec:lpcx-bits |
| $E(z, Q)$ | ellipsoid $\{ x : (x - z)^{\mathsf T} Q^{-1} (x - z) \le 1 \}$ | @sec:lpcx-ellipsoid |
| $S(K, \delta)$ | các điểm cách một tập $K$ không quá $\delta$ | @sec:lpcx-ellipsoid |
| $G(P)$ | đồ thị gồm các đỉnh và các cạnh của một tập đa diện $P$ | @sec:lpcx-diameter |
| $\delta(u, w)$ | khoảng cách giữa hai đỉnh trong đồ thị của một tập đa diện $P$; đường kính của $P$, viết là $\delta(P)$ | @sec:lpcx-diameter |
| $\Delta(d, n)$ | đường kính lớn nhất của một tập đa diện số chiều $d$ có một đỉnh và có nhiều nhất $n$ mặt tối đa | @sec:lpcx-diameter |
| $s(x)$ | phần bù $b_f - a_f^{\mathsf T} x$ của hàng $f$ của một hình nêm | @sec:lpcx-spindles |
| $\pi$ | phép chiếu $(x, t) \mapsto x$ từ một hình nêm xuống đáy của nó | @sec:lpcx-spindles |
