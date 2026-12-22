---
title: "Điều kiện nguyên"
source: content/D3-graph-theory/11-strongly-regular/03-srg-integrality.md
source_hash: "85ddb829"
translator: agent
reviewed_by: ""
---

Các bội $f$ và $g$ đếm các vectơ riêng, nên chúng là số tự nhiên. @eq:srg-multiplicities có một căn bậc hai, và điều này cho một phép kiểm tra mạnh với một bộ tham số.

::: theorem thm:srg-integrality (Điều kiện nguyên) {lean="none: rests on the multiplicities of the eigenvalues"}
Cho $G$ là một đồ thị chính quy mạnh liên thông với các tham số $(n, k, a, c)$ và $k < n - 1$. Khi đó một trong hai điều sau đúng:

1. $f = g$, và các tham số là $(4c + 1, 2c, c - 1, c)$;
2. $\Delta$ là một số chính phương, và $r$ và $s$ là số nguyên.
:::

::: proof
Giả sử $f \ne g$. Theo @eq:srg-multiplicities, $g - f = (2k + (n - 1)(a - c))/\sqrt\Delta$ là một số nguyên khác 0, nên $\sqrt\Delta$ là số hữu tỉ. Căn bậc hai của một số nguyên là số hữu tỉ chỉ khi số nguyên đó là số chính phương. Vậy $\sqrt\Delta$ là số nguyên, và $r$ và $s$ là các nghiệm hữu tỉ của @eq:srg-quadratic. Một nghiệm hữu tỉ của một đa thức monic với hệ số nguyên là số nguyên, nên $r$ và $s$ là số nguyên.

Giả sử $f = g$. Khi đó $2k + (n - 1)(a - c) = 0$, nên $a - c = -2k/(n - 1)$. Vì $0 < 2k < 2(n - 1)$, số nguyên $a - c$ nằm ngặt giữa $-2$ và $0$. Vậy $a - c = -1$ và $n - 1 = 2k$. Bây giờ @eq:srg-relation trở thành $k(k - a - 1) = kc$, nên $k = a + c + 1 = 2c$. Do đó $a = c - 1$ và $n = 2k + 1 = 4c + 1$.
:::

::: definition def:srg-conference-graph (Đồ thị hội nghị)
Một đồ thị chính quy mạnh với các tham số $(4c + 1, 2c, c - 1, c)$ với một $c \ge 1$ nào đó là một **đồ thị hội nghị**.
:::

::: lean def:srg-conference-graph
:::

Chu trình $C_5$ là đồ thị hội nghị với $c = 1$, và các trị riêng $\frac12(-1 \pm \sqrt5)$ của nó là số vô tỉ. @sec:srg-paley dựng một đồ thị hội nghị với mỗi số nguyên tố $p$ có $p \equiv 1 \pmod 4$. Mọi đồ thị khác trong bảng của @sec:srg-eigenvalues có trị riêng nguyên, đúng như định lý nói.

Điều kiện này loại bỏ nhiều bộ tham số thỏa @eq:srg-relation. Lấy $(17, 4, 0, 1)$. Hệ thức đúng, vì $4 \cdot 3 = 12 \cdot 1$. Nhưng $\Delta = 1 + 12 = 13$ không phải là số chính phương, và $f = g$ sẽ cần $k = 8$. Vậy không có đồ thị nào có các tham số này. Một đồ thị với $(17, 4, 0, 1)$ sẽ là một đồ thị 4-chính quy có chu vi vòng 5 và đường kính 2 trên 17 đỉnh, và @sec:srg-moore cho thấy vì sao nó không tồn tại.

## Các điều kiện khác

Một số bộ tham số qua được cả hai phép kiểm tra mà vẫn không có đồ thị nào. Hai điều kiện nữa có trong các sách về chủ đề này [@brouwer2012, Chapter 9]. Ta phát biểu chúng mà không chứng minh.

::: theorem thm:srg-krein (Các điều kiện Krein và cận tuyệt đối) {lean="none: needs the Bose-Mesner algebra and its idempotents; the proof is long"}
Cho $G$ là một đồ thị chính quy mạnh với các tham số $(n, k, a, c)$, với $0 < c < k < n - 1$, và với các trị riêng $r^f$ và $s^g$. Khi đó
$$ (r + 1)(k + r + 2rs) \le (k + r)(s + 1)^2 , \qquad (s + 1)(k + s + 2rs) \le (k + s)(r + 1)^2 , $$ {#eq:srg-krein}
và $n \le \frac12 f(f + 3)$ và $n \le \frac12 g(g + 3)$.
:::

Bộ $(28, 9, 0, 4)$ thỏa hệ thức, vì $9 \cdot 8 = 18 \cdot 4$. Ở đây $\Delta = 36$, nên $r = 1$ và $s = -5$, với $f = 21$ và $g = 6$. Đây là các số tự nhiên. Bất đẳng thức Krein thứ hai trở thành $(-4)(-6) \le 4 \cdot 4$, tức là $24 \le 16$, điều này sai.

Gộp các phép kiểm tra lại cho một thủ tục.

::: algorithm alg:srg-feasible (Kiểm tra một bộ tham số)
Đầu vào: bốn số nguyên $(n, k, a, c)$.

1. nếu không có $0 < c < k < n - 1$ và $0 \le a < k$, trả lời không
2. nếu $k(k - a - 1) \ne (n - k - 1)c$, trả lời không
3. đặt $t = 2k + (n - 1)(a - c)$; nếu $t \ne 0$, thì trả lời không trừ khi $\Delta$ là số chính phương và $r$, $s$, $f$ và $g$ là số nguyên
4. tính $r$, $s$, $f$ và $g$; trả lời không nếu @eq:srg-krein sai hoặc $n$ vượt quá một trong hai cận tuyệt đối
5. trả lời có
:::

Một bộ qua được phép kiểm tra là một [bộ tham số khả thi]{.idx}. Phép kiểm tra giả sử $c > 0$, để đồ thị liên thông, và $c < k$, để phần bù của nó liên thông (@exr:srg-disconnected). Hàm `Feasible` trong `examples/D3/srg` thực hiện nó:

```go file=examples/D3/srg/srg.go region=feasible
if !(0 < c && c < k && k < n-1 && 0 <= a && a < k) {
    return false, "range"
}
if k*(k-a-1) != (n-k-1)*c {
    return false, "relation"
}
disc := (a-c)*(a-c) + 4*(k-c)
t := 2*k + (n-1)*(a-c) // (g - f) times the square root of disc
if t != 0 {            // not a conference graph: the eigenvalues must be integers
    d, square := isqrt(disc)
    if !square || (a-c+d)%2 != 0 {
        return false, "integrality"
    }
    r, s := (a-c+d)/2, (a-c-d)/2
    if (-k-(n-1)*s)%(r-s) != 0 || (k+(n-1)*r)%(r-s) != 0 {
        return false, "integrality"
    }
}
r, s, f, g := Eigen(p)
const eps = 1e-9
kf := float64(k)
if (r+1)*(kf+r+2*r*s) > (kf+r)*(s+1)*(s+1)+eps || (s+1)*(kf+s+2*r*s) > (kf+s)*(r+1)*(r+1)+eps {
    return false, "krein"
}
if float64(n) > f*(f+3)/2+eps || float64(n) > g*(g+3)/2+eps {
    return false, "absolute"
}
return true, ""
```

Các số nguyên $r$ và $s$ đến từ căn bậc hai nguyên, nên bước 3 không dùng số thực dấu phẩy động. Bước Krein dùng số thực dấu phẩy động, với một sai số cho phép nhỏ, vì một đồ thị hội nghị có trị riêng vô tỉ. Các phép thử liệt kê 56 bộ tham số khả thi với $n \le 50$. Một bộ khả thi không nhất thiết có đồ thị, và phần ghi chú đưa ra hai bộ như vậy.

::: check chk:srg-integrality
1. Chứng tỏ rằng $(21, 10, 4, 5)$ thỏa @eq:srg-relation, và xác định nó là một đồ thị hội nghị hay có trị riêng nguyên.
2. Chứng tỏ rằng $(15, 4, 1, 1)$ không qua được @alg:srg-feasible, và tìm bước mà nó không qua.
:::
