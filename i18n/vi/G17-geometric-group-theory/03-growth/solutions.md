---
title: "Lời giải"
source: content/G17-geometric-group-theory/03-growth/solutions.md
source_hash: "b5cb8c54"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:grow-opening
1. Với $H(\mathbb{Z})$, ta được $\log_2 \frac{1793}{135} = 3.73$, và với $F_2$, ta được $\log_2 \frac{13121}{161} = 6.35$. Số của $F_2$ lớn lên không bị chặn, vì $b(2n)/b(n)$ xấp xỉ $3^n$. Số của $H(\mathbb{Z})$ tiến đến $4$.
2. Đúng. Mỗi phần tử có một từ rút gọn có độ dài không quá $n$. Có không quá $4 \cdot 3^{k-1}$ từ rút gọn có độ dài $k \geq 1$, vì một chữ cái không đứng sau nghịch đảo của nó.
:::

::: answer chk:grow-functions
1. Hai hàm $n^2$ và $5n^2 + 1$ có cùng kiểu. Hai hàm $2^n$ và $n^2 2^n$ cũng vậy, vì $n^2 2^n \leq 2^{3n}$. Kiểu của $n^2 \log(n + 1)$ khác hai kiểu này: hàm đó chia cho $n^2$ thì không bị chặn, và nó nhỏ hơn $2^n$.
2. Tốc độ có thể nhỏ hơn, vì nó là cận dưới đúng của các số $b(n)^{1/n}$. Cũng vì lý do này, nó không thể lớn hơn.
3. Đúng, theo @prop:grow-invariant. Từ $b_G(n) \leq C \, b_H(Cn)$, ta được $\omega_G \leq \omega_H^C$, nên $\omega_H > 1$.
:::

::: answer chk:grow-nilpotent
1. Hai chữ cái $x$ đi qua hai chữ cái $y$. Vậy có $4$ phép đổi chỗ, và $y^2x^2 = x^2y^2z^{-4}$.
2. Ở đây $r_1 = 3$ và $r_2 = 1$, nên $D = 5$. Để chứng minh, ta lấy các phần tử sinh của cả hai nhân tử. Hình cầu bán kính $2n$ chứa mọi $(h, k)$ với $|h| \leq n$ và $|k| \leq n$, và hình cầu bán kính $n$ chỉ chứa các phần tử như vậy. Vậy $b(n) \leq b_H(n)(2n + 1)$ và $b(2n) \geq b_H(n)(2n + 1)$. Theo @prop:grow-heisenberg, kiểu tăng trưởng là $n^4 \cdot n = n^5$.
3. Các chữ cái có trọng số lớn hơn $c$ bằng $1$, và ta xóa chúng. Trong các nhóm khác, các phép đổi chỗ tạo ra các chữ cái mới có mọi trọng số, và việc sắp xếp không kết thúc với một lũy thừa cố định của $n$.
:::

::: answer chk:grow-solvable
1. Chứng minh dùng $y_i = x^i y x^{-i} = yz^i$. Từ $y_1 = y_0z$ và $y_2 = y_0z^2$, ta được $y_2 = y_1 y_0^{-1} y_1$. Vậy $m = 2$, và $y_0, y_1$ sinh ra mọi $y_i$ với $i \geq 0$.
2. Theo @lem:grow-kronecker, nó sẽ là một căn của đơn vị $\lambda$. Khi đó $\lambda + \bar\lambda = \frac65$ sẽ là tổng của hai căn của đơn vị, nên nó sẽ là nghiệm của một đa thức có hệ số nguyên và hệ số cao nhất $1$. Một số hữu tỉ như vậy là một số nguyên.
3. Cho $\pi$ đưa $t$ đến $1$ và $a$ đến $0$. Theo @prop:wmet-bs-normal, hạt nhân gồm các ánh xạ $u \mapsto u + d$ với $d \in \mathbb{Z}[\frac12]$. Hữu hạn số $d$ như vậy có một mẫu số chung $2^i$, nên chúng không sinh ra nhóm này. Theo @lem:grow-milnor, sự tăng trưởng không phải là dưới hàm mũ.
:::

::: answer chk:grow-harmonic
1. Hàm $p^2 + q^2$ không điều hòa: trung bình cộng tại bốn đỉnh kề lớn hơn $1$ đơn vị. Hàm $p^3 - 3pq^2$ điều hòa. Trung bình cộng của $(p \pm 1)^3$ là $p^3 + 3p$, nên số hạng thứ nhất tăng $\frac12 \cdot 3p$, và số hạng thứ hai thay đổi một lượng $-3p \cdot \frac12$.
2. Chỉ các hàm hằng, theo @lem:grow-maximum, vì chỉ có hữu hạn giá trị.
3. Không. Trên $H(\mathbb{Z})$, hàm $u = pr$ điều hòa: hai đỉnh kề theo hướng $x$ có trung bình cộng $pr$, và hai đỉnh kề theo hướng $y$ cũng vậy. Nhưng $u(gy) = p(r + p) = pr + p^2$, và $p^2$ không điều hòa. Với một nhóm abel, câu trả lời là có.
:::

::: answer chk:grow-kleiner
1. Ta có $m = 0$, và vế trái là $1 + 0 + 1 = 2$. Ở vế phải, $|\nabla f|^2 = 2$ tại mỗi điểm, nên vế này là $2 \cdot 1 \cdot \frac53 \cdot 10 = \frac{100}{3}$.
2. Lấy $f(x) = (-1)^x$ và $R = 1$. Vế trái là $3 \cdot 8 = 24$, và vế phải là $2 \cdot 7 = 14$. Hàm $f$ này không điều hòa, vì trung bình cộng tại các đỉnh kề của $x$ là $-f(x)$.
3. Hàm $b$ có thể tăng chậm trong một thời gian dài rồi tăng nhanh. Giả thiết chỉ cho một cận cho tích của nhiều thương $b(8r)/b(r)$. Vậy nó cho một cận cho phần lớn các thương, chứ không cho từng thương.
:::

::: answer chk:grow-unitary
1. Với $90°$, ta được $\sin \frac{\gamma}{4} = \frac12$, nên $\gamma = 120°$. Với $180°$, ta được $\sin \frac{\gamma}{4} = 1$, nên $\gamma = 360°$ và $[g, h] = 1$. Hai phép quay nửa vòng quanh hai trục vuông góc giao hoán với nhau.
2. Nhóm $H(\mathbb{Z})$ có tăng trưởng đa thức, nên theo @thm:grow-unitary, một nhóm con như vậy sẽ là abel ảo. Nhưng $H(\mathbb{Z})$ thì không. Một nhóm con có chỉ số hữu hạn chứa $x^m$ và $y^m$ với một $m \geq 1$ nào đó, và $[x^m, y^m] = z^{m^2} \neq 1$.
3. Ta có $q = 2^2 - 1 = 3$, và mỗi $\epsilon$ với $0 < \epsilon \leq \frac{1}{48}$ đều được. Điều kiện còn lại là $\epsilon < 2 \sin \frac{\pi}{2} = 2$.
:::

::: answer chk:grow-gromov
1. Theo @ex:grow-harmonic, $V$ có chiều $2$, với các lớp của $p$ và $q$ là một cơ sở. Một phép tịnh tiến thay đổi chúng bằng các hằng số, nên $\Phi$ là tầm thường và $G' = G$. Nếu $F = \alpha p + \beta q$, thì $c(g) = F(g)$.
2. Ngay từ sự tồn tại của $F$: @thm:grow-harmonic-exists cần tăng trưởng dưới hàm mũ. Nhóm $F_2$ có các hàm Lipschitz điều hòa, chẳng hạn các đồng cấu của nó đến $\mathbb{R}$. Nhưng @thm:grow-kleiner không áp dụng được cho chúng, vì các hình cầu tăng nhanh hơn mỗi lũy thừa của $n$.
3. Mọi nhóm con có chỉ số hữu hạn trong $G$ đều không có đồng cấu lên toàn bộ $\mathbb{Z}$, vì bổ đề cần $d \geq 1$. Thực ra $G$ là hữu hạn, vì một nhóm vô hạn có $b(n) \geq n + 1$.
:::

::: answer chk:grow-intermediate
1. Ta có $b(110) = 1\,c(10) = 11\,d(0) = 110$. Tiếp theo, $b(010) = 0\,a(10) = 000$, nên $a(b(010)) = 100$. Cuối cùng, $abab = (c, a)(a, c) = (ca, ac)$.
2. Từ $adadadad$ có một số chẵn chữ cái $a$. Vì $ada \cdot d = (b, 1)(1, b)$, các phần của nó là $bb$ và $bb$. Cả hai rút gọn thành từ rỗng, nên câu trả lời là có.
3. Với $b = (a, c)$, tổng là $2$, với $d = (1, b)$, tổng là $1$, và với $abab = (ca, ac)$, tổng là $4$. Các độ dài là $1$, $1$ và $4$. Một từ chỉ có các chữ cái $a$ và $b$ không ngắn đi sau một bước, vì mỗi $b$ cho hai chữ cái. Chỉ một chữ cái $d$ mới có ích, và nó có thể đến muộn: $b$ cho $c$, sau đó $c$ cho $d$, và $d$ cho $1$ và $b$.
:::

## Bài tập

::: solution exr:grow-line-dihedral
Trong $\mathbb{Z}$, hình cầu gồm các số nguyên từ $-n$ đến $n$, nên $b(n) = 2n + 1$. Trong $\mathbb{Z}/2 * \mathbb{Z}/2$, mỗi phần tử có đúng một từ trong đó hai phần tử sinh xen kẽ nhau. Với mỗi độ dài $k \geq 1$, có hai từ như vậy, vì chữ cái đầu tiên quyết định từ. Vậy ta lại có $b(n) = 1 + 2n$.
:::

::: solution exr:grow-free-times-z
Một phần tử $(g, z^j)$ có độ dài $|g| + |j|$. Với $b_{F_2}(m) = 2 \cdot 3^m - 1$, ta được
$$ b(n) = \sum_{|j| \leq n} \big( 2 \cdot 3^{n - |j|} - 1 \big) = 2 \Big( 3^n + 2 \cdot \frac{3^n - 1}{2} \Big) - (2n + 1) = 4 \cdot 3^n - 2n - 3 . $$
Với $n = 1$, số này là $7$, đúng như phải có. Căn bậc $n$ tiến đến $3$, nên tốc độ tăng trưởng là $3$.
:::

::: solution exr:grow-short-ball
Nếu có một phần tử có độ dài $k \geq 1$, thì một từ ngắn nhất cho nó, bỏ đi chữ cái cuối, cho một phần tử có độ dài $k - 1$. Giả sử mỗi mặt cầu bán kính $0, 1, \dots, n$ đều chứa một phần tử. Khi đó $b(n) \geq n + 1$, trái với giả thiết. Vậy mặt cầu có một bán kính $k \leq n$ nào đó là rỗng. Khi đó mọi mặt cầu lớn hơn cũng rỗng, và $G = B(k)$ là hữu hạn.
:::

::: solution exr:grow-harmonic-line
Với $S = \{ \pm 1 \}$, phương trình là $f(x + 1) - f(x) = f(x) - f(x - 1)$. Vậy hiệu này là một hằng số $\beta$, và $f(x) = \alpha + \beta x$. Mọi hàm này là Lipschitz.

Với $S = \{ \pm 1, \pm 2 \}$, phương trình là $f(x + 2) + f(x + 1) - 4f(x) + f(x - 1) + f(x - 2) = 0$. Bốn giá trị liên tiếp xác định $f$, nên không gian nghiệm có chiều $4$. Hàm $\mu^x$ là một nghiệm khi và chỉ khi
$$ \mu^4 + \mu^3 - 4\mu^2 + \mu + 1 = (\mu - 1)^2 (\mu^2 + 3\mu + 1) = 0 . $$
Vậy các hàm điều hòa là $\alpha + \beta x + \gamma \mu^x + \delta \mu^{-x}$ với $\mu = \frac{-3 + \sqrt5}{2}$. Bốn hàm này là nghiệm, và chúng độc lập tuyến tính. Vì $|\mu| < 1$, hai số hạng cuối không phải là Lipschitz khi $\gamma \neq 0$ hoặc $\delta \neq 0$: một trong hai lớn lên như $|\mu|^{-|x|}$ theo một hướng. Vậy các hàm Lipschitz lại là các hàm $\alpha + \beta x$.
:::

::: solution exr:grow-z3-spheres
Với một điểm $(p, q, r)$ có $|p| + |q| + |r| = n$, hãy cố định $r$. Nếu $|r| = n$, thì $p = q = 0$. Nếu $|r| = n - j$ với $1 \leq j \leq n$, thì có $4j$ cặp $(p, q)$. Giá trị $r = 0$ xuất hiện một lần, và các giá trị khác xuất hiện hai lần. Vậy số các điểm là
$$ 2 + 4n + 2 \sum_{j=1}^{n-1} 4j = 2 + 4n + 4n(n - 1) = 4n^2 + 2 . $$
Tổng trên các mặt cầu là
$$ b(n) = 1 + 2n + 4 \cdot \frac{n(n + 1)(2n + 1)}{6} = \frac{(2n + 1)(3 + 2n^2 + 2n)}{3} . $$
:::

::: solution exr:grow-free-subgroup
Cho $L \geq 1$ không nhỏ hơn $|x|$ và $|y|$. Có $2^m$ từ có độ dài $m$ theo $x$ và $y$. Chúng cho các phần tử khác nhau có độ dài không quá $Lm$, nên $b(Lm) \geq 2^m$. Căn bậc $Lm$ cho $\omega \geq 2^{1/L} > 1$. Nếu $x$ và $y$ là các phần tử sinh tự do của một nhóm con tự do, thì hai từ khác nhau không có nghịch đảo là hai từ rút gọn khác nhau. Vậy chúng cho các phần tử khác nhau, và ta áp dụng được phần thứ nhất.
:::

::: solution exr:grow-bs
Với $\epsilon_0, \dots, \epsilon_n \in \{ 0, 1 \}$, lấy phần tử $a^{\epsilon_0} t \, a^{\epsilon_1} t \cdots a^{\epsilon_n} t$. Độ dài của nó không quá $2n + 2$. Chữ cái cuối tác động lên $u$ trước tiên. Vậy ánh xạ của phần tử này là
$$ u \mapsto \epsilon_0 + 2(\epsilon_1 + 2(\epsilon_2 + \dots + 2(\epsilon_n + 2u) \cdots )) = 2^{n+1}u + \sum_{i=0}^{n} \epsilon_i 2^i . $$
Một số chỉ có một khai triển nhị phân, nên $2^{n+1}$ ánh xạ này khác nhau. Theo @prop:wmet-bs-normal, các phần tử khác nhau. Do đó $b(2n + 2) \geq 2^{n+1}$.
:::

::: solution exr:grow-bounded-harmonic
Cho $s \in S$. Hàm $u(x) = f(x + s) - f(x)$ điều hòa, vì $\mathbb{Z}^2$ là abel, và nó bị chặn. Cho $M$ là cận trên đúng của nó, và chọn các điểm $x_k$ với $u(x_k) \to M$. Các hàm $f_k(x) = f(x_k + x)$ điều hòa, với cùng một cận như $f$. Như trong Bước 3 của chứng minh của @thm:grow-harmonic-exists, một dãy con hội tụ tại mỗi điểm đến một hàm điều hòa $F$, và hàm này cũng bị chặn. Ta có $F(x + s) - F(x) \leq M$ với mọi $x$, và với $x = 0$ thì có dấu bằng. Theo @lem:grow-maximum, hàm điều hòa $F(x + s) - F(x)$ là hàm hằng, nên nó bằng $M$. Khi đó $F(js) = F(0) + jM$ với mọi $j \geq 1$. Vì $F$ bị chặn, ta có $M = 0$.

Vậy $f(x + s) \leq f(x)$ với mọi $x$ và mọi $s \in S$. Thay $x$ và $s$ bằng $x + s$ và $-s$, ta được $f(x) \leq f(x + s)$. Vậy $f$ là hàm hằng.
:::

::: solution exr:grow-one-sequence
Ta nói rằng $G$ có tính chất $P(d)$ nếu có $C$ sao cho $b(n) \leq Cn^d$ với vô hạn số $n$. Như trước đây, ta có thể lấy $d$ là một số nguyên.

*Tính chất này được di truyền.* Cho $b_H(n) \leq c \, b_G(cn)$ với mọi $n \geq 1$, và cho $G$ có $P(d)$. Nếu $b_G(n) \leq Cn^d$ và $n \geq c$, đặt $k = \lfloor n/c \rfloor$. Khi đó $n \leq 2ck$ và $b_H(k) \leq c \, b_G(n) \leq cC(2ck)^d$. Có vô hạn số $k$ như vậy. Vậy theo @prop:grow-invariant, $P(d)$ không phụ thuộc vào các phần tử sinh, và nó truyền sang các nhóm con hữu hạn sinh và các nhóm thương. Một nhóm có $P(d)$ thì có tăng trưởng dưới hàm mũ, vì $b(n)^{1/n}$ có giới hạn và giới hạn đó là $1$ dọc theo một dãy con. Vậy @thm:grow-harmonic-exists, @lem:grow-milnor và @thm:grow-milnor-wolf đúng cho nó mà không cần thay đổi gì.

*Định lý Kleiner.* Chỉ Bước 3 của chứng minh dùng lũy thừa. Cho $b(n) \leq Cn^d$ và $2^J \leq n < 2^{J+1}$. Khi đó $u_J \leq d(J + 1) + \log_2 C$, và cận cho các phần tử của ma trận của $Q_R$ với $R = 2^J$ cho $v_J \leq (d + 2)J + c'$. Điều này đúng với vô hạn số $J$. Cho $w_j$ là một dãy không giảm thỏa mãn $w_J \leq eJ + c''$ với các $J$ này. Tổng của $w_{j+p} - w_j$ trên $j_0 \leq j \leq J - p$ không quá $p(w_J - w_{j_0})$, nên không quá $peJ$ cộng một hằng số. Khi $J$ lớn, số các $j$ này có $w_{j+p} - w_j > 4p(e + 1)$ lại chiếm ít hơn $\frac14$. Vậy có một tỉ lệ $j$ thỏa mãn ba cận, với cùng các hằng số. Phần còn lại không thay đổi.

*Định lý về nhóm unita.* Cho $\Gamma$ có $P(d)$ với một số nguyên $d \geq 1$. Theo nhận xét thứ nhất, $\Gamma_\epsilon$ và các nhóm thương của nó trong Bước 2 có tính chất này. Trong Bước 5, có vô hạn số $k$ với $b(k) \leq C'k^d$ đối với các phần tử sinh $S'$. Với $k$ lớn thuộc loại này, chọn $m$ với $3q \cdot 2^m \leq k < 6q \cdot 2^m$. Khi đó $2^{(d+1)m} \leq b(k) \leq C'(6q \cdot 2^m)^d$, nên $2^m \leq C'(6q)^d$. Điều này sai khi $m$ lớn.

*Hạt nhân.* Trong @lem:grow-kernel, cho $b_G(k) \leq Ck^d$ với $k \geq 2$, và đặt $n = \lfloor k/2 \rfloor$. Khi đó $(n + 1) \, b_K(n) \leq b_G(2n) \leq b_G(k) \leq C(2n + 1)^d \leq 3^d Cn^d$. Vậy $b_K(n) \leq 3^d C n^{d-1}$ với vô hạn số $n$, và $K$ có $P(d - 1)$.

*Định lý Gromov.* Khẳng định của phép quy nạp là một nhóm hữu hạn sinh có $P(d)$ thì lũy linh ảo. Với $d = 0$, hàm $b$ không quá $C$ tại vô hạn chỗ. Nó không giảm, nên $G$ là hữu hạn. Với $d \geq 1$, ba bước vẫn như cũ, dùng bốn phần ở trên.
:::

::: solution exr:grow-square-root
*Các phần.* Ta có $aca = (d, a)$, $d = (1, b)$, $b = (a, c)$ và $c = (a, d)$. Các cặp này là ảnh của $a, b, c, d$. Vậy $\sigma$ bảo toàn các tích trong cả hai phần. Phần thứ hai của $\sigma(w)$ là $w$, và phần thứ nhất là từ trong đó $a, b, c, d$ được thay bằng $d, 1, a, a$. Nó nằm trong $\langle a, d \rangle$. Nhóm này có không quá $8$ phần tử, vì $a^2 = d^2 = (ad)^4 = 1$, và nó có đúng $8$ phần tử vì $ad$ có cấp $4$ và $a$ không phải là lũy thừa của $ad$.

*Các độ dài.* Cho $w$ là một từ rút gọn có độ dài không quá $n$. Nó có không quá $\frac12(n + 1)$ chữ cái $a$, và mỗi chữ cái này trở thành ba chữ cái. Vậy $\sigma(w)$ có không quá $n + (n + 1) = 2n + 1$ chữ cái.

*Bất đẳng thức.* Với mỗi $u \in B(n)$, chọn một từ rút gọn có độ dài không quá $n$, và cho $\sigma(u) = (x_u, u)$ là phần tử ứng với ảnh của từ này. Với $u, v \in B(n)$, đặt
$$ g = \sigma(u) \cdot a \, \sigma(v) \, a = (x_u, u)(v, x_v) = (x_u v, \, u x_v) . $$
Độ dài của nó không quá $2(2n + 1) + 2 = 4n + 4$. Nếu ta biết $g$, $x_u$ và $x_v$, thì ta biết $u$ và $v$. Có $64$ cặp $(x_u, x_v)$. Vậy không quá $64$ cặp $(u, v)$ cho cùng một $g$, và $b(n)^2 \leq 64 \, b(4n + 4)$.

*Cận dưới.* Đặt $\beta(n) = b(n)/64$. Khi đó $\beta(4n + 4) \geq \beta(n)^2$. Theo bảng trong @sec:grow-opening, $b(7) = 176$, nên $\beta(7) \geq 2$. Đặt $n_0 = 7$ và $n_{i+1} = 4n_i + 4$. Khi đó $\beta(n_i) \geq 2^{2^i}$, và $n_i + \frac43 = 4^i \cdot \frac{25}{3}$. Với $n \geq 7$, chọn $i$ với $n_i \leq n < n_{i+1}$. Khi đó $n < 4^{i+1} \cdot \frac{25}{3}$, nên $2^i > \frac{\sqrt{3n}}{10}$, và ta có
$$ b(n) \geq b(n_i) \geq 2^{2^i} \geq 2^{0.17 \sqrt n} . $$
:::

::: solution exr:grow-abac
Theo @eq:grow-parts và @ex:grow-orders, ta có
$$ \begin{aligned} abac &= (c, a)(a, d) = (ca, ad) , \\ abad &= (c, a)(1, b) = (c, ab) , \\ acad &= (d, a)(1, b) = (d, ab) . \end{aligned} $$
Cấp của một cặp là bội chung nhỏ nhất của hai cấp. Phần tử $ca$ là nghịch đảo của $ac$, nên nó có cấp $8$, và $ad$ có cấp $4$. Vậy $abac$ có cấp $8$. Cấp của $c$ và của $d$ là $2$, và cấp của $ab$ là $16$. Vậy $abad$ và $acad$ có cấp $16$.
:::

::: solution exr:grow-linear
Cho $s(j)$ là số phần tử có độ dài $j$.

*Một mặt cầu nhỏ.* Có ít nhất $\frac{n}{2}$ số nguyên $k$ với $\frac{n}{2} < k \leq n$, và tổng các $s(k)$ của chúng không quá $b(n) \leq Cn$. Vậy một trong các $k$ này có $s(k) \leq 2C$. Ta cũng có $k > \frac{n}{2} \geq 4C^2 \geq 2C$, nên $s(k) \leq k$.

*Một từ vô hạn.* Sắp thứ tự tập $S$. Với mỗi $g \in G$, cho $w(g)$ là từ đứng đầu theo thứ tự từ điển trong các từ ngắn nhất cho $g$. Giả sử một đoạn của $w(g)$ thay được bằng một từ có cùng độ dài, cho cùng một phần tử và đứng trước đoạn đó. Khi đó $w(g)$ không phải là từ đứng đầu. Vậy mỗi đoạn của $w(g)$ lại là một từ $w(h)$. Có vô hạn từ $w(g)$, và $S$ là hữu hạn. Vậy có một chữ cái đầu $s_1$ xuất hiện vô hạn lần, trong các từ này có một chữ cái thứ hai $s_2$ xuất hiện vô hạn lần, và cứ như vậy. Điều này cho một từ vô hạn $\xi = s_1s_2s_3 \cdots$ sao cho mỗi đoạn hữu hạn của nó là một từ $w(h)$.

*Từ này trở nên tuần hoàn.* Cho $p(j)$ là số các đoạn khác nhau có độ dài $j$ trong $\xi$. Các đoạn khác nhau là các từ $w(h)$ của các phần tử $h$ khác nhau có độ dài $j$, nên $p(k) \leq s(k) \leq k$. Mỗi đoạn có thể được kéo dài về bên phải, nên $p$ không giảm. Nếu $p(1) = 1$, thì $\xi$ chỉ có một chữ cái, và nó tuần hoàn với một chu kỳ có độ dài $1$. Nếu $p(1) \geq 2$, thì $p(j) = p(j + 1)$ với một $j < k$ nào đó, vì nếu không thì $p(k) \geq k + 1$. Với $j$ này, sau mỗi đoạn có độ dài $j$ chỉ có thể là một chữ cái duy nhất. Trong $p(j) + 1$ vị trí đầu tiên của $\xi$, có hai vị trí mà cùng một đoạn có độ dài $j$ bắt đầu tại đó. Từ hai vị trí này, $\xi$ tiếp tục theo cùng một cách. Vậy $\xi$ kết thúc bằng $vvv \cdots$ với một từ $v$ có độ dài $l \leq p(j) \leq p(k) \leq 2C$.

*Nhóm con.* Mỗi đoạn của $\xi$ là một từ ngắn nhất, nên $|v^i| = il$ với $i \geq 1$. Vậy $v$ có cấp vô hạn. Đặt $Z = \langle v \rangle$, và cho $m$ là số các lớp kề $Zg$, hoặc $m = \infty$. Đồ thị có các đỉnh là các lớp kề và có các cạnh từ $Zg$ đến $Zgs$ là liên thông. Vậy có một lớp kề ứng với mỗi khoảng cách từ $Z$ cho đến khoảng cách lớn nhất, và ít nhất $\min(m, \lfloor \frac{n}{2} \rfloor + 1)$ lớp kề có khoảng cách không quá $\frac{n}{2}$. Trong mỗi lớp kề đó, lấy một phần tử $g$ với $|g| \leq \frac{n}{2}$. Các phần tử $v^ig$ với $|i| \, l \leq \frac{n}{2}$ khác nhau khi $i$ hoặc lớp kề khác nhau, và chúng nằm trong $B(n)$. Số các $i$ này là $2 \lfloor \frac{n}{2l} \rfloor + 1 \geq \frac{n}{2l} \geq \frac{n}{4C}$. Vậy ta có
$$ \frac{n}{4C} \cdot \min \Big( m, \Big\lfloor \frac{n}{2} \Big\rfloor + 1 \Big) \leq b(n) \leq Cn , $$
và số nhỏ nhất đó không quá $4C^2$. Vì $\lfloor \frac{n}{2} \rfloor + 1 > \frac{n}{2} \geq 4C^2$, số nhỏ nhất đó là $m$. Vậy $m \leq 4C^2$.

*Nhận xét.* Nguồn [@wilkievandendries1984] có một điều kiện về một mặt cầu và một cận khác cho chỉ số.
:::

::: solution exr:grow-harmonic-dimension
Số $E_n(f)$ là bình phương của một chuẩn, sinh bởi một tích vô hướng trên $\mathcal{H}_n$, vì một hàm có $E_n(f) = 0$ là hàm hằng. Với $|y| \leq 2$, ánh xạ tuyến tính $f \mapsto f(y) - f(1)$ trên $\mathcal{H}_n$ là tích với một phần tử $u_y \in \mathcal{H}_n$. Cho $M$ là ma trận đối xứng có các phần tử $u_y(x) - u_y(1)$, tức là các tích của $u_x$ và $u_y$. Xét ánh xạ từ $\mathcal{H}_n$ đến $\mathbb{R}^{B(2)}$ có các tọa độ $f(y) - f(1)$. Tích của ánh xạ này với toán tử liên hợp của nó là $M$. Vậy các trị riêng của $M$ là các giá trị của $\sum_{|x| \leq 2}(f(x) - f(1))^2$ trên các hướng trực giao với $E_n(f) = 1$, và trị riêng lớn nhất là giá trị lớn nhất. Một hàm trên $B(n)$ bằng $0$ trên mặt cầu thì trực giao với $\mathcal{H}_n$ đối với $E_n$. Vậy $u_y$ là hiệu của hai nghiệm của các phương trình tuyến tính, một nghiệm trên cả hình cầu và một nghiệm có các giá trị $0$ trên mặt cầu. Chương trình tìm cả hai bằng phương pháp gradient liên hợp.

| | $n = 3$ | $n = 5$ | $n = 9$ |
| --- | --- | --- | --- |
| $\mathbb{Z}^2$, thứ nhất và thứ hai | $20.34$ | $18.30$ | $16.99$ |
| $\mathbb{Z}^2$, thứ ba | $8.10$ | $2.86$ | $0.86$ |
| $H(\mathbb{Z})$, thứ nhất và thứ hai | $232.4$ | $137.9$ | $115.4$ |
| $H(\mathbb{Z})$, thứ ba | $232.4$ | $50.9$ | $15.1$ |

Trong cả hai nhóm, hai trị riêng vẫn lớn và trị riêng thứ ba trở nên nhỏ. Một hàm điều hòa $f$ với $\operatorname{Lip}(f) \leq 1$ có $E_n(f) \leq |S|$ với mọi $n$. Giả sử có ba hàm như vậy mà các thu hẹp của chúng trên $B(2)$ độc lập, sai khác các hằng số. Khi đó ba trị riêng sẽ luôn lớn hơn một cận dương. Vậy các số này gợi ý rằng không gian các hàm Lipschitz điều hòa có chiều $2$, sai khác các hằng số, trong cả hai nhóm. Với $\mathbb{Z}^2$, ta đã chứng minh điều này trong @ex:grow-harmonic. Chúng là các tổ hợp của $p$ và $q$.
:::

::: solution exr:grow-lean-submultiplicative
Ta dùng quy nạp theo $n$. Bước quy nạp dùng bất đẳng thức cho $n$ và $1$.

```lean
example (b : ℕ → ℕ) (k : ℕ) (h0 : b 0 = 1) (h1 : b 1 = 2 * k + 1)
    (hb : ∀ m n, b (m + n) ≤ b m * b n) (n : ℕ) :
    b n ≤ (2 * k + 1) ^ n := by
  induction n with
  | zero => simp [h0]
  | succ n ih =>
    calc b (n + 1) ≤ b n * b 1 := hb n 1
      _ ≤ (2 * k + 1) ^ n * (2 * k + 1) := by
        rw [h1]
        exact Nat.mul_le_mul_right _ ih
      _ = (2 * k + 1) ^ (n + 1) := (pow_succ _ n).symm
```
:::
