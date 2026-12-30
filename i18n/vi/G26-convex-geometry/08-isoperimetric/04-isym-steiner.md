---
title: "Phép đối xứng hóa Steiner"
source: content/G26-convex-geometry/08-isoperimetric/04-isym-steiner.md
source_hash: "89af171d"
translator: agent
reviewed_by: ""
---

Chứng minh trong @sec:isym-theorem dựa trên bất đẳng thức Brunn-Minkowski. Mục này cho một con đường thứ hai tới cùng bất đẳng thức đó. Nó đưa một vật thể từng bước về phía một hình cầu, và không bước nào làm tăng diện tích mặt hay làm thay đổi thể tích.

## Ảnh đối xứng hóa của một vật thể lồi

Cho $u$ là một vectơ đơn vị, $u^\perp$ là siêu phẳng gồm các vectơ trực giao với $u$, và $K | u^\perp$ là hình chiếu trực giao của một vật thể lồi $K$ lên $u^\perp$. Với $x' \in K | u^\perp$, đường thẳng $x' + \mathbb{R}u$ cắt $K$ theo một đoạn thẳng compact
$$ \{ x' + tu : a(x') \le t \le b(x') \} , $$
có độ dài $\ell(x') = b(x') - a(x')$. Phép đối xứng hóa Steiner của @def:hcov-steiner theo hướng $u$ thay đoạn thẳng này bằng đoạn thẳng có cùng độ dài và có trung điểm nằm trên $u^\perp$. Với một vật thể lồi ta viết
$$ \operatorname{St}_u K = \big\{ x' + tu : x' \in K | u^\perp , \ |t| \le \tfrac12 \ell(x') \big\} . $$ {#eq:isym-steiner}
Ta gọi $\operatorname{St}_u K$ là ảnh đối xứng hóa Steiner của $K$ theo hướng $u$. Gọi $\sigma_u(x) = x - 2\langle x, u \rangle u$ là phép đối xứng qua $u^\perp$.

Ta cũng cần hai bán kính. Chúng đo một vật thể cách một hình cầu bao xa.

::: definition def:isym-radii (Bán kính nội tiếp và bán kính ngoại tiếp) {lean="none: Mathlib có Metric.diam, và không có bán kính nội tiếp hay bán kính ngoại tiếp của vật thể lồi"}
Cho $K \subseteq \mathbb{R}^n$ là một vật thể lồi. **Bán kính nội tiếp** $r(K)$ của nó là cận trên đúng của các số $r \ge 0$ sao cho $x + rB \subseteq K$ với một $x$ nào đó. **Bán kính ngoại tiếp** $R(K)$ của nó là cận dưới đúng của các số $R \ge 0$ sao cho $K \subseteq x + RB$ với một $x$ nào đó. Ta cũng viết $\rho(K) = \max_{x \in K} |x|$.
:::

Khi đó $r(K) \le R(K) \le \rho(K)$, và $\rho(K)$ phụ thuộc vào vị trí của $K$, còn $r(K)$ và $R(K)$ thì không.

::: proposition prop:isym-steiner (Các tính chất của ảnh đối xứng hóa Steiner) {lean="none: Mathlib không có phép đối xứng hóa Steiner"}
Cho $K$ và $L$ là các vật thể lồi trong $\mathbb{R}^n$, và cho $u$ là một vectơ đơn vị. Khi đó:

1. $\operatorname{St}_u K$ là một vật thể lồi.
2. $\operatorname{vol}(\operatorname{St}_u K) = \operatorname{vol}(K)$.
3. $\operatorname{St}_u K + tB \subseteq \operatorname{St}_u(K + tB)$ với $t \ge 0$, và $S(\operatorname{St}_u K) \le S(K)$.
4. $\operatorname{diam} \operatorname{St}_u K \le \operatorname{diam} K$, $R(\operatorname{St}_u K) \le R(K)$ và $\rho(\operatorname{St}_u K) \le \rho(K)$.
5. Nếu $K \subseteq L$, thì $\operatorname{St}_u K \subseteq \operatorname{St}_u L$.
6. $\operatorname{St}_u (\lambda K) = \lambda \operatorname{St}_u K$ với $\lambda > 0$, và $\operatorname{St}_u (K + v) = \operatorname{St}_u K + (v - \langle v, u \rangle u)$ với $v \in \mathbb{R}^n$. Ngoài ra $\sigma_u(\operatorname{St}_u K) = \operatorname{St}_u K$.
:::

::: proof
Ta viết $K' = K | u^\perp$ và $\pi(x) = x - \langle x, u \rangle u$.

Phần 1. Cho $x', y' \in K'$, $0 \le \lambda \le 1$ và $z' = \lambda x' + (1 - \lambda) y'$. Các điểm $x' + a(x')u$ và $y' + a(y')u$ nằm trong $K$, nên tổ hợp $z' + (\lambda a(x') + (1 - \lambda) a(y'))u$ của chúng cũng vậy. Do đó $a(z') \le \lambda a(x') + (1 - \lambda) a(y')$, và $a$ là hàm lồi. Tương tự, $b$ là hàm lõm, nên $\ell = b - a$ lõm trên tập lồi $K'$. Bây giờ cho $x' + tu$ và $y' + su$ là các điểm của $\operatorname{St}_u K$. Khi đó
$$ |\lambda t + (1 - \lambda) s| \le \tfrac12 \big( \lambda \ell(x') + (1 - \lambda) \ell(y') \big) \le \tfrac12 \ell(z') , $$
nên $\operatorname{St}_u K$ là tập lồi. Nó bị chặn, vì $|x'| \le \rho(K)$ và $\ell(x') \le 2\rho(K)$. Nó là tập đóng: cho $x'_k + t_k u \to x' + tu$ với $|t_k| \le \frac12 \ell(x'_k)$. Khi đó $x' \in K'$, vì $K'$ là tập compact. Chuyển sang một dãy con có $a(x'_k) \to \alpha$ và $b(x'_k) \to \beta$. Các điểm $x'_k + a(x'_k)u$ của $K$ dần tới $x' + \alpha u$, và điểm này nằm trong $K$ vì $K$ đóng. Vậy $a(x') \le \alpha$, và tương tự $b(x') \ge \beta$. Do đó $\ell(x') \ge \beta - \alpha = \lim \ell(x'_k) \ge 2|t|$.

Phần 2. Thể tích không đổi qua các phép quay theo @prop:cvar-rotation, nên ta có thể cho $u = e_n$. Theo @thm:fub-tonelli, cả $\operatorname{vol}(K)$ lẫn $\operatorname{vol}(\operatorname{St}_u K)$ đều bằng $\int_{K'} \ell(x') \, dx'$.

Phần 3. Cho $x = x' + su \in \operatorname{St}_u K$, và cho $y = v' + ru \in tB$ với $v' \in u^\perp$; khi đó $|v'|^2 + r^2 \le t^2$. Đặt $\tau = \sqrt{t^2 - |v'|^2}$. Với $|q| \le \tau$, vectơ $v' + qu$ nằm trong $tB$. Vậy đường thẳng phía trên $x' + v'$ cắt $K + tB$ tại các điểm $x' + v' + (a(x') + q)u$ và $x' + v' + (b(x') + q)u$, và dây cung của nó trong $K + tB$ chứa khoảng từ $a(x') - \tau$ tới $b(x') + \tau$. Dây cung này có độ dài ít nhất $\ell(x') + 2\tau$, và $|s + r| \le \frac12 \ell(x') + \tau$. Vậy $x + y = (x' + v') + (s + r)u$ nằm trong $\operatorname{St}_u (K + tB)$. Cùng với phần 2,
$$ \operatorname{vol}(\operatorname{St}_u K + tB) - \operatorname{vol}(\operatorname{St}_u K) \le \operatorname{vol}(K + tB) - \operatorname{vol}(K) . $$
Chia cho $t$ và cho $t \downarrow 0$. Phần 2 của @prop:isym-surface-area cho $S(\operatorname{St}_u K) \le S(K)$.

Phần 4. Cho $x = x' + su$ và $y = y' + ru$ là các điểm của $\operatorname{St}_u K$. Viết $a_1, b_1$ cho các đầu mút của dây cung phía trên $x'$, và $a_2, b_2$ cho các đầu mút của dây cung phía trên $y'$. Khi đó
$$ |s - r| \le \tfrac12 (b_1 - a_1) + \tfrac12 (b_2 - a_2) = \tfrac12 (b_1 - a_2) + \tfrac12 (b_2 - a_1) \le \max(|b_1 - a_2|, |b_2 - a_1|) . $$
Nếu giá trị lớn nhất là $|b_1 - a_2|$, thì các điểm $x' + b_1 u$ và $y' + a_2 u$ của $K$ có khoảng cách $\sqrt{|x' - y'|^2 + (b_1 - a_2)^2} \ge |x - y|$, và trường hợp kia cũng vậy. Vậy $\operatorname{diam} \operatorname{St}_u K \le \operatorname{diam} K$. Tiếp theo cho $K \subseteq c + RB$, và viết $c = c' + \gamma u$ với $c' \in u^\perp$. Với $x' \in K'$ đặt $\tau = \sqrt{R^2 - |x' - c'|^2}$. Dây cung phía trên $x'$ nằm trong khoảng từ $\gamma - \tau$ tới $\gamma + \tau$, nên $\ell(x') \le 2\tau$. Khi đó mỗi $x' + tu$ với $|t| \le \frac12 \ell(x')$ thỏa mãn $|x' + tu - c'|^2 \le |x' - c'|^2 + \tau^2 = R^2$. Vậy $\operatorname{St}_u K \subseteq c' + RB$. Điều này cho $R(\operatorname{St}_u K) \le R(K)$, và với $c = 0$ và $R = \rho(K)$ nó cho $\rho(\operatorname{St}_u K) \le \rho(K)$.

Phần 5. Nếu $K \subseteq L$, thì $K' \subseteq L'$, và dây cung của $K$ phía trên $x'$ nằm trong dây cung của $L$ phía trên $x'$. Vậy $\ell_K \le \ell_L$ trên $K'$.

Phần 6. Các dây cung của $\lambda K$ là các dây cung của $K$ được co giãn theo hệ số $\lambda$. Vật thể $K + v$ có dây cung của $K$ phía trên $x'$, dời đi một đoạn $\langle v, u \rangle u$, nằm phía trên điểm $x' + \pi(v)$, và phép dời này không làm thay đổi độ dài của dây cung. Cuối cùng, $\sigma_u(x' + tu) = x' - tu$.
:::

Ảnh đối xứng hóa không phụ thuộc vào vị trí của $K$ dọc theo $u$, và nó trùng với tập $K^s$ trong @def:hcov-steiner. Với một hình cầu, $\operatorname{St}_u (rB) = rB$.

::: example ex:isym-steiner-triangle (Một tam giác qua hai bước)
Cho $T$ là tam giác có các đỉnh $(0, 0)$, $(2, 0)$ và $(0, 1)$. Dây cung của nó phía trên $x$ theo hướng $e_2$ có độ dài $1 - \frac{x}{2}$ với $0 \le x \le 2$. Vậy $\operatorname{St}_{e_2} T$ là tam giác có các đỉnh $(0, \pm\frac12)$ và $(2, 0)$. Dây cung của nó ở độ cao $y$ theo hướng $e_1$ có độ dài $2 - 4|y|$ với $|y| \le \frac12$. Vậy $\operatorname{St}_{e_1} \operatorname{St}_{e_2} T$ là hình thoi $|x| \le 1 - 2|y|$ có các đỉnh $(\pm 1, 0)$ và $(0, \pm\frac12)$. @fig:isym-steiner cho thấy ba vật thể này.

| Vật thể | Diện tích | Chu vi | Đường kính |
|:--|--:|--:|--:|
| $T$ | $1$ | $3 + \sqrt5 = 5.2361$ | $\sqrt5 = 2.2361$ |
| $\operatorname{St}_{e_2} T$ | $1$ | $1 + \sqrt{17} = 5.1231$ | $\frac12\sqrt{17} = 2.0616$ |
| $\operatorname{St}_{e_1} \operatorname{St}_{e_2} T$ | $1$ | $2\sqrt5 = 4.4721$ | $2$ |

Hình tròn có diện tích $1$ có chu vi $2\sqrt{\pi} = 3.5449$, nên hình thoi vẫn chưa gần hình tròn.
:::

::: figure fig:isym-steiner {fig=g26-isym-steiner width=0.95}
Hai bước Steiner. Trái: tam giác $T$ và các dây cung thẳng đứng của nó. Giữa: mỗi dây cung được dời đi để trung điểm của nó nằm trên trục hoành. Phải: hình thoi sau bước thứ hai, theo hướng nằm ngang. Diện tích vẫn bằng $1$, và chu vi giảm từ $5.2361$ xuống $4.4721$.
:::

Một chương trình có thể làm các bước này cho mọi đa giác lồi. Độ dài dây cung là một hàm tuyến tính giữa các hình chiếu của các đỉnh, nên ảnh đối xứng hóa của một đa giác là một đa giác có các đỉnh nằm phía trên các hình chiếu này.

```go file=examples/G26/isoperimetric/isoperimetric.go region=symmetrize
// Symmetrize returns the Steiner symmetral of the convex polygon p in the
// direction of the unit vector u. Write x = s v + t u with v orthogonal to u.
// The chord of p over s has a length l(s) that is linear between the values
// s of the corners, so the symmetral has the corners s v + l(s)/2 u and
// s v - l(s)/2 u at these values s.
func Symmetrize(p []Point, u Point) []Point {
    v := Point{-u.Y, u.X}
    var ss []float64
    for _, c := range p {
        ss = append(ss, c.Dot(v))
    }
    sort.Float64s(ss)
    var upper, lower []Point
    for i, s := range ss {
        if i > 0 && s-ss[i-1] < 1e-12 {
            continue
        }
        lo, hi := chord(p, u, v, s)
        h := (hi - lo) / 2
        upper = append(upper, v.Scale(s).Add(u.Scale(h)))
        if h > 1e-12 {
            lower = append(lower, v.Scale(s).Sub(u.Scale(h)))
        }
    }
    // Run along the lower side for increasing s, then back along the upper side.
    q := append([]Point{}, lower...)
    for i := len(upper) - 1; i >= 0; i-- {
        q = append(q, upper[i])
    }
    if Area(q) < 0 { // (v, u) is a left-handed frame, so turn the order
        for i, j := 0, len(q)-1; i < j; i, j = i+1, j-1 {
            q[i], q[j] = q[j], q[i]
        }
    }
    return q
}
```

Ta áp dụng nó cho $T$ với các hướng ở các góc $j \cdot \pi(\sqrt5 - 1)/2$, $j = 1, 2, \dots$, là các hướng không lặp lại. Trong mặt phẳng, $S(K)$ là chu vi $L$, và bảng cho thương $L^2/(4\pi A)$ của @eq:isym-isoperimetric cùng với $\rho$. @fig:isym-sequence cho thấy các đa giác.

| Số bước | Số đỉnh | $L^2 / (4\pi A)$ | $\rho$ |
|--:|--:|--:|--:|
| $0$ | $3$ | $2.1817$ | $2.0000$ |
| $2$ | $6$ | $1.3678$ | $0.9969$ |
| $4$ | $18$ | $1.1162$ | $0.7308$ |
| $8$ | $258$ | $1.0251$ | $0.6287$ |
| $10$ | $1026$ | $1.0141$ | $0.6092$ |

Hình tròn có diện tích $1$ và tâm $0$ có $\rho = 1/\sqrt{\pi} = 0.5642$.

::: figure fig:isym-sequence {fig=g26-isym-sequence width=0.95}
Tam giác $T$ sau $1$, $2$, $4$ và $8$ bước Steiner với các hướng không lặp lại. Đường tròn nét đứt là biên của hình tròn có diện tích $1$ và tâm $0$.
:::

## Tính liên tục

::: pitfall pit:isym-steiner-jump (Ảnh đối xứng hóa không liên tục ở mọi nơi)
Cho $e \perp u$ là các vectơ đơn vị. Đoạn thẳng $[0, u]$ có ảnh đối xứng hóa $[-\frac12 u, \frac12 u]$. Các đoạn thẳng $K_i = [0, u + \frac1i e]$ dần tới $[0, u]$, nhưng mỗi đường thẳng song song với $u$ cắt $K_i$ tại nhiều nhất một điểm. Vậy $\operatorname{St}_u K_i = [0, \frac1i e]$, và các ảnh đối xứng hóa này dần tới $\{0\}$ chứ không dần tới $[-\frac12 u, \frac12 u]$.
:::

Tại các vật thể có điểm trong, điều này không thể xảy ra.

::: lemma lem:isym-continuity (Tính liên tục tại các vật thể có điểm trong) {lean="none: Mathlib không có phép đối xứng hóa Steiner"}
Cho $K$ là một vật thể lồi có điểm trong, $u$ là một vectơ đơn vị, và $K_i \to K$ theo $d_H$. Khi đó $\operatorname{St}_u K_i \to \operatorname{St}_u K$.
:::

::: proof
Một phép tịnh tiến theo $v$ dời mọi ảnh đối xứng hóa theo cùng một vectơ, theo phần 6 của @prop:isym-steiner. Vậy ta có thể giả sử $\rho_0 B \subseteq K$ với một $\rho_0 > 0$ nào đó. Khi đó $h_K(w) \ge \rho_0$ với mọi vectơ đơn vị $w$. Với $i$ lớn, đặt $\varepsilon = d_H(K_i, K) < \rho_0$ và $\delta = \varepsilon / \rho_0$. Theo @eq:cbod-metric,
$$ h_{K_i} \ge h_K - \varepsilon \ge (1 - \delta) h_K \quad \text{và} \quad h_{K_i} \le h_K + \varepsilon \le (1 + \delta) h_K $$
trên các vectơ đơn vị. Theo @eq:cbod-body-of-h, điều này cho $(1 - \delta) K \subseteq K_i \subseteq (1 + \delta) K$. Các phần 5 và 6 của @prop:isym-steiner cho
$$ (1 - \delta) M \subseteq \operatorname{St}_u K_i \subseteq (1 + \delta) M , \qquad M = \operatorname{St}_u K . $$
Dây cung của $K$ phía trên $0$ chứa $0$, nên $0 \in M$. Với mỗi $x \in M$ ta có $(1 + \delta)x = x + \delta x$ và $x = (1 - \delta)x + \delta x$ với $|\delta x| \le \delta \rho(M)$. Vậy $(1 + \delta) M \subseteq M + \delta\rho(M) B$ và $M \subseteq (1 - \delta) M + \delta \rho(M) B$. Do đó $d_H(\operatorname{St}_u K_i, M) \le \delta \rho(M)$, và số này dần tới $0$.
:::

## Hội tụ về một hình cầu

::: theorem thm:isym-convergence (Các phép đối xứng hóa Steiner hội tụ về một hình cầu) {lean="none: Mathlib không có phép đối xứng hóa Steiner"}
Cho $K \subseteq \mathbb{R}^n$ là một vật thể lồi có điểm trong, và đặt $r_K = (\operatorname{vol}(K) / \kappa_n)^{1/n}$. Có các vectơ đơn vị $u_1, u_2, \dots$ sao cho các vật thể $K_0 = K$ và $K_j = \operatorname{St}_{u_j} K_{j-1}$ dần tới hình cầu $r_K B$ theo $d_H$.
:::

Kế hoạch chứng minh có bốn dòng.

1. Trong các vật thể nhận được từ $K$ sau hữu hạn bước, lấy một dãy có $\rho$ dần tới cận dưới đúng $\rho^*$ của nó, và một giới hạn $L$ theo định lý Blaschke.
2. Nếu $L$ không phải là hình cầu $\rho^* B$, thì có một chỏm của mặt cầu $|x| = \rho^*$ không cắt $L$.
3. Hữu hạn phép đối xứng mang chỏm cầu này phủ khắp mặt cầu, và các bước tương ứng cho một vật thể có $\rho < \rho^*$, mâu thuẫn.
4. Vậy $\rho^* = r_K$, và một vật thể có thể tích $\kappa_n r_K^n$ nằm trong một hình cầu có bán kính lớn hơn $r_K$ một chút thì gần $r_K B$.

::: proof
Theo phần 2 của @prop:isym-steiner, mỗi vật thể trong chứng minh này có thể tích $\operatorname{vol}(K) > 0$, nên nó có điểm trong, và @lem:isym-continuity áp dụng được cho nó. Gọi $\mathcal{K}(K)$ là tập các vật thể $\operatorname{St}_{u_m} \cdots \operatorname{St}_{u_1} K$ với $m \ge 0$ và các vectơ đơn vị $u_1, \dots, u_m$. Gọi $\rho^*$ là cận dưới đúng của $\rho$ trên $\mathcal{K}(K)$.

Bước 1. Chọn $L_j \in \mathcal{K}(K)$ với $\rho(L_j) \to \rho^*$. Mọi $L_j$ nằm trong $\rho(K) B$ theo phần 4 của @prop:isym-steiner. Theo @thm:cbod-blaschke, một dãy con, mà ta vẫn gọi là $L_j$, dần tới một vật thể lồi $L$. Ta có $|\rho(M) - \rho(N)| \le d_H(M, N)$, vì $M \subseteq N + \varepsilon B$ cho $\rho(M) \le \rho(N) + \varepsilon$. Vậy $\rho(L) = \rho^*$, và $\operatorname{vol}(L) = \operatorname{vol}(K)$ theo @prop:cbod-volume.

Bước 2. Giả sử $L \ne \rho^* B$. Vì $L \subseteq \rho^* B$ là tập lồi, nó không thể chứa toàn bộ mặt cầu $\Sigma = \{x : |x| = \rho^*\}$. Vậy có một điểm $z \in \Sigma \setminus L$, và vì $L$ đóng, có một $\eta > 0$ sao cho chỏm cầu $C(z, \eta) = \{x \in \Sigma : |x - z| < \eta\}$ không cắt $L$.

Bước 3. Trước hết là một tính chất của một bước. Cho $A \subseteq \rho^* B$ là một vật thể lồi, và cho $x \in \operatorname{St}_u A$ với $|x| = \rho^*$. Ta khẳng định rằng $x$ và $\sigma_u x$ nằm trong $A$. Viết $x = x' + tu$ và $\tau = \sqrt{(\rho^*)^2 - |x'|^2}$; khi đó $|t| = \tau$. Dây cung của $A$ phía trên $x'$ nằm trong khoảng từ $-\tau$ tới $\tau$, vì $A \subseteq \rho^* B$. Độ dài của nó ít nhất là $2|t| = 2\tau$, nên nó là toàn bộ khoảng đó. Do đó $x' + \tau u$ và $x' - \tau u$ nằm trong $A$, và hai điểm này là $x$ và $\sigma_u x$.

Vậy nếu $A \subseteq \rho^* B$ không cắt một tập $U \subseteq \Sigma$, thì $\operatorname{St}_u A \subseteq \rho^* B$ không cắt $U \cup \sigma_u(U)$. Bây giờ phủ tập compact $\Sigma$ bằng hữu hạn chỏm cầu $C(y_1, \eta), \dots, C(y_m, \eta)$ với $y_i \in \Sigma$. Với $y_i \ne z$, đặt $u_i = (z - y_i)/|z - y_i|$. Vì $|z| = |y_i|$, phép đối xứng $\sigma_{u_i}$ biến $z$ thành $y_i$. Nó là một ánh xạ trực giao, nên nó biến $C(z, \eta)$ lên $C(y_i, \eta)$. Với $y_i = z$, lấy $u_i$ là một vectơ đơn vị bất kỳ. Đặt $A_0 = L$ và $A_i = \operatorname{St}_{u_i} A_{i-1}$. Bằng quy nạp, $A_i$ không cắt $C(z, \eta) \cup C(y_1, \eta) \cup \dots \cup C(y_i, \eta)$. Vậy $A_m$ là một tập con compact của $\rho^* B$ không cắt $\Sigma$, và $\rho(A_m) < \rho^*$.

Ánh xạ $A \mapsto \operatorname{St}_{u_m} \cdots \operatorname{St}_{u_1} A$ liên tục tại $L$ theo @lem:isym-continuity, dùng $m$ lần. Vậy các vật thể $\operatorname{St}_{u_m} \cdots \operatorname{St}_{u_1} L_j$ dần tới $A_m$, và với $j$ lớn chúng có $\rho < \rho^*$. Nhưng chúng nằm trong $\mathcal{K}(K)$. Mâu thuẫn này chứng tỏ $L = \rho^* B$. So sánh các thể tích ta được $\rho^* = r_K$.

Bước 4. Ta khẳng định: với mỗi $\eta > 0$ có một $\delta > 0$ sao cho mỗi vật thể lồi $M \subseteq (1 + \delta) r_K B$ có $\operatorname{vol}(M) = \kappa_n r_K^n$ thỏa mãn $d_H(M, r_K B) < \eta$. Nếu không, có các vật thể lồi $M_i \subseteq (1 + \frac1i) r_K B$ có thể tích này và có $d_H(M_i, r_K B) \ge \eta$. Theo @thm:cbod-blaschke và @prop:cbod-volume, một dãy con dần tới một vật thể lồi $M$ với $\operatorname{vol}(M) = \kappa_n r_K^n$ và $d_H(M, r_K B) \ge \eta$. Giới hạn $M$ nằm trong mỗi hình cầu đóng $(1 + \frac1i) r_K B$, nên $M \subseteq r_K B$, và $M \ne r_K B$. Như ở bước 2, có một điểm $z$ với $|z| = r_K$ và một hình cầu $z + \varepsilon B$ không cắt $M$. Hình cầu này cắt phần trong của $r_K B$ theo một tập mở, nên $\operatorname{vol}(M) < \kappa_n r_K^n$, mâu thuẫn.

Bước 5. Lớp $\mathcal{K}(M)$ của một vật thể $M \in \mathcal{K}(K)$ nằm trong $\mathcal{K}(K)$, và các bước 1 đến 3 cho $M$ cho $\inf_{\mathcal{K}(M)} \rho = r_K$. Vậy ta có thể chọn lần lượt các danh sách hữu hạn các hướng: danh sách thứ $k$ đưa vật thể cuối cùng $M_{k-1}$ tới một vật thể $M_k$ có $\rho(M_k) < (1 + \frac1k) r_K$. Ghép mọi danh sách thành một dãy $u_1, u_2, \dots$. Theo phần 4 của @prop:isym-steiner, $\rho(K_j)$ không tăng theo $j$. Nó không nhỏ hơn $r_K$, vì $K_j \subseteq \rho(K_j) B$ có thể tích $\kappa_n r_K^n$. Vậy $\rho(K_j) \to r_K$, và bước 4 cho $K_j \to r_K B$.
:::

Định lý cho một chứng minh thứ hai của @eq:isym-isoperimetric cho một vật thể $K$ có điểm trong. Theo phần 3 của @prop:isym-steiner, $S(K_j) \le S(K)$ với mọi $j$. Theo phần 1 của @prop:isym-surface-area, $S(K_j) \to S(r_K B)$. Vậy $S(r_K B) \le S(K)$, và đây là @eq:isym-isoperimetric. Chứng minh thứ hai không cho trường hợp dấu bằng xảy ra, vì một bất đẳng thức ngặt $S(K_j) < S(K)$ không nhất thiết còn ngặt khi qua giới hạn. Tương tự, phần 4 của @prop:isym-steiner cho $\operatorname{diam} K_j \le \operatorname{diam} K$. Vì $|\operatorname{diam} M - \operatorname{diam} N| \le 2 d_H(M, N)$, qua giới hạn ta được $2 r_K \le \operatorname{diam} K$. Đây là bất đẳng thức đẳng kính của mục sau.

::: check chk:isym-steiner

1. Tìm $\operatorname{St}_{e_2} Q$ cho hình vuông $Q$ có các đỉnh $(0, 0)$, $(1, 0)$, $(1, 1)$ và $(0, 1)$.
2. Vì sao chứng minh của bước 3 cần $A \subseteq \rho^* B$?
3. Hãy nêu một vật thể lồi $K$ không phải là hình cầu và một hướng $u$ với $\operatorname{St}_u K = K$.
:::
