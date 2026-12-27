---
title: "Bài tập"
source: content/F13-proof-theory/04-gentzen/exercises.md
source_hash: "bbe0681d"
translator: agent
reviewed_by: ""
---

::: exercise exr:gent-forall-exists {level=1}
Viết một phép suy dẫn của $\forall x \, \exists y \, (y = S(x))$ trong phép tính vô hạn. Phép suy dẫn ấy có chiều cao nào? Vì sao không có phép suy dẫn không có cắt nào với chiều cao nhỏ hơn?
:::

::: exercise exr:gent-three-quantifiers {level=1}
Cho $A$ là câu $\forall x \, \exists y \, \forall z \, \bigl( \neg (z < x) \vee z < y \bigr)$. Nêu chiều cao mà @thm:gent-omega-complete bảo đảm, và mô tả phép suy dẫn. Bạn lấy số nào cho $y$?
:::

::: exercise exr:gent-omega-two {level=1}
Sắp thứ tự các số sao cho mọi số chẵn đứng trước mọi số lẻ, và so sánh hai số chẵn hoặc hai số lẻ như thông thường. Viết một công thức $y \sqsubset x$ cho thứ tự này và viết câu $\mathrm{Prog}_\sqsubset(X)$. Tính các vị trí $|6|$ và $|7|$ và kiểu của thứ tự này. Những số nào thuộc $M_\omega$, theo ký hiệu của @eq:gent-reach?
:::

::: exercise exr:gent-power-normal-form {level=1}
Viết $2^{\omega \cdot 3 + 2}$ dưới dạng chuẩn. Một phép suy dẫn có chiều cao $\omega \cdot 3 + 2$ và hạng cắt 2. @thm:gent-cut-elimination cho chiều cao nào đối với một phép suy dẫn không có cắt?
:::

::: exercise exr:gent-inversion-proof {level=2}

1. Viết chi tiết chứng minh của phần 2 và phần 4 của @lem:gent-inversion.
2. Có phép nghịch đảo cho $\exists$ không? Cho $\Gamma$ là tập chỉ gồm một công thức $\neg X(0) \wedge \neg X(1)$. Chỉ ra rằng $\Gamma, \exists x \, X(x)$ suy dẫn được khi không có cắt, và $\Gamma, X(n)$ không suy dẫn được với số $n$ nào.
:::

::: exercise exr:gent-induction-rule {level=2}
Lấy phép tính của @def:focl-calculus cho ngôn ngữ $\mathcal{L}_A(X)$, và gọi $J$ là tiên đề quy nạp cho $A(x)$ ở dạng @eq:gent-induction-nnf.

1. Suy dẫn $J$ bằng quy tắc quy nạp @eq:gent-induction-rule và không dùng phép cắt.
2. Giả sử ta được phép dùng $J$ làm tiền đề. Chỉ ra rằng khi đó có thể thay quy tắc quy nạp bằng một phép suy dẫn có một phép cắt.
3. Thêm quy tắc quy nạp cho mọi công thức vào phép tính. Kết luận rằng một câu $A$ là một định lý của $\mathsf{PA}(X)$ khi và chỉ khi $\neg B_1, \dots, \neg B_k, A$ suy dẫn được với một số tiên đề $B_i$ nào đó của $\mathsf{Q}$.
:::

::: exercise exr:gent-ti-height {level=2}
Cho $y \sqsubset x$ là một công thức không có $X$, có hạng $r$, mà quan hệ của nó trên $\mathbb{N}$ bị chặn dưới tốt. Đặt $P = \mathrm{Prog}_\sqsubset(X)$ và $c = r + 4$.

1. Chỉ ra bằng quy nạp theo vị trí của $n$ rằng $\neg P, X(n)$ có một phép suy dẫn không có cắt với chiều cao $c \cdot (|n| + 1)$.
2. Gọi $\sigma$ là kiểu của $\sqsubset$. Chỉ ra rằng $\mathrm{TI}_\sqsubset(X)$ có một phép suy dẫn không có cắt với chiều cao $c \cdot \sigma + 3$.
3. So sánh điều này với @thm:gent-boundedness cho thứ tự của các mã. Khi không có cắt, $\mathrm{TI}_{\prec_{\varepsilon_0}}(X)$ có thể có những chiều cao nào?
:::

::: exercise exr:gent-no-free-variable {level=2}
Có người viết: “Cho $A(x)$ là một công thức không có $X$. Nếu $\neg \mathrm{Prog}_\sqsubset(A), A(n)$ có một phép suy dẫn không có cắt với chiều cao $\alpha$ thì $|n| < 2^\alpha$.”

1. Nêu một phản ví dụ với $\alpha = 0$ và một vị trí vô hạn $|n|$.
2. Chỉ ra rằng với mỗi $A$ không có $X$ và mỗi công thức $\sqsubset$ cho một quan hệ bị chặn dưới tốt, câu $\mathrm{TI}_\sqsubset(A)$ có một phép suy dẫn không có cắt với một chiều cao hữu hạn.
3. Chứng minh của @thm:gent-boundedness hỏng ở đâu nếu ta đặt $A$ vào chỗ của $X$?
:::

::: exercise exr:gent-pairs {level=2}
So sánh các cặp số theo phần tử thứ nhất, và theo phần tử thứ hai nếu các phần tử thứ nhất bằng nhau: $(c, d) < (a, b)$ nếu $c < a$, hoặc $c = a$ và $d < b$. Thứ tự này có kiểu $\omega^2$. Cho $A(x, y)$ là một công thức. Chứng minh trong $\mathsf{PA}(X)$, không dùng mã và không dùng bước nhảy:
$$ \forall a \, \forall b \, \bigl( \forall c \, \forall d \, ( (c, d) < (a, b) \rightarrow A(c, d) ) \rightarrow A(a, b) \bigr) \rightarrow \forall a \, \forall b \, A(a, b) . $$
Nêu rõ từng phép quy nạp và công thức của nó. Cũng phương pháp ấy cần bao nhiêu phép quy nạp cho các danh sách gồm $k$ số?
:::

::: exercise exr:gent-jump-quantifiers {level=2}
Một công thức $\Pi_n$ bắt đầu bằng $n$ khối gồm các lượng từ cùng loại, khối đầu tiên là khối $\forall$, và sau đó chỉ có các lượng từ bị chặn. Với $\Sigma_n$, khối đầu tiên là khối $\exists$. Bạn có thể dùng việc $\mathsf{PA}$ chứng minh rằng $\zeta \prec \eta$ tương đương với một công thức $\Sigma_1$ và với một công thức $\Pi_1$.

1. Cho $A$ là một công thức $\Pi_n$ với $n \ge 1$. Chỉ ra rằng trong $\mathsf{PA}$, bước nhảy $A'$ tương đương với một công thức $\Pi_{n + 1}$.
2. Cho $A$ là một công thức $\Pi_1$. Chứng minh của $\mathrm{TI}(e_k, A)$ trong @thm:gent-lower dùng quy nạp thông thường cho những công thức nào? Nêu một lớp $\Pi_m$ đủ lớn.
:::

::: exercise exr:gent-true-pi-one {level=2}
Cho $B = \forall x \, C(x)$ là một câu đúng của số học, trong đó $C(x)$ chỉ có các lượng từ bị chặn. Cho $T$ là lý thuyết $\mathsf{PA}(X)$ với tiên đề $B$.

1. Chỉ ra rằng mỗi định lý của $T$ có một phép suy dẫn vô hạn với một chiều cao $\omega + m$ và với một hạng cắt hữu hạn.
2. Đi qua @cor:gent-below-epsilon và @thm:gent-ordinal, và chỉ ra rằng số thứ tự của $T$ là $\varepsilon_0$.
3. Lấy $B$ là câu $\mathrm{Con}_{\mathsf{PA}}$ trong ngôn ngữ của số học. Lý thuyết $T$ có chứng minh $\mathrm{TI}(\varepsilon_0, X)$ không? Ví dụ này nói gì về khẳng định “số thứ tự đo độ mạnh của một lý thuyết”?
:::

::: exercise exr:gent-true-any {level=2}
Cho $T$ là lý thuyết $\mathsf{PA}(X)$ với *mọi* câu đúng của $\mathcal{L}_A$ làm tiên đề.

1. Chỉ ra rằng số thứ tự của $T$ là $\varepsilon_0$.
2. Chỉ ra rằng $T$ chứng minh $\mathrm{TI}(\varepsilon_0, A)$ với mỗi công thức $A(x)$ không có $X$ và không có biến tự do nào khác.
3. Theo @prop:gent-substitution, một định lý về $X$ cho ta một định lý về mỗi $A$. Vì sao ta không thể đi ngược từ phần 2 đến $\mathrm{TI}(\varepsilon_0, X)$?
:::

::: exercise exr:gent-next-epsilon {level=3}
Cho $T$ là $\mathsf{PA}(X)$ với các tiên đề $\mathrm{TI}(\varepsilon_0, A)$ cho mọi công thức $A(x)$ của $\mathcal{L}_A(X)$, được đóng bằng các lượng từ ở phía trước. Gọi $\varepsilon_1$ là cận trên nhỏ nhất của $\varepsilon_0 + 1, \; \omega^{\varepsilon_0 + 1}, \; \omega^{\omega^{\varepsilon_0 + 1}}, \dots$ Đây là số thứ tự tiếp theo sau $\varepsilon_0$ với $\omega^\varepsilon = \varepsilon$.

1. Đặt một công thức $A(x)$ vào chỗ của $X$ trong @exr:gent-ti-height. Chỉ ra rằng mỗi tiên đề mới có một phép suy dẫn không có cắt với một chiều cao $\varepsilon_0 + m$, trong đó $m$ là một số tự nhiên.
2. Chỉ ra rằng số thứ tự của $T$ nhiều nhất là $\varepsilon_1$. Các bổ đề của Mục 4.5 đúng với mọi số thứ tự.
3. Xây dựng các mã cho các số thứ tự nhỏ hơn $\varepsilon_1$, với một ký hiệu mới cho $\varepsilon_0$, và chỉ ra rằng số thứ tự của $T$ là $\varepsilon_1$. Bạn có thể dùng việc $\mathsf{PRA}$ chứng minh các luật của @prop:onot-arithmetization cho các mã này.
:::

::: exercise exr:gent-other-bases {level=3}
Trong @def:gent-names, ta có $o(\mathsf{E} h) = \omega^{o(h)}$.

1. Tìm một tên $h$ mà với nó, việc đặt $o(\mathsf{E} h) = 2^{o(h)}$ sẽ làm phần 3 của @thm:gent-names sai.
2. Đặt $3^\alpha = \omega^\beta \cdot 3^n$ với $\alpha = \omega \cdot \beta + n$. Chỉ ra rằng đây là phép lũy thừa của các số thứ tự, và $3^\alpha \oplus 3^\delta < 3^\gamma$ mỗi khi $\alpha, \delta < \gamma$.
3. Chỉ ra rằng @thm:gent-names vẫn đúng với $o(\mathsf{E} h) = 3^{o(h)}$. Khi đó $\mathsf{E} h$ và $\mathsf{E}\mathsf{E} h$ có những số thứ tự nào, với tên $h$ trong @eq:gent-small-name?
:::

::: exercise exr:gent-pi-one-by-descent {level=3}
Cho $d$ là hàm của @thm:gent-consistency.

1. Cho $\theta(x)$ là một công thức không có lượng từ của $\mathsf{PRA}$ sao cho $\mathsf{PA}$ chứng minh bản dịch $\theta^{\circ}(x)$ của nó. Chỉ ra rằng $\mathsf{PRA}$ cùng với nguyên lý giảm cho $d$ chứng minh $\theta(x)$. @exr:hilp-pi-one-reflection giúp ích cho việc này.
2. Chỉ ra rằng $\mathsf{PRA}$ chứng minh nguyên lý giảm cho $d$ từ $\mathrm{Con}_{\mathsf{PA}}$. Vậy hai câu này tương đương trong $\mathsf{PRA}$.
3. Phần 2 có làm cho @thm:gent-consistency trở nên vô giá trị không? Nói rõ định lý ấy thêm điều gì vào sự tương đương này. So sánh với @prop:onot-pathological.
:::

::: exercise exr:gent-finite-derivations {level=4 source=takeuti1987}
Chứng minh năm 1938 của Gentzen không có phép suy dẫn vô hạn nào. Nó gán một số thứ tự cho mỗi phép suy dẫn hữu hạn. Bài tập này là một chỉ dẫn để đi qua chứng minh ấy. Ta lấy phép tính của @def:focl-calculus cùng với quy tắc quy nạp @eq:gent-induction-rule. Ta cũng cho phép dùng làm tiên đề mỗi dãy suy diễn chỉ gồm các literal và luôn đúng khi ta đặt các số bất kỳ vào chỗ của các biến. *Bậc* của một phép cắt hoặc của một phép quy nạp là hạng của công thức của nó. *Mức* của một dòng là bậc lớn nhất của một phép cắt hoặc một phép quy nạp ở dưới dòng ấy, và là 0 nếu không có phép nào như vậy. Giả sử có một phép suy dẫn của dãy suy diễn $0 = 1$. Một chứng minh của $0 = 1$ trong $\mathsf{PA}$ cho ta một phép suy dẫn như vậy: suy dẫn các tiên đề của $\mathsf{PA}$ từ các dãy suy diễn này và quy tắc quy nạp, rồi cắt chúng (so sánh với @exr:gent-induction-rule). Trong các tiên đề của $\mathsf{Q}$, chỉ có Q3 và Q8 cần đến quy tắc này.

1. *Phần cuối* gồm các dòng mà từ đó ta chỉ đi qua các phép cắt và các phép quy nạp khi đi xuống đến dòng cuối. Chỉ ra rằng có thể đặt 0 vào chỗ của các biến tự do của phần cuối không phải là biến của một phép quy nạp.
2. Giả sử phần cuối có một phép quy nạp, và lấy một phép quy nạp thấp nhất. Hạng thức $t$ của nó là đóng. Thay phép quy nạp này bằng các phép cắt, với số phép cắt đúng bằng giá trị của $t$.
3. Một tiên đề nhận số thứ tự 1. Một quy tắc cho $\wedge$, $\vee$, $\forall$ hoặc $\exists$ cộng 1 vào tổng tự nhiên của các số thứ tự của các tiền đề. Một phép cắt có các tiền đề ở mức $l$ và kết luận ở mức $k$ nhận số thứ tự $\omega^{\cdot^{\cdot^{\omega^{\alpha \oplus \beta}}}}$ với $l - k$ ký hiệu $\omega$. Một phép quy nạp phải nhận số thứ tự nào để bước 2 làm cho số thứ tự nhỏ đi với mỗi giá trị của $t$?
4. Giả sử phần cuối không có phép quy nạp nào. Chỉ ra rằng phần cuối có một phép cắt mà hai công thức cắt của nó đến từ các quy tắc logic ở ngay trên phần cuối, hoặc có thể làm cho phép suy dẫn ngắn hơn. Thay phép cắt này bằng một phép cắt trên một công thức nhỏ hơn, và tìm chỗ cho phép cắt mới, nơi mà mức giảm xuống.
5. Chỉ ra rằng số thứ tự giảm. Nguyên lý nào hoàn tất chứng minh, và lý thuyết nào chứng minh phần còn lại?
:::

::: exercise exr:gent-twenty {level=2 compute=true}
Đặt $C = \forall x \, X(x)$, và gọi $h_n$ là tên @eq:gent-small-name với $n$ ở chỗ của 3. Trong chương trình, tên này là `Small(n)`.

1. In ra đường đi từ $\mathsf{E}\mathsf{E} h_8$ với tiền đề đầu tiên ở mỗi quy tắc. Nêu số thứ tự của hai mươi tên đầu tiên.
2. Đường đi từ $\mathsf{E}\mathsf{E} h_n$ có bao nhiêu tên với $n = 1, \dots, 9$? Tìm một công thức, và giải thích công thức ấy bằng @ex:gent-names.
3. Chọn tiền đề thứ hai ở một trong các bước cho $\wedge$. Điều gì xảy ra?
:::

::: exercise exr:gent-lean-induction {level=2 lean=true}
Trong Lean, một công thức có lượng từ có thể được cho bởi các trường hợp riêng của nó, dưới dạng một hàm từ các số vào các công thức.

```lean
inductive Fm
  | pos (n : ℕ) | neg (n : ℕ)
  | and (A B : Fm) | or (A B : Fm)
  | all (A : ℕ → Fm) | ex (A : ℕ → Fm)
```

Định nghĩa phép phủ định `Fm.not`, và định nghĩa phép tính vô hạn không có cắt dưới dạng một vị từ quy nạp `Der : Set Fm → Prop`, với một hàm tạo cho mỗi quy tắc. Hàm tạo cho quy tắc ω có một hàm làm đối số. Chứng minh phép làm yếu và @lem:gent-identity. Sau đó chứng minh rằng tiên đề quy nạp suy dẫn được với mỗi `A : ℕ → Fm`.
:::
