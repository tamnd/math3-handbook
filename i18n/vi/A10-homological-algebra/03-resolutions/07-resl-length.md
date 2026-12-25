---
title: "Độ dài của một giải thức"
source: content/A10-homological-algebra/03-resolutions/07-resl-length.md
source_hash: "62303bbb"
translator: agent
reviewed_by: ""
---

## Bổ đề Schanuel

::: proposition prop:resl-schanuel (Bổ đề Schanuel) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $0 \to K \to P \to M \to 0$ và $0 \to K' \to P' \to M \to 0$ là các dãy khớp trong một phạm trù abel, với $P$ và $P'$ xạ ảnh. Khi đó $K \oplus P' \cong K' \oplus P$.
:::

Đây là **bổ đề Schanuel**. Chứng minh so sánh cả hai vế với một vật, tích thớ của $P$ và $P'$ trên $M$ trong @fig:resl-schanuel. @exr:resl-schanuel yêu cầu chứng minh này.

::: figure fig:resl-schanuel {fig=a10-resl-schanuel width=0.95}
Tích thớ $W$ của hai toàn cấu. Hàng có màu và cột có màu là khớp và kết thúc ở các vật xạ ảnh, nên cả hai chẻ ra. Do đó $W \cong K' \oplus P$ và $W \cong K \oplus P'$.
:::

## Chiều

::: definition def:resl-syzygy (Syzygy) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Cho $P$ là một giải thức xạ ảnh của $M$. Đặt $\Omega_0(P) = M$, $\Omega_1(P) = \ker \varepsilon$ và $\Omega_n(P) = \ker d_{n-1}$ với $n \geq 2$. Với các môđun, $\Omega_n(P)$ là **môđun syzygy** thứ $n$ của $M$ trong giải thức $P$.
:::

Các hàng $0 \to \Omega_{n+1}(P) \to P_n \to \Omega_n(P) \to 0$ là khớp với mọi $n \geq 0$. Với @eq:resl-over-z4 mọi syzygy là $\mathbb{Z}/2$.

::: definition def:resl-dimension (Chiều xạ ảnh và chiều nội xạ)
**Chiều xạ ảnh** $\operatorname{pd} M$ là số $n \geq 0$ nhỏ nhất sao cho $M$ có một giải thức xạ ảnh có độ dài không quá $n$. **Chiều nội xạ** $\operatorname{id} M$ là số $n \geq 0$ nhỏ nhất sao cho $M$ có một giải thức nội xạ có độ dài không quá $n$. Nếu không có $n$ như vậy, chiều là $\infty$.
:::

::: lean def:resl-dimension
:::

Vậy $\operatorname{pd} M = 0$ đúng khi $M$ là xạ ảnh, và $\operatorname{pd} 0 = 0$. Một giải thức ngắn cho một cận trên. Định lý tiếp theo nói rằng một giải thức là đủ để quyết định.

::: theorem thm:resl-syzygy (Một giải thức quyết định) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $\mathcal{A}$ là một phạm trù abel có đủ vật xạ ảnh, $M$ là một vật và $n \geq 0$. Các khẳng định sau tương đương.

1. $\operatorname{pd} M \leq n$.
2. $\Omega_n(P)$ là xạ ảnh với một giải thức xạ ảnh $P$ nào đó của $M$.
3. $\Omega_n(P)$ là xạ ảnh với mọi giải thức xạ ảnh $P$ của $M$.
:::

::: proof
*1 suy ra 2.* Lấy một giải thức $P$ có độ dài không quá $n$. Toàn cấu $P_n \to \Omega_n(P)$ có hạt nhân $\Omega_{n+1}(P)$, một thương của $P_{n+1} = 0$. Vậy $\Omega_n(P) \cong P_n$.

*2 suy ra 1.* Với $n = 0$ vật $M$ là giải thức của chính nó. Với $n \geq 1$ dãy $0 \to \Omega_n(P) \to P_{n-1} \to \cdots \to P_0 \to M \to 0$ là một giải thức xạ ảnh có độ dài không quá $n$.

*3 suy ra 2*, vì có một giải thức.

*2 suy ra 3.* Gọi hai vật $X$ và $X'$ là *bằng nhau ổn định* khi $X \oplus A \cong X' \oplus A'$ với các vật xạ ảnh $A$ và $A'$ nào đó. Cho $P$ và $P'$ là hai giải thức, với các syzygy $\Omega_i$ và $\Omega'_i$. Ta chỉ ra bằng quy nạp rằng $\Omega_i$ và $\Omega'_i$ bằng nhau ổn định. Điều này đúng với $i = 0$. Cho $\Omega_i \oplus A \cong \Omega'_i \oplus A'$, và gọi vật này là $Z$. Các dãy $0 \to \Omega_{i+1} \to P_i \oplus A \to Z \to 0$ và $0 \to \Omega'_{i+1} \to P'_i \oplus A' \to Z \to 0$ là khớp, và các số hạng giữa của chúng là xạ ảnh. Theo @prop:resl-schanuel, $\Omega_{i+1} \oplus P'_i \oplus A' \cong \Omega'_{i+1} \oplus P_i \oplus A$. Vậy khẳng định đúng với $i + 1$. Nếu $\Omega_n$ là xạ ảnh, thì $\Omega'_n$ là một hạng tử trực tiếp của vật xạ ảnh $\Omega_n \oplus A$, nên nó là xạ ảnh.
:::

Định lý đối ngẫu đúng với các giải thức nội xạ $I$, với các vật $\operatorname{coker}(I^{n-2} \to I^{n-1})$ thay cho $\Omega_n(P)$.

::: example ex:resl-dimensions (Trường k trên ba vành)
Cho $k$ là một trường, và cho mọi biến tác động lên $k$ như $0$.

1. *Trên $k[x]$.* Giải thức $0 \to R \xrightarrow{x} R \to k \to 0$ cho $\operatorname{pd} k \leq 1$. Trên một môđun tự do, $x$ tác động với hạt nhân $0$, nên $k$ không là một môđun con của một môđun tự do và không là xạ ảnh. Do đó $\operatorname{pd} k = 1$.
2. *Trên $k[x, y]$.* Giải thức Koszul (@thm:proj-koszul) có độ dài $2$. Các ma trận của nó có các phần tử $x$ và $\pm y$, nên $- \otimes_R k$ biến mọi ánh xạ của nó thành $0$, và đối đồng điều ở bậc $-2$ là $k$. Theo @prop:resl-invariant không có giải thức nào ngắn hơn. Do đó $\operatorname{pd} k = 2$.
3. *Trên $k[x]/(x^2)$.* Mọi ánh xạ của giải thức trong @prop:proj-periodic là $x$, và $- \otimes_R k$ biến chúng thành $0$. Đối đồng điều là $k$ ở mọi bậc $-n$, nên $\operatorname{pd} k = \infty$.
:::

Trên $\mathbb{Z}$ ta có $\operatorname{id} \mathbb{Z} = 1$ và $\operatorname{id} \mathbb{Z}/n = 1$ với $n \geq 2$, theo @ex:resl-z-injective, vì các nhóm này không chia được. Trên một miền iđêan chính không có môđun nào có chiều nội xạ lớn hơn (@exr:resl-pid).

## Giải thức tự do tối tiểu

Lấy một vành địa phương $R$ là một đại số hữu hạn chiều trên một trường $k$, với $R/\mathfrak{m} = k$ với iđêan tối đại $\mathfrak{m} = J(R)$. Một giải thức tự do $P$ với các số hạng có hạng hữu hạn là *tối tiểu* khi $d_n(P_n) \subseteq \mathfrak{m}P_{n-1}$ với mọi $n \geq 1$.

::: proposition prop:resl-minimal-free (Giải thức tự do tối tiểu) {lean="none: phát biểu dùng các giải thức tự do tối tiểu trên một vành địa phương, mà Mathlib không có"}
Cho $R$ là một đại số như vậy và $M$ là một môđun hữu hạn sinh.

1. $M$ có một giải thức tự do tối tiểu $P$.
2. Hạng của $P_n$ là $\dim_k H^{-n}(k \otimes_R P)$. Vậy nó chỉ phụ thuộc vào $M$, và hạng của số hạng $P'_n$ trong một giải thức bất kỳ của $M$ bằng các môđun tự do có hạng hữu hạn ít nhất cũng lớn như vậy.
:::

::: proof
Với một môđun hữu hạn sinh $K$, chọn các phần tử có ảnh lập thành một cơ sở của $K/\mathfrak{m}K$. Chúng sinh ra $K$ (@prop:jrad-minimal-generators), nên chúng cho một toàn cấu $f\colon R^r \to K$. Nếu $f(v) = 0$, ảnh của $v$ trong $k^r \cong K/\mathfrak{m}K$ bằng $0$, nên $v \in \mathfrak{m}R^r$. Do đó $\ker f \subseteq \mathfrak{m}R^r$, và $\ker f$ hữu hạn chiều trên $k$. Áp dụng điều này cho $K = M$, rồi cho $\ker \varepsilon$, rồi cho $\ker d_1$, và cứ thế. Điều này cho phần 1.

Trong $k \otimes_R P$ mọi ánh xạ bằng $0$, vì $k \otimes_R \mathfrak{m}P_{n-1} \to k \otimes_R P_{n-1}$ bằng $0$. Vậy $H^{-n}(k \otimes_R P) = k \otimes_R P_n$, và số chiều của nó là hạng của $P_n$. Theo @prop:resl-invariant, cũng không gian đó là đối đồng điều của $k \otimes_R P'$, và nó là một thương của một không gian con của $k \otimes_R P'_n$.
:::

::: algorithm alg:resl-minimal (Giải thức tự do tối tiểu)
Đầu vào: một đại số địa phương hữu hạn chiều $R$ trên $\mathbb{F}_p$ với $R/\mathfrak{m} = \mathbb{F}_p$, dưới dạng một bảng các tích của các phần tử cơ sở $1, b_1, \dots, b_m$ với $b_i \in \mathfrak{m}$; một cơ sở của một môđun con $K \subseteq \mathfrak{m}R^r$; một số $N$. Đầu ra: các ánh xạ đầu tiên $d_1, \dots, d_N$ của giải thức tối tiểu của $R^r/K$.

1. Rút gọn các tích $b_iv$, với các phần tử cơ sở $v$ của $K$, thành một cơ sở của $\mathfrak{m}K$.
2. Đi qua cơ sở của $K$. Giữ một phần tử khi nó không nằm trong bao tuyến tính của $\mathfrak{m}K$ và các phần tử đã giữ trước đó. Các phần tử được giữ là ảnh của cơ sở tiếp theo.
3. Tính hạt nhân của ánh xạ mới bằng đại số tuyến tính. Thay $K$ bằng hạt nhân đó, và quay lại bước 1 cho đến khi có $N$ ánh xạ.
:::

```go file=examples/A10/resl/resl.go region=minimal
for len(res) < n {
    span := &Span{p: a.P}
    for _, v := range k {
        for i := 1; i < a.Dim; i++ {
            span.Add(a.Scale(i, v), nil) // the span is mK
        }
    }
    d := Map{Rank: rank}
    for _, v := range k {
        if span.Add(v, nil) { // v is new modulo mK
            d.Cols = append(d.Cols, v)
        }
    }
    res = append(res, d)
    k, rank = a.Kernel(d), len(d.Cols)
}
```

::: example ex:resl-ranks (Các hạng tăng dần)
Với $k = \mathbb{F}_2$, $R = k[x]/(x^2)$ và $M = k$, chương trình tìm được hạng $1$ ở mỗi bậc, như trong @ex:resl-dimensions. Với $R = k[x, y]/(x^2, y^2)$ nó tìm được các hạng $1, 2, 3, 4, \dots$. Iđêan $\mathfrak{m}$ có các phần tử sinh $x$ và $y$, nên $P_1 = R^2$. Hạt nhân của $(a, b) \mapsto ax + by$ cần ba phần tử sinh $(x, 0)$, $(0, y)$ và $(y, -x)$. @exr:resl-ranks yêu cầu mười hạng đầu tiên và một chứng minh.
:::

::: check chk:resl-length
1. $\operatorname{pd} \mathbb{Z}/6$ trên $\mathbb{Z}$ là bao nhiêu, và trên $\mathbb{Z}/6$ là bao nhiêu?
2. Cho $0 \to K \to P \to M \to 0$ là khớp với $P$ xạ ảnh và $\operatorname{pd} M = 3$. $\operatorname{pd} K$ là bao nhiêu?
3. Cho $R$ như trong @prop:resl-minimal-free, và cho $s \neq 0$ trong $R$ với $s\mathfrak{m} = 0$. Có một $s$ như vậy, vì một lũy thừa của $\mathfrak{m}$ bằng $0$. Cho $P$ là một giải thức tối tiểu của $M$. Chỉ ra rằng không có $d_n$ nào với $n \geq 1$ và $P_n \neq 0$ là đơn ánh, và rằng $\operatorname{pd} M$ là $0$ hoặc $\infty$.
:::
