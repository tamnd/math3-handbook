---
title: Liên thông Galois
source: content/F6-category-theory/06-adjunctions/06-adj-galois.md
source_hash: "6005b05c"
translator: agent
reviewed_by: ""
---

Các phép liên hợp giữa các tập sắp thứ tự bộ phận là các phép liên hợp đơn giản nhất, và chúng có trước lý thuyết phạm trù. Trong một tập sắp thứ tự bộ phận, giữa hai vật có nhiều nhất một cấu xạ, nên tính tự nhiên trong @def:adj-adjunction tự động đúng, và các đẳng thức tam giác cũng đúng. Một phép liên hợp giữa các tập sắp thứ tự bộ phận là một điều kiện trên hai ánh xạ đơn điệu, không cần thêm dữ liệu nào.

::: definition def:adj-galois (Liên thông Galois)
Cho $P$ và $Q$ là các [[partial-order|tập sắp thứ tự bộ phận]]. Một **liên thông Galois** giữa $P$ và $Q$ là một cặp ánh xạ đơn điệu $f \colon P \to Q$ và $g \colon Q \to P$ sao cho
$$ f(x) \le y \iff x \le g(y) $$ {#eq:adj-galois}
với mọi $x \in P$ và $y \in Q$. Ta gọi $f$ là liên hợp dưới và $g$ là liên hợp trên. Một số sách dùng các ánh xạ $f$ và $g$ đảo ngược thứ tự, với $y \le f(x) \iff x \le g(y)$. Một cặp như vậy là một liên thông Galois giữa $P$ và tập sắp thứ tự đối $Q^{\mathrm{op}}$.
:::

::: lean def:adj-galois
:::

Một liên thông Galois là một phép liên hợp $f \dashv g$ giữa các phạm trù ứng với $P$ và $Q$. Đơn vị nói rằng $x \le g(f(x))$, và đối đơn vị nói rằng $f(g(y)) \le y$. Sau đây là ba ví dụ.

1. *Phần nguyên và phần nguyên trên.* Cho $i \colon \mathbb{Z} \to \mathbb{R}$ là phép bao hàm. Với $n \in \mathbb{Z}$ và $r \in \mathbb{R}$, $n \le r$ khi và chỉ khi $n \le \lfloor r \rfloor$, và $r \le n$ khi và chỉ khi $\lceil r \rceil \le n$. Vậy $\lceil - \rceil \dashv i \dashv \lfloor - \rfloor$.
2. *Ảnh.* Với một ánh xạ giữa các tập $f \colon X \to Y$, $f_\ast \dashv f^\ast \dashv \forall_f$, như trong @sec:adj-gallery.
3. *Bao đóng.* Cho $X$ là một không gian tôpô, cho $\mathcal{F}$ là tập sắp thứ tự bộ phận các tập đóng của nó và cho $j \colon \mathcal{F} \to \mathcal{P}(X)$ là phép bao hàm. Với một tập con $A$ và một tập đóng $C$, $\overline{A} \subseteq C$ khi và chỉ khi $A \subseteq C$, vì $\overline{A}$ là tập đóng nhỏ nhất chứa $A$. Vậy bao đóng là liên hợp trái của $j$.

Hai liên thông cổ điển đảo ngược thứ tự. Cho $k$ là một trường. Với một tập $S$ các đa thức trong $k[x_1, \dots, x_n]$, cho $V(S) \subseteq k^n$ là tập các không điểm chung của chúng, và với một tập $A \subseteq k^n$, cho $I(A)$ là tập các đa thức triệt tiêu trên $A$. Khi đó $A \subseteq V(S)$ khi và chỉ khi $S \subseteq I(A)$. Cả hai điều kiện đều nói rằng mỗi đa thức của $S$ triệt tiêu tại mỗi điểm của $A$. Tương tự, cho $L/K$ là một mở rộng trường, $E$ là một trường trung gian và $H$ là một nhóm các tự đẳng cấu của $L$ trên $K$. Khi đó $E$ nằm trong trường cố định của $H$ khi và chỉ khi mỗi phần tử của $H$ cố định $E$. Đây là liên thông của lý thuyết Galois, mà A5 nghiên cứu, và nó đã đặt tên cho khái niệm này.

## Các phần tử đóng

::: proposition prop:adj-galois-closure (Các phần tử đóng của một liên thông Galois)
Cho $f \colon P \to Q$ và $g \colon Q \to P$ là một liên thông Galois, và cho $c = g \circ f$.

1. $f \circ g \circ f = f$ và $g \circ f \circ g = g$.
2. $c$ đơn điệu, $x \le c(x)$ và $c(c(x)) = c(x)$ với mỗi $x$.
3. Các phần tử $x$ với $c(x) = x$ chính là các phần tử $g(y)$. Các phần tử $y$ với $f(g(y)) = y$ chính là các phần tử $f(x)$. Các ánh xạ $f$ và $g$ thu hẹp thành các đẳng cấu thứ tự nghịch đảo nhau giữa hai tập này.
4. $g(y)$ là $x$ lớn nhất với $f(x) \le y$, và $f(x)$ là $y$ nhỏ nhất với $x \le g(y)$. Vậy mỗi ánh xạ trong $f$ và $g$ xác định ánh xạ kia.
:::

::: proof
1. Đơn vị tại $g(y)$ cho $g(y) \le g(f(g(y)))$. Đối đơn vị cho $f(g(y)) \le y$, và $g$ đơn điệu, nên $g(f(g(y))) \le g(y)$. Do đó $g \circ f \circ g = g$. Tương tự, $f(x) \le f(g(f(x)))$ vì $f$ đơn điệu và $x \le g(f(x))$, và $f(g(f(x))) \le f(x)$ theo đối đơn vị tại $f(x)$.
2. $c$ là hợp thành của các ánh xạ đơn điệu, $x \le c(x)$ là đơn vị, và $c(c(x)) = g(f(g(f(x)))) = g(f(x))$ theo phần 1.
3. Nếu $c(x) = x$ thì $x = g(f(x))$ nằm trong ảnh của $g$. Ngược lại $c(g(y)) = g(y)$ theo phần 1. Phát biểu thứ hai cũng vậy, với $f$ và $g$ đổi chỗ cho nhau. Với một $x$ đóng, $g(f(x)) = x$, và với $y = f(x')$, $f(g(y)) = y$. Vậy $f$ và $g$ là các song ánh nghịch đảo nhau giữa hai tập, và cả hai đều đơn điệu.
4. Theo @eq:adj-galois, tập các $x$ với $f(x) \le y$ là tập các $x$ với $x \le g(y)$, và phần tử lớn nhất của nó là $g(y)$. Phát biểu thứ hai cũng vậy.
:::

::: lean prop:adj-galois-closure
:::

Theo phần 4, một ánh xạ đơn điệu có nhiều nhất một liên hợp trên và nhiều nhất một liên hợp dưới, và đó là @thm:adj-unique cho các tập sắp thứ tự bộ phận. Trong một tập sắp thứ tự bộ phận, một giới hạn là một cận dưới lớn nhất và một đối giới hạn là một cận trên nhỏ nhất. Vậy @thm:adj-preserves-limits nói rằng một liên hợp dưới bảo toàn mọi cận trên nhỏ nhất tồn tại, và một liên hợp trên bảo toàn mọi cận dưới lớn nhất. Chẳng hạn, $f^\ast$ bảo toàn hợp và giao, vì nó có liên hợp ở cả hai phía, còn $f_\ast$ bảo toàn hợp nhưng không nhất thiết bảo toàn giao. Với các dàn đầy đủ, mệnh đề đảo đúng, không cần điều kiện về kích thước.

::: proposition prop:adj-galois-meets (Liên hợp giữa các dàn đầy đủ)
Cho $P$ và $Q$ là các dàn đầy đủ, và cho $g \colon Q \to P$ là một ánh xạ đơn điệu bảo toàn mọi cận dưới lớn nhất. Khi đó $g$ có liên hợp dưới
$$ f(x) = \bigwedge \{ y \in Q : x \le g(y) \} . $$
:::

::: proof
Đặt $T_x = \{ y : x \le g(y) \}$. Vì $g$ bảo toàn cận dưới lớn nhất, $g(f(x)) = \bigwedge_{y \in T_x} g(y)$, và $x$ là một cận dưới của các phần tử này, nên $x \le g(f(x))$. Nếu $f(x) \le y$ thì $x \le g(f(x)) \le g(y)$. Nếu $x \le g(y)$ thì $y \in T_x$, nên $f(x) \le y$. Ánh xạ $f$ đơn điệu, vì $x \le x'$ cho $T_{x'} \subseteq T_x$.
:::

::: lean prop:adj-galois-meets
:::

Bao đóng của một không gian là một ví dụ. Các tập đóng của $X$ tạo thành một dàn đầy đủ, phép bao hàm $j$ bảo toàn giao, và công thức cho $\overline{A}$ là giao của các tập đóng chứa $A$. Khi đó @prop:adj-galois-closure cho hai trong các tiên đề Kuratowski của G1, @thm:tsp-closure-axioms, cụ thể là $A \subseteq \overline{A}$ và $\overline{\overline{A}} = \overline{A}$, và cả $\overline{A} \subseteq \overline{B}$ với $A \subseteq B$. Hai tiên đề còn lại đúng vì $\varnothing$ là tập đóng và hợp của hai tập đóng là tập đóng. Các phần tử đóng của $\mathcal{P}(X)$ là các tập đóng. @fig:adj-closure cho thấy điều này với một không gian có ba điểm.

::: figure fig:adj-closure {fig=f6-adj-closure width=0.85}
Bao đóng Kuratowski của các tập con của một không gian $3$ điểm, xem như một toán tử bao đóng. Không gian $X = \{1, 2, 3\}$ có các tập mở $\varnothing$, $\{1\}$, $\{1, 2\}$ và $X$, nên các tập đóng của nó là $X$, $\{2, 3\}$, $\{3\}$ và $\varnothing$. Trái: các tập con của $X$ theo biểu đồ Hasse của chúng, với các tập đóng được đánh dấu. Phải: mỗi tập con $A$, ở bên trái, có một mũi tên tới bao đóng $\operatorname{cl}(A)$ của nó, ở bên phải. Bao đóng là liên hợp trái của phép bao hàm các tập đóng vào tập mọi tập con: $\operatorname{cl}(A) \subseteq C$ khi và chỉ khi $A \subseteq C$, với mỗi tập đóng $C$. Chương trình tính $\operatorname{cl}(A)$ là tập đóng nhỏ nhất chứa $A$, kiểm tra phép liên hợp với mọi cặp, và kiểm tra rằng $\operatorname{cl}$ đơn điệu, có tính mở rộng và lũy đẳng, với $\operatorname{cl}(\varnothing) = \varnothing$ và $\operatorname{cl}(A \cup B) = \operatorname{cl}(A) \cup \operatorname{cl}(B)$.
:::

Với ảnh của một ánh xạ $f \colon X \to Y$, các tập con đóng của $X$ là các tập $f^{-1}(B)$, tức các hợp của những thớ trọn vẹn. Các tập con đóng của $Y$ là các tập $f(A)$, tức các tập con của ảnh của $f$. Phần 3 của @prop:adj-galois-closure nói rằng hai họ này tương ứng với nhau, và @fig:adj-galois cho thấy chúng với một ánh xạ từ ba điểm tới ba điểm. Trong lý thuyết Galois, phần 3 là nửa đầu của định lý chính: các nhóm con đóng tương ứng với các trường trung gian đóng. Nửa sau nói rằng với một mở rộng Galois hữu hạn, mọi nhóm con và mọi trường trung gian đều đóng.

::: figure fig:adj-galois {fig=f6-adj-galois width=0.85}
Một liên thông Galois giữa hai tập sắp thứ tự bộ phận hữu hạn, với các phần tử đóng được đánh dấu. Ánh xạ $f \colon \{1, 2, 3\} \to \{a, b, c\}$ với $f(1) = f(2) = a$ và $f(3) = b$ cho ảnh trực tiếp $f_\ast$ từ các tập con của $\{1, 2, 3\}$ tới các tập con của $\{a, b, c\}$, và nghịch ảnh $f^\ast$ theo chiều ngược lại. Mỗi tập lũy thừa được vẽ theo biểu đồ Hasse của nó, với các phép bao hàm đi lên. $f_\ast$ là liên hợp trái của $f^\ast$. Các tập được đánh dấu ở bên trái là các $A$ với $f^\ast f_\ast (A) = A$, và các tập được đánh dấu ở bên phải là các $B$ với $f_\ast f^\ast (B) = B$. Chương trình kiểm tra rằng $f_\ast(A) \subseteq B$ khi và chỉ khi $A \subseteq f^\ast(B)$, với cả $64$ cặp, và rằng mỗi bên có $4$ tập được đánh dấu. Nó cũng kiểm tra rằng $f_\ast$ là một song ánh từ các tập được đánh dấu ở bên trái tới các tập được đánh dấu ở bên phải, với nghịch đảo $f^\ast$.
:::

## Tính liên hợp của các ánh xạ đơn điệu

Phần 4 của @prop:adj-galois-closure là một thuật toán. Với các tập sắp thứ tự bộ phận hữu hạn, gói `galois` lưu một tập sắp thứ tự bộ phận bằng quan hệ thứ tự của nó, một bảng `Leq` các giá trị boolean, và lưu một ánh xạ đơn điệu bằng danh sách các giá trị của nó. Hàm `LeftAdjoint` tìm phần tử nhỏ nhất của mỗi tập $\{ y : x \le G(y) \}$, và `RightAdjoint` tìm phần tử lớn nhất của mỗi tập $\{ x : F(x) \le y \}$.

::: algorithm alg:adj-galois (Liên hợp dưới của một ánh xạ đơn điệu giữa các tập sắp thứ tự bộ phận hữu hạn)
1. với mỗi $x \in P$
2. | cho $\ell$ là phần tử đầu tiên của $T_x = \{ y \in Q : x \le G(y) \}$, và với mỗi $y \in T_x$ đến sau mà $y \le \ell$, đặt $\ell = y$; nếu $T_x$ rỗng, dừng: không có liên hợp dưới
3. | nếu có $y \in T_x$ với $\ell \not\le y$, dừng: $T_x$ không có phần tử nhỏ nhất và không có liên hợp dưới
4. | đặt $F(x) = \ell$
5. kiểm tra @eq:adj-galois với mọi $x$ và $y$; nếu nó không đúng thì $G$ không đơn điệu và không có liên hợp dưới
:::

::: lean alg:adj-galois
:::

Bước 2 duyệt qua $Q$ một lần và giữ một ứng viên. Nếu $T_x$ có phần tử nhỏ nhất thì ứng viên trở thành phần tử này khi vòng lặp gặp nó, và sau đó không đổi. Bước 3 kiểm tra rằng ứng viên nằm dưới mọi phần tử của $T_x$. Mỗi bước tốn $O(|Q|)$ phép so sánh cho mỗi $x$, và bước 5 tốn $O(|P| \, |Q|)$, nên cả thuật toán tốn thời gian $O(|P| \, |Q|)$. Đây là vòng lặp.

```go file=examples/F6/galois/galois.go region=left
for x := 0; x < P.N; x++ {
    least := -1
    for y := 0; y < Q.N; y++ {
        if !P.Leq[x][G[y]] {
            continue // y is not in the set {y : x ≤ G(y)}
        }
        if least == -1 || Q.Leq[y][least] {
            least = y
        }
    }
    if least == -1 {
        return nil, false // the set is empty
    }
    for y := 0; y < Q.N; y++ {
        if P.Leq[x][G[y]] && !Q.Leq[least][y] {
            return nil, false // the set has no least element
        }
    }
    F[x] = least
}
if !IsGalois(P, Q, F, G) {
    return nil, false // G is not monotone
}
```

Hàm `Closure` trả về toán tử bao đóng $c = G \circ F$ và danh sách các phần tử đóng của nó.

```go file=examples/F6/galois/galois.go region=closure
c = make([]int, len(F))
for x := range F {
    c[x] = G[F[x]]
    if c[x] == x {
        closed = append(closed, x)
    }
}
```

Các phép thử kiểm tra ba ví dụ của mục này. `TestFloor` lấy các số nguyên từ $-5$ đến $5$ và các phần tư $k/4$ từ $-5$ đến $5$, xem như hai xích. Nó tìm phần nguyên làm liên hợp trên và phần nguyên trên làm liên hợp dưới của phép bao hàm. `TestImages` lấy $300$ ánh xạ ngẫu nhiên giữa các tập có nhiều nhất $4$ phần tử, và tìm $f_\ast$ và $\forall_f$ làm hai liên hợp của $f^\ast$. `TestKuratowski` lấy từng tôpô trong $29$ tôpô trên $3$ điểm, tìm bao đóng làm liên hợp dưới của phép bao hàm các tập đóng, và kiểm tra các tiên đề Kuratowski. `TestFixedPoints` kiểm tra phần 3 của @prop:adj-galois-closure với các ánh xạ ngẫu nhiên. `TestNoAdjoint` kiểm tra rằng trên xích $0 < 1 < 2$, ánh xạ hằng $1$ không có liên hợp nào, vì nó không bảo toàn phần tử nhỏ nhất hay phần tử lớn nhất.

::: check chk:adj-galois
1. Cho $m \colon \mathbb{Z} \to \mathbb{Z}$ là phép nhân với $3$. Tìm liên hợp trên của $m$, và xét xem $m$ có liên hợp dưới hay không.
2. Trên xích $0 < 1 < 2$, những ánh xạ đơn điệu $\{0, 1, 2\} \to \{0, 1, 2\}$ nào có liên hợp trên? Dùng mệnh đề đối ngẫu của @prop:adj-galois-meets.
3. Với $f$ như trong @fig:adj-galois, liệt kê các tập con đóng của $\{1, 2, 3\}$ và của $\{a, b, c\}$, và kiểm tra rằng $f_\ast$ không bảo toàn giao của $\{1\}$ và $\{2\}$.
:::
