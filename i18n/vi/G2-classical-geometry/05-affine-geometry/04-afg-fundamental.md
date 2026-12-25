---
title: Định lý cơ bản
source: content/G2-classical-geometry/05-affine-geometry/04-afg-fundamental.md
source_hash: "e8ac314d"
translator: agent
reviewed_by: ""
---

Một song ánh afin biến các đường thẳng thành các đường thẳng. Trên $\mathbb{R}$, với số chiều ít nhất là $2$, điều ngược lại cũng đúng.

::: theorem thm:afg-fundamental (Định lý cơ bản của hình học afin) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $n \ge 2$, và cho $f \colon \mathbb{R}^n \to \mathbb{R}^n$ là một song ánh biến mỗi đường thẳng thành một đường thẳng. Khi đó $f$ là afin.
:::

Đây là **định lý cơ bản của hình học afin**. Chứng minh có năm bước.

## Bước 1: không gian con và đường song song

Nghịch đảo $f^{-1}$ cũng biến các đường thẳng thành các đường thẳng: nếu $P'$, $Q'$ nằm trên một đường thẳng $m$ và $P$, $Q$ là các nghịch ảnh của chúng, thì $f(PQ) = m$.

Tiếp theo, cho $S \subseteq \mathbb{R}^n$ là một tập khác rỗng chứa đường thẳng đi qua mỗi hai điểm của nó. Khi đó $S$ là một không gian con afin. Cố định $P \in S$ và cho $W = \{ Q - P : Q \in S \}$. Nếu $w \in W$, điểm $P + tw$ nằm trên đường thẳng qua $P$ và $P + w$, nên $tw \in W$. Nếu $u, w \in W$, các điểm $P + 2u$ và $P + 2w$ thuộc $S$, và trung điểm $P + u + w$ của chúng cũng vậy. Vậy $W$ là một không gian con và $S = P + W$.

Nếu $S$ là một không gian con afin, thì tập $f(S)$ chứa đường thẳng qua $f(X)$ và $f(Y)$ với $X, Y \in S$, vì đường thẳng này là ảnh của đường thẳng $XY$. Vậy $f(S)$ là một không gian con afin. Lấy một dãy $S_0 \subset S_1 \subset \dots \subset S_k = S$ các không gian con afin với $\dim S_i = i$. Các ảnh tạo thành một dãy các không gian con afin phân biệt, và $f(S_0)$ là một điểm, nên $\dim f(S) \ge k$. Điều tương tự đúng với $f^{-1}$, nên $\dim f(S) = \dim S$. Nói riêng, $f$ biến các mặt phẳng thành các mặt phẳng.

Theo @cor:afg-lines-planes, hai đường thẳng phân biệt song song khi và chỉ khi chúng nằm trong một mặt phẳng và không gặp nhau. Ánh xạ $f$ giữ nguyên cả hai tính chất này, nên nó biến các đường thẳng song song thành các đường thẳng song song.

## Bước 2: ánh xạ có tính cộng

Cho $g = \tau \circ f$, trong đó $\tau$ là phép tịnh tiến theo $-f(0)$. Khi đó $g$ biến các đường thẳng thành các đường thẳng và $g(0) = 0$, và chỉ cần chứng minh rằng $g$ tuyến tính. Trước hết ta chứng minh $g(u + v) = g(u) + g(v)$.

Cho $u$ và $v$ độc lập tuyến tính. Khi đó $0$, $u$, $u + v$, $v$ là các đỉnh của một hình bình hành: $u + v$ là điểm mà đường thẳng qua $u$ song song với đường thẳng $0v$ gặp đường thẳng qua $v$ song song với đường thẳng $0u$. Các điểm $0$, $g(u)$, $g(v)$ không nằm trên một đường thẳng, vì $g^{-1}$ biến đường thẳng thành đường thẳng. Vì $g$ giữ nguyên đường thẳng và đường song song, $g(u + v)$ là điểm mà đường thẳng qua $g(u)$ song song với $0\,g(v)$ gặp đường thẳng qua $g(v)$ song song với $0\,g(u)$. Điểm này là $g(u) + g(v)$.

Bây giờ cho $u$ và $v$ phụ thuộc. Nếu $u = 0$ hoặc $v = 0$, không có gì để chứng minh. Nếu không, chọn $w$ nằm ngoài đường thẳng $\mathbb{R} u$, điểm này tồn tại vì $n \ge 2$. Các cặp $u$, $v + w$ và $v$, $w$ độc lập, nên
$$ g(u + v + w) = g(u) + g(v + w) = g(u) + g(v) + g(w) . $$
Cặp $u + v$, $w$ cũng độc lập, trừ khi $u + v = 0$, nên $g(u + v + w) = g(u + v) + g(w)$. Đẳng thức này cũng đúng khi $u + v = 0$, vì $g(0) = 0$. So sánh hai đẳng thức cho $g(u + v) = g(u) + g(v)$.

## Bước 3: một hàm duy nhất của các vô hướng

Cho $v \ne 0$. Ánh xạ $g$ biến đường thẳng $\mathbb{R} v$ qua $0$ thành đường thẳng qua $0$ và $g(v)$, nên $g(tv) = \varphi_v(t) \, g(v)$ với một song ánh $\varphi_v \colon \mathbb{R} \to \mathbb{R}$ thỏa $\varphi_v(0) = 0$ và $\varphi_v(1) = 1$.

Cho $v$ và $w$ độc lập và $t \ne 0$. Đường thẳng qua $tv$ và $tw$ song song với đường thẳng qua $v$ và $w$, hoặc trùng với nó khi $t = 1$. Vậy $g(tv) - g(tw) = \varphi_v(t) g(v) - \varphi_w(t) g(w)$ là một bội của $g(v) - g(w)$. Các vectơ $g(v)$ và $g(w)$ độc lập, nên $\varphi_v(t) = \varphi_w(t)$. Nếu $v$ và $w$ phụ thuộc, hãy so sánh cả hai với một vectơ thứ ba độc lập với chúng. Vậy mọi $\varphi_v$ là cùng một hàm $\varphi$.

Theo Bước 2, $\varphi(s + t) g(v) = g(sv + tv) = \bigl(\varphi(s) + \varphi(t)\bigr) g(v)$. Với $t \ne 0$, $g(stv) = \varphi(s) g(tv) = \varphi(s) \varphi(t) g(v)$, và cũng có $g(stv) = \varphi(st) g(v)$. Vậy $\varphi$ là một song ánh với
$$ \varphi(s + t) = \varphi(s) + \varphi(t) , \qquad \varphi(st) = \varphi(s) \varphi(t) , $$
tức là một [[automorphism|tự đẳng cấu]] của trường $\mathbb{R}$.

## Bước 4: các tự đẳng cấu trường của các số thực

::: lemma lem:afg-real-automorphism (Các tự đẳng cấu của trường số thực)
Tự đẳng cấu duy nhất của trường $\mathbb{R}$ là ánh xạ đồng nhất.
:::

::: proof
Cho $\varphi$ là một tự đẳng cấu. Khi đó $\varphi(1) = 1$, và tính cộng cho $\varphi(k) = k$ với mỗi số nguyên $k$ và $\varphi(p/q) = p/q$ với mỗi số hữu tỉ. Nếu $s \ge 0$, thì $s = r^2$ với một số thực $r$, và $\varphi(s) = \varphi(r)^2 \ge 0$. Vậy $s \le t$ kéo theo $\varphi(s) \le \varphi(t)$. Với một số thực $x$ và các số hữu tỉ $a < x < b$, điều này cho $a \le \varphi(x) \le b$. Vì $a$ và $b$ có thể gần $x$ tùy ý, $\varphi(x) = x$.
:::

::: lean lem:afg-real-automorphism
:::

## Bước 5: kết thúc chứng minh

Theo Bước 3 và 4, $g(tv) = t g(v)$ với mọi $t$ và $v$, và theo Bước 2, $g$ có tính cộng. Vậy $g$ tuyến tính, và $f$ là afin. Điều này chứng minh @thm:afg-fundamental.

## Khi định lý không đúng

Với $n = 1$, mỗi song ánh biến đường thẳng duy nhất thành chính nó, và $x \mapsto x^3$ không afin. Trên $\mathbb{C}$, ánh xạ $(z_1, z_2) \mapsto (\bar z_1, \bar z_2)$ biến các đường thẳng thành các đường thẳng, vì $\overline{P + t v} = \bar P + \bar t \bar v$, nhưng nó không $\mathbb{C}$-tuyến tính. Ở đây Bước 4 không đúng: phép liên hợp là một tự đẳng cấu trường của $\mathbb{C}$ khác ánh xạ đồng nhất.

Cho $F$ là một trường có ít nhất ba phần tử và $n \ge 2$. Cùng kế hoạch đó chứng minh rằng một song ánh của $F^n$ biến đường thẳng thành đường thẳng có dạng $x \mapsto M \varphi(x) + t$ [@berger1987, Chapter 2]. Ở đây $\varphi$ là một tự đẳng cấu của $F$, áp dụng cho từng tọa độ. Một ánh xạ như vậy là [nửa afin]{.idx}. Với trường $\mathbb{F}_2$, định lý không đúng: mỗi đường thẳng có hai điểm, nên mỗi song ánh biến đường thẳng thành đường thẳng. $24$ song ánh của $\mathbb{F}_2^2$ đều là afin, nhưng chỉ $8 \cdot 168 = 1344$ trong số $8! = 40320$ song ánh của $\mathbb{F}_2^3$ là afin. @exr:afg-f2-bijections tìm chỗ chứng minh bị hỏng.

::: check chk:afg-fundamental
1. Ánh xạ $(x, y) \mapsto (x^3, y)$ của $\mathbb{R}^2$ có biến đường thẳng thành đường thẳng không?
2. Trong Bước 1, vì sao $f(S_0) \subset f(S_1) \subset \dots$ cho $\dim f(S) \ge k$?
3. Hãy nêu một song ánh của $\mathbb{R}^2$ biến mỗi đường thẳng qua $0$ thành một đường thẳng qua $0$, nhưng không afin.
:::
