---
title: "Thêm hai tích"
source: content/A20-kac-moody-algebras/08-macdonald-identities/07-macd-more.md
source_hash: "f03b7edd"
translator: agent
reviewed_by: ""
---

Cùng phương pháp dùng được cho mọi ma trận afin. Ma trận xoắn $A_2^{(2)}$ cho một tích có năm nhân tử, và sự chuyên biệt hóa chính ở mức $3$ cho các tích của Rogers và Ramanujan.

## Tích năm

::: proposition prop:macd-quintuple (Tích năm) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}
Trong $\mathbb{Z}[z, z^{-1}][\![q]\!]$,
$$ \begin{aligned} &\prod_{n \ge 1} (1 - q^n)(1 - zq^{n-1})(1 - z^{-1}q^n)(1 - z^2q^{2n-1})(1 - z^{-2}q^{2n-1}) \\ &\qquad = \sum_{k \in \mathbb{Z}} q^{k(3k-1)/2} \big( z^{3k} - z^{1-3k} \big) . \end{aligned} $$ {#eq:macd-quintuple}
:::

Đây là một dạng của **đồng nhất thức tích năm** (quintuple product identity). Số hạng ứng với $k = 0$ ở vế phải là $1 - z$, nhân tử ứng với $n = 1$ của họ thứ hai ở vế trái. Ta chứng minh nó như là đồng nhất thức mẫu thức của $A_2^{(2)}$, theo bốn bước của @thm:macd-triple.

Lấy $A = (2, -4; -1, 2)$ kiểu $A_2^{(2)}$, theo cách đánh số của Kac, với các chỉ số $0, 1$. Ma trận này là afin, nên nó đối xứng hóa được (@thm:gcmx-form). Viết $(x, y) = x\alpha_0 + y\alpha_1$. Nghiệm ảo cơ sở là $\delta = 2\alpha_0 + \alpha_1 = (2, 1)$. Theo @prop:afla-a22, các nghiệm dương là
$$ \alpha_0 + n\delta \ (n \ge 0), \quad -\alpha_0 + n\delta \ (n \ge 1), \quad \pm 2\alpha_0 + n\delta \ (n \ge 1 \text{ lẻ}), \quad n\delta \ (n \ge 1) , $$ {#eq:macd-a22-roots}
tất cả đều có bội $1$. @fig:macd-quintuple vẽ chúng trong các tọa độ $(m, n)$ của $m\alpha_0 + n\delta$. Mỗi cột trong năm cột là một họ nhân tử.

::: figure fig:macd-quintuple {fig=a20-macd-quintuple width=0.8}
Các nghiệm dương $m\alpha_0 + n\delta$ của $A_2^{(2)}$ với $n \le 7$, tại các điểm $(m, n)$. Các nghiệm của các cột $m = \pm 1$ có bình phương độ dài $1$, các nghiệm của các cột $m = \pm 2$ có bình phương độ dài $4$, và cột $m = 0$ chứa các nghiệm ảo $n\delta$. Dưới mỗi cột là họ nhân tử của cột đó ở vế trái của @eq:macd-quintuple. Hai nghiệm đơn $\alpha_0 = (1, 0)$ và $\alpha_1 = (-2, 1)$ được vẽ lớn hơn.
:::

Cho $u = e^{-\alpha_0}$ và $v = e^{-\alpha_1}$, nên các tổng hình thức của @sec:wkch-opening là các chuỗi của $\mathbb{Z}[\![u, v]\!]$, như trong @sec:macd-triple. Đặt
$$ z^m q^b = e^{-(m\alpha_0 + b\delta)} = u^{m + 2b} v^b . $$
Đây là một đơn thức của $\mathbb{Z}[\![u, v]\!]$ mỗi khi $m + 2b \ge 0$ và $b \ge 0$. Điều này đúng với mọi nhân tử và mọi số hạng của @eq:macd-quintuple: chẳng hạn $z^{1-3k}q^{k(3k-1)/2} = u^{(3k - 1)(k - 1)} v^{k(3k-1)/2}$.

Kế hoạch của chứng minh gồm bốn dòng.

1. Đồng nhất thức mẫu thức là @eq:macd-quintuple với một tổng trên $W$ ở vế phải.
2. Một bước từ $w$ đến $r_iw$ dời $\rho - w\rho = m\alpha_0 + b\delta$ bởi một ánh xạ afin của $m$.
3. Các điểm $\rho - w\rho$ là các điểm $m\alpha_0 + \frac{m(m-1)}{6}\delta$ với $m \equiv 0, 1 \pmod 3$, và dấu là $+$ khi và chỉ khi $m \equiv 0$.
4. Các phần tử khác nhau của $W$ cho các điểm khác nhau, và đồng nhất thức chuyển sang $\mathbb{Z}[z, z^{-1}][\![q]\!]$.

::: proof
*Bước 1.* Các nghiệm @eq:macd-a22-roots cho năm họ nhân tử $1 - e^{-\gamma}$. Theo @thm:wkch-denominator, trong $\mathbb{Z}[\![u, v]\!]$ vế trái của @eq:macd-quintuple là
$$ \sum_{w \in W} \varepsilon(w)\, e^{-(\rho - w\rho)} , \qquad \varepsilon(w) = (-1)^{\ell(w)} \text{ (@lem:wkch-sign)} . $$
*Bước 2.* Như trong Bước 2 của @thm:macd-triple, $\rho - r_iw\rho = \alpha_i + r_i(\rho - w\rho)$. Theo chứng minh của @prop:rirt-affine-real, $r_0(x, y) = (4y - x, y)$ và $r_1(x, y) = (x, x - y)$. Cho $\rho - w\rho = m\alpha_0 + b\delta = (m + 2b, b)$. Khi đó
$$ \rho - r_0w\rho = (1 - m + 2b,\ b), \qquad \rho - r_1w\rho = (m + 2b,\ 1 + m + b) . $$
Viết dưới dạng $m'\alpha_0 + b'\delta$, đây là $m' = 1 - m$, $b' = b$, và $m' = -m - 2$, $b' = b + m + 1$.

*Bước 3.* Cho $S$ là tập các số nguyên $m \equiv 0, 1 \pmod 3$. Với $m \in S$, số $b(m) = m(m - 1)/6$ là một số nguyên. Đặt $\sigma_0(m) = 1 - m$ và $\sigma_1(m) = -m - 2$. Cả hai ánh xạ gửi $S$ vào $S$ và đổi chỗ hai lớp của $0$ và $1$. Một phép tính ngắn cho
$$ b(\sigma_0(m)) = b(m), \qquad b(\sigma_1(m)) = \frac{(m + 2)(m + 3)}{6} = b(m) + m + 1 . $$
Điểm $\rho - 1\rho = 0$ có $m = 0$. Bằng quy nạp theo độ dài của một tích các phần tử sinh, $\rho - w\rho = m(w)\alpha_0 + b(m(w))\delta$ với một $m(w) \in S$, và $m(r_iw) = \sigma_i(m(w))$. Mỗi bước đổi lớp của $m$ và đổi dấu của $\varepsilon$, nên $\varepsilon(w) = 1$ khi và chỉ khi $m(w) \equiv 0 \pmod 3$. Mọi $m \in S$ đều xuất hiện, vì $\sigma_0\sigma_1(m) = m + 3$, $\sigma_1\sigma_0(m) = m - 3$, $m(1) = 0$ và $m(r_0) = 1$.

*Bước 4.* Nếu $m(w) = m(w')$ thì $w\rho = w'\rho$. Lập luận của Bước 4 trong chứng minh của @thm:macd-triple chỉ dùng @eq:ivbf-rho và @lem:rirt-chamber, và hai kết quả này đúng với mọi ma trận đối xứng hóa được. Vậy ở đây lập luận đó cũng cho $w = w'$. Do đó $w \mapsto m(w)$ là một song ánh từ $W$ lên $S$. Các giá trị $m = 3k$ và $m = 1 - 3k$ với $k \in \mathbb{Z}$ chạy qua $S$ đúng một lần. Cả hai có $b(m) = k(3k - 1)/2$, giá trị thứ nhất với dấu $+$ và giá trị thứ hai với dấu $-$. Đây là vế phải của @eq:macd-quintuple.

*Vành.* Ánh xạ $u^xv^y \mapsto z^{x-2y}q^y$ là đơn ánh trên các đơn thức và có tính nhân. Vậy mỗi hệ số của một chuỗi theo $u$ và $v$ trở thành một hệ số theo $z$ và $q$, và các chuỗi bằng nhau vẫn bằng nhau. Nhân tử duy nhất có bậc theo $q$ bằng $0$ là $1 - z$. Modulo các số hạng có bậc theo $q$ lớn hơn $N$, tích là tích hữu hạn của các nhân tử có bậc theo $q$ không quá $N$, và đây là một đa thức theo $q$, $z$ và $z^{-1}$. Ở vế phải, chỉ có hữu hạn $k$ có $k(3k - 1)/2 \le N$. Vậy cả hai vế nằm trong $\mathbb{Z}[z, z^{-1}][\![q]\!]$, và chúng bằng nhau ở đó.
:::

Các số mũ $k(3k - 1)/2$ là các số ngũ giác của @cor:macd-euler. Với $k = 0, 1, -1$, các số hạng là $1 - z$, rồi $q(z^3 - z^{-2})$, rồi $q^2(z^{-3} - z^4)$. Hàm `QuintupleProduct` nhân các nhân tử, và hàm `QuintupleSum` cộng các số hạng.

```go file=examples/A20/macdonald/macdonald.go region=quintuple
// QuintupleProduct returns Π_{n>=1} (1-q^n)(1-z q^{n-1})(1-z^{-1} q^n)(1-z^2 q^{2n-1})(1-z^{-2} q^{2n-1}) up to
// q^N. At q^k only the powers z^m with -2k <= m <= 2k+1 occur.
func QuintupleProduct(n int) *Laurent {
    l := newLaurent(n, 2*n+2)
    l.addAt(0, 0, 1)
    for k := 1; k <= n+1; k++ {
        l.mulBinom(0, k)
        l.mulBinom(1, k-1)
        l.mulBinom(-1, k)
        l.mulBinom(2, 2*k-1)
        l.mulBinom(-2, 2*k-1)
    }
    return l
}

// QuintupleSum returns Σ_{k in Z} q^{k(3k-1)/2} (z^{3k} - z^{1-3k}) up to q^N.
func QuintupleSum(n int) *Laurent {
    l := newLaurent(n, 2*n+2)
    for k := -n; k <= n; k++ {
        if e := k * (3*k - 1) / 2; e <= n {
            l.addAt(e, 3*k, 1)
            l.addAt(e, 1-3*k, -1)
        }
    }
    return l
}

```

Phép kiểm thử `TestQuintuple` kiểm tra @eq:macd-quintuple đến $q^{60}$. Nó cũng liệt kê các điểm $\rho - w\rho$ có chiều cao không quá $60$ bằng các phép phản xạ, với chương trình của Chương 7, và kiểm tra Bước 3 với mỗi điểm đó.

## Các tích của Rogers và Ramanujan

Trong phần này $A = (2, -2; -2, 2)$ và $\mathfrak{g}(A) = \widehat{\mathfrak{sl}}_2$, và $q$ là biến của sự chuyên biệt hóa chính $F$ của @sec:wkch-principal, với $e^{-\alpha_0} = e^{-\alpha_1} = q$. Vậy ở đây $e^{-\delta}$ trở thành $q^2$. Các đối nhãn là $1, 1$, nên mức của $m_0\Lambda_0 + m_1\Lambda_1$ là $m_0 + m_1$. Ở mức $1$, @eq:wkch-odd-parts cho $F_{\Lambda_0} = F_{\Lambda_1} = \prod_{n \ge 1} (1 - q^{2n-1})^{-1}$.

Ở mức $3$ có bốn trọng, $3\Lambda_0$, $2\Lambda_0 + \Lambda_1$, $\Lambda_0 + 2\Lambda_1$ và $3\Lambda_1$. Tính đối xứng của sơ đồ đổi chỗ hai chỉ số $0$ và $1$, nên chỉ cần xét hai trọng đầu.

::: proposition prop:macd-level-three (Mức ba) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}
Với $\widehat{\mathfrak{sl}}_2$,
$$ \begin{aligned} \frac{F_{2\Lambda_0 + \Lambda_1}(q)}{F_{\Lambda_0}(q)} &= \prod_{n \ge 1} \frac{1}{(1 - q^{5n-4})(1 - q^{5n-1})} , \\ \frac{F_{3\Lambda_0}(q)}{F_{\Lambda_0}(q)} &= \prod_{n \ge 1} \frac{1}{(1 - q^{5n-3})(1 - q^{5n-2})} . \end{aligned} $$ {#eq:macd-level-three}
:::

Vậy $2\Lambda_0 + \Lambda_1$ cho các phần $\equiv \pm 1 \pmod 5$, với các số dư $1$ và $4$. Trọng $3\Lambda_0$ cho các phần $\equiv \pm 2 \pmod 5$, với các số dư $2$ và $3$. @fig:macd-rogers vẽ hai tập số dư này.

::: proof
Ta dùng @prop:wkch-principal. Ma trận đối xứng, nên $A^T = A$, và các nghiệm dương $\gamma$ của $A^T$ là $(n, n - 1)$, $(n - 1, n)$ và $(n, n)$ với $n \ge 1$, đọc là $a\alpha_0^\vee + b\alpha_1^\vee$, tất cả đều có bội $1$.

*Trọng $3\Lambda_0$.* Trọng $3\Lambda_0 + \rho$ có các giá trị $4$ và $1$ tại $\alpha_0^\vee$ và $\alpha_1^\vee$. Vậy các số mũ $\langle 3\Lambda_0 + \rho, \gamma \rangle$ của tử số là
$$ 4n + (n - 1) = 5n - 1, \qquad 4(n - 1) + n = 5n - 4, \qquad 5n \qquad (n \ge 1) . $$
Đây là các số nguyên $k \ge 1$ với $k \equiv 0, 1, 4 \pmod 5$, mỗi số đúng một lần. Mẫu số là mẫu số ứng với $\Lambda_0$ trong @sec:wkch-principal, cụ thể là $\prod_{k \ge 1} (1 - q^k) \prod_{n \ge 1} (1 - q^{2n-1})$. Vậy
$$ F_{3\Lambda_0}(q) = \frac{\prod_{k \equiv 0, 1, 4} (1 - q^k)}{\prod_{k \ge 1} (1 - q^k)} \cdot F_{\Lambda_0}(q) = \prod_{k \equiv 2, 3} \frac{1}{1 - q^k} \cdot F_{\Lambda_0}(q) , $$
trong đó $k$ chạy trên các số nguyên $k \ge 1$ thuộc các lớp đã cho modulo $5$. Chia cho $F_{\Lambda_0}$.

*Trọng $2\Lambda_0 + \Lambda_1$.* Ở đây các giá trị là $3$ và $2$, và cùng cách đếm cho các số mũ $5n - 2$, $5n - 3$ và $5n$. Đây là @exr:wkch-principal-level-three, bài tập đã được giải trong Chương 7. Công thức của bài tập đó, chia cho @eq:wkch-odd-parts, là đồng nhất thức thứ nhất.
:::

::: figure fig:macd-rogers {fig=a20-macd-rogers width=0.8}
Các số nguyên từ $1$ đến $35$ xếp thành các hàng năm số, sao cho mỗi cột là một lớp modulo $5$. Các điểm tô đặc, trong các cột của các số dư $1$ và $4$, là các phần của tích thứ nhất của @eq:macd-level-three, từ $2\Lambda_0 + \Lambda_1$. Các điểm rỗng, trong các cột của các số dư $2$ và $3$, là các phần của tích thứ hai, từ $3\Lambda_0$. Các điểm nhỏ, trong cột cuối, là các bội của $5$, không thuộc tích nào.
:::

Gọi hai tích là $G(q)$ và $H(q)$. Hệ số của $q^k$ trong mỗi tích là số các phân hoạch của $k$ thành các phần thuộc hai lớp modulo $5$ của tích đó. Bảng liệt kê các hệ số của $q^k$ với $k \le 9$.

| $k$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $G$ | $1$ | $1$ | $1$ | $1$ | $2$ | $2$ | $3$ | $3$ | $4$ | $5$ |
| $H$ | $1$ | $0$ | $1$ | $1$ | $1$ | $1$ | $2$ | $2$ | $3$ | $3$ |

Chẳng hạn, hệ số $5$ của $q^9$ trong $G$ đếm các phân hoạch $9$, $6 + 1 + 1 + 1$, $4 + 4 + 1$, $4 + 1 + \dots + 1$ và $1 + \dots + 1$.

Đây là các vế tích của các đẳng thức Rogers-Ramanujan. Theo dạng của Lepowsky và Wilson [@lepowskywilson1984, Corollary 10.5, p. 284], các đẳng thức đó là
$$ G(q) = \sum_{n \ge 0} \frac{q^{n^2}}{(1 - q)(1 - q^2) \cdots (1 - q^n)} , \qquad H(q) = \sum_{n \ge 0} \frac{q^{n(n + 1)}}{(1 - q)(1 - q^2) \cdots (1 - q^n)} . $$ {#eq:macd-rogers-ramanujan}
Chương này không chứng minh các vế tổng. Lepowsky và Wilson chứng minh chúng bằng chính các môđun ở mức $3$: đẳng thức thứ nhất với $L(2\Lambda_0 + \Lambda_1)$, đẳng thức thứ hai với $L(3\Lambda_0)$ [@lepowskywilson1984, p. 284]. Nói bằng lời, đẳng thức thứ nhất so sánh hai loại phân hoạch của một số $j$. Số các phân hoạch thành các phần $\equiv \pm 1 \pmod 5$ bằng số các phân hoạch có các phần hơn kém nhau ít nhất $2$ [@lepowskywilson1984, p. 200].

Dù vậy, ta vẫn có thể so sánh một bậc bằng tay. Với hệ số của $q^9$ ở vế phải của @eq:macd-rogers-ramanujan, số hạng ứng với $n$ đóng góp số các phân hoạch của $9 - n^2$, hoặc của $9 - n^2 - n$, thành các phần không quá $n$. Với $G$, các số hạng $n = 1, 2, 3$ cho $1 + 3 + 1 = 5$. Với $H$, các số hạng $n = 1, 2$ cho $1 + 2 = 3$. Cả hai khớp với bảng.

Phép kiểm thử `TestLevelThree` tính các đặc trưng của $L(2\Lambda_0 + \Lambda_1)$ và $L(3\Lambda_0)$ đến $q^{30}$ với chương trình của Chương 7. Nó chuyên biệt hóa chúng, chia cho $F_{\Lambda_0}$ và so sánh với các tích. Nó cũng kiểm tra bảng, và kiểm tra các vế tổng của @eq:macd-rogers-ramanujan với các tích đến $q^{60}$.

::: check chk:macd-more

1. Tìm hệ số của $q^3$ ở cả hai vế của @eq:macd-quintuple, như một đa thức Laurent theo $z$.
2. Trọng nào ở mức $3$ cho các phần $7$ và $8$? Tìm hệ số của $q^8$ trong $H$ bằng cách liệt kê các phân hoạch.
:::
