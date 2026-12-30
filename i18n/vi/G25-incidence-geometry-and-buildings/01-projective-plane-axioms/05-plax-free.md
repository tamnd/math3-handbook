---
title: "Các mặt phẳng không có định lý nào"
source: content/G25-incidence-geometry-and-buildings/01-projective-plane-axioms/05-plax-free.md
source_hash: "f65aa8fe"
translator: agent
reviewed_by: ""
---

Bắt đầu với bốn điểm và không có đường thẳng nào. Các tiên đề đòi hỏi một đường thẳng qua mỗi cặp điểm, nên ta thêm sáu đường thẳng. Bây giờ một số đường thẳng không có điểm chung, nên ta thêm các điểm. Khi đó một số cặp điểm chưa có đường thẳng chung, nên ta thêm các đường thẳng, và cứ thế mãi. Không có gì được thêm vào khi không cần. Kết quả thỏa các tiên đề, và không định lý nào kiểu "ba điểm này nằm trên một đường thẳng" đúng trong đó một cách tình cờ.

## Thêm những gì còn thiếu

Trong mục này, một mặt phẳng bộ phận là một hình học điểm-đường trong đó hai điểm khác nhau nằm trên nhiều nhất một đường thẳng chung. Khi đó hai đường thẳng khác nhau có nhiều nhất một điểm chung. Khác với một không gian tuyến tính bộ phận, một đường thẳng có thể có một điểm hoặc không có điểm nào.

::: definition def:plax-free-completion (Bổ sung tự do) {lean="none: Mathlib không có bổ sung tự do; liên kết với Lean còn chờ tệp Math3/G25/Ch01ProjectivePlaneAxioms.lean"}
Cho $X$ là một mặt phẳng bộ phận. Các giai đoạn $X_0 \subseteq X_1 \subseteq X_2 \subseteq \cdots$ của nó được định nghĩa như sau. Giai đoạn đầu tiên là $X_0 = X$.

- Nếu $n$ chẵn, thì $X_{n+1}$ là $X_n$ cùng với một đường thẳng mới cho mỗi cặp điểm của $X_n$ không nằm trên đường thẳng chung nào của $X_n$. Đường thẳng mới chứa hai điểm này và không chứa điểm nào khác của $X_n$.
- Nếu $n$ lẻ, thì $X_{n+1}$ là $X_n$ cùng với một điểm mới cho mỗi cặp đường thẳng của $X_n$ không có điểm chung trong $X_n$. Điểm mới nằm trên hai đường thẳng này và không nằm trên đường thẳng nào khác của $X_n$.

**Bổ sung tự do** $F(X)$ là hợp của mọi giai đoạn. Một điểm nằm trên một đường thẳng trong $F(X)$ nếu điều đó đúng trong một giai đoạn nào đó.
:::

Mỗi giai đoạn là một mặt phẳng bộ phận. Một đường thẳng mới nối hai điểm trước đó chưa có đường thẳng chung. Hai đường thẳng nhận một điểm chung mới thì trước đó không có điểm chung. Một giai đoạn chỉ thêm các điểm hoặc chỉ thêm các đường thẳng, nên hai phần tử mới không bao giờ liên thuộc với nhau. Quan hệ giữa các phần tử cũ không thay đổi.

::: proposition prop:plax-free-plane (Bổ sung tự do là một mặt phẳng) {lean="none: thư viện này chưa phát biểu nó"}
Cho $X$ là một mặt phẳng bộ phận có bốn điểm, trong đó không có ba điểm nào cùng nằm trên một đường thẳng của $X$. Khi đó $F(X)$ là một mặt phẳng xạ ảnh.
:::

::: proof
Cho $P \ne Q$ là hai điểm của $F(X)$. Chúng nằm trong một giai đoạn $X_n$ nào đó, và ta có thể lấy $n$ chẵn. Vậy chúng có một đường thẳng chung trong $X_{n+1}$. Nếu chúng có hai đường thẳng chung, thì đó sẽ là hai đường thẳng chung trong một giai đoạn nào đó, nhưng mỗi giai đoạn là một mặt phẳng bộ phận. Đây là P1. Cùng lập luận đó với $n$ lẻ cho P2.

Với P3, lấy bốn điểm của giả thiết. Giả sử một đường thẳng $L$ của $F(X)$ chứa ba điểm trong số đó. Khi đó $L$ không thuộc $X$, nên nó là một đường thẳng mới của giai đoạn $X_{n+1}$ nào đó. Nó chứa đúng hai điểm của $X_n$. Nhưng cả bốn điểm đều thuộc $X_n$. Đây là một mâu thuẫn.
:::

::: example ex:plax-free-stages (Bốn điểm)
Cho $X$ là bốn điểm $A, B, C, D$ không có đường thẳng nào. Giai đoạn $1$ thêm sáu đường thẳng. Ba cặp trong số đó không có điểm chung, đó là $AB$ và $CD$, $AC$ và $BD$, $AD$ và $BC$. Giai đoạn $2$ thêm ba điểm $E_1, E_2, E_3$, là giao điểm của ba cặp này. Bây giờ có $7$ điểm và $6$ đường thẳng. Trong mặt phẳng Fano, ba điểm mới nằm trên một đường thẳng. Ở đây thì không, nên giai đoạn $3$ thêm ba đường thẳng $E_1 E_2$, $E_1 E_3$, $E_2 E_3$. Mỗi điểm $E_i$ đã được nối với $A, B, C, D$. Vậy giai đoạn $3$ có $7$ điểm và $9$ đường thẳng.

Đường thẳng $E_1 E_2$ cắt hai đường thẳng cũ qua $E_1$ và hai đường thẳng cũ qua $E_2$. Nó không có điểm chung với hai đường thẳng cũ qua $E_3$. Vậy mỗi đường thẳng trong ba đường thẳng mới nhận hai điểm mới, và giai đoạn $4$ có $13$ điểm và $9$ đường thẳng. @fig:plax-free cho thấy các giai đoạn này. Chương trình dưới đây đi tiếp, và phép kiểm thử của nó tìm thấy $13$ điểm và $33$ đường thẳng ở giai đoạn $5$ và $295$ điểm ở giai đoạn $6$.
:::

```go file=examples/G25/planes/planes.go region=free
// JoinAll returns g with one new line {p, q} for each pair of points that lie on no common line.
func JoinAll(g Geometry) Geometry {
    on := g.joins()
    h := Geometry{Points: g.Points, Lines: slices.Clone(g.Lines)}
    for p := range g.Points {
        for q := range p {
            if len(on[p][q]) == 0 {
                h.Lines = append(h.Lines, []int{q, p})
            }
        }
    }
    return h
}

// FreeStage returns the stage n+1 of a free completion from the stage n.
func FreeStage(g Geometry, n int) Geometry {
    if n%2 == 0 {
        return JoinAll(g)
    }
    return JoinAll(g.Dual()).Dual()
}
```

Ở đây `g.Dual()` đổi chỗ điểm và đường thẳng, nên bước thứ hai là đối ngẫu của bước thứ nhất.

::: figure fig:plax-free {fig=g25-plax-free width=0.95}
Các giai đoạn 1, 2, 3 và 4 của bổ sung tự do của bốn điểm. Các phần tử mới của mỗi giai đoạn được tô màu. Các chấm trắng là ba điểm của giai đoạn 2, và các đường đậm là ba đường thẳng của giai đoạn 3. Trong giai đoạn 4, mỗi đường thẳng này nhận hai điểm mới.
:::

## Không hình nào khép kín

Một hình khép kín cần một điểm hoặc một đường thẳng có nhiều quan hệ liên thuộc hơn số mà phép dựng cho nó. Ta diễn đạt điều này một cách chính xác.

::: definition def:plax-confined (Cấu hình khép) {lean="none: liên kết với Lean còn chờ tệp Math3/G25/Ch01ProjectivePlaneAxioms.lean"}
Một **cấu hình khép** của một mặt phẳng bộ phận là một tập hữu hạn khác rỗng $C$ gồm các điểm và đường thẳng với hai tính chất. Mỗi điểm của $C$ nằm trên ít nhất ba đường thẳng của $C$, và mỗi đường thẳng của $C$ chứa ít nhất ba điểm của $C$.
:::

Mỗi mặt phẳng xạ ảnh hữu hạn là một cấu hình khép của chính nó. Hình Desargues có mười điểm và mười đường thẳng, với ba điểm trên mỗi đường thẳng và ba đường thẳng qua mỗi điểm. Nếu mười điểm khác nhau và mười đường thẳng khác nhau, thì hình đó là một cấu hình khép.

Từ "liên thuộc" ở đây được dùng cho cả hai loại: một điểm liên thuộc với các đường thẳng mà nó nằm trên, và một đường thẳng liên thuộc với các điểm của nó.

::: theorem thm:plax-free (Các cấu hình khép đều cũ) {lean="none: thư viện này chưa phát biểu nó"}
Cho $X$ là một mặt phẳng bộ phận. Mỗi cấu hình khép của $F(X)$ được chứa trong $X$.
:::

::: proof
Với một phần tử $z$ của $F(X)$, là một điểm hoặc một đường thẳng, cho độ cao của $z$ là số $n$ nhỏ nhất với $z \in X_n$. Cho $C$ là một cấu hình khép không được chứa trong $X$. Tập $C$ hữu hạn, nên nó có một phần tử $z$ có độ cao lớn nhất $n + 1 \ge 1$. Các phần tử có độ cao $n + 1$ đều là điểm hoặc đều là đường thẳng, nên không phần tử nào trong số đó liên thuộc với $z$. Vậy mỗi phần tử của $C$ liên thuộc với $z$ thì nằm trong $X_n$. Nhưng $z$ được thêm vào với đúng hai quan hệ liên thuộc với các phần tử của $X_n$. Vậy $z$ có nhiều nhất hai quan hệ liên thuộc trong $C$, và đây là một mâu thuẫn.
:::

::: corollary cor:plax-free-desargues (Mặt phẳng tự do trên bốn điểm) {lean="none: thư viện này chưa phát biểu nó"}
Cho $F = F(X)$, trong đó $X$ gồm bốn điểm và không có đường thẳng nào.

1. $F$ vô hạn, và không tập hữu hạn nào gồm các điểm và đường thẳng của $F$ là một mặt phẳng xạ ảnh.
2. Cho $O$ là một điểm của $F$, cho $a, b, c$ là ba đường thẳng khác nhau qua $O$, và cho $A \ne A'$ trên $a$, $B \ne B'$ trên $b$ và $C \ne C'$ trên $c$ là các điểm khác $O$. Cho $A, B, C$ không cùng nằm trên một đường thẳng, và cho $A', B', C'$ không cùng nằm trên một đường thẳng. Khi đó ba điểm $BC \cap B'C'$, $CA \cap C'A'$ và $AB \cap A'B'$ khác nhau và không cùng nằm trên một đường thẳng.
3. Có các điểm như trong phần 2. Vậy $F$ không phải là mặt phẳng Desargues.
:::

::: proof
*Phần 1.* Một mặt phẳng xạ ảnh hữu hạn có ít nhất ba điểm trên mỗi đường thẳng và ba đường thẳng qua mỗi điểm, nên nó là một cấu hình khép. Theo @thm:plax-free, nó sẽ được chứa trong $X$. Nhưng $X$ không có đường thẳng nào. Nói riêng, chính $F$ không hữu hạn.

*Phần 2.* Kế hoạch: nếu ba điểm nằm trên một đường thẳng $h$, thì mười điểm và mười đường thẳng của hình đều khác nhau, và chúng tạo thành một cấu hình khép. Trước hết ta so sánh các đường thẳng, rồi tới các điểm.

Ba cạnh $BC, CA, AB$ khác nhau, và $B'C', C'A', A'B'$ cũng vậy, vì ba đỉnh của mỗi tam giác không cùng nằm trên một đường thẳng. Không cạnh nào là một trong các đường thẳng $a, b, c$. Chẳng hạn $BC$ chứa các điểm $B$ và $C$ của hai trong các đường thẳng này, và cả hai điểm đều không phải là $O$. Nhưng hai trong các đường thẳng $a, b, c$ chỉ có điểm chung $O$. Nói riêng, $O$ không nằm trên $BC$, vì đường thẳng qua $O$ và $B$ là $b$. Nếu một cạnh của tam giác thứ nhất là một cạnh của tam giác thứ hai, thì đường thẳng chung đó sẽ chứa hai điểm khác nhau của một trong các đường thẳng $a, b, c$. Chẳng hạn $BC = B'C'$ chứa $B$ và $B'$, và $BC = C'A'$ chứa $C$ và $C'$. Vậy đường thẳng chung sẽ là $a$, $b$ hoặc $c$, và ta đã loại trừ điều này.

Vậy $P = BC \cap B'C'$, $Q = CA \cap C'A'$ và $R = AB \cap A'B'$ được xác định. Điểm $P$ không phải là $O$. Nó không phải là $B$: nếu không, $B'C'$ chứa $B$ và $B'$, nên nó là $b$. Cũng vì lý do đó, $P$ không phải là $C$, $B'$ hay $C'$. Nó không phải là $A$, vì $A$ không nằm trên $BC$, và nó không phải là $A'$, vì $A'$ không nằm trên $B'C'$. Nếu $P = Q$, thì $P$ nằm trên $BC$ và trên $CA$, nên $P = C$, điều đã bị loại trừ. Do đối xứng, mười điểm $O, A, B, C, A', B', C', P, Q, R$ khác nhau. Nói riêng, $P, Q, R$ khác nhau.

Giả sử $P, Q, R$ nằm trên một đường thẳng $h$. Nếu $h = BC$, thì $Q$ nằm trên $BC$ và trên $CA$, nên $Q = C$, điều đã bị loại trừ. Tương tự, $h$ không phải là cạnh nào trong sáu cạnh. Nếu $h = a$, thì $Q$ nằm trên $a$ và trên $CA$, nên $Q = A$, điều đã bị loại trừ. Tương tự, $h$ không phải là $b$ hay $c$. Vậy mười đường thẳng $a, b, c, BC, CA, AB, B'C', C'A', A'B', h$ khác nhau. Mỗi đường thẳng trong số đó chứa ba trong mười điểm: $a$ chứa $O, A, A'$, cạnh $BC$ chứa $B, C, P$, và $h$ chứa $P, Q, R$. Mỗi điểm nằm trên ba trong các đường thẳng: $O$ trên $a, b, c$, đỉnh $A$ trên $a, CA, AB$, và $P$ trên $BC, B'C', h$. Vậy ta có một cấu hình khép của $F$. Theo @thm:plax-free, nó nằm trong $X$, mà $X$ không có đường thẳng nào. Đây là một mâu thuẫn.

*Phần 3.* Mặt phẳng $F$ vô hạn, nên mỗi đường thẳng của nó có vô hạn điểm. Lấy một điểm $O$, ba đường thẳng $a, b, c$ qua $O$, và các điểm $A \ne A'$ trên $a$ và $B \ne B'$ trên $b$, đều khác $O$. Lấy $C$ trên $c$ không phải là $O$ cũng không phải là điểm $c \cap AB$. Lấy $C'$ trên $c$ không phải là $O$, không phải là $C$ và không phải là $c \cap A'B'$. Khi đó các giả thiết của phần 2 đúng, và hình Desargues không khép kín.
:::

Trong mặt phẳng này, không hình Desargues nào khép kín. Cùng lập luận đó dùng được cho mỗi hình có ít nhất ba điểm trên mỗi đường thẳng và ít nhất ba đường thẳng qua mỗi điểm. Một ví dụ là hình của định lý Pappus, với chín điểm và chín đường thẳng, nếu các điểm của nó khác nhau và các đường thẳng của nó khác nhau.

::: remark rem:plax-free-reading (Mặt phẳng tự do nói gì với ta)
Một mệnh đề đúng trong mọi mặt phẳng thì đúng trong $F$. Giả sử có thể vẽ một hình trong $F$ tới trước đường thẳng cuối cùng của nó, và hình đầy đủ là một cấu hình khép. Khi đó đường thẳng cuối cùng không tồn tại trong $F$. Vậy không định lý nào có thể nói rằng hình này khép kín trong mọi mặt phẳng. Nếu bạn muốn hình khép kín, thì bạn phải đòi hỏi điều đó như một tiên đề thêm. Chương 2 làm điều này với các hình Desargues và Pappus, và thấy rằng mỗi hình đều cho tọa độ.
:::

::: check chk:plax-free
1. Bổ sung tự do của mặt phẳng Fano là gì? Bổ sung tự do của ba điểm không có đường thẳng nào là gì?
2. Giai đoạn $2$ của bổ sung tự do của bốn điểm có bảy điểm: bốn đỉnh của một tứ đỉnh và ba điểm chéo của nó. Vì sao nó không phải là mặt phẳng Fano?
3. Trong chứng minh của @thm:plax-free, tính hữu hạn của $C$ được dùng ở đâu?
:::
