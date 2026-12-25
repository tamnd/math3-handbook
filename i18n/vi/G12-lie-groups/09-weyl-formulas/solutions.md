---
title: "Lời giải"
source: content/G12-lie-groups/09-weyl-formulas/solutions.md
source_hash: "80519714"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:wint-opening
1. Với $n = 1$, vết có giá trị tuyệt đối $1$, nên mọi trung bình là $1$.
2. $\mathbb{C}^n$ bất khả quy dưới $U(n)$. Vậy một $m_V$ là $1$ và các số khác là $0$, và $M_1(n) = 1$.
3. Cho $c \in U(1)$. Độ đo Haar bất biến dưới $g \mapsto cg$. Vậy trung bình $m$ của $(\operatorname{tr} g)^k$ thỏa mãn $m = c^km$ với mọi $c$. Với $k = 1$ và $k = 2$, điều này cho $m = 0$.
:::

::: answer chk:wint-integration
1. $J = |e^{i\theta_1} - e^{i\theta_2}|^2\,|e^{i\theta_1} - e^{i\theta_3}|^2\,|e^{i\theta_2} - e^{i\theta_3}|^2$. Điều kiện về tổng của các góc chỉ làm thay đổi xuyến.
2. Ta có $|\operatorname{tr} g|^2 = 2 + 2\cos\psi$. Viết $c = \cos\psi$. Trung bình cần tìm là trung bình của $4(1 + c)^2(1 - c) = 4(1 + c - c^2 - c^3)$ trên đường tròn, tức là $4(1 - \frac12) = 2$.
3. Khi đó $G/T$ là một điểm, $|W| = 1$, và tích là rỗng. Công thức nói rằng $\int_G f = \int_T f$.
:::

::: answer chk:wint-weights
1. Các tích $e_ie_j$ với $i \le j$ có các trọng $\theta_i + \theta_j$. Cả sáu đều khác nhau. Trọng lớn nhất là $2\theta_1$.
2. Với $U(2)$, ta có $\rho = \frac12(\theta_1 - \theta_2)$, và nó không nằm trong $X^*(T)$. Với $U(3)$, ta có $\rho = \theta_1 - \theta_3 \in X^*(T)$.
3. Tâm gồm các $cI$ với $c^3 = 1$. Ở đó $e^{\omega_1} = c$ và $e^{\omega_2} = c^2 = c^{-1}$. Vậy điều kiện là $c^{a - b} = 1$, tức là $a - b$ chia hết cho $3$. Đây là các trọng trong $\mathbb{Z}\Phi$.
:::

::: answer chk:wint-character
1. Ta có $e^{\alpha/2}(d(t)) = e^{it}$. Vậy $\chi_V = \dfrac{e^{i(m+1)t} - e^{-i(m+1)t}}{e^{it} - e^{-it}} = e^{imt} + e^{i(m-2)t} + \dots + e^{-imt}$.
2. $V$ là một tổng các biểu diễn bất khả quy, và mỗi thành phần có trọng cao nhất $\lambda$ đóng góp $A_{\lambda + \rho}$. Vậy $c_\nu$ là bội của biểu diễn có trọng cao nhất $\nu - \rho$.
3. Không. Tích với $A_\rho$ là $A_{\theta_1 + \rho} - A_\rho$, và một bội không thể là $-1$. Hàm này là hiệu của hai đặc trưng.
:::

::: answer chk:wint-highest-weight
1. Nếu $d_V = 1$ thì trọng duy nhất $\lambda$ bất biến dưới $W$. Vậy mọi $\lambda_j$ bằng nhau, và $V(\lambda)$ là một lũy thừa của định thức. Đảo lại, các lũy thừa này có số chiều $1$.
2. Các trọng là các $\theta_i + \theta_j$ với $i < j$, mỗi trọng một lần. Trên $SU(4)$, ta có $\theta_1 + \theta_2 + \theta_3 + \theta_4 = 0$, nên $-(\theta_i + \theta_j) = \theta_k + \theta_l$ với hai chỉ số còn lại. Đối ngẫu có cùng các trọng, nên hai biểu diễn đẳng cấu.
3. $\rho = \alpha_1 + \alpha_2$ là nghiệm lớn nhất, nên đây là $V(1, 1) = \mathfrak{g}_{\mathbb{C}}$ với $\operatorname{Ad}$. Không gian trọng $0$ là $\mathfrak{t}_{\mathbb{C}}$, có số chiều $2$.
:::

::: answer chk:wint-dimension
1. Với $\lambda = \rho$, mỗi nhân tử là $(2\rho, \alpha)/(\rho, \alpha) = 2$.
2. Cả hai là $8$. Công thức chỉ chứa các hiệu của các $\lambda_j$, và $V(5, 4, 3) = V(2, 1, 0) \otimes \det^3$.
3. Lấy $(\alpha, \alpha) = 1$. Khi đó $(\rho, \alpha) = \frac12$ và $(\lambda + \rho, \alpha) = \frac{m + 1}2$. Với $t = \frac s4$, ta được $\frac{\sin(m+1)t}{\sin t}$. Với một xuyến có số chiều $1$, đường cong là cả xuyến, nên đây là toàn bộ đặc trưng.
:::

::: answer chk:wint-unitary
1. Hàng thứ hai $(p, q)$ thỏa mãn $1 \ge p \ge 0 \ge q \ge -1$. Điều này cho $V(1, 0)$, $V(1, -1)$, $V(0, 0)$ và $V(0, -1)$ với các số chiều $2, 3, 1, 2$. Vì $V(1, 0, -1) = V(2, 1, 0) \otimes \det^{-1}$, mọi phần tử của các mẫu đều giảm đi $1$.
2. Hàng thứ hai là $(1, 1, 0)$ hoặc $(1, 0, 0)$. Mỗi hàng đó có $3$ mẫu, nên có $6$ mẫu. Biểu diễn này là $\Lambda^2\mathbb{C}^4$, có trọng cao nhất $\theta_1 + \theta_2$ và số chiều $6$.
3. Các trọng trội với $|\lambda| = 3$ và $\lambda_2 \ge 0$ là $(3, 0)$ với $f = 1$ và $(2, 1)$ với $f = 2$. Vậy $M_3(2) = 1 + 4 = 5$.
:::

::: answer chk:wint-laplacian
1. $\lambda = l\alpha$ và $\rho = \frac\alpha2$ cho $c_\lambda = (l + \frac12)^2 - \frac14 = l(l + 1)$ với bội $(2l + 1)^2$.
2. $\Gamma(0) \cong V(0)$ có số chiều $1$. Nó chứa các hằng số, nên nó gồm các hằng số.
3. Các vectơ $X_k/\sqrt s$ là một cơ sở trực chuẩn cho tích vô hướng mới. Vậy $\Omega$ và mọi $c_\lambda$ được chia cho $s$.
:::

::: answer chk:wint-computing
1. Bảng $n$ có giá trị $1$ tại $m\frac\alpha2$ và $-1$ tại $-(m + 2)\frac\alpha2$. Các tổng dọc theo đường thẳng là $1$ tại $m\frac\alpha2, (m - 2)\frac\alpha2, \dots, -m\frac\alpha2$, và sau đó là $0$.
2. Các trọng của $V(1, 0)$ là $(1, 0)$, $(-1, 1)$ và $(0, -1)$ trong các tọa độ của chương trình. Với $\mu + \rho = (2, 1)$, ta được $x = (3, 1)$, $(1, 2)$ và $(2, 0)$. Điểm cuối cùng không đóng góp gì. Các thành phần là $V(2, 0)$ và $V(0, 1)$.
3. Vòng lặp chạy qua các trọng của nhân tử thứ nhất, nên một bảng nhỏ thì nhanh hơn. Kết quả không phụ thuộc vào thứ tự của các nhân tử.
:::

## Bài tập

::: solution exr:wint-so3-means
Theo @ex:wint-so3, trung bình của một hàm lớp là $\frac1\pi\int_0^\pi f(R(\theta))(1 - \cos\theta) \, d\theta$, và $\operatorname{tr} R(\theta) = 1 + 2c$ với $c = \cos\theta$. Trung bình của $c$, $c^2$, $c^3$, $c^4$ trên $[0, \pi]$ là $0$, $\frac12$, $0$, $\frac38$. Vậy
$$ (1 + 2c)(1 - c) = 1 + c - 2c^2 , \quad (1 + 2c)^2(1 - c) = 1 + 3c - 4c^3 , \quad (1 + 2c)^3(1 - c) = 1 + 5c + 6c^2 - 4c^3 - 8c^4 $$
có các trung bình $0$, $1$ và $1 + 3 - 3 = 1$. Theo @cor:pewe-characters, trung bình của $(\operatorname{tr} g)^k$ là bội của biểu diễn tầm thường trong $(\mathbb{C}^3)^{\otimes k}$. Với $k = 2$, phần tử bất biến là tích vô hướng, và với $k = 3$ nó là định thức.
:::

::: solution exr:wint-torus
Ở đây $W$ tầm thường, $\Phi$ rỗng và $\rho = 0$. Vậy $A_\nu = e^\nu$, và công thức đặc trưng nói rằng $\chi_V = e^\lambda$. Mỗi $\lambda \in X^*(T)$ đều trội, nên các biểu diễn bất khả quy là các đồng cấu $e^\lambda \colon T \to U(1)$, một cho mỗi $\lambda \in X^*(T)$. Số chiều là tích rỗng $1$.
:::

::: solution exr:wint-su3-dimensions
Theo @eq:wint-su3-dimension: $\frac12 \cdot 4 \cdot 1 \cdot 5 = 10$, $\frac12 \cdot 3 \cdot 2 \cdot 5 = 15$ và $\frac12 \cdot 3 \cdot 3 \cdot 6 = 27$.
:::

::: solution exr:wint-dominant-lists
*$SO(3)$.* $\lambda = l\alpha$ với các số nguyên $l \ge 0$ (@ex:wint-lattices), và $\dim = (l + \frac12)/\frac12 = 2l + 1$.

*$SO(4)$.* Các nghiệm dương là $\theta_1 - \theta_2$ và $\theta_1 + \theta_2$ (@prop:mtor-classical), và $X^*(T)$ gồm các $m_1\theta_1 + m_2\theta_2$ với $m_1, m_2 \in \mathbb{Z}$. Các giá trị trên hai đối nghiệm là $m_1 - m_2$ và $m_1 + m_2$. Vậy điều kiện là $m_1 \ge |m_2|$, và $\dim = (m_1 - m_2 + 1)(m_1 + m_2 + 1)$, vì $\rho = \theta_1$ có các giá trị $1$ và $1$.

*$U(2)$.* Các số nguyên $m_1 \ge m_2$, với $\dim = m_1 - m_2 + 1$.
:::

::: solution exr:wint-fourth-moment
Dùng @eq:wint-paths với $k = 2$. Với $n \ge 2$, các trọng là $(2, 0, \dots)$ và $(1, 1, 0, \dots)$, mỗi trọng có $f^\lambda = 1$. Vậy trung bình là $2$. Với $n = 1$, chỉ có $(2)$, và trung bình là $1$. Điều này phù hợp với @exr:lhaa-unitary-moments.

Cho $n \ge 2$. Với $\lambda = 2\theta_1$, chỉ các cặp $(1, k)$ trong @eq:wint-un-dimension cho các nhân tử khác $1$, và $\dim V(\lambda) = \prod_{k=2}^n \frac{k + 1}{k - 1} = \frac{n(n + 1)}2$. Đây là $\dim S^2\mathbb{C}^n$. Với $\lambda = \theta_1 + \theta_2$, các cặp $(1, k)$ và $(2, k)$ với $k \ge 3$ cho
$$ \prod_{k=3}^n \frac{k}{k - 1} \cdot \prod_{k=3}^n \frac{k - 1}{k - 2} = \frac n2\,(n - 1) = \dim\Lambda^2\mathbb{C}^n . $$
Hai không gian có các trọng tối đại $2\theta_1$ và $\theta_1 + \theta_2$. Vậy chúng chứa $V(2\theta_1)$ và $V(\theta_1 + \theta_2)$, và theo số chiều thì chúng bằng các biểu diễn đó.
:::

::: solution exr:wint-angle-densities
*$Sp(1)$* đẳng cấu với $SU(2)$, và @ex:wint-so3 cho $\frac2\pi\sin^2t$ trên $[0, \pi]$. *$SO(3)$* nằm trong cùng ví dụ đó: $\frac1\pi(1 - \cos\theta)$ trên $[0, \pi]$.

*$SO(4)$.* Các nghiệm dương là $\theta_1 \pm \theta_2$, và $|1 - e^{-ix}|^2 = 4\sin^2\frac x2$. Vậy
$$ J = 16\sin^2\tfrac{\theta_1 - \theta_2}2\,\sin^2\tfrac{\theta_1 + \theta_2}2 = 4(\cos\theta_1 - \cos\theta_2)^2 . $$
Nhóm Weyl có $4$ phần tử. Vậy mật độ trên $(-\pi, \pi]^2$ là $\frac14 \cdot \frac{1}{4\pi^2}J = \frac{1}{4\pi^2}(\cos\theta_1 - \cos\theta_2)^2$. Ở đây cặp góc được chọn ngẫu nhiên trong quỹ đạo của nó dưới $W$. Để kiểm tra, trung bình của $(\cos\theta_1 - \cos\theta_2)^2$ trên xuyến là $\frac12 + \frac12 = 1$.
:::

::: solution exr:wint-eight-eight
Các trọng $\nu$ của $V(1, 1)$ là $(2, -1)$, $(-1, 2)$, $(1, 1)$, các trọng đối của chúng, và $(0, 0)$ hai lần. Ta cộng $\mu + \rho = (2, 2)$ và được
$$ (4, 1), \; (1, 4), \; (3, 3), \; (0, 3), \; (3, 0), \; (1, 1), \; (2, 2) \text{ hai lần} . $$
Hai trong số chúng có một tọa độ $0$ và không đóng góp gì. Sau khi trừ $\rho = (1, 1)$, các thành phần là $V(3, 0)$, $V(0, 3)$, $V(2, 2)$, $V(0, 0)$ và hai lần $V(1, 1)$. Tổng các số chiều là $10 + 10 + 27 + 1 + 8 + 8 = 64$.
:::

::: solution exr:wint-powers
Cho $e_1, \dots, e_n$ là cơ sở chuẩn.

*$\Lambda^k\mathbb{C}^n$ với $1 \le k \le n$.* Các tích $e_{i_1} \wedge \dots \wedge e_{i_k}$ có các trọng $\theta_{i_1} + \dots + \theta_{i_k}$ với các chỉ số khác nhau, mỗi trọng một lần. Nhóm $S_n$ hoán vị chúng một cách bắc cầu, nên chỉ một trong số chúng là trội, $\theta_1 + \dots + \theta_k$. Mỗi thành phần bất khả quy có một trọng trội. Trọng này chỉ xuất hiện một lần, nên chỉ có một thành phần.

*$S^k\mathbb{C}^n$.* Các đơn thức bậc $k$ theo các $e_i$ có các trọng $m_1\theta_1 + \dots + m_n\theta_n$ với $m_i \ge 0$ và $m_1 + \dots + m_n = k$, mỗi trọng một lần. Trọng tối đại là $k\theta_1$. Vậy $S^k\mathbb{C}^n$ chứa $V(k\theta_1)$. Trong một mẫu có hàng trên cùng $(k, 0, \dots, 0)$, mỗi hàng là $(p, 0, \dots, 0)$, và các phần tử đầu tiên thỏa mãn $k \ge p_{n-1} \ge \dots \ge p_1 \ge 0$. Các hiệu của các số kề nhau là $n$ số $\ge 0$ có tổng $k$. Vậy có $\binom{n + k - 1}k$ mẫu. Đây là số các đơn thức, nên $S^k\mathbb{C}^n = V(k\theta_1)$.
:::

::: solution exr:wint-sp2
Theo @prop:mtor-classical, các nghiệm dương là $\theta_1 - \theta_2$, $\theta_1 + \theta_2$, $2\theta_1$ và $2\theta_2$. Một nửa của tổng là $\rho = 2\theta_1 + \theta_2$. Ta dùng tích vô hướng có cơ sở trực chuẩn $\theta_1, \theta_2$, mà $W$ giữ nguyên. Với $\lambda + \rho = (\lambda_1 + 2, \lambda_2 + 1)$, bốn thương là
$$ \frac{\lambda_1 - \lambda_2 + 1}1 , \quad \frac{\lambda_1 + \lambda_2 + 3}3 , \quad \frac{\lambda_1 + 2}2 , \quad \frac{\lambda_2 + 1}1 . $$
Tích của chúng là công thức cần tìm. Nó cho $4$ với $(1, 0)$, $5$ với $(1, 1)$, $10$ với $(2, 0)$, $14$ với $(2, 2)$ và $16$ với $(2, 1)$. Biểu diễn thứ nhất là $\mathbb{C}^4 = \mathbb{H}^2$, và biểu diễn có số chiều $10$ là $\mathfrak{g}_{\mathbb{C}}$, có nghiệm lớn nhất là $2\theta_1$.
:::

::: solution exr:wint-so5-so4
Hai nhóm có cùng xuyến tối đại. Với $SO(5)$, các nghiệm dương là $\theta_1 \pm \theta_2$, $\theta_1$ và $\theta_2$, và $\rho = \frac12(3\theta_1 + \theta_2)$. Công thức số chiều cho $\frac21 \cdot \frac32 \cdot \frac53 \cdot 1 = 5$ với $\lambda = \theta_1$ và $1 \cdot \frac42 \cdot \frac53 \cdot 3 = 10$ với $\theta_1 + \theta_2$. Đây là các trọng tối đại của $\mathbb{C}^5$ và $\Lambda^2\mathbb{C}^5$, nên $\mathbb{C}^5 = V(\theta_1)$ và $\Lambda^2\mathbb{C}^5 = V(\theta_1 + \theta_2)$.

Dưới $SO(4)$, ta có $\mathbb{C}^5 = \mathbb{C}^4 \oplus \mathbb{C}$, nên $5 = 4 + 1$. Hơn nữa, $\Lambda^2(\mathbb{C}^4 \oplus \mathbb{C}) = \Lambda^2\mathbb{C}^4 \oplus \mathbb{C}^4$. Các trọng của $\Lambda^2\mathbb{C}^4$ là $\pm\theta_1 \pm \theta_2$ và hai lần $0$. Với $SO(4)$, cả $\theta_1 + \theta_2$ và $\theta_1 - \theta_2$ là các trọng tối đại, và theo @exr:wint-dominant-lists cả hai biểu diễn có số chiều $3$. Vậy $10 = 3 + 3 + 4$.
:::

::: solution exr:wint-zero-weight
Cho $\lambda = (a + b, b, 0)$, một trọng của $U(3)$. Trên $SU(3)$, nó là $a\omega_1 + b\omega_2$. Một trọng $\mu$ của $U(3)$ là $0$ trên xuyến của $SU(3)$ khi và chỉ khi $\mu = (m, m, m)$, và khi đó $3m = |\lambda| = a + 2b$. Vậy bội là $0$ nếu $a - b$ không chia hết cho $3$.

Bây giờ cho $m = \frac13(a + 2b)$ là một số nguyên, và trước hết cho $a \ge b$. Ta đếm các mẫu có các hàng $(a + b, b, 0)$, $(p, q)$, $(m)$ và $p + q = 2m$. Các điều kiện là $a + b \ge p \ge b \ge q \ge 0$ và $p \ge m \ge q$. Với $p = 2m - q$, tất cả suy ra từ $0 \le q \le b$: ta có $q \le b \le m$, nên $p \ge m \ge b$, và $p \le 2m \le a + b$, vì $a + b - 2m = \frac13(a - b) \ge 0$. Vậy có $b + 1$ mẫu. Đối ngẫu của $V(a, b)$ là $V(b, a)$, và ở đó trọng $0$ có cùng bội. Vậy trong trường hợp tổng quát, bội là $\min(a, b) + 1$.
:::

::: solution exr:wint-quotient-group
Một biểu diễn của $G/Z$ cũng là một biểu diễn của $G$ mà trên đó $Z$ tác động như phép đồng nhất, với cùng các không gian con bất biến. Theo bổ đề Schur, $z \in Z$ tác động lên $V(\lambda)$ bởi một số. Theo @cor:mtor-center, $Z \subseteq T$, và trên một vectơ có trọng $\lambda$, số này là $e^\lambda(z)$. Vậy điều kiện là $e^\lambda = 1$ trên $Z$. Với tâm của $SU(3)$, đây là câu hỏi thứ ba trong phần tự kiểm tra của Mục 9.3: $a - b$ chia hết cho $3$. Các ví dụ nhỏ nhất có các số chiều $1$, $8$, $10$, $10$ và $27$.
:::

::: solution exr:wint-cartan-product
*Phần 1.* Các trọng của tích là các tổng $\kappa + \kappa'$ của một trọng $\kappa \le \lambda$ và một trọng $\kappa' \le \mu$. Vậy mọi trọng đó $\le \lambda + \mu$, và $\lambda + \mu$ chỉ xuất hiện với $\kappa = \lambda$ và $\kappa' = \mu$, với bội $1 \cdot 1$. Trọng cao nhất $\nu$ của một thành phần là một trọng của tích, nên $\nu \le \lambda + \mu$. Vectơ có trọng $\lambda + \mu$ nằm trong một thành phần. Trọng cao nhất của thành phần này $\ge \lambda + \mu$, nên nó là $\lambda + \mu$. Mỗi thành phần $V(\lambda + \mu)$ dùng trọng này, nên chỉ có một thành phần như vậy.

*Phần 2.* Bội của biểu diễn tầm thường là $\int \chi_\lambda\chi_\mu \, dg = \int \overline{\chi_{V(\lambda)^*}}\,\chi_\mu \, dg$. Theo @cor:pewe-characters, nó là $1$ nếu $V(\mu) \cong V(\lambda)^*$, và $0$ trong trường hợp còn lại. Theo Mục 9.5, trường hợp thứ nhất có nghĩa là $\mu$ là phần tử trội của quỹ đạo của $-\lambda$.
:::

::: solution exr:wint-multiplicity
Viết $m(\kappa) = \dim V(\lambda)_\kappa$. Hàm $\chi_\lambda A_{\mu + \rho} = \sum_\nu n_\nu A_{\nu + \rho}$ phản đối xứng, và theo @lem:wint-alternating, $n_\nu$ là hệ số của nó tại $e^{\nu + \rho}$. Tích này là $\sum_{w, \kappa} \det(w)\,m(\kappa)\,e^{\kappa + w(\mu + \rho)}$. Vậy
$$ n_\nu = \sum_{w \in W} \det(w)\,m\big( \nu + \rho - w(\mu + \rho) \big) = \sum_{w \in W} \det(w)\,m\big( w^{-1}(\nu + \rho) - (\mu + \rho) \big) , $$
vì $W$ giữ nguyên các bội. Bây giờ viết $w$ thay cho $w^{-1}$, phần tử này có cùng định thức.

Nếu mọi $\mu + \kappa$ trội thì trong @eq:wint-tensor, mỗi số hạng $A_{\mu + \kappa + \rho}$ ứng với một trọng trội, và các $\kappa$ khác nhau cho các số hạng khác nhau. Vậy $n_{\mu + \kappa} = m(\kappa)$.
:::

::: solution exr:wint-permutations
*Phần 1.* Với $n \ge k$, các trọng trong @eq:wint-paths là mọi phân hoạch của $k$, vì một phân hoạch của $k$ có nhiều nhất $k$ phần. Xét các tổng hình thức hữu hạn của các phân hoạch của mọi số. Cho $U\lambda$ là tổng của các phân hoạch có được từ $\lambda$ bằng cách cộng $1$ vào một phần, trong đó ta được phép thêm một phần mới bằng $1$. Cho $D\lambda$ là tổng của các phân hoạch có được bằng cách bớt $1$ từ một phần. Khi đó $U^k(0) = \sum_{|\lambda| = k} f^\lambda\lambda$.

So sánh $DU\lambda$ và $UD\lambda$. Nếu $\mu \ne \lambda$ xuất hiện trong một trong hai tổng thì $\mu$ là $\lambda$ với $1$ được cộng vào một phần và $1$ được bớt từ một phần khác. Cho $e_i$ là dãy có $1$ ở vị trí $i$ và $0$ ở các vị trí khác, nên $\mu = \lambda + e_i - e_j$ với $i \ne j$. Cả hai thứ tự của hai bước chỉ đi qua các phân hoạch. Thật vậy, nếu $\lambda + e_i$ không là một phân hoạch thì $\lambda_{i-1} = \lambda_i$, và trong $\mu$, thành phần $i$ sẽ lớn hơn thành phần $i - 1$. Nếu $\lambda - e_j$ không là một phân hoạch thì $\lambda_{j+1} = \lambda_j$, và trong $\mu$, thành phần $j + 1$ sẽ lớn hơn thành phần $j$. Vậy mỗi $\mu \ne \lambda$ có hệ số $1$ trong cả hai tổng. Hệ số của $\lambda$ trong $DU\lambda$ là số các vị trí mà ta có thể cộng $1$. Nếu $\lambda$ có $r$ giá trị khác nhau của các phần dương thì số này là $r + 1$: tại phần đầu tiên của mỗi giá trị, và như một phần mới. Hệ số trong $UD\lambda$ là $r$: tại phần cuối cùng của mỗi giá trị. Vậy $DU - UD = 1$.

Bằng quy nạp, ta suy ra $DU^k = U^kD + kU^{k-1}$. Vì $D(0) = 0$, ta được $DU^k(0) = kU^{k-1}(0)$ và $D^kU^k(0) = k!\,(0)$. Lấy các phân hoạch làm một cơ sở trực chuẩn. Khi đó $D$ là chuyển vị của $U$, và
$$ \sum_{|\lambda| = k} (f^\lambda)^2 = \langle U^k(0), U^k(0) \rangle = \langle (0), D^kU^k(0) \rangle = k! . $$

*Phần 2.* Với $k = n + 1$, chỉ một phân hoạch của $k$ có nhiều hơn $n$ phần, đó là $(1, \dots, 1)$, và $f^\lambda = 1$ với nó. Vậy tổng là $k! - 1$. Điều này phù hợp với định lý Rains: chỉ hoán vị đồng nhất có một dãy con tăng có độ dài $k$.

*Phần 3.* Ánh xạ $U(1) \times SU(2) \to U(2)$, $(c, u) \mapsto cu$, là một toàn cấu, nên nó đưa độ đo Haar của tích đến độ đo Haar của $U(2)$. Vì $|\operatorname{tr} cu| = |\operatorname{tr} u|$ và $\operatorname{tr} u$ là số thực, $M_k(2) = \int_{SU(2)} (\operatorname{tr} u)^{2k} \, du$. Theo @exr:sutw-catalan, đây là số Catalan.
:::

::: solution exr:wint-power-traces
*Phần 1.* Trên $T$, ta có $p_j = \sum_i e^{j\theta_i}$. Nhóm $W$ hoán vị các $\theta_i$, nên $p_jA_\rho = \sum_{w, i} \det(w)\,e^{w\rho + jw\theta_i} = \sum_i A_{\rho + j\theta_i}$. Như trong chứng minh của @prop:wint-schur, ta có thể lấy $\delta = (n - 1, \dots, 1, 0)$ thay cho $\rho$. Trong $\delta + j\theta_i$, thành phần có giá trị $n - i$ được thay bằng $n - i + j$. Nếu $n - i + j \le n - 1$ thì số này cũng là một thành phần khác, một chuyển vị giữ cố định vectơ, và tổng đan dấu là $0$. Nếu $n - i + j \ge n$ thì mọi thành phần khác nhau, và tổng là $\pm A_\nu$ với các thành phần của $\nu$ theo thứ tự giảm dần. Với các $i$ khác nhau, các $\nu$ khác nhau, vì chỉ đúng giá trị $n - i$ của $\delta$ bị thiếu. Điều kiện $i \le j$ đúng với $\min(j, n)$ giá trị của $i$. Vậy theo @lem:wint-alternating
$$ \int_{U(n)} |p_j|^2 \, dg = \frac{1}{|W|}\int_T |p_jA_\rho|^2 \, dt = \min(j, n) . $$

*Phần 2.* Với $c \in U(1)$, ta có $p_j(cg) = c^jp_j(g)$. Vậy trung bình $m$ của $p_j\overline{p_k}$ thỏa mãn $m = c^{j - k}m$ với mọi $c \in U(1)$, và $m = 0$ với $j \ne k$.

*Phần 3.* Mật độ của $Z$ là $\frac1\pi e^{-|z|^2}$. Trong tọa độ cực với $s = |z|^2$, trung bình của $|Z|^{2k}$ là $\int_0^\infty s^ke^{-s} \, ds = k!$. Theo phần 1 của @exr:wint-permutations, đây là $M_k(n)$ với $n \ge k$.
:::

::: solution exr:wint-count
Có $292$ biểu diễn. Hàm `Count` của `examples/G12/weyl` đi qua mọi cặp $(a, b)$ với $\frac12(a + 1)(b + 1)(a + b + 2) \le 1000$. Số chiều tăng theo $a$ và theo $b$, nên việc tìm kiếm kết thúc. Với cận $100$, con số này là $50$.
:::

::: solution exr:wint-even
Nếu $a$ hoặc $b$ lẻ thì $a + 1$ hoặc $b + 1$ chẵn. Nếu cả hai chẵn thì $a + b + 2$ chẵn.

```lean
import Mathlib.Algebra.Group.Nat.Even
import Mathlib.Tactic.Tauto

example (a b : ℕ) : Even ((a + 1) * (b + 1) * (a + b + 2)) := by
  have h : Even 2 := ⟨1, rfl⟩
  simp only [Nat.even_mul, Nat.even_add, Nat.not_even_one, h]
  tauto
```
:::
