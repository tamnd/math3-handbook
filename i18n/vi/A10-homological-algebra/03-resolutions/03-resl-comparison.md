---
title: "Định lý so sánh"
source: content/A10-homological-algebra/03-resolutions/03-resl-comparison.md
source_hash: "299aee72"
translator: agent
reviewed_by: ""
---

## Nâng một cấu xạ

Trên giải thức @eq:resl-over-z4, đồng nhất của $\mathbb{Z}/2$ nâng lên được thành đồng nhất ở mọi bậc, và cũng nâng lên được thành phép nhân với $3$. Hai cấu xạ nâng sai khác nhau phép nhân với $2$, và đó là một vi phân. Điều này đúng nói chung, và mỗi bước dùng cùng một bổ đề.

::: lemma lem:resl-lift (Nâng qua một dãy khớp)
Cho $A \xrightarrow{f} B \xrightarrow{g} C$ là khớp tại $B$ trong một phạm trù abel, và cho $P$ là xạ ảnh. Với mỗi $x\colon P \to B$ với $gx = 0$ có một $y\colon P \to A$ với $fy = x$.
:::

::: proof
Cấu xạ $x$ phân tích qua $\ker g$, và $\ker g = \operatorname{im} f$. Cấu xạ $A \to \operatorname{im} f$ là toàn cấu, nên $P \to \operatorname{im} f$ nâng lên được đến $A$.
:::

::: lean lem:resl-lift
:::

::: theorem thm:resl-comparison (Định lý so sánh)
Cho $f\colon M \to N$ là một cấu xạ trong một phạm trù abel $\mathcal{A}$.

1. Cho $P$ là một phức các vật xạ ảnh với $P^i = 0$ với $i > 0$, và cho $\varepsilon\colon P \to M$ là một cấu xạ giữa các phức. Cho $\eta\colon Q \to N$ là một tựa đẳng cấu từ một phức với $Q^i = 0$ với $i > 0$. Khi đó có một cấu xạ giữa các phức $\varphi\colon P \to Q$ với $\eta\varphi = f\varepsilon$, và hai cấu xạ như vậy bất kỳ đồng luân với nhau.
2. Cho $I$ là một phức các vật nội xạ với $I^i = 0$ với $i < 0$, và cho $\eta\colon N \to I$ là một cấu xạ giữa các phức. Cho $\varepsilon\colon M \to Q$ là một tựa đẳng cấu đến một phức với $Q^i = 0$ với $i < 0$. Khi đó có một cấu xạ giữa các phức $\varphi\colon Q \to I$ với $\varphi\varepsilon = \eta f$, và hai cấu xạ như vậy bất kỳ đồng luân với nhau.
:::

::: lean thm:resl-comparison
:::

Đây là **định lý so sánh các giải thức**. Trong phần 1 các số hạng của $Q$ không cần xạ ảnh, và $P$ không cần khớp. @fig:resl-lift cho thấy một bước của chứng minh.

::: figure fig:resl-lift {fig=a10-resl-lift width=0.95}
Một bước của chứng minh. Hợp thành có màu $P_n \to P_{n-1} \to Q_{n-1}$ đi đến $0$ trong $Q_{n-2}$. Hàng dưới là khớp tại $Q_{n-1}$ và $P_n$ là xạ ảnh, nên hợp thành này nâng lên được thành mũi tên nét đứt $\varphi_n$.
:::

::: proof
Phần 2 là phần 1 trong phạm trù $\mathcal{A}^{\mathrm{op}}$. Ta chứng minh phần 1, và cũng viết $Q_n = Q^{-n}$. Hàng $\cdots \to Q_1 \to Q_0 \xrightarrow{\eta} N \to 0$ là khớp.

*Có một cấu xạ nâng.* Vì $\eta$ là toàn cấu, $f\varepsilon\colon P_0 \to N$ nâng lên được thành $\varphi_0\colon P_0 \to Q_0$. Với $n = 1$ ta có $\eta\varphi_0 d = f\varepsilon d = 0$. Với $n \geq 2$ ta có $d\varphi_{n-1}d = \varphi_{n-2}dd = 0$. Vậy trong mỗi trường hợp @lem:resl-lift cho $\varphi_n\colon P_n \to Q_n$ với $d\varphi_n = \varphi_{n-1}d$.

*Hai cấu xạ nâng đồng luân với nhau.* Cho $\theta = \varphi - \varphi'$ với hai cấu xạ nâng. Ta dựng $s_n\colon P_n \to Q_{n+1}$ với
$$ \theta_n = d s_n + s_{n-1} d , $$ {#eq:resl-homotopy-step}
trong đó $s_{-1} = 0$. Với $n = 0$ ta có $\eta\theta_0 = 0$, nên @lem:resl-lift cho $s_0$ với $ds_0 = \theta_0$. Với $n \geq 1$,
$$ d(\theta_n - s_{n-1}d) = \theta_{n-1}d - ds_{n-1}d = (\theta_{n-1} - ds_{n-1})d = s_{n-2}dd = 0 . $$
Vậy $\theta_n - s_{n-1}d$ nâng lên được thành $s_n\colon P_n \to Q_{n+1}$. Với $s^{-n} = s_n$, các cấu xạ này là một đồng luân (@def:chcx-homotopy).
:::

::: corollary cor:resl-unique (Hai giải thức của một vật)
Cho $P$ và $P'$ là các giải thức xạ ảnh của $M$. Có một tương đương đồng luân $\varphi\colon P \to P'$ với $\varepsilon'\varphi = \varepsilon$, và nó là duy nhất sai khác đồng luân. Điều tương tự đúng với hai giải thức nội xạ $I$ và $I'$ của $M$, với một tương đương đồng luân $\varphi\colon I \to I'$ sao cho $\varphi\eta = \eta'$.
:::

::: lean cor:resl-unique
:::

@exr:resl-unique yêu cầu chứng minh. Cho $\mathcal{A}$ có đủ vật xạ ảnh, và chọn một giải thức xạ ảnh $P_M$ của mỗi vật $M$. Một hợp thành các cấu xạ nâng là một cấu xạ nâng của hợp thành. Vậy các lớp của các cấu xạ nâng $P_M \to P_N$ lập thành một hàm tử cộng tính $\mathcal{A} \to \mathsf{K}(\mathcal{A})$, và một lựa chọn khác của các giải thức cho một hàm tử đẳng cấu. Điều tương tự đúng với các giải thức nội xạ.

## Điều mà mọi giải thức có chung

::: proposition prop:resl-invariant (Không phụ thuộc vào lựa chọn) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $F\colon \mathcal{A} \to \mathcal{B}$ là một hàm tử cộng tính giữa các phạm trù abel, và cho $P$ và $P'$ là các giải thức xạ ảnh của $M$. Khi đó $H^i(F(P)) \cong H^i(F(P'))$ với mọi $i$. Nếu $H^{-n}(F(P)) \neq 0$, thì mọi giải thức xạ ảnh của $M$ có một số hạng khác không ở bậc $-n$. Điều tương tự đúng với các giải thức nội xạ và bậc $n$.
:::

::: proof
$F$ giữ các tương đương đồng luân (@prop:chcx-additive-homotopy), và các cấu xạ đồng luân với nhau trùng nhau trên đối đồng điều (@prop:chcx-homotopy-cohomology). Một đối đồng điều khác không cần một số hạng khác không.
:::

Điều này trả lời câu hỏi của @sec:resl-opening. Chương 4 đặt tên cho các vật $H^i(F(P))$.

::: example ex:resl-infinite (Những hàng không bao giờ kết thúc)
Cho $F = - \otimes \mathbb{Z}/2$. Trên $\mathbb{Z}/4$ nó biến mọi ánh xạ của @eq:resl-over-z4 thành $0$. Vậy $H^{-n}(F(P)) = \mathbb{Z}/2$ với mọi $n \geq 0$. Trên $R = \mathbb{Z}[C_2]$ các phần tử $2$, $1 - g$ và $1 + g$ của vành đều tác động lên $\mathbb{Z}/2$ như $0$. Vậy $F$ biến mọi ánh xạ của @eq:resl-over-zc2 thành $0$, và $H^{-n}(F(P)) = (\mathbb{Z}/2)^2$ với mọi $n \geq 1$. Vậy trên cả hai vành không có giải thức xạ ảnh nào của $\mathbb{Z}/2$ là hữu hạn.
:::

## Hai cấu xạ nâng và đồng luân giữa chúng

::: example ex:resl-compare (Một giải thức ngắn và một giải thức dài hơn)
Cho $k$ là một trường và $R = k[x]$, và cho $x$ tác động lên $k$ như $0$. Môđun $k$ có giải thức $P$ với $P_1 = P_0 = R$ và $d(r) = xr$. Một người thứ hai lấy hai phần tử sinh, cả hai đều bằng $1$. Vậy $Q_1 = Q_0 = R^2$, với $d(u, v) = (xu + v, -v)$ và $\eta(a, b) = a(0) + b(0)$. $Q$ này là một giải thức. Ánh xạ $d$ là đơn ánh, và $\eta(a, b) = 0$ có nghĩa là $a + b = xu$ với $u$ nào đó, nên $(a, b) = d(u, -b)$.

*Các cấu xạ.* Ta nâng đồng nhất của $k$ theo cả hai chiều, bằng $\varphi_0(1) = \varphi_1(1) = (1, 0)$ và bằng $\psi_0(a, b) = a + b$, $\psi_1(u, v) = u$. Khi đó $d\varphi_1(1) = (x, 0) = \varphi_0(x)$ và $\psi_0d(u, v) = xu = d\psi_1(u, v)$. Hơn nữa $\psi\varphi = 1$, còn $\varphi\psi$ không là đồng nhất. Đặt $s_0(a, b) = (0, -b)$. Ở bậc $0$ ta được $ds_0(a, b) = (-b, b) = (a, b) - \varphi_0\psi_0(a, b)$. Ở bậc $-1$ ta được $s_0d(u, v) = (0, v) = (u, v) - \varphi_1\psi_1(u, v)$. Vậy $1 - \varphi\psi = ds + sd$, và $P$ và $Q$ tương đương đồng luân với nhau.

*Một cấu xạ nâng khác.* Người thứ nhất cũng có thể gửi $1$ đến phần tử sinh thứ hai: $\varphi'_0(1) = (0, 1)$. Khi đó $\varphi'_1(1) = (1, -x)$, vì $d(1, -x) = (0, x)$. Đồng luân từ $\varphi'$ đến $\varphi$ là $s_0(1) = (0, 1)$. Thật vậy $ds_0(1) = (1, -1) = \varphi_0(1) - \varphi'_0(1)$ và $s_0d(1) = (0, x) = \varphi_1(1) - \varphi'_1(1)$. Xem @fig:resl-homotopy.
:::

::: figure fig:resl-homotopy {fig=a10-resl-homotopy width=0.95}
Hai cấu xạ nâng của đồng nhất của $k$ trên $R = k[x]$, từ giải thức ngắn đến giải thức dài hơn. Mũi tên nét đứt $s_0$ nối chúng: $\varphi_0 - \varphi'_0 = ds_0$ ở bên phải và $\varphi_1 - \varphi'_1 = s_0d$ ở bên trái.
:::

::: algorithm alg:resl-lift (Nâng một ánh xạ và tìm đồng luân giữa hai cấu xạ nâng)
Đầu vào: trên một đại số hữu hạn chiều trên một trường hữu hạn, một phức $P$ các môđun tự do có hạng hữu hạn và một giải thức $Q$ của $N$ bằng các môđun như vậy. Thêm vào đó là các ánh xạ $\varphi_0$ và $\varphi'_0$ trên $P_0$ nâng cùng một $f\colon M \to N$, và một bậc cuối $L$. Đầu ra: các cấu xạ nâng $\varphi$ và $\varphi'$ ở các bậc $n \leq L$, và một đồng luân $s$ từ $\varphi'$ đến $\varphi$ ở các bậc $n < L$.

1. Với $n = 1, \dots, L$ và mỗi phần tử cơ sở $e$ của $P_n$, giải $d(y) = \varphi_{n-1}(d(e))$ trong $Q_n$, và đặt $\varphi_n(e) = y$. Tìm $\varphi'$ theo cùng cách.
2. Với $n = 0, \dots, L - 1$ và mỗi phần tử cơ sở $e$ của $P_n$, giải $d(y) = \varphi_n(e) - \varphi'_n(e) - s_{n-1}(d(e))$ trong $Q_{n+1}$, và đặt $s_n(e) = y$.
:::

Trong `examples/A10/resl`, bước 2 là một vòng lặp trên các ánh xạ `t[n]` $= \varphi_n - \varphi'_n$.

```go file=examples/A10/resl/resl.go region=homotopy
var s []Map
for n := 0; n < len(t) && n < len(q); n++ {
    var rhs [][]int64
    for j, v := range t[n].Cols {
        if n > 0 {
            v = a.sub(v, a.Apply(s[n-1], p[n-1].Cols[j]), 1)
        }
        rhs = append(rhs, v)
    }
    sol, err := a.Solve(q[n], rhs)
    if err != nil {
        return nil, err
    }
    s = append(s, Map{Rank: len(q[n].Cols), Cols: sol})
}
```

::: check chk:resl-comparison
1. Trong chứng minh, ta dùng việc $P_n$ là xạ ảnh ở đâu, và dùng việc hàng của $Q$ là khớp ở đâu?
2. Hai cấu xạ nâng ở đầu mục này là phép nhân với $3$ và với $1$ trên @eq:resl-over-z4. Tìm $s_n$ với $2 = ds_n + s_{n-1}d$ với mọi $n \geq 0$.
3. Tìm một giải thức xạ ảnh của $\mathbb{Z}$ trên $\mathbb{Z}$ với $P_1 \neq 0$, và một tương đương đồng luân từ nó đến $\mathbb{Z}$.
:::
