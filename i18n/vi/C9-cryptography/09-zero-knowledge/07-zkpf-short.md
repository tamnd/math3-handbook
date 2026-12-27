---
title: "Chứng minh ngắn"
source: content/C9-cryptography/09-zero-knowledge/07-zkpf-short.md
source_hash: "fae7978f"
translator: agent
reviewed_by: ""
---

Các chứng minh cho đến giờ đều lớn lên theo mệnh đề: một chiếc hộp cho mỗi đỉnh, và rất nhiều vòng. Với các mệnh đề về các vectơ trong một nhóm, có những chứng minh ngắn hơn nhiều. Mục này dựng một chứng minh trong đó một mệnh đề về hai vectơ độ dài $n$ được chứng minh bằng $2 \log_2 n$ phần tử nhóm và hai số. Hai công cụ làm nên chứng minh này: một đa thức khác $0$ hiếm khi bằng 0 tại một điểm ngẫu nhiên, và một vectơ có thể được gập đôi nhờ một câu thách đấu ngẫu nhiên.

## Đa thức tại các điểm ngẫu nhiên

::: lemma lem:zkpf-schwartz-zippel (Schwartz và Zippel)
Cho $F$ là một trường, $S \subseteq F$ là một tập hữu hạn, và $f \in F[X_1, \ldots, X_m]$ là một đa thức khác $0$ có bậc toàn phần $d$. Nếu $r_1, \ldots, r_m$ độc lập và có phân phối đều trên $S$, thì
$$ \Pr[f(r_1, \ldots, r_m) = 0] \le \frac{d}{\lvert S \rvert} . $$ {#eq:zkpf-schwartz-zippel}
:::

Với $m = 1$, đây là cận cho số nghiệm (@prop:idom-roots): $f$ có nhiều nhất là $d$ nghiệm, nên nhiều nhất là $d$ trong $\lvert S \rvert$ giá trị là không điểm. Trường hợp tổng quát suy ra bằng quy nạp theo $m$, khi viết $f$ dưới dạng một đa thức theo $X_m$ có các hệ số là các đa thức theo các biến còn lại. Chứng minh là @exr:zkpf-schwartz-zippel, và bổ đề này là của Schwartz [@schwartz1980] và Zippel [@zippel1979]. @fig:zkpf-schwartz-zippel cho thấy hai đa thức bậc 2 trên $\mathbb{F}_{13}$. Theo bổ đề, trong số 169 điểm có nhiều nhất là $2 \cdot 13 = 26$ không điểm.

::: figure fig:zkpf-schwartz-zippel {fig=c9-zkpf-schwartz-zippel width=0.95}
Các không điểm trong $\mathbb{F}_{13}^2$ của hai đa thức có bậc toàn phần 2. (a) Đa thức $(X - Y)(X + Y - 1)$ bằng 0 trên hai đường thẳng, gồm $13 + 13 - 1 = 25$ điểm, vì hai đường thẳng cắt nhau tại $(7, 7)$. (b) Đa thức $X^2 + Y^2 - 1$ bằng 0 tại 12 điểm. Cả hai đều ở dưới cận 26 điểm, tức là một tỉ lệ $2/13$, và đa thức thứ nhất gần đạt cận này.
:::

Bổ đề biến việc kiểm tra một đồng nhất thức thành việc kiểm tra tại một điểm. Hai đa thức có bậc không vượt quá $d$ trùng nhau tại một điểm ngẫu nhiên của một trường lớn thì bằng nhau, chỉ trừ một xác suất $d/\lvert F \rvert$. Trong một nhóm cấp $q \approx 2^{256}$, xác suất này không đáng kể, kể cả với $d = 2^{30}$. Mục 9.8 dựng một cam kết trên ý tưởng này.

## Gập một vectơ

Cho $\mathbb{G}$ là một nhóm có cấp nguyên tố $q$, và ký hiệu $\mathbf{g}^{\mathbf{a}} = g_1^{a_1} \cdots g_n^{a_n}$ với một vectơ $\mathbf{g} \in \mathbb{G}^n$ và $\mathbf{a} \in (\mathbb{Z}/q\mathbb{Z})^n$. Cho $\mathbf{g}, \mathbf{h} \in \mathbb{G}^n$ và $u \in \mathbb{G}$ là các phần tử sinh lấy từ một bước thiết lập trung thực, giữa chúng không có quan hệ nào được biết. Bên chứng minh biết các vectơ $\mathbf{a}, \mathbf{b}$, và đầu vào chung là
$$ P = \mathbf{g}^{\mathbf{a}} \, \mathbf{h}^{\mathbf{b}} \, u^{\langle \mathbf{a}, \mathbf{b} \rangle} . $$ {#eq:zkpf-ipa-statement}
Đây là một cam kết Pedersen cho hai vectơ và cho tích trong của chúng. Bên chứng minh có thể gửi $\mathbf{a}$ và $\mathbf{b}$, tức là $2n$ số, để chứng minh rằng nó mở được $P$. **Lập luận tích trong** của Bootle và các cộng sự [@bootle2016], trong dạng của Bünz và các cộng sự [@bunz2018], làm được điều này với ít số hơn nhiều.

Cho $n$ chẵn, viết $\mathbf{a} = (\mathbf{a}_L, \mathbf{a}_R)$ cho hai nửa của nó, và làm tương tự cho $\mathbf{b}$, $\mathbf{g}$ và $\mathbf{h}$. Với một câu thách đấu $x \ne 0$, đặt
$$ \mathbf{a}' = x \mathbf{a}_L + x^{-1} \mathbf{a}_R , \quad \mathbf{b}' = x^{-1} \mathbf{b}_L + x \mathbf{b}_R , \quad \mathbf{g}' = \mathbf{g}_L^{x^{-1}} \circ \mathbf{g}_R^{x} , \quad \mathbf{h}' = \mathbf{h}_L^{x} \circ \mathbf{h}_R^{x^{-1}} , $$ {#eq:zkpf-fold}
trong đó $\circ$ là phép nhân từng thành phần. Mỗi vectơ mới có độ dài $n/2$. Hãy khai triển các tích. Các số hạng $g_{L,i}^{a_{L,i}}$ và $g_{R,i}^{a_{R,i}}$ trở lại không đổi, $\langle \mathbf{a}_L, \mathbf{b}_L \rangle$ và $\langle \mathbf{a}_R, \mathbf{b}_R \rangle$ cũng vậy, còn các số hạng chéo mang $x^2$ hoặc $x^{-2}$:
$$ \mathbf{g}'^{\mathbf{a}'} \mathbf{h}'^{\mathbf{b}'} u^{\langle \mathbf{a}', \mathbf{b}' \rangle} = L^{x^2} P R^{x^{-2}}, \quad L = \mathbf{g}_R^{\mathbf{a}_L} \mathbf{h}_L^{\mathbf{b}_R} u^{\langle \mathbf{a}_L, \mathbf{b}_R \rangle}, \quad R = \mathbf{g}_L^{\mathbf{a}_R} \mathbf{h}_R^{\mathbf{b}_L} u^{\langle \mathbf{a}_R, \mathbf{b}_L \rangle} . $$ {#eq:zkpf-fold-identity}
Vậy nếu bên chứng minh gửi $L$ và $R$ trước khi thấy $x$, cả hai bên đều tính được $P' = L^{x^2} P R^{x^{-2}}$, và mệnh đề cho $(\mathbf{g}, \mathbf{h}, P)$ có độ dài $n$ trở thành mệnh đề cho $(\mathbf{g}', \mathbf{h}', P')$ có độ dài $n/2$.

::: algorithm alg:zkpf-inner-product (Lập luận tích trong)
1. đầu vào: $\mathbf{g}, \mathbf{h} \in \mathbb{G}^n$ với $n$ là một lũy thừa của 2, $u$ và $P$; với bên chứng minh, $\mathbf{a}$ và $\mathbf{b}$ thỏa @eq:zkpf-ipa-statement
2. khi $n > 1$:
3. $\quad$ bên $\mathcal{P}$: gửi $L$ và $R$ của @eq:zkpf-fold-identity
4. $\quad$ bên $\mathcal{V}$: gửi một $x \in (\mathbb{Z}/q\mathbb{Z}) \setminus \{0\}$ có phân phối đều
5. $\quad$ cả hai bên: thay $\mathbf{g}, \mathbf{h}$ bằng $\mathbf{g}', \mathbf{h}'$ của @eq:zkpf-fold, và thay $P$ bằng $L^{x^2} P R^{x^{-2}}$; bên $\mathcal{P}$ cũng thay $\mathbf{a}, \mathbf{b}$ bằng $\mathbf{a}', \mathbf{b}'$, và thay $n$ bằng $n/2$
6. bên $\mathcal{P}$: gửi các số $a$ và $b$ còn lại
7. bên $\mathcal{V}$: chấp nhận nếu $P = g^a h^b u^{ab}$
:::

Đoạn mã chạy cả hai bên. Đoạn mã lấy mỗi câu thách đấu là một giá trị băm của $P$, $L$ và $R$, theo phương pháp của Mục 9.6; nếu thay vào đó dùng một câu thách đấu có phân phối đều, ta có @alg:zkpf-inner-product. Các phần tử sinh được cố định bởi bước thiết lập, và một đầu vào băm đầy đủ cũng nêu tên chúng, như Mục 9.6 đòi hỏi.

```go file=examples/C9/zkproofs/ipa.go region=folding
// IPAProve folds the vectors a and b, of length a power of two, until one
// number of each is left. At each level it sends L and R; the challenge x
// is the hash of P, L and R. The generators and the vectors fold by x and
// 1/x, and P becomes L^(x^2) P R^(x^-2).
func IPAProve(g, h []int64, u, p int64, a, b []int64) IPAProof {
    var pf IPAProof
    for len(a) > 1 {
        n := len(a) / 2
        aL, aR, bL, bR := a[:n], a[n:], b[:n], b[n:]
        gL, gR, hL, hR := g[:n], g[n:], h[:n], h[n:]
        L := Mul(MultiExp(gR, aL), MultiExp(hL, bR), Exp(u, Inner(aL, bR)))
        R := Mul(MultiExp(gL, aR), MultiExp(hR, bL), Exp(u, Inner(aR, bL)))
        pf.L, pf.R = append(pf.L, L), append(pf.R, R)
        x := Challenge(p, L, R)
        xi := Inv(x, Q)
        g2, h2 := make([]int64, n), make([]int64, n)
        a2, b2 := make([]int64, n), make([]int64, n)
        for i := 0; i < n; i++ {
            g2[i] = Mul(Exp(gL[i], xi), Exp(gR[i], x))
            h2[i] = Mul(Exp(hL[i], x), Exp(hR[i], xi))
            a2[i] = Mod(aL[i]*x+aR[i]*xi, Q)
            b2[i] = Mod(bL[i]*xi+bR[i]*x, Q)
        }
        p = Mul(Exp(L, x*x), p, Exp(R, xi*xi))
        g, h, a, b = g2, h2, a2, b2
    }
    pf.A, pf.B = a[0], b[0]
    return pf
}

// IPAVerify folds the generators and P in the same way, and at the end
// checks P = g^a h^b u^(ab) with one generator of each kind.
func IPAVerify(g, h []int64, u, p int64, pf IPAProof) bool {
    for k := range pf.L {
        L, R := pf.L[k], pf.R[k]
        x := Challenge(p, L, R)
        xi := Inv(x, Q)
        n := len(g) / 2
        g2, h2 := make([]int64, n), make([]int64, n)
        for i := 0; i < n; i++ {
            g2[i] = Mul(Exp(g[i], xi), Exp(g[n+i], x))
            h2[i] = Mul(Exp(h[i], x), Exp(h[n+i], xi))
        }
        p = Mul(Exp(L, x*x), p, Exp(R, xi*xi))
        g, h = g2, h2
    }
    return len(g) == 1 && p == Mul(Exp(g[0], pf.A), Exp(h[0], pf.B), Exp(u, pf.A*pf.B))
}
```

::: theorem thm:zkpf-inner-product (Lập luận tích trong)
Đặt $n = 2^k$. Khi đó @alg:zkpf-inner-product có các tính chất sau.

1. Bên chứng minh trung thực luôn được chấp nhận.
2. Bên chứng minh gửi $2k = 2 \log_2 n$ phần tử nhóm và hai số, và bên kiểm chứng thực hiện $O(n)$ phép lũy thừa.
3. Lấy các cuộc trao đổi được chấp nhận tạo thành một cây: ở mỗi tầng có bốn câu thách đấu $x$ với bốn giá trị khác nhau của $x^2$. Từ một cây như vậy, có $4^k = n^2$ lá, một thuật toán hiệu quả tính được hoặc một giá trị mở $(\mathbf{a}, \mathbf{b})$ của $P$ như trong @eq:zkpf-ipa-statement, hoặc một quan hệ không tầm thường $\mathbf{g}^{\mathbf{e}} \mathbf{h}^{\mathbf{f}} u^{c} = 1$ giữa các phần tử sinh.
:::

::: proof
Tính chất 1 suy ra từ @eq:zkpf-fold-identity, theo từng tầng, và phép kiểm tra cuối cùng là @eq:zkpf-ipa-statement với $n = 1$. Với tính chất 2, mỗi tầng trong $k$ tầng gửi $L$ và $R$. Bên kiểm chứng gập các vectơ có độ dài $n/2, n/4, \ldots, 1$, và việc này tốn $2(n/2 + n/4 + \cdots + 1) \cdot 2 < 4n$ phép lũy thừa.

Với tính chất 3, ta đi lên theo cây, từ các lá tới gốc. Ở một lá, hai số $a, b$ qua được phép kiểm tra, nên chúng mở $P$ của lá đó. Lấy một nút với các phần tử sinh $\mathbf{g}, \mathbf{h}, u$ của nó, phần tử $P$ của nó, các thông điệp $L, R$ của nó, và bốn nút con với các câu thách đấu $x_1, \ldots, x_4$ sao cho các $y_i = x_i^2$ đôi một khác nhau. Giả sử mỗi nút con có một giá trị mở $(\mathbf{a}'_i, \mathbf{b}'_i)$ của $P_i = L^{y_i} P R^{1/y_i}$ đối với các phần tử sinh đã gập. Theo @eq:zkpf-fold, giá trị mở này viết $P_i$ thành một tích các lũy thừa của $\mathbf{g}, \mathbf{h}, u$ với các số mũ
$$ \rho_i = \bigl( x_i^{-1} \mathbf{a}'_i, \; x_i \mathbf{a}'_i, \; x_i \mathbf{b}'_i, \; x_i^{-1} \mathbf{b}'_i, \; \langle \mathbf{a}'_i, \mathbf{b}'_i \rangle \bigr) , $$
một danh sách gồm $2n + 1$ số, theo thứ tự $\mathbf{g}_L, \mathbf{g}_R, \mathbf{h}_L, \mathbf{h}_R, u$. Vì $y_1, y_2, y_3$ đôi một khác nhau và khác $0$, hệ $\sum_{i \le 3} \nu_i = 1$, $\sum_{i \le 3} \nu_i y_i = 0$, $\sum_{i \le 3} \nu_i / y_i = 0$ có nghiệm: sau khi ta nhân cột $i$ với $y_i$, ma trận của hệ trở thành một ma trận Vandermonde theo các $y_i$. Khi đó $\prod_i P_i^{\nu_i} = P$, nên $\pi = \sum_i \nu_i \rho_i$ viết $P$ theo các phần tử sinh. Theo cùng cách đó, ta tìm được các số mũ $\lambda$ cho $L$ và $\mu$ cho $R$.

Bây giờ $P_i = L^{y_i} P R^{1/y_i}$ được viết theo hai cách, bằng $\rho_i$ và bằng $\pi + y_i \lambda + y_i^{-1} \mu$. Nếu hai danh sách khác nhau với một $i \le 4$ nào đó, hiệu của chúng là một quan hệ không tầm thường giữa các phần tử sinh. Trái lại, chúng trùng nhau với cả bốn giá trị của $i$. Viết $\pi = (\mathbf{p}_L, \mathbf{p}_R, \mathbf{s}_L, \mathbf{s}_R, t)$, và viết tương tự cho $\lambda$ và $\mu$. Các phần ứng với $\mathbf{g}_L$ và $\mathbf{g}_R$ cho
$$ x_i^{-1} \mathbf{a}'_i = \mathbf{p}_L + y_i \lambda_{gL} + y_i^{-1} \mu_{gL} , \qquad x_i \mathbf{a}'_i = \mathbf{p}_R + y_i \lambda_{gR} + y_i^{-1} \mu_{gR} . $$
Nhân phương trình thứ nhất với $y_i^2$, phương trình thứ hai với $y_i$, rồi trừ. Ở mỗi thành phần, việc này cho $\lambda_{gL} y^3 + (\mathbf{p}_L - \lambda_{gR}) y^2 + (\mu_{gL} - \mathbf{p}_R) y - \mu_{gR} = 0$ tại bốn giá trị $y = y_i$. Một đa thức có bậc không vượt quá 3 với bốn nghiệm là đa thức không (@prop:idom-roots), nên $\lambda_{gL} = 0$, $\mu_{gL} = \mathbf{p}_R$ và $\mu_{gR} = 0$, và phương trình thứ nhất trở thành $\mathbf{a}'_i = x_i \mathbf{p}_L + x_i^{-1} \mathbf{p}_R$. Theo cùng cách đó, các phần ứng với $\mathbf{h}$ cho $\mathbf{b}'_i = x_i^{-1} \mathbf{s}_L + x_i \mathbf{s}_R$. Phần ứng với $u$ là $\langle \mathbf{a}'_i, \mathbf{b}'_i \rangle = t + y_i \lambda_u + y_i^{-1} \mu_u$. Với các dạng của $\mathbf{a}'_i$ và $\mathbf{b}'_i$, vế trái của đẳng thức này là $\langle \mathbf{p}, \mathbf{s} \rangle + y_i \langle \mathbf{p}_L, \mathbf{s}_R \rangle + y_i^{-1} \langle \mathbf{p}_R, \mathbf{s}_L \rangle$. Sau khi nhân với $y_i$, cả hai vế là các đa thức có bậc không vượt quá 2 theo $y_i$ trùng nhau tại bốn điểm, nên $t = \langle \mathbf{p}, \mathbf{s} \rangle$. Do đó $(\mathbf{p}, \mathbf{s})$ mở $P$.

Một quan hệ giữa các phần tử sinh của một nút cho một quan hệ giữa các phần tử sinh của nút cha của nó: thay $\mathbf{g}' = \mathbf{g}_L^{x^{-1}} \circ \mathbf{g}_R^{x}$ và $\mathbf{h}'$ vào, thì một số mũ $e \ne 0$ của $g'_j$ trở thành các số mũ $x^{-1} e \ne 0$ và $x e$. Vậy một quan hệ tìm được ở bất kỳ đâu cũng trở thành một quan hệ ở gốc. Số phép toán ở mỗi nút là đa thức, và có ít hơn $2 n^2$ nút.
:::

Một quan hệ không tầm thường khó tìm như một lôgarit rời rạc. Với $y = g^\alpha$ cho trước, đặt mỗi phần tử sinh trong $2n + 1$ phần tử sinh bằng $g^{s_j} y^{t_j}$ với các $s_j, t_j$ mới có phân phối đều. Mỗi phần tử sinh có phân phối đều, và khi biết tất cả các phần tử sinh, mỗi $t_j$ vẫn có phân phối đều. Một quan hệ với các số mũ $e_j$, không phải tất cả đều bằng 0, cho $\sum_j e_j s_j + \alpha \sum_j e_j t_j = 0$, và $\sum_j e_j t_j \ne 0$ với xác suất $1 - 1/q$. Khi đó $\alpha = -\sum_j e_j s_j / \sum_j e_j t_j$, như trong chứng minh của @thm:zkpf-pedersen. Nếu một bên chứng minh thuyết phục được bên kiểm chứng với một xác suất không phải là không đáng kể, thì một bộ trích xuất tìm được một cây như ở tính chất 3, trong thời gian kỳ vọng đa thức [@bootle2016]. Vậy lập luận này đúng đắn đối với các bên chứng minh hiệu quả: các bên này phải biết một giá trị mở.

Ở dạng hiện tại, lập luận này không có tính không tiết lộ tri thức. Các số cuối cùng $a$ và $b$, cùng các phần tử $L$ và $R$, nói lên một điều gì đó về $\mathbf{a}$ và $\mathbf{b}$. Bulletproofs thêm các vectơ che ngẫu nhiên để che giấu chúng, và dùng lập luận này để chứng minh rằng một số đã được cam kết nằm trong một khoảng, với $2 \log_2 n + O(1)$ phần tử nhóm [@bunz2018] (@exr:zkpf-bulletproofs).

::: example ex:zkpf-ipa (Lập luận cho độ dài 8)
Trong nhóm mẫu với $q = 1019$, lấy $\mathbf{g}$ là các bình phương modulo 2039 của các số nguyên tố $2, 3, \ldots, 19$, lấy $\mathbf{h}$ là các bình phương của $23, \ldots, 53$, và $u = 59^2 \bmod 2039 = 1442$. Đặt $\mathbf{a} = (1, 2, \ldots, 8)$ và $\mathbf{b} = (8, 7, \ldots, 1)$, với $\langle \mathbf{a}, \mathbf{b} \rangle = 120$. Một lần chạy đoạn mã cho $P = 988$. Ba tầng gửi $(L, R) = (575, 1022)$, $(1863, 745)$ và $(81, 1435)$, và các câu thách đấu băm là $x = 516, 467, 91$. Sau tầng thứ nhất, $\mathbf{a}' = (360, 641, 922, 184)$; chẳng hạn $1 \cdot 516 + 5 \cdot 516^{-1} \equiv 360$, vì $516^{-1} \equiv 784 \pmod{1019}$. Các giá trị cuối là $a = b = 753$, và phép kiểm tra $P = g^{753} h^{753} u^{753^2}$ đúng với $g$ và $h$ đã gập. Chứng minh có 6 phần tử nhóm và 2 số, so với 16 số cho $\mathbf{a}$ và $\mathbf{b}$. Với $n = 2^{20}$, chứng minh sẽ có 40 phần tử nhóm và 2 số. @fig:zkpf-folding cho thấy phép gập của $\mathbf{a}$.
:::

::: figure fig:zkpf-folding {fig=c9-zkpf-folding width=0.95}
Vectơ $\mathbf{a}$ của @ex:zkpf-ipa được gập từ độ dài 8 xuống độ dài 1. Mỗi hàng đến từ hàng trên nó theo công thức $x \mathbf{a}_L + x^{-1} \mathbf{a}_R$, trong đó $\mathbf{a}_L$ là nửa bên trái được tô bóng. Ở mỗi tầng, bên chứng minh trước hết gửi $L$ và $R$, được ghi ở bên phải, rồi nhận câu thách đấu $x$. Ở đây $\mathbf{b}$ là $\mathbf{a}$ viết theo thứ tự ngược lại trong mọi hàng, nên nó kết thúc ở cùng số 753.
:::

::: check chk:zkpf-short
1. Một đa thức khác $0$ có bậc 10 theo ba biến được tính giá trị tại một điểm có phân phối đều của $\mathbb{F}_{101}^3$. Hãy tìm một cận trên cho xác suất để giá trị này bằng 0.
2. Vì sao bên chứng minh phải gửi $L$ và $R$ trước khi nhận $x$? Bên chứng minh có thể làm gì nếu biết trước $x$?
3. Lập luận gửi bao nhiêu phần tử nhóm với $n = 1024$, và chứng minh trực tiếp sẽ gửi bao nhiêu số?
:::
