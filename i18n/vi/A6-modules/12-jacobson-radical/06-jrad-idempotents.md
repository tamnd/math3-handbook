---
title: Nâng lũy đẳng
source: content/A6-modules/12-jacobson-radical/06-jrad-idempotents.md
source_hash: "7ec9427c"
translator: agent
reviewed_by: ""
---

## Bước nâng

Cho $N$ là một iđêan hai phía của $R$, và cho $a \in R$ có ảnh lũy đẳng trong $R/N$, tức là $a^2 - a \in N$. Ta tìm một lũy đẳng $e$ với $e - a \in N$. Trong $R = \mathbb{Z}/72$ với $N = (6)$, phần tử $a = 3$ có $a^2 - a = 6 \in N$, và $3$ không lũy đẳng. Bước
$$ a \mapsto b = 3a^2 - 2a^3 $$
hoạt động giống phương pháp Newton: nó bình phương sai số. Đặt $n = a^2 - a$ và $c = 1 - 2a$. Khi đó $b - a = nc$, và $c^2 = 1 + 4n$, nên
$$ b^2 - b = n + 2anc + n^2c^2 - nc = n(1 - c^2) + n^2c^2 = n^2(4n - 3) . $$
Các phần tử $a$, $n$, $b$ và $c$ là các đa thức theo $a$, nên chúng giao hoán với nhau, và phép tính đúng trong mọi vành.

::: theorem thm:jrad-lifting-idempotents (Nâng lũy đẳng)
Cho $N$ là một iđêan hai phía nil của $R$, và $a \in R$ với $n = a^2 - a \in N$. Định nghĩa $a_0 = a$ và $a_{i+1} = 3a_i^2 - 2a_i^3$. Nếu $n^m = 0$ và $2^k \geq m$, thì $e = a_k$ là một lũy đẳng với $e - a \in N$.
:::

::: proof
Ta chứng minh bằng quy nạp rằng $a_i - a \in N$ và $a_i^2 - a_i = n^{2^i} u_i$ với một đa thức $u_i$ theo $a$ có hệ số nguyên. Với $i = 0$ lấy $u_0 = 1$. Nếu khẳng định đúng với $i$, đặt $n_i = a_i^2 - a_i \in N$. Phép tính ở trên cho $a_{i+1} - a_i = n_i(1 - 2a_i) \in N$ và
$$ a_{i+1}^2 - a_{i+1} = n_i^2(4n_i - 3) = n^{2^{i+1}} u_i^2 (4n_i - 3) . $$
Vậy $e = a_k$ có $e - a \in N$ và $e^2 - e = n^{2^k} u_k = 0$.
:::

::: lean thm:jrad-lifting-idempotents
:::

Trong $\mathbb{Z}/72$ với $a = 3$, các bước là $3 \mapsto 45 \mapsto 9$ (@fig:jrad-lifting). Các sai số $a_i^2 - a_i$ là $6$, $36$ và $0$, và quả thật $6^2 = 36$ và $36^2 = 0$. Lũy đẳng $9$ và phần bù $1 - 9 = 64$ của nó tách $\mathbb{Z}/72 \cong \mathbb{Z}/8 \times \mathbb{Z}/9$, vì $9 \equiv 1 \pmod 8$ và $9 \equiv 0 \pmod 9$. Chúng nâng các lũy đẳng $3$ và $4$ của $\mathbb{Z}/6 \cong \mathbb{Z}/2 \times \mathbb{Z}/3$.

::: figure fig:jrad-lifting {fig=a6-jrad-lifting width=0.8}
$72$ phần tử của $\mathbb{Z}/72$ trên một đường tròn, với lớp $3 + (6)$ được đánh dấu: mười hai phần tử $3, 9, 15, \dots, 69$. Bước $a \mapsto 3a^2 - 2a^3$ gửi $3$ thành $45$ và $45$ thành $9$, bên trong lớp đó. Các sai số $a^2 - a$ là $6$, $36$ và $0$, nên $9$ là lũy đẳng.
:::

::: algorithm alg:jrad-lift (Nâng một lũy đẳng) {lean="none: chứng minh cần phép lặp cụ thể và cận của nó cho số bước, mà Lean chưa có"}
Đầu vào: một vành $R$, một phép kiểm tra tính thuộc vào một iđêan nil $N$, một phần tử $a$ với $a^2 - a \in N$, và một cận $s$ cho số bước. Đầu ra: một lũy đẳng $e$ với $e - a \in N$.

1. kiểm tra rằng $a^2 - a \in N$
2. lặp lại nhiều nhất $s$ lần: nếu $a^2 = a$ thì dừng; nếu không, thay $a$ bởi $3a^2 - 2a^3$, và kiểm tra rằng $a$ mới nằm trong lớp cũ modulo $N$
3. kiểm tra rằng $a^2 = a$, và trả về $e = a$
:::

Hàm `Lift` của `examples/A6/radical` hoạt động trên mọi kiểu có các phép toán vành mà nó cần. Các phép thử chạy nó trong $\mathbb{Z}/72$, $\mathbb{Z}/100$ và các ma trận $2 \times 2$ trên $\mathbb{Z}/4$.

```go file=examples/A6/radical/radical.go region=lift
for range maxSteps {
    e2 := r.Mul(e, e)
    if r.Equal(e2, e) {
        break
    }
    e = r.Sub(r.Scale(3, e2), r.Scale(2, r.Mul(e2, e))) // 3e^2 - 2e^3
    if !inN(r.Sub(e, a)) {
        return e, errors.New("radical: a step left the class of a")
    }
}
```

Một hệ đầy đủ các lũy đẳng cũng nâng được. Các lũy đẳng $e_1, \dots, e_r$ là trực giao khi $e_i e_j = 0$ với $i \neq j$, và đầy đủ khi $e_1 + \dots + e_r = 1$.

::: proposition prop:jrad-lift-orthogonal (Nâng các lũy đẳng trực giao)
Cho $N$ là một iđêan hai phía nil của $R$, và $\bar e_1, \dots, \bar e_r$ là các lũy đẳng trực giao đầy đủ của $\bar R = R/N$. Khi đó có các lũy đẳng trực giao đầy đủ $e_1, \dots, e_r$ của $R$ có ảnh là $\bar e_i$.
:::

::: proof
Quy nạp theo $r$. Với $r = 1$, $\bar e_1 = 1$, và $e_1 = 1$. Với $r \geq 2$, nâng $\bar e_1$ thành một lũy đẳng $e_1$ theo @thm:jrad-lifting-idempotents, và đặt $f = 1 - e_1$. Vành $S = fRf$ có phần tử đơn vị $f$, và các phần tử $y$ của nó có $e_1 y = y e_1 = 0$. Ánh xạ $S \to \bar f \bar R \bar f$ là toàn ánh, với hạt nhân $S \cap N = fNf$, một iđêan nil của $S$. Các phần tử $\bar e_2, \dots, \bar e_r$ nằm trong $\bar f \bar R \bar f$, vì $\bar f = 1 - \bar e_1$ và $\bar e_1\bar e_i = \bar e_i\bar e_1 = 0$. Ở đó chúng là các lũy đẳng trực giao đầy đủ có tổng $\bar f$. Theo giả thiết quy nạp, chúng nâng thành các lũy đẳng trực giao đầy đủ $e_2, \dots, e_r$ của $S$, có tổng $f$. Khi đó $e_1, \dots, e_r$ trực giao, có tổng $e_1 + f = 1$.
:::

::: lean prop:jrad-lift-orthogonal
:::

## Môđun không phân tích được chính

Nếu $e$ là một lũy đẳng của $R$ và $e = f + f'$ với các lũy đẳng trực giao $f, f' \neq 0$, thì $Re = Rf \oplus Rf'$. Ở đây $Rf \subseteq Re$, vì $f = fe$, và tương tự $Rf' \subseteq Re$. Ngoài ra $x = xe = xf + xf'$ với $x \in Re$, và $y = rf = sf'$ cho $y = yf = sf'f = 0$. Ngược lại, cho $Re = A \oplus B$ với $A, B \neq 0$, và viết $e = f + f'$ với $f \in A$ và $f' \in B$. Với $x \in A$ ta có $x = xe = xf + xf'$ với $xf \in A$ và $xf' \in B$, nên $xf = x$ và $xf' = 0$. Với $x = f$ điều này cho $f^2 = f$ và $ff' = 0$. Vì $xf = x$ với mọi $x \in A$ và $A \neq 0$, nên cũng có $f \neq 0$. Điều tương tự đúng cho $B$, nên $f$ và $f'$ là các lũy đẳng trực giao khác không.

::: definition def:jrad-principal-indecomposable (Môđun không phân tích được chính)
Một lũy đẳng $e \neq 0$ là một **lũy đẳng nguyên thủy** khi nó không là tổng của hai lũy đẳng trực giao khác không, tức là khi $Re$ không phân tích được. Với một vành Artin trái $R$, một **môđun không phân tích được chính** là một môđun trái $Re$ với $e$ là một lũy đẳng nguyên thủy.
:::

::: lean def:jrad-principal-indecomposable
:::

Cho $R$ là vành Artin trái với $J = J(R)$. Viết vành nửa đơn $\bar R = R/J$ thành tổng trực tiếp của các iđêan trái đơn, $\bar R = \bar R \bar e_1 \oplus \dots \oplus \bar R \bar e_r$, với các lũy đẳng trực giao đầy đủ $\bar e_i$. Theo @prop:jrad-lift-orthogonal chúng nâng thành $e_1, \dots, e_r$, và $R = Re_1 \oplus \dots \oplus Re_r$. Với một lũy đẳng $e$, ánh xạ $Re \to \bar R \bar e$ là toàn ánh với hạt nhân $Re \cap J = Je$, vì $x = xe$ với $x \in Re$. Vậy $Re/Je \cong \bar R \bar e$. Thương này là đỉnh của $Re$.

::: proposition prop:jrad-pim-simple (Môđun không phân tích được chính và môđun đơn) {lean="none: chứng minh cần phép nâng lũy đẳng và phủ xạ ảnh qua nhiều bước, một lập luận dài mà Lean chưa có"}
Cho $R$ là một vành Artin trái và $J = J(R)$.

1. Nếu $e$ là một lũy đẳng nguyên thủy, thì $Re/Je$ là đơn.
2. Với các lũy đẳng nguyên thủy $e$ và $f$, $Re \cong Rf$ đúng khi $Re/Je \cong Rf/Jf$.
3. Mỗi môđun đơn là $Re_i/Je_i$ với một trong các $e_i$ ở trên.

Vậy $P \mapsto P/JP$ là một song ánh từ các môđun không phân tích được chính vào các môđun đơn, sai khác một đẳng cấu.
:::

::: proof
1. $Re/Je \neq 0$ theo @thm:jrad-nakayama, vì $Re \neq 0$ hữu hạn sinh. Iđêan trái $\bar R \bar e \cong Re/Je$ của $\bar R$ là nửa đơn. Nếu nó không đơn, thì $\bar R \bar e = A \oplus B$ với $A, B \neq 0$, và $\bar e = \bar f + \bar f'$ với các lũy đẳng trực giao. Chúng nằm trong $\bar e \bar R \bar e$, vì $\bar e \bar f = (\bar f + \bar f')\bar f = \bar f$ và $\bar f \bar e = \bar f$. Vành $eRe$ có phần tử đơn vị $e$, và $eRe \to \bar e \bar R \bar e$ là toàn ánh với hạt nhân lũy linh $eJe$. Theo @prop:jrad-lift-orthogonal, $e = f + f'$ với các lũy đẳng trực giao khác không $f, f' \in eRe$. Điều này mâu thuẫn với tính nguyên thủy.

2. Một đẳng cấu $Re \cong Rf$ gửi $JRe = Je$ lên $Jf$. Ngược lại, cho $\varphi : Re \to Rf/Jf$ là hợp thành của $Re \to Re/Je$ và đẳng cấu đó. Vì $Re$ xạ ảnh, do là một hạng tử của $R$, nên $\varphi$ nâng thành $\psi : Re \to Rf$. Khi đó $\psi(Re) + Jf = Rf$, nên $\psi$ là toàn ánh theo @thm:jrad-nakayama. Vì $Rf$ xạ ảnh, $\psi$ chẻ ra, và $Re \cong Rf \oplus \ker \psi$. Vì $Re$ không phân tích được và $Rf \neq 0$, nên $\ker \psi = 0$.

3. $Re_i/Je_i \cong \bar R\bar e_i$ là đơn theo cách chọn các $\bar e_i$. Vậy mỗi $e_i$ là nguyên thủy. Nếu $e_i = f + f'$ với các lũy đẳng trực giao khác không, thì $Re_i/Je_i \cong Rf/Jf \oplus Rf'/Jf'$. Cả hai hạng tử đều khác không theo @thm:jrad-nakayama, điều này mâu thuẫn với tính đơn. Bây giờ cho $S$ là môđun đơn. Vì $S = \sum_i e_i S$, có $i$ và $s \in S$ với $e_i s \neq 0$. Ánh xạ $Re_i \to S$, $x \mapsto xs$, khác $0$, nên nó là toàn ánh. Hạt nhân của nó chứa $Je_i$, vì $JS = 0$, và $Re_i/Je_i$ là đơn. Vậy hạt nhân là $Je_i$, và $S \cong Re_i/Je_i$.
:::

## Hai ví dụ

**Vành tam giác $T_2(k)$.** Các lũy đẳng $E_{11}$ và $E_{22}$ là nguyên thủy, vì $T_2(k)E_{jj}$ là cột thứ $j$, và các cột không phân tích được, như được tính dưới đây. Vậy $T_2(k)$ có hai môđun không phân tích được chính (@fig:jrad-pims):

- $P_1 = T_2(k) E_{11} = kE_{11}$, có số chiều $1$. Nó là đơn, và $P_1 \cong S_1$.
- $P_2 = T_2(k) E_{22} = kE_{12} + kE_{22}$, có số chiều $2$. Căn $JP_2 = kE_{12}$ của nó là một bản sao của $S_1$, và đỉnh $P_2/JP_2$ của nó là $S_2$. Môđun con $kE_{12}$ là môđun con duy nhất của nó khác $0$ và $P_2$, nên $P_2$ không phân tích được.

Các lũy đẳng nâng $\bar e_1$ không duy nhất: mỗi $E_{11} + bE_{12}$ là một lũy đẳng của $T_2(k)$ có ảnh $\bar e_1$. Bước nâng thực sự có tác dụng trong $T_3(k)$: $a = E_{11} + E_{23}$ có $a^2 = E_{11}$, nên $a^2 - a = -E_{23} \in J$, và một bước cho $3E_{11} - 2E_{11} = E_{11}$.

::: figure fig:jrad-pims {fig=a6-jrad-pims width=0.8}
Hai môđun không phân tích được chính của $T_2(k)$. Trái: $P_1 = kE_{11}$, cột thứ nhất, là môđun đơn. Phải: $P_2$, cột thứ hai, với đỉnh $S_2$, sinh bởi ảnh của $E_{22}$, nằm trên căn $kE_{12} \cong S_1$ của nó. Mũi tên là phép nhân bên trái với $E_{12}$, gửi $E_{22}$ thành $E_{12}$.
:::

**Đại số nhóm $\mathbb{F}_p[C_p]$.** Nó là vành địa phương, với $R/J \cong \mathbb{F}_p$. Một lũy đẳng $e$ của một vành địa phương là $0$ hoặc $1$: một trong hai phần tử $e$ và $1 - e$ là phần tử khả nghịch, vì tổng của chúng là $1$, và $e(1 - e) = 0$. Vậy $1$ là lũy đẳng nguyên thủy duy nhất, và $R$ là môđun không phân tích được chính duy nhất. Đỉnh của nó là môđun đơn duy nhất $\mathbb{F}_p$, và các tầng căn của nó là $p$ bản sao của $\mathbb{F}_p$, như với $\mathbb{F}_2[C_4]$ trong @fig:jrad-loewy.

::: check chk:jrad-idempotents
1. Hãy nâng lũy đẳng $3$ của $\mathbb{Z}/6$ lên $\mathbb{Z}/36$.
2. $a = E_{11} + E_{12}$ có là một lũy đẳng của $T_2(k)$ không? Có $T_2(k) a = T_2(k) E_{11}$ không? Có $T_2(k) a \cong T_2(k) E_{11}$ không?
3. Hãy tìm các môđun không phân tích được chính của $\mathbb{Z}/72$ và đỉnh của chúng.
:::
