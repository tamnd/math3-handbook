---
title: "Độ dài"
source: content/A9-lie-algebras/08-weyl-group/04-wgrp-length.md
source_hash: "680b0b6d"
translator: agent
reviewed_by: ""
---

Một phần tử của $W$ là một tích của các phép phản xạ đơn theo nhiều cách. Một tích như vậy có thể ngắn đến mức nào, và làm sao ta thấy được điều này mà không phải tìm kiếm?

## Các từ

Một từ là một dãy hữu hạn $(i_1, \dots, i_k)$ các chỉ số từ $1$ đến $\ell$. Tích của nó là $s_{i_1}s_{i_2}\cdots s_{i_k}$, và trên một vectơ chữ cái cuối $s_{i_k}$ của nó tác động trước. Theo @thm:wgrp-generated mọi $w \in W$ là tích của một từ.

::: definition def:wgrp-length (Độ dài)
Theo định nghĩa, **độ dài trong nhóm Weyl** của $w \in W$ là số $k$ nhỏ nhất sao cho $w$ là một tích của $k$ phép phản xạ đơn. Ta viết $\ell(w)$. Một từ ngắn nhất của $w$ là một từ với $\ell(w)$ chữ cái và với tích $w$.
:::

::: lean def:wgrp-length
:::

Độ dài phụ thuộc vào cơ sở nghiệm. Ta có $\ell(w) = 0$ chỉ với $w = e$, và $\ell(w) = 1$ đúng với các phép phản xạ đơn. Từ theo thứ tự ngược lại cho $w^{-1}$, nên $\ell(w^{-1}) = \ell(w)$.

Mỗi phép phản xạ có định thức $-1$. Vậy $\det w = (-1)^k$ với mọi từ của $w$ có $k$ chữ cái, và độ dài của mọi từ của $w$ có cùng tính chẵn lẻ. Phép nhân với một phép phản xạ đơn làm $\ell$ thay đổi nhiều nhất là $1$ và làm thay đổi tính chẵn lẻ. Vậy $\ell(ws_i)$ là $\ell(w) + 1$ hoặc $\ell(w) - 1$.

Độ dài là một khoảng cách trong một [[cayley-graph|đồ thị Cayley]] (@def:cos-cayley-graph). Vẽ một đỉnh cho mỗi phần tử của $W$, và một đường nối giữa $w$ và $ws_i$ với mỗi $i$. Khi đó $\ell(w)$ là số nhỏ nhất các đường nối từ $e$ đến $w$ (@fig:wgrp-cayley-a2).

::: figure fig:wgrp-cayley-a2 {fig=a9-wgrp-cayley-a2 width=0.5}
Đồ thị Cayley của $W(A_2)$ là một hình lục giác. Một đường liền nét đậm nối $w$ và $ws_1$, và một đường đứt nét mảnh nối $w$ và $ws_2$. Số các phần tử ở khoảng cách $0$, $1$, $2$, $3$ từ $e$ là $1$, $2$, $2$, $1$.
:::

## Các nghiệm trở thành âm

Với $w \in W$ cho
$$ \operatorname{Inv}(w) = \{\beta \in \Phi^+ : w\beta \in \Phi^-\} , \qquad n(w) = \lvert\operatorname{Inv}(w)\rvert . $$ {#eq:wgrp-inversions}
Chẳng hạn $\operatorname{Inv}(s_i) = \{\alpha_i\}$, theo @lem:wgrp-simple-permutes. @fig:wgrp-inversions cho thấy một tập với hai phần tử.

::: figure fig:wgrp-inversions {fig=a9-wgrp-inversions width=1}
(a) Các nghiệm dương của $A_2$. (b) Ảnh của chúng qua $w = s_1s_2$. Hai nghiệm vẽ đậm, $\alpha_2$ và $\alpha_1 + \alpha_2$, đi đến $-\alpha_1 - \alpha_2$ và $-\alpha_1$, nên chúng lập thành $\operatorname{Inv}(w)$. Nghiệm thứ ba $\alpha_1$ đi đến $\alpha_2$. Đường đứt nét ngăn cách các nghiệm dương với các nghiệm âm.
:::

Điều gì xảy ra khi ta nhân $w$ ở bên phải với $s_i$? Ánh xạ $s_i$ hoán vị các nghiệm dương $\beta \neq \alpha_i$. Với một nghiệm như vậy $ws_i(\beta) = w(s_i\beta)$, nên $\beta \in \operatorname{Inv}(ws_i)$ khi và chỉ khi $s_i\beta \in \operatorname{Inv}(w)$. Còn $ws_i(\alpha_i) = -w\alpha_i$, nên $\alpha_i$ thuộc đúng một trong hai tập. Điều này cho
$$ n(ws_i) = \begin{cases} n(w) + 1 & \text{nếu } w\alpha_i \in \Phi^+ , \\ n(w) - 1 & \text{nếu } w\alpha_i \in \Phi^- . \end{cases} $$ {#eq:wgrp-step}
Trong trường hợp thứ nhất $\operatorname{Inv}(ws_i) = s_i\operatorname{Inv}(w) \cup \{\alpha_i\}$. Vì $n(e) = 0$, một tích của $k$ phép phản xạ đơn có $n(w) \leq k$. Vậy $n(w) \leq \ell(w)$.

## Xóa các chữ cái

::: lemma lem:wgrp-deletion (Điều kiện xóa) {lean="none: Mathlib has Coxeter systems, but does not make the Weyl group of a root system one"}
Cho $w = s_{i_1}s_{i_2}\cdots s_{i_k}$.

1. Nếu $w\alpha_j \in \Phi^-$ với một nghiệm đơn $\alpha_j$, thì $ws_j$ là tích của từ $(i_1, \dots, i_k)$ sau khi bỏ đi một chữ cái.
2. Nếu $n(w) < k$, thì $w$ là tích của từ $(i_1, \dots, i_k)$ sau khi bỏ đi hai chữ cái. Nói riêng điều này đúng nếu từ đó không phải là một từ ngắn nhất của $w$.
:::

::: proof
1. Theo dõi nghiệm $\alpha_j$ qua từ này từ phải sang trái: đặt $\beta_k = \alpha_j$ và $\beta_{a-1} = s_{i_a}\beta_a$ với $a = k, \dots, 1$. Khi đó $\beta_k$ dương và $\beta_0 = w\alpha_j$ âm. Vậy có $a$ sao cho $\beta_a$ dương và $\beta_{a-1} = s_{i_a}\beta_a$ âm. Theo @lem:wgrp-simple-permutes điều này chỉ xảy ra với $\beta_a = \alpha_{i_a}$. Cho $u = s_{i_{a+1}}\cdots s_{i_k}$. Khi đó $u\alpha_j = \beta_a = \alpha_{i_a}$, và phần 3 của @prop:wgrp-finite cho $us_ju^{-1} = s_{i_a}$, nên $s_{i_a}u = us_j$. Vậy
$$ ws_j = s_{i_1}\cdots s_{i_{a-1}}\, s_{i_a}u\, s_j = s_{i_1}\cdots s_{i_{a-1}}\, us_js_j = s_{i_1}\cdots s_{i_{a-1}}\, s_{i_{a+1}}\cdots s_{i_k} , $$ {#eq:wgrp-exchange}
chính là từ đó không có chữ cái $i_a$ của nó.

2. Cho $w_b = s_{i_1}\cdots s_{i_b}$ với $0 \leq b \leq k$. Theo @eq:wgrp-step số $n(w_b)$ thay đổi $1$ ở mỗi bước. Nó bắt đầu ở $0$ và kết thúc ở $n(w) < k$, nên nó không tăng ở mọi bước. Vậy có $b$ với $w_{b-1}\alpha_{i_b} \in \Phi^-$. Theo phần 1, $w_b = w_{b-1}s_{i_b}$ là tích của $(i_1, \dots, i_{b-1})$ sau khi bỏ đi một chữ cái. Thêm $i_{b+1}, \dots, i_k$ vào cuối: tích là $w$, và thiếu hai chữ cái. Nếu từ đó không phải là một từ ngắn nhất, thì $n(w) \leq \ell(w) < k$.
:::

Phần 1 được gọi là tính chất trao đổi. Ta có thể viết nó thành $w = s_{i_1}\cdots s_{i_{a-1}}s_{i_{a+1}}\cdots s_{i_k}s_j$. Chữ cái mới $j$ ở cuối thay cho chữ cái $i_a$ trong từ.

::: example ex:wgrp-shorten (Rút ngắn một từ)
Trong $A_2$ lấy từ $s_2s_1s_2s_1$. Theo dõi $n$ bằng @eq:wgrp-step. Ta có $s_2(\alpha_1) = \alpha_1 + \alpha_2$ và $s_2s_1(\alpha_2) = s_2(\alpha_1 + \alpha_2) = \alpha_1$, nên $n$ là $1$, $2$, $3$ sau ba chữ cái. Khi đó $s_2s_1s_2(\alpha_1) = s_2s_1(\alpha_1 + \alpha_2) = s_2(\alpha_2) = -\alpha_2$ là âm, nên $b = 4$. Ta theo dõi $\alpha_1$ từ bên phải: $\alpha_1 \mapsto \alpha_1 + \alpha_2 \mapsto \alpha_2 \mapsto -\alpha_2$. Dấu thay đổi ở chữ cái đầu của từ, nên $a = 1$. Ta bỏ chữ cái thứ nhất và thứ tư và được $s_2s_1s_2s_1 = s_1s_2$.
:::

## Công thức độ dài

::: proposition prop:wgrp-length-inversions (Độ dài và nghịch thế) {lean="none: needs the Weyl group as a Coxeter system with its length, which Mathlib does not give for root systems"}
Cho $w \in W$.

1. $\ell(w) = n(w)$: độ dài là số các nghiệm dương mà $w$ gửi đến các nghiệm âm.
2. $\ell(ws_i) = \ell(w) + 1$ nếu $w\alpha_i$ dương, và $\ell(ws_i) = \ell(w) - 1$ nếu $w\alpha_i$ âm.
3. Nếu $(i_1, \dots, i_k)$ là một từ ngắn nhất của $w$, thì $\operatorname{Inv}(w)$ gồm $k$ nghiệm $s_{i_k}s_{i_{k-1}}\cdots s_{i_{a+1}}(\alpha_{i_a})$ với $1 \leq a \leq k$.
:::

::: proof
1. Ta biết rằng $n(w) \leq \ell(w)$. Nếu $n(w) < \ell(w)$, thì @lem:wgrp-deletion bỏ hai chữ cái khỏi một từ ngắn nhất của $w$ và để lại tích $w$. Đây là một mâu thuẫn.

2. Đây là phần 1 cùng với @eq:wgrp-step.

3. Cho $w_b = s_{i_1}\cdots s_{i_b}$. Vì $n(w) = k$, số $n(w_b)$ tăng ở mỗi bước trong $k$ bước. Vậy $\operatorname{Inv}(w_b) = s_{i_b}\operatorname{Inv}(w_{b-1}) \cup \{\alpha_{i_b}\}$ với $1 \leq b \leq k$. Quy nạp theo $b$ cho danh sách ứng với $w_b$, và $b = k$ là khẳng định.
:::

Vậy $\ell(w) \leq N$ với mọi $w$. Để tìm một độ dài ta không cần tìm kiếm.

::: algorithm alg:wgrp-length (Độ dài của một phần tử)
Đầu vào: một từ với tích $w$, và các nghiệm dương cho bằng các hệ số của chúng theo $\Delta$. Đầu ra: $\ell(w)$.

1. Với mỗi nghiệm dương $\beta$ áp dụng các chữ cái của từ vào $\beta$, chữ cái cuối trước.
2. Trả về số các $\beta$ mà ảnh có một hệ số âm.
:::

```go file=examples/A9/weyl/weyl.go region=length
for _, b := range pos {
    if Negative(Apply(a, word, b)) {
        n++
    }
}
```

Trong $A_n$ công thức nói về các hoán vị. Các nghiệm dương là $\varepsilon_i - \varepsilon_j$ với $i < j$, và $w(\varepsilon_i - \varepsilon_j) = \varepsilon_{w(i)} - \varepsilon_{w(j)}$. Vậy $\ell(w)$ là số các cặp $i < j$ với $w(i) > w(j)$, tức là các nghịch thế của hoán vị. Với hoán vị $3142$ các cặp giá trị sai thứ tự là $31$, $32$ và $42$, nên độ dài là $3$.

@fig:wgrp-length-a3 cho thấy các số $1, 3, 5, 6, 5, 3, 1$ phần tử ứng với mỗi độ dài trong $W(A_3)$. Để đếm chúng trong một kiểu khác, hãy chạy @alg:wgrp-orbit từ điểm có $p_j = 1$ với mọi $j$. Mục tiếp theo chứng tỏ rằng quỹ đạo này có một điểm cho mỗi phần tử của $W$. Số bước đến điểm $wv$ là $\ell(w)$.

::: figure fig:wgrp-length-a3 {fig=a9-wgrp-length-a3 width=1}
$24$ phần tử của $W(A_3) = S_4$ xếp thành hàng theo độ dài, mỗi phần tử viết thành danh sách $w(1)w(2)w(3)w(4)$. Độ dài ở bên trái, và số các phần tử có độ dài này ở bên phải. $36$ đường nối $w$ và $ws_i$; bước này đổi chỗ hai vị trí kề nhau của danh sách.
:::

::: check chk:wgrp-length
1. Tìm độ dài của $s_1s_2s_1s_2s_1$ trong $W(B_2)$ và trong $W(A_2)$.
2. Hoán vị $w = 4231$ là một phép chuyển vị trong $S_4$. Độ dài của nó là bao nhiêu?
3. Cho $\ell(w) = 5$ và $w\alpha_1 \in \Phi^-$. $\ell(ws_1)$ và $\ell(w^{-1})$ là bao nhiêu? $w$ có một từ ngắn nhất kết thúc bằng $s_1$ hay không?
:::
