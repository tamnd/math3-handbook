---
title: "Bài tập"
source: content/F8-model-theory/03-ultraproducts/exercises.md
source_hash: "e01b561f"
translator: agent
reviewed_by: ""
---

::: exercise exr:ulpr-principal {level=1}
Cho $U$ là siêu lọc chính của $i_0 \in I$. Chỉ ra rằng ánh xạ $[a] \mapsto a(i_0)$ được xác định tốt, và rằng ánh xạ này là một đẳng cấu từ $\prod_{i \in I} \mathfrak{M}_i / U$ tới $\mathfrak{M}_{i_0}$.
:::

::: exercise exr:ulpr-characteristic {level=1}
Cho $U$ là một siêu lọc trên tập $P$ các số nguyên tố.

1. Tìm đặc số của $\prod_p \mathbb{F}_p / U$ với mỗi $U$, kể cả với một siêu lọc chính.
2. Cho $U$ là siêu lọc không chính. Tìm một hàm $a$ thỏa mãn $[a] = 1/10$ trong $\mathbb{K}$, và nêu các giá trị của hàm này tại các số nguyên tố 2, 3, 5, 7, 11 và 13.
:::

::: exercise exr:ulpr-groups {level=1}
Cho $n \geq 1$, và cho $G_i$ là một nhóm có đúng $n$ phần tử với mỗi $i \in I$. Chỉ ra rằng $\prod_{i \in I} G_i / U$ là một nhóm có đúng $n$ phần tử. Khi nào nhóm này là nhóm cyclic?
:::

::: exercise exr:ulpr-infinitely-small {level=1}
Cho $\delta$ và $\delta'$ là các số vô cùng bé, và cho $x \in {}^*\mathbb{R}$ là một phần tử hữu hạn.

1. Chỉ ra rằng $\delta + \delta'$, $\delta \delta'$ và $x \delta$ là vô cùng bé.
2. Chỉ ra rằng $1/x$ hữu hạn nếu $x$ không phải là vô cùng bé.
3. Bằng ba ví dụ, chỉ ra rằng $\delta / \delta'$ có thể là vô cùng bé, có thể có phần chuẩn $2$, và có thể không hữu hạn.
:::

::: exercise exr:ulpr-few-factors {level=2}
Cho $\mathfrak{N}_1, \dots, \mathfrak{N}_k$ là các cấu trúc sao cho mỗi nhân tử $\mathfrak{M}_i$ đẳng cấu với một trong các cấu trúc này.

1. Chỉ ra rằng $\prod_{i \in I} \mathfrak{M}_i / U$ đẳng cấu với một siêu lũy thừa $\mathfrak{N}_j^I / U$.
2. Giả sử $\mathcal{L}$ hữu hạn, và mọi $\mathfrak{M}_i$ có nhiều nhất $n$ phần tử. Chỉ ra rằng siêu tích đẳng cấu với một trong các nhân tử của nó.
:::

::: exercise exr:ulpr-torsion {level=2}
Đặt $H = \prod_{n \geq 1} (\mathbb{Z}/n) / U$ với một siêu lọc không chính $U$. Theo @ex:ulpr-no-axioms, $H$ có một phần tử có cấp vô hạn.

1. Khi nào $H$ có một phần tử cấp 2?
2. Tìm một $U$ sao cho với mỗi cấp hữu hạn, $H$ có một phần tử có cấp ấy, và một $U$ sao cho $0$ là phần tử duy nhất có cấp hữu hạn.
:::

::: exercise exr:ulpr-natural-numbers {level=2}
Cho $\mathfrak{M}$ là siêu lũy thừa của $(\mathbb{N}, <)$ theo một siêu lọc không chính trên $\mathbb{N}$.

1. Chỉ ra rằng mỗi phần tử của $M \setminus \mathbb{N}$ nằm trên mọi phần tử của $\mathbb{N}$, và rằng $M \setminus \mathbb{N}$ không có phần tử nhỏ nhất. Vậy $\mathfrak{M}$ không phải là một thứ tự tốt.
2. Mỗi tập con không rỗng của $\mathbb{N}$ có một phần tử nhỏ nhất. Vì sao định lý Łoś không chuyển tính chất này sang $\mathfrak{M}$?
:::

::: exercise exr:ulpr-connected {level=2}
1. Cho $P_n$ là đường đi với các đỉnh $0, 1, \dots, n$. Chỉ ra rằng một siêu tích của các đồ thị $P_n$ theo một siêu lọc không chính trên $\mathbb{N}$ thì không liên thông.
2. Chỉ ra rằng lớp các đồ thị không liên thông đóng đối với siêu tích, và rằng lớp này cũng không có tiên đề.
:::

::: exercise exr:ulpr-squares {level=2}
Cho $U$ là siêu lọc không chính. Chỉ ra rằng các số chính phương khác không tạo thành một nhóm con có chỉ số 2 trong $\mathbb{K}^\times$. Từ đó suy ra rằng hoặc đúng một, hoặc cả ba phần tử $-1$, $2$ và $-2$ là số chính phương trong $\mathbb{K}$.
:::

::: exercise exr:ulpr-cubes {level=2}
Cho $S$ là tập các số nguyên tố $p$ sao cho $2$ là một lập phương trong $\mathbb{F}_p$.

1. Chỉ ra rằng $2$ là một lập phương trong $\mathbb{K}$ khi và chỉ khi $S \in U$. Những số nào trong các số nguyên tố 3, 5, 7 và 31 thuộc $S$?
2. Tìm một siêu lọc không chính $U$ sao cho mỗi phần tử của $\mathbb{K}$ là một lập phương.
:::

::: exercise exr:ulpr-limits {level=2}
Cho $a \colon \mathbb{N} \to \mathbb{R}$ là một dãy và $L \in \mathbb{R}$. Một phần tử $N \in {}^*\mathbb{N}$ được gọi là *vô hạn* nếu $N \notin \mathbb{N}$.

1. Chỉ ra rằng $a_n \to L$ khi và chỉ khi ${}^*a(N) \approx L$ với mỗi $N$ vô hạn.
2. Giả sử $a_n \to L$ và $b_n \to M$. Dùng phần 1 để chứng minh $a_n b_n \to LM$.
:::

::: exercise exr:ulpr-countably-incomplete {level=2}
1. Chỉ ra rằng mỗi siêu lọc không chính trên một tập đếm được là không đầy đủ đếm được.
2. Cho $U$ là một siêu lọc trên một tập $I$ bất kỳ. Chỉ ra rằng $U$ là không đầy đủ đếm được khi và chỉ khi có một ánh xạ $h \colon I \to \mathbb{N}$ sao cho $h^{-1}(n) \notin U$ với mỗi $n$.
:::

::: exercise exr:ulpr-finite-order {level=2}
Cho $A$ là một thứ tự tuyến tính vô hạn có phần tử đầu tiên và phần tử cuối cùng. Giả sử mỗi phần tử trừ phần tử cuối cùng có một phần tử kế tiếp, và mỗi phần tử trừ phần tử đầu tiên có một phần tử kề trước. Chẳng hạn, lấy $A$ gồm một bản sao của $\mathbb{N}$ và, ở phía trên, một bản sao của $\mathbb{N}$ với thứ tự ngược lại.

1. Cho $m \geq 2^n + 1$. Tìm một chiến lược giúp Duplicator thắng trò chơi $n$ vòng trên $A$ và $L_m$ (@thm:dfn-ef).
2. Từ đó suy ra rằng $A$ là giả hữu hạn, và chỉ ra rằng $(\mathbb{N}, <)$ và $(\mathbb{Q}, <)$ thì không.
:::

::: exercise exr:ulpr-no-countable-ultrapower {level=2}
Cho $\mathfrak{M}$ là một cấu trúc vô hạn đếm được trong một ngôn ngữ đếm được, và cho $U$ là một siêu lọc trên $\mathbb{N}$. Chỉ ra rằng ánh xạ đường chéo là toàn ánh hoặc $\mathfrak{M}^{\mathbb{N}} / U$ không đếm được. Sau đó tìm một mở rộng sơ cấp đếm được của $\mathfrak{M}$ khác $\mathfrak{M}$.
:::

::: exercise exr:ulpr-not-aleph-zero {level=3}
Trong ngôn ngữ không có ký hiệu nào, cho $\mathcal{C}$ là lớp các tập không rỗng $X$ thỏa mãn $\lvert X \rvert \neq \aleph_0$. Chỉ ra rằng $\mathcal{C}$ đóng đối với siêu tích và đối với quan hệ đẳng cấu, và không đóng đối với quan hệ tương đương sơ cấp. Hãy xét mọi tập chỉ số và mọi siêu lọc.
:::

::: exercise exr:ulpr-frobenius {level=3}
Đặt $L = \prod_p \overline{\mathbb{F}_p} / U$ với một siêu lọc không chính $U$.

1. Chỉ ra rằng các ánh xạ $x \mapsto x^p$ trên $\overline{\mathbb{F}_p}$ cho một tự đẳng cấu $\Phi$ của $L$ khác ánh xạ đồng nhất.
2. Cho $\sigma$ là một tự đẳng cấu của trường $L$ có đồ thị định nghĩa được với tham số. Chỉ ra rằng $\sigma$ là ánh xạ đồng nhất. Vậy $\Phi$ không định nghĩa được trong trường $L$, mặc dù $x \mapsto x^p$ định nghĩa được trong mỗi nhân tử.

*Gợi ý.* Gọi $k$ là bao đóng đại số trong $L$ của trường sinh bởi các tham số. Với $t \in L \setminus k$, dùng các tự đẳng cấu của $L$ trên $k(t)$ để chỉ ra rằng $\sigma(t) = r(t)$ với một hàm hữu tỉ $r$ trên $k$. Sau đó chỉ ra rằng có thể dùng cùng một $r$ cho mọi $t \in L \setminus k$, và rằng $r(X) = X$.
:::

::: exercise exr:ulpr-ax-isomorphic {level=4}
Với một trường $K$ đặc số 0, gọi $\operatorname{Abs}(K)$ là trường gồm các phần tử của $K$ đại số trên $\mathbb{Q}$. Dùng mà không chứng minh dạng sau của định lý Ax [@chatzidakis2009, (4.5)]: *hai trường giả hữu hạn $K$ và $K'$ đặc số 0 là tương đương sơ cấp nếu $\operatorname{Abs}(K) \cong \operatorname{Abs}(K')$.* Giả sử $2^{\aleph_0} = \aleph_1$. Cho $U$ và $V$ là các siêu lọc không chính trên $P$, và đặt $\mathbb{K}_U = \prod_p \mathbb{F}_p / U$ và $\mathbb{K}_V = \prod_p \mathbb{F}_p / V$.

1. Chỉ ra rằng $\mathbb{K}_U \cong \mathbb{K}_V$ khi và chỉ khi $\operatorname{Abs}(\mathbb{K}_U) \cong \operatorname{Abs}(\mathbb{K}_V)$. Chứng minh của @thm:ulpr-isomorphic-ch dùng ở đâu việc các cấu trúc là siêu lũy thừa?
2. Với $f \in \mathbb{Z}[x]$, gọi $S_f$ là tập các số nguyên tố $p$ sao cho $f$ có nghiệm trong $\mathbb{F}_p$. Chỉ ra rằng $\mathbb{K}_U \cong \mathbb{K}_V$ khi và chỉ khi $S_f \in U \iff S_f \in V$ với mỗi $f \in \mathbb{Z}[x]$.

*Gợi ý.* Với phần 2, cho $A$ và $B$ là các mở rộng đại số của $\mathbb{Q}$ sao cho những đa thức có nghiệm trong $A$ và những đa thức có nghiệm trong $B$ là như nhau. Trước hết hãy nhúng mỗi mở rộng hữu hạn của $\mathbb{Q}$ trong $A$ vào $B$, rồi nhúng toàn bộ $A$. Vì sao một phép nhúng từ $A$ vào chính nó là toàn ánh?
:::

::: exercise exr:ulpr-lean-infinite {level=2 lean=true}
Chứng minh trong Lean rằng một siêu tích của các tập hữu hạn có cỡ tăng dần là vô hạn. Bắt đầu từ phát biểu sau.

```lean
theorem ultraproduct_infinite {ι : Type*} (U : Ultrafilter ι) (M : ι → Type*)
    [∀ i, Finite (M i)] [∀ i, Nonempty (M i)]
    (h : ∀ n : ℕ, ∀ᶠ i in (U : Filter ι), n ≤ Nat.card (M i)) :
    Infinite ((U : Filter ι).Product M)
```

*Gợi ý.* Xem mỗi $M_i$ là một cấu trúc của `Language.empty`. Trong Mathlib, định lý Łoś cho các câu là `Ultraproduct.sentence_realize`, và `Sentence.realize_cardGe` xử lý câu “có ít nhất $n$ phần tử”.
:::

## Cùng trao đổi

- Hai sinh viên chọn hai siêu lọc $U$ khác nhau trên tập các số nguyên tố. Họ đồng ý với nhau về những câu nào nói về $\mathbb{K}$?
- Giải thích cho một người bạn vì sao các chu trình ngày càng dài dẫn tới một đồ thị không có chu trình nào.
- *Giảng lại.* Dùng một bảng có năm hàng để cho thấy hai danh sách số có thể bằng nhau trong một siêu tích và khác nhau trong bảng.
- Dự án: Chọn một định lý về các đồ thị hữu hạn hoặc các nhóm hữu hạn. Phần nào của định lý còn đúng trong một siêu tích, và phát biểu cho trường hợp vô hạn nói gì?
