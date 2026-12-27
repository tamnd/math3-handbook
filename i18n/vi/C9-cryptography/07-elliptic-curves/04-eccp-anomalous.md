---
title: "Đường cong dị thường"
source: content/C9-cryptography/07-elliptic-curves/04-eccp-anomalous.md
source_hash: "9bdda240"
translator: agent
reviewed_by: ""
---

Theo cận Hasse (@thm:ecff-hasse), một đường cong trên $\mathbb{F}_p$ có $p + 1 - t$ điểm với $|t| \le 2\sqrt{p}$. Một nhóm có cấp nguyên tố trông lý tưởng cho mật mã, và chính cấp $p$, với $t = 1$, là một trong các số nguyên tố trong khoảng này. Một đường cong eliptic trên $\mathbb{F}_p$ có đúng $p$ điểm là một **đường cong dị thường**. Đường cong mẫu thứ ba $y^2 = x^3 + 5x + 33$ trên $\mathbb{F}_{1019}$ là một đường cong như vậy. Trên một đường cong như vậy, phương pháp rho của @thm:eccr-rho-bound vẫn cần khoảng $\sqrt{p}$ bước, nhưng một phương pháp khác chỉ cần $O(\log p)$ phép toán. Mục này chứng minh điều đó.

Ý tưởng là rời khỏi $\mathbb{F}_p$. Nâng hai điểm lên một đường cong trên $\mathbb{Q}$ và nhân chúng với $p$. Các tích nằm trong hạt nhân của phép rút gọn, và ở đó T4, Chương 3 cho một tọa độ $t$ biến luật nhóm thành phép cộng, modulo một lũy thừa của $p$. Trên tọa độ này, lôgarit rời rạc là một phép chia.

## Phép nâng

Cố định một số nguyên tố $p > 3$ và một đường cong eliptic $\tilde{E} : y^2 = x^3 + ax + b$ trên $\mathbb{F}_p$ với $\# \tilde{E}(\mathbb{F}_p) = p$. Cho $\tilde{P} \ne O$ và $\tilde{Q} = k\tilde{P}$ với $0 \le k < p$. Nếu $\tilde{Q}$ là $O$ hoặc $\pm \tilde{P}$, thì $k$ bằng $0$, $1$ hoặc $p - 1$. Trong các trường hợp còn lại, hai điểm có tọa độ thứ nhất khác nhau. Chọn các số nguyên $x_1, y_1$ có số dư là các tọa độ của $\tilde{P}$, và các số nguyên $x_2, y_2$ cho $\tilde{Q}$, sao cho $u = x_1 - x_2$ nguyên tố cùng nhau với $p$. Có đúng một đường cong
$$ E : y^2 = x^3 + Ax + B , \qquad A = \frac{(y_1^2 - x_1^3) - (y_2^2 - x_2^3)}{x_1 - x_2} , \quad B = y_1^2 - x_1^3 - Ax_1 , $$ {#eq:eccp-lift}
trên $\mathbb{Q}$ đi qua $P = (x_1, y_1)$ và $Q = (x_2, y_2)$. Mẫu số của $A$ và $B$ chia hết $u$, nên các mẫu số này nguyên tố cùng nhau với $p$, và $A, B$ rút gọn thành $a, b$. Modulo $p$, hai phương trình tuyến tính cho $A$ và $B$ có nghiệm duy nhất $(a, b)$, vì $\tilde{x}_1 \ne \tilde{x}_2$.

T4 làm việc với các hệ số nguyên. Phép đổi biến $(x, y) \mapsto (u^2 x, u^3 y)$ cho đường cong $y^2 = x^3 + u^4 A x + u^6 B$ có hệ số nguyên và biến nhóm thành một nhóm đẳng cấu. Phép đổi biến này không làm thay đổi $v_p(x)$ và $v_p(y)$, và chia $t = x/y$ cho đơn vị $u$. Vậy các kết quả của T4 mà ta dùng cũng đúng với $E$, và ta áp dụng chúng trực tiếp cho $E$. Ở đây một đồng dư giữa các số hữu tỉ modulo $p^j$ có nghĩa là hiệu của chúng có định giá $p$-adic ít nhất là $j$.

Từ T4 ta cần ba kết quả. Hạt nhân của phép rút gọn $E(p)$ là tập các điểm $(x, y)$ của $E(\mathbb{Q})$ có $v_p(x) < 0$, cùng với $O$. Theo @thm:tors-reduction-injective, phép rút gọn là một đồng cấu $E(\mathbb{Q}) \to \tilde{E}(\mathbb{F}_p)$ có hạt nhân $E(p)$; định lý áp dụng được vì $p$ không chia hết $2(4a^3 + 27b^2)$. Theo @lem:tors-denominators, một điểm của $E(p)$ có $v_p(x) = -2j$ và $v_p(y) = -3j$ với một số $j \ge 1$ nào đó, nên $t = x/y$ có $v_p(t) = j$. Điểm này nằm trong nhóm nhỏ hơn $E(p^2)$ khi và chỉ khi $j \ge 2$, tức là khi $v_p(t) \ge 2$. Theo @thm:tors-filtration, $t(S_1 + S_2) \equiv t(S_1) + t(S_2) \pmod{p^5}$ với $S_1, S_2 \in E(p)$. Phép quy nạp và đẳng thức $t(-S) = -t(S)$ cho $t(jS) \equiv j\,t(S) \pmod{p^5}$ với mọi số nguyên $j$.

::: theorem thm:eccp-anomalous (Lôgarit trên một đường cong dị thường)
Cho $p > 3$, $\tilde{E}$, $\tilde{P}$, $\tilde{Q} = k\tilde{P}$ và các điểm nâng $P, Q$ trên $E$ như ở trên.

1. Các điểm $pP$ và $pQ$ nằm trong $E(p)$, và $t(pQ) \equiv k\, t(pP) \pmod{p^2}$.
2. Nếu $pP \notin E(p^2)$, thì $t(pP)/p$ nguyên tố cùng nhau với $p$, và $k \equiv \dfrac{t(pQ)/p}{t(pP)/p} \pmod p$.
3. Đặt $S = (p - 1)P$. Khi đó $t(pP) \equiv (x_S - x_1)/(y_1 - y_S) \pmod{p^2}$. Ta có thể tính điểm $S$ modulo $p^2$, và do đó $t(pP)$ modulo $p^2$, với $O(\log p)$ phép cộng, phép nhân và phép nghịch đảo modulo $p^2$. Điều tương tự đúng với $Q$.
:::

::: proof
Phần 1. Điểm $P$ rút gọn thành $\tilde{P}$, và $p\tilde{P} = O$, vì nhóm $\tilde{E}(\mathbb{F}_p)$ có cấp $p$. Vậy $pP$ rút gọn thành $O$ và nằm trong $E(p)$. Điều tương tự đúng với $pQ$. Điểm $R = Q - kP$ rút gọn thành $\tilde{Q} - k\tilde{P} = O$, nên $R \in E(p)$ và $v_p(t(R)) \ge 1$. Khi đó đồng dư $t(pR) \equiv p\, t(R) \pmod{p^5}$ cho $v_p(t(pR)) \ge 2$. Bây giờ $pQ = k(pP) + pR$ là một tổng trong $E(p)$, nên
$$ t(pQ) \equiv k\, t(pP) + t(pR) \equiv k\, t(pP) \pmod{p^2} . $$

Phần 2. Nếu $pP \in E(p) \setminus E(p^2)$, thì $v_p(t(pP)) = 1$, nên $t(pP)/p$ có định giá 0. Chia đồng dư của phần 1 cho $p$; ta được một đồng dư modulo $p$, rồi chia đồng dư này cho đơn vị $t(pP)/p$.

Phần 3. Tính $S$ bằng phương pháp nhân đôi và cộng (@alg:eccr-double-add) bắt đầu từ $P$. Mỗi bước nhân đôi một điểm $jP$ với $1 \le j < p$, hoặc cộng $P$ vào $jP$ với $2 \le j \le p - 2$. Các điểm rút gọn $j\tilde{P}$ khác $O$, và $j\tilde{P} \ne \pm \tilde{P}$ trong trường hợp thứ hai. Ngoài ra $\tilde{E}(\mathbb{F}_p)$ có cấp lẻ, nên không điểm nào của nhóm này có $\tilde{y} = 0$. Vậy mọi mẫu số $x_2 - x_1$ hoặc $2y_1$ trong các công thức của @prop:glaw-formulas đều nguyên tố cùng nhau với $p$. Khi đó các công thức, tính modulo $p^2$, cho số dư modulo $p^2$ của các tọa độ hữu tỉ. Theo @prop:eccr-double-add-cost, có nhiều nhất là $2\log_2 p$ bước.

Để chứng minh công thức, đặt $pP = S + P = (x_3, y_3)$. Nếu $pP = O$, thì $x_S = x_1$, và cả hai vế đều bằng 0. Trong trường hợp ngược lại, $\tilde{S} = -\tilde{P}$, nên $x_S \equiv x_1$ và $y_1 - y_S \equiv 2y_1 \not\equiv 0 \pmod p$. Dây cung qua $S$ và $P$ có hệ số góc $\lambda$ với $\mu = 1/\lambda = (x_1 - x_S)/(y_1 - y_S)$ và $v_p(\mu) \ge 1$. Theo @eq:glaw-short-add, ta có $x_3 = \lambda^2 - x_1 - x_S$ và $y_3 = \lambda(x_1 - x_3) - y_1$. Nhân cả hai đẳng thức với $\mu^3$:
$$ \mu^3 x_3 = \mu \bigl( 1 - (x_1 + x_S)\mu^2 \bigr) , \qquad \mu^3 y_3 = -1 + (2x_1 + x_S)\mu^2 - y_1 \mu^3 . $$
Vế phải thứ hai $\equiv -1 \pmod{p^2}$, và vế phải thứ nhất $\equiv \mu \pmod{p^3}$. Vậy $t(pP) = x_3/y_3 \equiv -\mu \pmod{p^3}$, và đây chính là công thức.
:::

@fig:eccp-lift cho thấy đường đi của chứng minh. Trong phần 3, phép trừ $x_S - x_1$ là bước cần đến $p^2$: modulo $p$, hiệu này bằng 0, và chỉ chữ số tiếp theo của hiệu trong cơ số $p$ mang thông tin.

::: figure fig:eccp-lift {fig=c9-eccp-lift width=0.85}
Tấn công bằng phép nâng trên $y^2 = x^3 + 5x + 33$ trên $\mathbb{F}_{1019}$. Các điểm $\tilde{P}$ và $\tilde{Q} = 700\tilde{P}$ được nâng thành $P$ và $Q$ trên một đường cong trên $\mathbb{Q}$. Phép rút gọn là một toàn ánh từ đường cong nâng tới đường cong trên $\mathbb{F}_{1019}$, với hạt nhân $E(p)$. Phép nhân với $p$ chuyển $P$ và $Q$ vào $E(p)$, nơi $t/p$ được đọc modulo $p$. Điểm $p(Q - 700P)$ nằm sâu hơn, trong $E(p^2)$, và đây là lý do $t(pQ) \equiv 700\, t(pP)$.
:::

## Tấn công

::: algorithm alg:eccp-smart (Lôgarit trên một đường cong dị thường)
Đầu vào: một số nguyên tố $p > 3$, một đường cong $\tilde{E} : y^2 = x^3 + ax + b$ trên $\mathbb{F}_p$ có $p$ điểm, một điểm $\tilde{P} \ne O$ và điểm $\tilde{Q} = k\tilde{P}$.

1. Nếu $\tilde{Q} = O$, $\tilde{P}$ hoặc $-\tilde{P}$, trả về lần lượt $0$, $1$ hoặc $p - 1$.
2. Chọn ngẫu nhiên các số nguyên $x_1, y_1, x_2, y_2$ modulo $p^2$ rút gọn thành các tọa độ của $\tilde{P}$ và $\tilde{Q}$.
3. Tính $A$ và $B$ modulo $p^2$ theo @eq:eccp-lift.
4. Trên $y^2 = x^3 + Ax + B$ modulo $p^2$, tính $S = (p - 1)(x_1, y_1)$ và $T = (p - 1)(x_2, y_2)$.
5. Đặt $\psi_P = \frac{x_S - x_1}{p} \cdot \frac{1}{y_1 - y_S} \bmod p$ và $\psi_Q = \frac{x_T - x_2}{p} \cdot \frac{1}{y_2 - y_T} \bmod p$.
6. Nếu $\psi_P = 0$, quay lại bước 2. Trong trường hợp ngược lại, trả về $k = \psi_Q / \psi_P \bmod p$.
:::

Theo @thm:eccp-anomalous, kết quả là đúng mỗi khi $\psi_P \ne 0$, và một lượt chạy tốn $O(\log p)$ phép toán modulo $p^2$. Lượt chạy thất bại khi $pP \in E(p^2)$. Đây là một điều kiện modulo $p$ đối với phép nâng, và ta dự đoán điều kiện này xảy ra với khoảng một phép nâng trong $p$ phép nâng. Với đường cong mẫu và $\tilde{P} = (2, 207)$, một chương trình đã thử $10^6$ phép nâng ngẫu nhiên: 975 phép nâng thất bại, gần với $10^6/1019 \approx 981$, và không phép nâng nào cho một giá trị $k$ sai. Vậy bước 6 gần như không bao giờ lặp lại, và chi phí kỳ vọng là $O(\log p)$ phép toán modulo $p^2$. Phương pháp này nhanh hơn theo cấp số mũ so với $\sqrt{p}$ bước của phương pháp rho.

```go file=examples/C9/curves/smart.go region=smart
// Smart finds k with Q = kP on a curve E over F_p with exactly p points,
// for P != O. It lifts P and Q to a curve modulo p^2 through both lifts,
// multiplies them by p - 1 there, and reads t(pP)/p and t(pQ)/p modulo p.
// It returns the number of lifts that it tried, since a lift fails when
// t(pP) is divisible by p^2.
func Smart(E Curve, P, Q Point, rng *rand.Rand) (k int64, tries int) {
    p := E.M
    switch {
    case Q.Inf:
        return 0, 0
    case Q == P:
        return 1, 0
    case Q == E.Neg(P):
        return p - 1, 0
    }
    m := p * p
    for {
        tries++
        x1, y1 := P.X+p*rng.Int63n(p), P.Y+p*rng.Int63n(p)
        x2, y2 := Q.X+p*rng.Int63n(p), Q.Y+p*rng.Int63n(p)
        // The curve y^2 = x^3 + Ax + B modulo p^2 through both lifts.
        c1 := Mod(y1*y1-x1*x1%m*x1, m)
        c2 := Mod(y2*y2-x2*x2%m*x2, m)
        A := Mod(c1-c2, m) * Inv(x1-x2, m) % m
        L := Curve{A: A, B: Mod(c1-A*x1, m), M: m}
        psiP, ok1 := psi(L, Point{X: x1, Y: y1}, p)
        psiQ, ok2 := psi(L, Point{X: x2, Y: y2}, p)
        if !ok1 || !ok2 || psiP == 0 {
            continue // this lift fails: take another one
        }
        return psiQ * Inv(psiP, p) % p, tries
    }
}

// psi is t(pR)/p modulo p for a lift R, where pR = (p-1)R + R and
// t(pR) = (x(S) - x(R)) / (y(R) - y(S)) modulo p^2 with S = (p-1)R.
func psi(L Curve, R Point, p int64) (int64, bool) {
    S, ok := L.Mul(p-1, R)
    if !ok || S.Inf {
        return 0, false
    }
    num := Mod(S.X-R.X, L.M) // divisible by p
    return (num / p) * Inv(R.Y-S.Y, p) % p, true
}
```

::: example ex:eccp-anomalous (Một lôgarit trên đường cong dị thường)
Trên $y^2 = x^3 + 5x + 33$ trên $\mathbb{F}_{1019}$, lấy $\tilde{P} = (2, 207)$ và $\tilde{Q} = (505, 839)$. Nâng cả hai điểm bằng chính các số nguyên đó. Khi đó @eq:eccp-lift cho, modulo $1019^2 = 1038361$,
$$ A \equiv 63183 , \qquad B \equiv 954836 , $$
và thật vậy $63183 \equiv 5$ và $954836 \equiv 33 \pmod{1019}$. Trên đường cong này modulo $p^2$, chương trình tìm được $S = 1018P \equiv (920159, 962748)$ và $T = 1018Q \equiv (349003, 283462)$. Bây giờ $x_S - x_1 = 920157 = 903 \cdot 1019$ và $y_1 - y_S \equiv 414 \pmod{1019}$, nên $\psi_P = 903/414 = 364$ trong $\mathbb{F}_{1019}$. Tương tự, $x_T - x_2 = 348498 = 342 \cdot 1019$ và $y_2 - y_T \equiv 659$, nên $\psi_Q = 342/659 = 50$. Kết quả là
$$ k = 50/364 = 700 \quad \text{trong } \mathbb{F}_{1019} , $$
và thật vậy $364 \cdot 700 = 254800 = 250 \cdot 1019 + 50$. Một lần tìm kiếm trên mọi bội xác nhận rằng $700\tilde{P} = \tilde{Q}$.
:::

Semaev [@semaev1998] và Smart [@smart1999] đã độc lập tìm ra tấn công này. Ta theo dạng của Smart, với phép nâng. Bài học cho việc chọn đường cong là một quy tắc trong các tiêu chuẩn: một đường cong trên $\mathbb{F}_q$ không được có đúng $q$ điểm. SP 800-186 nêu quy tắc này trong các tiêu chí của mình, “để tránh các tấn công dùng phép chuyển cộng tính” [@sp800186, Phụ lục C.1]. Từ “phép chuyển” rất đúng: $\psi$ là một đồng cấu từ nhóm các điểm lên nhóm cộng của $\mathbb{F}_p$, nơi lôgarit là phép chia. @sec:eccp-mov gặp một phép chuyển thứ hai, vào một nhóm nhân.

::: check chk:eccp-anomalous
1. Những giá trị nào của $t$ trong $p + 1 - t$ cho một đường cong dị thường, và vì sao có nhiều nhất là một giá trị?
2. Trong phần 3 của @thm:eccp-anomalous, vì sao phép tính $(p - 1)P$ modulo $p^2$ không thể gặp một mẫu số chia hết cho $p$, trong khi bước tới $pP$ thì gặp?
3. Một phép nâng với $pP \in E(p^2)$ thất bại. Khi đó thuật toán tính được gì cho $\psi_P$ và $\psi_Q$?
:::
