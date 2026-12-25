---
title: "Tính bất định trên các nhóm hữu hạn"
source: content/N8-fourier-analysis/11-uncertainty/06-uncp-finite.md
source_hash: "a2fe1280"
translator: agent
reviewed_by: ""
---

Trên một nhóm hữu hạn cỡ tự nhiên của một hàm là số các điểm mà tại đó nó khác $0$. Với $f : \mathbb{Z}/N\mathbb{Z} \to \mathbb{C}$ cho $\operatorname{supp} f = \{ j : f(j) \ne 0 \}$. Ta dùng phép biến đổi của @def:fagr-fourier,
$$ \hat f(k) = \frac1N \sum_{j=0}^{N-1} f(j) \, e^{-2\pi i jk/N} , \qquad f(j) = \sum_{k=0}^{N-1} \hat f(k) \, e^{2\pi i jk/N} . $$ {#eq:uncp-dft}
Một thừa số không đổi trước phép biến đổi không thay đổi giá của nó, nên các kết quả của mục này đúng với mỗi cách chuẩn hóa.

::: theorem thm:uncp-donoho-stark (Bất đẳng thức Donoho-Stark) {lean="none: Mathlib has no Donoho-Stark inequality"}
Cho $f : \mathbb{Z}/N\mathbb{Z} \to \mathbb{C}$ với $f \ne 0$. Khi đó
$$ |\operatorname{supp} f| \cdot |\operatorname{supp} \hat f| \ge N . $$ {#eq:uncp-donoho-stark}
:::

::: proof
Theo bất đẳng thức tam giác trong @eq:uncp-dft,
$$ \max |f| \le |\operatorname{supp} \hat f| \, \max |\hat f| , \qquad \max |\hat f| \le \frac1N |\operatorname{supp} f| \, \max |f| . $$
Thay cận thứ hai vào cận thứ nhất và chia cho $\max |f| > 0$.
:::

::: proposition prop:uncp-subgroups (Các nhóm con cho dấu bằng) {lean="none: a computation of supports on a cyclic group; Mathlib has no supports of transforms on finite groups"}
Cho $d$ là một ước của $N$, cho $H = \{0, d, 2d, \dots, N - d\}$, và cho $a, m \in \mathbb{Z}/N\mathbb{Z}$. Hàm $f(j) = e^{2\pi i jm/N} \, \mathbf{1}_H(j - a)$ có $|\operatorname{supp} f| = \frac Nd$ và $|\operatorname{supp} \hat f| = d$.
:::

::: proof
Với $a = m = 0$, $\hat f(k) = \frac1N \sum_{l=0}^{N/d - 1} e^{-2\pi i lk/(N/d)}$. Tổng cấp số nhân này bằng $\frac Nd$ nếu $\frac Nd$ chia hết $k$, và bằng $0$ trong trường hợp còn lại. Vậy $\hat f$ bằng $\frac1d$ trên $d$ bội của $\frac Nd$. Một phép tịnh tiến của $f$ nhân $\hat f$ với một hàm có môđun $1$, và thừa số $e^{2\pi i jm/N}$ tịnh tiến $\hat f$ một lượng $m$. Cả hai không thay đổi cỡ của một giá.
:::

@fig:uncp-finite cho thấy ba hàm trên $\mathbb{Z}/12\mathbb{Z}$. Với nhóm con $\{0, 3, 6, 9\}$ tích là $4 \cdot 3 = 12$. Với $\{0, 1\}$ nó là $2 \cdot 11 = 22$, vì $1 + e^{-2\pi i k/12} = 0$ chỉ với $k = 6$. Với $\{0, 1, 2\}$ nó là $3 \cdot 10 = 30$, với các không điểm $k = 4$ và $k = 8$.

::: figure fig:uncp-finite {fig=n8-uncp-finite width=0.95}
Giá của $f$ (hàng trên) và của $\hat f$ (hàng dưới) trên $\mathbb{Z}/12\mathbb{Z}$, với các hàm chỉ thị của $\{0, 3, 6, 9\}$, $\{0, 1\}$ và $\{0, 1, 2\}$. Các chấm đặc là các điểm của giá. Các tích là $12$, $22$ và $30$.
:::

Nếu $N = p$ nguyên tố, các nhóm con duy nhất là $\{0\}$ và cả nhóm, và một điều mạnh hơn đúng. Tao chứng minh năm 2005 rằng mọi $f \ne 0$ trên $\mathbb{Z}/p\mathbb{Z}$ thỏa mãn $|\operatorname{supp} f| + |\operatorname{supp} \hat f| \ge p + 1$ [@tao2005]. Chứng minh dùng một định lý của Chebotarev về các định thức con của ma trận $(e^{2\pi i jk/p})$, và ta không trình bày nó. Với $N$ hợp số khẳng định sai: trên $\mathbb{Z}/12\mathbb{Z}$ nhóm con ở trên có $4 + 3 = 7 < 13$.

## Khôi phục một tín hiệu thưa

Giả sử ta biết $\hat f$ trừ tại $m$ tần số bị mất, và $f$ có nhiều nhất $n$ giá trị khác không, tại các vị trí chưa biết. Nếu $2nm < N$, thì $f$ được xác định. Cho $f_1$ và $f_2$ cùng phù hợp, và cho $u = f_1 - f_2$. Khi đó $|\operatorname{supp} u| \le 2n$ và $|\operatorname{supp} \hat u| \le m$. Vậy $u \ne 0$ sẽ cho $2nm \ge N$. Donoho và Stark dùng điều này để giải thích vì sao một tín hiệu có ít đỉnh nhọn có thể được khôi phục từ dữ liệu không đầy đủ [@donohostark1989]. Lập luận chứng tỏ rằng $f$ là duy nhất, nhưng nó không cho một cách nhanh để tìm nó.

::: algorithm alg:uncp-supports (Giá trên $\mathbb{Z}/N\mathbb{Z}$)
1. đầu vào: các giá trị $f(0), \dots, f(N - 1)$ và một dung sai $\tau > 0$
2. tính $\hat f(k)$ với $k = 0, \dots, N - 1$ theo @eq:uncp-dft
3. trả về các tập $\{ j : |f(j)| > \tau \}$ và $\{ k : |\hat f(k)| > \tau \}$
:::

```go file=examples/N8/uncertainty/uncertainty.go region=supports
n := len(f)
for k := range f {
    var c complex128
    for j, y := range f {
        c += y * cmplx.Exp(complex(0, -2*math.Pi*float64(j*k%n)/float64(n)))
    }
    if cmplx.Abs(f[k]) > tau {
        s = append(s, k)
    }
    if cmplx.Abs(c)/float64(n) > tau {
        t = append(t, k)
    }
}
return s, t
```

Các sai số làm tròn biến một số $0$ thành một số nhỏ khác không, nên cần có dung sai. Với $\tau = 10^{-9}$ chương trình tìm ra các giá của @fig:uncp-finite. Với $N = 7$ nó duyệt qua cả $2^7 - 1$ hàm chỉ thị của các tập khác rỗng. Tổng nhỏ nhất của hai cỡ là $8 = p + 1$.

::: check chk:uncp-finite
1. Những $f$ nào trên $\mathbb{Z}/N\mathbb{Z}$ có $|\operatorname{supp} f| = 1$? $\operatorname{supp} \hat f$ là gì?
2. Một hàm trên $\mathbb{Z}/12\mathbb{Z}$ có thể có các giá với các cỡ $3$ và $3$ không?
3. Một tín hiệu có độ dài $1000$ có nhiều nhất $10$ giá trị khác không. Có thể mất bao nhiêu tần số?
:::
