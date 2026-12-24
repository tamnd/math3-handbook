---
title: "Bài tập"
source: content/F9-forcing/04-forcing-posets/exercises.md
source_hash: "cff4158a"
translator: agent
reviewed_by: ""
---

Trong các bài tập này, $M$ là một mô hình bắc cầu đếm được của ZFC.

::: exercise exr:fpos-fn32-size {level=1}
Chỉ ra rằng $\operatorname{Fn}(3, 2)$ có 27 điều kiện. Poset $\operatorname{Fn}(n, k)$ có bao nhiêu điều kiện?
:::

::: exercise exr:fpos-no-meet {level=1}
Hãy vẽ một poset forcing có năm phần tử, trong đó có hai điều kiện tương thích mà không có mở rộng chung lớn nhất.
:::

::: exercise exr:fpos-even-size {level=1}
Chỉ ra rằng các điều kiện có số phần tử chẵn tạo thành một tập trù mật trong $\operatorname{Fn}(\omega, 2)$. Tập này có mở không?
:::

::: exercise exr:fpos-minimal-conditions {level=1}
Cho $\mathbb{P}$ là một poset forcing hữu hạn mà từ $p \le q$ và $q \le p$ suy ra $p = q$. Một điều kiện là *tối tiểu* nếu chỉ có chính nó mở rộng nó. Chỉ ra rằng mỗi tập trù mật chứa mọi điều kiện tối tiểu, và các điều kiện tối tiểu tạo thành một tập trù mật.
:::

::: exercise exr:fpos-minimal {level=2}
Cho $p$ là một điều kiện của một poset forcing $\mathbb{P}$.

1. Giả sử chỉ có chính $p$ mở rộng $p$. Chỉ ra rằng $\{q : p \le q\}$ là một bộ lọc gặp mọi tập trù mật.
2. Chỉ giả sử rằng $p$ không có hai mở rộng nào không tương thích. Chỉ ra điều tương tự cho $\{q : q \text{ tương thích với } p\}$.
:::

::: exercise exr:fpos-no-full-generic {level=2}
Không dùng một mô hình $M$ nào, chỉ ra rằng không có bộ lọc nào trên $\operatorname{Fn}(\omega, 2)$ gặp mọi tập trù mật.
:::

::: exercise exr:fpos-values-on-set {level=2}
Cho $J \in M$ có ít nhất hai phần tử, và cho $g: \omega \to J$ là hàm của một bộ lọc generic trên $\operatorname{Fn}(\omega, J)$ đối với $M$. Cho $A \in M$ là một tập con vô hạn của $\omega$. Tìm $\{g(n) : n \in A\}$. Câu trả lời của bạn có đúng với các tập vô hạn $A \notin M$ không?
:::

::: exercise exr:fpos-infinitely-often {level=2}
Cho $g: \omega \to \omega$ là hàm của một bộ lọc generic trên $\operatorname{Fn}(\omega, \omega)$ đối với $M$. Chỉ ra rằng $g$ nhận mỗi giá trị vô hạn lần. Chỉ ra rằng với mỗi $f: \omega \to \omega$ thuộc $M$ có vô hạn số $n$ với $g(n) > f(n)$.
:::

::: exercise exr:fpos-regular-union {level=2}
Tìm hai tập mở chính quy của $\mathbb{R}$ mà hợp của chúng không phải là mở chính quy. Cận trên nhỏ nhất của chúng trong $\operatorname{RO}(\mathbb{R})$ là gì? Những tập mở trù mật nào của $\mathbb{R}$ là mở chính quy?
:::

::: exercise exr:fpos-separative-quotient {level=2}
Cho $\mathbb{P}$ là một poset forcing. Ta viết $p \preceq q$ nếu mỗi mở rộng của $p$ tương thích với $q$, và viết $p \approx q$ nếu $p \preceq q$ và $q \preceq p$.

1. Chỉ ra rằng $\preceq$ là phản xạ và bắc cầu, và từ $p \le q$ suy ra $p \preceq q$.
2. Chỉ ra rằng các lớp của $\approx$ với thứ tự lấy từ $\preceq$ tạo thành một poset phân tách. Poset này được gọi là *thương phân tách* (separative quotient) của $\mathbb{P}$.
3. Chỉ ra rằng ánh xạ từ $p$ đến lớp của nó là một phép nhúng trù mật.
:::

::: exercise exr:fpos-same-completion {level=2}
Chỉ ra rằng $\operatorname{Fn}(\omega, 2)$ và $\operatorname{Fn}(\omega, \omega)$ có các bổ sung đầy đủ đẳng cấu với nhau.
:::

::: exercise exr:fpos-tree-branch {level=2}
Cho $T \in M$ là một tập khác rỗng các dãy hữu hạn các số tự nhiên, chứa mọi đoạn đầu của các phần tử của nó. Thứ tự là thứ tự của @ex:fpos-tree. Giả sử mỗi $s \in T$ có hai mở rộng không tương thích trong $T$. Cho $G$ là một bộ lọc generic trên $T$ đối với $M$. Chỉ ra rằng $\bigcup G$ là một dãy vô hạn, rằng mọi đoạn đầu hữu hạn của dãy này thuộc $T$, và rằng dãy này không thuộc $M$.
:::

::: exercise exr:fpos-almost-disjoint {level=3}
Chỉ ra rằng poset gồm các tập con vô hạn của $\omega$ với $\subseteq$ có một phản xích có lực lượng $\mathfrak{c}$. Bạn có thể thay $\omega$ bằng tập đếm được $2^{<\omega}$.
:::

::: exercise exr:fpos-countable-dense-subset {level=3}
Cho $\mathbb{P}$ là một poset phân tách có một tập con trù mật đếm được $D$. Chỉ ra rằng $\operatorname{RO}(\mathbb{P})$ đẳng cấu với $\mathcal{P}(S)$, với $\operatorname{RO}(\operatorname{Fn}(\omega, 2))$ hoặc với tích $\mathcal{P}(S) \times \operatorname{RO}(\operatorname{Fn}(\omega, 2))$, trong đó $S$ là một tập đếm được khác rỗng. Với mỗi trường hợp trong ba trường hợp này, hãy cho một ví dụ. Hãy bắt đầu với các nguyên tử của $\operatorname{RO}(\mathbb{P})$ và với cận trên nhỏ nhất của chúng.
:::

::: exercise exr:fpos-two-colors {level=3}
Cho $A$ và $B$ là các thứ tự tuyến tính trù mật, đếm được, khác rỗng và không có đầu mút. Trong cả hai thứ tự, mỗi phần tử có màu đỏ hoặc màu xanh, và giữa hai phần tử khác nhau bất kỳ có một phần tử đỏ và một phần tử xanh. Chỉ ra rằng có một phép đẳng cấu từ $A$ đến $B$ giữ nguyên các màu.
:::

::: exercise exr:fpos-stone {level=4 source=stone1937}
Cho $B$ là một đại số Boole đầy đủ và $X$ là tập các siêu lọc của nó. Đặt $s(a) = \{U \in X : a \in U\}$ với $a \in B$. Ta chỉ ra rằng $B$ đẳng cấu với $\operatorname{RO}(X)$.

1. Dùng @thm:cho-zorn để chỉ ra rằng mỗi $a \ne 0$ thuộc một siêu lọc. Dùng @thm:bool-stone, chỉ ra rằng $s$ là đơn ánh và bảo toàn $\wedge$, $\vee$ và $\neg$.
2. Chỉ ra rằng các tập $s(a)$ tạo thành một cơ sở của một tôpô trên $X$, và mỗi tập này vừa mở vừa đóng. Với tôpô này, $X$ là *không gian Stone* của $B$.
3. Chỉ ra rằng $s$ là một phép nhúng trù mật từ poset $B^+$ vào $\operatorname{RO}(X)^+$.
4. Hoàn thành chứng minh bằng phần 3 của @thm:fpos-completion. Bạn dùng tính đầy đủ của $B$ ở chỗ nào?
5. Cho $S \subseteq B$. Chỉ ra rằng $s(\bigvee S)$ là bao đóng của $\bigcup \{s(a) : a \in S\}$.
:::

::: exercise exr:fpos-maximal-antichains {level=2 compute=true}
Viết một chương trình liệt kê các phản xích tối đại của $\operatorname{Fn}(3, 2)$. Kiểm tra rằng có 154 phản xích như vậy, và đếm chúng theo số phần tử. Phản xích lớn nhất có bao nhiêu phần tử?
:::

::: exercise exr:fpos-lean {level=2 lean=true}
Trong Mathlib, `Order.idealOfCofinals` dựng một ideal gặp tất cả các tập trong đếm được tập đồng cuối cho trước, trong đó phần tử lớn hơn biết nhiều hơn. Dùng nó cho $\mathbb{P}$ với thứ tự ngược lại, và chứng minh @lem:fpos-rasiowa-sikorski trong Lean.
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao một tập số tự nhiên có thể đáp ứng mọi yêu cầu của một mô hình đếm được, nhưng không thể đáp ứng tất cả các yêu cầu.
- Một số thực generic chứa một triệu số một liên tiếp. Điều này có làm cho số thực đó trở nên đặc biệt không?
- *Dạy lại.* Dùng chín điều kiện của $\operatorname{Fn}(2, 2)$ để cho thấy phản xích, tập trù mật và bộ lọc generic là gì.
- Dự án: chọn sáu yêu cầu cho một tập số tự nhiên, và tìm bằng tay một điều kiện ngắn đáp ứng tất cả các yêu cầu đó.
