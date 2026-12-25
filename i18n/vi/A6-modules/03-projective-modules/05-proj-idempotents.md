---
title: Ma trận lũy đẳng
source: content/A6-modules/03-projective-modules/05-proj-idempotents.md
source_hash: "6521bcbb"
translator: agent
reviewed_by: ""
---

## Môđun xạ ảnh dưới dạng ma trận

Một môđun xạ ảnh hữu hạn sinh là một hạng tử trực tiếp của một $R^n$ nào đó, và một hạng tử trực tiếp là ảnh của một tự đồng cấu lũy đẳng. Trên một vành bất kỳ, ta viết các phần tử của $R^n$ dưới dạng hàng. Theo Chương 1 (@thm:lmod-end-free và @sec:lmod-free), các tự đồng cấu của $R^n$ là các ánh xạ $u \mapsto ua$ với $a \in M_n(R)$, và ánh xạ hợp của $u \mapsto ua$ rồi $u \mapsto ub$ là $u \mapsto uab$. Vậy tự đồng cấu $u \mapsto ue$ là lũy đẳng khi và chỉ khi $e^2 = e$ trong $M_n(R)$.

::: theorem thm:proj-idempotent (Môđun xạ ảnh và ma trận lũy đẳng) {lean="none: thư viện này chưa phát biểu các phần 1 và 3"}
Cho $R$ là một vành.

1. Một $R$-môđun trái $P$ là hữu hạn sinh và xạ ảnh khi và chỉ khi $P \cong R^n e = \{ue : u \in R^n\}$ với một $n$ nào đó và một phần tử lũy đẳng $e \in M_n(R)$ nào đó.
2. Với một phần tử lũy đẳng $e \in M_n(R)$, ta có $R^n = R^n e \oplus R^n(1 - e)$.
3. Nếu $e \in M_n(R)$ là lũy đẳng và $f = g^{-1}eg$ với một ma trận khả nghịch $g \in M_n(R)$, thì $f$ là lũy đẳng và $R^n f \cong R^n e$.
:::

::: proof
1. Nếu $P$ được sinh bởi $n$ phần tử và là xạ ảnh, thì dạng 4 của @thm:proj-equivalent cho một tự đồng cấu lũy đẳng của $R^n$ có ảnh đẳng cấu với $P$, và tự đồng cấu đó là $u \mapsto ue$ với $e^2 = e$. Ngược lại, $R^n e$ được sinh bởi các hàng của $e$ và là một hạng tử trực tiếp của $R^n$ theo 2, nên nó là xạ ảnh.

2. Đây là @thm:lmod-summands-idempotents cho phần tử lũy đẳng $u \mapsto ue$.

3. $f^2 = g^{-1}e^2g = f$. Ánh xạ $x \mapsto xg$ biến $R^n e$ vào $R^n f$, vì $ueg = ugf$, và theo cách tương tự $x \mapsto xg^{-1}$ biến $R^n f$ trở lại $R^n e$. Hai ánh xạ này là nghịch đảo của nhau và $R$-tuyến tính.
:::

Trên một vành giao hoán, ta có thể dùng cột thay cho hàng. Khi đó $eR^n = \{ev : v \in R^n\}$ là ảnh của phép lũy đẳng $v \mapsto ev$, và định lý vẫn đúng với $eR^n$ thay cho $R^n e$. Với iđêan $I$ của @sec:proj-ideal, ma trận $e$ của @eq:proj-ideal-idempotent có $eR^2 = \varphi(I) \cong I$.

Chiều ngược lại của 3 không đúng. Nếu $f = g^{-1}eg$, thì $x \mapsto xg$ cũng biến $R^n(1 - e)$ lên $R^n(1 - f)$, nên các phần tử lũy đẳng liên hợp có ảnh đẳng cấu và phần bù đẳng cấu. Hai phần tử lũy đẳng có ảnh đẳng cấu nhưng phần bù không đẳng cấu thì không liên hợp, và @sec:proj-stably-free tìm được một cặp như vậy trong $M_3(R)$ với $R$ là vành các hàm đa thức trên mặt cầu. Ngược lại, $e$ và $f$ liên hợp khi cả $R^n e \cong R^n f$ lẫn $R^n(1 - e) \cong R^n(1 - f)$ (@exr:proj-conjugate).

## Vết và hạng trên một trường

::: proposition prop:proj-trace-rank (Vết của một phần tử lũy đẳng)
Cho $k$ là một trường và $e \in M_n(k)$ là một phần tử lũy đẳng có hạng $r$. Khi đó $e$ liên hợp với $\operatorname{diag}(1, \dots, 1, 0, \dots, 0)$ có $r$ số một, và $\operatorname{tr} e = r \cdot 1$ trong $k$. Hai phần tử lũy đẳng của $M_n(k)$ liên hợp với nhau khi và chỉ khi chúng có cùng hạng.
:::

::: proof
Ta cho ma trận tác động lên cột. Theo 2 của @thm:proj-idempotent cho cột, $k^n = ek^n \oplus (1 - e)k^n$, và $(1 - e)k^n = \ker e$. Trên $ek^n$ ánh xạ $e$ là ánh xạ đồng nhất, vì $e(ev) = ev$, còn trên $\ker e$ nó bằng $0$. Lấy một cơ sở của $ek^n$, gồm $r$ vectơ, rồi tiếp theo là một cơ sở của $\ker e$. Trong cơ sở này $e$ có ma trận $\operatorname{diag}(1, \dots, 1, 0, \dots, 0)$. Vết không đổi qua phép liên hợp, nên $\operatorname{tr} e = r \cdot 1$. Hai phần tử lũy đẳng hạng $r$ đều liên hợp với cùng một ma trận đường chéo, nên chúng liên hợp với nhau. Các ma trận liên hợp có cùng hạng.
:::

::: lean prop:proj-trace-rank
:::

@fig:proj-idempotent minh họa sự phân tích trong chứng minh với $e = \begin{pmatrix} 1 & 1 \\ 0 & 0 \end{pmatrix}$. Trong cơ sở $(1, 0)$, $(1, -1)$, ma trận của nó là $\operatorname{diag}(1, 0)$, có vết $1$ và hạng $1$. Trong đặc số $p$, vết chỉ cho hạng theo modulo $p$: trên $\mathbb{F}_2$, ma trận đơn vị của $M_2(\mathbb{F}_2)$ có vết $0$ và hạng $2$.

::: figure fig:proj-idempotent {fig=a6-proj-idempotent width=0.85}
Phần tử lũy đẳng $e = \begin{pmatrix} 1 & 1 \\ 0 & 0 \end{pmatrix}$ chiếu $k^2$ lên ảnh của nó, là đường thẳng qua $(1, 0)$, dọc theo hạt nhân của nó, là đường thẳng qua $(1, -1)$. Mỗi $v$ tách thành $v = ev + (v - ev)$, nên $k^2 = \operatorname{im} e \oplus \ker e$.
:::

Trên một miền nguyên $R$ có trường các thương $K$, một phần tử lũy đẳng $e \in M_n(R)$ cũng là một phần tử lũy đẳng của $M_n(K)$, và hạng của nó ở đó là một số ta tính được. Với ma trận @eq:proj-ideal-idempotent trên $R = \mathbb{Z}[\sqrt{-5}]$, với $K = \mathbb{Q}(\sqrt{-5})$, vết bằng $1$, nên hạng trên $K$ bằng $1$: iđêan $I$ có hạng $1$, đúng như một iđêan phải có.

## Kiểm tra một phần tử lũy đẳng bằng máy

::: algorithm alg:proj-idempotent (Kiểm tra một ma trận lũy đẳng)
Đầu vào: một ma trận vuông $e$ trên $\mathbb{Z}$, $\mathbb{Q}$ hoặc $\mathbb{Z}[\sqrt{-5}]$. Đầu ra: $e^2 = e$ hay không, và nếu đúng thì vết của $e$ và hạng của nó trên trường các thương.

1. Tính $e^2$ và so sánh với $e$ từng phần tử một. Nếu chúng khác nhau, dừng lại.
2. Trả về tổng các phần tử đường chéo làm vết.
3. Trên $\mathbb{Z}$ hoặc $\mathbb{Q}$, tính hạng trên $\mathbb{Q}$ bằng khử Gauss. Trên $\mathbb{Z}[\sqrt{-5}]$, thay mỗi phần tử $a + b\sqrt{-5}$ bằng khối $2 \times 2$ là $\begin{pmatrix} a & -5b \\ b & a \end{pmatrix}$, tính hạng của kết quả trên $\mathbb{Q}$ rồi chia cho $2$.
:::

::: lean alg:proj-idempotent
:::

Khối ở bước 3 là ma trận của phép nhân với $a + b\sqrt{-5}$ trên $K = \mathbb{Q}(\sqrt{-5})$ trong cơ sở $1$, $\sqrt{-5}$. Vậy ma trận khối là ma trận của $e$ xem như một ánh xạ $\mathbb{Q}$-tuyến tính của $K^n$. Vì $K$ có số chiều $2$ trên $\mathbb{Q}$, hạng của nó trên $\mathbb{Q}$ gấp đôi hạng của $e$ trên $K$. Trường hợp $\mathbb{Z}[\sqrt{-5}]$ trong `examples/A6/projective`:

```go file=examples/A6/projective/projective.go region=idempotent
if !IsIdempotent[Z5](Sqrt5{}, e) {
    return Idempotent[Z5]{}, ErrNotIdempotent
}
tr := Trace[Z5](Sqrt5{}, e)
rank := RankQ(RealForm(e)) / 2
```

Các phép thử kiểm tra bốn phần tử lũy đẳng trên $\mathbb{Q}$, trong đó có $\begin{pmatrix} 1 & 1 \\ 0 & 0 \end{pmatrix}$ và một phần tử hạng $2$ trong $M_3(\mathbb{Q})$, và loại bỏ ma trận có mọi phần tử bằng một. Trên $\mathbb{Z}[\sqrt{-5}]$, chúng kiểm tra rằng ma trận $e$ của @eq:proj-ideal-idempotent là lũy đẳng với vết $1$ và hạng $1$, và rằng $1 - e$ là lũy đẳng hạng $1$. Chúng cũng kiểm tra rằng hàng đầu tiên của $e$ là $-(2, 1 + \sqrt{-5})$, và rằng không có phần tử nào có kích thước nhỏ có chuẩn $2$.

::: check chk:proj-idempotents
1. Chứng tỏ rằng $e = \begin{pmatrix} 2 & -2 \\ 1 & -1 \end{pmatrix}$ là lũy đẳng trên $\mathbb{Q}$, và tìm vết, ảnh và hạt nhân của nó.
2. Ma trận $\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$ có liên hợp trong $M_2(\mathbb{Q})$ với một phần tử lũy đẳng có vết $1$ không?
3. Trên $\mathbb{Z}/6$, ảnh của $u \mapsto ue$ với $e = \operatorname{diag}(3, 1)$ là gì, và nó có tự do không?
:::
