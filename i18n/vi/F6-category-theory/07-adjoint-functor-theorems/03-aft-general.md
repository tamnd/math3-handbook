---
title: Định lý hàm tử liên hợp tổng quát
source: content/F6-category-theory/07-adjoint-functor-theorems/03-aft-general.md
source_hash: "b6030b96"
translator: agent
reviewed_by: ""
---

Mục này ghép hai mục trước lại với nhau. Một liên hợp trái tại $X$ là một vật đầu của một phạm trù được dựng từ $X$ và $G$. Khi $G$ bảo toàn giới hạn, phạm trù này đầy đủ, và điều kiện tập nghiệm cho nó một tập đầu yếu.

## Phạm trù dấu phẩy

::: definition def:aft-comma (Phạm trù dấu phẩy)
Cho $G \colon \mathcal{D} \to \mathcal{C}$ là một hàm tử, và cho $X$ là một vật của $\mathcal{C}$. **Phạm trù dấu phẩy** $(X \downarrow G)$ có các vật là các cặp $(A, a)$ gồm một vật $A$ của $\mathcal{D}$ và một cấu xạ $a \colon X \to G(A)$. Một cấu xạ $(A, a) \to (B, b)$ là một cấu xạ $h \colon A \to B$ của $\mathcal{D}$ sao cho $G(h) \circ a = b$. Hợp thành và cấu xạ đồng nhất là của $\mathcal{D}$.
:::

::: lean def:aft-comma
:::

Hàm tử $(A, a) \mapsto A$ là hàm tử quên từ $(X \downarrow G)$ đến $\mathcal{D}$. Tập hom từ $(A, a)$ đến $(B, b)$ là một tập con của $\mathcal{D}(A, B)$, nên $(X \downarrow G)$ nhỏ địa phương. Khi $\mathcal{C} = \mathsf{Set}$ và $X = \{\ast\}$, một cấu xạ $\{\ast\} \to G(A)$ là một phần tử của $G(A)$. Khi đó $(\{\ast\} \downarrow G)$ là phạm trù các phần tử $\operatorname{el}(G)$ của @def:yon-elements. Tổng quát, $(X \downarrow G) = \operatorname{el}(\mathcal{C}(X, G(-)))$. Sau đây là ba ví dụ.

1. Cho $U \colon \mathsf{Grp} \to \mathsf{Set}$ là hàm tử quên, và cho $S$ là một tập. Một vật của $(S \downarrow U)$ là một nhóm $H$ cùng một ánh xạ $f \colon S \to H$, và một cấu xạ là một đồng cấu giao hoán với các ánh xạ từ $S$.
2. Cho $G \colon Q \to P$ là một ánh xạ đơn điệu giữa các tập sắp thứ tự bộ phận, xem như một hàm tử. Với $x \in P$, phạm trù dấu phẩy $(x \downarrow G)$ là tập $\{ y \in Q : x \le G(y) \}$ với thứ tự của $Q$.
3. Cho $I \colon \mathsf{CHaus} \to \mathsf{Top}$ là phép bao hàm của phạm trù con đầy các không gian Hausdorff compact, và cho $X$ là một không gian. Một vật của $(X \downarrow I)$ là một không gian Hausdorff compact $K$ cùng một ánh xạ liên tục $X \to K$.

::: lemma lem:aft-comma-initial (Mũi tên phổ dụng là vật đầu)
Một cặp $(A, \eta)$ là một mũi tên phổ dụng từ $X$ đến $G$ khi và chỉ khi nó là một vật đầu của $(X \downarrow G)$. Vậy $G$ có một liên hợp trái khi và chỉ khi $(X \downarrow G)$ có một vật đầu với mỗi vật $X$ của $\mathcal{C}$.
:::

::: proof
Theo @def:adj-universal-arrow, $(A, \eta)$ là phổ dụng khi mỗi vật $(Y, f)$ của $(X \downarrow G)$ có đúng một $h \colon A \to Y$ sao cho $G(h) \circ \eta = f$. Các $h$ này là các cấu xạ $(A, \eta) \to (Y, f)$, nên điều này nói rằng $(A, \eta)$ là vật đầu. Khẳng định thứ hai suy ra từ @thm:adj-universal-arrows.
:::

::: lean lem:aft-comma-initial
:::

::: lemma lem:aft-comma-complete (Phạm trù dấu phẩy là đầy đủ)
Cho $\mathcal{D}$ đầy đủ, và cho $G \colon \mathcal{D} \to \mathcal{C}$ bảo toàn giới hạn. Khi đó $(X \downarrow G)$ đầy đủ với mỗi vật $X$ của $\mathcal{C}$, và hàm tử quên của nó đến $\mathcal{D}$ bảo toàn giới hạn.
:::

::: proof
Cho $K \colon J \to (X \downarrow G)$ là một biểu đồ với $J$ nhỏ, với $K(j) = (A_j, a_j)$. Cho $(L, p)$ là một giới hạn của biểu đồ $j \mapsto A_j$ trong $\mathcal{D}$. Vì $G$ bảo toàn giới hạn, $(G(L), G(p))$ là một giới hạn của $j \mapsto G(A_j)$. Với mỗi $u \colon j \to j'$ trong $J$, $K(u)$ là một cấu xạ của phạm trù dấu phẩy, nên $G(K(u)) \circ a_j = a_{j'}$. Vậy các $a_j$ tạo thành một nón từ $X$, và có đúng một $\ell \colon X \to G(L)$ sao cho $G(p_j) \circ \ell = a_j$ với mọi $j$. Khi đó mỗi $p_j$ là một cấu xạ $(L, \ell) \to (A_j, a_j)$, và chúng tạo thành một nón trên $K$.

Cho $(B, b)$ là một vật cùng một nón gồm các cấu xạ $q_j \colon (B, b) \to (A_j, a_j)$. Các $q_j$ tạo thành một nón trên $j \mapsto A_j$ trong $\mathcal{D}$, nên có đúng một $m \colon B \to L$ sao cho $p_j \circ m = q_j$ với mọi $j$. Khi đó $G(p_j) \circ G(m) \circ b = G(q_j) \circ b = a_j$ với mọi $j$, nên $G(m) \circ b = \ell$ theo tính duy nhất của $\ell$. Vậy $m$ là một cấu xạ $(B, b) \to (L, \ell)$, và nó là cấu xạ duy nhất sao cho $p_j \circ m = q_j$. Do đó $(L, \ell)$ là một giới hạn của $K$, với các cạnh $p_j$.
:::

::: lean lem:aft-comma-complete
:::

## Điều kiện tập nghiệm

Khi $\mathcal{D}$ đầy đủ và $G$ bảo toàn giới hạn, @lem:aft-comma-complete, @thm:aft-initial và @lem:aft-comma-initial cho một liên hợp trái ngay khi mỗi phạm trù dấu phẩy có một tập đầu yếu. Đây là điều kiện của Freyd.

::: definition def:aft-solution-set (Điều kiện tập nghiệm)
Một hàm tử $G \colon \mathcal{D} \to \mathcal{C}$ thỏa mãn **điều kiện tập nghiệm** khi mỗi vật $X$ của $\mathcal{C}$ có một tập các cấu xạ $f_i \colon X \to G(A_i)$, $i \in I$, với tính chất sau. Mỗi cấu xạ $f \colon X \to G(Y)$ có dạng $f = G(h) \circ f_i$ với một $i \in I$ nào đó và một $h \colon A_i \to Y$ nào đó. Tập các cặp $(A_i, f_i)$ là một tập nghiệm tại $X$.
:::

::: lean def:aft-solution-set
:::

Vậy một tập nghiệm tại $X$ là một tập đầu yếu của $(X \downarrow G)$. Cấu xạ $h$ không nhất thiết duy nhất. @fig:aft-solution-set minh họa điều kiện này, cùng một trường hợp hữu hạn của nó. Sau đây là bốn ví dụ.

::: figure fig:aft-solution-set {fig=f6-aft-solution-set width=0.9}
Điều kiện tập nghiệm xem như một phép phân tích qua một tập các vật. Trái: điều kiện cho một hàm tử $G$ tại một vật $X$. Mỗi cấu xạ $f \colon X \to G(Y)$ phân tích thành $f = G(h) \circ f_i$ qua một trong các cấu xạ $f_i \colon X \to G(A_i)$ của tập nghiệm, bởi một cấu xạ $h \colon A_i \to Y$, vẽ nét đứt. Phải: các ánh xạ từ tập một phần tử $\{x\}$ đến nhóm đối xứng $S_3$, mỗi ánh xạ ứng với một phần tử của $S_3$, và nhóm con mà ảnh của mỗi ánh xạ sinh ra. Mỗi ánh xạ phân tích qua phép bao hàm của nhóm con của nó, nên năm nhóm con tạo thành một tập nghiệm cho các ánh xạ từ $\{x\}$ đến $S_3$. Chương trình tính nhóm con mà mỗi phần tử sinh ra. Nó kiểm tra rằng có $5$ nhóm con như vậy, với các cấp $1$, $2$, $2$, $2$ và $3$, và rằng ánh xạ $x \mapsto \sigma$ nhận giá trị trong nhóm con mà $\sigma$ sinh ra.
:::

1. Khi $\mathcal{D}$ nhỏ, mọi cặp $(A, f)$ với $f \colon X \to G(A)$ tạo thành một tập, và tập này là một tập nghiệm tại $X$. Vậy mỗi hàm tử từ một phạm trù nhỏ đều thỏa mãn điều kiện. Điều này bao gồm các ánh xạ đơn điệu giữa các tập sắp thứ tự bộ phận.
2. Nếu $G$ có một liên hợp trái $F$, thì chỉ riêng đơn vị $\eta_X \colon X \to G(F(X))$ đã là một tập nghiệm tại $X$, theo @def:adj-universal-arrow.
3. Với hàm tử quên $U \colon \mathsf{Grp} \to \mathsf{Set}$, mỗi ánh xạ $f \colon S \to H$ phân tích qua nhóm con $\langle f(S) \rangle$. Các nhóm con này có cỡ bị chặn, nhưng chúng tạo thành một lớp thực sự. @sec:aft-free-groups chọn ra một tập trong số chúng, sai khác đẳng cấu.
4. Hàm tử $G \colon \mathsf{Ord}^{\mathrm{op}} \to \mathbf{1}$ của @sec:aft-question không thỏa mãn điều kiện. Một tập nghiệm tại $\ast$ sẽ là một tập $W$ các số thứ tự, là một tập đầu yếu trong $\mathsf{Ord}^{\mathrm{op}}$, và @sec:aft-initial đã chỉ ra rằng không có tập nào như vậy.

## Định lý

::: theorem thm:aft-general (Định lý hàm tử liên hợp tổng quát)
Cho $\mathcal{D}$ là một phạm trù đầy đủ, và cho $G \colon \mathcal{D} \to \mathcal{C}$ là một hàm tử. Khi đó $G$ có một liên hợp trái khi và chỉ khi $G$ bảo toàn giới hạn và thỏa mãn điều kiện tập nghiệm.
:::

::: proof
Nếu $G$ có một liên hợp trái, thì $G$ bảo toàn giới hạn theo @thm:adj-preserves-limits, và các đơn vị tạo thành các tập nghiệm, theo ví dụ thứ hai ở trên.

Ngược lại, cho $G$ bảo toàn giới hạn và thỏa mãn điều kiện tập nghiệm, và cố định một vật $X$ của $\mathcal{C}$. Ta tìm một vật đầu của $(X \downarrow G)$ trong bốn bước.

1. Phạm trù $(X \downarrow G)$ đầy đủ và nhỏ địa phương, theo @lem:aft-comma-complete.
2. Một tập nghiệm $\{(A_i, f_i)\}$ tại $X$ là một tập đầu yếu của $(X \downarrow G)$. Tích của nó là $(P, p)$, với $P = \prod_i A_i$ và $p \colon X \to G(P)$ là cấu xạ có các thành phần $f_i$, như trong chứng minh của @lem:aft-comma-complete.
3. Cho $(E, x)$ là bộ cân bằng chung của mọi tự đồng cấu của $(P, p)$ trong $(X \downarrow G)$.
4. Theo chứng minh của @thm:aft-initial, $(E, x)$ là một vật đầu của $(X \downarrow G)$.

Theo @lem:aft-comma-initial, $(E, x)$ là một mũi tên phổ dụng từ $X$ đến $G$. Vì $X$ tùy ý, $G$ có một liên hợp trái, theo @thm:adj-universal-arrows.
:::

::: lean thm:aft-general
:::

Định lý này là **định lý hàm tử liên hợp tổng quát**. Chứng minh dựng $F(X)$ như một bộ cân bằng trong một tích các vật của một tập nghiệm. @fig:aft-general minh họa các bước, và chạy chúng trong một trường hợp mà ở đó có thể thấy được từng bước.

::: figure fig:aft-general {fig=f6-aft-general width=0.95}
Các bước của chứng minh định lý hàm tử liên hợp tổng quát. Trái: phạm trù dấu phẩy của $X$ trên $G$. Một vật là một cấu xạ $X \to G(A)$, và một cấu xạ từ $(A, a)$ đến $(B, b)$ là một cấu xạ $h \colon A \to B$ sao cho $G(h) \circ a = b$. Vì $G$ bảo toàn giới hạn, tích $P$ của tập nghiệm $A_1, \dots, A_k$ đi kèm cấu xạ $p \colon X \to G(P)$ có các thành phần là các $f_i$. Phải: bốn bước, từ tập nghiệm đến tích $(P, p)$, từ $(P, p)$ đến bộ cân bằng $(E, x)$ của mọi tự đồng cấu của nó, và từ $(E, x)$ đến mũi tên phổ dụng $(F(X), \eta_X)$. Chương trình chạy các bước này cho phép bao hàm $G$ từ các tập đóng của một không gian vào tất cả các tập con của nó, với mỗi tôpô trong số $29$ tôpô trên $3$ điểm. Với mỗi tập con $A$, tập nghiệm là tập các tập đóng chứa $A$. Tích của nó là giao của chúng, bước cân bằng không thay đổi gì trong một tiền thứ tự, và kết quả là bao đóng của $A$. Chương trình kiểm tra rằng kết quả là tập đóng nhỏ nhất chứa $A$ và rằng nó là một liên hợp trái của $G$.
:::

Liên hợp trái là duy nhất sai khác đẳng cấu (@thm:adj-unique), nên cách dựng không ảnh hưởng đến kết quả. Nhưng chứng minh cho thấy nhiều hơn sự tồn tại. Nó cho thấy $F(X)$ có một đơn cấu vào một tích các vật của tập nghiệm. Với các nhóm, điều này nói rằng nhóm tự do trên $S$ là một nhóm con của một tích các nhóm sinh bởi các ảnh của $S$.

## Tập sắp thứ tự bộ phận

Cho $Q$ là một tập sắp thứ tự bộ phận trong đó mỗi tập con có một cận dưới lớn nhất, và cho $G \colon Q \to P$ là một ánh xạ đơn điệu vào một tập sắp thứ tự bộ phận $P$. Xem như các phạm trù, $Q$ đầy đủ, và $G$ bảo toàn giới hạn khi và chỉ khi nó bảo toàn mọi cận dưới lớn nhất. Điều kiện tập nghiệm đúng theo ví dụ thứ nhất ở trên. Vậy @thm:aft-general nói rằng $G$ có một liên hợp trái khi và chỉ khi nó bảo toàn mọi cận dưới lớn nhất. Chứng minh cho
$$ F(x) = \bigwedge \{ y \in Q : x \le G(y) \} , $$
là tích của phạm trù dấu phẩy $(x \downarrow G)$, vì bước cân bằng không làm gì. Đây là @prop:adj-galois-meets, với $P$ là một tập sắp thứ tự bộ phận tùy ý. Với phép bao hàm từ các tập đóng của một không gian vào tất cả các tập con của nó, $F$ là bao đóng, như trong @fig:aft-general.

::: algorithm alg:aft-poset (Liên hợp trái của một ánh xạ giữa các tập sắp thứ tự bộ phận hữu hạn, bằng các cận dưới lớn nhất)
1. với mỗi $x \in P$
2. | đặt $T_x = \{ y \in Q : x \le G(y) \}$, phạm trù dấu phẩy $(x \downarrow G)$
3. | cho $m$ là cận dưới lớn nhất của $T_x$ trong $Q$; nếu nó không tồn tại, dừng: không có liên hợp trái
4. | nếu $x \not\le G(m)$, dừng: không có liên hợp trái
5. | đặt $F(x) = m$
6. kiểm tra rằng $x \le G(y)$ khi và chỉ khi $F(x) \le y$, với mọi $x$ và $y$
:::

::: lean alg:aft-poset
:::

Khi $G$ bảo toàn các cận dưới lớn nhất, $G(m)$ là cận dưới lớn nhất của $G(T_x)$, nên $x \le G(m)$ và bước 4 không dừng. Khi đó $m$ là phần tử nhỏ nhất của $T_x$, nên @alg:aft-poset trả về cùng một ánh xạ như @alg:adj-galois. Bước 2 tốn $O(|Q|)$ phép so sánh cho mỗi $x$. Ở bước 3, `Meet` so sánh mỗi phần tử của $Q$ với toàn bộ $T_x$, tốn $O(|Q|^2)$ phép so sánh. Bước 6 tốn $O(|P| \, |Q|)$, nên cả thuật toán tốn thời gian $O(|P| \, |Q|^2)$. Đây là vòng lặp.

```go file=examples/F6/aft/aft.go region=poset
for x := 0; x < P.N; x++ {
    var comma []int
    for y := 0; y < Q.N; y++ {
        if P.Leq[x][G[y]] {
            comma = append(comma, y)
        }
    }
    m, ok := Meet(Q, comma)
    if !ok || !P.Leq[x][G[m]] {
        return nil, false // the meet is not in the comma set
    }
    F[x] = m
}
```

Hàm `PreservesMeets` kiểm tra chiều còn lại của định lý: nó duyệt qua mọi tập con của $Q$ và so sánh $G$ của mỗi cận dưới lớn nhất với cận dưới lớn nhất của ảnh. Các phép thử kiểm tra rằng `LeftAdjoint` thành công khi và chỉ khi `PreservesMeets` đúng, với các ánh xạ đơn điệu ngẫu nhiên giữa các dàn nhỏ.

::: check chk:aft-general
1. Cho $G \colon \mathsf{Ab} \to \mathsf{Set}$ là hàm tử quên và $S = \{a\}$. Hãy mô tả hai vật của $(S \downarrow G)$ và một cấu xạ giữa chúng.
2. Cho $G \colon \{0 < 1\} \to \{0 < 1 < 2\}$ là ánh xạ đơn điệu với $G(0) = 0$ và $G(1) = 2$. Hãy tính các phạm trù dấu phẩy $(x \downarrow G)$, và tìm liên hợp trái.
3. Trong bước thứ hai của chứng minh @thm:aft-general, vì sao tích $(P, p)$ được tính bởi tích $P$ trong $\mathcal{D}$?
:::
