---
title: "Bài tập"
source: content/G9-differential-topology/03-intersection-mod-2/exercises.md
source_hash: "9e1c09a5"
translator: agent
reviewed_by: ""
---

::: exercise exr:mint-great-circles {level=1}
Cho $C_1 \neq C_2$ là hai đường tròn lớn trên $S^2$.

1. Hãy chứng tỏ chúng hoành với nhau, và tìm $C_1 \cdot C_2$ và $C_1 \cdot C_1$.
2. Ảnh của chúng trong $\mathbb{R}P^2$ là hai đường thẳng gặp nhau một lần. Vì sao điều này không mâu thuẫn với phần 1?
:::

::: exercise exr:mint-circle-plane {level=1}
Một đường tròn và một mặt phẳng trong $\mathbb{R}^3$ có thể có bao nhiêu điểm chung? Trong những trường hợp nào chúng hoành với nhau? Hãy so sánh với @ex:mint-plane-curves.
:::

::: exercise exr:mint-torus-self {level=1}
Cho $f$ là một vòng thuộc lớp $(2, 1)$ trên mặt xuyến.

1. Hãy tính $I_2(f, f)$, và với $f$ là vòng thẳng, hãy tìm một vòng đồng luân với $f$ mà không gặp $f$.
2. Với những lớp $(c, d)$ nào thì số giao của $f$ và một vòng thuộc lớp $(c, d)$ bằng $1$?
3. Những vòng nào có số giao $0$ với mọi vòng?
:::

::: exercise exr:mint-two-colours {level=1}
Một đường cong đóng $f \colon S^1 \to \mathbb{R}^2$ trơn với $f' \neq \mathbf{0}$, và nó tự cắt tại hữu hạn điểm. Hãy tô cho mỗi miền của phần bù một màu, đỏ hoặc xanh, sao cho hai miền dọc theo mỗi cung của đường cong có màu khác nhau. Hãy chứng minh rằng quy tắc của bạn dùng được.
:::

::: exercise exr:mint-lean-parity {level=1 lean=true}
Hãy chứng minh trong Lean hai sự kiện làm cơ sở cho việc số đầu mút là số chẵn.

1. Trong một đồ thị hữu hạn mà mỗi đỉnh có bậc $1$ hoặc $2$, số đỉnh bậc $1$ là số chẵn.
2. Hữu hạn đoạn $[a_i, b_i]$ đôi một rời nhau với $a_i < b_i$ có một số chẵn đầu mút.

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.Combinatorics.SimpleGraph.DegreeSum
import Mathlib.Order.Interval.Set.Basic

example {V : Type*} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (h : ∀ v, G.degree v = 1 ∨ G.degree v = 2) :
    Even (Finset.univ.filter fun v => G.degree v = 1).card := by
  sorry

example {n : ℕ} (a b : Fin n → ℝ) (hab : ∀ i, a i < b i)
    (hd : Pairwise fun i j => Disjoint (Set.Icc (a i) (b i)) (Set.Icc (a j) (b j))) :
    Even (Finset.univ.image a ∪ Finset.univ.image b).card := by
  sorry
```
:::

::: exercise exr:mint-homotopy-point {level=2}
Cho $X$ là một đa tạp compact không có biên, với $\dim X = \dim N$, và cho $y$ là một giá trị chính quy của các ánh xạ trơn đồng luân với nhau $g_0, g_1 \colon X \to N$.

1. Hãy chứng minh phần 1 của @thm:mint-homotopy cho $Z = \{y\}$ mà không dùng @cor:trnv-fixed-boundary. Hãy di chuyển điểm $y$ thay vì thay đổi đồng luân, và dùng @lem:pou-stack và định lý Sard.
2. Với $X = S^1$, $N = \mathbb{R}$ và $y = 0$, hãy tìm một đồng luân trơn $G$ sao cho $0$ là một giá trị chính quy của $g_0$ và $g_1$, nhưng $G^{-1}(0)$ không phải là một đa tạp.
:::

::: exercise exr:mint-core-complement {level=2}
1. Hãy chứng tỏ phần bù của lõi trong dải Möbius $E_1$ là liên thông.
2. Cho $C$ là một đường cong một phía trong một mặt liên thông $N$. Hãy chứng tỏ $N \setminus C$ liên thông.
:::

::: exercise exr:mint-mobius-sphere {level=2}
1. Cho $S \subset S^3$ là một mặt compact không có biên. Giả sử $S$ chứa một đường cong một phía $C$. Hãy đẩy $C$ dọc theo phân thớ pháp của $S$ trong $S^3$ để được một vòng gặp $S$ đúng một lần, và suy ra một mâu thuẫn. Không dùng @thm:mint-separation.
2. Hãy chứng tỏ $S^1 \times S^2$ có một đa tạp con là một chai Klein.
:::

::: exercise exr:mint-loops {level=2}
Cho $N$ là một mặt không có biên, và cho $f, g \colon S^1 \to N$ là các vòng với $I_2(f, g) = 1$. Hãy chứng tỏ:

1. cả $f$ lẫn $g$ đều không đồng luân với một ánh xạ hằng;
2. không có vòng $h$ nào sao cho $f$ đồng luân với $z \mapsto h(z^2)$.
:::

::: exercise exr:mint-no-antipode {level=2}
Cho $n \geq 1$ và cho $f \colon S^n \to S^n$ là một ánh xạ liên tục thỏa mãn $f(\mathbf{x}) \neq -\mathbf{x}$ với mọi $\mathbf{x}$. Hãy chứng tỏ $\deg_2 f = 1$. Điều ngược lại có đúng không?
:::

::: exercise exr:mint-antipodal {level=2}
Cho $n \geq 1$. Hãy chứng tỏ ánh xạ xuyên tâm đối của $S^n$ không đồng luân với một ánh xạ hằng. Từ đó suy ra rằng mọi ánh xạ liên tục $f \colon S^n \to S^n$ với $\deg_2 f = 0$ đều có một điểm với $f(\mathbf{x}) = \mathbf{x}$ và một điểm với $f(\mathbf{x}) = -\mathbf{x}$.
:::

::: exercise exr:mint-square-root {level=2}
Cho $m \geq 2$ là một số nguyên. Hãy chứng tỏ nếu $m$ chẵn thì không có ánh xạ liên tục $s \colon S^1 \to S^1$ nào thỏa mãn $s(z)^m = z$ với mọi $z$. Lập luận này cho điều gì khi $m = 3$?
:::

::: exercise exr:mint-ray-torus {level=2 compute=true}
Cho $T$ là mặt xuyến gồm mọi điểm có $(\sqrt{x^2 + y^2} - 2)^2 + z^2 = 1$. Chia hình vuông của hai góc thành $n \times k$ hình chữ nhật và chia mỗi hình chữ nhật thành hai tam giác. Ta được một lưới đóng có các đỉnh nằm trên $T$.

1. Lấy $10000$ điểm ngẫu nhiên trong hộp $|x|, |y| \leq 3.2$, $|z| \leq 1.2$. Hãy so sánh câu trả lời của @alg:mint-ray-parity với dấu của $(\sqrt{x^2 + y^2} - 2)^2 + z^2 - 1$, cho các lưới $12 \times 6$, $24 \times 12$ và $48 \times 24$. Có bao nhiêu điểm mà hai câu trả lời khác nhau?
2. Lưới không phải là mặt xuyến. Với mỗi lưới, hãy tìm một $\delta$ sao cho hai câu trả lời phải giống nhau tại mọi điểm cách $T$ hơn $\delta$, và chứng minh điều đó.
:::

::: exercise exr:mint-diagonal-euler {level=3}
Cho $M$ là một đa tạp compact không có biên, có số chiều $1$ hoặc $2$, với đường chéo $\Delta \subset M \times M$. Hãy chứng tỏ $\Delta \cdot \Delta \equiv \chi(M) \pmod 2$. Với một mặt, lấy một phép tam giác phân trơn, và trên mỗi tam giác có tọa độ trọng tâm $b_0, b_1, b_2$, lấy trường vectơ với
$$ \dot b_i = b_i (b_i - b_0^2 - b_1^2 - b_2^2) . $$
:::

::: exercise exr:mint-projective-boundary {level=3}
Cho $n \geq 2$ là một số chẵn. Hãy chứng tỏ $\mathbb{R}P^n$ không phải là biên của một đa tạp compact nào. Giả sử $\mathbb{R}P^n = \partial W$, dán hai bản sao của $W$ dọc theo biên, và dùng @prop:pdual-odd-euler. Điều gì xảy ra với $n = 1$ và $n = 3$?
:::

::: exercise exr:mint-odd-polynomial {level=3}
1. Từ @prop:mint-bezout, hãy suy ra rằng một đa thức thực có bậc lẻ có một nghiệm thực.
2. Cho $q_1, \dots, q_n$ là các đa thức thực $n$ biến có bậc lẻ $d_1, \dots, d_n$. Giả sử các phần thuần nhất ứng với các bậc cao nhất này chỉ có $\mathbf{0}$ là không điểm chung trong $\mathbb{R}^n$. Hãy chứng tỏ $q_1, \dots, q_n$ có một không điểm chung trong $\mathbb{R}^n$.
3. Bằng một ví dụ, hãy chứng tỏ điều kiện về các phần bậc cao nhất là cần thiết.
:::

::: exercise exr:mint-lusternik {level=3}
1. Cho $S^2 = F_1 \cup F_2 \cup F_3$ với các tập đóng $F_i$. Hãy chứng tỏ một trong các tập này chứa hai điểm xuyên tâm đối. Hãy phát biểu và chứng minh điều tương tự cho $S^n$ và $n + 1$ tập đóng.
2. Hãy phủ $S^2$ bằng bốn tập đóng sao cho không tập nào chứa hai điểm xuyên tâm đối.
:::

::: exercise exr:mint-necklace {level=4 source=matousek2003}
Một chuỗi hạt mở có các hạt thuộc $m$ màu, với một số chẵn hạt mỗi màu. Hai tên trộm muốn cắt nó giữa các hạt và chia các đoạn sao cho cả hai nhận được cùng số hạt của mỗi màu. Hãy chứng tỏ $m$ nhát cắt là đủ. Trước hết hãy cho phép cắt qua hạt: một điểm $\mathbf{x} \in S^m$ cho $m + 1$ đoạn có độ dài $x_0^2, \dots, x_m^2$ (với một chuỗi hạt có độ dài $1$), và dấu của các $x_j$ cho biết người nhận.
:::

## Cùng trao đổi

- Một người bạn của bạn vẽ một đường cong đóng dài và rối, rồi đặt một đồng xu ở đâu đó. Bạn được đặt một chiếc que thẳng lên tờ giấy. Làm thế nào để bạn biết đồng xu có nằm bên trong không? Bạn làm gì nếu chiếc que tiếp xúc với đường cong hoặc nằm trên một điểm tự cắt?
- Hãy cắt một dải Möbius bằng giấy dọc theo lõi của nó, rồi cắt một hình vành khăn dọc theo lõi của nó. Bạn được bao nhiêu mảnh? Hãy giải thích cả hai kết quả bằng $C \cdot C$.
- Một chiếc bánh kẹp có bánh mì, phô mai và thịt. Phần nào của phát biểu về việc chia đôi thay đổi nếu bạn cho phép một nhát cắt gãy khúc, ví dụ hai nửa mặt phẳng có một cạnh chung? Bạn dự đoán có thể chia đôi bao nhiêu tập? Hãy nêu một lý do và cho biết cần gì để có một chứng minh.

*Dự án.* Hãy viết một chương trình cho các đa giác trong mặt phẳng để tô màu các miền của một đường cong đóng như trong @fig:mint-winding, từng điểm ảnh một, bằng phép thử bằng tia. Hãy so sánh thời gian chạy và số lỗi của phép đẩy chính xác với thời gian chạy và số lỗi khi dùng số dấu phẩy động, cho một đa giác có các đỉnh nằm trên các điểm ảnh.
