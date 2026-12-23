---
title: "Các hàm tăng trưởng"
source: content/G17-geometric-group-theory/03-growth/02-grow-functions.md
source_hash: "4e57f888"
translator: agent
reviewed_by: ""
---

::: definition def:grow-function (Hàm tăng trưởng)
Cho $S$ là một tập phần tử sinh hữu hạn đối xứng của $G$. **Hàm tăng trưởng của một nhóm** $G$ đối với $S$ là hàm $b \colon \mathbb{N} \to \mathbb{N}$ trong đó $b(n)$ là số phần tử của hình cầu $B(n) = \{ g \in G : |g| \leq n \}$. Ta viết $b_G$ hoặc $b_S$ nếu cần nêu tên nhóm hoặc tập đó.
:::

Hàm $b$ phụ thuộc vào $S$. Với $\mathbb{Z}$, tập $\{ \pm 1 \}$ cho $2n + 1$, còn tập $\{ \pm 1, \pm 2 \}$ cho $4n + 1$. Ta muốn so sánh các hàm sao cho những khác biệt như vậy biến mất.

::: definition def:grow-type (Kiểu tăng trưởng)
Cho $f, g \colon \mathbb{N} \to [0, \infty)$ là các hàm không giảm. Ta viết $f \lesssim g$ nếu có một số nguyên $C \geq 1$ với
$$ f(n) \leq C \, g(Cn) \qquad \text{với mọi } n \geq 1 . $$ {#eq:grow-type}
Nếu $f \lesssim g$ và $g \lesssim f$, thì $f$ và $g$ có cùng *kiểu tăng trưởng*.
:::

Quan hệ này bắc cầu: từ $f(n) \leq C g(Cn)$ và $g(n) \leq D h(Dn)$ ta được $f(n) \leq CD \, h(CDn)$. Với các hàm $g \geq 1$, đòi hỏi $f(n) \leq C g(Cn + C) + C$ cũng cho cùng một quan hệ, vì $C g(Cn + C) + C \leq 2C g(2Cn)$ với $n \geq 1$. Các lũy thừa $n^d$ và $n^e$ có kiểu khác nhau khi $d \neq e$. Các hàm $2^n$ và $3^n$ có cùng kiểu, vì $3^n \leq 2^{2n}$.

::: pitfall
Quan hệ $\preceq$ cho các hàm Dehn trong @def:wmet-dehn-function cho phép thêm một số hạng tuyến tính. Đừng dùng nó cho sự tăng trưởng. Với số hạng này, các hàm $1$ và $n$ là như nhau, nên một nhóm hữu hạn và $\mathbb{Z}$ sẽ có cùng sự tăng trưởng.
:::

::: proposition prop:grow-invariant (Sự tăng trưởng và tựa đẳng cự)
Cho $G$ và $H$ là các nhóm hữu hạn sinh.

1. Nếu có một phép nhúng tựa đẳng cự $G \to H$, thì $b_G \lesssim b_H$. Vậy kiểu tăng trưởng là một bất biến tựa đẳng cự. Nó không phụ thuộc vào tập phần tử sinh, và một nhóm con chỉ số hữu hạn có cùng kiểu tăng trưởng với nhóm.
2. Nếu $H$ là một nhóm con của $G$, thì $b_H \lesssim b_G$.
3. Nếu $Q$ là một nhóm thương của $G$, với ảnh của các phần tử sinh của $G$ làm các phần tử sinh, thì $b_Q(n) \leq b_G(n)$.
:::

::: proof
*1.* Cho $f \colon G \to H$ có các hằng số nguyên $(L, C)$ với $C \geq 1$, và cho $n \geq 1$. Với $g \in B_G(n)$, phần tử $f(1)^{-1} f(g)$ có độ dài không quá $Ln + C \leq (L + C)n$. Nếu $f(g) = f(g')$, thì $d(g, g') \leq LC$ theo @eq:qiso-embedding. Vậy có không quá $b_G(LC)$ phần tử $g$ có cùng một ảnh, và ta có
$$ b_G(n) \leq b_G(LC) \cdot b_H((L + C)n) . $$
Các khẳng định khác suy ra từ @prop:qiso-inverse và @prop:qiso-first.

*2.* Lấy một tập phần tử sinh hữu hạn của $G$ chứa một tập phần tử sinh của $H$. Khi đó $B_H(n) \subseteq B_G(n)$. Theo phần 1, cách chọn các tập này không quan trọng.

*3.* Ảnh của $B_G(n)$ qua phép chiếu là $B_Q(n)$, vì mỗi từ trong các ảnh là ảnh của một từ.
:::

## Tốc độ tăng trưởng

::: proposition prop:grow-rate (Tốc độ tăng trưởng)
Với mọi $m, n \geq 0$, ta có $b(m + n) \leq b(m) \, b(n)$. Giới hạn
$$ \lim_{n \to \infty} b(n)^{1/n} = \inf_{n \geq 1} b(n)^{1/n} $$ {#eq:grow-rate}
tồn tại và ít nhất là $1$. Nếu nó lớn hơn $1$ với một tập phần tử sinh hữu hạn của $G$, thì nó lớn hơn $1$ với mọi tập như vậy.
:::

::: proof
Cắt một từ có độ dài không quá $m + n$ thành một từ có độ dài không quá $m$ và một từ có độ dài không quá $n$. Vậy $B(m + n) \subseteq B(m) B(n)$, và từ đó suy ra bất đẳng thức.

Cho $\omega$ là cận dưới đúng trong @eq:grow-rate. Nó ít nhất là $1$ vì $b(n) \geq 1$. Cho $\epsilon > 0$, và chọn $m \geq 1$ với $b(m)^{1/m} < \omega + \epsilon$. Viết $n = qm + r$ với $0 \leq r < m$. Khi đó ta có
$$ b(n) \leq b(m)^q \, b(r) \leq (\omega + \epsilon)^{qm} \, b(m) \leq (\omega + \epsilon)^n \, b(m) , $$
vì $\omega + \epsilon > 1$. Căn bậc $n$ của $b(m)$ tiến đến $1$, nên $b(n)^{1/n} < \omega + 2\epsilon$ với mọi $n$ đủ lớn. Nó cũng ít nhất là $\omega$, nên giới hạn là $\omega$. Lập luận này cho các dãy với $a_{m+n} \leq a_m + a_n$, ở đây là $a_n = \log b(n)$, được gọi là *bổ đề Fekete*.

Cho $S$ và $T$ là hai tập phần tử sinh với các tốc độ $\omega_S$ và $\omega_T$. Theo @prop:wmet-change-generators, có một số nguyên $C \geq 1$ với $b_S(n) \leq b_T(Cn)$ với mọi $n$. Lấy căn bậc $n$, ta được $\omega_S \leq \omega_T^C$. Vậy $\omega_S > 1$ kéo theo $\omega_T > 1$.
:::

::: definition def:grow-polynomial (Tăng trưởng đa thức)
Một nhóm hữu hạn sinh $G$ là một **nhóm có tăng trưởng đa thức** nếu có $C, d \geq 0$ với $b(n) \leq C n^d$ với mọi $n \geq 1$.
:::

::: definition def:grow-exponential (Tăng trưởng theo hàm mũ)
Một nhóm hữu hạn sinh $G$ là một **nhóm có tăng trưởng theo hàm mũ** nếu giới hạn $\omega$ của @prop:grow-rate lớn hơn $1$. Nếu $\omega = 1$, nhóm có *tăng trưởng dưới hàm mũ*.
:::

Theo @prop:grow-invariant và @prop:grow-rate, cả hai tính chất đều không phụ thuộc vào $S$. Số $\omega$ thì có. Nếu $\omega > 1$, thì $b(n) \geq \omega^n$ với mọi $n$, vì $\omega$ là một cận dưới đúng. Không có nhóm nào tăng nhanh hơn một hàm mũ, vì $b(n) \leq b(1)^n$. Một nhóm có tăng trưởng đa thức thì có tăng trưởng dưới hàm mũ. Có gì nằm giữa hai loại này hay không là câu hỏi của @sec:grow-intermediate.

::: example ex:grow-first-groups (Lũy thừa và hàm mũ)
Trong $\mathbb{Z}^2$ có $4k$ điểm với $|p| + |q| = k \geq 1$, nên $b(n) = 1 + 4(1 + \dots + n) = 2n^2 + 2n + 1$. Với $\mathbb{Z}^k$, mọi điểm có $|p_i| \leq n/k$ đều nằm trong $B(n)$, và mọi điểm của $B(n)$ đều có $|p_i| \leq n$. Vậy kiểu tăng trưởng là $n^k$.

Trong nhóm tự do $F_2$ có $4 \cdot 3^{k-1}$ từ rút gọn có độ dài $k \geq 1$, nên $b(n) = 2 \cdot 3^n - 1$ và $\omega = 3$. Với $F_k$, cách đếm tương tự cho $\omega = 2k - 1$. Đây là giá trị lớn nhất mà một nhóm với $k$ phần tử sinh và các nghịch đảo của chúng có thể có.
:::

::: example ex:grow-lamplighter (Nhóm người thắp đèn)
Các mặt cầu của $L_2$ có $1, 3, 6, 12, 22, 40, 71, 123, 212$ phần tử. Ta chứng tỏ rằng tốc độ là $\varphi = \frac{1 + \sqrt5}{2} = 1.618$, một nghiệm của $\varphi^2 = \varphi + 1$. Độ dài đã biết từ @prop:wmet-lamplighter-length.

*Cận dưới.* Đếm các phần tử $(A, w)$ với $w \geq 0$ và $A \subseteq \{ 0, 1, \dots, w \}$. Độ dài của chúng là $|A| + w$. Vậy số phần tử như thế có độ dài $m$ là
$$ a_m = \sum_{w=0}^{m} \binom{w + 1}{m - w} , \qquad a_0 = 1 , \quad a_1 = 2 , \quad a_2 = 3 , \quad a_3 = 5 . $$
Quy tắc Pascal cho $a_m = a_{m-1} + a_{m-2}$ với $m \geq 2$. Bằng quy nạp, ta có $\varphi^m \leq a_m \leq \varphi^{m+1}$. Vậy $b(m) \geq a_m \geq \varphi^m$ và $\omega \geq \varphi$.

*Cận trên.* Cho $(A, p)$ có độ dài $k \leq n$, với $l$ và $r$ như trong @prop:wmet-lamplighter-length. Độ rộng $w = r - l$ thỏa mãn $|A| + w \leq k$. Với $l$ và $p$ cho trước, tập $A - l$ là một trong các tập mà ta đã đếm. Có không quá $n + 1$ giá trị của $l$ và $2n + 1$ giá trị của $p$, nên ta có
$$ b(n) \leq (n + 1)(2n + 1) \sum_{m=0}^{n} a_m \leq (2n + 1)^3 \, \varphi^{n+1} . $$
Căn bậc $n$ của vế phải tiến đến $\varphi$. Vậy $\omega = \varphi$.
:::

## Tính các mặt cầu

Một chương trình có thể tìm $b(n)$ nếu nó quyết định được khi nào hai từ bằng nhau. @alg:wmet-ball lưu cả hình cầu. Với hàm tăng trưởng, ta cần ít bộ nhớ hơn.

::: algorithm alg:grow-spheres (Kích thước của các mặt cầu)
*Đầu vào:* một dạng chuẩn tắc cho các phần tử của $G$, tích $(g, s) \mapsto gs$ với $s \in S$, và $n$. *Đầu ra:* số phần tử có độ dài $0, 1, \dots, n$.

1. Cho $S_{-1}$ là tập rỗng và $S_0 = \{ 1 \}$.
2. Với $k = 1, \dots, n$, cho $S_k$ là tập mọi $gs$ với $g \in S_{k-1}$ và $s \in S$ mà không nằm trong $S_{k-1}$ hay $S_{k-2}$.
3. Trả về kích thước của $S_0, \dots, S_n$.
:::

Thuật toán đúng vì một phần tử kề với $S_{k-1}$ có độ dài $k - 2$, $k - 1$ hoặc $k$. Ở đây ta dùng việc $S$ đối xứng. Số các tích là $|S| \, b(n - 1)$.

```go file=examples/G17/growth/growth.go region=spheres
// Spheres returns the numbers of elements of length 0, 1, ..., n. The
// elements are normal forms, and gens contains the inverse of each of its
// elements. The program keeps only the last two spheres.
func Spheres[E comparable](one E, gens []E, mul func(g, s E) E, n int) []int {
    last, sphere := map[E]bool{}, map[E]bool{one: true}
    sizes := []int{1}
    for k := 1; k <= n; k++ {
        next := map[E]bool{}
        for g := range sphere {
            for _, s := range gens {
                if h := mul(g, s); !last[h] && !sphere[h] {
                    next[h] = true
                }
            }
        }
        last, sphere = sphere, next
        sizes = append(sizes, len(next))
    }
    return sizes
}
```

Với chương trình này, ta tìm được ba hàng đầu của bảng trong @sec:grow-opening. Với $L_2$, nó cho $b(16) = 31762$, với $b(16)^{1/16} = 1.911$ và $b(16)/b(15) = 1.651$. Các căn giảm dần về $\varphi$ một cách chậm chạp.

::: check chk:grow-functions
1. Những hàm nào trong các hàm $n^2$, $5n^2 + 1$, $n^2 \log(n + 1)$, $2^n$ và $n^2 2^n$ có cùng kiểu tăng trưởng?
2. Tốc độ của một nhóm có thể nhỏ hơn $b(5)^{1/5}$ không? Có thể lớn hơn không?
3. Cho $G$ có tăng trưởng theo hàm mũ và cho $H$ là một nhóm con chỉ số hữu hạn. Nhóm $H$ có tăng trưởng theo hàm mũ không?
:::
