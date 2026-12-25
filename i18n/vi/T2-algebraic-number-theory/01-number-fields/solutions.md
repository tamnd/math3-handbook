---
title: "Lời giải"
source: content/T2-algebraic-number-theory/01-number-fields/solutions.md
source_hash: "2d170fe0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:nfld-opening
1. $(3 + \sqrt{-26})^3 = 27 + 27\sqrt{-26} - 9 \cdot 26 - 26\sqrt{-26} = -207 + \sqrt{-26}$. Chuẩn của nó là $207^2 + 26 = 35^3$, nên nó cho $x = 35$, $y = \pm 207$.
2. $35 = 5 \cdot 7 = (3 + \sqrt{-26})(3 - \sqrt{-26})$. Các chuẩn của bốn số là $25$, $49$, $35$ và $35$. Một nhân tử của một trong các số đó, không khả nghịch và cũng không liên kết với nó, có chuẩn $5$ hoặc $7$. Nhưng $a^2 + 26b^2$ nhận các giá trị $0, 1, 4, 9, 16, 25, 26, \dots$ và không bao giờ là $5$ hay $7$. Vậy cả bốn đều bất khả quy.
3. Ta cần $a^2 + cb^2 = 3$. Với $b = 0$ điều này là không thể. Vậy $c \leq 3$, và $c = 2$ được với $1 + 2$, còn $c = 3$ được với $0 + 3$. Với $c = 1$ ta sẽ cần $a^2 + b^2 = 3$, không có nghiệm. Câu trả lời là $c = 2$ và $c = 3$.
:::

::: answer chk:nfld-fields
1. Không. Bậc của $\sqrt 2$ là $2$, và nó sẽ phải chia hết $3$.
2. $\theta^5 = \theta^3\theta^2 = 2\theta^2$. Từ $\theta^3 = 2$ ta được $\theta^{-1} = \theta^2/2$.
3. Các vectơ của $1$ và $u = 2$ phụ thuộc, vì $u = 2 \cdot 1$. Vậy $k = 1$, và thuật toán trả về $x - 2$.
:::

::: answer chk:nfld-integers
1. $\sqrt 7/2$ có đa thức tối tiểu $x^2 - \tfrac74$, nên nó không phải là một số nguyên. $(3 + \sqrt{-7})/2$ là một nghiệm của $x^2 - 3x + 4$, nên nó là một số nguyên. $(1 + i)/\sqrt 2$ có bình phương $i$, nên nó là một nghiệm của $x^4 + 1$ và là một số nguyên.
2. $(1 + \sqrt{-5})(1 - \sqrt{-5}) = 6$ thuộc iđêan.
3. $b\theta^2 = (b\theta)\theta = (b + 3)\theta = b\theta + 3\theta = 3 + 3\theta + b$.
:::

::: answer chk:nfld-embeddings
1. Các liên hợp là $1 + \sqrt 2$ và $1 - \sqrt 2$. Trong $\mathbb{Q}(\sqrt 2, \sqrt 3)$ bốn số $\sigma_i(1 + \sqrt 2)$ là cùng hai liên hợp đó, mỗi liên hợp hai lần.
2. Trường có bậc $4$, và $i$ không có ảnh thực. Vậy $r_1 = 0$, và ký số là $(0, 2)$.
3. $r_1 + 2r_2 = 5$ cho $(5, 0)$, $(3, 1)$ và $(1, 2)$.
:::

::: answer chk:nfld-basis
1. Không. Bình phương của $\gamma = (\sqrt 2 + \sqrt 6)/2$ là $2 + \sqrt 3$, nên $\gamma$ là một nghiệm của $x^4 - 4x^2 + 1$ và là một số nguyên. Các tọa độ của nó trong danh sách là $0, \tfrac12, 0, \tfrac12$, và chúng không cùng thuộc $\mathbb{Z}$.
2. $\mathcal{O}_K \cong \mathbb{Z}^3$ như một nhóm, nên thương có $2^3 = 8$ phần tử.
3. Ma trận viết $1, a + bi$ theo cơ sở $1, i$ có định thức $b$. Vậy $b = \pm 1$, và $a$ là một số nguyên bất kỳ.
:::

::: answer chk:nfld-house
1. Các liên hợp của $\gamma = (1 + \sqrt 5)/2$ là $\gamma$ và $(1 - \sqrt 5)/2 = -1/\gamma$. Vậy nhà là $\gamma$. Các liên hợp của $1/\gamma$ là $1/\gamma$ và $-\gamma$, nên nhà của nó cũng là $\gamma$.
2. Cận là $\lvert a_1 \rvert \leq 3/2$, nên danh sách là $x - 1$, $x$, $x + 1$. Tất cả đều qua phép thử, và thuật toán trả về $1, 0, -1$.
3. Không. Tổng của $\alpha$ và liên hợp của nó là $\tfrac12$, và tích là $1$. Đa thức tối tiểu $x^2 - \tfrac12x + 1$ không thuộc $\mathbb{Z}[x]$, nên $\alpha$ không phải là một số nguyên, trong khi mọi căn của đơn vị là số nguyên.
:::

::: answer chk:nfld-roots-of-unity
1. $\varphi(m)$ phải chia hết $4$. Các cấp là $1, 2, 3, 4, 5, 6, 8, 10, 12$.
2. Theo câu trả lời thứ nhất, các giá trị chẵn có thể có của $w_K$ là $2, 4, 6, 8, 10, 12$. Vì $i \notin K$, $4 \nmid w_K$, và vì $\sqrt{-3} \notin K$, $3 \nmid w_K$. Vì $\zeta_5 \notin K$, $5 \nmid w_K$. Vậy $w_K = 2$.
3. $9$ là số lẻ, nên $w_K = 18$.
:::

## Bài tập

::: solution exr:nfld-golden
Cho $\alpha = (1 + \sqrt 5)/2$. Tổng và tích với liên hợp của nó là $1$ và $(1 - 5)/4 = -1$, nên $\alpha$ là một nghiệm của $x^2 - x - 1$. Nó vô tỉ, nên đây là đa thức tối tiểu của nó, và $\alpha$ là một số nguyên. Với $\beta = (1 + \sqrt 3)/2$ tổng là $1$ và tích là $(1 - 3)/4 = -\tfrac12$. Đa thức tối tiểu $x^2 - x - \tfrac12$ có một hệ số không thuộc $\mathbb{Z}$, nên $\beta$ không phải là một số nguyên theo @prop:nfld-minimal-polynomial.
:::

::: solution exr:nfld-inverse
Cho $\theta = \sqrt[3]{2}$. Từ $x^3 + 1 = (x + 1)(x^2 - x + 1)$ và $\theta^3 = 2$ ta được $(1 + \theta)(1 - \theta + \theta^2) = 3$. Vậy nghịch đảo là $\tfrac13 - \tfrac13\sqrt[3]{2} + \tfrac13\sqrt[3]{4}$.
:::

::: solution exr:nfld-signature-fourth
Đa thức $x^4 - 2$ bất khả quy theo tiêu chuẩn Eisenstein tại $2$. Các nghiệm của nó là $\pm\sqrt[4]{2}$ và $\pm i\sqrt[4]{2}$. Vậy các phép nhúng đưa $\theta = \sqrt[4]{2}$ đến bốn số này, tức là $u(\theta) \mapsto u(i^k\theta)$ với $k = 0, 1, 2, 3$. Hai nghiệm là thực, và hai nghiệm kia là một cặp phức. Ký số là $(2, 1)$.
:::

::: solution exr:nfld-norm-six
Vì $-2 \equiv 2 \pmod 4$, các số nguyên là $a + b\sqrt{-2}$ với chuẩn $a^2 + 2b^2$. Với $b = 0$ ta cần $a^2 \leq 6$, nên $a = 0, \pm 1, \pm 2$. Với $b = \pm 1$ ta cần $a^2 \leq 4$, nên lại có $a = 0, \pm 1, \pm 2$. Với $\lvert b \rvert \geq 2$ chuẩn ít nhất là $8$. Vậy có $15$ số. Chuẩn $0$ xuất hiện một lần, các chuẩn $1$, $2$ và $4$ mỗi chuẩn hai lần, và các chuẩn $3$ và $6$ mỗi chuẩn bốn lần. Trong mặt phẳng chúng tạo thành ba hàng, mỗi hàng năm điểm, bên trong đường tròn bán kính $\sqrt 6$.
:::

::: solution exr:nfld-minpoly
1. Cho $c$ là mẫu số chung nhỏ nhất của các hệ số của $m_\alpha$, được viết ở dạng tối giản. Khi đó $cm_\alpha \in \mathbb{Z}[x]$. Giả sử một số nguyên tố $p$ chia hết mọi hệ số của nó. Khi đó $p$ chia hết hệ số cao nhất $c$, và $(c/p)m_\alpha$ thuộc $\mathbb{Z}[x]$, trái với cách chọn $c$. Vậy $cm_\alpha$ nguyên bản. Đa thức $h$ cũng monic, vì $g$ và $m_\alpha$ đều monic, và cùng lập luận đó cho $e$.
2. Theo bổ đề Gauss, $(cm_\alpha)(eh) = ce \cdot g$ nguyên bản. Nhưng $ce$ chia hết mọi hệ số của $ce \cdot g$, vì $g \in \mathbb{Z}[x]$. Vậy $ce = 1$ và $c = 1$, tức là $m_\alpha \in \mathbb{Z}[x]$. Chiều còn lại của mệnh đề là định nghĩa.
:::

::: solution exr:nfld-square-root
1. $u$ là một nghiệm của đa thức monic $x^2 - a$ trên $\mathcal{O}_K$, nên nó nguyên trên $\mathcal{O}_K$. Theo @prop:nfld-fractions, phần 3, cho trường $K(u)$ thay cho $K$, nó là một số nguyên: $a$ thuộc $\mathcal{O}_{K(u)}$.
2. $u^2 - 1 = \sqrt 2$, nên $(u^2 - 1)^2 = 2$ và $u$ là một nghiệm của $x^4 - 2x^2 - 1$. Các nghiệm thỏa mãn $x^2 = 1 \pm \sqrt 2$. Với dấu $+$ chúng thực và vô tỉ, và với dấu $-$ chúng không thực, nên không có nhân tử tuyến tính trên $\mathbb{Q}$. Một nhân tử bậc hai chứa cặp phức hoặc hai nghiệm thực. Các tích của những nghiệm này là $\sqrt 2 - 1$ và $-1 - \sqrt 2$, đều vô tỉ. Vậy đa thức bất khả quy. Ký số là $(2, 1)$.
3. $u$ là một nghiệm của $x^2 - a$ với $a = u^2 \in \mathcal{O}_K$, nên đây là phần 1. Với $2u$ khẳng định là sai: $u = \tfrac12$ có $2u = 1$.
:::

::: solution exr:nfld-roots-sqrt2-i
Số $\zeta_8 = (1 + i)/\sqrt 2$ thuộc $K = \mathbb{Q}(\sqrt 2, i)$. Ngoài ra $\zeta_8^2 = i$ và $\zeta_8 + \zeta_8^{-1} = \sqrt 2$, nên $K = \mathbb{Q}(\zeta_8)$. Theo @ex:nfld-cyclotomic-w, $w_K = 8$, và các căn của đơn vị là các lũy thừa của $\zeta_8$, tức là $\pm 1$, $\pm i$ và $(\pm 1 \pm i)/\sqrt 2$.
:::

::: solution exr:nfld-infinitely-many-primes
1. Cho $\mathfrak{p}$ là một iđêan nguyên tố khác không. Nó chứa một số nguyên dương $m$ theo @prop:nfld-fractions, và $m \neq 1$. Iđêan là nguyên tố, nên nó chứa một ước nguyên tố $p$ của $m$. Nếu nó chứa một số nguyên tố thứ hai $q$, thì nó sẽ chứa $1 = sp + tq$.
2. Mở rộng $\mathbb{Z} \subseteq \mathcal{O}_K$ là nguyên. Với mỗi số nguyên tố $p$ có một iđêan nguyên tố $\mathfrak{p}$ của $\mathcal{O}_K$ với $\mathfrak{p} \cap \mathbb{Z} = (p)$. Các $p$ khác nhau cho các iđêan khác nhau, và có vô hạn số nguyên tố.
3. $\mathcal{O}_K/\mathfrak{p}$ là một miền nguyên, và nó hữu hạn theo @cor:nfld-ideal-rank. Trong một miền nguyên hữu hạn, phép nhân với $a \neq 0$ là đơn ánh, nên nó là toàn ánh, và $a$ có một nghịch đảo. Vậy thương là một trường.
:::

::: solution exr:nfld-subring
1. Cho $\alpha \in S$. Khi đó $\mathbb{Z}[\alpha] \subseteq S$, và $S$ là một vành con của $K$ mà là một $\mathbb{Z}$-môđun hữu hạn sinh. Theo A7, @thm:intx-integral-criteria, $\alpha$ nguyên trên $\mathbb{Z}$. Chính vành $\mathcal{O}_K$ hữu hạn sinh theo @thm:nfld-integral-basis, nên nó là vành lớn nhất như vậy.
2. Cho $a_1/2^{k_1}, \dots, a_r/2^{k_r}$ là các phần tử của $\mathbb{Z}[\tfrac12]$, và cho $k$ là số lớn nhất trong các $k_i$. Mọi tổng của chúng với hệ số nguyên thuộc $2^{-k}\mathbb{Z}$. Số $2^{-k-1}$ thì không.
:::

::: solution exr:nfld-denominator
1. Nhân $c\alpha^d + c_1\alpha^{d-1} + \dots + c_d = 0$ với $c^{d-1}$. Điều này cho $(c\alpha)^d + c_1(c\alpha)^{d-1} + cc_2(c\alpha)^{d-2} + \dots + c^{d-1}c_d = 0$, một phương trình monic có hệ số nguyên.
2. Các số nguyên $k$ sao cho $k\alpha$ là một số nguyên đại số tạo thành một iđêan của $\mathbb{Z}$, vì $\mathcal{O}_K$ là một vành. Nó được sinh bởi $m$, và nó chứa $c$, nên $m \mid c$. Đa thức tối tiểu của $\alpha$ là $m_\alpha = x^d + b_1x^{d-1} + \dots + b_d$ với $b_i = c_i/c$. Đa thức tối tiểu của $m\alpha$ có các hệ số $m^ib_i$, và chúng thuộc $\mathbb{Z}$ theo @prop:nfld-minimal-polynomial. Vậy $m^db_i = m^{d-i}m^ib_i \in \mathbb{Z}$, tức là $c \mid m^dc_i$ với mọi $i$. Các số $c, c_1, \dots, c_d$ có ước chung lớn nhất $1$, nên $1$ là một tổ hợp của chúng, và $c \mid m^d$.
3. Đa thức nguyên bản là $8x^2 - 1$, nên $c = 8$. Số $m\alpha = m/\sqrt 8$ có bình phương $m^2/8$, và nó là một số nguyên khi và chỉ khi $8 \mid m^2$. Vậy $m = 4$, và $4\alpha = \sqrt 2$. Ở đây $4 \mid 8$ và $8 \mid 16$.
:::

::: solution exr:nfld-roots-of-unity
1. Với một lũy thừa nguyên tố $p^k$ có $k \geq 1$ ta có $\varphi(p^k)^2/p^k = p^{k-2}(p - 1)^2$. Với $p$ lẻ số này ít nhất là $(p - 1)^2/p > 1$. Với $p = 2$ nó là $2^{k-2}$, ít nhất là $1$ với $k \geq 2$ và bằng $\tfrac12$ với $k = 1$. Cả $\varphi(m)^2$ và $m$ đều có tính nhân, nên $\varphi(m)^2/m \geq \tfrac12$.
2. Cho $\zeta \in K$ có cấp $m$. Khi đó $\varphi(m) = [\mathbb{Q}(\zeta) : \mathbb{Q}]$ chia hết $n$, nên $\sqrt{m/2} \leq n$ và $m \leq 2n^2$. Vậy $\mu_K$ được chứa trong tập các nghiệm của $x^m - 1$ với hữu hạn $m$, và nó hữu hạn. Là một nhóm con hữu hạn của $K^\times$, nó cyclic (A3, @prop:fab-field-cyclic). Phần tử sinh của nó có cấp $w_K$, nên $w_K \leq 2n^2$.
3. $w_K$ chẵn với $\varphi(w_K) \mid 4$, nên $w_K \in \{2, 4, 6, 8, 10, 12\}$. Các trường $\mathbb{Q}(\zeta_8)$, $\mathbb{Q}(\zeta_{10})$ và $\mathbb{Q}(\zeta_{12})$ có bậc $4$ và $w_K = 8, 10, 12$ theo @ex:nfld-cyclotomic-w. Trường hoàn toàn thực $\mathbb{Q}(\sqrt 2, \sqrt 3)$ có $w_K = 2$. Các trường $\mathbb{Q}(i, \sqrt 5)$ và $\mathbb{Q}(\sqrt{-3}, \sqrt 5)$ có $w_K = 4$ và $w_K = 6$. Với trường thứ nhất, $w_K$ là một bội của $4$, nên nó là $4$, $8$ hoặc $12$. Với $8$ hoặc $12$ trường sẽ là $\mathbb{Q}(\zeta_8)$ hoặc $\mathbb{Q}(\zeta_{12})$ và chứa $\sqrt 2$ hoặc $\sqrt 3$. Các số thực trong $\mathbb{Q}(i, \sqrt 5)$ tạo thành trường $\mathbb{Q}(\sqrt 5)$, không chứa số nào trong hai số đó. Với trường thứ hai, $w_K$ là $6$ hoặc $12$, và với $12$ trường lại sẽ chứa $\sqrt 3$.
:::

::: solution exr:nfld-two-cos
Cho $\beta \in \mathbb{C}$ là một nghiệm của $x^2 - \alpha x + 1$ với một trong các liên hợp $\alpha \in \mathbb{C}$. Khi đó $\beta \neq 0$, và $\beta$ nguyên trên các số nguyên của $\mathbb{Q}(\alpha)$, nên nó là một số nguyên đại số. Cho $L = \mathbb{Q}(\beta)$, chứa $\alpha = \beta + 1/\beta$. Với một phép nhúng $\sigma$ của $L$ số $\sigma(\beta)$ là một nghiệm của $x^2 - \sigma(\alpha)x + 1$, và $\sigma(\alpha)$ là một liên hợp của $\alpha$, nên nó thực và thuộc $[-2, 2]$. Nếu $\lvert \sigma(\alpha) \rvert < 2$, hai nghiệm là một cặp phức có tích $1$, nên chúng có giá trị tuyệt đối $1$. Nếu $\sigma(\alpha) = \pm 2$, cả hai nghiệm là $\pm 1$. Vậy mọi liên hợp của $\beta$ có giá trị tuyệt đối $1$. Theo @thm:nfld-kronecker, $\beta$ là một căn của đơn vị, $\beta = e^{\pi ir}$ với $r \in \mathbb{Q}$, và $\alpha = \beta + \overline{\beta} = 2\cos(r\pi)$.

Ngược lại, cho $\alpha = 2\cos(r\pi) = \beta + \beta^{-1}$ với $\beta = e^{\pi ir}$. Cả hai số hạng là căn của đơn vị, nên $\alpha$ là một số nguyên đại số. Một phép nhúng của $\mathbb{Q}(\beta)$ đưa $\beta$ đến một căn của đơn vị $\eta$, và $\alpha$ đến $\eta + \eta^{-1} = 2\operatorname{Re}\eta \in [-2, 2]$.
:::

::: solution exr:nfld-plastic
1. Một nghiệm hữu tỉ sẽ là $\pm 1$, và $f(1) = f(-1) = -1$. Vậy đa thức bậc ba $f$ bất khả quy. Đạo hàm $3x^2 - 1$ triệt tiêu tại $\pm 1/\sqrt 3$. Cực đại địa phương ở $-1/\sqrt 3$, với giá trị $\tfrac{2}{3\sqrt 3} - 1 < 0$. Vậy $f$ âm trên $(-\infty, 1/\sqrt 3]$, và nó tăng sau đó. Có một nghiệm thực $\rho$, và $f(1) = -1 < 0 < 5 = f(2)$ cho $1 < \rho < 2$. Thực ra $\rho \approx 1.3247$.
2. Các nghiệm còn lại là một cặp $\eta, \overline{\eta}$. Tích của ba nghiệm là $1$, nên $\lvert \eta \rvert^2 = 1/\rho < 1$.
3. $t_k = \rho^k + \eta^k + \overline{\eta}^k$ là vết của một số nguyên của $\mathbb{Q}(\rho)$, nên nó thuộc $\mathbb{Z}$ (A7, @lem:intx-trace-integral). Khoảng cách từ $\rho^k$ đến $t_k$ không quá $2\lvert \eta \rvert^k = 2\rho^{-k/2}$, và nó tiến đến $0$.
:::

::: solution exr:nfld-resultant-sum
1. Cho $\alpha_i$ và $\beta_j$ là các nghiệm của $f$ và $g$. Theo A5, @prop:splf-resultant-sum, $h(y) = \prod_{i,j}(y - \alpha_i - \beta_j)$ là monic bậc $\deg f \cdot \deg g$, có nghiệm $\alpha + \beta$. Các hệ số của nó là các đa thức trên $\mathbb{Z}$ theo các $\alpha_i$ và $\beta_j$, đối xứng theo các $\alpha_i$ và theo các $\beta_j$. Định lý về các đa thức đối xứng đúng trên vành $\mathbb{Z}$ (A5, @thm:splf-symmetric-fundamental). Vậy mỗi hệ số là một đa thức trên $\mathbb{Z}$ theo các hệ số của $f$ và $g$, và các hệ số này thuộc $\mathbb{Z}$ theo @prop:nfld-minimal-polynomial. Lập luận này không dùng việc $\mathcal{O}_K$ là một vành.
2. Nếu $y = \sqrt 2 + \sqrt[3]{2}$, thì $(y - \sqrt 2)^3 = 2$, tức là $y^3 + 6y - 2 = \sqrt 2(3y^2 + 2)$. Tích của phương trình này với liên hợp của nó qua $\sqrt 2 \mapsto -\sqrt 2$ là $(y^3 + 6y - 2)^2 - 2(3y^2 + 2)^2 = 0$. Vậy
$$ h(y) = y^6 - 6y^4 - 4y^3 + 12y^2 - 24y - 4 . $$
3. Lấy $\prod_{i,j}(y - \alpha_i\beta_j)$. Nó là monic và có nghiệm $\alpha\beta$. Các hệ số của nó đối xứng theo các $\alpha_i$ và theo các $\beta_j$, và là các đa thức theo chúng trên $\mathbb{Z}$, nên phần 1 áp dụng được nguyên văn.
:::

::: solution exr:nfld-smallest-house
1. Đa thức $x^n - 2$ bất khả quy theo tiêu chuẩn Eisenstein, và các nghiệm của nó có giá trị tuyệt đối $2^{1/n}$. Vậy có một số nguyên bậc $n$ với nhà $2^{1/n} > 1$. Theo @thm:nfld-bounded có hữu hạn số nguyên bậc $n$ với nhà không quá $2^{1/n}$. Nhà nhỏ nhất lớn hơn $1$ trong số đó là $M_n$.
2. Với $n = 1$ các nhà là $0, 1, 2, \dots$, nên $M_1 = 2$. Cho $\alpha$ có bậc $2$, liên hợp $\alpha'$ và nhà $H > 1$. Nếu $\lvert \alpha\alpha' \rvert \geq 2$, thì $H^2 \geq 2$. Nếu không thì $\alpha\alpha' = \pm 1$, vì nó là một số nguyên khác không. Một cặp phức sẽ có $\lvert \alpha \rvert^2 = 1$, nên $\alpha$ và $\alpha'$ là thực với các giá trị tuyệt đối $H$ và $1/H$. Số nguyên hữu tỉ $\lvert \alpha + \alpha' \rvert$ là $H + 1/H$ hoặc $H - 1/H$. Trong trường hợp thứ nhất nó lớn hơn $2$, nên nó ít nhất là $3$, và $H > 2$. Trong trường hợp thứ hai nó dương, nên $H \geq 1 + 1/H$ và $H \geq (1 + \sqrt 5)/2 > \sqrt 2$. Vậy $M_2 \geq \sqrt 2$, và phần 1 cho đẳng thức.
3. Ta có $(1 + 1/n)^n \geq 2$, nên $M_n \leq 2^{1/n} \leq 1 + 1/n$. Cận của Dimitrov và $e^t \geq 1 + t$ cho $M_n \geq 2^{1/(4n)} \geq 1 + (\log 2)/(4n)$. Vậy $n(M_n - 1)$ nằm giữa $(\log 2)/4$ và $1$. Chứng minh của cận dưới nằm ngoài phạm vi cuốn sách này.
4. @alg:nfld-bounded với $B = 3/2$ cho thấy $M_3 \approx 1.1510$, với các nghiệm của $x^3 + x^2 - 1$ và $x^3 - x^2 + 1$. Số này nhỏ hơn $2^{1/3} \approx 1.2599$. Nếu $\rho$ là nghiệm thực của $x^3 - x - 1$, thì $1/\rho$ là một nghiệm của $x^3 + x^2 - 1$, và nhà là $\sqrt\rho$.
:::

::: solution exr:nfld-four-squares
1. Với một phép nhúng thực $\sigma$, $\sigma(\sum \beta_i^2) = \sum \sigma(\beta_i)^2 \geq 0$. Giá trị khác $0$, vì tổng khác $0$ và $\sigma$ đơn ánh.
2. Các liên hợp $2 \pm \sqrt 2$ dương. Một bình phương $(a + b\sqrt 2)^2 = a^2 + 2b^2 + 2ab\sqrt 2$ với $a, b \in \mathbb{Z}$ có hệ số của $\sqrt 2$ chẵn, và một tổng các bình phương cũng vậy. Hệ số của $2 + \sqrt 2$ là $1$. Trong $\mathbb{Q}(\sqrt 2)$ ta có
$$ \Bigl(\frac{\sqrt 2}{2}\Bigr)^2 + \Bigl(\frac{2 + \sqrt 2}{2}\Bigr)^2 = \frac{2 + 6 + 4\sqrt 2}{4} = 2 + \sqrt 2 . $$
3. Phép nhúng duy nhất của $\mathbb{Q}$ là thực, nên một phần tử hoàn toàn dương là một phân số dương $a/b = ab/b^2$ với $a, b \geq 1$. Theo định lý Lagrange $ab = \sum_{i=1}^4 c_i^2$ với các số nguyên $c_i$, nên $a/b = \sum_i (c_i/b)^2$.
4. $\mathbb{Q}(i)$ không có phép nhúng thực, nên điều kiện là rỗng, và định lý nói rằng mọi phần tử là một tổng của bốn bình phương. Ở đây hai là đủ: $z = \bigl(\tfrac{z+1}{2}\bigr)^2 - \bigl(\tfrac{z-1}{2}\bigr)^2 = \bigl(\tfrac{z+1}{2}\bigr)^2 + \bigl(\tfrac{i(z-1)}{2}\bigr)^2$. Định lý tổng quát có trong bài báo của Siegel.
:::

::: solution exr:nfld-compute
Hàm `Bounded` của chương trình ví dụ tìm được $3$ đa thức bậc $1$, $9$ đa thức bậc $2$ và $28$ đa thức bậc $3$. Vậy có $3 + 18 + 84 = 105$ số nguyên, một trong số đó là $0$. Ở bậc $3$ các cận là $\lvert a_1 \rvert \leq 4$, $\lvert a_2 \rvert \leq 6$ và $\lvert a_3 \rvert \leq 3$, và chương trình thử $9 \cdot 13 \cdot 7 = 819$ đa thức. Không có số nguyên bậc $3$ nào có nhà bằng $1$, phù hợp với @thm:nfld-kronecker: không có $m$ nào với $\varphi(m) = 3$. Nhà nhỏ nhất lớn hơn $1$ xấp xỉ $1.1510$, với các nghiệm của $x^3 + x^2 - 1$ và $x^3 - x^2 + 1$.
:::

::: solution exr:nfld-lean
```lean
import Mathlib.NumberTheory.NumberField.Basic

open NumberField in
example (x : 𝓞 ℚ) : ∃ n : ℤ, (x : ℚ) = n := by
  obtain ⟨n, hn⟩ := IsIntegrallyClosed.isIntegral_iff.mp x.isIntegral_coe
  exact ⟨n, by simpa using hn.symm⟩
```

Dòng thứ nhất biến tính nguyên trên $\mathbb{Z}$ thành một số nguyên `n` có ảnh `x` trong $\mathbb{Q}$. Dòng thứ hai viết lại ảnh đó thành phép ép kiểu thông thường của `n`.
:::
