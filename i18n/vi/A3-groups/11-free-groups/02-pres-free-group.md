---
title: Nhóm tự do
source: content/A3-groups/11-free-groups/02-pres-free-group.md
source_hash: "435e491a"
translator: agent
reviewed_by: ""
---

Các từ rút gọn theo $a$ và $b$ tạo thành một nhóm: để nhân hai từ, viết từ này nối tiếp từ kia, rồi rút gọn. Nhóm này không thỏa quy tắc nào ngoài sự triệt tiêu một chữ cái với chữ cái đối của nó. Vì vậy mọi quy tắc đúng trong nó đều đúng trong mọi nhóm, và mọi ánh xạ từ $a$ và $b$ vào một nhóm đều mở rộng được thành một đồng cấu.

## Định nghĩa

::: definition def:pres-free-group (Nhóm tự do)
Cho $S$ là một tập. **Nhóm tự do** $F(S)$ trên $S$ là tập các từ rút gọn trong $S$, với phép nhân $u \cdot v = \operatorname{red}(u v)$. Khi $S = \{a_1, \dots, a_k\}$, ta cũng viết $F_k$, và $k$ là hạng của $F_k$.
:::

::: lean def:pres-free-group
:::

::: proposition prop:pres-free-is-group (Nhóm tự do là một nhóm)
$F(S)$ là một nhóm. Phần tử đơn vị của nó là từ rỗng, và nghịch đảo của $x_1 \cdots x_n$ là $x_n^{-1} \cdots x_1^{-1}$.
:::

::: proof
Với các từ rút gọn $u, v, w$, cả $(u \cdot v) \cdot w = \operatorname{red}(\operatorname{red}(u v) w)$ và $u \cdot (v \cdot w) = \operatorname{red}(u \operatorname{red}(v w))$ đều là dạng rút gọn của từ $u v w$. Theo @thm:pres-reduced-unique, chúng bằng nhau. Từ rỗng $1$ thỏa $1 \cdot u = u \cdot 1 = u$. Với $u = x_1 \cdots x_n$, từ $x_1 \cdots x_n x_n^{-1} \cdots x_1^{-1}$ rút gọn về $1$ từ giữa ra ngoài, và từ theo thứ tự kia cũng vậy.
:::

::: lean prop:pres-free-is-group
:::

Ta đồng nhất $s \in S$ với từ $s$ có độ dài 1, để $S \subseteq F(S)$. Khi đó một từ rút gọn $x_1 \cdots x_n$ là tích $x_1 \cdot x_2 \cdots x_n$ trong $F(S)$, nên $S$ sinh ra $F(S)$. Từ đây trở đi, ta bỏ dấu chấm và viết $uv$ cho tích trong $F(S)$.

*Một chữ cái.* Các từ rút gọn theo một chữ cái $a$ là $a^n$ với $n \in \mathbb{Z}$, vì $a$ và $a^{-1}$ không thể cùng xuất hiện trong một từ rút gọn. Phép nhân là $a^m a^n = a^{m+n}$. Vậy $F_1 \cong \mathbb{Z}$, qua $a^n \mapsto n$.

*Hai chữ cái.* Trong $F_2$ các phần tử $ab$ và $ba$ là hai từ rút gọn khác nhau, nên $F_2$ không abel. Phần tử $a$ có cấp vô hạn, và mọi phần tử khác $1$ cũng vậy (@exr:pres-torsion-free).

## Đồ thị Cayley là một cây

Hãy vẽ đồ thị Cayley của $F_2$ với các phần tử sinh $a$ và $b$ (@def:cos-cayley-graph). Mỗi đỉnh $w$ có bốn đỉnh kề $wa$, $wa^{-1}$, $wb$ và $wb^{-1}$. Một đường đi từ $1$ không bao giờ quay ngược lại ngay đọc ra một từ rút gọn, và nó kết thúc ở phần tử mà từ này gọi tên. Hai từ rút gọn khác nhau gọi tên hai phần tử khác nhau. Vậy một đường đi không quay ngược lại không bao giờ trở về một đỉnh nó đã đi qua, và đồ thị không có chu trình. Đồ thị liên thông theo @prop:cos-cayley-connected, nên nó là một cây, như trong @fig:pres-opening. Điều tương tự đúng với $F_k$: đồ thị Cayley của nó là một cây trong đó mỗi đỉnh có $2k$ đỉnh kề.

## Tính chất phổ dụng

::: theorem thm:pres-universal (Tính chất phổ dụng)
Cho $G$ là một nhóm và $f : S \to G$ là một ánh xạ bất kỳ. Có đúng một đồng cấu $\varphi : F(S) \to G$ với $\varphi(s) = f(s)$ với mọi $s \in S$.
:::

::: proof
Mở rộng $f$ lên các chữ cái bởi $f(s^{-1}) = f(s)^{-1}$. Với mọi từ $w = x_1 \cdots x_n$, đặt $\Phi(w) = f(x_1) \cdots f(x_n)$ trong $G$. Một phép rút gọn sơ cấp xóa một cặp $x x^{-1}$ nào đó, và $f(x) f(x^{-1}) = e$ trong $G$, nên nó không làm thay đổi $\Phi(w)$. Do đó $\Phi(w) = \Phi(\operatorname{red}(w))$. Gọi $\varphi$ là $\Phi$ trên các từ rút gọn. Khi đó
$$ \varphi(u v) = \Phi(\operatorname{red}(u v)) = \Phi(u v) = \Phi(u) \Phi(v) = \varphi(u) \varphi(v), $$
nên $\varphi$ là một đồng cấu với $\varphi(s) = f(s)$. Hai đồng cấu trùng nhau trên $S$ thì trùng nhau trên nhóm sinh bởi $S$, tức là trên $F(S)$.
:::

::: lean thm:pres-universal
:::

Định lý nói rằng $F(S)$ không thỏa một hệ thức nào giữa các phần tử của $S$ mà hệ thức đó sai trong một nhóm nào đó. Ví dụ, $a b a^{-1} b^{-1} \neq 1$ trong $F_2$, và nó được gửi tới $(1\ 2)(1\ 3)(1\ 2)(1\ 3) \neq e$ trong $S_3$ khi $a \mapsto (1\ 2)$ và $b \mapsto (1\ 3)$.

::: proposition prop:pres-every-group (Mọi nhóm là nhóm thương của một nhóm tự do)
Cho $G$ là một nhóm sinh bởi một tập con $T$. Khi đó $G \cong F(T)/N$ với một nhóm con chuẩn tắc $N$ nào đó của $F(T)$. Nói riêng, mọi nhóm sinh bởi $k$ phần tử đều là một nhóm thương của $F_k$.
:::

::: proof
Theo @thm:pres-universal, có một đồng cấu $\varphi : F(T) \to G$ với $\varphi(t) = t$. Ảnh của nó là một nhóm con chứa $T$, nên nó là $G$. Theo định lý đẳng cấu thứ nhất (@thm:hom-first-isomorphism), $G \cong F(T)/\ker \varphi$.
:::

::: lean prop:pres-every-group
:::

## Hạng

$F_2$ có đẳng cấu với $F_3$ không? Câu trả lời là không, và việc đếm các đồng cấu chứng minh điều đó.

::: proposition prop:pres-rank (Hạng được xác định tốt)
Nếu $F(S) \cong F(T)$ với các tập hữu hạn $S$ và $T$, thì $|S| = |T|$.
:::

::: proof
Theo @thm:pres-universal, các đồng cấu $F(S) \to \mathbb{Z}/2$ tương ứng với các ánh xạ $S \to \mathbb{Z}/2$, và có $2^{|S|}$ ánh xạ như vậy. Một đẳng cấu $\alpha : F(S) \to F(T)$ cho một song ánh $\psi \mapsto \psi \circ \alpha$ từ các đồng cấu $F(T) \to \mathbb{Z}/2$ tới các đồng cấu $F(S) \to \mathbb{Z}/2$. Vậy $2^{|S|} = 2^{|T|}$ và $|S| = |T|$.
:::

::: lean prop:pres-rank
:::

Một chứng minh thứ hai dùng nhóm abel hóa. Nhóm abel hóa của $F(S)$ là nhóm abel tự do $\mathbb{Z}^{|S|}$ (@exr:pres-abelianize-free), và các nhóm đẳng cấu có các nhóm abel hóa đẳng cấu. Hạng của $\mathbb{Z}^n$ được xác định tốt theo @thm:fab-rank-invariant. Cùng ý tưởng đó chứng tỏ rằng $F_k$ không sinh được bởi ít hơn $k$ phần tử: một nhóm có $m$ phần tử sinh có nhiều nhất $2^m$ đồng cấu tới $\mathbb{Z}/2$.

::: check chk:pres-free-group
1. Tính $(a b^{-1})(b a^2)$ và $(a b)^{-1}$ trong $F_2$.
2. Cho $\varphi : F_2 \to \mathbb{Z}/6$ là đồng cấu với $\varphi(a) = 2$ và $\varphi(b) = 3$. Tìm $\varphi(a^3 b a^{-1} b)$. $\varphi$ có toàn ánh không?
3. Có bao nhiêu đỉnh của đồ thị Cayley của $F_3$ nằm ở khoảng cách 2 từ $1$?
:::
