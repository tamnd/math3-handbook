---
title: "Chuỗi Fourier trên một nhóm compact"
source: content/G12-lie-groups/07-peter-weyl-theorem/06-pewe-plancherel.md
source_hash: "4a8e49c7"
translator: agent
reviewed_by: ""
---

Trên đường tròn, $f = \sum_m c_me^{imt}$ với $c_m = \int f(t)\,e^{-imt} \, \frac{dt}{2\pi}$. Số hạng $c_me^{imt}$ là tích chập của $f$ với đặc trưng $e^{imt}$, và ở dạng này, công thức đúng với mỗi nhóm compact.

Với $f \in L^2(G)$ và $V \in \widehat G$, hệ số Fourier không phải là một số mà là một ánh xạ tuyến tính,
$$ \hat f(V) = \int_G f(g)\,g^{-1}|_V \, dg \colon V \to V . $$ {#eq:pewe-fourier-coefficient}
Vì $\operatorname{tr}\big( x^{-1}g|_V \big) = \chi_V(x^{-1}g)$, nó cho tích chập với đặc trưng:
$$ (f * \chi_V)(g) = \int_G f(x)\,\chi_V(x^{-1}g) \, dx = \operatorname{tr}\big( \hat f(V)\,g|_V \big) . $$ {#eq:pewe-part}

::: theorem thm:pewe-plancherel (Chuỗi Fourier và chuẩn) {lean="none: chứng minh cần định lý Peter-Weyl, mà thư viện này chưa phát biểu"}
Cho $G$ là một nhóm compact.

1. Các hàm $\sqrt{d_V}\,\langle e_i, ge_j \rangle$, với mọi $V \in \widehat G$ và một cơ sở trực chuẩn $(e_i)$ của mỗi $V$, là một hệ trực chuẩn đầy đủ của $L^2(G)$. Tập $\widehat G$ hữu hạn hoặc đếm được.
2. Với mỗi $V \in \widehat G$, ánh xạ $f \mapsto d_V \, f * \chi_V$ là phép chiếu trực giao của $L^2(G)$ lên $\mathcal{M}(V)$. Với mỗi $f \in L^2(G)$
$$ f = \sum_{V \in \widehat G} d_V \, f * \chi_V , $$ {#eq:pewe-series}
ở đó chuỗi hội tụ trong $L^2(G)$, theo thứ tự bất kỳ.
3. Với $f, h \in L^2(G)$
$$ \lVert f \rVert^2 = \sum_{V \in \widehat G} d_V \operatorname{tr}\big( \hat f(V)^*\hat f(V) \big) , \qquad \widehat{f * h}(V) = \hat h(V)\,\hat f(V) . $$ {#eq:pewe-plancherel}
:::

::: proof
1\. Các hàm này trực chuẩn theo @thm:pewe-orthogonality. Một hàm trực giao với tất cả chúng thì trực giao với $\mathcal{R}(G)$, mà không gian này trù mật theo @thm:pewe-peter-weyl. Vậy hàm đó là $0$. Không gian $C(G)$ khả li theo chuẩn cực đại (@cor:sw-separable), nên $L^2(G)$ khả li, và một hệ trực chuẩn trong nó có nhiều nhất đếm được phần tử.

2\. Theo @eq:pewe-character-convolution, ánh xạ là ánh xạ đồng nhất trên $\mathcal{M}(V)$ và là $0$ trên $\mathcal{M}(V')$ với $V' \ne V$ trong $\widehat G$. Nó liên tục, vì $\lVert f * \chi_V \rVert \le \lVert f \rVert\,\lVert \chi_V \rVert$. Phép chiếu trực giao lên $\mathcal{M}(V)$ có cùng các giá trị trên tổng trù mật $\mathcal{R}(G)$, nên hai ánh xạ bằng nhau. Chuỗi là khai triển của $f$ trong hệ đầy đủ của phần 1 (@thm:hilb-parseval), với hữu hạn số hạng của mỗi khối được gộp lại.

3\. Cho $a_{ij}$ là các phần tử của $A = \hat f(V)$ trong một cơ sở trực chuẩn. Khi đó $\operatorname{tr}(Ag|_V) = \sum_{i,j} a_{ij}\,\langle e_j, ge_i \rangle$. Theo tính trực giao, bình phương chuẩn của nó là $\sum_{i,j} |a_{ij}|^2/d_V = \operatorname{tr}(A^*A)/d_V$. Vậy $\lVert d_V \, f * \chi_V \rVert^2 = d_V\operatorname{tr}(A^*A)$, và tổng trên $V$ là $\lVert f \rVert^2$. Với công thức thứ hai, đặt $g = xy$ trong
$$ \int_G\int_G f(x)\,h(x^{-1}g)\,g^{-1}|_V \, dx \, dg = \int_G\int_G f(x)\,h(y)\,y^{-1}x^{-1}|_V \, dx \, dy = \hat h(V)\,\hat f(V) . $$
:::

Công thức thứ nhất của @eq:pewe-plancherel là [công thức Plancherel]{.idx} của một nhóm compact. Trong công thức thứ hai, thứ tự của các nhân tử bị đảo ngược. Với một nhóm hữu hạn có $N$ phần tử, $L^2(G)$ có số chiều $N$, nên phần 1 cho $\sum_V d_V^2 = N$.

## Hàm lớp

::: corollary cor:pewe-class-functions (Các đặc trưng là một cơ sở của các hàm lớp) {lean="none: chứng minh cần định lý Peter-Weyl, mà thư viện này chưa phát biểu"}
Cho $f \in L^2(G)$ là một hàm lớp: với mỗi $x \in G$, ta có $f(xgx^{-1}) = f(g)$ với hầu hết mọi $g$. Khi đó trong $L^2(G)$
$$ f = \sum_{V \in \widehat G} \langle \chi_V, f \rangle\,\chi_V , \qquad \lVert f \rVert^2 = \sum_{V \in \widehat G} |\langle \chi_V, f \rangle|^2 . $$ {#eq:pewe-class-series}
Vậy các đặc trưng $\chi_V$ với $V \in \widehat G$ là một hệ trực chuẩn đầy đủ của không gian các hàm lớp trong $L^2(G)$.
:::

::: proof
Phép thế $g \to x^{-1}gx$ cho $x\hat f(V)x^{-1} = \int f(g)\,(xgx^{-1})^{-1}|_V \, dg = \hat f(V)$. Vậy $\hat f(V)$ là một vô hướng theo bổ đề Schur. Vết của nó là $\int f\,\overline{\chi_V} \, dg = \langle \chi_V, f \rangle$. Do đó $d_V \, f * \chi_V = d_V\operatorname{tr}(\hat f(V)\,g|_V) = \langle \chi_V, f \rangle\,\chi_V$. Bây giờ dùng các phần 1 và 2 của định lý.
:::

::: example ex:pewe-angle (Góc của một phép quay)
Cho $f$ là góc $\theta \in [0, \pi]$ của một phép quay. Đây là một hàm lớp trên $SO(3)$. Với mật độ $(1 - \cos\theta)/\pi$ và $\chi_{2l} = 1 + 2\cos\theta + \dots + 2\cos l\theta$, các hệ số $c_l = \langle \chi_{2l}, f \rangle$ của nó là các tích phân của $\theta$ nhân với một côsin. Trong $(1 - \cos\theta)\chi_{2l} = \cos l\theta - \cos(l + 1)\theta$, mọi số hạng khác triệt tiêu lẫn nhau. Với $l \ge 1$, ta có $\int_0^\pi \theta\cos l\theta \, d\theta = ((-1)^l - 1)/l^2$. Vậy
$$ c_0 = \frac\pi2 + \frac2\pi , \qquad c_l = -\frac{2}{\pi l^2} \; (l \text{ lẻ}) , \qquad c_l = \frac{2}{\pi(l + 1)^2} \; (l \ge 2 \text{ chẵn}) . $$ {#eq:pewe-angle}
Hệ số $c_0$ là góc trung bình, $2.2074$ radian hay $126.48^\circ$. Công thức cho chuẩn là một phép kiểm tra: $\sum_l c_l^2$ phải là trung bình của $\theta^2$, bằng $\frac{\pi^2}3 + 2 = 5.2899$. Chỉ các số hạng với $l \le 2$ đã cho $5.2830$.
:::

## Hàm trơn

Sự hội tụ trong $L^2(G)$ không nói gì về từng điểm riêng lẻ. Với các hàm trơn trên một nhóm Lie, ta được nhiều hơn.

::: proposition prop:pewe-smooth-series (Hội tụ đều) {lean="none: chứng minh cần định lý Peter-Weyl, mà thư viện này chưa phát biểu"}
Cho $G$ là một nhóm Lie compact và $f \in C^\infty(G)$. Khi đó chuỗi @eq:pewe-series hội tụ đều đến $f$: với mỗi $\varepsilon > 0$, có một tập hữu hạn $F_0 \subseteq \widehat G$ sao cho $\lVert f - S_Ff \rVert_\infty \le \varepsilon$ với $S_Ff = \sum_{V \in F} d_V \, f * \chi_V$ và mỗi tập hữu hạn $F \supseteq F_0$. Điều tương tự đúng với mọi đạo hàm $X_1 \cdots X_mf$ theo các trường bất biến trái $X_1, \dots, X_m$.
:::

::: proof
*Bước 1: các đạo hàm.* Một trường bất biến trái tác động bởi $(Xf)(g) = \frac{d}{dt}f(g\exp tX)\big|_{t=0}$. Các hàm trong $\mathcal{M}(V)$ là trơn, theo @thm:gexp-continuous-smooth. Vì $\chi_V$ là một hàm lớp, $(f * \chi_V)(g) = (\chi_V * f)(g) = \int \chi_V(x)\,f(x^{-1}g) \, dx$. Dưới dấu tích phân, $X$ tác động lên $f$, nên $X(f * \chi_V) = (Xf) * \chi_V$. Do đó $XS_Ff = S_FXf$, và điều tương tự đúng với một tích của nhiều trường.

*Bước 2: một cận trên cho giá trị lớn nhất.* Cho $Y_1, \dots, Y_d$ là một cơ sở của các trường bất biến trái, $d = \dim G$. Ta khẳng định rằng có một hằng số $C$ với
$$ \lVert u \rVert_\infty \le C\sum_{m=0}^d \sum_{i_1, \dots, i_m} \lVert Y_{i_1} \cdots Y_{i_m}u \rVert \qquad \text{với mọi } u \in C^\infty(G) . $$ {#eq:pewe-sobolev}
Phủ $G$ bằng hữu hạn bản đồ, và lấy một [[smooth-partition-of-unity|phân hoạch đơn vị trơn]] $\psi_1, \dots, \psi_r$ mà các hàm của nó có giá compact nằm trong các bản đồ (@thm:pou-partition-exists). Trong tọa độ, $w = \psi_au$ là một hàm trơn có giá compact trên $\mathbb{R}^d$. Vậy $w(x)$ là tích phân của $\partial_1 \cdots \partial_dw$ trên mọi $y$ với $y_i \le x_i$ với mỗi $i$, và $|w(x)| \le \int_{\mathbb{R}^d} |\partial_1 \cdots \partial_dw| \, dy$.

Trong bản đồ, mỗi $\partial_i$ là một tổ hợp của $Y_1, \dots, Y_d$ với các hệ số trơn. Vậy $\partial_1 \cdots \partial_d(\psi_au)$ là một tổng các số hạng $c\,Y_{i_1} \cdots Y_{i_m}u$ với $m \le d$ và các hàm trơn $c$ có giá compact nằm trong bản đồ. Ở đó $dy$ là một hàm trơn nhân với $dg$. Vậy tích phân nhiều nhất là một hằng số nhân với tổng của các tích phân $\int |Y_{i_1} \cdots Y_{i_m}u| \, dg \le \lVert Y_{i_1} \cdots Y_{i_m}u \rVert$. Cộng các cận trên cho $\psi_1u, \dots, \psi_ru$.

*Bước 3.* Lấy $u = f - S_Ff$. Theo Bước 1, mỗi số hạng trong @eq:pewe-sobolev là $\lVert h - S_Fh \rVert$ với một trong hữu hạn hàm trơn $h = Y_{i_1} \cdots Y_{i_m}f$. Theo @thm:pewe-plancherel, các chuẩn này nhỏ như ta muốn, nếu $F$ chứa một tập hữu hạn thích hợp. Với các đạo hàm, dùng $X_1 \cdots X_mf$ thay cho $f$.
:::

::: check chk:pewe-plancherel
1. Viết ra $\hat f(V)$ với $f = \chi_U$ với $U \in \widehat G$.
2. $\lVert f \rVert^2 = \sum_V d_V\operatorname{tr}(\hat f(V)^*\hat f(V))$ nói gì với $G = U(1)$?
3. Cho $f \in C(G)$ với $\int_G f\,\varphi \, dg = 0$ với mọi $\varphi$ trong mọi $\mathcal{M}(V)$ với $V$ không tầm thường. $f$ là gì?
:::
