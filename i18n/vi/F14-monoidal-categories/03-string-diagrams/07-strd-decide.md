---
title: Quyết định sự bằng nhau
source: content/F14-monoidal-categories/03-string-diagrams/07-strd-decide.md
source_hash: "3cb7346b"
translator: agent
reviewed_by: ""
---

Cho hai biểu đồ có tầng, máy tính có thể cho biết chúng có phải là cùng một hình không?

::: proposition prop:strd-decidable (Lớp của một biểu đồ là hữu hạn)
Cho $d \colon p \to q$ là một biểu đồ có $n$ tầng trên một bộ ký hiệu $\Sigma$.

1. Lớp của $d$ theo $\sim$ là hữu hạn. Vậy có một thuật toán quyết định hai biểu đồ có tương đương hay không.
2. Cho $d = d_1 \otimes \dots \otimes d_k$, trong đó $d_i = f_{i, n_i} \circ \dots \circ f_{i, 1}$ là một cột gồm $n_i \ge 1$ hộp với $t(f_{i, j}) = s(f_{i, j + 1})$. Giả sử không có nguồn nào và không có đích nào của các hộp này là từ rỗng. Khi đó lớp của $d$ có $\dfrac{(n_1 + \dots + n_k)!}{n_1! \cdots n_k!}$ biểu đồ.
:::

::: proof
*Phần 1.* Một bước giữ nguyên từ nguồn, số tầng, và số lần xuất hiện của mỗi hộp. Vậy một biểu đồ $e \sim d$ là một danh sách gồm cùng những hộp đó theo một thứ tự nào đó, với một từ $u$ ở bên trái mỗi hộp. Cho $L$ là độ dài của $p$ cộng với các độ dài của mọi $t(f)$ cho $n$ tầng của $d$. Mỗi từ giữa hai tầng của $e$ có nhiều nhất $L$ chữ. Nếu ta biết từ ở trên một tầng, hộp $f$ của nó và độ dài của $u$, thì ta biết tầng đó và từ ở dưới nó. Vậy $p$, thứ tự của các hộp và $n$ độ dài xác định $e$. Có nhiều nhất $n! \, (L + 1)^n$ biểu đồ như thế. Xuất phát từ $d$, ta liệt kê mọi biểu đồ mà các bước tới được, cho đến khi không có biểu đồ mới nào xuất hiện. Khi đó $e \sim d$ khi và chỉ khi $e$ có trong danh sách.

*Phần 2.* Một *cách trộn* là một thứ tự của mọi hộp $f_{i, j}$ trong đó các hộp của mỗi cột giữ thứ tự của chúng. Một cách trộn cho một biểu đồ có cùng nguồn với $d$. Khi tới lượt hộp tiếp theo của cột $i$, từ $u$ ở bên trái nó gồm các từ hiện tại của các cột $1, \dots, i - 1$. Số cách trộn là số trong khẳng định, vì một cách trộn là một cách chọn các chỗ của mỗi cột trong số mọi chỗ.

Các cách trộn khác nhau cho các biểu đồ khác nhau. Các từ hiện tại của mọi cột đều không rỗng, theo giả thiết. Vậy độ dài của các từ $u$ cho các cột $1, \dots, k$ tăng ngặt theo $i$, và độ dài của $u$ cho biết cột của hộp tiếp theo.

Tập hợp các cách trộn đóng đối với các bước hoán đổi. Cho $(u, f, y)$ và $(x, g, w)$ là hai tầng kề nhau của một cách trộn. Nếu $f$ và $g$ thuộc cùng một cột, thì $u = x$. Một bước đòi hỏi $u \, t(f)$ là phần đầu của $x$ hoặc $x \, s(g)$ là phần đầu của $u$. Điều này không thể xảy ra, vì $t(f)$ và $s(g)$ không rỗng. Nếu $f$ thuộc một cột ở bên trái cột của $g$, thì $x$ dài hơn $u$, nên chỉ dạng thứ nhất của @eq:strd-move áp dụng được. Bước này hoán đổi hai hộp, và thứ tự mới là một cách trộn. Trường hợp $f$ ở bên phải cũng như vậy, với dạng thứ hai.

Cuối cùng, ta tới được mọi cách trộn. Nếu một cách trộn không phải là danh sách có mọi hộp của cột 1 trước, rồi các hộp của cột 2, và cứ thế tiếp tục, thì có hai hộp kề nhau đứng sai thứ tự. Chúng thuộc các cột khác nhau, nên một bước hoán đổi chúng. Sau hữu hạn bước, ta tới danh sách của $d$.
:::

Với bốn cột, mỗi cột một hộp, điều này cho 24 công thức của @sec:strd-opening. Với các cột có 2 và 3 hộp, ta được $5!/(2! \, 3!) = 10$.

Giả thiết trong phần 2 là cần thiết. Theo @ex:strd-cup, biểu đồ $g \circ f$ với $f \colon a \to ()$ và $g \colon () \to b$ là một cột có hai hộp. Công thức cho 1, nhưng lớp có 3 biểu đồ, vì một bước áp dụng được cho hai hộp của cùng một cột.

::: algorithm alg:strd-class (Lớp của một biểu đồ)
Đầu vào: một biểu đồ $d$. Đầu ra: mọi biểu đồ tương đương với $d$.

1. Đặt $d$ vào một danh sách.
2. Lấy biểu đồ tiếp theo trong danh sách, và lập mọi biểu đồ có được từ nó bằng một bước hoán đổi. Thêm những biểu đồ mới vào danh sách.
3. Lặp lại bước 2 cho đến khi biểu đồ cuối cùng của danh sách đã được dùng.
:::

Trong gói Go `strings`, một tầng $(u, f, v)$ được lưu bằng độ dài của $u$ và hộp $f$. Đây là bước hoán đổi, với một trường hợp cho mỗi dạng.

```go file=examples/F14/strings/strings.go region=moves
var out []Diagram
for i := 1; i < len(d.Layers); i++ {
    f, g := d.Layers[i-1], d.Layers[i]
    swap := func(first, second int) {
        ls := slices.Clone(d.Layers)
        ls[i-1], ls[i] = Layer{first, g.Box}, Layer{second, f.Box}
        out = append(out, Diagram{d.Source, ls})
    }
    if f.At+len(f.Box.Target) <= g.At { // f is on the left
        swap(g.At-len(f.Box.Target)+len(f.Box.Source), f.At)
    }
    if g.At+len(g.Box.Source) <= f.At { // f is on the right
        swap(g.At, f.At-len(g.Box.Source)+len(g.Box.Target))
    }
}
return out
```

Các kiểm thử của gói xác nhận các số 24, 10 và 3 ở trên.

Danh sách có thể dài. Delpeuch và Vicary tìm ra một thuật toán nhanh [@delpeuchvicary2022]. Chúng tôi phát biểu kết quả của họ mà không chứng minh. Gọi một biểu đồ là *liên thông* nếu ta có thể đi từ mỗi hộp tới mỗi hộp khác dọc theo các sợi. Với một biểu đồ liên thông, chỉ dùng bước hoán đổi theo chiều từ cặp thứ nhất của @eq:strd-move tới cặp thứ hai. Khi đó không có dãy vô hạn các bước, và biểu đồ cuối cùng không phụ thuộc vào các lựa chọn. Vậy hai biểu đồ liên thông là tương đương khi và chỉ khi chúng có cùng biểu đồ cuối cùng. Họ cũng cho một thuật toán có thời gian tuyến tính cho các biểu đồ liên thông và một thuật toán có thời gian bậc hai cho mọi biểu đồ. Hai vô hướng thì không liên thông, và ở đó các bước theo một chiều kéo dài mãi mãi.

::: check chk:strd-decide
1. Ba hộp $a \to a$ đứng cạnh nhau, và ở dưới hộp thứ nhất có hộp thứ tư $a \to a$. Có bao nhiêu biểu đồ có tầng thuộc về hình này?
2. Cho ba vô hướng $s_1$, $s_2$, $s_3$. Lớp của $s_1 \otimes s_2 \otimes s_3$ có bao nhiêu biểu đồ? Phần 2 của @prop:strd-decidable có áp dụng được không?
:::
