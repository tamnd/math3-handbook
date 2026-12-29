---
title: "Một nón làm từ ít bất đẳng thức"
source: content/C17-convex-analysis/08-conic-programs/04-cprg-polyhedral.md
source_hash: "8d22e54d"
translator: agent
reviewed_by: ""
---

Các quy hoạch tuyến tính có lâu đời hơn, và thường giải nhanh hơn các quy hoạch nón bậc hai. Vậy một nón đa diện có thể thay cho $\mathbb{L}^{n+1}$ được không? Không thể thay một cách chính xác, vì $\mathbb{L}^{n+1}$ không là nón đa diện. Trong mặt phẳng, một đa giác $Q$ với $\mathbb{B} \subseteq Q \subseteq (1 + \varepsilon) \mathbb{B}$, trong đó $\mathbb{B}$ là hình tròn đơn vị đóng, cần nhiều cạnh. Mỗi cạnh nằm trên một đường thẳng cách $0$ một khoảng ít nhất là $1$. Bên trong hình tròn bán kính $1 + \varepsilon$, một đường thẳng như vậy cắt ra một cung có góc nhìn từ $0$ không quá $2 \arccos(1/(1 + \varepsilon))$. Các cạnh của $Q$ phủ mọi hướng, nên $Q$ có ít nhất
$$ m \ge \frac{\pi}{\arccos(1/(1 + \varepsilon))} \ge \frac{\pi}{\sqrt{3}} \cdot \frac{1}{\sqrt{\varepsilon}} $$ {#eq:cprg-polygon-bound}
cạnh. Với bước thứ hai, đặt $\theta = \arccos(1/(1 + \varepsilon)) \in [0, \pi/2)$. Khi đó $\cos \theta \le 1 - \theta^2/2 + \theta^4/24 \le 1 - \theta^2/3$, vì $\theta^2 \le \pi^2/4 \le 4$. Vậy $\theta^2 \le 3 (1 - \cos \theta) = 3 \varepsilon/(1 + \varepsilon) \le 3 \varepsilon$.

Lối thoát là các biến phụ: bóng của một nón đa diện trong một không gian có số chiều cao hơn có thể có nhiều mặt hơn hẳn số bất đẳng thức.

## Các phép gấp

Cố định $k \ge 1$, đặt $N = 2^{k+1}$ và $\varphi_j = \pi/2^{j+1}$ với $j = 1, \dots, k$. Vậy $\varphi_1 = \pi/4$ và $\varphi_k = \pi/N$. Cho $\Pi_N$ là đa giác đều gồm các $x \in \mathbb{R}^2$ với $x_1 \cos \theta + x_2 \sin \theta \le 1$ cho $N$ góc $\theta = (2 i + 1) \pi/N$. Các cạnh của nó tiếp xúc với đường tròn đơn vị, và các đỉnh của nó nằm ở các góc $2 i \pi/N$, cách $0$ một khoảng $1/\cos(\pi/N)$. *Hệ $k$ phép gấp* theo các biến $\xi_0, \eta_0, \eta_1, \dots, \eta_k$ là
$$ \begin{gathered} \xi_0 \ge \lvert x_1 \rvert , \quad \eta_0 \ge \lvert x_2 \rvert , \quad \eta_j \ge \lvert -\sin \varphi_j \, \xi_{j-1} + \cos \varphi_j \, \eta_{j-1} \rvert \quad (1 \le j \le k) , \\ \xi_k \le t , \quad \eta_k \le \tan \varphi_k \, \xi_k , \end{gathered} $$ {#eq:cprg-folds}
trong đó $\xi_j = \cos \varphi_j \, \xi_{j-1} + \sin \varphi_j \, \eta_{j-1}$ là một biểu thức tuyến tính, không phải một biến mới. Mỗi bất đẳng thức $\lvert a \rvert \le b$ là cặp $\pm a \le b$. Vậy @eq:cprg-folds có $k + 2$ biến và $2 k + 6$ bất đẳng thức tuyến tính thuần nhất theo $(x, t)$ và các biến. Bước từ $(\xi_{j-1}, \eta_{j-1})$ sang $(\xi_j, \lvert \cdot \rvert)$ là *phép gấp* $F_{\varphi}(p) = (\cos \varphi \, p_1 + \sin \varphi \, p_2, \lvert -\sin \varphi \, p_1 + \cos \varphi \, p_2 \rvert)$ với $\varphi = \varphi_j$: một phép quay $R$ một góc $-\varphi$, rồi một phép đối xứng đưa nửa mặt phẳng dưới lên nửa mặt phẳng trên (@fig:cprg-folds).

::: figure fig:cprg-folds (Các phép gấp) {fig=c17-cprg-folds}
(a) Đường tròn đơn vị, hình vuông của một phép gấp và hình bát giác của hai phép gấp. Các đỉnh của chúng nằm trên các trục, cách $0$ các khoảng $\sqrt2$ và $1/\cos(\pi/8)$. (b) Một phép gấp với $\varphi = \pi/4$: điểm $p$ của góc phần tư đi tới $R p$ qua phép quay một góc $-\varphi$, rồi tới $F_\varphi(p)$ trong góc có độ mở $\varphi$.
:::

::: lemma lem:cprg-folds (Đa giác của k phép gấp) {lean="none: Mathlib không có phép xấp xỉ các nón bằng nón đa diện"}
Cho $k \ge 1$ và $N = 2^{k+1}$. Một điểm $(x, t) \in \mathbb{R}^2 \times \mathbb{R}$ làm cho @eq:cprg-folds có nghiệm khi và chỉ khi $t \ge 0$ và $x \in t \Pi_N$.
:::

::: proof
Mọi biến đều $\ge 0$: $\xi_0, \eta_0$ và các $\eta_j$ bị chặn dưới bởi các giá trị tuyệt đối, và khi đó mỗi $\xi_j \ge 0$. Vậy một nghiệm buộc $t \ge \xi_k \ge 0$. Cố định $t \ge 0$ và đặt $P = t \Pi_N$. Với $\psi \in \mathbb{R}$, cho $R_\psi$ là phép quay một góc $\psi$, và đặt $P_j = R_{-(\varphi_1 + \dots + \varphi_j)} P$ với $0 \le j \le k$. Vì $\varphi_1 + \dots + \varphi_j = \pi/2 - \varphi_j$ và $P$ bất biến qua $R_{\pi/2}$, ta được $P_j = R_{\varphi_j} P$. Các pháp tuyến ngoài của nó có các góc $(2 i + 1 + 2^{k-j}) \pi/N$. Với $j < k$, đây là các bội lẻ của $\pi/N$, nên $P_j = P$. Với $j = k$, đây là các bội chẵn, nên $P_k \subseteq \{ \xi \le t \}$. Mỗi $P_j$ lồi và đối xứng qua phép $(\xi, \eta) \mapsto (\xi, -\eta)$, vì tập các góc của các pháp tuyến của nó đối xứng qua phép $\theta \mapsto -\theta$.

Phép gấp giữ các đa giác: với $p \in \mathbb{R}^2$ và $1 \le j \le k$,
$$ p \in P_{j-1} \iff R_{-\varphi_j} p \in P_j \iff F_{\varphi_j}(p) \in P_j . $$
Bước thứ nhất là định nghĩa của $P_j$, bước thứ hai là tính đối xứng của $P_j$.

Cho $x \in P$. Lấy dấu bằng trong mỗi bất đẳng thức ở dòng đầu của @eq:cprg-folds, nên $p_0 = (\lvert x_1 \rvert, \lvert x_2 \rvert)$ và $p_j = (\xi_j, \eta_j) = F_{\varphi_j}(p_{j-1})$. Vì $P$ đối xứng qua cả hai trục, $p_0 \in P$, và theo bước gấp, $p_k \in P_k$, nên $\xi_k \le t$. Góc của điểm $p_0$ nằm trong $[0, \pi/2] = [0, 2 \varphi_1]$. Phép quay một góc $-\varphi_j$ đưa các góc $[0, 2 \varphi_j]$ về $[-\varphi_j, \varphi_j]$, và phép đối xứng đưa chúng về $[0, \varphi_j] = [0, 2 \varphi_{j+1}]$. Vậy góc của $p_k$ nằm trong $[0, \varphi_k]$, tức là $\eta_k \le \tan \varphi_k \, \xi_k$. Toàn bộ @eq:cprg-folds được thỏa mãn.

Ngược lại, lấy một nghiệm. Trước hết, $p_k = (\xi_k, \eta_k) \in P_k$. Thật vậy, $p_k$ có góc $\theta \in [0, \pi/N]$ và $\lVert p_k \rVert \cos \theta = \xi_k \le t$. Một pháp tuyến của $P_k$ ở góc $2 i \pi/N \ne 0$ (theo modulo $2\pi$) tạo với $p_k$ một góc ít nhất là $2\pi/N - \theta \ge \theta$, nên tích trong của nó với $p_k$ không vượt quá $\lVert p_k \rVert \cos \theta \le t$. Tiếp theo, cho $(\xi_j, \eta_j) \in P_j$ với một $j \ge 1$ nào đó. Điểm $q = (\xi_j, \lvert -\sin \varphi_j \, \xi_{j-1} + \cos \varphi_j \, \eta_{j-1} \rvert)$ nằm trên đoạn từ $(\xi_j, \eta_j)$ đến $(\xi_j, -\eta_j)$, và cả hai đầu mút đều nằm trong $P_j$. Vậy $q = F_{\varphi_j}(\xi_{j-1}, \eta_{j-1}) \in P_j$, và bước gấp cho $(\xi_{j-1}, \eta_{j-1}) \in P_{j-1}$. Theo quy nạp, $(\xi_0, \eta_0) \in P$. Bốn điểm $(\pm \xi_0, \pm \eta_0)$ nằm trong $P$, và bao lồi của chúng là một hình chữ nhật chứa $x$. Vậy $x \in P$.
:::

Chứng minh cho thấy nhiều hơn thế. Viết $G_k(x)$ cho số $t \ge 0$ nhỏ nhất với $x \in t \Pi_N$. Theo bước hình chữ nhật, $G_k(x) \le G_k(y)$ mỗi khi $\lvert x_1 \rvert \le \lvert y_1 \rvert$ và $\lvert x_2 \rvert \le \lvert y_2 \rvert$. Và vì $\mathbb{B} \subseteq \Pi_N \subseteq \mathbb{B}/\cos(\pi/N)$,
$$ G_k(x) \le \lVert x \rVert \le (1 + \delta(k)) \, G_k(x) , \qquad \delta(k) = \frac{1}{\cos(\pi/2^{k+1})} - 1 \le \frac{\pi^2}{4^{k+1}} . $$ {#eq:cprg-fold-error}
Cận này đúng vì $1 - \cos \theta \le \theta^2/2$ và $\cos \theta \ge 1/\sqrt2$ với $\theta = \pi/N \le \pi/4$, nên $\delta(k) = (1 - \cos \theta)/\cos \theta \le \theta^2$. Thừa số $1 + \delta(k)$ là tốt nhất: đỉnh $(1/\cos(\pi/N), 0)$ của $\Pi_N$ có $G_k = 1$.

Sau đây là một ví dụ tính tay với $k = 3$, tức là $N = 16$, năm biến và mười hai bất đẳng thức. Với $x = (1, 0)$, cách chọn dấu bằng cho
$$ p_0 = (1, 0) , \quad p_1 = (\cos \tfrac{\pi}{4}, \sin \tfrac{\pi}{4}) , \quad p_2 = (\cos \tfrac{\pi}{8}, \sin \tfrac{\pi}{8}) , \quad p_3 = (\cos \tfrac{\pi}{16}, \sin \tfrac{\pi}{16}) . $$
Chẳng hạn $\xi_3 = \cos \frac{\pi}{16} \cos \frac{\pi}{8} + \sin \frac{\pi}{16} \sin \frac{\pi}{8} = \cos \frac{\pi}{16}$, và $\eta_3 = \lvert \sin(\frac{\pi}{8} - \frac{\pi}{16}) \rvert$. Ở đây dấu bằng xảy ra, $\eta_3 = \tan \varphi_3 \, \xi_3$, và $G_3(1, 0) = \cos \frac{\pi}{16} \approx 0.98079$. Sai số là $\delta(3) = 1/\cos(\pi/16) - 1 \approx 0.019591$.

So sánh với @eq:cprg-polygon-bound cho $\varepsilon = \delta(k)$. Bất đẳng thức đó cho $m \ge \pi/(\pi/N) = N$, nên đa giác đều là đa giác tốt nhất, và trong mặt phẳng, nếu không có biến phụ thì cần $N$ bất đẳng thức. Các phép gấp dùng $2 k + 6 = 2 \log_2 N + 4$ bất đẳng thức.

Hàm `FoldFeasible` của chương trình kiểm tra @eq:cprg-folds với cách chọn dấu bằng.

```go file=examples/C17/cones/folds.go region=folds
xi, eta := math.Abs(x1), math.Abs(x2)
for j := 1; j <= k; j++ {
    phi := math.Pi / math.Ldexp(1, j+1)
    c, s := math.Cos(phi), math.Sin(phi)
    xi, eta = c*xi+s*eta, math.Abs(-s*xi+c*eta) // rotate by -phi, then fold
}
phik := math.Pi / math.Ldexp(1, k+1)
return xi <= t+tol && eta <= math.Tan(phik)*xi+tol
```

Các phép kiểm thử so sánh nó với $N$ bất đẳng thức của $\Pi_N$ tại các điểm ngẫu nhiên với $k \le 8$. Chúng cũng tìm $r$ lớn nhất sao cho $(r \cos \theta, r \sin \theta)$ chấp nhận được với $4096$ góc, và kiểm tra rằng $\max r - 1$ bằng $\delta(k)$ sai khác không quá $10^{-9}$.

## Một tháp các phép gấp

Với $\mathbb{L}^{n+1}$, ta ghép các đa giác theo một cây nhị phân.

::: theorem thm:cprg-ben-tal-nemirovski (Xấp xỉ nón Lorentz bằng nón đa diện) {lean="none: Mathlib không có phép xấp xỉ các nón bằng nón đa diện"}
Cho $n \ge 2$ và $0 < \varepsilon \le 1$, và đặt $\beta = \log_2(1/\varepsilon)$. Có một số $p < n (7 + \beta/2)$ và một nón đa diện $P \subseteq \mathbb{R}^n \times \mathbb{R} \times \mathbb{R}^p$, cho bởi ít hơn $n (14 + \beta)$ bất đẳng thức tuyến tính thuần nhất, sao cho bóng $S = \{ (x, t) : (x, t, u) \in P \text{ với một } u \}$ thỏa mãn
$$ \mathbb{L}^{n+1} \subseteq S \subseteq \{ (x, t) : \lVert x \rVert \le (1 + \varepsilon) t \} . $$
:::

::: proof
Ghép các tọa độ $x_1, \dots, x_n$ thành từng cặp, và cho mỗi cặp $(a, b)$ một biến mới $y$ cùng một bản sao của @eq:cprg-folds cho $(a, b, y)$. Theo @lem:cprg-folds, bản sao đó nói rằng $G_k(a, b) \le y$. Ghép các biến mới thành cặp theo cùng cách đó, từng tầng một, cho đến khi chỉ còn một tọa độ, và đặt nó bằng $t$. Theo @eq:cprg-fold-error, sai số của các tầng nhân với nhau. Với $\delta(k_\ell) \le \varepsilon/2^{\ell+1}$ ở tầng $\ell$, tích của chúng không vượt quá $e^{\varepsilon/2} \le 1 + \varepsilon$. @exr:cprg-tower thực hiện đầy đủ kế hoạch này, cùng với việc đếm các biến và các bất đẳng thức.
:::

Với $0 < \varepsilon \le \frac12$, cả hai số đếm đều nhỏ hơn $15 n \log_2(1/\varepsilon)$. Ben-Tal và Nemirovski đã tìm ra cách dựng này [@bentalnemirovski2001a]. Bài giảng của họ phát biểu nó với $0 < \varepsilon < \frac12$, với $O(1) \, n \ln(1/\varepsilon)$ biến và bất đẳng thức [@bentalnemirovski2023, Theorem 2.5.1]. Các hằng số ở trên đến từ cách chọn $k_\ell$ trong lời giải của @exr:cprg-tower.

Với $n = 1000$ và $\varepsilon = 10^{-6}$, chương trình dựng $10$ tầng với $15646$ biến và $31294$ bất đẳng thức. Theo @eq:cprg-polygon-bound, một đa giác trong một mặt phẳng với cùng độ chính xác cần hơn $1800$ cạnh.

::: check chk:cprg-polyhedral
(a) Chạy cách chọn dấu bằng của @eq:cprg-folds với $k = 1$ tại $x = (1, 1)$, và tìm $t$ nhỏ nhất. (b) Đa giác của $k = 5$ phép gấp có bao nhiêu cạnh, và @eq:cprg-folds dùng bao nhiêu bất đẳng thức? (c) Với $n = 5$, tháp dùng bao nhiêu tầng và bao nhiêu đa giác?
:::
