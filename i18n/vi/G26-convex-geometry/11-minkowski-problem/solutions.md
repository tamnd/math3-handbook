---
title: "Lời giải"
source: content/G26-convex-geometry/11-minkowski-problem/solutions.md
source_hash: "e6d3cd1e"
translator: agent
reviewed_by: ""
---

::: solution exr:mnkp-three-bodies
*Hộp.* Nó có sáu mặt tối đa. Hai mặt có pháp tuyến $\pm e_1$ có diện tích $bc$, và tương tự cho các mặt còn lại. Vậy
$$ S_K = bc(\delta_{e_1} + \delta_{-e_1}) + ca(\delta_{e_2} + \delta_{-e_2}) + ab(\delta_{e_3} + \delta_{-e_3}) . $$
Các nguyên tử đi thành từng cặp có khối lượng bằng nhau tại $\pm e_i$, nên trọng tâm là $0$.

*Hình trụ.* Gọi $Z$ là hình trụ, đặt $u(\theta) = (\cos\theta, \sin\theta, 0)$, và gọi $\lambda$ là độ đo độ dài trên đường tròn lớn $S^2 \cap e_3^\perp$. Với $m \ge 3$, gọi $P_m$ là lăng trụ có chiều cao $t$, có đáy là $m$-giác đều với các đỉnh $r u(2\pi k/m)$. Đáy trên và đáy dưới có diện tích $\frac{m}{2} r^2 \sin(2\pi/m)$ và các pháp tuyến $\pm e_3$. Các mặt bên gồm $m$ hình chữ nhật có diện tích $2 r t \sin(\pi/m)$, với các pháp tuyến $u(\theta_k)$, $\theta_k = (2k + 1)\pi/m$. Vậy với $f \in C(S^2)$,
$$ \int f \, dS_{P_m} = \frac{m r^2 \sin(2\pi/m)}{2} \big( f(e_3) + f(-e_3) \big) + \frac{r t \sin(\pi/m)}{\pi/m} \sum_{k=0}^{m-1} f(u(\theta_k)) \, \frac{2\pi}{m} . $$
Thừa số thứ nhất tiến tới $\pi r^2$, thừa số thứ hai tiến tới $rt$, và tổng ở cuối là một tổng Riemann của $\int_0^{2\pi} f(u(\theta)) \, d\theta$. Lăng trụ thỏa mãn $P_m \subseteq Z$, và mỗi điểm của $Z$ cách $P_m$ không quá $r(1 - \cos(\pi/m))$. Vậy $P_m \to Z$, và $S_{P_m} \to S_Z$ yếu theo phần 5 của @thm:mixv-area-measure. Ánh xạ $\theta \mapsto u(\theta)$ đi đúng một vòng quanh đường tròn lớn với tốc độ $1$, nên $\int f \, d\lambda = \int_0^{2\pi} f(u(\theta)) \, d\theta$. Do đó vế phải tiến tới $\int f \, d\mu$ với độ đo $\mu = \pi r^2 (\delta_{e_3} + \delta_{-e_3}) + r t \, \lambda$, và $\int f \, dS_Z = \int f \, d\mu$ với mọi $f \in C(S^2)$. Các tích phân này xác định một độ đo Borel hữu hạn trên $S^2$ (@thm:rmk-riesz, @thm:rmk-regular). Vậy
$$ S_Z = \pi r^2 (\delta_{e_3} + \delta_{-e_3}) + r t \, \lambda . $$
Khối lượng là $2\pi r^2 + 2\pi r t$, bằng diện tích của biên. Trọng tâm là $0$, vì $\int_0^{2\pi} u(\theta) \, d\theta = 0$.

*Nửa hình cầu.* Đặt $H = B \cap \{x_3 \ge 0\}$ và $\mu = \sigma|_{\{u_3 > 0\}} + \pi \delta_{-e_3}$. Ta chứng minh $S_H = \mu$ qua ba bước.

*Bước 1: nơi độ đo tập trung.* Đặt $F = \{u \in S^2 : u_3 \ge 0\} \cup \{-e_3\}$, một tập đóng. Với $k \ge 1$, chọn một tập hữu hạn $W_k$ trong $\{u_3 \ge 0\} \cap S^2$ sao cho mỗi điểm của nửa mặt cầu này cách $W_k$ không quá $1/k$. Đặt $P_k = \{x : x_3 \ge 0, \; \langle x, w \rangle \le 1 \text{ với } w \in W_k\}$. Khi đó $H \subseteq P_k$. Xét một điểm $x \in P_k$ có $|x| > 1$. Khi đó $x/|x|$ thuộc nửa mặt cầu, và một $w \in W_k$ nào đó thỏa mãn $|w - x/|x|| \le 1/k$, nên $\langle x/|x|, w \rangle \ge 1 - 1/(2k^2)$. Vì $\langle x, w \rangle \le 1$, ta có $|x| \le (1 - 1/(2k^2))^{-1} = R_k$. Vậy $H \subseteq P_k \subseteq R_k H$, và $P_k \to H$. Theo phần 2 của @thm:pltp-facets, các pháp tuyến của mặt tối đa của $P_k$ nằm trong $W_k \cup \{-e_3\} \subseteq F$. Lấy một hàm liên tục $f \ge 0$ bằng $0$ trên $F$. Khi đó $\int f \, dS_{P_k} = 0$, và giới hạn yếu cho $\int f \, dS_H = 0$. Các hàm $\min(1, j \operatorname{dist}(u, F))$ tăng tới hàm chỉ thị của phần bù của $F$, nên $S_H(S^2 \setminus F) = 0$ theo @thm:mct-dominated.

*Bước 2: các bóng.* Cho $v$ là một vectơ đơn vị. Vì $H|v^\perp = H|(-v)^\perp$, ta có thể lấy $v_3 \ge 0$. Quay quanh trục $x_3$ để có $v = (s, 0, c)$ với $s, c \ge 0$. Các vectơ $e_2$ và $w = (c, 0, -s)$ tạo thành một cơ sở trực chuẩn của $v^\perp$, và $x$ có các tọa độ $y = x_2$ và $z = \langle x, w \rangle$. Đường thẳng đi qua điểm $(y, z)$ của hình tròn đơn vị và song song với $v$ cắt $B$ tại các điểm $(cz, y, -sz) + \tau v$ với $|\tau| \le \rho = (1 - y^2 - z^2)^{1/2}$. Tọa độ thứ ba lớn nhất của chúng là $-sz + c\rho$. Vậy đường thẳng cắt $H$ khi và chỉ khi $z \le 0$, hoặc $z > 0$ và $c^2 (1 - y^2 - z^2) \ge s^2 z^2$, tức là $z \le c(1 - y^2)^{1/2}$. Bóng gồm một nửa hình tròn và một nửa hình elip có các bán trục $1$ và $c$:
$$ |H | v^\perp|_2 = \frac{\pi}{2} (1 + |v_3|) . $$
Bây giờ ta tính vế tương ứng cho $\mu$. Theo phần 2 của @thm:mixv-cauchy, $\int_{S^2} |\langle u, v \rangle| \, d\sigma = 2\pi$. Ánh xạ $u \mapsto -u$ giữ nguyên $\sigma$ và hạch, nên nửa $\{u_3 > 0\}$ đóng góp $\pi$. Vậy $\frac12 \int |\langle u, v \rangle| \, d\mu = \frac12 (\pi + \pi |v_3|)$, cùng một giá trị. Theo @eq:mnkp-shadow và @thm:mnkp-cosine, $S_H$ và $\mu$ có cùng phần chẵn.

*Bước 3: phần lẻ.* Cho $A$ là một tập Borel trong $\{u_3 > 0\} \setminus \{e_3\}$. Khi đó $-A$ không giao với $F$, nên $S_H(-A) = 0$ theo Bước 1, và điều này cũng đúng cho $\mu$. Hai phần chẵn trùng nhau, nên $S_H(A) = \mu(A) = \sigma(A)$. Đường xích đạo $E = \{u_3 = 0\}$ thỏa mãn $E = -E$, nên $S_H(E) = \mu(E) = 0$. Các phần chẵn tại $e_3$ cho $S_H\{e_3\} + S_H\{-e_3\} = \mu\{e_3\} + \mu\{-e_3\} = \pi$. Trọng tâm là $0$ theo phần 2 của @prop:mnkp-area-measure, và tọa độ thứ ba của nó là
$$ 0 = \int_{\{u_3 > 0\}} u_3 \, d\sigma + S_H\{e_3\} - S_H\{-e_3\} = \pi + S_H\{e_3\} - S_H\{-e_3\} . $$
Vậy $S_H\{e_3\} = 0$ và $S_H\{-e_3\} = \pi$. Cùng với Bước 1, điều này cho $S_H = \mu$. Khối lượng $2\pi + \pi$ là diện tích của biên, và phép tính trọng tâm ở trên là phần 2 cho $H$.
:::

::: solution exr:mnkp-six-vectors
Các vectơ đã được xếp theo thứ tự các góc của chúng. Các cạnh là $J^{-1} v$ với phép quay một phần tư vòng $J$ của Mục 11.1, nên $J^{-1}(x, y) = (-y, x)$: $(0, 4)$, $(-3, 1)$, $(-2, -2)$, $(1, -3)$, $(2, -1)$, $(2, 1)$. Bắt đầu từ $0$ và cộng lần lượt các cạnh này. Các đỉnh là
$$ (0, 0), \; (0, 4), \; (-3, 5), \; (-5, 3), \; (-4, 0), \; (-2, -1) . $$
Đa giác chạy theo chiều dương, nên pháp tuyến ngoài của cạnh $J^{-1} v$ là $J J^{-1} v / |v| = v / |v|$, và cạnh này có độ dài $|v|$. Các độ dài là $4$, $\sqrt{10}$, $2\sqrt2$, $\sqrt{10}$, $\sqrt5$, $\sqrt5$. Công thức dây giày cho
$$ \frac12 \big( 0 + 12 + 16 + 12 + 4 + 0 \big) = 22 . $$
Phép thử `TestPolygons` của `examples/G26/minkowski` cũng tìm ra diện tích này.
:::

::: solution exr:mnkp-cube-diagonal
Đặt $v = (1, 1, 1)/\sqrt3$. Hình lập phương có $S_C = \sum_i (\delta_{e_i} + \delta_{-e_i})$, và $|\langle \pm e_i, v \rangle| = 1/\sqrt3$. Theo @eq:mixv-cauchy,
$$ |C | v^\perp|_2 = \frac12 \cdot 6 \cdot \frac{1}{\sqrt3} = \sqrt3 . $$
Hai đỉnh $0$ và $(1, 1, 1)$ đều được chiếu thành $0$, tâm của bóng. Đỉnh $e_1$ được chiếu thành $e_1 - \frac13(1, 1, 1) = \frac13(2, -1, -1)$, một vectơ có độ dài $\sqrt{2/3}$. Sáu đỉnh khác $0$ và $(1, 1, 1)$ cho các vectơ $\frac13(2, -1, -1)$, $\frac13(1, 1, -2)$ và các ảnh của chúng qua các hoán vị và $-I$. Mỗi vectơ có độ dài $\sqrt{2/3}$, và hai vectơ kề nhau tạo góc $60^\circ$, vì $\langle (2, -1, -1), (1, 1, -2) \rangle = 3 = \frac12 \cdot 6$. Bóng là bao lồi của các điểm này, một hình lục giác đều cạnh $\sqrt{2/3}$. Diện tích của nó là $\frac{3\sqrt3}{2} \cdot \frac23 = \sqrt3$.
:::

::: solution exr:mnkp-blaschke-plane
Trong mặt phẳng, $n - 1 = 1$, nên $S_K = S(K, \cdot)$ tuyến tính theo $K$ theo phần 4 của @thm:mixv-area-measure. Đây cũng là phần (a) của @exr:mnkp-plane-sum. Vậy $S_{K + L} = S_K + S_L = S_{K \# L}$. Vật thể $K + L$ chứa một ảnh tịnh tiến của $K$, nên nó có điểm trong. Theo @thm:mnkp-uniqueness, $K \# L$ là một ảnh tịnh tiến của $K + L$. Cụm từ này là cần thiết, vì @def:mnkp-blaschke-sum chỉ xác định $K \# L$ sai khác một phép tịnh tiến. Chẳng hạn, $K \# L$ có thể là $K + L + x$ với $x$ bất kỳ, và bản thân $K + L$ là một cách chọn.
:::

::: solution exr:mnkp-why-balance
Gọi $\pi$ là phép chiếu trực giao lên $v^\perp$, và viết $P = \{x : \langle x, u_i \rangle \le h_i\}$, với $F_i = P \cap \{\langle x, u_i \rangle = h_i\}$. Gọi $I_+$ là tập các chỉ số $i$ thỏa mãn $\langle u_i, v \rangle > 0$.

*Các điểm trên cùng.* Cho $y \in \pi(P)$. Tập $\{\tau : y + \tau v \in P\}$ là một đoạn compact $[s, t]$, và $x = y + t v$ thuộc $P$. Nếu mọi $i$ với $\langle x, u_i \rangle = h_i$ đều thỏa mãn $\langle u_i, v \rangle \le 0$, thì $x + \varepsilon v \in P$ với $\varepsilon > 0$ đủ nhỏ. Vậy $x \in F_i$ với một $i \in I_+$ nào đó, và $\pi(P) = \bigcup_{i \in I_+} \pi(F_i)$. Ngược lại, cho $i \in I_+$ và $x \in F_i$. Khi đó $\langle x + \varepsilon v, u_i \rangle > h_i$ với $\varepsilon > 0$, nên $x$ là điểm trên cùng của $P$ phía trên $\pi(x)$. Do đó một điểm của $\pi(F_i) \cap \pi(F_j)$, với $i \ne j$ trong $I_+$, là ảnh của một điểm của $F_i \cap F_j$. Giao này là một mặt có số chiều không quá $n - 2$, và ảnh của nó có thể tích $(n-1)$ chiều bằng $0$.

*Thừa số.* Đặt $c = \langle u_i, v \rangle$, và gọi $b$ là một vectơ đơn vị của $u_i^\perp$ trực giao với $E = u_i^\perp \cap v^\perp$, hoặc một vectơ đơn vị bất kỳ của $u_i^\perp$ nếu $c = \pm 1$. Ánh xạ $\pi$ giữ cố định mọi điểm của $E$, và $v = \langle v, b \rangle b + c u_i$ cho $\pi b \perp E$ và $|\pi b|^2 = 1 - \langle v, b \rangle^2 = c^2$, nên $|\pi(F_i)|_{n-1} = |c| \, a_i$ theo @thm:cvar-linear trong số chiều $n - 1$.

Vậy $|P | v^\perp|_{n-1} = \sum_{i \in I_+} a_i \langle u_i, v \rangle$. Áp dụng cùng lập luận đó cho $-v$, ta được tổng thứ hai. Hiệu của hai tổng là $\langle \sum_i a_i u_i, v \rangle = 0$ với mọi vectơ đơn vị $v$, nên $\sum_i a_i u_i = 0$. Độ đo $\delta_{e_1} + \delta_{e_2} + \delta_{-e_1}$ có trọng tâm $e_2 \ne 0$. Vậy không đa giác nào có độ đo này. Nói theo các bóng, một đa giác như vậy sẽ có bóng trên trục $x_1$ dài $1$ khi nhìn từ trên và dài $0$ khi nhìn từ dưới.
:::

::: solution exr:mnkp-gradient
*Sự cân bằng.* Ta có $2e_1 - 2e_1 + 4e_2 - e_2 + 4e_3 + 5(0, -0.6, -0.8) = (0, 3 - 3, 4 - 4) = 0$, và các pháp tuyến sinh ra $\mathbb{R}^3$.

*Vật thể chính xác.* Hai pháp tuyến $\pm e_1$ và bốn pháp tuyến trong $e_1^\perp$ gợi ý một lăng trụ có độ dài $\ell$ dọc theo $e_1$, có đáy là một đa giác $Q$ trong mặt phẳng của $x_2$ và $x_3$. Các mặt tối đa có pháp tuyến $\pm e_1$ là các bản sao của $Q$, nên $\operatorname{area}(Q) = 2$. Mỗi mặt bên có diện tích bằng $\ell$ nhân với một cạnh của $Q$. Vậy $Q$ có các cạnh $4/\ell$, $1/\ell$, $4/\ell$, $5/\ell$ với các pháp tuyến $e_2$, $-e_2$, $e_3$ và $w = (-0.6, -0.8)$ trong mặt phẳng này. Đây là một hình thang vuông. Cạnh trên của nó có bề rộng $4/\ell$, hai cạnh đứng có chiều cao $4/\ell$ và $1/\ell$, và cạnh nghiêng ở dưới hạ xuống $0.6 \cdot 5/\ell = 3/\ell$ trên bề rộng $0.8 \cdot 5/\ell = 4/\ell$. Vậy $\operatorname{area}(Q) = \frac{4}{\ell} \cdot \frac12 \big( \frac{4}{\ell} + \frac{1}{\ell} \big) = 10/\ell^2$, và $\ell = \sqrt5$. Cả sáu mặt tối đa của lăng trụ có diện tích đúng như yêu cầu, và theo @thm:mnkp-polytopes nó là lời giải, sai khác một phép tịnh tiến. Thể tích của nó là $2\sqrt5 \approx 4.472135955$.

*Chương trình.* Hàm `Solve` bắt đầu từ $h_i = 1 / \sum_j a_j$ và đi các bước của Mục 11.4 dọc theo gradient đã chiếu `g`. Vòng lặp chính dưới đây chấp nhận một bước nếu thể tích tăng, rồi làm cho bước sau dài gấp $1.5$ lần. Nếu không, nó chia đôi bước. Sau vòng lặp, `Solve` áp dụng phép vị tự của chứng minh. Trong đoạn mã, `u` và `a` là các pháp tuyến và các diện tích, `m` là số pháp tuyến và `aa` là $\langle a, a \rangle$. Lát cắt `h` giữ các số tựa, `steps` là số bước, và `Cut(u, h)` trả về thể tích của $P(h)$ cùng diện tích các mặt tối đa của nó.

```go file=examples/G26/minkowski/minkowski.go region=solve
vol, f := Cut(u, h)
tau := 1.0
for s := 0; s < steps; s++ {
    fa := 0.0
    for i := range f {
        fa += f[i] * a[i]
    }
    g := make([]float64, m)
    for i := range g {
        g[i] = f[i] - fa/aa*a[i]
    }
    for {
        k := make([]float64, m)
        for i := range k {
            k[i] = h[i] + tau*g[i]
        }
        v, fk := Cut(u, k)
        if v > vol {
            h, vol, f = k, v, fk
            tau *= 1.5
            break
        }
        tau /= 2
        if tau < 1e-14 {
            break
        }
    }
}
```

Với $400$ bước, `TestGradient` tìm ra thể tích $2\sqrt5$ với sai số không quá $10^{-6}$, sáu diện tích với sai số không quá $10^{-5}$, và $h_1 + h_2 = \sqrt5$, độ dài của lăng trụ.
:::

::: solution exr:mnkp-plane-sum
(a) Cho $P$ và $Q$ là các đa giác. Theo @cor:cbod-face-sum, $F(P + Q, u) = F(P, u) + F(Q, u)$. Tổng của hai đoạn thẳng cùng phương, hay của một đoạn thẳng và một điểm, là một đoạn thẳng dài bằng tổng các độ dài. Vậy độ dài của $F(P + Q, u)$ là tổng các độ dài của $F(P, u)$ và $F(Q, u)$ với mọi $u$. Theo @eq:mixv-polytope-measure với $n - 1 = 1$, độ đo $S(P, \cdot)$ đặt độ dài của $F(P, u)$ tại mỗi $u$, nên $S_{P + Q} = S_P + S_Q$. Với các vật thể $K$ và $L$, chọn các đa giác $P_k \to K$ và $Q_k \to L$ theo @thm:cbod-polytopes. Khi đó $P_k + Q_k \to K + L$ theo @prop:cbod-metric và phần 1 của @prop:cbod-support-rules. Theo phần 5 của @thm:mixv-area-measure, $S_{P_k + Q_k} \to S_{K + L}$ và $S_{P_k} + S_{Q_k} \to S_K + S_L$ yếu. Giới hạn yếu là duy nhất (@thm:rmk-riesz, @thm:rmk-regular).

(b) Theo phần 4 của @thm:mixv-area-measure và $S(B, B, \cdot) = \sigma$ (@prop:mixv-ball-measure),
$$ S_{C + tB} = S_C + 2t \, S(C, B, \cdot) + t^2 \sigma , \qquad S(C, B, \cdot) = \sum_{i=1}^3 S([0, e_i], B, \cdot) , $$
vì $C = [0, e_1] + [0, e_2] + [0, e_3]$. Cố định một vật thể lồi $L$, và đặt $E = e_1^\perp$, $D = B | E$, $L' = L | E$. Với $\alpha, \beta \ge 0$, áp dụng @eq:mixv-cauchy cho $\alpha B + \beta L$, ta được
$$ 3 V(\alpha B + \beta L, \alpha B + \beta L, [0, e_1]) = \operatorname{area}(\alpha D + \beta L') . $$
Cả hai vế là các đa thức của $\alpha$ và $\beta$ (@thm:mixv-rules, và @thm:mixv-polynomial trong mặt phẳng $E$). Các số hạng chứa $\alpha\beta$ cho $6 V(B, L, [0, e_1]) = 2 V_E(D, L')$, trong đó $V_E$ là diện tích hỗn hợp trong $E$. Theo @eq:mixv-area-measure trong $E$ và @prop:mixv-ball-measure, $2 V_E(D, L') = \int h_{L'} \, d\lambda_1$, và $h_{L'} = h_L$ trên $E$ theo phần 5 của @prop:cbod-support-rules. Vậy
$$ 3 V([0, e_1], B, L) = \frac12 \int h_L \, d\lambda_1 \quad \text{với mọi vật thể lồi } L . $$
Theo tính duy nhất trong phần 1 của @thm:mixv-area-measure, $S([0, e_1], B, \cdot) = \frac12 \lambda_1$. Dùng cả kết quả tương tự cho $e_2$ và $e_3$, ta được với $t > 0$
$$ S_{C + tB} = S_C + t(\lambda_1 + \lambda_2 + \lambda_3) + t^2 \sigma \ne S_C + t^2 \sigma = S_C + S_{tB} . $$
Khối lượng là $6 + 6\pi t + 4\pi t^2$, bằng đạo hàm của $\operatorname{vol}(C + tB) = 1 + 6t + 3\pi t^2 + \frac43 \pi t^3$, như @thm:mixv-steiner khẳng định. Số hạng $6\pi t$ đến từ mười hai phần tư hình trụ dọc theo các cạnh của $C$.
:::

::: solution exr:mnkp-two-tetrahedra
Khối tứ diện $T$ nằm trong hộp $[-p, p] \times [-q, q] \times [-r, r]$. Nó là hộp này sau khi cắt bỏ bốn mẩu ở góc, mỗi mẩu có thể tích $\frac16 (2p)(2q)(2r)$. Vậy $\operatorname{vol}(T) = 8pqr - \frac{16}{3} pqr = \frac83 pqr$. Các cạnh đối của $T$ dài bằng nhau, nên bốn mặt tối đa của nó là các tam giác bằng nhau có ba cạnh
$$ 2\sqrt{q^2 + r^2}, \qquad 2\sqrt{p^2 + r^2}, \qquad 2\sqrt{p^2 + q^2} . $$
Với $p = q = r = 1$, mọi cạnh bằng $2\sqrt2$, các mặt tối đa có diện tích $\frac{\sqrt3}{4} \cdot 8 = 2\sqrt3$, và thể tích là $\frac83$. Với $p = q = \sqrt{3/2}$ và $r = \frac12$, các cạnh là $\sqrt7$, $\sqrt7$ và $2\sqrt3$. Đường cao ứng với đáy $2\sqrt3$ là $\sqrt{7 - 3} = 2$, nên diện tích lại là $2\sqrt3$, còn thể tích là $\frac83 \cdot \frac32 \cdot \frac12 = 2$.

Hai độ đo khác nhau. Nếu chúng bằng nhau, thì theo @thm:mnkp-uniqueness hai vật thể sẽ là ảnh tịnh tiến của nhau và có cùng thể tích, nhưng các thể tích là $\frac83$ và $2$. Cả hai độ đo đều đặt khối lượng $2\sqrt3$ tại bốn pháp tuyến, nên hai tập pháp tuyến khác nhau. @thm:mnkp-polytopes xác định một đa diện lồi bằng các pháp tuyến cùng với các diện tích, và nó không nói rằng chỉ riêng các diện tích, không kèm các pháp tuyến, đã xác định thể tích. Phép thử `TestTwoTetrahedra` dựng lại cả hai vật thể bằng `Solve`.
:::

::: solution exr:mnkp-lean-triangle
Trên giấy. Mỗi tọa độ của $\rho(b - a) + \rho(c - b) + \rho(a - c)$ là một tổng của ba hiệu triệt tiêu nhau: tọa độ thứ nhất là $(b_2 - a_2) + (c_2 - b_2) + (a_2 - c_2) = 0$. Với khẳng định thứ hai, $p_1 p_2 + p_2(-p_1) = 0$.

```lean
import Mathlib

/-- The quarter turn of the plane in the negative sense. -/
def g26_mnkp_rot (p : ℝ × ℝ) : ℝ × ℝ := (p.2, -p.1)

theorem g26_mnkp_rot_sum (a b c : ℝ × ℝ) :
    g26_mnkp_rot (b - a) + g26_mnkp_rot (c - b) + g26_mnkp_rot (a - c) = 0 := by
  ext <;> simp only [g26_mnkp_rot, Prod.fst_add, Prod.snd_add, Prod.fst_sub, Prod.snd_sub,
    Prod.fst_zero, Prod.snd_zero] <;> ring

theorem g26_mnkp_rot_perp (p : ℝ × ℝ) :
    p.1 * (g26_mnkp_rot p).1 + p.2 * (g26_mnkp_rot p).2 = 0 := by
  simp only [g26_mnkp_rot]
  ring
```

Trong định lý thứ nhất, `ext` tách đẳng thức giữa các cặp thành hai đẳng thức giữa các số. Sau đó `simp only` viết ra các tọa độ của các tổng và các hiệu, và `ring` triệt tiêu các số hạng. Định lý thứ hai chỉ cần một dòng đại số sau khi `simp only` khai triển định nghĩa của phép quay.
:::

::: solution exr:mnkp-ellipsoids
(a) Đoạn thẳng $[-x/2, x/2]$ có hàm tựa $v \mapsto \frac12 |\langle x, v \rangle|$. Theo @eq:mnkp-defining và phần 1 của @prop:mnkp-projection-body,
$$ n V(K[n-1], [-x/2, x/2]) = \frac12 \int |\langle x, v \rangle| \, dS_K(v) = h_{\Pi K}(x) . $$
(b) Đoạn thẳng $[-x/2, x/2]$ là $A [-A^{-1}x/2, A^{-1}x/2]$. Theo (a) và phần 4 của @thm:mixv-rules,
$$ h_{\Pi(AK)}(x) = n V(AK, \dots, AK, A[-A^{-1}x/2, A^{-1}x/2]) = |\det A| \, h_{\Pi K}(A^{-1} x) . $$
Theo phần 3 của @prop:cbod-support-rules, $h_{A^{-\mathsf T} \Pi K}(x) = h_{\Pi K}(A^{-1} x)$. Vậy $\Pi(AK) = |\det A| \, A^{-\mathsf T} \Pi K$ theo @thm:cbod-support. Theo @thm:cvar-linear, $\operatorname{vol}(\Pi(AK)) = |\det A|^n |\det A|^{-1} \operatorname{vol}(\Pi K)$.

(c) Mỗi bóng của $B$ là một hình cầu có số chiều $n - 1$, nên $\Pi B = \kappa_{n-1} B$. Theo (b), $\Pi E = \kappa_{n-1} |\det A| \, A^{-\mathsf T} B$, một ellipsoid, và bóng của $E$ trên $u^\perp$ có diện tích $h_{\Pi E}(u) = \kappa_{n-1} |\det A| \, |A^{-1} u|$. Với $A = \operatorname{diag}(a, b, c)$ và $u = e_3$, diện tích này là $\pi a b c / c = \pi a b$, diện tích của hình elip có các bán trục $a$ và $b$.
:::

::: solution exr:mnkp-plane-projection
Với một vectơ đơn vị $u$ trong mặt phẳng, $K | u^\perp$ là một đoạn trên đường thẳng $\mathbb{R} Ju$, dài $h_K(Ju) + h_K(-Ju) = h_{K - K}(Ju)$. Theo phần 1 của @prop:mnkp-projection-body, $h_{\Pi K}(u) = h_{K - K}(Ju)$. Theo phần 3 của @prop:cbod-support-rules, $h_{J(K - K)}(u) = h_{K - K}(J^{\mathsf T} u) = h_{K - K}(-Ju)$, và số này bằng $h_{K - K}(Ju)$, vì $K - K$ đối xứng. Cả hai hàm đều thuần nhất dương, nên chúng trùng nhau trên cả mặt phẳng, và $\Pi K = J(K - K)$ theo @thm:cbod-support.

Với $T = \operatorname{conv}\{0, e_1, e_2\}$, $T - T$ là hình lục giác có các đỉnh $\pm e_1$, $\pm e_2$, $\pm(e_1 - e_2)$ và có diện tích $3$. Vậy $\Pi T$ là hình lục giác có các đỉnh $\pm e_2$, $\pm e_1$, $\pm(e_1 + e_2)$, cũng có diện tích $3$. Để kiểm tra lại, $h_{\Pi T}(x) = \frac12 (|x_1| + |x_2| + |x_1 + x_2|)$, nên $\Pi T$ là một ảnh tịnh tiến của $[0, e_1] + [0, e_2] + [0, e_1 + e_2]$, và @thm:mixv-zonotope cho diện tích $1 + 1 + 1 = 3$.
:::

::: solution exr:mnkp-simplex-projection
Mỗi đơn hình có điểm trong là $A T_0 + x$ với đơn hình $T_0 = \operatorname{conv}\{0, e_1, \dots, e_n\}$ và một ma trận khả nghịch $A$. Theo phần 3 của @prop:mnkp-projection-body và @exr:mnkp-ellipsoids, tỉ số này của $T$ bằng tỉ số của $T_0$. Đơn hình $T_0$ có $n$ mặt tối đa với các pháp tuyến $-e_j$ và diện tích $1/(n-1)!$, và một mặt tối đa với pháp tuyến $(1, \dots, 1)/\sqrt n$ và diện tích $\sqrt n/(n-1)!$. Đặt $w = a u / 2$ cho mỗi mặt tối đa, ta được
$$ h_{\Pi T_0}(x) = \sum_{\text{mặt tối đa}} |\langle x, w \rangle| , $$
nên $\Pi T_0$ là một ảnh tịnh tiến của zonotope $\sum [0, 2w]$ (@prop:pltp-zonotope, @thm:cbod-support). Các vectơ $2w$ là $-e_j/(n-1)!$ và $(1, \dots, 1)/(n-1)!$. Theo @thm:mixv-zonotope, thể tích là tổng của $|\det|$ trên $n + 1$ cách chọn $n$ vectơ trong số này, và mỗi cách chọn cho $((n-1)!)^{-n}$. Vậy
$$ \frac{\operatorname{vol}(\Pi T_0)}{\operatorname{vol}(T_0)^{n-1}} = \frac{(n + 1) \, (n!)^{n-1}}{((n-1)!)^n} = \frac{(n + 1) \, n^{n-1}}{(n - 1)!} . $$
Với $n = 2$ số này là $6$, bằng tỉ số $\operatorname{area}(T - T)/\operatorname{area}(T)$, và với $n = 3$ nó là $18$, như trong Mục 11.7.
:::

::: solution exr:mnkp-uniform-cosine
(a) Đặt $u(\theta) = (\cos\theta, \sin\theta, 0)$ và viết $(x_1, x_2) = s(\cos\theta_0, \sin\theta_0)$ với $s \ge 0$. Khi đó
$$ C\lambda(x) = \int_0^{2\pi} |s \cos(\theta - \theta_0)| \, d\theta = 4 s = 4 \sqrt{x_1^2 + x_2^2} . $$
Đây là hàm tựa của hình tròn $D$ bán kính $4$ trong mặt phẳng $x_3 = 0$, vì $\max \{ \langle (x_1, x_2), y \rangle : |y| \le 4 \} = 4 \sqrt{x_1^2 + x_2^2}$. Độ đo $\lambda$ chẵn, nên theo @thm:mnkp-zonoid hình tròn này là một zonoid. Độ đo $\frac{r}{4} \lambda$ và một điểm $c$ cho hình tròn $c + \frac{r}{4} D$ bán kính $r$. Với một ánh xạ trực giao $g$, $C(g_* \lambda)(x) = C\lambda(g^{-1} x) = h_{gD}(x)$, nên mọi hình tròn dẹt đều là zonoid.

(b) Cho $|u| = 1$ và đặt $I = \int_{\mathbb{R}^n} |\langle u, y \rangle| e^{-|y|^2} \, dy$. Một ánh xạ trực giao biến $u$ thành $e_1$, và theo @thm:cvar-linear và @thm:fub-tonelli,
$$ I = \int_{\mathbb{R}} |t| e^{-t^2} \, dt \cdot \Big( \int_{\mathbb{R}} e^{-t^2} \, dt \Big)^{n-1} = 1 \cdot \pi^{(n-1)/2} , $$
trong đó ta dùng @prop:cvar-gaussian. Trong tọa độ cực (@thm:cvar-polar),
$$ I = \int_{S^{n-1}} \int_0^\infty r |\langle u, v \rangle| e^{-r^2} r^{n-1} \, dr \, d\sigma(v) = \frac12 \Gamma\Big(\frac{n+1}{2}\Big) \int_{S^{n-1}} |\langle u, v \rangle| \, d\sigma(v) . $$
Vậy tích phân cần tìm là $2\pi^{(n-1)/2} / \Gamma(\frac{n+1}{2}) = 2\kappa_{n-1}$, theo công thức của $\kappa_{n-1}$ trong @prop:cvar-sphere-area, nơi số này được ký hiệu là $\omega_{n-1}$.
:::

::: solution exr:mnkp-zonotopes
Cho $P$ vừa là đa diện lồi vừa là zonoid. Theo @thm:mnkp-zonoid, $h_P = \langle c, \cdot \rangle + C\rho$, và sau một phép tịnh tiến ta có $c = 0$. Gọi $W$ là tập hữu hạn gồm các hiệu khác không của các đỉnh của $P$, và đặt $Z = \bigcup_{w \in W} w^\perp$.

*Nơi $h_P$ tuyến tính.* Cho $y \notin Z$. Với $x = y$, trong các giá trị $\langle x, p \rangle$ tại các đỉnh $p$, giá trị lớn nhất chỉ đạt được tại một đỉnh $p_0$, và do tính liên tục điều này cũng đúng với $x$ gần $y$. Vậy có $\varepsilon > 0$ sao cho $h_P(x) = \langle x, p_0 \rangle$ với $|x - y| < \varepsilon$.

*Độ đo bằng không trên một dải.* Với $|z| < \varepsilon$, $C\rho(y + z) + C\rho(y - z) - 2C\rho(y) = 0$. Đặt $a = \langle y, v \rangle$ và $b = \langle z, v \rangle$. Hàm dưới dấu tích phân $|a + b| + |a - b| - 2|a|$ không âm, và nó dương khi $|b| > |a|$. Vậy $\rho\{v : |\langle z, v \rangle| > |\langle y, v \rangle|\} = 0$. Cho $z$ chạy trong một tập con đếm được trù mật của hình cầu bán kính $\varepsilon$. Khi đó các tập này phủ dải $U_y = \{v \in S^{n-1} : |\langle y, v \rangle| < \varepsilon\}$, nên $\rho(U_y) = 0$.

*Phần còn lại của mặt cầu.* Cho $v \in S^{n-1}$ không phải là một trong các điểm $\pm w/|w|$, $w \in W$. Khi đó siêu phẳng $v^\perp$ khác mọi $w^\perp$, và mỗi giao $v^\perp \cap w^\perp$ là một không gian con của $v^\perp$ có số chiều nhỏ hơn, nên có thể tích $(n-1)$ chiều bằng $0$ trong $v^\perp$. Vậy $v^\perp \not\subseteq Z$. Chọn $y \in v^\perp \setminus Z$. Khi đó $v \in U_y$. Vậy các tập mở $U_y$ phủ phần bù $O$ của một tập hữu hạn $F$. Mỗi tập con compact của $O$ nằm trong hữu hạn tập $U_y$ và có độ đo $0$. Theo @thm:rmk-regular, $\rho(O) = 0$.

*Kết thúc.* Vậy $\rho$ tập trung trên tập hữu hạn $F = -F$, và nó chẵn: $\rho = \sum_k \frac{b_k}{2} (\delta_{d_k} + \delta_{-d_k})$ với các vectơ đơn vị $d_k$ và $b_k \ge 0$. Khi đó $h_P(x) = \sum_k b_k |\langle x, d_k \rangle|$, và theo @prop:pltp-zonotope đây là hàm tựa của $\sum_k [-b_k d_k, b_k d_k]$. Theo @thm:cbod-support, $P$ là zonotope này.
:::

::: solution exr:mnkp-cauchy-projection
Theo @eq:mnkp-defining và phần 1 của @prop:mnkp-projection-body,
$$ V(K[n-1], \Pi L) = \frac1n \int h_{\Pi L} \, dS_K = \frac{1}{2n} \int_{S^{n-1}} \int_{S^{n-1}} |\langle u, v \rangle| \, dS_L(v) \, dS_K(u) . $$
Hàm dưới dấu tích phân liên tục và không âm, nên @thm:fub-tonelli cho phép ta đổi thứ tự hai tích phân. Kết quả là cũng biểu thức đó với $K$ và $L$ đổi chỗ cho nhau, tức là $V(L[n-1], \Pi K)$.

Lấy $L = B$. Khi đó $\Pi B = \kappa_{n-1} B$, và phần 1 của @prop:mnkp-area-measure cho $V(K[n-1], \kappa_{n-1} B) = \frac{\kappa_{n-1}}{n} S(K)$. Vì $S_B = \sigma$, vế kia là $V(B[n-1], \Pi K) = \frac1n \int |K | u^\perp|_{n-1} \, d\sigma(u)$. Chia cho $\kappa_n$, ta được @eq:mixv-mean-shadow.
:::

::: solution exr:mnkp-continuity
*Một tâm chuyển động cùng vật thể.* Với một vật thể lồi $L$, đặt $s(L) = \frac{1}{\kappa_n} \int h_L(u) \, u \, d\sigma(u)$. Theo @prop:cvar-gaussian và @thm:cvar-polar, $\int y_i y_j e^{-|y|^2} dy$ bằng $0$ với $i \ne j$ và bằng $\frac12 \pi^{n/2}$ với $i = j$; mặt khác nó bằng $\frac12 \Gamma(\frac n2 + 1) \int u_i u_j \, d\sigma$. Vậy $\int \langle x, u \rangle u \, d\sigma(u) = \kappa_n x$, và $s(L + x) = s(L) + x$ theo phần 2 của @prop:cbod-support-rules. Ngoài ra $|s(L) - s(L')| \le n \max_{S^{n-1}} |h_L - h_{L'}|$, nên $s$ liên tục (@prop:cbod-metric). Sau một phép tịnh tiến của $K$, ta có $s(K) = 0$, và ta đặt $L_i = K_i - s(K_i)$. Ta chứng minh $L_i \to K$.

*Một cận.* Với $f = 1$, $S_{K_i}(S^{n-1}) \to S_K(S^{n-1})$, nên các khối lượng không vượt quá một số $m$. Đặt $f_v(u) = \langle u, v \rangle_+$ và $c = \min_v \int f_v \, dS_K$; số này dương theo phần 5 của @prop:mnkp-area-measure. Vì $|f_v - f_{v'}| \le |v - v'|$, một $\delta$-lưới hữu hạn của mặt cầu với $\delta = c/(8m)$ và sự hội tụ yếu cho $\int f_v \, dS_{K_i} \ge c/2$ với mọi $v$ và mọi $i$ đủ lớn. Cho $x, y \in K_i$, $x \ne y$, và đặt $v = (x - y)/|x - y|$. Khi đó $h_{K_i}(u) - \langle y, u \rangle \ge |x - y| f_v(u)$, và tích phân của vế trái theo $S_{K_i}$ là $n \operatorname{vol}(K_i)$, theo phần 1 và phần 2 của @prop:mnkp-area-measure. Như trong Bước 2 của chứng minh @thm:mnkp-general, các thể tích bị chặn, nên các đường kính của $K_i$ không vượt quá một số $D$ với mọi $i$ đủ lớn. Chọn $p_i \in K_i$. Khi đó $|h_{K_i - p_i}| \le D$ trên mặt cầu, nên $|s(K_i) - p_i| \le nD$, và $L_i \subseteq (n + 1) D B$ với các $i$ này.

*Giới hạn.* Lấy một dãy con của $(L_i)$. Theo @thm:cbod-blaschke, một dãy con tiếp theo hội tụ về một vật thể $M$. Theo phần 5 của @thm:mixv-area-measure, $S_{L_i} \to S_M$ dọc theo dãy này, và $S_{L_i} = S_{K_i} \to S_K$. Vậy $S_M = S_K$ theo @thm:rmk-riesz và @thm:rmk-regular. Khi đó $M$ có điểm trong theo phần 7 của @prop:mnkp-area-measure, và $M = K + t$ theo @thm:mnkp-uniqueness. Do tính liên tục, $s(M) = \lim s(L_i) = 0$, và $s(M) = s(K) + t = t$. Vậy $M = K$. Mỗi dãy con của $(L_i)$ đều chứa một dãy con tiếp theo hội tụ về $K$, nên $L_i \to K$. Với vật thể đã cho, trước phép tịnh tiến, có thể lấy $x_i = s(K) - s(K_i)$.
:::

::: solution exr:mnkp-simplex-sum
Cho $P$ có điểm trong và $S_P = \sum_i a_i \delta_{u_i}$, với $a_i \ge 0$. Gọi $\mathcal C$ là tập các $b \in [0, \infty)^m$ thỏa mãn $\sum_i b_i u_i = 0$. Với $b \in \mathcal C$, đặt $I(b) = \{i : b_i > 0\}$ và gọi tập này là giá của $b$.

*Các giá nhỏ.* Nếu $b \in \mathcal C$ và $b \ne 0$, thì các vectơ $u_i$, $i \in I(b)$, phụ thuộc tuyến tính, nên $|I(b)| \ge n + 1$ do vị trí tổng quát.

*Phép tách.* Cho $b \in \mathcal C$ với $|I(b)| \ge n + 2$. Các vectơ $u_i$, $i \in I = I(b)$, sinh ra $\mathbb{R}^n$, nên các nghiệm $c \in \mathbb{R}^I$ của $\sum_{i \in I} c_i u_i = 0$ tạo thành một không gian có số chiều $|I| - n \ge 2$. Chọn một nghiệm $c$ không phải là bội của $b$. Đặt $s = \min_{i \in I} c_i / b_i$ và $c' = c - s b$. Khi đó $c' \ge 0$, $c' \ne 0$, và $c'_i = 0$ với một $i \in I$ nào đó. Đặt $t = \min \{ b_i / c'_i : c'_i > 0 \} > 0$. Khi đó $b = t c' + (b - t c')$, trong đó cả hai số hạng thuộc $\mathcal C$, cả hai giá nhỏ hơn $I$, và $b - tc' \ne 0$, vì $tc'$ có một tọa độ bằng $0$ trong $I$. Quy nạp theo $|I(b)|$ cho thấy mỗi $b \in \mathcal C \setminus \{0\}$ là một tổng của các phần tử của $\mathcal C$ mà giá có đúng $n + 1$ phần tử.

*Các đơn hình.* Cho $b \in \mathcal C$ với $|I(b)| = n + 1$. Các vectơ $u_i$, $i \in I(b)$, gồm $n + 1$ vectơ và sinh ra $\mathbb{R}^n$, nên @thm:mnkp-polytopes cho một đa diện lồi $T$ với $S_T = \sum_{i \in I(b)} b_i \delta_{u_i}$. Tại một đỉnh $x$ của $T$, các pháp tuyến của các mặt tối đa đi qua $x$ sinh ra $\mathbb{R}^n$, vì nếu không thì một đoạn thẳng nhận $x$ làm điểm trong sẽ nằm trong $T$. Vậy ít nhất $n$ mặt tối đa chứa $x$, và $n$ mặt trong số đó, với các pháp tuyến độc lập, xác định $x$. Do đó $T$ có nhiều nhất $n + 1$ đỉnh. Nó có điểm trong, nên nó có đúng $n + 1$ đỉnh độc lập afin, và nó là một đơn hình.

*Tổng.* Áp dụng phép tách cho $a$: $S_P = S_{T_1} + \dots + S_{T_k}$ với các đơn hình $T_j$ có các pháp tuyến nằm trong số các $u_i$. Theo @thm:mnkp-uniqueness, $P$ là một ảnh tịnh tiến của $T_1 \# \dots \# T_k$.
:::

::: solution exr:mnkp-lp
Đặt $\mu = S_p(K, \cdot) = S_p(L, \cdot)$. Vì $0$ là một điểm trong, $h_K$ và $h_L$ dương trên mặt cầu, và $dS_K = h_K^{p-1} d\mu$, $dS_L = h_L^{p-1} d\mu$. Theo phần 1 của @prop:mnkp-area-measure,
$$ \operatorname{vol}(K) = \frac1n \int h_K^p \, d\mu , \qquad \operatorname{vol}(L) = \frac1n \int h_L^p \, d\mu . $$
Theo @eq:mnkp-defining và bất đẳng thức Hölder với các số mũ $p$ và $p/(p-1)$,
$$ V(K[n-1], L) = \frac1n \int h_L h_K^{p-1} \, d\mu \le \operatorname{vol}(L)^{1/p} \operatorname{vol}(K)^{1 - 1/p} . $$
Theo @thm:mixv-first, $V(K[n-1], L) \ge \operatorname{vol}(K)^{1 - 1/n} \operatorname{vol}(L)^{1/n}$. Kết hợp hai bất đẳng thức, ta được
$$ \operatorname{vol}(L)^{1/n - 1/p} \le \operatorname{vol}(K)^{1/n - 1/p} . $$
Với $p > n$ số mũ dương, nên $\operatorname{vol}(L) \le \operatorname{vol}(K)$. Cũng lập luận đó, sau khi đổi vai trò của $K$ và $L$, cho đẳng thức. Khi đó cả hai bất đẳng thức cho $V(K[n-1], L)$ là đẳng thức, và trường hợp dấu bằng xảy ra trong @thm:mixv-first cho $L = \lambda K + t$. Hai thể tích bằng nhau cho $\lambda = 1$. Với $1 < p < n$ số mũ âm, và các bước đó vẫn dùng được khi đổi chiều bất đẳng thức.

Vậy $L = K + t$, $S_L = S_K$, và $h_L(u) = h_K(u) + \langle t, u \rangle$. Khi đó $h_K^{1-p} S_K = (h_K + \langle t, \cdot \rangle)^{1-p} S_K$. Ánh xạ $s \mapsto s^{1-p}$ là đơn ánh trên $(0, \infty)$, nên $\langle t, u \rangle = 0$ với hầu hết $u$ theo $S_K$. Nếu $t \ne 0$, phần 5 của @prop:mnkp-area-measure với $v = t/|t|$ cho một tập có độ đo dương trên đó $\langle t, u \rangle > 0$. Vậy $t = 0$ và $L = K$.

Chứng minh dùng $p \ne n$ ở công thức cuối cùng đứng riêng một dòng: với $p = n$ số mũ là $0$ và công thức đó không cho biết gì. Phát biểu sai với $p = n$. Thật vậy, $S_p(\lambda K, \cdot) = \lambda^{1-p} \lambda^{n-1} S_p(K, \cdot) = \lambda^{n-p} S_p(K, \cdot)$, nên với $p = n$ mọi ảnh vị tự $\lambda K$ có cùng độ đo.
:::

::: answer chk:mnkp-opening

1. Các cạnh là ba vectơ đã cho, nên các đỉnh là $(0, 0)$, $(2, 0)$ và $(2, 1)$. Diện tích là $1$. Các pháp tuyến ngoài $J e_k / |e_k|$ là $-e_2$, $e_1$ và $w = (-1, 2)/\sqrt5$. Vậy $S_P = 2\delta_{-e_2} + \delta_{e_1} + \sqrt5 \, \delta_w$. Kiểm tra: $2(0, -1) + (1, 0) + (-1, 2) = 0$.
2. Ba vectơ có tổng bằng $0$ nằm trong mặt phẳng của hai vectơ trong số đó. Vậy chúng không sinh ra $\mathbb{R}^3$, trong khi một đa diện lồi có điểm trong cần các pháp tuyến sinh ra cả không gian.
3. Ba mặt tối đa có diện tích $\frac12$ và các pháp tuyến $-e_i$, và một mặt tối đa có diện tích $\frac{\sqrt3}{2}$ và pháp tuyến $(1, 1, 1)/\sqrt3$. Tổng là $-\frac12(1, 1, 1) + \frac12 (1, 1, 1) = 0$.
:::

::: answer chk:mnkp-measure

1. Độ đo là $S_P = \delta_{e_1} + \delta_{-e_1} + \delta_{e_2} + \delta_{-e_2}$. Khối lượng $4$ là chu vi, và $\frac12 \int h_P \, dS_P = \frac12 (1 + 0 + 1 + 0) = 1$. Trọng tâm là $0$. Với $v = (1, 1)/\sqrt2$, $\int |\langle u, v \rangle| \, dS_P = 4/\sqrt2 = 2\sqrt2$, và bóng của hình vuông trên đường thẳng $v^\perp$ có độ dài $\sqrt2$. Phần dương cho $2/\sqrt2 = \sqrt2$.
2. Theo phần 5 với $v = e_3$, $K$ không có điểm trong. Nếu $\dim K = 2$, phần 6 cho biết khối lượng nằm tại $\pm v$, nên $v_3 = 0$, và $K$ nằm trong một mặt phẳng thẳng đứng. Nếu $\dim K \le 1$, thì $S_K = 0$, và mọi $K$ như vậy đều có thể xảy ra.
3. Ta có $S_{2B + e_1} = S_{2B} = 4\sigma$, vì $S_B = \sigma$.
:::

::: answer chk:mnkp-uniqueness

1. Một hộp có các cạnh $a, b, c$ cần thỏa mãn $bc = 1$, $ca = 4$ và $ab = 4$. Vậy $abc = 4$, $a = 4$ và $b = c = 1$: đó là hộp $[0, 4] \times [0, 1] \times [0, 1]$ và các ảnh tịnh tiến của nó.
2. Chứng minh chia cho các thể tích dương, và nó dùng trường hợp dấu bằng xảy ra trong @thm:mixv-first, nơi cả hai vật thể cần có điểm trong.
3. Theo phần 2 của @cor:mnkp-symmetry, $K - c(K)$ đối xứng, nên $c(K)$ là một tâm đối xứng. Không có gì trong chứng minh phụ thuộc vào số chiều.
:::

::: answer chk:mnkp-polytopes

1. Đặt $s = h_1 + h_3$ và $t = h_2 + h_4$, ta có $V = st$ trên đường thẳng $s + 2t = 1$. Giá trị lớn nhất là $V^* = \frac18$ tại $s = \frac12$, $t = \frac14$. Khi đó $\lambda = 2V^* = \frac14$, và $P = 4 P(h')$ là một hình chữ nhật có bề rộng $2$ và chiều cao $1$. Các cạnh của nó với pháp tuyến $\pm e_1$ có độ dài $1$, và các cạnh với pháp tuyến $\pm e_2$ có độ dài $2$.
2. Quy tắc Lagrange cần một tập mở trên đó $V$ thuộc lớp $C^1$ và ràng buộc $h \ge 0$ không có tác dụng. Sau phép tịnh tiến, mọi $h_i' > 0$, nên điểm đạt giá trị lớn nhất nằm trong tập mở $U$.
3. Ta có $P(h + \langle x, u \rangle) = P(h) + x$, nên thể tích không đổi. Đạo hàm theo hướng $x$ là $\sum_i f_i(h) \langle x, u_i \rangle = 0$ với mọi $x$, theo @lem:mnkp-volume-derivative. Đây là sự cân bằng $\sum_i f_i u_i = 0$ của @prop:mixv-closed.
:::

::: answer chk:mnkp-general

1. Bước 1 dùng $\int u \, d\mu = 0$ để các $\mu_k$ có trọng tâm $0$, điều mà @thm:mnkp-polytopes cần. Điều kiện kia cho $c > 0$ trong @lem:mnkp-discrete. Bước 2 dùng $c$ để chặn các $P_k$, và Bước 4 dùng điều kiện đó để có các điểm trong.
2. Ta có $S_{K \# K \# K} = 3 S_K = S_{\sqrt3 K}$, nên $K \# K \# K$ là một ảnh tịnh tiến của $\sqrt3 K$.
3. Độ đo $S_Q$ đặt $1$ tại mỗi điểm trong $\pm e_1, \pm e_2, \pm e_3$, và $S_R$ đặt $2$, $2$ và $1$ tại $\pm e_1$, $\pm e_2$ và $\pm e_3$. Vậy $S_Q + S_R$ đặt $3$, $3$ và $2$ tại đó. Một hộp $[0, x] \times [0, y] \times [0, z]$ có độ đo này khi $yz = 3$, $zx = 3$ và $xy = 2$. Khi đó $(xyz)^2 = 18$, nên $xyz = 3\sqrt2$, $x = y = \sqrt2$ và $z = 3/\sqrt2$. Theo @thm:mnkp-uniqueness, $Q \# R$ là một ảnh tịnh tiến của $[0, \sqrt2]^2 \times [0, 3/\sqrt2]$, với thể tích $3\sqrt2$. Khi đó $\operatorname{vol}(Q \# R)^{2/3} = 18^{1/3} \approx 2.6207$, và $\operatorname{vol}(Q)^{2/3} + \operatorname{vol}(R)^{2/3} = 1 + 2^{2/3} \approx 2.5874$. Bất đẳng thức là ngặt, và nó phải như vậy, vì $Q$ và $R$ không vị tự với nhau.
:::

::: answer chk:mnkp-cosine

1. Ta có $C(\delta_{e_1} + \delta_{-e_1})(x) = 2|x_1|$, hàm tựa của đoạn thẳng $[-2e_1, 2e_1]$.
2. Thử $f = \alpha + \beta \cos 2\theta$. Khi đó $Cf = 4\alpha + \lambda_1 \beta \cos 2\varphi$, với $\lambda_1 = \int_0^{2\pi} |\cos\psi| \cos 2\psi \, d\psi = \frac43$. Vậy $\alpha = \frac34$, $\beta = \frac34$, và $f = \frac34 (1 + \cos 2\theta) \ge 0$.
3. Mỗi số $h(x)$, $h(y)$, $h(z)$ bằng $2$, và $h(x + y + z) = h(2, 2, 2) = 6$, nên vế trái là $12$. Mỗi số $h(x + y)$, $h(y + z)$, $h(z + x)$ bằng $4$, nên vế phải là $12$. Dấu bằng xảy ra; hình lập phương là một zonotope.
:::

::: answer chk:mnkp-projections

1. Bóng trên $u^\perp$ có diện tích $bc|u_1| + ca|u_2| + ab|u_3|$, nên $\Pi K = [-bc, bc] \times [-ca, ca] \times [-ab, ab]$.
2. Ta có $S_K = \pi(\delta_{e_3} + \delta_{-e_3})$, nên $h_{\Pi K}(x) = \pi |x_3|$, và $\Pi K$ là đoạn thẳng $[-\pi e_3, \pi e_3]$.
3. Hàm $x \mapsto \frac12 \int |\langle x, v \rangle| \, dS_K(v)$ chẵn, và một vật thể có hàm tựa chẵn thì đối xứng, theo phần 1 của @prop:cbod-support-rules.
:::

::: answer chk:mnkp-smooth

1. Trong $\mathbb{R}^3$ ta có $S_{rB} = r^2 \sigma$, và trong trường hợp tổng quát $S_{rB} = r^{n-1} \sigma$, nên mật độ là $r^{n-1}$. Theo phần 3 của @prop:mnkp-gauss-curvature, $\kappa = r^{1-n}$.
2. Hình elip là $AB$ với $A = \operatorname{diag}(3, 2)$, và $(0, 2)$ có pháp tuyến $e_2$, ứng với góc $\theta = \pi/2$. Vì $A$ đối xứng, $h(y) = \max_{|x| \le 1} \langle x, A y \rangle = |A y|$, nên $g(\theta) = (9 \cos^2\theta + 4 \sin^2\theta)^{1/2} = G^{1/2}$ với $G = 4 + 5 \cos^2\theta$. Theo đoạn văn sau @prop:mnkp-gauss-curvature, bán kính cong là $g + g''$. Ở đây $G' = -5 \sin 2\theta$, $G'' = -10 \cos 2\theta$ và $g'' = G''/(2g) - G'^2/(4g^3)$. Tại $\theta = \pi/2$ ta có $G = 4$, $G' = 0$ và $G'' = 10$, nên $g + g'' = 2 + \frac{10}{4} = \frac92$.
3. Một vật thể đối xứng có độ đo này chỉ có khối lượng tại $\pm e_1$ và $\pm e_2$, vì $h_K > 0$. Vậy nó là một hình chữ nhật $[-a, a] \times [-b, b]$, với $S_K = 2b(\delta_{e_1} + \delta_{-e_1}) + 2a(\delta_{e_2} + \delta_{-e_2})$. Khi đó $V_K = \frac12 h_K S_K$ đặt $ab$ tại mỗi điểm trong bốn điểm này. Vậy cần có $\alpha = \beta$, và các vật thể cần tìm là các hộp với $ab = \alpha$.
:::
