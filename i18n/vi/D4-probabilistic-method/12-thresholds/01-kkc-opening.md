---
title: "Một tính chất xuất hiện ở đâu"
source: content/D4-probabilistic-method/12-thresholds/01-kkc-opening.md
source_hash: "c880cea1"
translator: agent
reviewed_by: ""
---

Chương 4 đã tìm ngưỡng của một số tính chất đồ thị: một tam giác xuất hiện gần $p = 1/n$, tính liên thông xuất hiện gần $p = \ln n / n$. Mỗi chứng minh dùng cấu trúc riêng của tính chất đang xét. Chương này đặt một câu hỏi tổng quát. Cho một tính chất tăng, ngưỡng của nó có thể cách xa đến đâu so với cận đơn giản nhất mà kỳ vọng của các số đếm cho ta? Câu trả lời, tìm ra năm 2022, là nhiều nhất một thừa số lôgarit, cho mọi tính chất tăng cùng một lúc.

## Các họ tăng của một tập hữu hạn

Cho $X$ là một tập hữu hạn có $N \ge 1$ điểm, và cho $0 \le p \le 1$. Gọi $X_p$ là tập con ngẫu nhiên của $X$ chứa mỗi điểm với xác suất $p$, một cách độc lập. Luật của nó là độ đo tích $\mu_p$ của Chương 8 (@eq:corr-product) với mọi $p_i = p$: một tập $S \subseteq X$ có $\mu_p(S) = p^{|S|} (1 - p)^{N - |S|}$. Với một họ $\mathcal{F}$ các tập con của $X$, ta viết $\mu_p(\mathcal{F}) = \mathbb{P}(X_p \in \mathcal{F})$.

Trong chương này, họ đang xét là một họ tăng, tức là một tập trên (@def:corr-up-set): một tập chứa một phần tử của $\mathcal{F}$ thì cũng là một phần tử của họ. Họ tăng là *không tầm thường* khi nó khác rỗng và không chứa tập rỗng. Vì một họ tăng chứa $\emptyset$ thì chứa mọi tập, một họ tăng không tầm thường không rỗng và không bằng toàn bộ $\mathcal{P}(X)$. Các *phần tử tối tiểu* của nó là các phần tử không chứa phần tử nào khác của họ. Mỗi phần tử chứa một phần tử tối tiểu, nên họ tăng là họ các tập chứa một phần tử tối tiểu. Ta viết $\mathcal{H}$ cho họ các phần tử tối tiểu, và viết
$$ \ell(\mathcal{F}) = \max \{ |S| : S \in \mathcal{H} \} $$ {#eq:kkc-ell}
cho kích thước lớn nhất của một phần tử tối tiểu. Một họ tăng không tầm thường có $\ell(\mathcal{F}) \ge 1$.

Một tính chất đồ thị là một họ tăng thuộc loại này. Lấy $X$ là tập $\binom{n}{2}$ cặp của $[n]$, để $X_p$ là tập cạnh của $G(n, p)$ (@def:gnp-model). Với $n$ chẵn, các đồ thị có một cặp ghép hoàn hảo tạo thành một họ tăng. Các phần tử tối tiểu của nó là $(n - 1)(n - 3) \cdots 1$ cặp ghép hoàn hảo của $K_n$, mỗi cặp ghép có $n/2$ cạnh, nên $\ell = n/2$. Với chu trình Hamilton, các phần tử tối tiểu là $(n-1)!/2$ chu trình và $\ell = n$. Câu hỏi ở phần mở đầu sống trên tập $X$ gồm $\binom{n}{3}$ bộ ba của $[n]$, với $\ell = n/3$.

## Xác suất tới hạn

Xác suất $\mu_p(\mathcal{F})$ là một đa thức theo $p$. Nếu $a_k$ là số phần tử có kích thước $k$ thì
$$ \mu_p(\mathcal{F}) = \sum_{k=0}^{N} a_k \, p^k (1 - p)^{N - k} . $$ {#eq:kkc-mu-poly}
Với một họ tăng không tầm thường, đa thức này bằng $0$ tại $p = 0$ và bằng $1$ tại $p = 1$. Nó cũng tăng ngặt. Chứng minh là phép ghép cặp của @prop:gnp-monotone-coupling. Gán cho mỗi điểm $x$ một số đều $U_x$ trong $[0, 1]$, một cách độc lập, và đặt $X_p = \{ x : U_x \le p \}$. Với $p < p'$ ta có $X_p \subseteq X_{p'}$, nên $X_p \in \mathcal{F}$ kéo theo $X_{p'} \in \mathcal{F}$. Hơn nữa, cố định một phần tử tối tiểu $S$. Với xác suất dương, mọi $U_x$ đều lớn hơn $p$ và các $U_x$ với $x \in S$ đều không vượt quá $p'$. Khi đó $X_p = \emptyset$ không thuộc $\mathcal{F}$ nhưng $X_{p'} \supseteq S$ thì thuộc, và do đó $\mu_p(\mathcal{F}) < \mu_{p'}(\mathcal{F})$. Một hàm liên tục, tăng ngặt từ $0$ đến $1$ nhận giá trị $1/2$ đúng một lần.

::: definition def:kkc-critical (Xác suất tới hạn)
Cho $\mathcal{F}$ là một họ tăng không tầm thường gồm các tập con của một tập hữu hạn $X$. **Xác suất tới hạn** $p_c(\mathcal{F})$ là số $p \in (0, 1)$ duy nhất có $\mu_p(\mathcal{F}) = 1/2$.
:::

::: lean def:kkc-critical
:::

Giá trị $1/2$ là một quy ước. Định lý Bollobás và Thomason (@thm:gnp-bollobas-thomason) đúng cho mọi họ tăng, với cùng chứng minh: $\mu_p(\mathcal{F}) \le (\ln 2)/k$ khi $p \le p_c/\omega$, và $\mu_p(\mathcal{F}) \ge 1 - 2^{-k}$ khi $\omega p_c \le p \le 1$, trong đó $k = \lfloor \omega \rfloor$. Vậy với một dãy các họ tăng không tầm thường, chẳng hạn một tính chất đồ thị tăng cho mỗi $n$, xác suất tới hạn là một hàm ngưỡng theo nghĩa của @def:gnp-threshold. Tìm chỗ một tính chất xuất hiện, sai khác một thừa số hằng, chính là ước lượng $p_c$ sai khác một thừa số hằng.

::: example ex:kkc-three-families (Ba họ tăng nhỏ)
Cho $\mathcal{F}_1$ là họ các tập con của $\{1, 2, 3, 4\}$ chứa $\{1, 2\}$, và $\mathcal{F}_2$ là họ các tập con giao với $\{1, 2, 3\}$. Cho $\mathcal{F}_3$ là họ các tập cạnh của $K_4$ chứa một cặp ghép hoàn hảo. Ba cặp ghép hoàn hảo của $K_4$ rời nhau khi xem là các tập cạnh, nên các biến cố “cặp ghép có mặt” độc lập. Khi đó
$$ \mu_p(\mathcal{F}_1) = p^2 , \qquad \mu_p(\mathcal{F}_2) = 1 - (1 - p)^3 , \qquad \mu_p(\mathcal{F}_3) = 1 - (1 - p^2)^3 . $$
Giải $\mu_p = 1/2$ ta được $p_c(\mathcal{F}_1) = 1/\sqrt{2} \approx 0.7071$, $p_c(\mathcal{F}_2) = 1 - 2^{-1/3} \approx 0.2063$ và $p_c(\mathcal{F}_3) = \sqrt{1 - 2^{-1/3}} \approx 0.4542$. Ở đây $\ell(\mathcal{F}_1) = 2$, $\ell(\mathcal{F}_2) = 1$ và $\ell(\mathcal{F}_3) = 2$. @fig:kkc-mu-p vẽ ba đường cong này.
:::

::: figure fig:kkc-mu-p {fig=d4-kkc-mu-p width=1}
Xác suất $\mu_p(\mathcal{F})$ theo $p$ cho ba họ tăng của @ex:kkc-three-families. Mỗi chấm đánh dấu xác suất tới hạn, nơi đường cong cắt mức $1/2$: $0.2063$ cho $\mathcal{F}_2$, $0.4542$ cho $\mathcal{F}_3$ và $0.7071$ cho $\mathcal{F}_1$.
:::

## Tính $\mu_p$ và $p_c$

Với một tập nền nhỏ, một chương trình có thể tìm đa thức @eq:kkc-mu-poly một cách chính xác. Nó lưu họ tăng thành một mảng $2^N$ bit, đánh chỉ số bởi các tập con của $X = \{0, \dots, N - 1\}$ viết thành các số nhị phân.

::: algorithm alg:kkc-mu-p (Đa thức $\mu_p(\mathcal{F})$ từ các phần tử tối tiểu)
1. đánh dấu các phần tử tối tiểu trong một mảng `up` gồm $2^N$ bit
2. với mỗi điểm $i = 0, \dots, N - 1$ và mỗi tập $S$ chứa $i$: nếu $S \setminus \{i\}$ đã được đánh dấu thì đánh dấu $S$
3. đếm các tập đã đánh dấu có mỗi kích thước $k$; ta được $a_0, \dots, a_N$
4. trả về tổng $\sum_k a_k \, p^k (1 - p)^{N - k}$
:::

Sau lượt quét qua điểm $i$, một tập $S$ được đánh dấu khi nó chứa một phần tử tối tiểu $U$ và $S \setminus U$ nằm trong $\{0, \dots, i\}$. Vậy sau lượt cuối, các tập được đánh dấu là các phần tử của $\mathcal{F}$. Các lượt quét tốn $N \, 2^N$ bước.

```go file=examples/D4/thresholds/thresholds.go region=up-set
up := make([]bool, 1<<n)
for _, s := range sets {
    up[s] = true
}
for i := 0; i < n; i++ { // now up[s] holds when a member u lies inside s and s - u lies inside {0, ..., i}
    for s := 0; s < 1<<n; s++ {
        if s&(1<<i) != 0 && up[s^(1<<i)] {
            up[s] = true
        }
    }
}
```

Khi đó xác suất tới hạn là nghiệm của $\mu_p(\mathcal{F}) = 1/2$. Vì $\mu_p(\mathcal{F})$ tăng, phương pháp chia đôi tìm ra nó.

::: algorithm alg:kkc-critical (Phương pháp chia đôi cho $p_c$)
1. đặt $lo = 0$ và $hi = 1$, để $\mu_{lo} \le 1/2 < \mu_{hi}$
2. lặp $60$ lần: đặt $mid = (lo + hi)/2$; nếu $\mu_{mid}(\mathcal{F}) \le 1/2$ thì đặt $lo = mid$, ngược lại đặt $hi = mid$
3. trả về $lo$
:::

Mỗi bước giữ $p_c$ trong $[lo, hi]$ và chia đôi khoảng. Sau $60$ bước, sai số nhiều nhất là $2^{-60}$, nhỏ hơn sai số làm tròn của tổng.

```go file=examples/D4/thresholds/thresholds.go region=bisect
lo, hi := 0.0, 1.0 // f(lo) <= 1/2 < f(hi)
for range 60 {
    mid := (lo + hi) / 2
    if f(mid) <= 0.5 {
        lo = mid
    } else {
        hi = mid
    }
}
return lo
```

Các phép kiểm thử kiểm tra các công thức đóng của @ex:kkc-three-families và so sánh mảng với phép thử trực tiếp từng tập. Trên $50$ họ ngẫu nhiên, chúng kiểm tra rằng $\mu_p(\mathcal{F})$ tăng trên một lưới bước $0.01$.

::: check chk:kkc-opening
1. Cho $\mathcal{F}$ là họ các tập con của $\{1, 2, 3, 4\}$ có ít nhất $3$ điểm. Tìm các phần tử tối tiểu của nó, $\ell(\mathcal{F})$ và $\mu_p(\mathcal{F})$.
2. Vì sao định nghĩa của $p_c$ phải loại các họ tăng $\emptyset$ và $\mathcal{P}(X)$?
3. Cho $\mathcal{F}$ là họ các tập chứa toàn bộ $X$. Tìm $p_c(\mathcal{F})$ và $\ell(\mathcal{F})$.
:::
